"""Virginia individual income tax calculator."""


from __future__ import annotations
import polars as pl

from taxsim_py.engine.functions import Point, run_functions
from taxsim_py.engine.brackets import bracket_rate, bracket_tax
from taxsim_py.engine.inputs import aged_count, files_head_of_household, files_joint, files_separate, files_single, taxpayer_count
from taxsim_py.engine.schema import PARAMETERS_ROOT, YearParams, load_yaml
from taxsim_py.engine.state import (
    allocate_pensions,
    by_filing_status,
    checkpoint,
    dividend_input_adjustment,
    local_taxes,
    pre1987_federal_itemizing,
    split_agi,
    with_state_detail,
)
from taxsim_py.behavior import BehaviorProfile, TAXSIM_BEHAVIOR
from taxsim_py.engine.state_extrapolation import deflate_for_extrapolation, resolve_state_year

VA_PARAMS = load_yaml(PARAMETERS_ROOT / "states" / "va" / "income_tax.yaml")


def compute_va_tax(df: pl.DataFrame, year: int, behavior: BehaviorProfile = TAXSIM_BEHAVIOR) -> pl.DataFrame:
    """Calculate Virginia income tax for each row."""
    effective_year, flate = resolve_state_year(year, behavior, VA_PARAMS)
    y = effective_year
    p = YearParams(VA_PARAMS, effective_year)
    df = df.with_columns(va_schede=pl.col("otherprop") + (pl.col("scorp") if year >= 1987 else 0.0))
    dividend_adjustment = dividend_input_adjustment()
    # Self-employment tax (`comnew(175)`) is not deflated in projected years.
    df = deflate_for_extrapolation(df, flate, extra=("va_schede",))

    is_joint = files_joint()
    is_sep = files_separate()
    is_hoh = files_head_of_household()
    single_type = (files_single()) | is_hoh
    sep = pl.when(is_sep).then(2.0).otherwise(1.0)
    txp = taxpayer_count()
    aged = aged_count()
    depx = pl.col("depx")
    fed_agi = pl.col("agi")
    salt = pl.col("state_sales_or_income_tax_ded")

    # --- AGI (unemployment compensation is not taxed) ---
    agi = fed_agi - pl.col("taxable_unemployment")
    if p.in_effect("aged_deduction"):
        agi = agi - p.num("aged_deduction") * aged
    if 1982 <= y <= 1986:
        agi = agi + pl.col("pre1987_twoded")
    if y >= 1984:
        agi = agi - pl.col("taxable_social_security")
    df, (agi,) = checkpoint(df, va_agi=agi)
    df = run_functions(df, Point.STATE_AGI, "va_agi")
    detail_agi = agi

    # No return below the filing minimum.
    m = p.value("filing_minimum") if p.in_effect("filing_minimum") else None
    if m is None:
        must_file = pl.lit(True)
    elif not isinstance(m, dict):
        must_file = agi >= m
    elif "per_taxpayer" in m:
        must_file = agi >= m["per_taxpayer"] * txp / sep
    else:
        must_file = agi >= pl.when(is_joint | is_sep).then(m["married"]).otherwise(m["single"]) / sep

    # --- Retirement subtraction (1989) and age deduction (1990+) ---
    pensions = pl.col("pensions")
    elder = pl.lit(0.0)
    if p.in_effect("retirement_subtraction"):
        r = p.value("retirement_subtraction")
        subtraction = (
            pl.when(pensions <= r["full_limit"]).then(pensions.clip(0, r["full_limit"]))
            .when((pensions >= r["partial_start"]) & (pensions <= r["partial_end"]))
            .then(((r["base"] - pensions) / r["divisor"]).clip(0, r["cap"]))
            .otherwise(0.0)
        )
        agi = agi - pl.when(aged >= 1).then(subtraction).otherwise(0.0)
        if not behavior.deduct_virginia_age_deduction_per_statute and p.in_effect("taxsim_age_deduction_with_retirement_subtraction"):
            # TAXSIM goes on to the age deduction in 1989 as well (with the 12,000 it uses from 1990).
            amount = p.num("taxsim_age_deduction_with_retirement_subtraction")
            limits = p.value("taxsim_age_deduction_income_limit")
            ylimit = pl.when(txp > 1).then(float(limits["married_joint"])).otherwise(float(limits["single"]))
            over = (fed_agi - pl.col("taxable_social_security") - ylimit).clip(0, None)
            oldest = float(p.value("taxsim_age_deduction_oldest"))
            elder = pl.when(pl.col("page") >= 82).then(oldest).when(aged == 1).then(0.0).otherwise((aged * amount - over).clip(0, None))
            elder = elder + pl.when((txp > 1) & (pl.col("sage") >= 82)).then(oldest).otherwise(0.0)
            elder = pl.when(aged >= 1).then(elder).otherwise(0.0)
            agi = agi - elder
    elif p.in_effect("age_deduction") and not behavior.deduct_virginia_age_deduction_per_statute and y >= 2022:
        # TAXSIM's 2022 routine: $12,000 per aged taxpayer, cut by income over the limit (each spouse's income less
        # their own benefit on a joint return), whatever the ages.
        amount = p.num("age_deduction")
        limits = p.value("taxsim_age_deduction_income_limit")
        benefit_primary, benefit_spouse = allocate_pensions(pl.col("taxable_social_security"), 55)
        income_primary, income_spouse = split_agi(fed_agi, 0.0, 0.0, flate)
        joint_income = income_primary - benefit_primary + income_spouse - benefit_spouse
        income = pl.when(txp > 1).then(joint_income).otherwise(fed_agi - pl.col("taxable_social_security"))
        ylimit = pl.when(txp > 1).then(float(limits["married_joint"])).otherwise(float(limits["single"]))
        over = pl.when(income < ylimit).then(0.0).otherwise(income - ylimit)
        per_return = pl.when(txp > 1).then(aged * amount).otherwise(float(amount))
        elder = pl.when(aged > 0).then((per_return - over).clip(0, None)).otherwise(0.0)
        agi = agi - elder
    elif p.in_effect("age_deduction") and not behavior.deduct_virginia_age_deduction_per_statute and not p.in_effect("taxsim_age_deduction_worksheet_ages"):
        # TAXSIM sets the deduction from a variable it never fills for a lone aged taxpayer (so nothing), keeps the income
        # limited amount only for two aged taxpayers, and gives $12,000 to each taxpayer 82 or older.
        amount = p.num("age_deduction")
        limits = p.value("taxsim_age_deduction_income_limit")
        ylimit = pl.when(txp > 1).then(float(limits["married_joint"])).otherwise(float(limits["single"]))
        over = (fed_agi - pl.col("taxable_social_security") - ylimit).clip(0, None)
        limited = (aged * amount - over).clip(0, None)
        oldest = float(p.value("taxsim_age_deduction_oldest"))
        elder = pl.when(pl.col("page") >= 82).then(oldest).when(aged == 1).then(0.0).otherwise(limited)
        elder = elder + pl.when((txp > 1) & (pl.col("sage") >= 82)).then(oldest).otherwise(0.0)
        agi = agi - elder
    elif p.in_effect("age_deduction") and not behavior.deduct_virginia_age_deduction_per_statute:
        # TAXSIM's 2021 worksheet: the deduction per aged taxpayer is what is left of the amount after the worksheet income
        # (taken net of Social Security twice) passes the limit; it replaces the lone taxpayer's deduction and is added
        # to a joint return's with two aged.
        amount = p.num("age_deduction")
        limits = p.value("taxsim_age_deduction_income_limit")
        ages = p.value("taxsim_age_deduction_worksheet_ages")
        spouse_age = pl.when(pl.col("sage") == 0).then(40.0).otherwise(pl.col("sage").cast(pl.Float64))
        older = pl.max_horizontal(pl.col("page"), pl.when(txp > 1).then(spouse_age).otherwise(0.0))
        younger = pl.when(txp > 1).then(pl.min_horizontal(pl.col("page"), spouse_age)).otherwise(0.0)

        def in_range(age: pl.Expr) -> pl.Expr:
            return ((age >= float(ages["low"])) & (age <= float(ages["high"]))).cast(pl.Float64)

        counted = in_range(older) + in_range(younger)
        worksheet_income = agi - pl.col("taxable_social_security")
        limit = pl.when(txp > 1).then(float(limits["married_joint"])).otherwise(float(limits["single"]))
        over = (worksheet_income - limit).clip(0, None)
        allowance = counted * amount
        per_taxpayer = pl.when(over >= allowance).then(0.0).otherwise((allowance - over) / counted)
        penagi = fed_agi - pl.col("taxable_social_security")
        base = pl.when(aged >= 1).then((aged * amount - (penagi - limit).clip(0, None)).clip(0, None)).otherwise(0.0)
        oldest = float(p.value("taxsim_age_deduction_oldest"))
        elder = pl.when(older >= 82).then(oldest).when(aged == 1).then(per_taxpayer).otherwise(base)
        elder = elder + pl.when(txp > 1).then(
            pl.when(younger >= 82).then(oldest).when(aged == 2).then(per_taxpayer).otherwise(0.0)
        ).otherwise(0.0)
        agi = agi - elder
    elif p.in_effect("age_deduction"):
        amount = p.num("age_deduction")
        elder = pl.min_horizontal(fed_agi, pl.lit(amount) if y == 1992 else amount * aged)
        if p.in_effect("age_deduction_income_limit"):
            limits = p.value("age_deduction_income_limit")
            ylimit = pl.when(is_joint).then(float(limits["married_joint"])).otherwise(float(limits["single"]))
            over = fed_agi - pl.col("taxable_social_security") - ylimit
            elder = pl.when(over > 0).then(pl.when(over > elder).then(0.0).otherwise(elder - over)).otherwise(elder)
        elder = pl.when(aged >= 1).then(elder).otherwise(0.0)
        agi = agi - elder
    df, (agi, elder) = checkpoint(df, va_agi_after_age=agi, va_elder=elder)

    # TAXSIM keeps applying the federal cap it reads for the year (unphased) after the 2025 increase.
    salt_cap = p.num("salt_cap") if p.in_effect("salt_cap") else 0.0
    if p.in_effect("taxsim_salt_cap") and not behavior.cap_virginia_state_tax_deduction_per_statute:
        salt_cap = p.num("taxsim_salt_cap")

    # --- Standard deduction ---
    if p.in_effect("standard_deduction_share"):
        c = p.value("standard_deduction_share")
        stded = (c["rate"] * agi).clip(c["low"] / sep, c["high"] / sep)
    else:
        c = p.value("standard_deduction")
        if "per_taxpayer" in c:
            stded = c["per_taxpayer"] * txp
        elif "joint" in c:
            stded = pl.when(is_joint).then(c["joint"]).otherwise(c["other"])
        else:
            stded = pl.when(is_joint | is_sep).then(c["married"] / sep).otherwise(c["single"])

    # --- Itemized deductions ---
    if y <= 1986:
        gross, fed_itemizes, _ = pre1987_federal_itemizing(y)
        itemized = gross
    else:
        fed_itemizes = pl.col("itemizes")
        itemized = pl.col("itemized_deduction")
    if y <= 2017:
        xitded = pl.when(fed_itemizes).then(itemized - salt).otherwise(0.0)
        if p.in_effect("itemized_limit_threshold"):
            if not p.in_effect("itemized_limit_status_factor"):
                phas92 = p.num("itemized_limit_threshold") * p.num("itemized_limit_index") / sep
            else:
                phas92 = (
                    p.num("itemized_limit_index") * p.num("itemized_limit_threshold")
                    * by_filing_status(p.value("itemized_limit_status_factor"))
                )
            ag = fed_agi.clip(0, None)
            xtot = salt + local_taxes() + pl.col("mortgage") + pl.col("charity_cash")
            if not behavior.limit_virginia_itemized_deductions_without_other_items:
                xtot = xtot + pl.col("otheritem")  # TAXSIM's total includes other itemized deductions (line 25).
            xconst = pl.min_horizontal(p["itemized_limit_share"] * xtot, p["itemized_limit_rate"] * (ag - phas92))
            limited = (itemized - (xtot - xconst) / xtot * salt).clip(0, None)
            xitded = pl.when(fed_itemizes & (ag >= phas92) & (ag > phas92) & (xtot > 0)).then(limited).otherwise(xitded)
    elif y == 2018:
        other = local_taxes() + (pl.col("otheritem") if behavior.limit_virginia_itemized_deductions_without_other_items else 0.0)
        stt = pl.min_horizontal(salt, pl.min_horizontal(salt_cap / sep, other + salt) - other)
        xitded = pl.when(fed_itemizes).then(pl.col("itemized_before_limit") - stt).otherwise(0.0)
    else:
        deduc1 = pl.col("charity_cash") + salt + local_taxes() + pl.col("otheritem") + pl.col("mortgage")
        threshold = by_filing_status(p.value("itemized_limit_threshold"))
        if behavior.scale_virginia_itemized_limit_threshold:
            # TAXSIM scales the threshold only in the test below.
            threshold = threshold * p.num("itemized_limit_test_index")
        sttax = pl.min_horizontal(salt_cap / sep, salt)
        dedphs = pl.min_horizontal(
            p["itemized_limit_rate"] * (fed_agi - threshold),
            p["itemized_limit_share"] * (deduc1 - salt + sttax).clip(0, None),
        )
        perc = pl.when(deduc1 > 0).then((dedphs / deduc1).clip(0, 1)).otherwise(0.0)
        limited = deduc1 - dedphs - pl.when(deduc1 > 0).then(sttax * (1 - perc)).otherwise(0.0)
        test_index = 1.0 if behavior.scale_virginia_itemized_limit_threshold else p.num("itemized_limit_test_index")
        over = fed_agi > threshold * test_index
        xitded = pl.when(fed_itemizes).then(pl.when(over).then(limited).otherwise(deduc1 - salt)).otherwise(0.0)
        if not behavior.limit_virginia_itemized_deductions_without_other_items:
            # TAXSIM: the capped state tax is added to the other items, and below the limit the whole state tax comes off again.
            stx = pl.min_horizontal(salt, (salt_cap / sep - local_taxes()).clip(0, None))
            xlin1 = stx + local_taxes() + pl.col("mortgage") + pl.col("otheritem") + pl.col("charity_cash")
            limit_start = by_filing_status(p.value("itemized_limit_threshold")) * p.num("taxsim_itemized_limit_index")
            if p.in_effect("taxsim_itemized_limit_override"):
                limit_start = by_filing_status(p.value("taxsim_itemized_limit_override"))
            reduction = pl.min_horizontal(0.8 * xlin1, 0.03 * (fed_agi - limit_start).clip(0, None))
            share = pl.when(xlin1 > 0).then(reduction / xlin1).otherwise(0.0)
            limited_xitded = (xlin1 - reduction - (stx - stx * share)).clip(0, None)
            xitded = pl.when(fed_itemizes).then(
                pl.when(fed_agi > limit_start).then(limited_xitded).otherwise(xlin1 - salt)
            ).otherwise(0.0)

    child_limit = p.num("child_care_deduction_per_child") if p.in_effect("child_care_deduction_per_child") else 0.0
    if p.in_effect("taxsim_child_care_deduction_per_child") and not behavior.limit_virginia_2021_child_care_deduction_per_statute:
        child_limit = p.num("taxsim_child_care_deduction_per_child")
    child = depx.clip(None, 2) * child_limit
    if y == 2003 and not behavior.allow_virginia_child_care_deduction_2003:
        # TAXSIM's year ranges skip 2003.
        child = pl.lit(0.0)
    child = pl.min_horizontal(pl.col("childcare"), child)
    if y >= 2022 and not behavior.allow_virginia_standard_deduction_when_itemizing_federally_per_statute:
        # TAXSIM's 2022 on routine zeroes the standard deduction when the federal return itemizes.
        stded = pl.when(fed_itemizes).then(0.0).otherwise(stded)
    deduc = pl.max_horizontal(stded, xitded) + child
    if not p.in_effect("aged_exemption"):
        exemp = (txp + depx + aged) * p.num("exemption")
    else:
        exemp = (txp + depx) * p.num("exemption") + p.num("aged_exemption") * aged
    df, (taxinc, xitded, stded) = checkpoint(
        df, va_taxinc=(agi - deduc - exemp).clip(0, None), va_xitded=xitded, va_stded=stded
    )
    df = run_functions(df, Point.STATE_TAXABLE_INCOME, "va_taxinc")

    # --- Tax ---
    brackets = p.value("brackets")
    statax = bracket_tax(taxinc, brackets)
    rate = bracket_rate(taxinc, brackets)
    credits = pl.lit(0.0)
    earncr = pl.lit(0.0)
    if y <= 1999:
        # Joint returns: the lesser of joint tax and combined separate taxes.
        pw = pl.col("pwages")
        sw = pl.col("swages")
        agiw = 0.5 * (agi - pw - sw) + sw
        if not behavior.split_virginia_age_deduction_between_spouses_per_statute:
            # TAXSIM gives the wife half the age deduction as income.
            agiw = agiw + elder / 2
        share_w = agiw / agi
        dedw = pl.when(xitded > stded).then(xitded * share_w).otherwise(stded * share_w)
        taxyw = (agiw - dedw - exemp * share_w).clip(0, None)
        taxyh = taxinc - taxyw
        separate = bracket_tax(taxyh.clip(0, None), brackets) + bracket_tax(taxyw, brackets)
        statax = pl.when(is_joint & (agi > 0)).then(pl.min_horizontal(statax, separate)).otherwise(statax)
        # The separate lookups leave the rate at the wife's share.
        rate = pl.when(is_joint & (agi > 0)).then(bracket_rate(taxyw, brackets)).otherwise(rate)

    # No tax at or below the AGI thresholds.
    z = p.value("zero_tax_agi")
    if "per_taxpayer" in z:
        zero = agi <= z["per_taxpayer"] * txp
    else:
        zero = pl.when(single_type).then(agi <= z["single"]).otherwise(agi <= z["married_per_taxpayer"] * txp)
    if behavior.zero_virginia_tax_below_filing_threshold:
        statax = pl.when(zero).then(0.0).otherwise(statax)
    elif p.in_effect("taxsim_zero_tax_agi_per_taxpayer"):
        # TAXSIM's 2022 routine still applies one filing threshold per taxpayer.
        statax = pl.when(agi < p.num("taxsim_zero_tax_agi_per_taxpayer") * txp).then(0.0).otherwise(statax)
    df, (statax,) = checkpoint(df, va_statax=statax)

    # --- Spouse tax adjustment (2000 on) ---
    refundable_extra = pl.lit(0.0)
    if p.in_effect("spouse_adjustment_cap"):
        capgn = pl.col("stcg") + pl.col("ltcg")
        ss = pl.col("taxable_social_security")
        othinc = (
            pl.col("dividends") + dividend_adjustment + pl.col("intrec")
            + (pl.col("psemp") + pl.col("ssemp")).clip(0, None) + capgn - 0.5 * pl.col("setax")
            + pl.col("pensions") + ss + pl.col("va_schede").clip(0, None)
        )
        if behavior.assign_business_income_to_its_earner:
            husb = pl.col("pbusinc") + pl.col("pprofinc") + pl.col("pwages") + 0.5 * othinc
            wife = pl.col("sbusinc") + pl.col("sprofinc") + pl.col("swages") + 0.5 * othinc
        else:
            # TAXSIM gives each spouse the other's business income.
            wife = pl.col("pbusinc") + pl.col("pprofinc") + pl.col("swages") + 0.5 * othinc
            husb = pl.col("sbusinc") + pl.col("sprofinc") + pl.col("pwages") + 0.5 * othinc
        wife = pl.min_horizontal(wife, husb)
        aged_w = (aged > 0).cast(pl.Float64)
        taxy23 = (
            wife - aged_w * p["spouse_adjustment_age_deduction"] - 0.5 * ss - p.num("exemption")
            - p["spouse_adjustment_aged_exemption"] * aged_w
        ).clip(0, None)
        if not behavior.compute_virginia_spouse_adjustment_per_statute:
            # TAXSIM splits AGI as `splitagi` does and takes a fixed $930 (plus $800 at 65) off each share.
            sa = p.value("taxsim_spouse_adjustment")
            # From 2022 the routine splits the AGI with the (untaxed) unemployment compensation added back.
            exclude_primary, exclude_spouse = 0.0, 0.0
            if y < 2022 and p.in_effect("age_deduction"):
                # Through 2021 the split also leaves out the age deduction figured from `eldera`: all of it to the primary
                # taxpayer when only they are 65 or older, half each when both are, none when only the spouse is (a typo in
                # the routine's second test).
                limits = p.value("taxsim_age_deduction_income_limit")
                age_limit = pl.when(txp > 1).then(float(limits["married_joint"])).otherwise(float(limits["single"]))
                over = (fed_agi - pl.col("taxable_social_security") - age_limit).clip(0, None)
                age_deduction = pl.when(aged >= 1).then((aged * p.num("age_deduction") - over).clip(0, None)).otherwise(0.0)
                primary_old, spouse_old = pl.col("page") >= 65, pl.col("sage") >= 65
                exclude_primary = pl.when(primary_old & ~spouse_old).then(age_deduction).when(primary_old & spouse_old).then(age_deduction / 2).otherwise(0.0)
                exclude_spouse = pl.when(primary_old & spouse_old).then(age_deduction / 2).otherwise(0.0)
            agit, agis = split_agi(agi + pl.col("taxable_unemployment") if y >= 2022 else agi, exclude_primary, exclude_spouse, flate)
            dedt = float(sa["deduction"]) + float(sa["aged_addition"]) * (pl.col("page") >= 65).cast(pl.Float64)
            deds = float(sa["deduction"]) + float(sa["aged_addition"]) * (pl.col("sage") >= 65).cast(pl.Float64)
            taxy23 = pl.min_horizontal(agit - dedt, agis - deds)
        taxy24 = (taxinc - taxy23).clip(0, None)
        taxy25 = taxinc / 2
        stat26 = bracket_tax(pl.min_horizontal(taxy23, taxy25), brackets)
        stat27 = bracket_tax(pl.max_horizontal(taxy24, taxy25), brackets)
        twocrd = (statax - stat26 - stat27).clip(0, p.num("spouse_adjustment_cap"))
        adjusted = is_joint & (taxinc > p["spouse_adjustment_min_taxable"])
        statax = pl.when(adjusted).then((statax - twocrd).clip(0, None)).otherwise(statax)
        rate = pl.when(adjusted).then(bracket_rate(pl.max_horizontal(taxy24, taxy25), brackets)).otherwise(rate)
        credits = pl.when(adjusted).then(twocrd).otherwise(0.0)

        # --- Credit for low-income individuals ---
        people = depx + txp
        base_limit, per_person_limit = p.num("low_income_limit"), p.num("low_income_limit_per_person")
        if p.in_effect("taxsim_low_income_limit") and not behavior.read_virginia_low_income_limits_per_statute:
            base_limit, per_person_limit = p.num("taxsim_low_income_limit"), p.num("taxsim_low_income_limit_per_person")
        limit = base_limit + (people - 1) * per_person_limit
        crlow = pl.when(agi <= limit).then(p.num("low_income_credit_per_person") * people).otherwise(0.0)
        # The low income and earned income credits (refundable or not) may not be claimed with the age deduction or the aged
        # exemption (Virginia Tax, income-based credits page). TAXSIM bars only the credit for low income individuals, and
        # only through 2021 (`if(elder.gt.0) crlow=0`); it never bars the earned income credits.
        statutory_bar = behavior.bar_virginia_income_based_credits_with_age_deduction_per_statute
        bar_low_income = statutory_bar or y <= 2021
        crlow = pl.when((elder > 0) & pl.lit(bar_low_income)).then(0.0).otherwise(crlow)
        if p.in_effect("eitc_rate"):
            earncr = p.num("eitc_rate") * pl.col("eitc")
            earncr = pl.when((elder > 0) & pl.lit(statutory_bar)).then(0.0).otherwise(earncr)
            crlow = pl.max_horizontal(earncr, crlow)
        crlow = pl.min_horizontal(statax, crlow)
        if p.in_effect("eitc_refundable_rate"):
            # Electing the refundable credit gives up the nonrefundable one.
            refundable_rate = p.num("eitc_refundable_rate")
            if p.in_effect("taxsim_eitc_refundable_rate") and not behavior.refund_virginia_earned_income_credit_at_2025_rate:
                refundable_rate = p.num("taxsim_eitc_refundable_rate")
            refundable_claim = refundable_rate * pl.col("eitc")
            no_age_deduction = (elder <= 0) | pl.lit(not statutory_bar)
            elect = (refundable_claim > crlow) & no_age_deduction
            refundable_extra = pl.when(elect).then(refundable_claim).otherwise(0.0)
            crlow = pl.when(elect).then(0.0).otherwise(crlow)
        statax = statax - crlow
        credits = credits + crlow
        if p.in_effect("rebate") and behavior.leave_out_one_time_state_rebates:
            rebate_amounts = p.value("rebate")
            rebate = pl.min_horizontal(
                statax.clip(0, None),
                pl.when(is_joint).then(float(rebate_amounts["married_joint"])).otherwise(float(rebate_amounts["other"])),
            )
            statax = statax - rebate
            credits = credits + rebate

    # Old age credit (through 1989).
    if p.in_effect("old_age_credit_base"):
        resid = (agi - p["old_age_credit_income_start"]).clip(0, None)
        ocred = p["old_age_credit_rate"] * (
            p.num("old_age_credit_base") * aged - pl.col("gssi") - 2.0 * resid
        ).clip(0, None)
        if p.in_effect("old_age_credit_retirement_limit"):
            ocred = pl.when(pensions >= p.num("old_age_credit_retirement_limit")).then(0.0).otherwise(ocred)
        statax = (statax - ocred).clip(0, None)
        credits = credits + ocred

    if behavior.zero_virginia_tax_below_filing_threshold:
        statax = pl.when(must_file).then(statax.clip(0, None)).otherwise(0.0)
    else:
        must_file = pl.lit(True)  # TAXSIM leaves its filing-minimum test commented out.
        statax = statax.clip(0, None)
    statax = statax - refundable_extra
    credits = credits + refundable_extra
    df = df.with_columns(siitax=statax * flate)
    # TAXSIM returns before the worksheet for returns below the filing minimum.
    worksheet = {
        "exemptions": exemp,
        "standard_deduction": stded,
        "itemized_deductions": xitded,
        "taxable_income": taxinc,
        "eic": earncr,
        "credits": credits,
        "rate": rate,
    }
    return with_state_detail(
        df,
        agi=pl.when(must_file).then(agi).otherwise(detail_agi),
        **{k: pl.when(must_file).then(v).otherwise(0.0) for k, v in worksheet.items()},
    )
