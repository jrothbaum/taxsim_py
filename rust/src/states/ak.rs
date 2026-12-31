//! Alaska income tax, through 1979 (port of `calculators.states.ak`); there is
//! none afterwards.

use crate::params::ParamFiles;
use crate::common::Brackets;
use crate::states::Detail;
use crate::trace::Trace;
use crate::federal::{Fed, Inp};
use crate::params::{self, get, load, Fs, YearParams};

pub struct AkParams {
    standard: [f64; 4],
    flat_credit: f64,
    single: Brackets,
    joint: Brackets,
    hoh: Brackets,
}

impl AkParams {
    pub fn load(root: &ParamFiles, year: i64) -> Result<Self, String> {
        let doc = load(root, "states/ak/income_tax.yaml")?;
        let p = YearParams::new(&doc, year);
        let table = |key: &str| -> Result<Brackets, String> { Ok(Brackets::new(&params::brackets(get(&doc, key)?)?)) };
        // Order of `STATUS_KEYS`: single, joint, separate, head of household.
        Ok(Self {
            standard: [
                p.f("standard_deduction_single")?,
                p.f("standard_deduction_married_joint")?,
                p.f("standard_deduction_married_separate")?,
                p.f("standard_deduction_head_of_household")?,
            ],
            flat_credit: p.f("flat_credit")?,
            single: table("brackets_single")?,
            joint: table("brackets_married_joint")?,
            hoh: table("brackets_head_of_household")?,
        })
    }
}

pub fn tax(i: &Inp, f: &Fed, p: &AkParams, t: &mut Trace) -> f64 {
    let fs = i.fs();
    let stded = p.standard[fs as usize];
    // Reported taxable income may be negative; the bracket lookup floors it.
    let reported_taxinc = f.agi - stded;
    let taxinc = reported_taxinc.max(0.0);
    // Separate returns use the single schedule.
    let schedule = match fs {
        Fs::Joint => &p.joint,
        Fs::Hoh => &p.hoh,
        _ => &p.single,
    };
    let regtax = schedule.tax(taxinc);
    let credit = if fs == Fs::Joint { 2.0 * p.flat_credit } else { p.flat_credit };
    t.set("ak_stded", stded);
    t.set("ak_taxinc", reported_taxinc);
    t.set("ak_regtax", regtax);
    t.set("ak_flat_credit", credit);
    // The reported credit excludes the flat credit.
    Detail { agi: f.agi, standard_deduction: stded, taxable_income: reported_taxinc, rate: schedule.rate(taxinc), ..Default::default() }
        .record(t);
    (regtax - credit).max(0.0)
}
