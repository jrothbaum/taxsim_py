"""`calculate_taxes(parameters=...)`: what a change affects, what is refused, and the parameter list."""

import sys
from pathlib import Path

import polars as pl
import pytest
from polars.testing import assert_frame_equal

from engine_compare import assert_engines_match
from random_households import random_households
from taxsim_py import calculate_taxes, describe_parameter, get_parameter, list_parameters
from taxsim_py.engine import parameters

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_parameter_catalog  # noqa: E402

CTC = "national/credits.child_tax_credit.amount_per_child"
MD_BRACKETS = "states/md.brackets.joint_or_hoh"
FAMILY = dict(mstat=2, depx=2, dep13=2, dep17=2, dep18=2, page=40, sage=40, pwages=90_000.0)
TAXES = ["fiitax", "siitax", "fica"]
STATES = {"md": 21, "ny": 33, "ca": 5, "ar": 4}


def _households(years, states=(21,), **values) -> pl.DataFrame:
    return pl.DataFrame([{**FAMILY, "year": y, "state": s, **values} for y in years for s in states])


# What is changed, on which household, and the change in each year's (federal, state, payroll) tax.
CHANGES = [
    ("child tax credit", {2025: {CTC: 3000}}, {}, {2024: (0, 0, 0), 2025: (-1600, 0, 0), 2026: (0, 0, 0)}),
    (
        "one year of an EITC entry that covers several statuses",
        {2024: {"national/eitc.max_credit.two_children": 7960}},
        dict(pwages=20_000.0, state=0),
        {2023: (0, 0, 0), 2024: (-1000, 0, 0), 2025: (0, 0, 0)},
    ),
    ("payroll tax rate and wage base", {2025: {"national/payroll_tax.oasdi_wage_base": 50_000}}, dict(state=0), {2024: (0, 0, 0), 2025: (0, 0, -4960)}),
    ("two years", {2024: {CTC: 2100}, 2025: {CTC: 2400}}, {}, {2024: (-200, 0, 0), 2025: (-400, 0, 0), 2026: (0, 0, 0)}),
    ("an age limit", {2025: {"national/dependent_ages.child_tax_credit_age": 9}}, dict(age1=6, age2=12, dep13=None, dep17=None, dep18=None, state=0), {2024: (0, 0, 0), 2025: (1700, 0, 0)}),
    # Without the phaseout, the $40,000 cap applies in full: $30,000 more deducted at 35%.
    ("a phaseout rate of zero", {2025: {"national/itemized.salt_phaseout.rate": 0}}, dict(pwages=700_000.0, proptax=40_000.0, mortgage=30_000.0, state=0), {2024: (0, 0, 0), 2025: (-10_500, 0, 0)}),
]
# TAXSIM leaves the employer's payroll tax uncapped, and counts child credit children with its own age limit.
STATUTORY_ONLY = {"payroll tax rate and wage base", "an age limit"}
RUNS = [
    pytest.param(*case, engine, mode, id=f"{name}-{engine}-{mode}")
    for name, *case in CHANGES
    for engine, mode in (("python", "statutory"), ("rust", "statutory"), ("python", "taxsim"))
    if mode == "statutory" or name not in STATUTORY_ONLY
]


@pytest.mark.parametrize(("changes", "household", "expected", "engine", "mode"), RUNS)
def test_a_change_affects_its_own_year_only(changes, household, expected, engine, mode) -> None:
    frame = _households(expected, **household)
    frame = frame.drop([c for c, v in household.items() if v is None])
    found = calculate_taxes(frame, parameters=changes, engine=engine, calculation_mode=mode)
    base = calculate_taxes(frame, engine=engine, calculation_mode=mode)
    for (year, change), before, after in zip(expected.items(), base.to_dicts(), found.to_dicts()):
        assert [after[c] - before[c] for c in TAXES] == pytest.approx(list(change), abs=0.01), year
    assert_frame_equal(calculate_taxes(frame, engine=engine, calculation_mode=mode), base)


def test_tables_can_be_edited_and_lengthened() -> None:
    frame = _households([2025], pwages=2_000_000.0)
    for name in (MD_BRACKETS, "states/ar.low_income_tax_table.married_joint.two_or_more_dependents"):
        table = get_parameter(name, 2025)
        assert_frame_equal(calculate_taxes(frame, parameters={2025: {name: table}}), calculate_taxes(frame))
    table = get_parameter(MD_BRACKETS, 2025)
    new = calculate_taxes(frame, parameters={2025: {MD_BRACKETS: [*table, [1_900_000, table[-1][1] + 0.1]]}})
    assert new["siitax"][0] > calculate_taxes(frame)["siitax"][0]
    assert get_parameter(MD_BRACKETS, 2025) == table


def _changed(value):
    if isinstance(value, bool):
        return not value
    if isinstance(value, (int, float)):
        return value * 1.07
    return [_changed(v) for v in value] if isinstance(value, list) else value


@pytest.mark.parametrize("lazy", [False, True])
def test_engines_agree_with_every_parameter_changed(lazy) -> None:
    years = (1965, 1980, 1990, 2003, 2012, 2020, 2023, 2025, 2026)
    frame = pl.concat(
        random_households(state, year, 4, 1) for year in years for state in (range(52) if year >= 1977 else [0])
    )
    changes = {
        year: {
            name: _changed(value) for prefix in parameters.prefixes()
            for name, value in parameters.values_at(prefix, year).items() if year in parameters.years_read(name, "statutory")
        }
        for year in years
    }
    expected = calculate_taxes(frame, parameters=changes, engine="python", idtl=2)
    found = calculate_taxes(frame.lazy() if lazy else frame, parameters=changes, engine="rust", idtl=2)
    assert_engines_match(expected, found.collect() if lazy else found)


# What is asked, in which mode, and what the message must say.
ERRORS = [
    ({2025: {"national/credits.child_tax_credit.amount_per_chld": 1}}, "statutory", "Did you mean .*amount_per_child"),
    ({2025: {"national/credit.child_tax_credit": 1}}, "statutory", "Did you mean national/credits"),
    ({2025: {"states/zz.brackets": 1}}, "statutory", "no parameter file 'states/zz'"),
    ({2025: {"national/credits.child_tax_credit": 1}}, "statutory", "group of parameters.*amount_per_child"),
    ({2025: {"national/income_tax.bubble_surtax_rate": 0.1}}, "statutory", "not used in 2025; it is used in 1988-1990"),
    ({2025: {"states/ia.brackets": [[0, 0.05]]}}, "statutory", "not used in 2025; it is used in 1977-2022"),
    ({2025: {"states/ar.taxsim_rate_table": 1}}, "statutory", "only with calculation_mode='taxsim'|not used|Unknown"),
    ({2026: {"national/itemized.salt_cap": 1}}, "taxsim", "national/itemized.taxsim_salt_cap"),
    ({2025: {CTC: "3000"}}, "statutory", "must be a number"),
    ({2025: {CTC: None}}, "statutory", "must be a number"),
    ({2025: {CTC: [3000]}}, "statutory", "must be a number"),
    ({2025: {CTC: float("nan")}}, "statutory", "must be a number"),
    ({2025: {MD_BRACKETS: 0.05}}, "statutory", "must be a list"),
    ({2025: {MD_BRACKETS: [[0, 0.02, 1]]}}, "statutory", "must have rows of 2 values"),
    ({2025: {MD_BRACKETS: [[1000, 0.02], [0, 0.03]]}}, "statutory", "first column must increase"),
    ({1950: {CTC: 1}}, "statutory", "outside the years of law"),
    ({CTC: {2025: 1}}, "statutory", "year: {name: value}"),
    ({2025: CTC}, "statutory", "year: {name: value}"),
]


@pytest.mark.parametrize(("changes", "mode", "message"), ERRORS, ids=[e[2][:40] for e in ERRORS])
def test_mistakes_raise(changes, mode, message) -> None:
    engine = "python" if mode == "taxsim" else "rust"
    with pytest.raises(ValueError, match=message):
        calculate_taxes(_households([2025]), parameters=changes, calculation_mode=mode, engine=engine)


def test_list_parameters() -> None:
    found = list_parameters(2025, state="federal", search="child tax credit")
    assert CTC in found["name"].to_list()
    assert not list_parameters(2025)["name"].str.contains("taxsim_").any()
    assert list_parameters(2025, calculation_mode="taxsim")["name"].str.contains("taxsim_").any()
    assert set(list_parameters(2025, state="MD")["name"].str.split(".").list.first()) == {"states/md"}
    with pytest.raises(ValueError, match="Unknown state"):
        list_parameters(2025, state="zz")


def test_describe_parameter() -> None:
    about = describe_parameter(CTC)
    assert about["values"][2025] == get_parameter(CTC, 2025) == 2200
    assert about["description"] and about["source"] and about["years"]
    with pytest.raises(ValueError, match="Did you mean"):
        describe_parameter(CTC[:-1])


@pytest.mark.parametrize("year", [1965, 1980, 1995, 2010, 2025, 2026])
def test_every_parameter_is_described(year) -> None:
    of_files = [parameters.about_file(prefix)["description"] for prefix in parameters.prefixes()]
    listed = list_parameters(year)
    assert listed.filter(pl.col("description").is_in(["", *of_files]))["name"].to_list() == []


def test_descriptions_name_parameters_that_exist() -> None:
    names = {n for prefix in parameters.prefixes() for y in build_parameter_catalog.YEARS for n in parameters.values_at(prefix, y)}
    groups = {".".join(n.split(".")[:i]) for n in names for i in range(1, n.count(".") + 2)}

    def described(node, path):
        yield path
        for key, child in node.items():
            if isinstance(child, dict) and key not in ("description", "unit", "source"):
                yield from described(child, f"{path}.{key}")

    for prefix in parameters.prefixes():
        assert [n for n in described(parameters._descriptions(prefix), prefix) if n not in groups] == []


@pytest.mark.parametrize("mode", ["statutory", "taxsim"])
def test_catalog_is_current(mode) -> None:
    years = [1985, 2026]
    read = build_parameter_catalog.parameters_read(years, mode)
    for year in years:
        found = {n for n, ys in read.items() if year in ys and not build_parameter_catalog._superseded(n, year, mode)}
        listed = {n for n in parameters.catalog() if year in parameters.years_read(n, mode)}
        assert found == listed, f"{year}: rerun scripts/build_parameter_catalog.py"


def test_pages_are_current() -> None:
    stale = [p.name for p, text in build_parameter_catalog.pages().items() if not p.exists() or p.read_text() != text]
    assert stale == [], "rerun scripts/build_parameter_catalog.py --pages-only"
