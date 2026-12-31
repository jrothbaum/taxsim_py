"""New Mexico personal income tax calculator."""


from __future__ import annotations
import math

import polars as pl

from taxsim_py.engine.functions import Point, run_functions
from taxsim_py.calculators.federal_pre1987 import PRE1987_PARAMS
from taxsim_py.engine.brackets import bracket_rate, bracket_tax
from taxsim_py.engine.inputs import aged_count, federal_exemption_count, files_head_of_household, files_joint, files_separate, files_single, is_dependent_filer, taxpayer_count
from taxsim_py.engine.schema import PARAMETERS_ROOT, YearParams, load_yaml, resolve_year
from taxsim_py.engine.state import by_filing_status, checkpoint, dividend_input_adjustment, federal_zero_bracket, household_income, interpolate_table, itemize_choice, local_taxes, unemployment_total, with_state_detail
from taxsim_py.behavior import BehaviorProfile, TAXSIM_BEHAVIOR
from taxsim_py.engine.state_extrapolation import deflate_for_extrapolation, resolve_state_year

NM_PARAMS = load_yaml(PARAMETERS_ROOT / "states" / "nm" / "income_tax.yaml")
CAPITAL_GAINS_PARAMS = load_yaml(PARAMETERS_ROOT / "national" / "capital_gains.yaml")
_STATUSES = ["single", "married_joint", "married_separate", "head_of_household"]


def _pre1987_brackets(kind: str, p: YearParams) -> list[list[float]]:
    factor = p.num("rate_factor")
    rows = []
    for index, (start, rate_pct) in enumerate(p.value("brackets_percent", kind), start=1):
        rate_pct = math.floor(10.0 * float(rate_pct) * factor + 0.5) / 10.0
        if index == 14 and p.in_effect("bracket_14_rate_percent"):
            rate_pct = p.num("bracket_14_rate_percent")
        rows.append([float(start), rate_pct / 100.0])
    return rows


def _schedule(lookup, taxinc: pl.Expr, status: pl.Expr, sep: pl.Expr, p: YearParams) -> pl.Expr:
    """Apply `lookup` (bracket_tax or bracket_rate) to New Mexico's schedule for each filing status."""
    if p.in_effect("brackets_percent"):
        return (
            pl.when(status == "single")
            .then(lookup(taxinc, _pre1987_brackets("single", p)))
            .when(status == "married_separate")
            .then(lookup(taxinc, _pre1987_brackets("separate", p)))
            .otherwise(lookup(taxinc, _pre1987_brackets("married", p)))
        )
    tables = p.value("brackets")
    married = lookup(taxinc * sep, tables["married"])
    if lookup is bracket_tax:
        married = married / sep
    if "married_separate" in tables:
        married = pl.when(status == "married_separate").then(
            lookup(taxinc, tables["married_separate"])
        ).otherwise(lookup(taxinc, tables["married"]))
    result = pl.when(status == "single").then(lookup(taxinc, tables["single"]))
    if "head_of_household" in tables:
        result = result.when(status == "head_of_household").then(lookup(taxinc, tables["head_of_household"]))
    return result.otherwise(married)


def compute_nm_tax(df: pl.DataFrame, year: int, behavior: BehaviorProfile = TAXSIM_BEHAVIOR) -> pl.DataFrame:
    """Calculate New Mexico income tax for each row."""
    effective_year, flate = resolve_state_year(year, behavior, NM_PARAMS)
    y = effective_year
    p = YearParams(NM_PARAMS, effective_year)
    dividend_adjustment = dividend_input_adjustment()
    hh = household_income(behavior)
    business = pl.col("psemp") + pl.col("ssemp") + pl.col("pwages").clip(None, 0) + pl.col("swages").clip(None, 0)
    modagi = (
        pl.col("pwages").clip(0, None) + pl.col("swages").clip(0, None) + unemployment_total()
        + business.clip(0, None) + pl.col("ltcg").clip(0, None) + pl.col("stcg").clip(0, None)
        + pl.col("dividends") + dividend_adjustment + pl.col("intrec") + pl.col("gssi") + pl.col("pensions") + pl.col("otherprop")
    )
    # Business and S corporation income, which are not deflated in projected years.
    business_income = sum(pl.col(c).clip(0, None) for c in ("pbusinc", "pprofinc", "scorp", "sbusinc", "sprofinc"))
    df = df.with_columns(nm_household_income=hh, nm_modagi=modagi, nm_business=business_income)
    df = deflate_for_extrapolation(df, flate, extra=("nm_household_income", "nm_modagi"))

    status = pl.col("filing_status")
    is_single = files_single()
    is_joint = files_joint()
    is_sep = files_separate()
    is_hoh = files_head_of_household()
    sep = pl.when(is_sep).then(2.0).otherwise(1.0)
    txp = taxpayer_count()
    aged = aged_count()
    dependent_filer = is_dependent_filer()
    depx = pl.col("depx")
    exemps = federal_exemption_count(y)
    fed_agi = pl.col("agi")
    salt_ded = pl.col("state_sales_or_income_tax_ded")
    modagi = pl.col("nm_modagi") + pl.col("nm_business")

    # --- Federal values ---
    if y <= 1986:
        fed_deduc = local_taxes() + pl.col("otheritem") + pl.col("mortgage") + salt_ded
        fed_zbr = by_filing_status({s: resolve_year(PRE1987_PARAMS["standard_deduction"][s], y) for s in _STATUSES})
        fed_itemizes = fed_deduc > fed_zbr if y <= 1981 else itemize_choice(fed_deduc > fed_zbr)
        capgn = pl.col("pre1987_capgn")
        fed_ccc = pl.col("federal_chcr")
        amex = pl.col("pre1987_amex")
    else:
        fed_itemizes = pl.col("itemizes")
        fed_deduc = pl.col("itemized_deduction")
        fed_zbr = pl.when(fed_itemizes).then(0.0).otherwise(pl.col("standard_deduction"))
        fullcg = pl.col("stcg") + pl.col("ltcg")
        loss_limit = float(resolve_year(CAPITAL_GAINS_PARAMS["net_capital_loss_limit"], y))
        capgn = pl.max_horizontal(fullcg, -loss_limit / flate / sep)
        fed_ccc = pl.col("federal_chcr")
        amex = pl.col("personal_exemptions")

    # --- New Mexico AGI ---
    share = p.num("capital_gains_deduction_share")
    if p.in_effect("taxsim_capital_gains_deduction_share") and not behavior.set_new_mexico_capital_gains_share_per_statute:
        share = p.num("taxsim_capital_gains_deduction_share")
    floor = p.num("capital_gains_deduction_floor")
    cgded = pl.when(capgn > 0).then(
        pl.min_horizontal(capgn, pl.max_horizontal(pl.lit(floor), share * capgn))
    ).otherwise(0.0) / sep
    if y >= 2022 and not behavior.compute_new_mexico_capital_gains_deduction_per_statute:
        # TAXSIM from 2022: the larger of the floor (halved on separate returns) and the share of the gain,
        # even above the gain; from 2025 the gain up to the floor, never halved.
        if y <= 2024:
            cgded = pl.when(capgn > 0).then(pl.max_horizontal(pl.lit(floor) / sep, share * capgn)).otherwise(0.0)
        else:
            cgded = pl.when(capgn > 0).then(pl.min_horizontal(capgn, pl.lit(floor))).otherwise(0.0)
    agi = fed_agi - cgded
    if 1984 <= y <= 1989:
        # Benefits are exempt; TAXSIM adds them a second time instead.
        sign = -1.0 if behavior.exempt_new_mexico_social_security_1984_1989 else 1.0
        agi = agi + sign * pl.col("taxable_social_security")
    if p.in_effect("social_security_exemption_agi_limit"):
        limit = by_filing_status(p.value("social_security_exemption_agi_limit"))
        agi = agi - pl.when(fed_agi < limit).then(pl.col("taxable_social_security")).otherwise(0.0)
    df, (agi, fed_agi) = checkpoint(df, nm_agi=agi, nm_fed_agi=fed_agi)
    df = run_functions(df, Point.STATE_AGI, "nm_agi")

    # --- Deduction for taxpayers 65 or older ---
    elded = pl.lit(0.0)
    if p.in_effect("aged_deduction") and y <= 1984:
        elded = p.num("aged_deduction") * aged
    elif p.in_effect("aged_deduction"):
        tables = p.value("aged_deduction")
        # TAXSIM tests federal AGI, which differs from New Mexico's once Social Security is exempt.
        test_agi = agi if behavior.test_new_mexico_aged_deduction_on_state_agi else fed_agi - 0.0015
        amount = (
            pl.when(is_single).then(interpolate_table(test_agi, tables["single"]))
            .when(is_sep).then(interpolate_table(test_agi, tables["married_separate"]))
            .otherwise(interpolate_table(test_agi, tables["married"]))
        )
        elded = amount * (aged if y <= 1986 else pl.min_horizontal(aged, txp))

    # --- Deductions ---
    xitded = pl.when(fed_itemizes).then(
        (fed_deduc - pl.min_horizontal(fed_deduc - fed_zbr, salt_ded)).clip(0, None)
    ).otherwise(0.0)
    if p.in_effect("standard_deduction"):
        stded = by_filing_status(p.value("standard_deduction"))
    else:
        stded = fed_zbr
    if not behavior.compute_new_mexico_deductions_per_statute:
        # TAXSIM follows the NM line 10 worksheet for the state tax share of the capped SALT
        # deduction, and keeps the federal standard deduction even when the federal return itemizes.
        state_and_property = salt_ded + local_taxes()
        income_share = pl.when(state_and_property > 0).then(salt_ded / state_and_property).otherwise(0.0)
        capped = pl.min_horizontal(state_and_property, 10_000.0 / sep)
        removed_limit = fed_deduc.clip(0, None)
        if p.in_effect("taxsim_worksheet_standard_deduction"):
            addition = p.value("taxsim_worksheet_standard_deduction_aged_addition")
            standard = by_filing_status(p.value("taxsim_worksheet_standard_deduction")) + pl.min_horizontal(
                aged, txp
            ) * pl.when(is_joint).then(float(addition["married_joint"])).otherwise(float(addition["other"]))
            removed_limit = (fed_deduc - standard).clip(0, None)
        removed = pl.min_horizontal(capped * income_share, removed_limit)
        xitded = pl.when(fed_itemizes).then(fed_deduc - removed).otherwise(0.0)
        if 1991 <= y <= 2024:
            stded = federal_zero_bracket()
        elif y >= 2025:
            # From 2025 TAXSIM reads the federal standard deduction directly, so it is never zeroed.
            stded = pl.col("standard_deduction")
            if not behavior.limit_new_mexico_dependent_filer_standard_deduction_per_statute:
                # ... and the dependent filer's limit is not applied to the amount it reads.
                federal_amounts = YearParams(load_yaml(PARAMETERS_ROOT / "national" / "income_tax.yaml"), y)
                stded = pl.when(dependent_filer).then(
                    by_filing_status({s: float(federal_amounts.num("standard_deduction", "single" if s == "married_separate" else s)) / flate for s in _STATUSES})
                ).otherwise(stded)
    df, (deduc, xitded, stded) = checkpoint(
        df,
        nm_deduc=pl.max_horizontal(xitded, stded),
        nm_xitded=xitded,
        nm_stded=stded,
    )

    # --- Exemptions ---
    if p.in_effect("exemption_per_person"):
        exemp = p.num("exemption_per_person") * exemps
    else:
        exemp = amex
    if p.in_effect("low_income_exemption_amount"):
        income_limit = pl.when(is_single).then(p.num("low_income_exemption_income_limit", "single")).otherwise(
            p.num("low_income_exemption_income_limit", "other") / sep
        )
        start = by_filing_status({s: resolve_year(v, y) for s, v in p["low_income_exemption_phaseout_start"].items()})
        rate = by_filing_status(p["low_income_exemption_phaseout_rate"])
        per_person = (p.num("low_income_exemption_amount") - rate * (fed_agi - start).clip(0, None)).clip(0, None)
        # The federal exemption count is deflated with other federal values
        # when a later year is projected.
        exemp = exemp + pl.when(fed_agi <= income_limit).then(exemps / flate * per_person).otherwise(0.0)
    exemp = pl.when(dependent_filer).then(0.0).otherwise(exemp)
    cerdep = pl.when(is_joint | is_hoh).then(p.num("dependent_deduction") * (depx - 1).clip(0, None)).otherwise(0.0)
    df, (taxinc,) = checkpoint(df, nm_taxinc=(agi - elded - deduc - exemp - cerdep).clip(0, None))
    df = run_functions(df, Point.STATE_TAXABLE_INCOME, "nm_taxinc")
    df, (statax,) = checkpoint(df, nm_table_tax=_schedule(bracket_tax, taxinc, status, sep, p))
    rate = _schedule(bracket_rate, taxinc, status, sep, p)

    # --- Refundable credits ---
    # Taxpayers 65 or older add one to household size (TAXSIM: two from 1985).
    ncred = (txp + depx + aged).clip(None, 6).floor()
    if not behavior.count_new_mexico_aged_once_in_rebate:
        ncred = (txp + depx + 2 * aged).clip(None, 6).floor()
    ycred = pl.lit(0.0)
    for size in range(1, 7):
        if y in (2022, 2023) and not behavior.use_new_mexico_low_income_rebate_per_statute:
            inflation = p.num("taxsim_low_income_rebate_inflation")
            rows = [[float(row[0]), float(row[size])] for row in p["taxsim_low_income_rebate"]]
            lookup = inflation * interpolate_table(modagi - 0.01, rows)
        elif y >= 2024 and not behavior.use_new_mexico_low_income_rebate_per_statute:
            if p.in_effect("taxsim_low_income_rebate_table"):
                rows = [[float(row[0]), float(row[size])] for row in p.value("taxsim_low_income_rebate_table")]
                lookup = interpolate_table(modagi, rows)
            else:
                lookup = pl.lit(0.0)
        elif p.in_effect("low_income_rebate_steps"):
            table = [[float(a), float(b)] for a, b in p.value("low_income_rebate_steps")[size - 1]]
            lookup = bracket_rate(modagi, table)
        else:
            table = [[float(row[0]), float(row[size])] for row in p.value("low_income_rebate")]
            lookup = interpolate_table(modagi, table)
        ycred = pl.when(ncred == size).then(lookup).otherwise(ycred)
    ycred = pl.when(dependent_filer).then(0.0).otherwise(ycred)
    if y <= 1985:
        xtra = (p.num("food_credit") + p.num("medical_credit")) * ncred
    elif y <= 1989:
        xtra = pl.when(ycred > 0).then((txp + depx) * p.num("food_credit")).otherwise(0.0)
    elif p.in_effect("food_credit_by_income"):
        food = p.value("food_credit_by_income")
        hh = pl.col("nm_household_income")
        xtra = pl.when(is_single).then(interpolate_table(hh, food["single"])).otherwise(
            interpolate_table(hh / sep, food["married"])
        ) * (txp + depx)
    else:
        xtra = pl.lit(0.0)
    chcr = pl.lit(0.0)
    if p.in_effect("child_care_income_limit"):
        children = depx.clip(None, float(p["child_care_max_children"]))
        expense = pl.min_horizontal(
            float(p["child_care_expense_share"]) * pl.col("childcare"), float(p["child_care_cap_per_child"]) * children
        )
        chcr = pl.when(modagi < p.num("child_care_income_limit")).then(
            (pl.min_horizontal(pl.lit(float(p["child_care_credit_cap"])), expense) - fed_ccc).clip(0, None)
        ).otherwise(0.0)
    match_rate = p.num("eitc_match_rate")
    if p.in_effect("taxsim_eitc_match_rate") and not behavior.use_new_mexico_working_families_rates_per_statute:
        match_rate = p.num("taxsim_eitc_match_rate")
    eitc_base = pl.col("eitc")
    if year >= 2021:
        # A taxpayer aged 18 to 24 gets the match on the credit before the federal minimum-age test (NMSA 7-2-18.15). The
        # credit before the age test is not deflated in a projected year, so it is divided by the projection factor here.
        young = pl.col("page").is_between(18, 24) | pl.col("sage").is_between(18, 24)
        eitc_base = pl.when(young).then(pl.col("eitc_before_age_test") / flate).otherwise(pl.col("eitc"))
    earncr = match_rate * eitc_base
    # Property tax rebate for taxpayers 65 or older.
    ptax = pl.col("proptax") + float(p["property_rebate_rent_share"]) * pl.col("rentpaid")
    pmax = interpolate_table(modagi, p["property_rebate_threshold"])
    pcred = pl.when((aged > 0) & (modagi <= float(p["property_rebate_income_limit"]))).then(
        (ptax - pmax).clip(0, None).clip(None, float(p["property_rebate_max"]) / sep)
    ).otherwise(0.0)
    ctc = pl.lit(0.0)
    if p.in_effect("child_tax_credit"):
        # Right-closed tiers: income at a threshold takes the lower row.
        rows = p.value("child_tax_credit")
        ctc = bracket_rate(pl.col("nm_fed_agi") - 0.005, rows) * pl.col("dep18") / sep
        if not behavior.use_new_mexico_published_child_tax_credit:
            # TAXSIM interpolates a six-row table of the 2023 amounts and scales it by an index.
            ctc = (
                interpolate_table(pl.col("nm_fed_agi") - 0.1, p.value("taxsim_child_tax_credit"))
                * pl.col("dep18")
                * p.num("taxsim_child_tax_credit_index")
            )
    credit = ycred + xtra + chcr + pcred + earncr + ctc
    statax = statax - credit

    return with_state_detail(
        df.with_columns(siitax=statax * flate),
        agi=agi,
        exemptions=exemp + elded,
        standard_deduction=stded,
        itemized_deductions=xitded,
        taxable_income=taxinc,
        property_credit=pcred,
        child_care_credit=chcr,
        eic=earncr,
        credits=credit,
        rate=rate,
    )
