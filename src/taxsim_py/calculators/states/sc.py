"""South Carolina individual income tax calculator."""


from __future__ import annotations
import polars as pl

from taxsim_py.engine.functions import Point, run_functions, running
from taxsim_py.engine.brackets import bracket_rate, bracket_tax, scale_brackets
from taxsim_py.engine.inputs import aged_count, federal_exemption_count, files_head_of_household, files_joint, files_separate, files_single, taxpayer_count
from taxsim_py.engine.schema import PARAMETERS_ROOT, YearParams, load_yaml, resolve_year
from taxsim_py.engine.state import (
    by_filing_status,
    checkpoint,
    dividend_exclusion_addback,
    dividend_input_adjustment,
    earned_minimum,
    federal_zero_bracket,
    FORCE_ITEMIZE,
    local_taxes,
    pre1987_federal_itemizing,
    tier_values,
    unemployment_total,
    with_state_detail,
)
from taxsim_py.behavior import BehaviorProfile, TAXSIM_BEHAVIOR
from taxsim_py.engine.state_extrapolation import deflate_for_extrapolation, resolve_state_year

SC_PARAMS = load_yaml(PARAMETERS_ROOT / "states" / "sc" / "income_tax.yaml")
FEDERAL_EXEMPTION_PARAMS = load_yaml(PARAMETERS_ROOT / "national" / "personal_exemption.yaml")


def compute_sc_tax(df: pl.DataFrame, year: int, behavior: BehaviorProfile = TAXSIM_BEHAVIOR) -> pl.DataFrame:
    """Calculate South Carolina income tax for each row."""
    effective_year, flate = resolve_state_year(year, behavior, SC_PARAMS)
    y = effective_year
    p = YearParams(SC_PARAMS, effective_year)
    dividend_adjustment = dividend_input_adjustment()
    df = df.with_columns(sc_ui=unemployment_total())
    if 1981 <= y <= 1984 and behavior.deduct_south_carolina_federal_tax_under_1980_law:
        # The federal tax deduction is figured under 1980 law.
        from taxsim_py.calculators.federal_pre1987 import compute_federal_income_tax_pre1987
        from taxsim_py.engine.inputs import OPTIONAL_DOLLAR_INPUTS, TAXSIM_INPUTS

        names = df.collect_schema().names()
        inputs = [
            c for c in (*TAXSIM_INPUTS, *OPTIONAL_DOLLAR_INPUTS, FORCE_ITEMIZE, "state_sales_or_income_tax_ded") if c in names
        ]
        df = df.with_row_index("__sc_row")
        with running(None, 1980):
            fed_1980 = compute_federal_income_tax_pre1987(df.select("__sc_row", *inputs), 1980, behavior).select(
                "__sc_row", sc_federal_tax_1980=pl.col("fiitax")
            )
        df = df.join(fed_1980, on="__sc_row", how="left", maintain_order="left").drop("__sc_row")
    # Self-employment tax (`comnew(175)`) is not deflated in projected years.
    df = deflate_for_extrapolation(df, flate, extra=("sc_ui",))

    is_single = files_single()
    is_joint = files_joint()
    is_sep = files_separate()
    is_hoh = files_head_of_household()
    sep = pl.when(is_sep).then(2.0).otherwise(1.0)
    txp = taxpayer_count()
    aged = aged_count()
    depx = pl.col("depx")
    fed_agi = pl.col("agi")
    fed_itemizes = pl.col("itemizes")

    # --- AGI ---
    if y <= 1984:
        agi = fed_agi + dividend_exclusion_addback(y, behavior) + (
            pl.col("sc_ui") - pl.col("taxable_unemployment")
        ).clip(0, None)
        cg = p.num("long_term_gain_share") * pl.col("ltcg") + pl.col("stcg")
        agi = agi - pl.col("pre1987_capgn").clip(0, None) + cg.clip(0, None)
        if p.in_effect("interest_dividend_exclusion"):
            agi = agi - (pl.col("dividends") + dividend_adjustment + pl.col("intrec")).clip(
                0, p.num("interest_dividend_exclusion") * txp
            )
    elif y <= 1986:
        # Federal taxable income (`comnew(29)`) is net of the zero bracket
        # before 1987; the federal tax-table income includes it.
        _, fed_itemizes, zbr = pre1987_federal_itemizing(y)
        agi = (pl.col("taxable_income") - zbr).clip(0, None)
    elif p.in_effect("state_deduction"):
        # From 2026 South Carolina starts from federal AGI and takes its own deduction (H.4216).
        agi = fed_agi
    else:
        agi = pl.col("taxable_income")
    if 1985 <= y <= 1989 and not behavior.tax_south_carolina_capital_gains_1985_1989:
        # TAXSIM's federal taxable income leaves the net capital gain out of these years' totals.
        agi = (agi - pl.min_horizontal((pl.col("stcg") + pl.col("ltcg")).clip(0, None), pl.col("ltcg").clip(0, None))).clip(0, None)
    if y in (2009, 2020):
        # Unemployment compensation is taxed in full.
        agi = agi - pl.col("taxable_unemployment") + pl.col("sc_ui")
    if p.in_effect("charity_nonitemizer_addback"):
        amount = p.num("charity_nonitemizer_addback")
        limit = amount / sep if y == 2020 else amount * txp
        agi = agi + pl.when(fed_itemizes).then(0.0).otherwise(pl.col("charity_cash").clip(None, limit))
    # Retirement income deduction.
    pensions = pl.col("pensions")
    if p.in_effect("retirement_deduction_per_taxpayer"):
        young_cap = p.num("retirement_deduction_per_taxpayer")
        retded = pensions.clip(0, young_cap * txp)
        if y >= 2022 and not behavior.give_south_carolina_pension_deduction_to_each_taxpayer:
            # TAXSIM gives pensions to the spouse aged 55 or over (half each when both
            # or neither are) and caps each share at the young amount.
            page = pl.col("page")
            # TAXSIM assumes a joint spouse with no age is 40.
            sage = pl.when(is_joint & (pl.col("sage") == 0)).then(40.0).otherwise(pl.col("sage").cast(pl.Float64))
            husband_old, wife_old = page >= 55, sage >= 55
            to_husband = pl.when(~is_joint).then(pensions).when(husband_old & ~wife_old).then(pensions).when(~husband_old & wife_old).then(0.0).otherwise(pensions / 2)
            to_wife = pl.when(is_joint).then(pensions - to_husband).otherwise(0.0)
            retded = (
                to_husband.clip(0, young_cap) + pl.when(sage > 0).then(to_wife.clip(0, young_cap)).otherwise(0.0)
            )
        if p.in_effect("retirement_deduction_aged_per_taxpayer"):
            aged_cap = p.num("retirement_deduction_aged_per_taxpayer")
            aged_ded = pl.when(is_joint & (aged == 1)).then(pensions.clip(0, aged_cap + young_cap)).otherwise(
                pensions.clip(0, aged_cap * txp)
            )
            retded = pl.when(aged > 0).then(aged_ded).otherwise(retded)
        if p.in_effect("aged_deduction_per_taxpayer"):
            retded = pl.when(aged > 0).then(p.num("aged_deduction_per_taxpayer") * aged).otherwise(retded)
        agi = agi - retded
    if y >= 1984:
        agi = agi - pl.col("taxable_social_security")
    df, (agi,) = checkpoint(df, sc_agi=agi)
    df = run_functions(df, Point.STATE_AGI, "sc_agi")

    if y <= 1984:
        index = p.num("bracket_index")
        ag = agi.clip(0, None)
        share = p.value("standard_deduction_share")
        stded = pl.min_horizontal(share["rate"] * ag * index, index * share["cap_per_taxpayer"] * txp)
        gross, _, _ = pre1987_federal_itemizing(y)
        xitded = (gross - pl.col("state_sales_or_income_tax_ded")).clip(0, None)
        if not behavior.subtract_state_tax_from_south_carolina_itemized_deductions:
            # The 2026 build leaves the state income tax in the itemized total here.
            xitded = gross.clip(0, None)
        # TAXSIM's 1980-law rerun does not reach the state's copy.
        fedtax = pl.col("sc_federal_tax_1980") if "sc_federal_tax_1980" in df.collect_schema().names() else pl.col("fiitax")
        xitded = (xitded + fedtax.clip(0, p.num("federal_tax_deduction_cap") * txp)).clip(0, None)
        if p.in_effect("gasoline_deduction"):
            xitded = xitded + p.num("gasoline_deduction") * txp
        contr = pl.col("charity_cash")
        clim = p.num("charity_limit_share") * ag
        xitded = pl.when(contr > clim).then((xitded - (contr - clim)).clip(0, None)).otherwise(xitded)
        cd = p.value("child_care_deduction")
        chcr = pl.min_horizontal(
            pl.col("childcare"), depx.clip(None, cd["max_dependents"]) * cd["per_dependent"] + cd["base"],
        )
        chcr = (chcr - cd["phaseout_rate"] * (agi - cd["phaseout_agi"]).clip(0, None)).clip(0, None)
        deduc = pl.max_horizontal(stded, xitded + chcr)
        exemps = federal_exemption_count(y)
        amount = p.num("exemption_amount")
        exemp = exemps * index * amount + pl.when(is_hoh).then(index * amount).otherwise(0.0)
        df, (taxinc,) = checkpoint(df, sc_taxinc=(agi - deduc - exemp).clip(0, None))
        df = run_functions(df, Point.STATE_TAXABLE_INCOME, "sc_taxinc")
        table = scale_brackets(p.value("brackets"), index)
        statax = bracket_tax(taxinc, table)
        values = {
            "exemptions": exemp,
            "standard_deduction": stded,
            "itemized_deductions": xitded + chcr,
            "taxable_income": taxinc,
            "child_care_credit": chcr,
            "rate": bracket_rate(taxinc, table),
            # TAXSIM's credit total adds the child care deduction.
            "credits": chcr,
        }
        if p.in_effect("food_credit"):
            foodcr = (depx + txp) * p.num("food_credit")
            statax = statax - foodcr
            values["credits"] = foodcr + chcr
        else:
            limits = p.value("aged_no_tax_limit")
            limit = pl.when(depx > 0).then(float(limits["with_dependents"])).otherwise(float(limits["alone"]))
            # TAXSIM returns before the worksheet for these returns.
            early = (aged > 0) & (agi <= limit)
            statax = pl.when(early).then(0.0).otherwise(statax)
            values = {k: pl.when(early).then(0.0).otherwise(v) for k, v in values.items()}
        df = df.with_columns(siitax=statax * flate)
        return with_state_detail(df, agi=agi, **values)

    # --- State income tax added back for federal itemizers ---
    salt = pl.col("state_sales_or_income_tax_ded")
    itemized = pl.col("itemized_deduction")
    deducp = pl.col("itemized_before_limit")
    if y <= 2017:
        tx = salt
        if p.in_effect("itemized_limit_threshold"):
            if not p.in_effect("itemized_limit_status_factor"):
                phas92 = p.num("itemized_limit_threshold") * p.num("itemized_limit_index") / sep
            else:
                phas92 = (
                    p.num("itemized_limit_index") * p.num("itemized_limit_threshold")
                    * by_filing_status(p.value("itemized_limit_status_factor"))
                )
            dedphs = deducp - itemized
            tx = pl.when((fed_agi > phas92) & (deducp > 0)).then(salt - dedphs * salt / deducp).otherwise(salt)
            # The addback is limited to the itemized total above the federal standard deduction.
            tx = pl.min_horizontal(tx, itemized - federal_zero_bracket())
    else:
        if p.in_effect("salt_cap"):
            cap = p.num("salt_cap") / sep
        elif not behavior.cap_south_carolina_state_tax_addback_per_statute and p.in_effect("taxsim_salt_cap"):
            # TAXSIM keeps the pre-2025 ten-thousand-dollar cap on the addback.
            cap = p.num("taxsim_salt_cap") / sep
        else:
            cap = pl.col("salt_capped")
        room = (cap - local_taxes()).clip(0, None)
        tx = pl.min_horizontal(salt, pl.min_horizontal(itemized.clip(0, None), room))
        if y >= 2021 and not behavior.use_current_federal_standard_deduction_for_south_carolina_addback:
            # TAXSIM compares the itemized total with the 2021 standard deduction plus the aged addition.
            base = by_filing_status({"single": 12550.0, "married_separate": 12550.0, "married_joint": 25100.0, "head_of_household": 18800.0})
            extra = by_filing_status({"single": 1700.0, "married_separate": 1700.0, "married_joint": 1350.0, "head_of_household": 1700.0})
            excess = (itemized - base - extra * aged).clip(0, None)
            tx = pl.min_horizontal(salt, pl.min_horizontal(excess, room))
    tx = pl.when(fed_itemizes).then(tx).otherwise(0.0)

    # --- Long-term capital gain deduction ---
    dedgan = pl.lit(0.0)
    if p.in_effect("capital_gain_deduction"):
        # Net of a short-term loss; 1993-94 net of any short-term gain too.
        stcg = pl.col("stcg")
        if y in (1993, 1994):
            base = (pl.col("ltcg") - stcg).clip(0, None)
        else:
            base = (pl.col("ltcg") - (-stcg).clip(0, None)).clip(0, None)
        dedgan = p.num("capital_gain_deduction") * base

    add = pl.lit(0.0)
    if p.in_effect("married_standard_deduction_addback"):
        zbr = pl.col("standard_deduction")
        added = pl.min_horizontal(zbr, (fed_agi - pl.col("personal_exemptions")).clip(0, None))
        added = (added - p.num("married_standard_deduction_addback")).clip(0, None) / sep
        add = pl.when(~fed_itemizes & (is_joint | is_sep)).then(added).otherwise(0.0)

    # --- Federal itemized and exemption phase-out adjustment (itemizers) ---
    adjust = pl.lit(0.0)
    if 1987 <= y <= 2017:
        exemps = federal_exemption_count(y) / flate
        unreduced = deducp + exemps * float(resolve_year(FEDERAL_EXEMPTION_PARAMS["amount"], y))
        reduced = itemized + pl.col("personal_exemptions")
        adjust = pl.when(fed_itemizes).then((unreduced - reduced).clip(0, None)).otherwise(0.0)

    if p.in_effect("federal_standard_deduction_increase_addback"):
        increase = by_filing_status(p.value("federal_standard_deduction_increase_addback"))
        itemizer_increase = 0.0 if behavior.limit_south_carolina_standard_deduction_addback_to_nonitemizers_per_statute else increase
        add = add + pl.when(fed_itemizes).then(itemizer_increase).otherwise(increase) + pl.col("senior_deduction")
    if y >= 2021 and not behavior.allow_qbi_deduction_in_south_carolina:
        # TAXSIM adds back the federal qualified business income deduction.
        add = add + pl.col("qbi_deduction")
    exemp = pl.lit(0.0)
    if p.in_effect("dependent_exemption"):
        # TAXSIM's `numlt(6)` counts children under 13 (its age bands are off by one).
        young = pl.col("dep6") if (behavior.count_children_under_6_by_dep6 or y < 2022) else pl.col("dep13")
        exemp = p.num("dependent_exemption") * (depx + young)
    if p.in_effect("state_deduction"):
        # The deduction replaces the federal standard and itemized deductions (and their add-backs), phased out
        # linearly over a width above a start.
        k = p.value("state_deduction")
        amount = by_filing_status({s: float(v) for s, v in k["amount"].items()})
        start = by_filing_status({s: float(v) for s, v in k["phase_out_start"].items()})
        width = by_filing_status({s: float(v) for s, v in k["phase_out_width"].items()})
        deduction = amount * (1.0 - ((agi - start).clip(0, None) / width).clip(None, 1.0))
        tx, add, adjust = pl.lit(0.0), deduction, pl.lit(0.0)
        taxinc = (agi - dedgan - add - exemp).clip(0, None)
    else:
        taxinc = (agi + tx - dedgan + add - exemp - adjust).clip(0, None)
    df, (taxinc,) = checkpoint(df, sc_taxinc=taxinc)
    df = run_functions(df, Point.STATE_TAXABLE_INCOME, "sc_taxinc")

    # --- Tax ---
    brackets = p.value("brackets")
    if isinstance(brackets, dict):
        amounts = p.value("exemption_amount")
        single_income = (taxinc - amounts["single"]).clip(0, None)
        married_income = (taxinc - amounts["married"] / sep).clip(0, None)
        statax = pl.when(is_single).then(bracket_tax(single_income, brackets["single"])).otherwise(
            bracket_tax(married_income, brackets["married"])
        )
        rate = pl.when(is_single).then(bracket_rate(single_income, brackets["single"])).otherwise(
            bracket_rate(married_income, brackets["married"])
        )
        detail_taxinc = pl.when(is_single).then(single_income).otherwise(married_income)
    else:
        table = scale_brackets(brackets, p.num("bracket_index"))
        if p.in_effect("taxsim_brackets") and not behavior.use_south_carolina_published_tax_table:
            table = p.value("taxsim_brackets")
        statax = bracket_tax(taxinc, table)
        rate = bracket_rate(taxinc, table)
        detail_taxinc = taxinc
    if p.in_effect("taxsim_tax_table") and not behavior.use_south_carolina_published_tax_table:
        # TAXSIM subtracts a rounded amount from the top-rate tax (`tminus`).
        rows = p.value("taxsim_tax_table")
        rate_pct, subtract = tier_values(taxinc, [float(r[0]) for r in rows], [float(r[1]) for r in rows], [float(r[2]) for r in rows], strict=True)
        statax = taxinc * rate_pct / 100.0 - subtract
        rate = rate_pct / 100.0
    df, (statax,) = checkpoint(df, sc_tax_before_credits=statax)

    # --- Credits (nonrefundable) ---
    nccp = pl.col("dep13").clip(None, 2).floor()
    expenses = pl.min_horizontal(p.num("child_care_expense_per_child") * nccp, pl.col("childcare"), earned_minimum(y)).clip(0, None)
    chcr = p["child_care_rate"] * expenses
    if p.in_effect("child_care_cap_per_child"):
        chcr = pl.min_horizontal(p.num("child_care_cap_per_child") * nccp, chcr)
    chcr = pl.when(is_sep).then(0.0).otherwise(chcr)

    twocrd = pl.lit(0.0)
    if p.in_effect("two_earner_earnings_max"):
        # Each spouse's wages plus business income, less half of that spouse's own self-employment
        # tax. The 2026 TAXSIM build hands the husband both spouses' business income (and the wife both
        # professional incomes), as the 2024 build did.
        husb = pl.col("pwages") + pl.col("psemp") - pl.col("payroll_setax_primary") / 2
        wife = pl.col("swages") + pl.col("ssemp") - pl.col("payroll_setax_secondary") / 2
        if behavior.assign_south_carolina_business_income_to_its_earner:
            husb = husb + pl.col("pbusinc") + pl.col("pprofinc")
            wife = wife + pl.col("sbusinc") + pl.col("sprofinc")
        else:
            husb = husb + pl.col("pbusinc") + pl.col("sbusinc")
            wife = wife + pl.col("pprofinc") + pl.col("sprofinc")
        earnls = pl.min_horizontal(husb, wife).clip(0, p.num("two_earner_earnings_max"))
        twocrd = pl.when(is_joint).then(p["two_earner_credit_rate"] * earnls).otherwise(0.0)

    earncr = p.num("eitc_rate") * pl.col("eitc") if p.in_effect("eitc_rate") else pl.lit(0.0)
    if p.in_effect("eitc_maximum"):
        earncr = earncr.clip(None, p.num("eitc_maximum"))
    statax = (statax - chcr - twocrd - earncr).clip(0, None)

    df = df.with_columns(siitax=statax * flate)
    return with_state_detail(
        df,
        agi=agi,
        exemptions=exemp,
        taxable_income=detail_taxinc,
        child_care_credit=chcr,
        eic=earncr,
        credits=chcr + twocrd + earncr,
        rate=rate,
    )
