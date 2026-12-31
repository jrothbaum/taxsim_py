"""Names, values and descriptions of the tax-law parameters, and a caller's changes to them.

A parameter's name is its file, then its place in the file without the years:
`national/credits.child_tax_credit.amount_per_child` or `states/md.brackets`.
"""

from __future__ import annotations

import copy
import difflib
import json
import math
import re
from collections.abc import Iterator, Mapping
from functools import lru_cache
from pathlib import Path
from typing import Any

import polars as pl

from taxsim_py.behavior import BehaviorProfile, CalculationMode
from taxsim_py.engine.schema import PARAMETERS_ROOT, is_year_keyed, read_yaml

CATALOG_PATH = Path(__file__).resolve().parents[1] / "parameter_catalog.yaml"
DESCRIPTIONS_ROOT = Path(__file__).resolve().parents[1] / "parameter_descriptions"
FIRST_YEAR = 1960
LAST_YEAR = int(read_yaml(PARAMETERS_ROOT / "national" / "income_tax.yaml")["law_coded_through"])
# What the files record about themselves rather than the law.
_BOOKKEEPING = frozenset({"law_coded_through", "lastat", "first_year", "last_coefficient_year"})
_TAXSIM_PREFIX = "taxsim_"
_MODES = tuple(mode.value for mode in CalculationMode)
_DESCRIPTION_KEYS = ("description", "unit", "source")
# Where a comment turns from the law to its source: "Source 2024-2025: ..."
_SOURCE_NOTE = re.compile(r"(?:^|(?<=[.;] ))Sources? ?(?=[\d:]|for \d):?")


def _file(prefix: str) -> str:
    """The parameter file a name's first part refers to."""
    return f"{prefix}/income_tax.yaml" if prefix.startswith("states/") else f"{prefix}.yaml"


@lru_cache(maxsize=1)
def prefixes() -> tuple[str, ...]:
    """The first part of every parameter name: `national/...`, then `states/xx`."""
    national = sorted(f"national/{p.stem}" for p in (PARAMETERS_ROOT / "national").glob("*.yaml"))
    states = sorted(f"states/{p.parent.name}" for p in (PARAMETERS_ROOT / "states").glob("*/income_tax.yaml"))
    return (*national, *states)


def _is_year_table(node: Any) -> bool:
    """Whether a mapping is keyed by year (integer keys can also be state codes)."""
    return is_year_keyed(node) and min(node) >= FIRST_YEAR


def _in_effect(table: Mapping[int, Any], year: int) -> Any:
    """A year table's value at `year`, or None where the provision is not in effect."""
    started = [y for y in table if y <= year]
    return table[max(started)] if started else None


def _walk(node: Any, year: int, path: tuple[str, ...] = ()) -> Iterator[tuple[str, Any]]:
    """Each parameter in effect at `year` below `node`: its dotted path and value."""
    if _is_year_table(node):
        node = _in_effect(node, year)
    if isinstance(node, Mapping):
        for key, child in node.items():
            yield from _walk(child, year, (*path, str(key)))
    elif node is not None:
        yield ".".join(path), node


def _number(value: Any) -> float | None:
    """`value` as a number, or None."""
    if isinstance(value, bool) or value is None:
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(number) else number


def _as_numbers(node: Any) -> Any:
    """The tree with numbers YAML read as text (1e+20) made numbers."""
    if isinstance(node, Mapping):
        return {k: _as_numbers(v) for k, v in node.items()}
    if isinstance(node, list):
        return [_as_numbers(v) for v in node]
    number = _number(node) if isinstance(node, str) else None
    return node if number is None else number


@lru_cache(maxsize=None)
def values_at(prefix: str, year: int) -> dict[str, Any]:
    """The parameters of one file in effect at `year`, by full name."""
    entries = {k: v for k, v in read_yaml(PARAMETERS_ROOT / _file(prefix)).items() if k not in _BOOKKEEPING}
    return {f"{prefix}.{path}": _as_numbers(value) for path, value in _walk(entries, year)}


@lru_cache(maxsize=1)
def catalog() -> dict[str, dict[str, tuple[int, ...]]]:
    """Every parameter a calculation reads, with the years it is read in, by calculation mode."""
    def years(ranges: str) -> tuple[int, ...]:
        bounds = [part.split("-") for part in ranges.split(", ") if part]
        return tuple(year for part in bounds for year in range(int(part[0]), int(part[-1]) + 1))

    return {
        name: {mode: years(read.get(mode, "") if isinstance(read, Mapping) else read) for mode in _MODES}
        for name, read in read_yaml(CATALOG_PATH).items()
    }


def years_read(name: str, mode: str) -> tuple[int, ...]:
    """The years in which a calculation in `mode` reads the parameter."""
    return catalog().get(name, {}).get(mode, ())


def _read_in(prefix: str, year: int, mode: str) -> list[str]:
    """The parameters of a file that calculations of `year` in `mode` read."""
    return [name for name in values_at(prefix, year) if year in years_read(name, mode)]


def year_ranges(years: tuple[int, ...]) -> str:
    """Years as text: `1992-1994, 2008-2026`."""
    ranges: list[list[int]] = []
    for year in years:
        if ranges and year == ranges[-1][1] + 1:
            ranges[-1][1] = year
        else:
            ranges.append([year, year])
    return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in ranges)


def _checked_name(name: str, year: int, mode: str) -> None:
    """Raise unless calculations of `year` in `mode` read the parameter `name`."""
    if not isinstance(name, str):
        raise ValueError(f"A parameter name must be text, not {name!r}")
    prefix = name.split(".")[0]
    if prefix not in prefixes():
        close = difflib.get_close_matches(prefix, prefixes(), n=3)
        hint = f" Did you mean {' or '.join(close)}?" if close else " Names start with national/... or states/xx."
        raise ValueError(f"Unknown parameter {name!r}: there is no parameter file {prefix!r}.{hint}")
    if year in years_read(name, mode):
        return
    names = _read_in(prefix, year, mode)
    below = [n[len(name) + 1:] for n in names if n.startswith(f"{name}.")]
    if below:
        raise ValueError(f"{name!r} is a group of parameters in {year}; name one of them: {', '.join(below)}")
    if name in catalog():
        other = next(m for m in _MODES if m != mode)
        law = name.replace(_TAXSIM_PREFIX, "")
        own = f"{prefix}.{_TAXSIM_PREFIX}{name[len(prefix) + 1:]}"
        related = [n for n in (law, own) if n != name and n in names]
        hint = f" Did you mean {related[0]!r}?" if related else ""
        if year in years_read(name, other):
            raise ValueError(f"Parameter {name!r} is used in {year} only with calculation_mode={other!r}.{hint}")
        years = year_ranges(years_read(name, mode)) or f"no year with calculation_mode={mode!r}"
        raise ValueError(f"Parameter {name!r} is not used in {year}; it is used in {years}.{hint}")
    if any(n.startswith(f"{name}.") for n in catalog()):
        raise ValueError(f"The parameters of {name!r} are not used in {year}")
    close = difflib.get_close_matches(name, names, n=3)
    hint = f" Did you mean {' or '.join(close)}?" if close else " See taxsim_py.list_parameters()."
    raise ValueError(f"Unknown parameter {name!r} in {year}.{hint}")


def _plain(value: Any) -> Any:
    """Tuples, arrays and array scalars as Python lists and numbers."""
    if hasattr(value, "tolist"):
        value = value.tolist()
    if isinstance(value, Mapping):
        return {k: _plain(v) for k, v in value.items()}
    return [_plain(v) for v in value] if isinstance(value, (list, tuple)) else value


def _checked_value(value: Any, current: Any, where: str) -> Any:
    """`value`, raising unless it has the form of the `current` value."""
    if isinstance(current, bool):
        if not isinstance(value, bool):
            raise ValueError(f"{where} must be True or False, not {value!r}")
    elif isinstance(current, list):
        if not isinstance(value, list) or not value:
            raise ValueError(f"{where} must be a list like the current value, not {value!r}")
        if all(isinstance(item, list) for item in current):
            # A table: any number of rows, each as wide as the current ones.
            widths = {len(row) for row in current}
            for row in value:
                if not isinstance(row, list) or len(row) not in widths:
                    raise ValueError(f"{where} must have rows of {' or '.join(map(str, sorted(widths)))} values, not {row!r}")
                _checked_value(row, next(r for r in current if len(r) == len(row)), where)
            starts, new_starts = ([_number(row[0]) for row in rows] for rows in (current, value))
            if None not in starts and starts == sorted(set(starts)) and new_starts != sorted(set(new_starts)):
                raise ValueError(f"{where}: the first column must increase from row to row, not {new_starts}")
        else:
            if len(value) != len(current):
                raise ValueError(f"{where} must have {len(current)} values, not {len(value)}")
            for item, now in zip(value, current):
                _checked_value(item, now, where)
    elif isinstance(current, Mapping):
        if not isinstance(value, Mapping) or set(value) != set(current):
            raise ValueError(f"{where} must have the entries {', '.join(map(str, current))}, not {value!r}")
        for key, now in current.items():
            _checked_value(value[key], now, f"{where} ({key})")
    elif _number(current) is not None:
        if isinstance(value, str) or _number(value) is None:
            raise ValueError(f"{where} must be a number, not {value!r}")
    elif not isinstance(value, type(current)):
        raise ValueError(f"{where} must be {type(current).__name__}, not {value!r}")
    return value


def _replaced(node: Any, path: list[str], year: int, value: Any) -> Any:
    """A copy of `node` in which the parameter at `path` is `value` in `year`."""
    if _is_year_table(node):
        return {**node, year: _replaced(_in_effect(node, year), path, year, value)}
    if not path:
        return value
    key = next(k for k in node if str(k) == path[0])
    return {**node, key: _replaced(node[key], path[1:], year, value)}


class ParameterOverrides:
    """A caller's `{year: {name: value}}`, checked, as changed entries of the parameter files.

    A change applies to calculations of its own tax year only: `entries(year)`
    holds that year's changed files, for `schema.overridden`.
    """

    def __init__(self, parameters: Mapping[int, Mapping[str, Any]] | None, behavior: BehaviorProfile) -> None:
        self._entries: dict[int, dict[str, dict[str, Any]]] = {}
        for year, changes in (parameters or {}).items():
            if isinstance(year, bool) or not isinstance(year, int) or not isinstance(changes, Mapping):
                raise ValueError(f"parameters must be {{year: {{name: value}}}}, not {year!r}: {changes!r}")
            if not FIRST_YEAR <= year <= LAST_YEAR:
                raise ValueError(f"parameters: {year} is outside the years of law, {FIRST_YEAR}-{LAST_YEAR}")
            files = self._entries.setdefault(year, {})
            for name, value in changes.items():
                _checked_name(name, year, behavior.mode.value)
                prefix, *path = name.split(".")
                file = _file(prefix)
                value = _checked_value(_plain(value), values_at(prefix, year)[name], f"{name} in {year}")
                changed = files.setdefault(file, {})
                entry = changed.get(path[0], read_yaml(PARAMETERS_ROOT / file)[path[0]])
                changed[path[0]] = _replaced(entry, path[1:], year, value)

    def entries(self, year: int) -> dict[str, dict[str, Any]]:
        """The changed entries of each file for calculations of `year`."""
        return self._entries.get(year, {})

    def values(self, prefix: str, year: int) -> dict[str, Any]:
        """The parameters of one file in effect at `year` by full name, with the caller's changes."""
        if prefix not in prefixes():
            return {}
        changed = self.entries(year).get(_file(prefix))
        if not changed:
            return values_at(prefix, year)
        return {**values_at(prefix, year), **{f"{prefix}.{path}": _as_numbers(value) for path, value in _walk(changed, year)}}

    def names(self, year: int) -> Iterator[str]:
        """The name of every parameter in effect at `year`."""
        return (name for prefix in prefixes() for name in values_at(prefix, year))

    def by_year(self, file: str) -> dict[str, dict[int, Any]]:
        """The changed values of a file that is read across years: {entry: {tax year: value}}."""
        found: dict[str, dict[int, Any]] = {}
        for year, files in self._entries.items():
            for entry, value in files.get(file, {}).items():
                found.setdefault(entry, {})[year] = _in_effect(value, year) if _is_year_table(value) else value
        return found

    def for_rust(self) -> dict[int, dict[str, dict[str, Any]]]:
        """Every year's changed entries, as the compiled calculator takes them."""
        return _as_numbers(self._entries)


@lru_cache(maxsize=None)
def _descriptions(prefix: str) -> Mapping[str, Any]:
    path = DESCRIPTIONS_ROOT / f"{prefix}.yaml"
    return read_yaml(path) if path.exists() else {}


def _comment_parts(text: str) -> dict[str, str]:
    """A comment as a description and, where it cites one, a source."""
    cited = _SOURCE_NOTE.search(text)
    parts = {"description": text[: cited.start()], "source": text[cited.end():]} if cited else {"description": text}
    return {key: value.strip() for key, value in parts.items() if value.strip()}


@lru_cache(maxsize=None)
def _comments(prefix: str) -> dict[str, dict[str, str]]:
    """What a parameter file's own comments say: of the file (under ``""``), and of each entry
    below a comment block, which also covers the entries that follow it without a blank line.
    A comment on one of TAXSIM's own values, from the line starting "TAXSIM", covers no other entry."""
    lines = (PARAMETERS_ROOT / _file(prefix)).read_text().splitlines()
    end = next(i for i, line in enumerate(lines) if not line.startswith("#"))
    about, _, source = " ".join(line[1:].strip() for line in lines[:end]).partition("Sources:")
    found = {"": {"description": about.strip(), "source": source.strip()}}
    comment: list[str] = []  # the block being read
    law: list[str] = []  # the block that covers the entries of the law
    heading = False
    for line in lines[end:]:
        if line.startswith("#"):
            words = line[1:].strip()
            heading = heading or words.startswith("---")
            if not heading:
                comment.append(words)
            heading = heading and not (words.endswith("---") and words != "---")
        elif not line.strip():
            comment, law = [], []
        elif not line[0].isspace():
            name = line.split(":")[0]
            if name.startswith(_TAXSIM_PREFIX):
                own = next((i for i, words in enumerate(comment) if words.startswith("TAXSIM")), 0)
                law, comment = comment[:own] or law, comment[own:]
            else:
                law = comment or law
            text = " ".join(comment or law)
            if text:
                found[name] = _comment_parts(text)
            comment = []
    return found


def described(name: str, year: int) -> dict[str, str]:
    """The parameter's description, unit and source, each its own or that of the nearest group with one.

    The description files (`parameter_descriptions/`) come first, then the parameter file's comments.
    """
    prefix, *path = name.split(".")
    found = {key: "" for key in _DESCRIPTION_KEYS}
    source_from = ""
    comments = _comments(prefix)
    node: Any = _descriptions(prefix)
    for depth in range(len(path) + 1):
        if depth:
            node = node.get(path[depth - 1]) if isinstance(node, Mapping) else None
        about = comments.get(path[0] if depth else "", {}) if depth < 2 else {}
        if isinstance(node, Mapping):
            about = {**about, **node}
        for key in _DESCRIPTION_KEYS:
            text = _in_effect(about[key], year) if _is_year_table(about.get(key)) else about.get(key)
            if isinstance(text, str):
                found[key] = " ".join(text.split())
                if key == "source":
                    source_from = "file" if not depth else "parameter" if depth == len(path) else "group"
    return {**found, "source_from": source_from}


def about_file(prefix: str) -> dict[str, str]:
    """The description and source of a whole parameter file."""
    return described(prefix, LAST_YEAR)


def as_text(value: Any) -> str:
    """A parameter's value as text."""
    return value if isinstance(value, str) else json.dumps(value)


def list_parameters(
    year: int,
    *,
    state: str | None = None,
    search: str | None = None,
    calculation_mode: str | CalculationMode = CalculationMode.STATUTORY,
) -> pl.DataFrame:
    """The tax-law parameters used in `year`, one row each, for `calculate_taxes(parameters=...)`.

    Columns: `name`, `value` (as text; `get_parameter` gives the value itself), `description`,
    `unit`, the `years` it is used in, `source`, and `source_from`: whether the source is given
    for the `parameter` itself, its `group` or its whole `file`. `state` (a postal abbreviation,
    or `"federal"`) keeps one state's or the federal parameters; `search` keeps those whose name
    or description contains every word.
    """
    mode = CalculationMode(calculation_mode).value
    chosen = prefixes()
    if state is not None:
        area = state.lower()
        chosen = tuple(p for p in chosen if (p.startswith("national/") if area == "federal" else p == f"states/{area}"))
        if not chosen:
            raise ValueError(f"Unknown state {state!r}: use a postal abbreviation or 'federal'")
    words = (search or "").lower().split()
    rows = []
    for prefix in chosen:
        for name in _read_in(prefix, int(year), mode):
            about = described(name, int(year))
            if all(word in f"{name} {about['description']}".lower() for word in words):
                rows.append((
                    name, as_text(values_at(prefix, int(year))[name]), about["description"], about["unit"],
                    year_ranges(years_read(name, mode)), about["source"], about["source_from"],
                ))
    columns = ("name", "value", "description", "unit", "years", "source", "source_from")
    return pl.DataFrame(rows, schema={c: pl.String for c in columns}, orient="row")


def _mode_of(name: str, year: int) -> str:
    """The mode to look a parameter up in: statutory unless only TAXSIM mode uses it."""
    used = [mode for mode in ("statutory", "taxsim") if year in years_read(name, mode)]
    return used[0] if used else "statutory"


def get_parameter(name: str, year: int) -> Any:
    """A parameter's value in `year`: a number, text, True/False or a list."""
    _checked_name(name, int(year), _mode_of(name, int(year)))
    return copy.deepcopy(values_at(name.split(".")[0], int(year))[name])


def describe_parameter(name: str) -> dict[str, Any]:
    """A parameter's `name`, `description`, `unit`, `source`, the `years` it is used in, and `values`:
    each year among them in which the value changes, with the new value."""
    years = years_read(name, "statutory") or years_read(name, "taxsim")
    if not years:
        _checked_name(name, LAST_YEAR, "statutory")
    prefix = name.split(".")[0]
    values: dict[int, Any] = {}
    for year in years:
        value = values_at(prefix, year)[name]
        if not values or value != values[max(values)]:
            values[year] = copy.deepcopy(value)
    about = described(name, years[-1])
    return {"name": name, **{key: about[key] for key in _DESCRIPTION_KEYS}, "years": year_ranges(years), "values": values}
