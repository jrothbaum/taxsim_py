# ND parameters

See [Changing the law](index.md) for how to use these names.

## `states/nd`

North Dakota individual income tax.

Source: 1977-2021 NBER TAXSIM (`ndtax`); 2022 on, N.D.C.C. Chapter 57-38 and PolicyEngine-US `gov.states.nd.tax.income`.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `contribution_credit_rate` | Contribution credit through 1999: a share of contributions, at most a share of tax and the cap. |  | 1977-1999 | 0.5 |  |
| `contribution_credit_tax_share` | Contribution credit through 1999: a share of contributions, at most a share of tax and the cap. |  | 1977-1999 | 0.4 |  |
| `brackets` | Rate schedules, [start of bracket, rate]. Through 1986 on North Dakota's own taxable income; 1987-2000 on federal taxable income; from 2001 by filing status (separate returns half the married schedule on twice their income), with starts times `bracket_inflation` (2001-2008). |  | 1977-2000 | [[0, 0.0267], [3000, 0.04], [5000, 0.0533], [8000, 0.0667], ... | for 2022 on: PolicyEngine-US gov.states.nd.tax.income.rates. |
| `bracket_inflation` | Rate schedules, [start of bracket, rate]. Through 1986 on North Dakota's own taxable income; 1987-2000 on federal taxable income; from 2001 by filing status (separate returns half the married schedule on twice their income), with starts times `bracket_inflation` (2001-2008). |  | 2001-2026 | 1.0 | for 2022 on: PolicyEngine-US gov.states.nd.tax.income.rates. |
| `capital_gains_deduction_addback_share` | Share of the federal capital gains deduction added back (through 1980). |  | 1977-1980 | 0.16666666666666666 |  |
| `standard_deduction_percent.rate` | 1977-1980: `rate` of AGI between [floor, ceiling] (married halved on separate returns); 1981-1986 the federal zero bracket amount. |  | 1977-1980 | 0.16 |  |
| `standard_deduction_percent.single` | 1977-1980: `rate` of AGI between [floor, ceiling] (married halved on separate returns); 1981-1986 the federal zero bracket amount. |  | 1977-1980 | [1700.0, 2400.0] |  |
| `standard_deduction_percent.married` | 1977-1980: `rate` of AGI between [floor, ceiling] (married halved on separate returns); 1981-1986 the federal zero bracket amount. |  | 1977-1980 | [2100.0, 2800.0] |  |
| `exemption_amount` | Exemption per federal exemption through 1986. |  | 1977-1986 | 1080.0 |  |
| `additional_exemption` | Extra exemption amount for joint returns and heads of household through 2000. |  | 1977-2000 | 300.0 |  |
| `contribution_credit_cap` | Contribution credit through 1999: a share of contributions, at most a share of tax and the cap. |  | 1977-1999 | 250.0 |  |
| `interest_exclusion_per_taxpayer` | 1981-1986 interest exclusion per taxpayer. |  | 1981-1986 | 300.0 |  |
| `short_form_rate` | Short form (Form 37-S) 1981-2000: tax as a share of federal tax before credits, when lower. |  | 1981-2000 | 0.14 |  |
| `energy_credit` | 1981-1982 energy credit, up to tax. |  | 1981-1982 | 100.0 |  |
| `brackets.single` | Rate schedules, [start of bracket, rate]. Through 1986 on North Dakota's own taxable income; 1987-2000 on federal taxable income; from 2001 by filing status (separate returns half the married schedule on twice their income), with starts times `bracket_inflation` (2001-2008). |  | 2001-2026 | [[0, 0], [49575, 0.0195], [250400, 0.025]] | for 2022 on: PolicyEngine-US gov.states.nd.tax.income.rates. |
| `brackets.head_of_household` | Rate schedules, [start of bracket, rate]. Through 1986 on North Dakota's own taxable income; 1987-2000 on federal taxable income; from 2001 by filing status (separate returns half the married schedule on twice their income), with starts times `bracket_inflation` (2001-2008). |  | 2001-2026 | [[0, 0], [66400, 0.0195], [277600, 0.025]] | for 2022 on: PolicyEngine-US gov.states.nd.tax.income.rates. |
| `brackets.married` | Rate schedules, [start of bracket, rate]. Through 1986 on North Dakota's own taxable income; 1987-2000 on federal taxable income; from 2001 by filing status (separate returns half the married schedule on twice their income), with starts times `bracket_inflation` (2001-2008). |  | 2001-2026 | [[0, 0], [82800, 0.0195], [304850, 0.025]] | for 2022 on: PolicyEngine-US gov.states.nd.tax.income.rates. |
| `capital_gain_exclusion` | Shares of net long-term gains and qualified dividends excluded from federal taxable income. |  | 2001-2026 | 0.4 |  |
| `qualified_dividend_exclusion` | Shares of net long-term gains and qualified dividends excluded from federal taxable income. |  | 2001-2026 | 0.4 |  |
| `marriage_credit_max` | Marriage credit from 2007 (joint returns): the joint tax less the tax on the lower earner's earnings (less the deduction) and the rest on the single schedule, up to the maximum, above the earnings and taxable income minimums. From 2022 pensions are shared between spouses. |  | 2007-2026 | 319 |  |
| `marriage_credit_earnings_min` | Marriage credit from 2007 (joint returns): the joint tax less the tax on the lower earner's earnings (less the deduction) and the rest on the single schedule, up to the maximum, above the earnings and taxable income minimums. From 2022 pensions are shared between spouses. |  | 2007-2026 | 48628 |  |
| `marriage_credit_taxable_income_min` | Marriage credit from 2007 (joint returns): the joint tax less the tax on the lower earner's earnings (less the deduction) and the rest on the single schedule, up to the maximum, above the earnings and taxable income minimums. From 2022 pensions are shared between spouses. |  | 2007-2026 | 82873 |  |
| `marriage_credit_deduction` | Marriage credit from 2007 (joint returns): the joint tax less the tax on the lower earner's earnings (less the deduction) and the rest on the single schedule, up to the maximum, above the earnings and taxable income minimums. From 2022 pensions are shared between spouses. |  | 2007-2026 | 16100 |  |
| `social_security_subtraction_agi_limit_per_taxpayer` | From 2019 taxable Social Security is subtracted (2019-2020 only at federal AGI up to this amount per taxpayer). |  | 2019-2020 | 50000 |  |
| `relief_credit` | 2021-2022 tax relief credit per taxpayer. |  | 2021-2022 | 350.0 |  |
