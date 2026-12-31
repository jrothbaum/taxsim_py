"""A caller's functions, run at fixed points of the calculation (`calculate_taxes(functions=...)`)."""

from __future__ import annotations

import copy
from collections.abc import Callable, Iterator, Mapping
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from enum import Enum
from typing import Any, Union

import polars as pl

from taxsim_py.calculators.states import STATE_CALCULATOR_PATHS, TAXSIM_TO_POSTAL
from taxsim_py.engine.parameters import ParameterOverrides


class Point(str, Enum):
    """Where a function runs: right after the number it is named for is calculated."""

    FEDERAL_AGI = "federal_agi"
    FEDERAL_TAXABLE_INCOME = "federal_taxable_income"
    FEDERAL_TAX = "federal_tax"
    STATE_AGI = "state_agi"
    STATE_TAXABLE_INCOME = "state_taxable_income"
    STATE_TAX = "state_tax"


@dataclass(frozen=True)
class Context:
    """What a function is told about the calculation it runs in.

    `column` is the column holding the number just calculated (`agi`, `md_agi`, `siitax`, ...).
    `state` and `state_code` are the state's postal abbreviation and TAXSIM code, None at the
    federal points.
    """

    point: Point
    column: str
    year: int
    state: str | None
    state_code: int | None
    calculation_mode: str


Changes = Mapping[str, Any]
UserFunction = Callable[[pl.LazyFrame, int, Mapping[str, Any], Context], Union[Changes, None]]
_FEDERAL_POINTS = (Point.FEDERAL_AGI, Point.FEDERAL_TAXABLE_INCOME, Point.FEDERAL_TAX)


class YearParameters(Mapping[str, Any]):
    """The parameters in effect in one year by full name, with the caller's changes; read-only."""

    def __init__(self, overrides: ParameterOverrides, year: int) -> None:
        self._overrides = overrides
        self._year = year

    def __getitem__(self, name: str) -> Any:
        values = self._overrides.values(str(name).split(".")[0], self._year)
        if name not in values:
            raise KeyError(f"{name!r} is not a parameter in effect in {self._year}; see taxsim_py.list_parameters({self._year})")
        return copy.deepcopy(values[name])

    def __iter__(self) -> Iterator[str]:
        return self._overrides.names(self._year)

    def __len__(self) -> int:
        return sum(1 for _ in self)


def _state_names(key: Any, point: Point) -> frozenset[str]:
    """The states a key of a `{state: function}` mapping names, checked."""
    if point in _FEDERAL_POINTS:
        raise ValueError(
            f"functions[{point.value}] cannot be given by state: federal numbers are calculated for all states together. "
            'Use the "state" column in the function instead'
        )
    names = key if isinstance(key, tuple) else (key,)
    known = {name: STATE_CALCULATOR_PATHS[code][0] for code, name in TAXSIM_TO_POSTAL.items() if code}
    for name in names:
        if name not in known:
            raise ValueError(f"functions[{point.value}]: {name!r} is not a state; use its postal abbreviation, such as 'MD'")
        if point is not Point.STATE_TAX and known[name] in ("no_income_tax", "wa"):
            raise ValueError(f"functions[{point.value}]: {name} has no {point.value}, only state_tax")
    return frozenset(names)


def _in_order(given: Any, point: Point, states: frozenset[str] | None = None) -> Iterator[tuple[UserFunction, frozenset[str] | None]]:
    """The functions given at a point, each with the states it runs in (None: all)."""
    if isinstance(given, (list, tuple)):
        for item in given:
            yield from _in_order(item, point, states)
    elif isinstance(given, Mapping) and states is None:
        for key, chosen in given.items():
            yield from _in_order(chosen, point, _state_names(key, point))
    elif callable(given):
        yield given, states
    else:
        raise ValueError(
            f"functions[{point.value}] must be a function, a list of functions or {{state: function}}, not {given!r}"
        )


class UserFunctions:
    """The caller's functions at each point, for all states or by state, checked.

    `added` collects the names of the columns the functions add, which the calculation
    passes along beside its own.
    """

    def __init__(
        self,
        functions: Mapping[str | Point, Any] | None,
        overrides: ParameterOverrides,
        calculation_mode: str,
    ) -> None:
        self.by_point: dict[Point, tuple[tuple[UserFunction, frozenset[str] | None], ...]] = {}
        self.overrides = overrides
        self.calculation_mode = calculation_mode
        self.added: set[str] = set()
        if functions is not None and not isinstance(functions, Mapping):
            raise ValueError(f"functions must be {{point: function}}, not {functions!r}")
        for key, given in (functions or {}).items():
            try:
                point = Point(key)
            except ValueError as exc:
                raise ValueError(f"Unknown point {key!r} in functions; the points are {', '.join(p.value for p in Point)}") from exc
            self.by_point[point] = (*self.by_point.get(point, ()), *_in_order(given, point))

    def __bool__(self) -> bool:
        return any(self.by_point.values())

    def states(self) -> frozenset[str] | None:
        """The only states any function runs in, or None when one runs for every household."""
        chosen = [states for functions in self.by_point.values() for _, states in functions]
        return None if None in chosen else frozenset().union(*chosen)

    def for_calculation(self) -> UserFunctions:
        """The same functions with nothing added yet, for one calculation of a frame."""
        fresh = copy.copy(self)
        fresh.added = set()
        return fresh


@dataclass(frozen=True)
class _Run:
    """The functions of the batch being calculated, and its year."""

    functions: UserFunctions
    year: int
    parameters: YearParameters


_RUN: ContextVar[_Run | None] = ContextVar("user_functions", default=None)
_STATE: ContextVar[tuple[int, str] | None] = ContextVar("user_functions_state", default=None)


@contextmanager
def running(functions: UserFunctions | None, year: int) -> Iterator[None]:
    """Run `functions` at their points inside this block; with None, run none."""
    token = _RUN.set(_Run(functions, year, YearParameters(functions.overrides, year)) if functions else None)
    try:
        yield
    finally:
        _RUN.reset(token)


@contextmanager
def in_state(state_code: int, abbreviation: str) -> Iterator[None]:
    """Name the state whose tax is being calculated to the functions run inside this block."""
    token = _STATE.set((state_code, abbreviation))
    try:
        yield
    finally:
        _STATE.reset(token)


def _functions_at(point: Point) -> list[UserFunction]:
    """The caller's functions at `point` that run in the state being calculated."""
    run = _RUN.get()
    if run is None or point not in run.functions.by_point:
        return []
    _, state = _STATE.get() or (None, None)
    return [function for function, states in run.functions.by_point[point] if states is None or state in states]


def has_functions(point: Point) -> bool:
    """Whether the caller has functions to run at `point`."""
    return bool(_functions_at(point))


def added_columns(df: pl.LazyFrame | pl.DataFrame) -> list[str]:
    """The columns of `df` that the caller's functions added."""
    run = _RUN.get()
    if run is None or not run.functions.added:
        return []
    return [name for name in df.collect_schema().names() if name in run.functions.added]


def _expression(value: Any, name: str, where: str) -> pl.Expr:
    if isinstance(value, pl.Expr):
        return value
    if isinstance(value, (bool, str)):
        return pl.lit(value)
    if isinstance(value, (int, float)):
        return pl.lit(float(value))
    raise ValueError(f"{where} returned {type(value).__name__} for {name!r}; return a Polars expression, a number, text or True/False")


def run_functions(df: pl.LazyFrame, point: Point, column: str) -> pl.LazyFrame:
    """`df` after the caller's functions at `point`, where `column` was just calculated.

    Without functions there, `df` itself.
    """
    functions = _functions_at(point)
    if not functions:
        return df
    run = _RUN.get()
    code, abbreviation = _STATE.get() or (None, None)
    context = Context(point, column, run.year, abbreviation, code, run.functions.calculation_mode)
    for function in functions:
        where = f"{getattr(function, '__name__', function)!s} at {point.value} ({run.year}{f', {abbreviation}' if abbreviation else ''})"
        changes = function(df, run.year, run.parameters, context)
        if changes is None:
            continue
        if not isinstance(changes, Mapping) or not all(isinstance(name, str) for name in changes):
            raise ValueError(f"{where} must return a dictionary of column names to values, or None, not {type(changes).__name__}")
        internal = [name for name in changes if name.startswith("__")]
        if internal:
            raise ValueError(f"{where} returned {internal[0]!r}; names starting with two underscores are reserved")
        own = {column, *run.functions.added}
        if not own.issuperset(changes):
            present = set(df.collect_schema().names())
            run.functions.added.update(name for name in changes if name not in present)
        df = df.with_columns(_expression(value, name, where).alias(name) for name, value in changes.items())
        try:
            df.collect_schema()
        except pl.exceptions.PolarsError as exc:
            raise ValueError(f"{where} returned a formula that cannot be calculated: {exc}") from exc
    return df


def run_functions_on(df: pl.LazyFrame, point: Point, **value: pl.Expr) -> tuple[pl.LazyFrame, pl.Expr]:
    """`run_functions` for a value (`column=expression`) not stored as a column.

    Returns the frame and the value to use from here on. The column is created only when
    functions run.
    """
    [(column, expression)] = value.items()
    if not has_functions(point):
        return df, expression
    return run_functions(df.with_columns(**value), point, column), pl.col(column)


def run_functions_with_change(df: pl.LazyFrame, point: Point, column: str) -> tuple[pl.LazyFrame, pl.Expr | None]:
    """`run_functions`, also returning how much the functions changed `column` (None without functions).

    For states that tax spouses on their own incomes: `share_change` passes the change on to them.
    """
    if not has_functions(point):
        return df, None
    before, change = (f"__taxsim_py_{point.value}_{name}" for name in ("before", "change"))
    df = run_functions(df.with_columns(pl.col(column).alias(before)), point, column)
    return df.with_columns((pl.col(column) - pl.col(before)).alias(change)), pl.col(change)


def share_change(
    df: pl.LazyFrame, change: pl.Expr | None, first: pl.Expr, second: pl.Expr
) -> tuple[pl.LazyFrame, pl.Expr, pl.Expr]:
    """The spouses' incomes with their shares of a change to the couple's, each at least 0.

    The change is divided in proportion to their incomes, equally when neither has any. The
    results are stored as columns; without a change, the frame and the incomes as given.
    """
    if change is None:
        return df, first, second
    present = set(df.collect_schema().names())
    number = next(n for n in range(len(present) + 1) if f"__taxsim_py_share_{n}_first" not in present)
    names = [f"__taxsim_py_share_{number}_{spouse}" for spouse in ("first", "second")]
    df = df.with_columns(first.alias(names[0]), second.alias(names[1]))
    own, other = (pl.col(name).clip(0, None) for name in names)
    share = pl.when(own + other > 0).then(own / (own + other)).otherwise(0.5)
    df = df.with_columns(
        (pl.col(names[0]) + change * share).clip(0, None).alias(names[0]),
        (pl.col(names[1]) + change * (1.0 - share)).clip(0, None).alias(names[1]),
    )
    return df, pl.col(names[0]), pl.col(names[1])


def share_change_between(df: pl.LazyFrame, change: pl.Expr | None, first: str, second: str) -> pl.LazyFrame:
    """`share_change` for spouses' incomes stored as the columns `first` and `second`."""
    if change is None:
        return df
    df, own, other = share_change(df, change, pl.col(first), pl.col(second))
    return df.with_columns(own.alias(first), other.alias(second))
