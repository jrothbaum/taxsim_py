# OH parameters

See [Changing the law](index.md) for how to use these names.

## `states/oh`

Ohio individual income tax.

Source: 1977-2021 NBER TAXSIM (`ohtax`, 2021 from the newer `ohtax21`); 2022 on, Ohio Revised Code 5747, IT 1040 instructions and PolicyEngine-US `gov.states.oh.tax.income`.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `exemption_low_income_agi` | From 2014: larger exemptions at Ohio AGI up to the low and middle limits. |  | 2014-2026 | 40000.0 |  |
| `exemption_middle_income_agi` | From 2014: larger exemptions at Ohio AGI up to the low and middle limits. |  | 2014-2026 | 80000.0 |  |
| `eitc_tax_share_limit` | Earned income credit from 2013: a share of the federal credit, through 2018 limited to half the tax when taxable income exceeds the limit. |  | 2013-2018 | 0.5 |  |
| `joint_credit_min_spouse_income` | Joint filing credit: a share of tax by taxable income (through 1983 [income, share] interpolated; from 1984 [below, share] steps), capped from 1989, when each spouse has at least the minimum income and, through 2021, earned income is at least the minimum (the statute's qualifying income includes pensions). |  | 1977-2026 | 500.0 |  |
| `brackets` | [start of bracket, rate]. From 2017 `zero_bracket` removes all tax at or below the first bracket's top; above it the first bracket's rate still applies, so the published base tax is kept. |  | 1977-2026 | [[0, 0.0127448], [26050, 0.0275]] |  |
| `bracket_inflation` | Bracket thresholds are multiplied by this. |  | 1977-2026 | 1.0 |  |
| `pension_exclusion` | Through 1982: pensions of taxpayers 65 or older are excluded up to this. |  | 1977-1982 | 4000 |  |
| `exemption` | Exemption per taxpayer and dependent. |  | 1977-2026 | 1900.0 |  |
| `senior_credit` | Senior citizen credit for taxpayers 65 or older; from 1983 only for taxable income up to the limit, plus a retirement income credit by pensions (interpolated). |  | 1977-2026 | 50 |  |
| `joint_credit_share` | Joint filing credit: a share of tax by taxable income (through 1983 [income, share] interpolated; from 1984 [below, share] steps), capped from 1989, when each spouse has at least the minimum income and, through 2021, earned income is at least the minimum (the statute's qualifying income includes pensions). |  | 1977-2026 | [[25000, 0.2], [50000, 0.15], [75000, 0.1], [1e+20, 0.05]] |  |
| `joint_credit_min_earned` | Joint filing credit: a share of tax by taxable income (through 1983 [income, share] interpolated; from 1984 [below, share] steps), capped from 1989, when each spouse has at least the minimum income and, through 2021, earned income is at least the minimum (the statute's qualifying income includes pensions). |  | 1977-2021 | 1000.0 |  |
| `exemption_deduction_alternative` | 1983-1988: a deduction per exemption instead of the exemption credit, when that gives less tax. |  | 1983-1988 | 350.0 |  |
| `exemption_credit` | Exemption credit per exemption; from 2013 only below the income limit. |  | 1983-2026 | 20.0 |  |
| `senior_credit_taxable_income_limit` | Senior citizen credit for taxpayers 65 or older; from 1983 only for taxable income up to the limit, plus a retirement income credit by pensions (interpolated). |  | 1983-2026 | 100000 |  |
| `retirement_income_credit` | Senior citizen credit for taxpayers 65 or older; from 1983 only for taxable income up to the limit, plus a retirement income credit by pensions (interpolated). |  | 1983-2026 | [[500, 0], [1500, 25], [3000, 50], [5000, 80], [8000, 130], ... |  |
| `child_care_credit.agi_limit` | Child care credit from 1989: a share of the federal credit before its tax limit, below the Ohio AGI limit (1989-1992 capped; from 1993 a larger share below `low_agi`). |  | 1989-2026 | 40000.0 |  |
| `child_care_credit.rate` | Child care credit from 1989: a share of the federal credit before its tax limit, below the Ohio AGI limit (1989-1992 capped; from 1993 a larger share below `low_agi`). |  | 1989-2026 | 0.25 |  |
| `child_care_credit.cap` | Child care credit from 1989: a share of the federal credit before its tax limit, below the Ohio AGI limit (1989-1992 capped; from 1993 a larger share below `low_agi`). |  | 1989-1992 | 360.0 |  |
| `joint_credit_cap` | Joint filing credit: a share of tax by taxable income (through 1983 [income, share] interpolated; from 1984 [below, share] steps), capped from 1989, when each spouse has at least the minimum income and, through 2021, earned income is at least the minimum (the statute's qualifying income includes pensions). |  | 1989-2026 | 650.0 |  |
| `retirement_income_credit_cap` | Senior citizen credit for taxpayers 65 or older; from 1983 only for taxable income up to the limit, plus a retirement income credit by pensions (interpolated). |  | 1990-2026 | 200 |  |
| `child_care_credit.low_agi` | Child care credit from 1989: a share of the federal credit before its tax limit, below the Ohio AGI limit (1989-1992 capped; from 1993 a larger share below `low_agi`). |  | 1993-2026 | 20000.0 |  |
| `child_care_credit.low_rate` | Child care credit from 1989: a share of the federal credit before its tax limit, below the Ohio AGI limit (1989-1992 capped; from 1993 a larger share below `low_agi`). |  | 1993-2026 | 1.0 |  |
| `dependent_exemption` | 1996-1998: dependents get their own amount. |  | 1996-1998 | 1050.0 |  |
| `no_tax_threshold` | 2005-2016: no tax, and no credits, at or below this taxable income. |  | 2005-2016 | 10000.0 |  |
| `exemption_credit_income_limit` | Exemption credit per exemption; from 2013 only below the income limit. |  | 2013-2026 | 30000.0 |  |
| `eitc_rate` | Earned income credit from 2013: a share of the federal credit, through 2018 limited to half the tax when taxable income exceeds the limit. |  | 2013-2026 | 0.3 |  |
| `eitc_income_limit` | Earned income credit from 2013: a share of the federal credit, through 2018 limited to half the tax when taxable income exceeds the limit. |  | 2013-2018 | 20000.0 |  |
| `exemption_low_income` | From 2014: larger exemptions at Ohio AGI up to the low and middle limits. |  | 2014-2026 | 2400.0 |  |
| `exemption_middle_income` | From 2014: larger exemptions at Ohio AGI up to the low and middle limits. |  | 2014-2026 | 2150.0 |  |
| `business_deduction_share` | From 2015, business income deduction: a share of positive self-employment income, capped (halved for married filing separately); the rest is taxed on `business_brackets` and left out of taxable income. |  | 2015-2026 | 1.0 |  |
| `business_deduction_cap` | From 2015, business income deduction: a share of positive self-employment income, capped (halved for married filing separately); the rest is taxed on `business_brackets` and left out of taxable income. |  | 2015-2026 | 250000.0 |  |
| `business_brackets` | From 2015, business income deduction: a share of positive self-employment income, capped (halved for married filing separately); the rest is taxed on `business_brackets` and left out of taxable income. |  | 2015-2026 | [[0, 0.03]] |  |
| `zero_bracket` | Bracket thresholds are multiplied by this. |  | 2017-2026 | 26050.0 |  |
| `high_income_limit` | From 2025: no personal exemption, and no joint filing credit, above this Ohio AGI. |  | 2025-2026 | 500000.0 | PolicyEngine-US gov.states.oh.tax.income.exemptions.personal and credits.joint_filing. |
