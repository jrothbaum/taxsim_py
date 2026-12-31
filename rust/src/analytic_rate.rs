//! TAXSIM's analytic federal marginal rate (`comnew(72)`, the `rate` variable of
//! law79 and law87), which piggyback states report as their own rate. It adds
//! the bracket rate to the slopes of the phase-ins and phase-outs a return is
//! in, rather than differencing the tax. Mirrors `_law87_analytic_rate` in
//! calculators/federal.py and the pre-1987 rate in calculators/federal_pre1987.py.

use crate::params::ParamFiles;
use crate::common::Brackets;
use crate::params::{load, num, resolve_year, get};

/// The constants of national/analytic_rate.yaml for one year.
pub struct AnalyticParams {
    pub ss_first_share: f64,
    pub ss_second_share: f64,
    pub partial_ui_share: f64,
    pub surtax_rate: f64,
    pub exemption_surtax_cap_share: f64,
    pub exemption_phaseout_rate: f64,
    pub exemption_phaseout_step: f64,
    pub exemption_phaseout_range: f64,
    gains_maximum_rate: f64,
    itemized_limitation_rate: f64,
    child_care_agi_start: f64,
    child_care_agi_end: f64,
    child_care_step: f64,
    elderly_share: f64,
    elderly_points: f64,
    ctc_points: f64,
    amt_phaseout_coefficient: f64,
    amt_rate: f64,
    amt_high_rate: Option<f64>,
    amt_breakpoint: f64,
    amt_gains_margin: f64,
    amt_gains_rate: f64,
    amt_gains_low_rate: f64,
    pub law79_child_care_floor: f64,
    pub law79_child_care_top: f64,
    pub law79_child_care_divisor: f64,
    pub law79_child_care_low_points: f64,
    pub law79_child_care_high_points: f64,
}

impl AnalyticParams {
    pub fn load(root: &ParamFiles, year: i64) -> Result<Self, String> {
        let doc = load(root, "national/analytic_rate.yaml")?;
        let f = |key: &str| num(get(&doc, key)?);
        let by_year = |key: &str| -> Result<Option<f64>, String> {
            match resolve_year(get(&doc, key)?, year) {
                Ok(v) if !v.is_null() => Ok(Some(num(v)?)),
                _ => Ok(None),
            }
        };
        Ok(Self {
            ss_first_share: f("social_security_first_tier_share")?,
            ss_second_share: f("social_security_second_tier_share")?,
            partial_ui_share: f("partial_unemployment_share")?,
            surtax_rate: f("surtax_rate")?,
            exemption_surtax_cap_share: f("exemption_surtax_cap_share")?,
            exemption_phaseout_rate: f("exemption_phaseout_rate")?,
            exemption_phaseout_step: f("exemption_phaseout_step")?,
            exemption_phaseout_range: f("exemption_phaseout_range")?,
            gains_maximum_rate: f("gains_maximum_rate")?,
            itemized_limitation_rate: f("itemized_limitation_rate")?,
            child_care_agi_start: f("child_care_rate_agi_start")?,
            child_care_agi_end: f("child_care_rate_agi_end")?,
            child_care_step: f("child_care_rate_step")?,
            elderly_share: f("elderly_credit_share")?,
            elderly_points: f("elderly_credit_points")?,
            ctc_points: f("child_tax_credit_points")?,
            amt_phaseout_coefficient: f("amt_exemption_phaseout_coefficient")?,
            amt_rate: by_year("amt_rate")?.unwrap_or(0.0),
            amt_high_rate: by_year("amt_high_rate")?,
            amt_breakpoint: f("amt_breakpoint")?,
            amt_gains_margin: f("amt_gains_margin")?,
            amt_gains_rate: f("amt_gains_rate")?,
            amt_gains_low_rate: f("amt_gains_low_rate")?,
            law79_child_care_floor: f("law79_child_care_rate_floor")?,
            law79_child_care_top: f("law79_child_care_rate_top")?,
            law79_child_care_divisor: f("law79_child_care_slope_divisor")?,
            law79_child_care_low_points: f("law79_child_care_low_rate_points")?,
            law79_child_care_high_points: f("law79_child_care_high_rate_points")?,
        })
    }
}

/// The figures of a 1987 on federal return the analytic rate reads.
#[derive(Clone, Copy)]
pub struct Law87 {
    pub year: i64,
    pub sepret: f64,
    pub separate: bool,
    pub dependent: bool,
    pub itemizes: bool,
    pub ltcg: f64,
    pub stcg: f64,
    pub ltg: f64,
    pub agi: f64,
    pub taxable_income: f64,
    pub earned_income: f64,
    /// The derivative of AGI with respect to income (`dagidw`).
    pub dagidw: f64,
    /// Social Security benefits phasing into AGI, and in the second tier.
    pub pssa: bool,
    pub pssa1: bool,
    /// The itemized deduction limitation grows with income.
    pub pded: bool,
    /// Exemptions phasing out, and the exemptions before the phaseout.
    pub pexem: bool,
    pub exemptions_base: f64,
    /// The 1988-1990 bubble and 1988-1996 exemption surtax slopes.
    pub rsave: f64,
    pub rxmp: f64,
    /// The earned income credit schedule (rate in, maximum, phaseout start, rate out), if any.
    pub eitc_row: Option<(f64, f64, f64, f64)>,
    pub eitc_income: f64,
    pub eitc: f64,
    pub ccc_expense: f64,
    pub ccc_uncapped: f64,
    pub elder_excess: f64,
    pub federal_elder: f64,
    pub tax_before_credits: f64,
    pub ctc: f64,
    pub ctc_phasing: bool,
    pub odc: f64,
    pub amt: f64,
    /// AMT income after the exemption, and whether the exemption is phasing out.
    pub alminc: f64,
    pub amt_phasing: bool,
}

/// The analytic rate in percent for 1987 on (the bracket rate on ordinary income after 2000).
pub fn law87(r: &Law87, b: &Brackets, a: &AnalyticParams) -> f64 {
    let year = r.year;
    let taxinc = r.taxable_income;
    if year > 2000 {
        return 100.0 * b.rate((taxinc - r.ltg.min(taxinc)).max(0.0));
    }
    // TAXSIM's lookup: no tax, no rate.
    let rate_at = |income: f64| if income > 0.0 { b.rate(income) } else { 0.0 };
    let cap = a.gains_maximum_rate;
    let mut cglong = r.ltcg.min(r.stcg + r.ltcg).max(0.0);
    let regrat = if year == 1987 {
        // Gains are taxed at most 28%: the top of the 28% bracket.
        let ttab = b.start(3);
        let faster = if taxinc < ttab { taxinc } else { taxinc - cglong };
        let mut rate = rate_at(faster);
        if cglong > 0.0 && rate == 0.0 {
            rate = cap;
        }
        let capped = taxinc >= ttab && taxinc - cglong <= ttab;
        if capped { if taxinc > ttab { cap } else { 0.0 } } else { rate }
    } else if year <= 1990 {
        rate_at(taxinc)
    } else if year <= 1992 {
        let (bot28, top28) = (b.start(1), b.start(2));
        let gains = r.ltcg > 0.0 && cglong > 0.0 && taxinc > top28;
        if gains && taxinc - cglong < bot28 {
            cap
        } else if gains {
            rate_at((taxinc - cglong).max(bot28))
        } else {
            rate_at(taxinc)
        }
    } else if year <= 1996 {
        let bot28 = b.start(1);
        let taxin3 = bot28.max(taxinc - cglong);
        let alternative = b.tax(taxin3) + cap * (taxinc - taxin3).max(0.0);
        let cheaper = alternative < b.tax(taxinc);
        let below = taxinc - cglong < bot28;
        if !(r.ltcg > 0.0) {
            cglong = 0.0;
        }
        // The capped rate applies only when the capped computation is cheaper.
        let gains_rate = if cheaper { if below { cap } else { rate_at(taxin3) } } else { rate_at(taxinc) };
        if cglong > 0.0 { gains_rate } else { rate_at(taxinc) }
    } else {
        rate_at((taxinc - r.ltg.max(0.0)).max(0.0))
    };
    let rgrate = 100.0 * regrat;
    let dagidw = r.dagidw;

    let (mut rded, mut rexem) = (0.0, 0.0);
    if year >= 1991 {
        if r.pded && r.itemizes {
            rded = a.itemized_limitation_rate * rgrate;
        }
        let pep_slope = a.exemption_phaseout_rate * r.exemptions_base / (a.exemption_phaseout_step / r.sepret);
        if r.pexem {
            rexem = dagidw * rgrate * pep_slope;
        }
    }
    let rsave = if (1988..=1990).contains(&year) { r.rsave } else { 0.0 };
    let rxmp = if (1988..=1996).contains(&year) { r.rxmp } else { 0.0 };

    // EITC slope (`reic`), set before the eligibility tests; none where they remove the credit.
    let reic = match r.eitc_row {
        Some((rtbs, crm, ym, rtlw)) if !r.separate && !r.dependent => {
            let earned = r.earned_income;
            let income = r.eitc_income.max(earned);
            let phase_in = (rtbs * earned).min(crm);
            let phased = phase_in.min((crm - rtlw * (income - ym)).max(0.0));
            let files = !(phased > 0.0 && r.eitc <= 0.0);
            100.0 * if files && income > ym && phased > 0.0 {
                rtlw * dagidw
            } else if files && phase_in < crm && income < ym {
                -rtbs * dagidw
            } else {
                0.0
            }
        }
        _ => 0.0,
    };
    let peic = reic != 0.0;

    let rssa = if !r.pssa {
        0.0
    } else if year <= 1993 {
        a.ss_first_share * rgrate
    } else {
        let pssa2 = dagidw > 1.0 && !r.pssa1;
        if peic && r.pssa1 {
            a.ss_second_share * rgrate
        } else if (peic && pssa2) || !peic {
            a.ss_first_share * rgrate
        } else {
            0.0
        }
    };

    let mut rchild = 0.0;
    if year <= 2002 {
        let phasing = r.agi > a.child_care_agi_start && r.agi < a.child_care_agi_end;
        if phasing && r.ccc_expense > 0.0 {
            rchild = dagidw * r.ccc_expense / a.child_care_step;
        }
    }

    // The credit falls by half the AGI change and rises with the taxable share of benefits.
    let elderly_slope = a.elderly_share * (100.0 - a.elderly_points * dagidw);
    let rold = if r.elder_excess > 0.0 && r.federal_elder > 0.0 { elderly_slope.max(0.0) } else { 0.0 };

    let taxbca = r.tax_before_credits;
    let chcr = r.ccc_uncapped;
    let elder = r.federal_elder;
    let precrd = if year >= 1998 { r.ctc } else { 0.0 };
    let mut rcht = 0.0;
    if year >= 1998 {
        let xlin10 = (taxbca - chcr - elder).max(0.0);
        let usable = precrd > 0.0 && precrd < xlin10;
        // The phaseout slope, in percent, while the credit phases out.
        if usable && r.ctc_phasing {
            rcht = 100.0 * a.ctc_points;
        }
    }

    let rrate = rssa + rchild + rold + rgrate + 100.0 * (rsave + rxmp) + rded + rexem;
    let mut rate = rrate + reic + rcht;

    // Alternative minimum tax: TAXSIM's AMT rate replaces the regular rate.
    let alminc = r.alminc;
    let coeff = if r.amt_phasing { a.amt_phaseout_coefficient } else { 1.0 };
    let low = a.amt_rate;
    let almrat = if year <= 1992 {
        low
    } else {
        let high = a.amt_high_rate.unwrap_or(low);
        let base = if year <= 1996 { alminc } else { alminc - r.ltg.max(0.0) };
        let mut rate = if base > a.amt_breakpoint / r.sepret { high } else { low };
        if year >= 1997 && alminc < r.ltg {
            rate = 0.0;
        }
        rate
    };
    let pded_amt = if (1989..=1993).contains(&year) && r.pded && r.itemizes { 1.0 } else { 0.0 };
    let mut ralm = coeff * 100.0 * almrat * dagidw * (1.0 + a.itemized_limitation_rate * pded_amt);
    let credits = chcr + elder + if year >= 1998 { r.odc } else { 0.0 };
    if taxbca < credits {
        ralm -= rgrate * dagidw - rded - rexem;
    }
    if year >= 1997 {
        let ltg = r.ltg;
        let within15 = b.start(1).min(taxinc);
        let xl36d = within15 - (taxinc - ltg).max(0.0).min(within15);
        let xl38 = alminc.min(ltg).min(xl36d);
        let xl42 = alminc - xl38;
        let gains = ltg > alminc + a.amt_gains_margin;
        if gains && xl42 > 0.0 {
            ralm = a.amt_gains_rate * coeff * 100.0 * dagidw;
        } else if gains && xl38 > 0.0 {
            ralm = a.amt_gains_low_rate * coeff * 100.0 * dagidw;
        }
    }
    let amt_applies = r.amt > 0.0 && !r.dependent;
    let mut ralm_net = 0.0;
    if amt_applies {
        rate = ralm + reic + rcht;
        ralm_net = ralm - rrate;
    }

    // Credits reaching the tax leave only the EITC and AMT terms.
    let chcr_capped = chcr.min(taxbca);
    let ctc_fills = precrd > 0.0 && precrd + chcr_capped + elder >= taxbca;
    let (exhausted, tail) = if year <= 1999 {
        (chcr_capped + elder + precrd - taxbca > 0.0 || ctc_fills, ralm_net)
    } else {
        (credits - taxbca > 0.0 || ctc_fills, 0.0)
    };
    let reic_exhausted = if reic > 0.0 { reic / dagidw } else { reic };
    if exhausted { reic_exhausted + tail } else { rate }
}
