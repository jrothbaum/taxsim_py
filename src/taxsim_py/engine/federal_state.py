"""Federal and state tax resolution."""


from __future__ import annotations
from collections.abc import Callable, Mapping
from concurrent.futures import ThreadPoolExecutor

import polars as pl

from taxsim_py.behavior import BehaviorProfile, TAXSIM_BEHAVIOR
from taxsim_py.calculators.federal import compute_federal_income_tax
from taxsim_py.calculators.payroll import compute_payroll_tax
from taxsim_py.calculators.states import TAXSIM_TO_POSTAL
from taxsim_py.engine.functions import Point, added_columns, in_state, run_functions
from taxsim_py.engine.inputs import OPTIONAL_DOLLAR_INPUTS, taxpayer_count
from taxsim_py.engine.sales_tax import state_sales_tax_deduction
from taxsim_py.engine.state import DEDUCTS_SALES_TAX, FORCE_ITEMIZE, ZERO_BRACKET_ZEROED
from taxsim_py.engine.variables import calculated_names

ITERATIONS = 3
_ROW = "__resolve_row"

StateCalculator = Callable[[pl.LazyFrame, int, BehaviorProfile], pl.LazyFrame]

_SALES_TAX = "__sales_tax"
_DEDUCTION = "state_sales_or_income_tax_ded"
_TIE_TOLERANCE = 1e-6
_PASS = "__resolve_itemized_pass"
# The caller's `scorp`, put back on the result in place of the calculators' total.
_INPUT_SCORP = "__resolve_input_scorp"
_KEYS = [_ROW, _PASS]

# Federal columns state calculators read that an era's federal calculator
# does not compute; states see them as 0 (not itemizing).
_PRE1987_ONLY = (
    "credit", "pre1987_almtax", "pre1987_amex", "pre1987_capded", "pre1987_capgn", "pre1987_chcr",
    "pre1987_deduc", "pre1987_earncr", "pre1987_pref", "pre1987_pretax", "pre1987_taxbc", "pre1987_twoded",
)
_LAW87_ONLY = (
    "actc", "amt", "amt_income", "niit", "cares", "economic_stimulus_rebate", "ccc", "ccc_uncapped", "charity_cash", "eitc", "eitc_before_age_test", "eitc_before_filer_test", "eitc_age_tested_before_filer_test", "eitc_investment_disqualified", "eitc_investment_income",
    "federal_elder", "itemized_before_limit", "nonrefundable_credits", "reported_nonrefundable_credits", "itemized_deduction", "ltg", "making_work_pay", "odc",
    "personal_exemptions", "qbi_deduction", "salt_capped", "salt_over_cap", "schedule_tax", "se_adjustment", "setax",
    "standard_deduction", "tax_before_credits",
)
_LAW60_MISSING = (
    "federal_source_rate", "taxable_social_security", "pre1987_capded", "pre1987_capgn", "pre1987_pref",
    "pre1987_pretax", "pre1987_twoded",
)


def _uncomputed_federal_columns(year: int) -> list[pl.Expr]:
    """Zero (not itemizing) for the state-read federal columns `year`'s law lacks."""
    if year >= 1987:
        return [pl.lit(0.0).alias(c) for c in _PRE1987_ONLY]
    missing = _LAW87_ONLY + (_LAW60_MISSING if year <= 1976 else ())
    return [*(pl.lit(0.0).alias(c) for c in missing), pl.lit(False).alias("itemizes")]


def _federal(
    frame: pl.DataFrame,
    year: int,
    behavior: BehaviorProfile = TAXSIM_BEHAVIOR,
) -> pl.LazyFrame:
    """Lazy federal and payroll plan for one feedback pass, with the sales tax estimate."""
    family_size = taxpayer_count() + pl.col("depx")
    # Resources: AGI plus nontaxable Social Security benefits and transfers.
    resources = pl.col("agi") + pl.col("gssi") - pl.col("taxable_social_security") + pl.col("transfers")
    income_tax = run_functions(compute_federal_income_tax(frame.lazy(), year, behavior), Point.FEDERAL_TAX, "fiitax")
    return compute_payroll_tax(income_tax, year, behavior).with_columns(
        *_uncomputed_federal_columns(year),
        state_sales_tax_deduction(resources, family_size, pl.col("state"), year).alias(_SALES_TAX),
    )


def _state_plan(
    calculator: StateCalculator, rows: pl.LazyFrame, year: int, behavior: BehaviorProfile, state_code: int,
) -> pl.LazyFrame:
    """One state's lazy plan, with the caller's functions (none for state 0, no state)."""
    if not state_code:
        return calculator(rows, year, behavior)
    with in_state(state_code, TAXSIM_TO_POSTAL[state_code]):
        return run_functions(calculator(rows, year, behavior), Point.STATE_TAX, "siitax")


def _state_plans(
    federal: pl.LazyFrame | pl.DataFrame,
    year: int,
    calculators: StateCalculator | Mapping[int, StateCalculator],
    behavior: BehaviorProfile = TAXSIM_BEHAVIOR,
    *,
    only_state: int,
) -> list[pl.LazyFrame]:
    """Lazy state plans: one plan (for `only_state`, when there is one calculator), or one per state partition."""
    if callable(calculators):
        return [_state_plan(calculators, federal.lazy(), year, behavior, only_state)]
    collected = federal.collect() if isinstance(federal, pl.LazyFrame) else federal
    partitions = collected.partition_by("state", as_dict=True)
    missing = sorted(state_code for (state_code,) in partitions if state_code not in calculators)
    if missing:
        raise NotImplementedError(f"No calculator supplied for TAXSIM state code(s): {missing}")
    return [
        _state_plan(calculators[state_code], rows.lazy(), year, behavior, state_code)
        for (state_code,), rows in partitions.items()
    ]


def resolve_federal_and_state(
    raw_df: pl.DataFrame,
    year: int,
    compute_state_tax_fn: StateCalculator | Mapping[int, StateCalculator],
    *,
    keep_intermediate: bool = True,
    keep_columns: tuple[str, ...] = (),
    result_columns: tuple[str, ...] | None = None,
    behavior: BehaviorProfile = TAXSIM_BEHAVIOR,
    max_state_workers: int = 8,
) -> pl.DataFrame:
    """Resolve tax feedback, collecting independent state plans separately.

    Reuse a bounded pool across feedback passes. Each collection honors the
    configured Polars engine; callers running batches concurrently pass one
    state worker to avoid nested Python parallelism.
    """
    options = dict(
        keep_intermediate=keep_intermediate,
        keep_columns=keep_columns,
        result_columns=result_columns,
        behavior=behavior,
    )
    if not callable(compute_state_tax_fn) and len(compute_state_tax_fn) > 1 and max_state_workers > 1:
        with ThreadPoolExecutor(max_workers=min(max_state_workers, len(compute_state_tax_fn))) as executor:
            return _resolve_federal_and_state(raw_df, year, compute_state_tax_fn, state_executor=executor, **options)
    return _resolve_federal_and_state(raw_df, year, compute_state_tax_fn, **options)


def _collect_state_plans(
    plans: list[pl.LazyFrame], executor: ThreadPoolExecutor | None,
) -> list[pl.DataFrame]:
    if executor is None or len(plans) == 1:
        return [plan.collect(engine="auto") for plan in plans]
    return list(executor.map(lambda plan: plan.collect(engine="auto"), plans))


def _column_or_null(name: str, present: set[str]) -> pl.Expr:
    """The column, or nulls where the calculation did not create it (another state's value)."""
    if name in present:
        return pl.col(name)
    # A column a caller's function adds elsewhere can be of any type.
    return pl.lit(None, dtype=pl.Float64 if name in calculated_names() else pl.Null)


def _resolve_federal_and_state(
    raw_df: pl.DataFrame,
    year: int,
    compute_state_tax_fn: StateCalculator | Mapping[int, StateCalculator],
    *,
    keep_intermediate: bool = True,
    keep_columns: tuple[str, ...] = (),
    result_columns: tuple[str, ...] | None = None,
    behavior: BehaviorProfile = TAXSIM_BEHAVIOR,
    state_executor: ThreadPoolExecutor | None = None,
) -> pl.DataFrame:
    """Resolve the federal and state tax interaction.

    Each record is computed with itemizing forced on and forced off, in one
    stacked frame. On every pass the state's income tax (or TAXSIM's
    estimated general sales tax, when larger) feeds the federal itemized
    deduction. The choice with the lower combined tax is kept.
    `compute_state_tax_fn` is one calculator, or a mapping from TAXSIM state
    code to calculator for records from several states. Without
    `keep_intermediate` the state plans keep only `siitax` and whichever of
    `keep_columns` they set. When `result_columns` is supplied, intermediates
    are also discarded before choosing between itemized and standard results.
    """
    base = raw_df.with_row_index(_ROW).with_columns(original_proptax=pl.col("proptax"))
    if _DEDUCTION not in base.columns:
        base = base.with_columns(pl.lit(0.0).alias(_DEDUCTION))
    for optional in ("charity_cash", *OPTIONAL_DOLLAR_INPUTS):
        if optional not in base.columns:
            base = base.with_columns(pl.lit(0.0).alias(optional))
    # The calculators read `scorp` as all S corporation income and `scorpprof` as its service-business part.
    base = base.with_columns(pl.col("scorp").alias(_INPUT_SCORP), scorp=pl.col("scorp") + pl.col("scorpprof"))
    if result_columns is not None and "scorp" in result_columns:
        result_columns = (*result_columns, _INPUT_SCORP)
    only_state = int(base.get_column("state")[0])
    standard = base.with_columns(pl.lit(False).alias(FORCE_ITEMIZE))
    if not behavior.keep_itemized_inputs_when_taking_standard_deduction:
        # The 2026 TAXSIM build zeroes the itemized inputs on its standard-deduction pass, so the
        # state calculation sees no property tax, mortgage interest or other items. It does not
        # force the standard deduction: the state income tax it refills as it iterates is still
        # deducted when larger (the natural choice).
        standard = standard.with_columns(
            proptax=pl.lit(0.0), mortgage=pl.lit(0.0), otheritem=pl.lit(0.0), charity_cash=pl.lit(0.0), othersalt=pl.lit(0.0),
            **{FORCE_ITEMIZE: pl.lit(None, dtype=pl.Boolean)},
        )
    # TAXSIM zeroes the federal zero bracket amount (`comnew(3)`, read by states) only on the pass that
    # forces itemizing.
    stacked = pl.concat(
        [
            base.with_columns(pl.lit(True).alias(FORCE_ITEMIZE), pl.lit(True).alias(_PASS), pl.lit(year < 2024).alias(ZERO_BRACKET_ZEROED)),
            standard.with_columns(pl.lit(False).alias(_PASS), pl.lit(False).alias(ZERO_BRACKET_ZEROED)),
        ],
        how="diagonal_relaxed",
    )

    current = stacked
    if year >= 2018:
        # From 2018 TAXSIM's federal calculation deducts the larger of the state tax and its
        # estimated general sales tax, so its first pass (no state tax yet) already deducts the
        # sales tax. Earlier years read a sales tax input that is never set.
        first = _federal(stacked, year, behavior).select(*_KEYS, pl.col(_SALES_TAX).alias("__first_sales_tax")).collect()
        current = stacked.drop(_DEDUCTION, DEDUCTS_SALES_TAX, strict=False).join(
            first.select(*_KEYS, pl.col("__first_sales_tax").alias(_DEDUCTION), pl.lit(True).alias(DEDUCTS_SALES_TAX)), on=_KEYS, how="left"
        )
    for iteration in range(ITERATIONS - 1):
        federal = _federal(current, year, behavior)
        if iteration == 0 and year >= 2018 and not behavior.pass_first_sales_tax_to_state_calculation:
            # TAXSIM's first state calculation sees no state tax, though the federal one deducted the sales tax.
            federal = federal.with_columns(pl.lit(0.0).alias(_DEDUCTION))
        # TAXSIM deducts the larger of state income tax and its estimated
        # general sales tax federally.
        deduction = pl.concat(
            _collect_state_plans(
                [plan.select(
                    *_KEYS,
                    pl.max_horizontal(pl.col("siitax").clip(0, None), _SALES_TAX).alias(_DEDUCTION),
                    (pl.col("siitax") <= pl.col(_SALES_TAX)).alias(DEDUCTS_SALES_TAX),
                )
                for plan in _state_plans(federal, year, compute_state_tax_fn, behavior, only_state=only_state)],
                state_executor,
            )
        )
        current = stacked.drop(_DEDUCTION, DEDUCTS_SALES_TAX, strict=False).join(deduction, on=_KEYS, how="left")
    # State calculators may rewrite federal columns (projected years deflate
    # them in place), so the result keeps the federal pass's own columns and
    # takes only the columns each state adds. A column a caller's function added keeps its last value.
    if callable(compute_state_tax_fn) and result_columns is not None:
        federal = _federal(current, year, behavior)
        present = set(federal.collect_schema().names())
        passed_on = set(added_columns(federal))
        saved = {}
        for column in result_columns:
            if column in present and column not in passed_on:
                name = f"__resolve_federal_{column}"
                while name in present:
                    name += "_"
                present.add(name)
                saved[column] = name
        federal = federal.with_columns(pl.col(column).alias(name) for column, name in saved.items())
        plan = _state_plan(compute_state_tax_fn, federal, year, behavior, only_state)
        made = set(plan.collect_schema().names())
        out = plan.select(*_KEYS, *(_column_or_null(saved.get(column, column), made).alias(column) for column in result_columns)).collect()
    else:
        federal = _federal(current, year, behavior).collect()
        final_plans = _state_plans(federal, year, compute_state_tax_fn, behavior, only_state=only_state)
        if not keep_intermediate:
            # Only the state tax, plus any requested columns the calculator sets.
            final_plans = [
                plan.select(*_KEYS, "siitax", *[c for c in keep_columns if c in plan.collect_schema().names()])
                for plan in final_plans
            ]
        state_out = pl.concat(_collect_state_plans(final_plans, state_executor), how="diagonal_relaxed")
        federal = federal.drop(c for c in added_columns(federal) if c in state_out.columns)
        state_columns = [c for c in state_out.columns if c not in federal.columns]
        out = federal.join(state_out.select(*_KEYS, *state_columns), on=_KEYS).drop(_SALES_TAX, DEDUCTS_SALES_TAX)
        if result_columns is not None:
            made = set(out.columns)
            out = out.select(*_KEYS, *(_column_or_null(column, made).alias(column) for column in result_columns))

    itemized = out.filter(pl.col(_PASS)).sort(_ROW)
    standard = out.filter(~pl.col(_PASS)).sort(_ROW)
    # Ties (to round-off) go to the standard deduction, as in TAXSIM.
    itemize_wins = (
        (itemized.get_column("fiitax") + itemized.get_column("siitax"))
        < (standard.get_column("fiitax") + standard.get_column("siitax")) - _TIE_TOLERANCE
    )
    columns = [c for c in itemized.columns if c not in (*_KEYS, FORCE_ITEMIZE, _INPUT_SCORP)]
    resolved = {col: itemized.get_column(col).zip_with(itemize_wins, standard.get_column(col)) for col in columns}
    if "scorp" in resolved and _INPUT_SCORP in itemized.columns:
        resolved["scorp"] = itemized.get_column(_INPUT_SCORP)
    return pl.DataFrame(resolved)
