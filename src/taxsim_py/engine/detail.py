"""Meaningfully named detailed outputs (`idtl=2`) and their TAXSIM compatibility labels.

Each output is one `DetailLine` in `FEDERAL_DETAIL` or `STATE_DETAIL`: its
public name, its TAXSIM label, and the calculation column it reports (or, for
a line TAXSIM fills differently by era, a function of the calculation's
columns). Both engines produce the columns the lines read (`detail_sources`),
so adding a line for a value either engine already has is one row here.
"""

from dataclasses import dataclass
from typing import Callable

import polars as pl

from taxsim_py.behavior import BehaviorProfile, TAXSIM_BEHAVIOR


class Columns:
    """The calculation's columns, as the detail lines read them."""

    def __init__(self, present: set[str], year: pl.Expr, behavior: BehaviorProfile) -> None:
        self.present = present
        self.year = year
        self.behavior = behavior
        # Pre-1987 law fills different slots, from the `pre1987_` columns.
        self.pre = year < 1987

    def __call__(self, name: str) -> pl.Expr:
        """The column, 0 where the calculation left it unset or never computed it."""
        return pl.col(name).cast(pl.Float64).fill_null(0.0) if name in self.present else pl.lit(0.0)

    def flag(self, name: str) -> pl.Expr:
        """A yes/no column (either engine's encoding), false where unset."""
        return pl.col(name).cast(pl.Boolean).fill_null(False) if name in self.present else pl.lit(False)


@dataclass(frozen=True)
class DetailLine:
    """One detailed output.

    `source` is the calculation column reported as is, or a function of the
    columns; a function names the columns it reads in `reads`.
    """

    name: str
    taxsim: str
    source: str | Callable[[Columns], pl.Expr]
    reads: tuple[str, ...] = ()

    @property
    def sources(self) -> tuple[str, ...]:
        return (self.source,) if isinstance(self.source, str) else self.reads

    def expression(self, c: Columns) -> pl.Expr:
        value = c(self.source) if isinstance(self.source, str) else self.source(c)
        return value.alias(self.name)


def _nonrefundable_credits(c: Columns) -> pl.Expr:
    # Nonrefundable credits, reported as tax before credits once they reach it.
    nonrefundable = pl.when(c.year == 2021).then(0.0).otherwise(c("ccc") + c("odc")) + c("elderly_credit_raw")
    modern = pl.when(c.year < 1998).then(c("nonrefundable_credits")).otherwise(
        pl.min_horizontal(nonrefundable, c("tax_before_credits").clip(0, None))
    )
    return pl.when(c.pre).then(c("credit")).otherwise(modern)


def _standard_deduction(c: Columns) -> pl.Expr:
    zeroed = c.flag("zero_bracket_zeroed") if "zero_bracket_zeroed" in c.present else c.flag("itemizes")
    return (
        pl.when(c.pre).then(c("pre1987_zbr"))
        .when(zeroed & (c.year < 2024)).then(0.0)
        .otherwise(c("standard_deduction"))
    )


def _by_era(pre1987: str, modern: str) -> Callable[[Columns], pl.Expr]:
    return lambda c: pl.when(c.pre).then(c(pre1987)).otherwise(c(modern))


# Federal lines, in TAXSIM's order, then those TAXSIM does not print.
FEDERAL_DETAIL = (
    DetailLine(
        "federal_nonrefundable_credits", "credits", _nonrefundable_credits,
        ("credit", "ccc", "odc", "elderly_credit_raw", "nonrefundable_credits", "tax_before_credits"),
    ),
    DetailLine("federal_adjusted_gross_income", "v10", "agi"),
    DetailLine("federal_taxable_unemployment_compensation", "v11", "taxable_unemployment"),
    DetailLine("federal_taxable_social_security_benefits", "v12", "taxable_social_security"),
    DetailLine(
        "federal_standard_deduction", "v13", _standard_deduction,
        ("pre1987_zbr", "zero_bracket_zeroed", "itemizes", "standard_deduction"),
    ),
    DetailLine(
        "federal_personal_exemptions", "v14", _by_era("pre1987_amex", "personal_exemptions"),
        ("pre1987_amex", "personal_exemptions"),
    ),
    DetailLine("federal_exemption_phaseout", "v15", "exemption_phaseout"),
    DetailLine(
        "federal_itemized_deduction_phaseout", "v16",
        lambda c: pl.when(c.pre | c.flag("itemizes") | (c.year > 2003)).then(c("deduction_phaseout")).otherwise(0.0),
        ("itemizes", "deduction_phaseout"),
    ),
    DetailLine(
        "federal_itemized_deductions", "v17",
        lambda c: pl.when(c.pre).then(c("pre1987_deduc"))
        .when(c.flag("itemizes")).then(c("itemized_deduction"))
        .otherwise(0.0),
        ("pre1987_deduc", "itemizes", "itemized_deduction"),
    ),
    DetailLine(
        "federal_taxable_income", "v18", _by_era("pre1987_taxinc", "taxable_income"),
        ("pre1987_taxinc", "taxable_income"),
    ),
    DetailLine(
        "federal_income_tax_before_credits", "v19", _by_era("regular_tax", "schedule_tax"),
        ("regular_tax", "schedule_tax"),
    ),
    DetailLine("federal_exemption_surtax", "v20", "exemption_surtax"),
    DetailLine(
        "federal_general_tax_credit", "v21",
        lambda c: pl.when(c.pre).then(c("pre1987_gencr")).otherwise(0.0),
        ("pre1987_gencr",),
    ),
    DetailLine(
        "federal_child_tax_credit", "v22",
        lambda c: pl.when(c.year == 2021).then(c("odc") + c("actc")).otherwise(c("odc")),
        ("odc", "actc"),
    ),
    DetailLine("federal_additional_child_tax_credit", "v23", "actc"),
    DetailLine("federal_child_and_dependent_care_credit", "v24", "federal_chcr"),
    DetailLine(
        "federal_earned_income_tax_credit", "v25", _by_era("pre1987_earncr", "eitc"), ("pre1987_earncr", "eitc")
    ),
    DetailLine(
        "federal_alternative_minimum_taxable_income", "v26", _by_era("pre1987_alminy", "amt_income"),
        ("pre1987_alminy", "amt_income"),
    ),
    DetailLine(
        "federal_alternative_minimum_tax", "v27", _by_era("pre1987_almtax", "amt"), ("pre1987_almtax", "amt")
    ),
    DetailLine(
        "federal_regular_income_tax", "v28", _by_era("pre1987_taxbc", "regular_tax"), ("pre1987_taxbc", "regular_tax")
    ),
    DetailLine("federal_payroll_tax", "v29", "fica"),
    # TAXSIM's slot 182 (`ssearn`) is never assigned.
    DetailLine(
        "federal_social_security_taxable_earnings", "v42",
        lambda c: c("social_security_earnings") if c.behavior.report_social_security_taxable_earnings else pl.lit(0.0),
        ("social_security_earnings",),
    ),
    DetailLine("federal_net_investment_income_tax", "v43", "niit"),
    DetailLine("federal_additional_medicare_tax", "v44", "addmed"),
    DetailLine("federal_recovery_rebate_credit", "v45", "cares"),
    # Not in TAXSIM's output; `qbid` is this package's own label.
    DetailLine("federal_qualified_business_income_deduction", "qbid", "qbi_deduction"),
)


def _household_income(c: Columns) -> pl.Expr:
    from taxsim_py.engine.state import household_income

    # The result frame holds the inputs as given, with `scorpprof` apart from `scorp`.
    return household_income(c.behavior, pl.col("scorp") + pl.col("scorpprof"))


# State lines, in TAXSIM's order (the state routines' shared `/calc/` block).
# The calculation columns are those `engine.state.with_state_detail` sets, in
# the law year's dollars (deflated in projected years, as TAXSIM reports
# them); a calculator that sets none reports 0, as TAXSIM zeroes the block
# before every state call. Household income and rent are undeflated inputs.
STATE_DETAIL = (
    DetailLine("state_household_income", "v30", _household_income),
    DetailLine("state_rent_paid", "v31", lambda c: c("rentpaid")),
    DetailLine("state_adjusted_gross_income", "v32", "state_adjusted_gross_income"),
    DetailLine("state_exemptions", "v33", "state_exemptions"),
    DetailLine("state_standard_deduction", "v34", "state_standard_deduction"),
    DetailLine("state_itemized_deductions", "v35", "state_itemized_deductions"),
    DetailLine("state_taxable_income", "v36", "state_taxable_income"),
    DetailLine("state_property_tax_credit", "v37", "state_property_credit"),
    DetailLine("state_child_and_dependent_care_credit", "v38", "state_child_and_dependent_care_credit"),
    DetailLine("state_earned_income_tax_credit", "v39", "state_earned_income_tax_credit"),
    DetailLine("state_total_credits", "v40", "state_total_credits"),
    DetailLine(
        "state_marginal_rate_percent", "v41", lambda c: 100.0 * c("state_marginal_rate"), ("state_marginal_rate",)
    ),
    # TAXSIM never sets the tax before credits it prints.
    DetailLine("state_tax_before_credits", "staxbc", lambda c: pl.lit(0.0)),
)

FEDERAL_DETAIL_NAME_TO_TAXSIM = {line.name: line.taxsim for line in FEDERAL_DETAIL}
FEDERAL_DETAIL_COLUMNS = tuple(FEDERAL_DETAIL_NAME_TO_TAXSIM)
TAXSIM_FEDERAL_DETAIL_COLUMNS = tuple(FEDERAL_DETAIL_NAME_TO_TAXSIM.values())
STATE_DETAIL_NAME_TO_TAXSIM = {line.name: line.taxsim for line in STATE_DETAIL}
STATE_DETAIL_COLUMNS = tuple(STATE_DETAIL_NAME_TO_TAXSIM)
TAXSIM_STATE_DETAIL_COLUMNS = tuple(STATE_DETAIL_NAME_TO_TAXSIM.values())
DETAIL_NAME_TO_TAXSIM = {**FEDERAL_DETAIL_NAME_TO_TAXSIM, **STATE_DETAIL_NAME_TO_TAXSIM}
# The state calculation columns the state lines report.
STATE_DETAIL_SOURCES = {line.name: s for line in STATE_DETAIL for s in line.sources}


def detail_sources(lines=(*FEDERAL_DETAIL, *STATE_DETAIL)) -> tuple[str, ...]:
    """The calculation columns `lines` read, each once, in order."""
    return tuple(dict.fromkeys(s for line in lines for s in line.sources))


def federal_detail(
    frame: pl.DataFrame | pl.LazyFrame, year: pl.Expr, behavior: BehaviorProfile = TAXSIM_BEHAVIOR
) -> list[pl.Expr]:
    """Expressions for `FEDERAL_DETAIL_COLUMNS` over a frame holding the calculation's columns."""
    c = Columns(set(frame.collect_schema().names()), year, behavior)
    return [line.expression(c) for line in FEDERAL_DETAIL]


def state_detail(
    frame: pl.DataFrame | pl.LazyFrame, behavior: BehaviorProfile = TAXSIM_BEHAVIOR, year: pl.Expr | None = None
) -> list[pl.Expr]:
    """Expressions for `STATE_DETAIL_COLUMNS` over a frame holding the calculation's columns.

    Without a state every line is 0 except household income, a total of the inputs.
    """
    c = Columns(set(frame.collect_schema().names()), year if year is not None else pl.lit(0), behavior)
    has_state = pl.col("state") > 0
    return [
        (line.expression(c) if line.name == "state_household_income" else pl.when(has_state).then(line.expression(c)).otherwise(0.0)).alias(line.name)
        for line in STATE_DETAIL
    ]
