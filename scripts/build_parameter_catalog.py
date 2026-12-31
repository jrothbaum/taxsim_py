"""Build the catalog of parameters `calculate_taxes(parameters=...)` can change, and its pages.

Runs the Python engine in both calculation modes for the federal calculation in every
year from 1960 and for every state in every year from 1977, and records which entries
of the parameter files each year's calculations read. Writes

- `src/taxsim_py/parameter_catalog.yaml`, each parameter's years, and
- `docs/parameters/`, a page of federal parameters and one for each state, with the
  descriptions of `src/taxsim_py/parameter_descriptions/` or, where it has none, the
  parameter files' own comments.

Rerun after a change to a parameter's name or years, or to which ones a calculator reads:

    .venv/bin/python scripts/build_parameter_catalog.py

After editing only values or descriptions, rebuild just the pages:

    .venv/bin/python scripts/build_parameter_catalog.py --pages-only
"""

from __future__ import annotations

import os
import sys
from collections import defaultdict
from collections.abc import Iterable
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

os.environ["TAXSIM_PY_ENGINE"] = "python"
os.environ.setdefault("POLARS_MAX_THREADS", "4")

import polars as pl

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from taxsim_py import api, calculate_taxes  # noqa: E402
from taxsim_py.calculators.states import STATE_CALCULATOR_PATHS  # noqa: E402
from taxsim_py.engine import parameters  # noqa: E402
from taxsim_py.engine.schema import PARAMETERS_ROOT, YearParams, read_yaml  # noqa: E402

PAGES = ROOT / "docs" / "parameters"
MODES = ("statutory", "taxsim")
YEARS = range(parameters.FIRST_YEAR, parameters.LAST_YEAR + 1)
FIRST_STATE_YEAR = 1977
# Read while preparing the inputs, across years rather than for one.
AGE_LIMITS = "national/dependent_ages"

# Parameters (or groups) a calculator still reads after a later rule replaced them, so that
# changing them does nothing, and the first year that is so. One that another parameter can
# bring back into use, such as `conforms_to_federal_standard_deduction`, is not listed.
SUPERSEDED = {
    "states/dc.property_credit_rent_share": 2022,
    "states/ia.bracket_inflation": 2023,
    "states/ia.brackets": 2023,
    "states/ia.itemized_limitation_index": 2020,
    "states/ia.itemized_limitation_threshold": 2020,
    "states/ia.pension_exclusion": 2022,
    "states/id.building_fund_limit_aged": 2022,
    "states/id.building_fund_tax.limit": 2022,
    "states/ks.itemized_scaling": 2021,
    "states/ks.personal_exemption": 2024,
    "states/ky.itemized_limitation_threshold": 2018,
    "states/la.dependent_credit_rate": 2022,
    "states/md.standard_deduction_rate": 2025,
    "states/me.eitc_rate": 2022,
    "states/mi.pension_exclusion_per_taxpayer": 2023,
    "states/mi.senior_investment_deduction_per_taxpayer": 2023,
    "states/mn.exemption_phaseout_rate": 2022,
    "states/mn.exemption_phaseout_step": 2022,
    "states/mn.itemized_phaseout_max_share": 2022,
    "states/mn.itemized_phaseout_rate": 2022,
    "states/mn.phaseout_inflation": 2022,
    "states/mn.phaseout_multiplier": 2022,
    "states/mn.phaseout_threshold_base": 2022,
    "states/mt.joint_split_itemized_share": 2024,
    "states/mt.joint_split_other_income_share": 2024,
    "states/mt.retirement_exclusion_income_start": 2024,
    "states/mt.retirement_exclusion_inflation": 2024,
    "states/mt.retirement_exclusion_max": 2024,
    "states/mt.retirement_exclusion_per_taxpayer": 2024,
    "states/mt.retirement_exclusion_phaseout_rate": 2024,
    "states/ny.family_adjustment_rates": 2010,
    "states/pa.forgiveness_phaseout": 2022,
    "states/sc.retirement_deduction_aged_per_taxpayer": 1999,
    "states/vt.child_care_refundable_agi": 2022,
    "states/vt.child_care_refundable_rate": 2022,
    "states/wv.family_credit_full_share": 2022,
    "states/wv.family_credit_phaseout_points": 2022,
}
# Those that TAXSIM mode goes on using.
SUPERSEDED_BY_STATUTE = {
    "states/mi.pension_exclusion_per_taxpayer",
    "states/mi.senior_investment_deduction_per_taxpayer",
    "states/mn.exemption_phaseout_rate",
    "states/mn.exemption_phaseout_step",
    "states/wv.family_credit_full_share",
    "states/wv.family_credit_phaseout_points",
}


class _Read(dict):
    """A parameter group that reports each value read from it."""

    def __init__(self, items: dict, path: tuple[str, ...], report) -> None:
        super().__init__(items)
        self._path, self._report = path, report

    def __getitem__(self, key):
        value = super().__getitem__(key)
        if not isinstance(value, _Read) and value is not None:
            self._report((*self._path, str(key)))
        return value

    def __iter__(self):
        # Defined so that unpacking a group reads it through `__getitem__`.
        return super().__iter__()

    def get(self, key, default=None):
        return self[key] if key in self else default

    def items(self):
        return [(key, self[key]) for key in self]

    def values(self):
        return [self[key] for key in self]


def _recording(node, year: int, path: tuple[str, ...], report):
    """`node` with its groups made `_Read`; a year table reports only its value for `year` itself."""
    if parameters._is_year_table(node):
        value = parameters._in_effect(node, year)
        if value is None:
            return node
        table = _Read(node, path[:-1], lambda read: report(path) if read[-1] == str(year) else None)
        dict.__setitem__(table, year, _recording(value, year, path, report))
        return table
    if isinstance(node, dict):
        return _Read({k: _recording(v, year, (*path, str(k)), report) for k, v in node.items()}, path, report)
    return node


class _Recorder:
    """Stands in for a caller's overrides: the unchanged law, reporting what is read."""

    def __init__(self) -> None:
        self.read: dict[str, set[int]] = defaultdict(set)

    def entries(self, year: int) -> dict[str, dict]:
        found = {}
        for prefix in parameters.prefixes():
            def report(path: tuple[str, ...], prefix: str = prefix) -> None:
                self.read[".".join((prefix, *path))].add(year)

            file = parameters._file(prefix)
            tree = {k: v for k, v in read_yaml(PARAMETERS_ROOT / file).items() if k not in parameters._BOOKKEEPING}
            found[file] = _recording(tree, year, (), report)
        return found

    def by_year(self, file: str) -> dict:
        return {}


def _in_effect_unrecorded(self: YearParams, key: str) -> bool:
    """`YearParams.in_effect`, which asks whether a provision exists without using its value."""
    by_year = self.params[key]
    started = [year for year in dict.keys(by_year) if year <= self.year]
    return bool(started) and dict.__getitem__(by_year, max(started)) is not None


def parameters_read(years: Iterable[int], mode: str) -> dict[str, set[int]]:
    """Each parameter's years, among `years`, in which a calculation in `mode` reads it."""
    states = [0, *STATE_CALCULATOR_PATHS]
    rows = [(y, s) for y in years for s in (states if y >= FIRST_STATE_YEAR else [0])]
    households = pl.DataFrame(rows, schema=["year", "state"], orient="row").with_columns(
        mstat=2, depx=1, page=45, sage=45, pwages=40_000.0, swages=20_000.0
    )
    recorder = _Recorder()
    originals = api.ParameterOverrides, YearParams.in_effect
    api.ParameterOverrides = lambda changes, behavior: recorder
    YearParams.in_effect = _in_effect_unrecorded
    try:
        calculate_taxes(households, idtl=2, calculation_mode=mode)
    finally:
        api.ParameterOverrides, YearParams.in_effect = originals
    for year in years:
        for name in parameters.values_at(AGE_LIMITS, year):
            recorder.read[name].add(year)
    # Only whole parameters: a group read as such has its values recorded one by one.
    return {
        name: {y for y in found if name in parameters.values_at(name.split(".")[0], y)}
        for name, found in recorder.read.items()
    }


def _superseded(name: str, year: int, mode: str) -> bool:
    return any(
        year >= first and (name == entry or name.startswith(f"{entry}."))
        and (mode == "statutory" or entry not in SUPERSEDED_BY_STATUTE)
        for entry, first in SUPERSEDED.items()
    )


def catalog(years: Iterable[int]) -> dict[str, dict[str, tuple[int, ...]]]:
    """{parameter: {mode: years read}} in the order of the parameter files."""
    years = list(years)
    # Every fourth year in each of four processes, which share the machine's threads.
    parts = [(years[start::4], mode) for mode in MODES for start in range(4) if years[start::4]]
    read: dict[str, dict[str, set[int]]] = {mode: defaultdict(set) for mode in MODES}
    with ProcessPoolExecutor(4, mp_context=get_context("spawn")) as pool:
        for (_, mode), found in zip(parts, pool.map(parameters_read, *zip(*parts))):
            for name, found_years in found.items():
                read[mode][name] |= {year for year in found_years if not _superseded(name, year, mode)}
    names = dict.fromkeys(n for prefix in parameters.prefixes() for y in YEARS for n in parameters.values_at(prefix, y))
    found = {name: {mode: tuple(sorted(read[mode].get(name, ()))) for mode in MODES} for name in names}
    return {name: modes for name, modes in found.items() if any(modes.values())}


def write_catalog(found: dict[str, dict[str, tuple[int, ...]]]) -> None:
    lines = [
        "# Generated by scripts/build_parameter_catalog.py: the years in which a calculation reads each",
        "# parameter, for both calculation modes or by mode.",
    ]
    for name, modes in found.items():
        ranges = {mode: parameters.year_ranges(years) for mode, years in modes.items()}
        same = ranges["statutory"] == ranges["taxsim"]
        text = f"'{ranges['taxsim']}'" if same else "{" + ", ".join(f"{m}: '{r}'" for m, r in ranges.items() if r) + "}"
        lines.append(f"{name}: {text}")
    parameters.CATALOG_PATH.write_text("\n".join(lines) + "\n")
    parameters.catalog.cache_clear()


def _cell(text: str, limit: int = 0) -> str:
    text = text.replace("|", "\\|")
    return f"{text[:limit]}..." if limit and len(text) > limit else text


def _page(title: str, prefixes: list[str]) -> str:
    """One area's parameters: those of statutory mode, with the value of their last year."""
    parts = [f"# {title}", "", "See [Changing the law](index.md) for how to use these names.", ""]
    for prefix in prefixes:
        rows = []
        for name in parameters.catalog():
            years = parameters.years_read(name, "statutory") if name.startswith(f"{prefix}.") else ()
            if not years:
                continue
            about = parameters.described(name, years[-1])
            value = parameters.as_text(parameters.values_at(prefix, years[-1])[name])
            rows.append(
                f"| `{name.removeprefix(prefix + '.')}` | {_cell(about['description'])} | {_cell(about['unit'])} "
                f"| {parameters.year_ranges(years)} | {_cell(value, 60)} | {_cell(about['source'] if about['source_from'] != 'file' else '')} |"
            )
        if not rows:
            continue
        about = parameters.about_file(prefix)
        parts += [
            f"## `{prefix}`", "", about["description"], "", *([f"Source: {about['source']}", ""] if about["source"] else []),
            "| Name | Description | Unit | Years | Value in the last year | Source |", "|---|---|---|---|---|---|", *rows, "",
        ]
    return "\n".join(parts)


def pages() -> dict[Path, str]:
    """Every generated page and its text."""
    national = [p for p in parameters.prefixes() if p.startswith("national/")]
    found = {PAGES / "federal.md": _page("Federal parameters", national)}
    for prefix in parameters.prefixes():
        if prefix.startswith("states/"):
            state = prefix.split("/")[1]
            found[PAGES / f"{state}.md"] = _page(f"{state.upper()} parameters", [prefix])
    return found


if __name__ == "__main__":
    if "--pages-only" not in sys.argv:
        write_catalog(catalog(YEARS))
    for path, text in pages().items():
        path.write_text(text)
