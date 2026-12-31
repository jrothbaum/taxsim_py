"""The calculated values `calculate_taxes(outputs=...)` can return by name.

`variables.yaml` lists them, federal and by state, with the years each is set;
`scripts/build_variable_catalog.py` writes it from the Python engine.
"""

from __future__ import annotations

import warnings
from collections.abc import Sequence
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

import polars as pl

from taxsim_py.calculators.states import STATE_CALCULATOR_PATHS
from taxsim_py.engine.detail import DETAIL_NAME_TO_TAXSIM
from taxsim_py.engine.schema import load_yaml

CATALOG_PATH = Path(__file__).resolve().parents[1] / "variables.yaml"


@lru_cache(maxsize=1)
def catalog() -> dict:
    """The catalog: `federal`, `state_worksheet` and `states` (by state), each name to its years."""
    return load_yaml(CATALOG_PATH)


@lru_cache(maxsize=1)
def calculated_names() -> frozenset[str]:
    """Every name a calculation sets in some state or year."""
    data = catalog()
    names = {*data["federal"], *data["state_worksheet"]}
    for values in data["states"].values():
        names.update(values)
    return frozenset(names)


def _years(spans: str) -> list[int]:
    years = []
    for span in spans.split(","):
        first, _, last = span.strip().partition("-")
        years.extend(range(int(first), int(last or first) + 1))
    return years


@lru_cache(maxsize=None)
def where_set(name: str) -> tuple[tuple[int, ...], tuple[int, ...] | None]:
    """The years a value is set in, and the TAXSIM codes of the states that set it (None: any)."""
    data = catalog()
    for section in ("federal", "state_worksheet"):
        if name in data[section]:
            return tuple(_years(data[section][name])), None
    for module, values in data["states"].items():
        if name in values:
            codes = tuple(
                code for code, (path, _) in STATE_CALCULATOR_PATHS.items() if path.rstrip("_") == module
            )
            return tuple(_years(values[name])), codes
    raise KeyError(name)


def reported(name: str, value: pl.Expr, year: pl.Expr, state: pl.Expr) -> pl.Expr:
    """`value` as a number on the rows whose calculation sets it (by year and state), else 0."""
    years, states = where_set(name)
    applies = year.is_in(list(years))
    if states is not None:
        applies = applies & state.is_in(list(states))
    return pl.when(applies).then(value.cast(pl.Float64).fill_null(0.0)).otherwise(0.0).alias(name)


@dataclass(frozen=True)
class Requested:
    """Requested outputs, sorted by where they come from.

    `calculated` are calculation values; `detail` maps a detailed-output line's
    name to the column it is returned as (its own name or its TAXSIM label);
    `unknown` are names nothing sets, returned as 0. `columns` are the columns
    returned, in the order asked.
    """

    calculated: tuple[str, ...] = ()
    detail: dict[str, str] = field(default_factory=dict)
    unknown: tuple[str, ...] = ()
    columns: tuple[str, ...] = ()


def requested_outputs(outputs: Sequence[str], already: Sequence[str]) -> Requested:
    """Sort `outputs` by source.

    Names in `already` (inputs and default outputs) are dropped: they are returned anyway.
    """
    if isinstance(outputs, str):
        raise TypeError("outputs must be a list of names, not a string")
    label_to_line = {label: name for name, label in DETAIL_NAME_TO_TAXSIM.items()}
    calculated, detail, unknown = [], {}, []
    for name in dict.fromkeys(outputs):
        if name in already:
            continue
        if name in DETAIL_NAME_TO_TAXSIM:
            detail[name] = name
        elif name in label_to_line:
            detail[label_to_line[name]] = name
        elif name in calculated_names():
            calculated.append(name)
        else:
            unknown.append(name)
    columns = tuple(name for name in dict.fromkeys(outputs) if name not in already)
    return Requested(tuple(calculated), detail, tuple(unknown), columns)


def warn_unknown(names: Sequence[str]) -> None:
    """Warn about requested outputs that nothing calculates."""
    if names:
        warnings.warn(
            f"No calculation sets {list(names)}; returned as 0. The names available are in "
            "taxsim_py/variables.yaml and on the Calculated values page.",
            stacklevel=3,
        )
