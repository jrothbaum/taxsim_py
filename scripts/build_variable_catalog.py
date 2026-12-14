"""Build the catalog of values `calculate_taxes(outputs=...)` can return, and its page.

Runs the Python engine (statutory mode) for the federal calculation in every year
from 1960 and for every state in every year from 1977, on seeded random households,
and records which calculated columns each one creates in which years. Inputs, the
columns input preparation adds, the standard outputs (returned anyway) and text columns
are left out. Writes

- `src/taxsim_py/variables.yaml`, read by `calculate_taxes` to recognize names, and
- `docs/variables.md`, the page listing them, with each value's description from
  `src/taxsim_py/variable_descriptions.yaml` (written by hand).

Rerun after a change that adds, removes or renames a calculated column:

    .venv/bin/python scripts/build_variable_catalog.py

After editing only the descriptions, rebuild just the page from the current catalog:

    .venv/bin/python scripts/build_variable_catalog.py --page-only
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

os.environ["TAXSIM_PY_ENGINE"] = "python"

import polars as pl
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from random_households import random_households  # noqa: E402
from taxsim_py import calculate_taxes  # noqa: E402
from taxsim_py.api import LAST_SUPPORTED_YEAR, OUTPUT_COLUMNS  # noqa: E402
from taxsim_py.calculators.states import STATE_CALCULATOR_PATHS  # noqa: E402
from taxsim_py.engine.detail import FEDERAL_DETAIL, STATE_DETAIL, STATE_DETAIL_SOURCES  # noqa: E402
from taxsim_py.engine.inputs import (  # noqa: E402
    OPTIONAL_CHILD_COUNT_INPUTS,
    TAXSIM_INPUTS,
)

CATALOG = ROOT / "src" / "taxsim_py" / "variables.yaml"
PAGE = ROOT / "docs" / "variables.md"
DESCRIPTIONS = ROOT / "src" / "taxsim_py" / "variable_descriptions.yaml"
FIRST_FEDERAL_YEAR = 1960
FIRST_STATE_YEAR = 1977
ROWS = 40
# Columns that are inputs, input preparation or the standard outputs (returned anyway).
NOT_CALCULATED = {
    *TAXSIM_INPUTS, *OUTPUT_COLUMNS, *OPTIONAL_CHILD_COUNT_INPUTS, "charity_cash", "taxsim_id",
    "child_ages_given", "children_under_17", "children_under_18", "children_under_19", "original_proptax",
}
WORKSHEET = set(STATE_DETAIL_SOURCES.values())


def _years_present(frame: pl.DataFrame, columns: list[str]) -> dict[str, list[int]]:
    """Each numeric or yes/no column and the years in which the calculation set it."""
    found = {}
    for name in columns:
        dtype = frame.schema[name]
        if name in NOT_CALCULATED or name.startswith("__") or not (dtype.is_numeric() or dtype == pl.Boolean):
            continue
        years = frame.filter(pl.col(name).is_not_null()).get_column("year").unique().sort().to_list()
        if years:
            found[name] = years
    return found


def _calculated(state: int, years: range) -> dict[str, list[int]]:
    frame = pl.concat(
        [random_households(state, year, ROWS) for year in years], how="diagonal_relaxed"
    ).with_row_index("taxsim_id", offset=1)
    result = calculate_taxes(frame, calculation_mode="statutory", keep_intermediate=True)
    return _years_present(result, [c for c in result.columns if c not in frame.columns])


def _ranges(years: list[int]) -> str:
    spans, start = [], years[0]
    for previous, year in zip(years, [*years[1:], None]):
        if year != previous + 1:
            spans.append(f"{start}" if start == previous else f"{start}-{previous}")
            start = year
    return ", ".join(spans)


def build() -> dict:
    federal_years = range(FIRST_FEDERAL_YEAR, LAST_SUPPORTED_YEAR + 1)
    federal = _calculated(0, federal_years)
    print(f"federal: {len(federal)} values", flush=True)
    states = {}
    worksheet: dict[str, set[int]] = {}
    for code, (module, _) in sorted(STATE_CALCULATOR_PATHS.items()):
        if code == 0 or module == "no_income_tax":
            continue
        found = _calculated(code, range(FIRST_STATE_YEAR, LAST_SUPPORTED_YEAR + 1))
        own = {}
        for name, years in found.items():
            if name in WORKSHEET:
                worksheet.setdefault(name, set()).update(years)
            elif name not in federal:
                own[name] = _ranges(years)
        states[module.rstrip("_")] = dict(sorted(own.items()))
        print(f"{module}: {len(own)} values", flush=True)
    return {
        "federal": {name: _ranges(years) for name, years in sorted(federal.items())},
        "state_worksheet": {name: _ranges(sorted(years)) for name, years in sorted(worksheet.items())},
        "states": states,
    }


EXAMPLE = [
    "## Example",
    "",
    "A married couple with two children and $24,000 of wages in 2024, once in New York",
    "(state 33) and once in California (state 5), asking for the federal EITC and three",
    "New York values:",
    "",
    "```python",
    "import polars as pl",
    "from taxsim_py import calculate_taxes",
    "",
    "households = pl.DataFrame({",
    '    "taxsim_id": [1, 2], "year": [2024, 2024], "state": [33, 5],',
    '    "mstat": [2, 2], "depx": [2, 2], "age1": [6, 6], "age2": [9, 9],',
    '    "pwages": [24000.0, 24000.0],',
    "})",
    'result = calculate_taxes(households, outputs=["eitc", "ny_agi", "ny_taxinc", "ny_eitc"])',
    'result.select("taxsim_id", "state", "siitax", "eitc", "ny_agi", "ny_taxinc", "ny_eitc")',
    "```",
    "",
    "| taxsim_id | state | siitax | eitc | ny_agi | ny_taxinc | ny_eitc |",
    "|---|---|---|---|---|---|---|",
    "| 1 | 33 | -2510.00 | 6960.00 | 24000.00 | 5950.00 | 6960.00 |",
    "| 2 | 5 | -333.42 | 6960.00 | 0.00 | 0.00 | 0.00 |",
    "",
    "The requested columns come back beside the usual outputs (`siitax` here). The",
    "New York household has its New York AGI, its taxable income ($24,000 less the",
    "$16,050 standard deduction and two $1,000 dependent exemptions) and the federal",
    "EITC that New York's credit is based on; the California household has 0 in the",
    "New York columns, since its calculation does not set them.",
    "",
]


def _table(values: dict[str, str], descriptions: dict[str, str]) -> list[str]:
    return [
        "| Name | Years | Meaning |",
        "|---|---|---|",
        *(f"| `{name}` | {years} | {descriptions.get(name, '')} |" for name, years in values.items()),
    ]


def page(catalog: dict, descriptions: dict) -> str:
    lines = [
        "# Calculated values",
        "",
        "Every value below can be requested by name with `calculate_taxes(..., outputs=[...])`,",
        "in either engine; it is returned beside the default outputs. A value is 0 on rows",
        "whose calculation does not set it: another state's value, or a year outside those",
        "listed. A name that is not on this page gives a warning and a column of 0.",
        "",
        "The names are the calculation's own working names. Dollar amounts are in the law",
        "year's dollars, as the calculation holds them; yes/no values are 1 or 0. The",
        "detailed outputs (`idtl=2`, see [Outputs](outputs.md)) can be requested by name too.",
        "",
        *EXAMPLE,
        "## Detailed outputs",
        "",
        "| Name | TAXSIM label |",
        "|---|---|",
        *(f"| `{line.name}` | `{line.taxsim}` |" for line in (*FEDERAL_DETAIL, *STATE_DETAIL)),
        "",
        "## Federal",
        "",
        *_table(catalog["federal"], descriptions["federal"]),
        "",
        "## State worksheet",
        "",
        "Set by the states whose law has the item; the years are those in which any state sets it.",
        "",
        *_table(catalog["state_worksheet"], descriptions["state_worksheet"]),
        "",
        "## By state",
        "",
    ]
    for state, values in catalog["states"].items():
        lines += [f"### {state.upper()}", ""]
        if values:
            lines += [*_table(values, descriptions["states"].get(state) or {}), ""]
        else:
            lines += ["No values beyond the state worksheet.", ""]
    return "\n".join(lines)


def main() -> None:
    descriptions = yaml.safe_load(DESCRIPTIONS.read_text())
    if "--page-only" in sys.argv[1:]:
        PAGE.write_text(page(yaml.safe_load(CATALOG.read_text()), descriptions))
        print(f"wrote {PAGE.relative_to(ROOT)}")
        return
    catalog = build()
    header = "# Generated by scripts/build_variable_catalog.py: the calculated values and their years.\n"
    CATALOG.write_text(header + yaml.safe_dump(catalog, sort_keys=False, width=120))
    PAGE.write_text(page(catalog, descriptions))
    print(f"wrote {CATALOG.relative_to(ROOT)} and {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
