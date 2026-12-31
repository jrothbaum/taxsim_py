"""Missouri individual income tax calculator."""


from __future__ import annotations
import polars as pl

from taxsim_py.engine.functions import Point, run_functions, run_functions_on
from taxsim_py.calculators.federal_pre1987 import PRE1987_PARAMS
from taxsim_py.engine.brackets import bracket_rate, bracket_tax, scale_brackets
from taxsim_py.engine.inputs import aged_count, files_head_of_household, files_joint, files_separate, is_dependent_filer, taxpayer_count
from taxsim_py.engine.schema import PARAMETERS_ROOT, YearParams, load_yaml, resolve_year
from taxsim_py.engine.state import (
    by_filing_status,
    checkpoint,
    federal_zero_bracket,
    forced_standard,
    household_income,
    itemize_choice,
    local_taxes,
    split_agi,
    taxsim_socsec,
    with_state_detail,
)
from taxsim_py.behavior import BehaviorProfile, TAXSIM_BEHAVIOR
from taxsim_py.engine.state_extrapolation import deflate_for_extrapolation, resolve_state_year

MO_PARAMS = load_yaml(PARAMETERS_ROOT / "states" / "mo" / "income_tax.yaml")
_STATUSES = ["single", "married_joint", "married_separate", "head_of_household"]


def compute_mo_tax(df: pl.DataFrame, year: int, behavior: BehaviorProfile = TAXSIM_BEHAVIOR) -> pl.DataFrame:
    """Calculate Missouri income tax for each row."""
    effective_year, flate = resolve_state_year(year, behavior, MO_PARAMS)
    y = effective_year
    p = YearParams(MO_PARAMS, effective_year)

    # Self-employment tax is not deflated in projected years.
    setax = pl.col("payroll_setax")
    df = df.with_columns(
        mo_setax=setax,
        mo_household_income=household_income(behavior),
    )
    df = deflate_for_extrapolation(df, flate, extra=("mo_household_income", "tfica", "addmed"))

    is_joint = files_joint()
    is_sep = files_separate()
    is_hoh = files_head_of_household()
    sep = pl.when(is_sep).then(2.0).otherwise(1.0)
    txp = taxpayer_count()
    aged = aged_count()
    dependent_filer = is_dependent_filer()
    depx = pl.col("depx")
    salt_ded = pl.col("state_sales_or_income_tax_ded")
    setax = pl.col("mo_setax")
    df, agi = run_functions_on(df, Point.STATE_AGI, mo_agi=pl.col("agi"))
    wages_total = pl.col("pwages").clip(0, None) + pl.col("swages").clip(0, None)
    split_share = p.num("joint_split_other_income_share")
    agih = pl.max_horizontal(pl.col("pwages"), pl.col("swages")) + split_share * (agi - wages_total)
    agiw = agi - agih

    # --- Federal return values as Missouri reads them ---
    if y <= 1986:
        deducp = local_taxes() + pl.col("otheritem") + pl.col("mortgage") + salt_ded
        fed_zbr = by_filing_status(
            {s: resolve_year(PRE1987_PARAMS["standard_deduction"][s], y) for s in _STATUSES}
        )
        fed_itemizes = deducp > fed_zbr if y <= 1981 else itemize_choice(deducp > fed_zbr)
        dedphs = pl.lit(0.0)
    else:
        fed_itemizes = pl.col("itemizes")
        fed_zbr = federal_zero_bracket()
        agix = pl.col("agi").clip(0, None)
        alim50 = pl.lit(1.0e20) if y in (2020, 2021) else 0.5 * agix
        fed_char = pl.when(pl.col("agi") < 0).then(0.0).otherwise(pl.min_horizontal(pl.col("charity_cash"), alim50)).clip(0, None)
        if y <= 2017:
            deducp = (local_taxes() + pl.col("otheritem") + salt_ded).clip(0, None) + pl.col("mortgage") + fed_char
        else:
            deducp = pl.col("itemized_deduction")
        dedphs = deducp - pl.col("itemized_deduction") if 1991 <= y <= 2017 else pl.lit(0.0)

    # --- Exemptions ---
    exemp = (
        pl.when(is_hoh)
        .then(p.num("exemption_head_of_household"))
        .otherwise(p.num("exemption_per_taxpayer") * txp)
        + depx * p.num("exemption_per_dependent")
    )
    if p.in_effect("low_income_exemption"):
        lie = p.value("low_income_exemption")
        bonus, limit = float(lie["amount"]), float(lie["income_limit"])
        joint_bonus = pl.when(agih < limit).then(bonus).otherwise(0.0) + pl.when(agiw < limit).then(bonus).otherwise(0.0)
        exemp = exemp + pl.when(dependent_filer).then(0.0).otherwise(
            pl.when(is_joint).then(joint_bonus).otherwise(pl.when(agi < limit).then(bonus).otherwise(0.0))
        )

    # Social Security exemption (2007+), reduced by AGI over the phaseout start.
    phases = MO_PARAMS["social_security_exemption_phaseout_start"]
    phase = pl.when(is_joint).then(float(phases["married_joint"])).otherwise(float(phases["single"]))
    ssaxmp = pl.lit(0.0)
    extra_taxsim_subtraction = pl.lit(0.0)
    if y >= 2007:
        ssaxmp = (
            p.num("social_security_exemption_share") * pl.col("taxable_social_security") - (agi - phase).clip(0, None)
        ).clip(0, None)
        if not behavior.compute_missouri_pension_exemption_per_statute and y < 2022:
            # TAXSIM (through 2021): half for each spouse 62 or older (a lone filer gets half), and the amount comes off twice.
            share_62 = 0.5 * (pl.col("page") >= 62).cast(pl.Float64) + 0.5 * (pl.col("sage") >= 62).cast(pl.Float64)
            ssaxmp = share_62 * ssaxmp
            extra_taxsim_subtraction = ssaxmp
        if y >= 2024 and not behavior.exempt_missouri_social_security_at_any_age_per_statute:
            # TAXSIM's 2024 on routine exempts the taxable benefits of each spouse 62 or older, split equally
            # between spouses (all to a lone filer), without the income phase-out.
            benefits = pl.col("taxable_social_security")
            older_primary = (pl.col("page") >= 62).cast(pl.Float64)
            older_spouse = (pl.col("sage") >= 62).cast(pl.Float64)
            ssaxmp = pl.when(is_joint).then(0.5 * benefits * (older_primary + older_spouse)).otherwise(benefits * older_primary)
        exemp = exemp + ssaxmp

    # Public pension exemption for taxpayers 65 or older (1990+).
    if y >= 1990:
        magi = agi - pl.col("taxable_social_security")
        exc = (magi - phase).clip(0, None)
        pension = pl.col("pensions")
        limits = MO_PARAMS["pension_exemption_income_limit"]
        slim = pl.when(is_joint | is_sep).then(float(limits["married"]) / sep).otherwise(float(limits["single"]))
        if y <= 1998:
            scred = pl.when(magi <= slim).then(
                pl.min_horizontal(pl.lit(p.num("pension_exemption_flat")), pension)
            ).otherwise(0.0)
        elif y <= 2006:
            cap = p.num("pension_exemption_flat")
            scred = pl.when(magi - slim <= cap * txp).then(pl.min_horizontal(pl.lit(cap), pension)).otherwise(0.0)
        else:
            ssmax = p.num("pension_exemption_maximum")
            if y <= 2013:
                cap = p.num("pension_exemption_flat")
                limited = pl.min_horizontal(pl.lit(ssmax), p.num("social_security_exemption_share") * pension)
                if y <= 2008:
                    nontaxable = pl.col("gssi") - pl.col("taxable_social_security")
                    allowed = pl.max_horizontal((limited - nontaxable).clip(0, None), pl.min_horizontal(pl.lit(cap), pension))
                else:
                    allowed = (pl.max_horizontal(limited, pl.min_horizontal(pl.lit(cap), pension)) - ssaxmp).clip(0, None)
            else:
                allowed = (pl.min_horizontal(pl.lit(ssmax), pension) - ssaxmp).clip(0, None)
            scred = (allowed - exc).clip(0, None)
        if behavior.compute_missouri_pension_exemption_per_statute:
            exemp = exemp + pl.when(aged > 0).then(scred).otherwise(0.0)
    exemp = pl.when(dependent_filer).then(0.0).otherwise(exemp)

    # --- Itemized deductions (only when itemizing federally) ---
    socsec = taxsim_socsec(y, setax, pl.col("addmed"), behavior)
    xitded = (deducp + pl.min_horizontal(socsec, p.num("payroll_tax_deduction_cap") * txp) - salt_ded).clip(0, None)
    if p.in_effect("self_employment_tax_deduction_cap"):
        septx = pl.min_horizontal(p.num("self_employment_tax_deduction_cap") * txp, setax)
    elif p.in_effect("self_employment_tax_deduction_holiday"):
        holiday = p.value("self_employment_tax_deduction_holiday")
        septx = pl.when(setax <= holiday["threshold"]).then(holiday["lower_rate"] * setax).otherwise(
            holiday["upper_rate"] * setax + float(holiday["amount"])
        )
    else:
        septx = p.num("self_employment_tax_deduction_rate") * setax
    xitded = (xitded - septx).clip(0, None)
    if y >= 2018 and not behavior.limit_missouri_payroll_tax_deduction:
        # TAXSIM adds all employee payroll tax (and the additional Medicare tax again), takes out the
        # state tax's share of the capped state and local deduction, and has no self-employment deduction.
        cap = YearParams(load_yaml(PARAMETERS_ROOT / "national" / "itemized.yaml"), y).num("salt_cap") / sep
        asalt = salt_ded + local_taxes()
        xnet = pl.when(asalt > cap).then(salt_ded / asalt * cap).otherwise(salt_ded)
        xitded = (pl.col("itemized_before_limit") + pl.col("tfica") + pl.col("addmed") - xnet).clip(0, None)
    stax = salt_ded
    if p.in_effect("itemized_limit_rate"):
        if y >= 2013:
            threshold = (
                p.num("itemized_limit_threshold_base")
                * p.num("itemized_limit_inflation")
                * by_filing_status(MO_PARAMS["itemized_limit_status_multiplier"])
            )
        else:
            threshold = p.num("itemized_limit_threshold_base") * p.num("itemized_limit_inflation") / sep
        xtot = salt_ded + local_taxes() + pl.col("mortgage") + pl.col("charity_cash")
        if y <= 2017 and not behavior.exclude_other_itemized_from_missouri_state_tax_limit_per_statute:
            # TAXSIM's total of itemized deductions includes the other items.
            xtot = xtot + pl.col("otheritem")
        over = agi - threshold
        xconst = pl.min_horizontal(p.num("itemized_limit_max_share") * xtot, p.num("itemized_limit_rate") * over)
        stax = pl.when((xtot > 0) & (over > 0)).then((xtot - xconst) / xtot * salt_ded).otherwise(salt_ded)
    if y <= 2017 and not behavior.compute_missouri_itemized_deduction_before_2018:
        # The 2026 build sets the itemized total only from 2018, so earlier years start from zero.
        xitded = pl.lit(0.0)
    xitded = (xitded - dedphs + (salt_ded - stax)).clip(0, None)
    if y == 1999:
        xitded = pl.when(forced_standard()).then(0.0).otherwise(xitded)
    detail_xitded = pl.when(fed_itemizes).then(xitded).otherwise(0.0)
    df, (deduc,) = checkpoint(
        df, mo_deduc=pl.when(fed_itemizes).then(pl.max_horizontal(fed_zbr, xitded)).otherwise(fed_zbr)
    )

    # --- Deduction for federal income tax ---
    if y <= 1986:
        fedtax = pl.col("pre1987_taxbc") - pl.col("federal_chcr") - pl.col("pre1987_earncr")
        if not behavior.deduct_missouri_federal_tax_after_refundable_credits:
            fedtax = pl.col("pre1987_taxbc") + pl.col("pre1987_almtax")
    else:
        if y == 2021:
            ccc_used = pl.lit(0.0)
        else:
            ccc_used = pl.col("federal_chcr")
        if year == 2021:
            ctc_used = pl.col("actc")
        elif year >= 1998:
            ctc_used = pl.col("odc")
        else:
            ctc_used = pl.lit(0.0)
        # Regular tax less the child care, elderly, earned income, child and
        # Making Work Pay credits.
        fedtax = (
            pl.col("regular_tax") - ccc_used - pl.col("federal_elder") - pl.col("eitc") - ctc_used - pl.col("making_work_pay")
        )
        if not behavior.deduct_missouri_federal_tax_after_refundable_credits:
            # TAXSIM deducts the regular tax before any credits, plus the alternative minimum tax.
            fedtax = pl.col("regular_tax") + pl.col("amt")
    fedtax = fedtax.clip(0, None)
    fedtax_base = fedtax
    if p.in_effect("federal_tax_deduction_cap_per_taxpayer"):
        fedtax = pl.min_horizontal(fedtax, p.num("federal_tax_deduction_cap_per_taxpayer") * txp)
    elif not behavior.leave_missouri_federal_tax_deduction_uncapped_before_1994:
        # TAXSIM applies the $5,000 per taxpayer cap in every year.
        fedtax = pl.min_horizontal(fedtax, 5000.0 * txp)
    if p.in_effect("federal_tax_deduction_share"):
        share = pl.lit(0.0)
        for upper, value in reversed(p.value("federal_tax_deduction_share")):
            share = pl.when(agi <= upper).then(pl.lit(float(value))).otherwise(share)
        fedtax = share * fedtax
        if not behavior.step_missouri_federal_tax_deduction_share:
            # TAXSIM lets the share fall continuously: 35% less 1 point per $7,143 of income over $50,000.
            continuous = (0.35 - (agi - 50000.0).clip(0, None) / 250000.0).clip(0, 0.35)
            fedtax = continuous * fedtax_base
            fedtax = pl.min_horizontal(fedtax, pl.lit(5000.0) * txp)

    if y >= 2022 and not behavior.deduct_missouri_federal_tax_from_2022:
        # The share is only set when an option the build never turns on is set, so it stays 0.
        fedtax = pl.lit(0.0)
    df, (fedtax, exemp) = checkpoint(df, mo_fedtax=fedtax, mo_exemp=exemp)
    cg_subtraction = pl.lit(0.0)
    if p.in_effect("capital_gains_subtraction"):
        cg_subtraction = p.num("capital_gains_subtraction") * (
            pl.col("stcg") + pl.col("ltcg")
        ).clip(0, None)
    pended = pl.lit(0.0)
    if not behavior.compute_missouri_pension_exemption_per_statute and y >= 1999:
        # TAXSIM: up to $6,000 per taxpayer of pensions, less income (after the capital gain subtraction) over a floor, for everyone.
        floor = by_filing_status({"single": 25000.0, "married_joint": 32000.0, "head_of_household": 25000.0, "married_separate": 15000.0})
        pended = (
            pl.min_horizontal(6000.0 * txp, pl.col("pensions")) - (agi - cg_subtraction - pl.col("taxable_social_security") - floor).clip(0, None)
        ).clip(0, None)
    df, (taxinc,) = checkpoint(
        df, mo_taxinc=(agi - deduc - fedtax - exemp - cg_subtraction - pended - extra_taxsim_subtraction).clip(0, None)
    )
    df = run_functions(df, Point.STATE_TAXABLE_INCOME, "mo_taxinc")
    aif = p.num("bracket_inflation")
    brackets = scale_brackets(p.value("brackets"), aif)
    if p.in_effect("taxsim_brackets") and not behavior.deduct_missouri_federal_tax_from_2022:
        brackets = p.value("taxsim_brackets")
    df, (taxh, taxw) = checkpoint(df, mo_taxinc_h=taxinc * agih / agi, mo_taxinc_w=taxinc * agiw / agi)
    if not behavior.split_missouri_joint_income_by_earner_only:
        # TAXSIM splits the income that is left after the capital gains subtraction.
        split_base = agi - cg_subtraction if not behavior.split_missouri_income_before_capital_gains_subtraction_per_statute else agi
        agit, agis = split_agi(split_base, 0.0, 0.0, flate)
        total = (agit + agis)
        deductions = (split_base - taxinc).clip(0, None)
        df, (taxh, taxw) = checkpoint(
            df,
            mo_taxinc_h=(agit - deductions * agit / total).clip(0, None),
            mo_taxinc_w=(agis - deductions * agis / total).clip(0, None),
        )
    statax = bracket_tax(taxinc, brackets)
    split_tax = bracket_tax(taxh, brackets) + bracket_tax(taxw, brackets)
    rate_expr = pl.when(is_joint & (agi > 0)).then(bracket_rate(taxw, brackets)).otherwise(
        bracket_rate(taxinc, brackets)
    )
    statax = pl.when(is_joint & (agi > 0)).then(pl.min_horizontal(statax, split_tax)).otherwise(statax)
    statax = pl.when(taxinc < p.num("minimum_taxable_income") * aif).then(0.0).otherwise(statax)

    # --- Property tax credit for taxpayers 65 or older ---
    proptax, rentpaid = pl.col("proptax"), pl.col("rentpaid")
    hy1 = pl.col("mo_household_income")
    if y <= 2007:
        married_sub = p.num("property_credit_married_subtraction")
    else:
        married_sub = (
            pl.when(proptax > 0).then(p.num("property_credit_married_owner_subtraction")).otherwise(0.0)
            + pl.when(rentpaid > 0).then(p.num("property_credit_married_subtraction")).otherwise(0.0)
        )
    hy1 = pl.when(is_joint).then((hy1 - married_sub).clip(0, None)).otherwise(hy1)
    schedule = p.value("property_credit_schedule")
    base, step = float(schedule["base"]), float(schedule["step"])
    income_limit, maximum = p.num("property_credit_income_limit"), p.num("property_credit_maximum")
    steps = pl.lit(float(schedule["steps"]))
    if p.in_effect("property_credit_owner"):
        owner = p.value("property_credit_owner")
        is_owner = proptax > 0
        income_limit = pl.when(is_owner).then(float(owner["income_limit"])).otherwise(income_limit)
        maximum = pl.when(is_owner).then(float(owner["maximum"])).otherwise(maximum)
        steps = pl.when(is_owner).then(float(owner["steps"])).otherwise(steps)
    # The last step reached sets the income percentage.
    reached = pl.min_horizontal(((hy1 - base) / step).floor(), steps - 1.0)
    rate_step = float(MO_PARAMS["property_credit_rate_step"])
    ptax = proptax + float(MO_PARAMS["property_credit_rent_share"]) * rentpaid
    if behavior.apply_missouri_property_credit_to_tax_paid:
        # RSMo 135.030: tax paid up to the maximum less the income percentage.
        paid = pl.min_horizontal(ptax, maximum)
        stepped = (paid - hy1 * rate_step * (reached.clip(0, None) + 1.0)).clip(0, None)
        full = paid
    else:
        # TAXSIM reduces the maximum, not the tax paid, and gives no credit
        # within the first step above the base.
        stepped = pl.when(reached >= 1).then((maximum - hy1 * rate_step * (reached + 1.0)).clip(0, None)).otherwise(0.0)
        full = maximum
    pcred = pl.when((aged > 0) & (hy1 < income_limit) & (ptax > 0)).then(
        pl.when(hy1 <= base).then(full).otherwise(stepped)
    ).otherwise(0.0)
    if not behavior.step_missouri_property_credit_per_statute:
        # TAXSIM (2026 build): the smaller of the tax plus a fifth of rent and the maximum, less 0.0625 percent
        # of household income, with no income limit.
        ptc_max = pl.min_horizontal(ptax, p.num("property_credit_maximum"))
        if y == 2021:
            # 2021: owners' tax up to the owner maximum plus a fifth of rent up to the ordinary maximum, together
            # capped at the owner maximum.
            owner_cap = float(p.value("property_credit_owner")["maximum"])
            ptc_max = pl.min_horizontal(
                pl.lit(owner_cap),
                pl.min_horizontal(proptax, pl.lit(owner_cap))
                + pl.min_horizontal(float(MO_PARAMS["property_credit_rent_share"]) * rentpaid, pl.lit(p.num("property_credit_maximum"))),
            )
        pcred = pl.when((aged > 0) & (ptc_max > 0)).then(
            (ptc_max - float(MO_PARAMS["taxsim_property_credit_income_rate"]) * hy1).clip(0, None)
        ).otherwise(0.0)
    if y <= 1978:
        pcred = pl.min_horizontal(pcred, statax)
    tax_before_property_credit = statax
    statax = statax - pcred
    wftc = pl.lit(0.0)
    if p.in_effect("working_family_credit"):
        c = p.value("working_family_credit")
        investment = (
            pl.col("dividends") + pl.col("intrec") + (pl.col("stcg") + pl.col("ltcg")).clip(0, None) + pl.col("otherprop").clip(0, None)
        )
        # "Investment income equal to or greater than" the limit disqualifies (MO-WFTC), so it must be strictly below it, and
        # a married separate return is not among the filing statuses that qualify (Missouri DOR FAQ).
        eligible = (investment < float(c["investment_income_limit"])) & ~is_dependent_filer() & ~is_sep
        if not behavior.pay_missouri_working_family_credit_by_statute:
            # TAXSIM pays nothing in 2023, and from 2024 a fifth of the federal credit under the investment income
            # limit (strictly below it), also to dependent filers, on the federal credit before its filer-status test
            # (a married separate return gets it).
            # The investment income is the federal earned income credit's (`c(179)`), which leaves out other property income.
            eligible = pl.lit(y >= 2024) & (pl.col("eitc_investment_income") < float(c["investment_income_limit"]))
        federal_credit = pl.col("eitc") if behavior.pay_missouri_working_family_credit_by_statute else pl.col("eitc_age_tested_before_filer_test") / flate
        # The credit needs "a tax liability after the application of a miscellaneous tax credit or a Property Tax
        # Credit" (Missouri DOR working family tax credit FAQ), so the law limits it to the tax left after the property
        # tax credit. TAXSIM limits it to the tax before that credit, so both credits can use the same tax.
        tax_limit = statax if behavior.pay_missouri_working_family_credit_by_statute else tax_before_property_credit
        wftc = pl.when(eligible).then(pl.min_horizontal(float(c["match"]) * federal_credit, tax_limit.clip(0, None))).otherwise(0.0)
        statax = statax - wftc

    detail_stded = fed_zbr
    if year == 2023:
        stale_aged_adjustment = pl.when(
            pl.col("filing_status").is_in(["single", "head_of_household"])
        ).then(100.0 * aged / flate).otherwise(0.0)
        detail_stded = (detail_stded - stale_aged_adjustment).clip(0, None)
    return with_state_detail(
        df.with_columns(siitax=statax * flate),
        agi=agi,
        exemptions=exemp,
        standard_deduction=detail_stded,
        itemized_deductions=detail_xitded,
        taxable_income=taxinc,
        property_credit=pcred,
        credits=pcred,
        rate=rate_expr,
    )
