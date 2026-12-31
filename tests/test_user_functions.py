"""`calculate_taxes(functions=...)`: where functions run, what they are given, and what their changes reach."""

import re
from pathlib import Path

import polars as pl
import pytest
from polars.testing import assert_frame_equal

from random_households import random_households
from taxsim_py import Point, calculate_taxes, get_parameter
from taxsim_py.calculators.states import STATE_CALCULATOR_PATHS, TAXSIM_TO_POSTAL

PAGE = Path(__file__).resolve().parents[1] / "docs" / "functions.md"
CTC = "national/credits.child_tax_credit.amount_per_child"
CODES = {name: code for code, name in TAXSIM_TO_POSTAL.items()}


def _add(amount, only=None):
    """A function adding `amount` to the number just calculated (in the state `only`, when given)."""
    def add(df, year, parameters, context):
        return None if only and context.state != only else {context.column: pl.col(context.column) + amount}
    return add


def _calculate(frame, functions=None, **options):
    return calculate_taxes(frame, engine="python", functions=functions, **options)


def _single(year, state, wages=60_000.0, **values) -> pl.DataFrame:
    return pl.DataFrame({"year": [year], "state": [CODES.get(state, 0)], "mstat": [1], "pwages": [wages], **values})


def _credit(df, year, parameters, context):
    return {"new_credit": parameters[CTC] * 0.5}


def _pay_credit(df, year, parameters, context):
    return {context.column: pl.col(context.column) - pl.col("new_credit")}


def _deduct_gift(df, year, parameters, context):
    return {context.column: pl.col(context.column) - pl.col("gift"), "deducted": pl.col("gift") * 2}


# The functions, the household, options, and the outputs expected to change and by how much.
CHANGES = [
    ("federal AGI", {"federal_agi": _add(-1000)}, _single(2024, ""), {}, dict(agi=-1000, taxable_income=-1000, fiitax=-120)),
    ("federal taxable income", {Point.FEDERAL_TAXABLE_INCOME: _add(-1000)}, _single(2024, ""), {}, dict(agi=0, taxable_income=-1000, fiitax=-120)),
    ("federal tax", {Point.FEDERAL_TAX: _add(50)}, _single(2024, ""), {}, dict(agi=0, fiitax=50)),
    ("federal taxable income, 1977-86 law", {Point.FEDERAL_TAXABLE_INCOME: _add(-100)}, _single(1984, "", 20_000.0), {}, dict(agi=0, taxable_income=-100, fiitax=-26)),
    ("federal taxable income, 1960-76 law", {Point.FEDERAL_TAXABLE_INCOME: _add(-100)}, _single(1970, "", 10_000.0), {}, dict(agi=0, taxable_income=-100)),
    ("federal AGI reaches the state", {"federal_agi": _add(-1000)}, _single(2024, "MD"), {}, dict(agi=-1000, siitax=-47.5)),
    ("state AGI", {Point.STATE_AGI: _add(-1000)}, _single(2024, "MD"), {}, dict(agi=0, fiitax=0, siitax=-47.5)),
    ("state taxable income", {Point.STATE_TAXABLE_INCOME: _add(-1000)}, _single(2024, "MD"), {}, dict(fiitax=0, siitax=-47.5)),
    ("state tax", {Point.STATE_TAX: _add(25)}, _single(2024, "MD"), {}, dict(fiitax=0, siitax=25)),
    ("a tax in a state without one", {Point.STATE_TAX: _add(25)}, _single(2024, "TX"), {}, dict(fiitax=0, siitax=25)),
    ("no state", {Point.STATE_TAX: _add(25)}, _single(2024, ""), {}, dict(fiitax=0, siitax=0)),
    ("by state: this one", {Point.STATE_TAX: {"MD": _add(25), "NY": _add(50)}}, _single(2024, "MD"), {}, dict(fiitax=0, siitax=25)),
    ("by state: several together", {Point.STATE_TAX: {("VA", "MD"): [_add(25), _add(5)]}}, _single(2024, "MD"), {}, dict(siitax=30)),
    ("by state: others", {Point.STATE_TAXABLE_INCOME: {("VA", "NY"): _add(-1000)}}, _single(2024, "MD"), {}, dict(siitax=0)),
    ("by state, after one for all", {Point.STATE_TAX: [_add(25), {"MD": _add(5), "VA": _add(100)}]}, _single(2024, "MD"), {}, dict(siitax=30)),
    ("another state only", {Point.STATE_TAX: _add(25, only="NY")}, _single(2024, "MD"), {}, dict(siitax=0)),
    ("a list, in order", {Point.FEDERAL_TAX: [_add(50), lambda d, y, p, c: {"fiitax": pl.col("fiitax") * 2}]}, _single(2024, "").with_columns(pwages=0.0), {}, dict(fiitax=100)),
    ("an added variable, used at a later point", {Point.FEDERAL_AGI: _credit, Point.STATE_TAX: _pay_credit}, _single(2024, "MD"), {}, dict(fiitax=0, siitax=-1000)),
    ("an added variable, 1960-76 law", {Point.FEDERAL_AGI: lambda d, y, p, c: {"extra": 7}, Point.FEDERAL_TAX: lambda d, y, p, c: {"fiitax": pl.col("fiitax") + pl.col("extra")}}, _single(1970, "", 10_000.0), {}, dict(fiitax=7)),
    ("a changed parameter", {Point.FEDERAL_AGI: _credit, Point.STATE_TAX: _pay_credit}, _single(2024, "MD"), {"parameters": {2024: {CTC: 3000}}}, dict(siitax=-1500)),
    ("the caller's own input column", {Point.STATE_TAXABLE_INCOME: _deduct_gift}, _single(2024, "MD", gift=[2000.0]), {}, dict(siitax=-95)),
    ("no change", {point: lambda d, y, p, c: None for point in Point}, _single(2024, "MD"), {}, dict(agi=0, fiitax=0, siitax=0)),
    ("TAXSIM mode", {Point.STATE_TAX: _add(25)}, _single(2024, "NM"), {"calculation_mode": "taxsim"}, dict(fiitax=0, siitax=25)),
]


@pytest.mark.parametrize(("functions", "frame", "options", "expected"), [c[1:] for c in CHANGES], ids=[c[0] for c in CHANGES])
def test_what_a_function_changes(functions, frame, options, expected) -> None:
    mode = {k: v for k, v in options.items() if k == "calculation_mode"}
    before, after = _calculate(frame, **mode), _calculate(frame, functions, **options)
    changes = {name: after[name][0] - before[name][0] for name in expected}
    assert changes == pytest.approx(expected, abs=0.011)


def _documented(heading: str) -> dict[str, list[tuple[int, int]]]:
    """The states and years a table of the page lists under `heading`."""
    section = PAGE.read_text().split(f"### {heading}\n")[1].split("\n#")[0]
    found: dict[str, list[tuple[int, int]]] = {}
    for states, spans in re.findall(r"^\| ([A-Z, ]+) \| ([^|]+) \|", section, re.M):
        years = [tuple(int(y) for y in re.findall(r"\d{4}", span)) for span in spans.split(",")]
        for state in states.split(", "):
            found[state] = [(y[0], y[-1]) for y in years]
    return found


@pytest.mark.parametrize("years", [range(1977, 1994), range(1994, 2010), range(2010, 2027)], ids=lambda r: str(r[0]))
@pytest.mark.parametrize(("point", "heading"), [("state_agi", "State AGI"), ("state_taxable_income", "State taxable income")])
def test_every_state_and_year_has_the_points(point, heading, years) -> None:
    """A function at either state income point changes the tax in every state and year the page does not list."""
    taxed = [code for code, (module, _) in STATE_CALCULATOR_PATHS.items() if module not in ("no_income_tax", "wa")]
    rows = []
    for year in years:
        scale = 1.04 ** (year - 2022)
        for state in taxed:
            for mstat, primary, spouse in ((1, 90_000, 0), (2, 80_000, 50_000)):
                rows.append(dict(
                    year=year, state=state, mstat=mstat, pwages=primary * scale, swages=spouse * scale, page=40,
                    sage=40 * (mstat - 1), intrec=20_000 * scale, dividends=15_000 * scale,
                ))
    frame = pl.DataFrame(rows)

    def lower(df, year, parameters, context):
        return {context.column: pl.col(context.column) - 200 * 1.04 ** (year - 2022)}

    tax = _calculate(frame)["siitax"] - _calculate(frame, {point: lower})["siitax"]
    found = frame.select("year", "state").with_columns(reached=tax.abs() > 1e-4).group_by("year", "state").agg(pl.col("reached").all())
    documented = _documented(heading)
    for year, state, reached in found.iter_rows():
        listed = any(first <= year <= last for first, last in documented.get(TAXSIM_TO_POSTAL[state], []))
        assert reached != listed, f"{TAXSIM_TO_POSTAL[state]} {year}: {'listed' if listed else 'not listed'} on {PAGE.name}"


def test_the_context_and_parameters_a_function_gets() -> None:
    frame = pl.concat([_single(2024, "MD"), _single(2025, "TX")], how="vertical")
    seen = set()

    def look(df, year, parameters, context):
        assert year == context.year and context.calculation_mode == "statutory"
        assert parameters[CTC] == (9 if year == 2025 else get_parameter(CTC, year))
        assert CTC in parameters and "national/credits.nothing" not in parameters
        assert context.column in df.collect_schema().names()
        seen.add((context.point, context.column, year, context.state, context.state_code))

    _calculate(frame, dict.fromkeys(Point, look), parameters={2025: {CTC: 9}})
    federal = {(p, c, y, None, None) for y in (2024, 2025) for p, c in (
        (Point.FEDERAL_AGI, "agi"), (Point.FEDERAL_TAXABLE_INCOME, "taxable_income"), (Point.FEDERAL_TAX, "fiitax"))}
    assert seen == federal | {
        (Point.STATE_AGI, "md_agi", 2024, "MD", 21), (Point.STATE_TAXABLE_INCOME, "md_taxinc", 2024, "MD", 21),
        (Point.STATE_TAX, "siitax", 2024, "MD", 21), (Point.STATE_TAX, "siitax", 2025, "TX", 44),
    }


@pytest.mark.parametrize("options", [{}, {"idtl": 2}, {"mtr": 11}, {"keep_intermediate": True}, {"year": 2024}, {"batch_rows": 1}], ids=str)
@pytest.mark.parametrize("states", [["MD"], ["MD", "TX", ""]], ids=str)
@pytest.mark.parametrize("year", [1984, 2024])
def test_added_variables_are_returned(options, states, year) -> None:
    """The last value set, on the rows where one was, of any type, beside the calculation's own values."""
    if "year" in options and year != options["year"]:
        pytest.skip("one tax year")
    frame = pl.concat([_single(year, state) for state in states])

    def federal(df, year, parameters, context):
        return {"mine": 1, "label": "text"}

    def state(df, year, parameters, context):
        return {"mine": pl.col("mine") + 1, "only_md": True} if context.state == "MD" else None

    names = ["label", "only_md", "mine", "fica"]
    with pytest.warns(UserWarning, match="nowhere"):
        found = _calculate(frame, {Point.FEDERAL_AGI: federal, Point.STATE_TAX: state}, outputs=[*names, "nowhere"], **options)
    assert found["mine"].to_list() == [2.0 if s == "MD" else 1.0 for s in states]
    assert found["only_md"].to_list() == [True if s == "MD" else None for s in states]
    assert found["label"].to_list() == ["text"] * len(states)
    assert found["nowhere"].to_list() == [0.0] * len(states)
    if not options:
        assert_frame_equal(found.drop("mine", "only_md", "label", "nowhere"), _calculate(frame))


def test_functions_choose_the_python_engine(monkeypatch) -> None:
    monkeypatch.delenv("TAXSIM_PY_ENGINE", raising=False)
    frame = _single(2024, "MD")
    functions = {Point.STATE_TAX: _add(25)}
    assert_frame_equal(calculate_taxes(frame, functions=functions), _calculate(frame, functions))


@pytest.mark.parametrize("options", [{}, {"mtr": 85}, {"idtl": 2}, {"idtl": 2, "taxsim_names": True}, {"year": 2024}, {"calculation_mode": "taxsim"}], ids=str)
def test_a_lazy_frame_is_calculated_in_batches(options, tmp_path, monkeypatch) -> None:
    """In batches of any size, a plan gives what the whole frame does, whichever batch sets a column."""
    monkeypatch.delenv("TAXSIM_PY_ENGINE", raising=False)
    years = [2024] if "year" in options else [2020, 2024]
    frame = pl.concat([random_households(s, y, 2) for y in years for s in (0, 5, 21, 44)]).with_columns(gift=pl.lit(500.0))
    functions = {
        Point.STATE_TAXABLE_INCOME: {"MD": _deduct_gift},
        Point.STATE_TAX: {"CA": lambda d, y, p, c: {"note": "text"} if y in (2020, 2024) else None} if "year" in options else {},
    }
    outputs = ["deducted", "eitc", *(["note"] if "year" in options else [])]
    whole = calculate_taxes(frame, functions=functions, outputs=outputs, **options)
    plan = calculate_taxes(frame.lazy(), functions=functions, outputs=outputs, batch_rows=8 if "calculation_mode" in options else 3, **options)
    assert isinstance(plan, pl.LazyFrame)
    found = plan.collect()
    assert found.schema == plan.collect_schema()
    assert_frame_equal(found.select(whole.columns), whole, check_dtypes=False, abs_tol=1e-6)
    plan.sink_parquet(tmp_path / "taxes.parquet")
    assert_frame_equal(pl.read_parquet(tmp_path / "taxes.parquet"), found)
    assert_frame_equal(plan.filter(pl.col("state") == 21).select("siitax", "deducted").head(2), found.lazy().filter(pl.col("state") == 21).select("siitax", "deducted").head(2))


@pytest.mark.parametrize("options", [{}, {"mtr": 85}, {"idtl": 2, "taxsim_names": True}], ids=str)
def test_functions_by_state_leave_the_rest_to_the_compiled_engine(options, monkeypatch) -> None:
    """The columns, order and values are those of the Python engine for every household."""
    monkeypatch.delenv("TAXSIM_PY_ENGINE", raising=False)
    frame = pl.concat([random_households(s, y, 2) for y in (1984, 2021, 2025) for s in (0, 5, 21, 33, 44)])
    frame = frame.sample(fraction=1, shuffle=True, seed=1).with_columns(gift=pl.lit(300.0))
    functions = {Point.STATE_TAXABLE_INCOME: {"MD": _deduct_gift}, Point.STATE_TAX: {("TX", "NY"): _add(25)}}
    asked = {"functions": functions, "outputs": ["deducted", "eitc", "md_agi"], **options}
    assert_frame_equal(calculate_taxes(frame, **asked), calculate_taxes(frame, engine="python", **asked), abs_tol=0.011)
    fips = {"MD": 24, "TX": 48}
    single = pl.concat([_single(2024, name) for name in fips]).with_columns(state=pl.Series(list(fips.values())))
    change = calculate_taxes(single, state_id_type="fips", functions={"state_tax": {"MD": _add(25)}})["siitax"] - calculate_taxes(single, state_id_type="fips")["siitax"]
    assert change.to_list() == pytest.approx([25, 0], abs=0.01)


def test_a_name_no_function_sets_in_a_lazy_plan(monkeypatch) -> None:
    monkeypatch.delenv("TAXSIM_PY_ENGINE", raising=False)
    with pytest.warns(UserWarning, match="nowhere"):
        plan = calculate_taxes(_single(2024, "MD").lazy(), year=2024, functions={Point.STATE_TAX: _add(1)}, outputs=["nowhere"])
    assert plan.collect()["nowhere"].to_list() == [0.0]


def test_a_change_is_part_of_the_marginal_rate() -> None:
    frame = _single(2024, "TX")
    found = _calculate(frame, {Point.STATE_TAX: lambda d, y, p, c: {"siitax": 0.1 * pl.col("wages")}}, mtr=85)
    assert found["srate"][0] == pytest.approx(10.0, abs=0.01)


def test_functions_that_change_nothing_leave_every_result_alone() -> None:
    frame = pl.concat([random_households(s, y, 3) for y in (1965, 1980, 1995, 2010, 2025) for s in ([0] if y < 1977 else range(52))])
    same = {point: lambda d, y, p, c: {c.column: pl.col(c.column)} for point in Point}
    assert_frame_equal(_calculate(frame, same, idtl=2), _calculate(frame, idtl=2), abs_tol=1e-6)


ERRORS = [
    ("an unknown point", {"state_income": _add(1)}, {}, "Unknown point 'state_income'.*state_agi"),
    ("not a function", {"state_agi": 5}, {}, "must be a function"),
    ("an unknown state", {"state_tax": {"Maryland": _add(1)}}, {}, "'Maryland' is not a state.*'MD'"),
    ("a state without the point", {"state_agi": {"TX": _add(1)}}, {}, "TX has no state_agi, only state_tax"),
    ("a federal point by state", {"federal_tax": {"MD": _add(1)}}, {}, "cannot be given by state"),
    ("a state inside a state", {"state_tax": {"MD": {"VA": _add(1)}}}, {}, "must be a function"),
    ("not a mapping", [_add(1)], {}, "must be {point: function}"),
    ("the Rust engine", {"state_agi": _add(1)}, {"engine": "rust"}, "Python engine only"),
    ("not a dictionary", {"state_tax": lambda d, y, p, c: d}, {}, r"at state_tax \(2024, MD\) must return a dictionary"),
    ("a Series", {"federal_agi": lambda d, y, p, c: {"agi": pl.Series([1.0])}}, {}, r"at federal_agi \(2024\) returned Series for 'agi'"),
    ("an unknown column", {"state_agi": lambda d, y, p, c: {"md_agi": pl.col("nope")}}, {}, r"at state_agi \(2024, MD\).*nope"),
    ("a reserved name", {"state_agi": lambda d, y, p, c: {"__x": 1}}, {}, "reserved"),
]


@pytest.mark.parametrize(("functions", "options", "message"), [e[1:] for e in ERRORS], ids=[e[0] for e in ERRORS])
def test_mistakes_say_what_is_wrong(functions, options, message) -> None:
    with pytest.raises(ValueError, match=re.compile(message, re.S)):
        calculate_taxes(_single(2024, "MD"), functions=functions, **{"engine": "python", **options})
