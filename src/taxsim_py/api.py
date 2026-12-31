"""Public dataframe API."""


from __future__ import annotations
from collections.abc import Callable, Iterator, Mapping, Sequence, Set
from concurrent.futures import ThreadPoolExecutor
from enum import IntEnum
from functools import lru_cache, partial
from typing import Any, Literal

import polars as pl
from polars.io.plugins import register_io_source

from taxsim_py.behavior import BehaviorProfile, CalculationMode, resolve_behavior
from taxsim_py.calculators.states import (
    FIPS_TO_TAXSIM,
    STATE_CALCULATOR_PATHS,
    TAXSIM_TO_POSTAL,
    get_state_calculators,
)
from taxsim_py.engine.detail import (
    DETAIL_NAME_TO_TAXSIM,
    FEDERAL_DETAIL_COLUMNS,
    STATE_DETAIL_COLUMNS,
    STATE_DETAIL_SOURCES,
    federal_detail,
    state_detail,
)
from taxsim_py.engine import rust_backend
from taxsim_py.engine.federal_state import StateCalculator, resolve_federal_and_state
from taxsim_py.engine.functions import Point, UserFunctions, running
from taxsim_py.engine.inputs import SUPPORTED_MSTAT, with_input_defaults
from taxsim_py.engine.parameters import ParameterOverrides
from taxsim_py.engine.schema import PARAMETERS_ROOT, YearParams, load_yaml, overridden
from taxsim_py.engine.variables import Requested, reported, requested_outputs, warn_unknown

StateIdType = Literal["taxsim", "fips"]


class MarginalInput(IntEnum):
    """TAXSIM code identifying the input used for marginal-rate calculations."""

    NONE = 0
    BOTH_WAGES = 11
    DIVIDENDS = 12
    INTEREST_RECEIVED = 14
    PRIMARY_SELF_EMPLOYMENT_INCOME = 17
    PENSIONS = 20
    NONPROPERTY_INCOME = 30
    TRANSFERS = 41
    PROPERTY_TAX = 51
    OTHER_ITEMIZED_DEDUCTIONS = 54
    MORTGAGE_INTEREST = 56
    CHILDCARE_EXPENSES = 64
    SHORT_TERM_CAPITAL_GAINS = 68
    LONG_TERM_CAPITAL_GAINS = 70
    OTHER_PROPERTY_INCOME = 79
    PRIMARY_UNEMPLOYMENT = 82
    PRIMARY_WAGES = 85
    SPOUSE_WAGES = 86
    SOCIAL_SECURITY_BENEFITS = 91
    RENT_PAID = 160
    SPOUSE_UNEMPLOYMENT = 180
    PRIMARY_BUSINESS_INCOME = 211
    PRIMARY_PROFESSIONAL_INCOME = 212
    S_CORPORATION_INCOME = 213
    SPOUSE_BUSINESS_INCOME = 214
    SPOUSE_PROFESSIONAL_INCOME = 215


# Results returned by default, beside the input columns, with the labels the
# browser calculator shows for them.
OUTPUT_LABELS = {
    "fiitax": "Federal income tax",
    "siitax": "State income tax",
    "fica": "Payroll tax (employee + employer)",
    "ficar": "Payroll tax rate",
    "tfica": "Payroll tax (taxpayer only)",
    "addmed": "Additional Medicare tax",
    "agi": "Federal AGI",
    "taxable_income": "Federal taxable income",
    "taxable_unemployment": "Taxable unemployment",
    "earned_income": "Earned income",
    "regular_tax": "Federal regular tax",
}
OUTPUT_COLUMNS = tuple(OUTPUT_LABELS)
# Returned with `mtr`.
MARGINAL_RATE_LABELS = {
    "frate": "Federal marginal rate (%)",
    "srate": "State marginal rate (%)",
}
# Default outputs for provisions that exist only in some years, returned when
# the input includes such a year (other rows show 0). Each is the working
# column, the parameter file and entry whose years it follows, and its label.
FIRST_YEAR_FOR_OUTPUTS = 1960
YEAR_OUTPUTS = {
    "recovery_rebate_credit": ("cares", "national/credits.yaml", "recovery_rebate", "Recovery rebate credit (EIP)"),
}


# Rows of a `LazyFrame` the Python engine calculates at a time: fewer use less memory and take longer.
LAZY_BATCH_ROWS = 500_000


def output_labels() -> dict[str, str]:
    """Labels for every default output, including the year outputs."""
    return {**OUTPUT_LABELS, **MARGINAL_RATE_LABELS, **{name: spec[3] for name, spec in YEAR_OUTPUTS.items()}}


@lru_cache(maxsize=None)
def _parameter_file(path: str) -> dict[str, Any]:
    return load_yaml(PARAMETERS_ROOT / path)


def _year_outputs(years: list[int]) -> dict[str, str]:
    """The year outputs in effect in any of `years`, as {output: working column}."""
    return {
        name: column
        for name, (column, path, entry, _) in YEAR_OUTPUTS.items()
        if any(YearParams(_parameter_file(path), year).in_effect(entry) for year in years)
    }


def _temporary_name(columns: list[str], base: str) -> str:
    name = base
    while name in columns:
        name += "_"
    return name


def _default_year_workers() -> int:
    """Polars' thread pool size, so `POLARS_MAX_THREADS` caps year workers too."""
    return pl.thread_pool_size()


def _normalized_states(values: pl.Series, state_id_type: StateIdType) -> list[int]:
    if values.null_count():
        raise ValueError("State IDs cannot be null")
    try:
        state_ids = [int(value) for value in values.unique().to_list()]
    except (TypeError, ValueError) as exc:
        raise ValueError("State IDs must be integers") from exc

    if state_id_type == "fips":
        unknown = sorted(set(state_ids) - FIPS_TO_TAXSIM.keys())
        if unknown:
            raise ValueError(f"Unknown state FIPS code(s): {unknown}")
        state_ids = [FIPS_TO_TAXSIM[state] for state in state_ids]
    elif state_id_type != "taxsim":
        raise ValueError("state_id_type must be 'taxsim' or 'fips'")

    unsupported = sorted(set(state_ids) - STATE_CALCULATOR_PATHS.keys())
    if unsupported:
        raise NotImplementedError(
            f"No state tax calculator is implemented for TAXSIM state code(s): {unsupported}"
        )
    return state_ids


# TAXSIM marginal-rate codes (`mtr`, the `data()` slot perturbed) and the
# input each changes, with its sign (`nonprop` is stored negated).
MARGINAL_INPUTS: dict[MarginalInput, tuple[str, float]] = {
    MarginalInput.PRIMARY_WAGES: ("pwages", 1.0),
    MarginalInput.SPOUSE_WAGES: ("swages", 1.0),
    MarginalInput.PRIMARY_SELF_EMPLOYMENT_INCOME: ("psemp", 1.0),
    MarginalInput.DIVIDENDS: ("dividends", 1.0),
    MarginalInput.INTEREST_RECEIVED: ("intrec", 1.0),
    MarginalInput.SHORT_TERM_CAPITAL_GAINS: ("stcg", 1.0),
    MarginalInput.LONG_TERM_CAPITAL_GAINS: ("ltcg", 1.0),
    MarginalInput.PENSIONS: ("pensions", 1.0),
    MarginalInput.SOCIAL_SECURITY_BENEFITS: ("gssi", 1.0),
    MarginalInput.PRIMARY_UNEMPLOYMENT: ("ui", 1.0),
    MarginalInput.SPOUSE_UNEMPLOYMENT: ("sui", 1.0),
    MarginalInput.PROPERTY_TAX: ("proptax", 1.0),
    MarginalInput.OTHER_ITEMIZED_DEDUCTIONS: ("otheritem", 1.0),
    MarginalInput.MORTGAGE_INTEREST: ("mortgage", 1.0),
    MarginalInput.CHILDCARE_EXPENSES: ("childcare", 1.0),
    MarginalInput.RENT_PAID: ("rentpaid", 1.0),
    MarginalInput.OTHER_PROPERTY_INCOME: ("otherprop", 1.0),
    MarginalInput.NONPROPERTY_INCOME: ("nonprop", -1.0),
    MarginalInput.TRANSFERS: ("transfers", 1.0),
    MarginalInput.S_CORPORATION_INCOME: ("scorp", 1.0),
    MarginalInput.PRIMARY_BUSINESS_INCOME: ("pbusinc", 1.0),
    MarginalInput.PRIMARY_PROFESSIONAL_INCOME: ("pprofinc", 1.0),
    MarginalInput.SPOUSE_BUSINESS_INCOME: ("sbusinc", 1.0),
    MarginalInput.SPOUSE_PROFESSIONAL_INCOME: ("sprofinc", 1.0),
}
_MARGINAL_STEP = 0.01
# The last tax year with coded federal and state law; later years raise an error.
LAST_SUPPORTED_YEAR = int(load_yaml(PARAMETERS_ROOT / "national" / "income_tax.yaml")["law_coded_through"])
# TAXSIM retries with a decrease when an increase gives a rate outside these.
_FEDERAL_RATE_LIMIT = 100.0
_STATE_RATE_LIMIT = 25.0
_MIN_BATCH_ROWS = 25_000
# Batches of this many rows, eight at a time, were as fast as larger ones and used
# the least memory for one state and for 42 states (1,000,000 rows).
_DEFAULT_BATCH_ROWS = 50_000
_MAX_BATCH_WORKERS = 8


def _resolve(
    rows: pl.DataFrame,
    year: int | None,
    year_column: str,
    calculators: dict[int, StateCalculator],
    max_year_workers: int | None,
    batch_rows: int | None,
    keep_intermediate: bool,
    behavior: BehaviorProfile,
    keep_columns: tuple[str, ...] = (),
    result_columns: tuple[str, ...] | None = None,
    *,
    overrides: ParameterOverrides,
    functions: UserFunctions,
) -> pl.DataFrame:
    """Resolve state/year partitions in batches, several batches at a time.

    Peak memory follows the batch size times the number of batches in flight.
    Large year partitions split by state before federal plan construction.
    Small mixed-state partitions share a federal plan to limit setup overhead.
    Without `batch_rows` batches hold `_DEFAULT_BATCH_ROWS` rows.
    """
    if year is not None:
        partitions = [((int(year),), rows)]
    else:
        partitions = list(rows.partition_by(year_column, as_dict=True).items())
    tasks = []
    for (partition_year,), part in partitions:
        if len(calculators) == 1:
            state_parts = [(next(iter(calculators.values())), part)]
        elif part.height < 2 * _MIN_BATCH_ROWS:
            # A shared federal plan is faster when a year has few rows.
            states = part.get_column("state").unique()
            calculator = calculators[states[0]] if len(states) == 1 else calculators
            state_parts = [(calculator, part)]
        else:
            state_parts = [
                (calculators[state_code], state_rows)
                for (state_code,), state_rows in part.partition_by("state", as_dict=True).items()
            ]
        tasks.extend(
            (int(partition_year), calculator, batch)
            for calculator, state_rows in state_parts
            for batch in state_rows.iter_slices(
                n_rows=batch_rows or _DEFAULT_BATCH_ROWS
            )
        )

    def resolve_batch(task: tuple[int, StateCalculator | dict[int, StateCalculator], pl.DataFrame]) -> pl.DataFrame:
        batch_year, calculator, batch = task
        with overridden(overrides.entries(batch_year)), running(functions, batch_year):
            return resolve_federal_and_state(
                batch,
                batch_year,
                calculator,
                keep_intermediate=keep_intermediate,
                keep_columns=keep_columns,
                result_columns=result_columns,
                behavior=behavior,
                max_state_workers=state_workers,
            )

    worker_limit = _default_year_workers() if max_year_workers is None else max_year_workers
    workers = min(worker_limit, _MAX_BATCH_WORKERS, len(tasks))
    state_workers = (
        min(max_year_workers or _MAX_BATCH_WORKERS, _MAX_BATCH_WORKERS)
        if workers == 1 else 1
    )
    if workers == 1:
        parts = [resolve_batch(task) for task in tasks]
    else:
        with ThreadPoolExecutor(max_workers=workers) as executor:
            parts = list(executor.map(resolve_batch, tasks))
    return pl.concat(parts, how="diagonal_relaxed")


def _as_marginal_input(value: int | MarginalInput) -> MarginalInput:
    try:
        return MarginalInput(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Unsupported marginal-rate code (mtr): {value}") from exc


def _perturbed(
    rows: pl.DataFrame, code: int | MarginalInput, step: float
) -> pl.DataFrame:
    """Rows with the input for marginal-rate `code` changed by `step`."""
    marginal_input = _as_marginal_input(code)
    if marginal_input is MarginalInput.BOTH_WAGES:
        wages = pl.col("pwages") + pl.col("swages")
        return rows.with_columns(
            pwages=pl.when(wages != 0).then(pl.col("pwages") + step * pl.col("pwages") / wages)
            .otherwise(pl.col("pwages") + step / 2),
            swages=pl.when(wages != 0).then(pl.col("swages") + step * pl.col("swages") / wages)
            .otherwise(pl.col("swages") + step / 2),
        )
    if marginal_input is MarginalInput.NONE:
        return rows
    column, sign = MARGINAL_INPUTS[marginal_input]
    return rows.with_columns((pl.col(column) + sign * step).alias(column))


def _marginal_rates(
    work: pl.DataFrame,
    base: pl.DataFrame,
    codes: pl.Series,
    row_column: str,
    resolve,
    initial_changed: pl.DataFrame,
    detail_sources: tuple[str, ...] = (),
) -> tuple[pl.DataFrame, pl.DataFrame]:
    """`frate` and `srate` (percent) for each row, aligned with `base`.

    Also returns, per perturbed row, the step and the `detail_sources`
    values of the last calculation TAXSIM runs for that row, whose state
    worksheet it prints.
    """
    rates = pl.DataFrame({row_column: work.get_column(row_column), "frate": 0.0, "srate": 0.0})
    base_tax = base.select(row_column, "fiitax", "siitax")
    detail_parts: list[pl.DataFrame] = []
    for code in sorted(set(codes.to_list())):
        if not code:
            continue
        rows = work.filter(codes == code)
        found = None
        pending = rows
        for step in (_MARGINAL_STEP, -_MARGINAL_STEP):
            if pending.is_empty():
                break
            if step > 0:
                changed = initial_changed.join(
                    pending.select(row_column), on=row_column, how="semi"
                )
            else:
                changed = resolve(_perturbed(pending, code, step))
            present = [c for c in detail_sources if c in changed.columns]
            changed = changed.select(row_column, "fiitax", "siitax", *present)
            trial = changed.join(base_tax, on=row_column, suffix="_base").select(
                row_column,
                frate=(100 * (pl.col("fiitax") - pl.col("fiitax_base")) / step),
                srate=(100 * (pl.col("siitax") - pl.col("siitax_base")) / step),
            )
            accepted = (trial["frate"].abs() < _FEDERAL_RATE_LIMIT) & (trial["srate"].abs() < _STATE_RATE_LIMIT)
            printed = changed if step < 0 else changed.filter(accepted)
            detail_parts.append(
                printed.select(row_column, *present).with_columns(
                    __detail_code=pl.lit(code, dtype=pl.Int64), __detail_step=pl.lit(step)
                )
            )
            keep = trial if step < 0 else trial.filter(accepted)
            found = keep if found is None else pl.concat([found, keep])
            pending = pending.join(trial.filter(~accepted).select(row_column), on=row_column, how="semi")
        rates = rates.update(found, on=row_column)
    rates = rates.with_columns(
        pl.col("frate").clip(-99, 999).round(2), pl.col("srate").clip(-99, 999).round(2)
    )
    detail = (
        pl.concat(detail_parts, how="diagonal_relaxed")
        if detail_parts
        else pl.DataFrame(schema={row_column: pl.Int64, "__detail_code": pl.Int64, "__detail_step": pl.Float64})
    )
    return rates.sort(row_column).select("frate", "srate"), detail


def _with_printed_state_worksheet(result: pl.DataFrame, printed: pl.DataFrame, row_column: str) -> pl.DataFrame:
    """`result` with its state worksheet columns taken from `printed`.

    TAXSIM prints the state worksheet of its last marginal-rate calculation.
    Household income there moves by the step unless the perturbed input is
    a deduction slot (`data(47)`-`data(63)`).
    """
    sources = [c for c in printed.columns if c not in (row_column, "__detail_code", "__detail_step")]
    hy_step = pl.when(pl.col("__detail_code").is_between(47, 63)).then(0.0).otherwise(pl.col("__detail_step"))
    printed = printed.select(row_column, *sources, __detail_hy_step=hy_step)
    return result.update(printed.select(row_column, *sources), on=row_column).join(
        printed.select(row_column, "__detail_hy_step"), on=row_column, how="left", maintain_order="left"
    )


def calculate_taxes(
    df: pl.DataFrame | pl.LazyFrame,
    *,
    year: int | None = None,
    year_column: str = "year",
    state_column: str = "state",
    state_id_type: StateIdType = "taxsim",
    max_year_workers: int | None = None,
    batch_rows: int | None = None,
    keep_intermediate: bool = False,
    mtr: int | MarginalInput | None = None,
    idtl: int | None = None,
    taxsim_names: bool = False,
    outputs: Sequence[str] = (),
    parameters: Mapping[int, Mapping[str, Any]] | None = None,
    functions: Mapping[str | Point, Any] | None = None,
    calculation_mode: str | CalculationMode = CalculationMode.STATUTORY,
    engine: str | None = None,
) -> pl.DataFrame | pl.LazyFrame:
    """Calculate federal, payroll, and state taxes for a Polars dataframe.

    Rows may contain multiple states and, when ``year`` is omitted, multiple
    years. State IDs are interpreted as TAXSIM codes by default or as Census
    state FIPS codes when ``state_id_type="fips"``; 0 means no state. Input
    columns other than the year, state and ``mstat`` default to 0 when absent
    or null (``dep13``, ``dep17`` and ``dep18`` default to ``depx``). Optional
    extensions ``children_under_3``, ``children_under_4``, ``children_under_7``,
    ``scorpprof``, ``pdeferral``, ``sdeferral`` and ``othersalt`` also default to 0;
    they are not part of TAXSIM's 35-input contract. The returned
    eager frame is the input, unchanged and in order, plus ``OUTPUT_COLUMNS``;
    ``keep_intermediate=True`` also returns every intermediate federal and
    state column. Mixed-year calls resolve years concurrently; large
    single-year calls similarly split rows across workers. Large year partitions
    split by state first; small mixed-state partitions share federal plans.
    Independent state plans are collected separately using the configured Polars
    engine. When batches run serially, state collection uses up to eight workers
    (or ``max_year_workers`` when supplied); parallel batches collect states
    serially to avoid nested Python pools.
    Batches use up to ``max_year_workers`` threads (default: Polars' thread pool size, which
    ``POLARS_MAX_THREADS`` sets), with single-year row workers capped at eight.

    ``mtr`` (or an integer ``mtr`` column, per row) requests TAXSIM's marginal
    rates ``frate`` and ``srate`` with respect to a ``MarginalInput``. Raw
    TAXSIM codes remain accepted and are converted to that enum; 0 gives no
    rates.

    ``idtl=2`` (or an ``idtl`` column containing 2) adds meaningfully named
    detailed federal and state outputs, ``FEDERAL_DETAIL_COLUMNS`` and
    ``STATE_DETAIL_COLUMNS``. Set ``taxsim_names=True`` to rename only those
    detail columns to TAXSIM's compatibility labels (``credits``, ``v10``-
    ``v45``, ``staxbc`` and this package's ``qbid``) as the final output step.

    ``outputs`` names further values to return beside the default outputs: any
    calculated value in ``taxsim_py/variables.yaml`` (federal, the state worksheet or a
    state's own), or a detailed-output line by its name or TAXSIM label. A value is 0 on
    rows whose calculation does not set it; a name no calculation sets gives a warning
    and a column of 0.

    ``parameters`` changes the law: ``{year: {name: value}}``, with the names that
    ``taxsim_py.list_parameters(year)`` gives, e.g.
    ``{2025: {"national/credits.child_tax_credit.amount_per_child": 3000}}``. Each change
    applies to that tax year and no other. A name that is unknown or not in effect that year,
    or a value unlike the current one, raises an error.

    ``functions`` runs your own functions inside the calculation, which then uses the Python engine:
    ``{point: function}`` or ``{point: [function, ...]}``, run in order right after the number
    the ``Point`` is named for is calculated. At the state points, ``{state: function}`` runs one
    in that state only, as in ``{Point.STATE_TAX: {"MD": f, ("DC", "VA"): g}}``. Each is called as
    ``function(df, year, parameters, context)``: the calculation so far as a ``LazyFrame``, the
    tax year, that year's parameters by name (with your changes) and a ``Context``. It returns
    ``{column: Polars expression or constant}``, columns to change or add, or ``None`` for no
    change. Columns it adds are passed on to later functions and can be named in ``outputs``
    (null on rows where none set them).

    ``calculation_mode="statutory"`` is the default and applies the canonical
    parameter tables plus independently verified corrections recorded in
    ``docs/statutory_corrections.md``. ``calculation_mode="taxsim"`` preserves
    the compiled model's behavior for replication and compatibility testing.

    ``engine`` is ``"rust"`` (the default, for real runs: speed, streaming and low memory) or
    ``"python"`` (the reference implementation, for developing and testing changes to the law);
    the ``TAXSIM_PY_ENGINE`` environment variable sets the default. ``"rust"`` uses the compiled
    calculator (built from ``rust/``) and raises when it cannot do the calculation:
    ``functions``, taxsim mode, ``keep_intermediate``, or a state or year it has no law for.
    With a ``LazyFrame``, an ``idtl`` column always adds the detailed outputs, since the plan
    cannot see its values. A ``LazyFrame`` input then gives a ``LazyFrame`` back, a plan nothing
    has run for yet: collect it, or stream it into any Polars sink (``sink_parquet``,
    ``sink_csv``, ``sink_ipc``, ``sink_ndjson``) so the data never has to fit in memory. Checks
    of the data (filing status, years) then happen when the plan runs. A ``DataFrame`` input
    gives a ``DataFrame``. ``"python"`` is always eager (a ``LazyFrame`` is collected first),
    and is the only engine for taxsim mode and ``keep_intermediate``.

    Without ``engine``, a calculation with ``functions`` uses the Python engine for the
    households they can run for, and the compiled one for the other states when all of them are
    given by state. A ``LazyFrame`` still gives a ``LazyFrame``, calculated ``batch_rows`` rows
    at a time (``LAZY_BATCH_ROWS`` by default) as the plan runs. ``max_year_workers`` and
    ``batch_rows`` apply to the Python engine only.
    """
    behavior = resolve_behavior(calculation_mode)
    overrides = ParameterOverrides(parameters, behavior)
    user_functions = UserFunctions(functions, overrides, behavior.mode.value)
    if user_functions and engine is not None and rust_backend.engine(engine) == "rust":
        raise ValueError("functions run in the Python engine only; leave out engine='rust'")
    if not user_functions and rust_backend.engine(engine) == "rust":
        return _calculate_taxes_rust(
            df, year=year, year_column=year_column, state_column=state_column, state_id_type=state_id_type,
            mtr=mtr, idtl=idtl, keep_intermediate=keep_intermediate, behavior=behavior,
            taxsim_names=taxsim_names, outputs=outputs, overrides=overrides,
        )
    if max_year_workers is not None and max_year_workers < 1:
        raise ValueError("max_year_workers must be at least 1")
    if batch_rows is not None and batch_rows < 1:
        raise ValueError("batch_rows must be at least 1")
    calculate = partial(
        _calculate_taxes_python,
        year=year, year_column=year_column, state_column=state_column, state_id_type=state_id_type,
        max_year_workers=max_year_workers, batch_rows=batch_rows, keep_intermediate=keep_intermediate, mtr=mtr,
        idtl=idtl, taxsim_names=taxsim_names, outputs=outputs, behavior=behavior, overrides=overrides,
        user_functions=user_functions,
    )
    states = user_functions.states() if user_functions else None
    if states is not None and rust_backend.engine(engine) == "rust" and rust_backend.is_available(behavior, keep_intermediate):
        codes = {code for code, name in TAXSIM_TO_POSTAL.items() if name in states}
        if state_id_type == "fips":
            codes = {fips for fips, code in FIPS_TO_TAXSIM.items() if code in codes}
        compiled = partial(
            _calculate_taxes_rust,
            year=year, year_column=year_column, state_column=state_column, state_id_type=state_id_type, mtr=mtr,
            idtl=idtl, keep_intermediate=False, behavior=behavior, taxsim_names=taxsim_names, overrides=overrides,
        )
        calculate = partial(
            _calculated_by_state, codes=codes, state_column=state_column, python=calculate, compiled=compiled, outputs=outputs,
        )
    if isinstance(df, pl.LazyFrame) and rust_backend.engine(engine) == "rust":
        if keep_intermediate:
            raise ValueError("keep_intermediate needs a DataFrame, or engine='python'")
        return _calculated_in_batches(
            df, calculate, year=year, year_column=year_column, state_column=state_column, state_id_type=state_id_type,
            rates=mtr is not None, detail=idtl is not None and int(idtl) == 2, taxsim_names=taxsim_names,
            outputs=outputs, batch_rows=batch_rows or LAZY_BATCH_ROWS,
        )
    result, unknown = calculate(df.collect() if isinstance(df, pl.LazyFrame) else df)
    warn_unknown(unknown)
    return result


def _calculated_by_state(
    frame: pl.DataFrame,
    *,
    codes: set[int],
    state_column: str,
    python: Callable[[pl.DataFrame], tuple[pl.DataFrame, list[str]]],
    compiled: Callable[..., pl.DataFrame],
    outputs: Sequence[str],
) -> tuple[pl.DataFrame, list[str]]:
    """The states in `codes`, whose functions run in the Python engine, and the rest in the compiled one."""
    if state_column not in frame.columns:
        return python(frame)
    chosen = frame.select(pl.col(state_column).cast(pl.Int64).is_in(list(codes)).fill_null(False)).to_series()
    if chosen.all():
        return python(frame)
    # Only the functions can set the names no calculation does.
    unknown = requested_outputs(outputs, frame.columns).unknown
    rest = compiled(frame.filter(~chosen), outputs=[name for name in outputs if name not in unknown])
    if not chosen.any():
        found, unset = rest.with_columns(pl.lit(0.0).alias(name) for name in unknown), list(unknown)
    else:
        own, unset = python(frame.filter(chosen))
        found = pl.concat([own, rest], how="diagonal_relaxed")
        order = pl.concat([chosen.arg_true(), (~chosen).arg_true()])
        found = found[order.arg_sort()]
        # A year's own outputs are 0 where the other part has no such year.
        found = found.with_columns(
            pl.col(c).fill_null(0.0) for c in found.columns if c not in frame.columns and (c not in unknown or c in unset)
        )
    asked = [name for name in dict.fromkeys(outputs) if name in found.columns and name not in frame.columns]
    return found.select(*(c for c in found.columns if c not in asked), *asked), unset


def _calculated_in_batches(
    lf: pl.LazyFrame,
    calculate: Callable[[pl.DataFrame], tuple[pl.DataFrame, list[str]]],
    *,
    year: int | None,
    year_column: str,
    state_column: str,
    state_id_type: StateIdType,
    rates: bool,
    detail: bool,
    taxsim_names: bool,
    outputs: Sequence[str],
    batch_rows: int,
) -> pl.LazyFrame:
    """A lazy plan that calculates `batch_rows` rows of `lf` at a time with the Python engine."""
    given = lf.collect_schema()
    for column, what in ((state_column, "state"), ("mstat", "filing status"), *(() if year is not None else ((year_column, "year"),))):
        if column not in given:
            raise ValueError(f"Missing {what} column: {column!r}")
    # What the data hold is unknown until the plan runs, so columns that depend on it are always there.
    years = [int(year)] if year is not None else list(range(FIRST_YEAR_FOR_OUTPUTS, LAST_SUPPORTED_YEAR + 1))
    detail_columns = (*FEDERAL_DETAIL_COLUMNS, *STATE_DETAIL_COLUMNS) if detail or "idtl" in given else ()
    if taxsim_names:
        detail_columns = tuple(DETAIL_NAME_TO_TAXSIM[c] for c in detail_columns)
    added = [
        *OUTPUT_COLUMNS, *_year_outputs(years), *(MARGINAL_RATE_LABELS if rates or "mtr" in given else ()), *detail_columns,
    ]
    requested = requested_outputs(outputs, (*given, *OUTPUT_COLUMNS, *MARGINAL_RATE_LABELS, *_year_outputs(years)))
    schema = {**given, **{name: pl.Float64 for name in (*added, *requested.columns) if name not in given}}
    nowhere: list[str] = []
    if requested.unknown:
        # The types of the functions' own columns: from one household of each state.
        codes = list(FIPS_TO_TAXSIM if state_id_type == "fips" else STATE_CALCULATOR_PATHS)
        sample = pl.DataFrame({state_column: codes}).with_columns(
            pl.lit(1).alias("mstat"), *(() if year is not None else (pl.lit(LAST_SUPPORTED_YEAR).alias(year_column),))
        )
        sample = sample.with_columns(pl.lit(None).alias(c) for c in given if c not in sample.columns)
        tried, missing = calculate(sample.select(pl.col(c).cast(given[c]) for c in given))
        schema.update({name: tried.schema[name] for name in requested.unknown if name not in missing})
        if year is not None:
            # Every state was tried in the only year: nothing sets these.
            nowhere = missing
            warn_unknown(nowhere)

    def batches(columns, predicate, n_rows, _size) -> Iterator[pl.DataFrame]:
        for batch in _batches(lf if n_rows is None else lf.head(n_rows), batch_rows):
            result, unset = calculate(batch)
            result = result.with_columns(pl.lit(None).alias(name) for name in unset if name not in nowhere)
            result = result.with_columns(pl.lit(0.0).alias(c) for c in schema if c not in result.columns)
            for name in requested.unknown:
                if result.schema[name] == pl.String and schema[name] != pl.String:
                    raise ValueError(
                        f"a function sets {name!r} to text, which the plan of a LazyFrame could not foresee; "
                        "pass year= or a DataFrame"
                    )
            result = result.select(pl.col(c).cast(dtype) for c, dtype in schema.items())
            if predicate is not None:
                result = result.filter(predicate)
            yield result if columns is None else result.select(columns)

    return register_io_source(batches, schema=schema)


def _batches(lf: pl.LazyFrame, rows: int) -> Iterator[pl.DataFrame]:
    """The rows of `lf` in order, at most `rows` at a time."""
    if hasattr(lf, "collect_batches"):
        batches = lf.collect_batches(chunk_size=rows, maintain_order=True)
    else:
        batches = [lf.collect()]
    for batch in batches:
        yield from (part for part in batch.iter_slices(rows) if part.height)


def _calculate_taxes_python(
    frame: pl.DataFrame,
    *,
    year: int | None,
    year_column: str,
    state_column: str,
    state_id_type: StateIdType,
    max_year_workers: int | None,
    batch_rows: int | None,
    keep_intermediate: bool,
    mtr: int | MarginalInput | None,
    idtl: int | None,
    taxsim_names: bool,
    outputs: Sequence[str],
    behavior: BehaviorProfile,
    overrides: ParameterOverrides,
    user_functions: UserFunctions,
) -> tuple[pl.DataFrame, list[str]]:
    """The Python engine: the input plus its outputs, and the names in `outputs` nothing set."""
    user_functions = user_functions.for_calculation()
    columns = frame.columns
    _check_frame(frame, state_column, year, year_column)
    detail_levels = {int(idtl)} if idtl is not None else set()
    if "idtl" in columns:
        detail_levels |= set(frame.get_column("idtl").fill_null(0).cast(pl.Int64).unique().to_list())
    if detail_levels - {0, 2}:
        raise ValueError(f"Unsupported detail level (idtl): {sorted(detail_levels - {0, 2})}")

    years = [int(year)] if year is not None else frame.get_column(year_column).cast(pl.Int64).unique().to_list()
    year_outputs = _year_outputs(years)
    requested = requested_outputs(outputs, (*columns, *OUTPUT_COLUMNS, *MARGINAL_RATE_LABELS, *year_outputs))
    # The caller's functions may add the names no calculation sets.
    by_name = (*requested.calculated, *(requested.unknown if user_functions else ()))
    want_detail = 2 in detail_levels or bool(requested.detail)

    normalized_states = _normalized_states(frame.get_column(state_column), state_id_type)
    calculators = get_state_calculators(normalized_states)

    row_column = _temporary_name(columns, "__taxsim_py_row")
    work = frame.with_row_index(row_column)
    if state_column != "state" and "state" in columns:
        # The engine reads `state`; a caller's own `state` column is set aside.
        work = work.rename({"state": _temporary_name(columns + [row_column], "__taxsim_py_state")})
    state_expr = pl.col(state_column).cast(pl.Int64)
    if state_id_type == "fips":
        state_expr = state_expr.replace_strict(FIPS_TO_TAXSIM, return_dtype=pl.Int64)
    year_expr = pl.lit(int(year)) if year is not None else pl.col(year_column).cast(pl.Int64)
    age_limits = overrides.by_year("national/dependent_ages.yaml")
    work = with_input_defaults(work.with_columns(state_expr.alias("state")), year_expr, age_limits)

    def resolve(rows: pl.DataFrame) -> pl.DataFrame:
        result_columns = None
        if not keep_intermediate and not want_detail:
            internal = tuple(c for c in rows.columns if c.startswith("__taxsim_py_"))
            # Requested values are masked by state and year, so those stay too.
            masking = ("state", *(() if year is not None else (year_column,))) if requested.calculated else ()
            wanted = (*OUTPUT_COLUMNS, *year_outputs.values(), *by_name, *masking)
            result_columns = (*internal, *dict.fromkeys(wanted))
        return _resolve(
            rows,
            year,
            year_column,
            calculators,
            max_year_workers,
            batch_rows,
            keep_intermediate,
            behavior,
            keep_columns=tuple(dict.fromkeys((*(STATE_DETAIL_SOURCES.values() if want_detail else ()), *by_name))),
            result_columns=result_columns,
            overrides=overrides,
            functions=user_functions,
        ).sort(row_column)

    marginal_input = None if mtr is None else _as_marginal_input(mtr)
    if marginal_input is not None or "mtr" in columns:
        codes = (
            frame.get_column("mtr").fill_null(0).cast(pl.Int64)
            if "mtr" in columns
            else pl.Series([int(marginal_input)] * work.height, dtype=pl.Int64)
        )
        perturbed = [
            _perturbed(work.filter(codes == code), code, _MARGINAL_STEP)
            for code in sorted(set(codes.to_list()))
            if code
        ]
        if perturbed:
            scenario_column = _temporary_name(work.columns, "__taxsim_py_marginal")
            combined = pl.concat(
                [
                    work.with_columns(pl.lit(False).alias(scenario_column)),
                    pl.concat(perturbed, how="diagonal_relaxed").with_columns(
                        pl.lit(True).alias(scenario_column)
                    ),
                ],
                how="diagonal_relaxed",
            )
            combined_result = resolve(combined)
            result = combined_result.filter(~pl.col(scenario_column)).drop(
                scenario_column
            )
            initial_changed = combined_result.filter(pl.col(scenario_column)).drop(
                scenario_column
            )
        else:
            result = resolve(work)
            initial_changed = result.clear()
        detail_sources = tuple(
            c for c in STATE_DETAIL_SOURCES.values() if want_detail and c in initial_changed.columns
        )
        rates, printed = _marginal_rates(
            work, result, codes, row_column, resolve, initial_changed, detail_sources
        )
        result = result.hstack(rates)
    else:
        result = resolve(work)
        printed = None
    detail_columns: tuple[str, ...] = ()
    if want_detail:
        result = result.with_columns(*federal_detail(result, year_expr, behavior))
        if behavior.report_base_state_worksheet:
            # TAXSIM prints the state worksheet from the marginal-rate run.
            printed = None
        if printed is not None and printed.height:
            result = _with_printed_state_worksheet(result, printed, row_column)
        result = result.with_columns(*state_detail(result, behavior))
        if printed is not None and printed.height:
            result = result.with_columns(
                state_household_income=pl.col("state_household_income")
                + pl.col("__detail_hy_step").fill_null(0.0)
            ).drop("__detail_hy_step")
        detail_columns = (*FEDERAL_DETAIL_COLUMNS, *STATE_DETAIL_COLUMNS) if 2 in detail_levels else ()
        if taxsim_names:
            result = result.rename(DETAIL_NAME_TO_TAXSIM)
            detail_columns = tuple(DETAIL_NAME_TO_TAXSIM[c] for c in detail_columns)
        result = result.with_columns(_requested_detail(requested, taxsim_names))
    result = result.with_columns(pl.col(column).alias(name) for name, column in year_outputs.items())
    result = result.with_columns(_requested_values(requested, result.columns, year_expr, user_functions.added))
    # Inputs come back exactly as supplied; only new columns are added.
    if keep_intermediate:
        added = [c for c in result.columns if c not in columns and not c.startswith("__taxsim_py_")]
        if state_column != "state" and "state" not in columns:
            added.remove("state")
    else:
        added = [
            c
            for c in (*OUTPUT_COLUMNS, *year_outputs, *MARGINAL_RATE_LABELS, *detail_columns)
            if c in result.columns and c not in columns
        ]
    added += [c for c in requested.columns if c not in added]
    return frame.hstack(result.select(added)), [name for name in requested.unknown if name not in user_functions.added]


def _requested_detail(requested: Requested, taxsim_names: bool) -> list[pl.Expr]:
    """The detailed-output lines asked for by name, under the name they were asked by."""
    renamed = DETAIL_NAME_TO_TAXSIM if taxsim_names else {}
    return [
        pl.col(renamed.get(line, line)).alias(name)
        for line, name in requested.detail.items()
        if renamed.get(line, line) != name
    ]


def _requested_values(
    requested: Requested, present: Sequence[str], year: pl.Expr, added: Set[str],
) -> list[pl.Expr]:
    """The calculated values asked for (0 where the row's calculation does not set them), and 0 for unknown names.

    Those in `added`, columns of the caller's functions, stay as they are.
    """
    state = pl.col("state")
    return [
        *(
            reported(name, pl.col(name) if name in present else pl.lit(0.0), year, state)
            for name in requested.calculated
            if name not in added
        ),
        *(pl.lit(0.0).alias(name) for name in requested.unknown if name not in added),
    ]





def _check_frame(frame: pl.DataFrame, state_column: str, year: int | None, year_column: str) -> None:
    """The checks of an in-memory input shared by both engines."""
    columns = frame.columns
    if state_column not in columns:
        raise ValueError(f"Missing state column: {state_column!r}")
    if "mstat" not in columns:
        raise ValueError("Missing filing status column: 'mstat'")
    if frame.get_column("mstat").null_count():
        raise ValueError("Filing status (mstat) cannot be null")
    unsupported_mstat = set(frame.get_column("mstat").unique().to_list()) - set(SUPPORTED_MSTAT)
    if unsupported_mstat:
        raise ValueError(f"Unsupported filing status (mstat): {sorted(unsupported_mstat)}")
    if year is None and year_column not in columns:
        raise ValueError(f"Missing year column: {year_column!r}")
    if year is None and frame.get_column(year_column).null_count():
        raise ValueError("Years cannot be null")
    if frame.is_empty():
        raise ValueError("Cannot calculate taxes for an empty dataframe")
    latest_year = int(year) if year is not None else frame.get_column(year_column).max()
    if latest_year > LAST_SUPPORTED_YEAR:
        raise ValueError(f"Tax years after {LAST_SUPPORTED_YEAR} are not implemented (got {latest_year})")


def _calculate_taxes_rust(
    df: pl.DataFrame | pl.LazyFrame,
    *,
    year: int | None,
    year_column: str,
    state_column: str,
    state_id_type: StateIdType,
    mtr: int | MarginalInput | None,
    idtl: int | None,
    keep_intermediate: bool,
    behavior: BehaviorProfile,
    taxsim_names: bool,
    outputs: Sequence[str] = (),
    overrides: ParameterOverrides,
) -> pl.DataFrame | pl.LazyFrame:
    """The compiled calculator: a plan over the prepared inputs, collected unless the input was lazy."""
    eager = isinstance(df, pl.DataFrame)
    rust_backend.require_available(behavior, keep_intermediate)
    lf = df.lazy() if eager else df
    columns = lf.collect_schema().names()
    detail_levels = {int(idtl)} if idtl is not None else set()
    if "idtl" in columns:
        if eager:
            detail_levels |= set(df.get_column("idtl").fill_null(0).cast(pl.Int64).unique().to_list())
        else:
            detail_levels.add(2)
    if detail_levels - {0, 2}:
        raise ValueError(f"Unsupported detail level (idtl): {sorted(detail_levels - {0, 2})}")
    detail = 2 in detail_levels
    if eager:
        _check_frame(df, state_column, year, year_column)
        _normalized_states(df.get_column(state_column), state_id_type)
    else:
        if state_column not in columns:
            raise ValueError(f"Missing state column: {state_column!r}")
        if "mstat" not in columns:
            raise ValueError("Missing filing status column: 'mstat'")
        if year is None and year_column not in columns:
            raise ValueError(f"Missing year column: {year_column!r}")
        if year is not None and int(year) > LAST_SUPPORTED_YEAR:
            raise ValueError(f"Tax years after {LAST_SUPPORTED_YEAR} are not implemented (got {year})")
    state_expr = pl.col(state_column).cast(pl.Int64)
    if state_id_type == "fips":
        state_expr = state_expr.replace_strict(FIPS_TO_TAXSIM, return_dtype=pl.Int64)
    marginal = None if mtr is None else int(_as_marginal_input(mtr))
    marginal_values = pl.col("mtr") if "mtr" in columns else None
    if eager and marginal_values is not None:
        for code in df.get_column("mtr").fill_null(0).cast(pl.Int64).unique().to_list():
            _as_marginal_input(code)
    # The year outputs follow the years of the data; a lazy plan cannot see them, so without a
    # fixed year they are always present (zero where the law has none).
    if year is not None:
        years = [int(year)]
    elif eager:
        years = df.get_column(year_column).cast(pl.Int64).unique().to_list()
    else:
        years = list(range(FIRST_YEAR_FOR_OUTPUTS, LAST_SUPPORTED_YEAR + 1))
    year_outputs = _year_outputs(years)
    requested = requested_outputs(outputs, (*columns, *OUTPUT_COLUMNS, *MARGINAL_RATE_LABELS, *year_outputs))
    warn_unknown(requested.unknown)
    plan = rust_backend.lazy_taxes(
        lf, year=year, year_column=year_column, state_expr=state_expr, marginal=marginal,
        marginal_values=marginal_values, year_outputs=year_outputs, output_columns=OUTPUT_COLUMNS,
        supported_mstat=SUPPORTED_MSTAT, last_year=LAST_SUPPORTED_YEAR,
        detail=detail, taxsim_names=taxsim_names, behavior=behavior, requested=requested, overrides=overrides,
    )
    if not eager:
        return plan
    try:
        return plan.collect()
    except pl.exceptions.ComputeError as error:
        raise RuntimeError(f"The compiled calculator has no implementation for this case: {error}") from error


def calculate_row(record: Mapping[str, Any], **options: Any) -> dict[str, Any]:
    """Calculate taxes for one household given as a mapping of TAXSIM input names to values.

    `options` are the keyword options of `calculate_taxes`. Returns a plain dict (the input
    plus the output columns), so it can cross a JavaScript/Pyodide boundary as JSON.
    """
    frame = pl.DataFrame({name: [value] for name, value in record.items()})
    return calculate_taxes(frame, **options).row(0, named=True)
