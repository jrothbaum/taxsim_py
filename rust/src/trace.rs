//! Named values a calculation reports beyond the main outputs: the detailed
//! (`idtl=2`) worksheet lines and any intermediate a caller asks for.
//!
//! Names are the Python engine's column names, so the two engines' values can
//! be compared column by column. Federal results come from `FEDERAL_FIELDS`;
//! any calculation can also record a value with `Trace::set`.

use crate::federal::Fed;

/// A value read from the federal result of the reported pass.
pub type FederalField = fn(&Fed) -> f64;

fn flag(value: bool) -> f64 {
    if value {
        1.0
    } else {
        0.0
    }
}

/// The federal results available by name. A field added to `Fed` (or its
/// payroll or pre-1987 parts) is reported once it has a line here.
pub const FEDERAL_FIELDS: &[(&str, FederalField)] = &[
    ("itemizes", |f| flag(f.itemizes)),
    // TAXSIM zeroes the zero bracket amount on the pass that forces itemizing.
    ("zero_bracket_zeroed", |f| flag(f.forced_itemize)),
    ("standard_deduction", |f| f.standard_deduction),
    ("itemized_deduction", |f| f.itemized_deduction),
    ("itemized_before_limit", |f| f.itemized_before_limit),
    ("deduction_phaseout", |f| f.deduction_phaseout),
    ("salt_capped", |f| f.salt_capped),
    ("schedule_tax", |f| f.schedule_tax),
    ("tax_before_credits", |f| f.tax_before_credits),
    ("amt", |f| f.amt),
    ("amt_income", |f| f.amt_income),
    ("nonrefundable_credits", |f| f.nonrefundable_credits),
    ("ccc", |f| f.ccc),
    ("ccc_uncapped", |f| f.ccc_uncapped),
    ("federal_chcr", |f| f.federal_chcr),
    ("odc", |f| f.odc),
    ("actc", |f| f.actc),
    ("eitc_before_age_test", |f| f.eitc_before_age_test),
    ("eitc_investment_disqualified", |f| flag(f.eitc_investment_disqualified)),
    ("eitc_before_filer_test", |f| f.eitc_before_filer_test),
    ("federal_elder", |f| f.federal_elder),
    ("elderly_credit_raw", |f| f.federal_elder),
    ("personal_exemptions", |f| f.personal_exemptions),
    ("exemption_phaseout", |f| f.exemption_phaseout),
    ("exemption_surtax", |f| f.exemption_surtax),
    ("senior_deduction", |f| f.senior_deduction),
    ("qbi_deduction", |f| f.qbi_deduction),
    ("se_adjustment", |f| f.se_adjustment),
    ("ltg", |f| f.ltg),
    ("making_work_pay", |f| f.making_work_pay),
    ("niit", |f| f.niit),
    ("capgn", |f| f.capgn),
    ("agi", |f| f.agi),
    ("taxable_income", |f| f.taxable_income),
    ("taxable_unemployment", |f| f.taxable_unemployment),
    ("taxable_social_security", |f| f.taxable_social_security),
    ("earned_income", |f| f.earned_income),
    ("regular_tax", |f| f.regular_tax),
    ("federal_source_rate", |f| f.source_rate),
    ("fiitax", |f| f.fiitax),
    ("cares", |f| f.cares),
    ("eitc", |f| f.eitc),
    ("state_tax_deduction", |f| f.ded),
    // Payroll tax.
    ("setax", |f| f.payroll.setax),
    ("setax_qbi", |f| f.payroll.setax_qbi),
    ("setax_sstb", |f| f.payroll.setax_sstb),
    ("addmed", |f| f.payroll.addmed),
    ("fica", |f| f.payroll.fica),
    ("tfica", |f| f.payroll.tfica),
    ("ficar", |f| f.payroll.ficar),
    ("social_security_earnings", |f| f.payroll.social_security_earnings),
    // Pre-1987 law.
    ("credit", |f| f.pre87.credit),
    ("pre1987_taxbc", |f| f.pre87.taxbc),
    ("pre1987_chcr", |f| f.pre87.chcr),
    ("pre1987_earncr", |f| f.pre87.earncr),
    ("pre1987_almtax", |f| f.pre87.almtax),
    ("pre1987_pretax", |f| f.pre87.pretax),
    ("pre1987_capgn", |f| f.pre87.capgn),
    ("pre1987_capded", |f| f.pre87.capded),
    ("pre1987_pref", |f| f.pre87.pref),
    ("pre1987_twoded", |f| f.pre87.twoded),
    ("pre1987_zbr", |f| f.pre87.zbr),
    ("pre1987_amex", |f| f.pre87.amex),
    ("pre1987_deduc", |f| f.pre87.deduc),
    ("pre1987_gencr", |f| f.pre87.gencr),
    ("pre1987_alminy", |f| f.pre87.alminy),
    ("pre1987_taxinc", |f| f.pre87.taxinc),
];

/// The federal field of that name, if there is one.
pub fn federal_field(name: &str) -> Option<FederalField> {
    FEDERAL_FIELDS.iter().find(|(n, _)| *n == name).map(|(_, get)| *get)
}

/// Values recorded by name during one pass of a household's calculation.
/// Recording a name nobody asked for does nothing, and a trace with no names
/// costs one comparison per `set`.
pub struct Trace<'a> {
    names: &'a [String],
    values: Vec<f64>,
}

impl<'a> Trace<'a> {
    /// A trace of `names`, each 0 until set (as TAXSIM zeroes its worksheet).
    pub fn new(names: &'a [String]) -> Self {
        Self { names, values: vec![0.0; names.len()] }
    }

    /// A trace that records nothing.
    pub fn off() -> Trace<'static> {
        Trace { names: &[], values: Vec::new() }
    }

    /// Record `value` under `name`, if it was asked for.
    #[inline]
    pub fn set(&mut self, name: &str, value: f64) {
        if self.names.is_empty() {
            return;
        }
        if let Some(k) = self.names.iter().position(|n| n == name) {
            self.values[k] = value;
        }
    }

    pub fn values(&self) -> &[f64] {
        &self.values
    }
}
