# GA parameters

See [Changing the law](index.md) for how to use these names.

## `states/ga`

Georgia individual income tax.

Source: 1977-2021 NBER TAXSIM (`gatax`); 2022 on, Georgia Code Title 48 Chapter 7 as encoded in PolicyEngine-US `gov.states.ga.tax.income`. Solar-energy and other credits with no TAXSIM input are not modeled.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `brackets.single` | Rate schedules, [start of bracket, rate]. Single returns use `single`; joint, separate and head-of-household returns use `married`, with separate returns taxed on twice their income and the tax halved. Replaced by a flat rate in 2024. |  | 1977-2023 | [[0, 0.01], [750, 0.02], [2250, 0.03], [3750, 0.04], [5250, ... |  |
| `brackets.married` | Rate schedules, [start of bracket, rate]. Single returns use `single`; joint, separate and head-of-household returns use `married`, with separate returns taxed on twice their income and the tax halved. Replaced by a flat rate in 2024. |  | 1977-2023 | [[0, 0.01], [1000, 0.02], [3000, 0.03], [5000, 0.04], [7000,... |  |
| `exemption` | The exemption amount. Before 1987 it applies to dependents and taxpayers 65 or older; from 1987 to taxpayers, and also to dependents through 2002. Personal exemptions were repealed with the 2024 flat-rate law. |  | 1977-2023 | 2700 |  |
| `taxpayer_exemption` | Flat exemption per taxpayer before 1987 and in 1994-1997. |  | 1977-1986, 1994-1997 | 1500 |  |
| `head_of_household_dependent_exemption` | Extra exemption for a head of household with dependents before 1987. |  | 1977-1986 | 800 |  |
| `standard_deduction_percent.single.rate` | Before 1987: a percentage of Georgia AGI between a floor and a ceiling, both halved on separate returns. `single` covers head of household. |  | 1977-1986 | 0.15 |  |
| `standard_deduction_percent.single.floor` | Before 1987: a percentage of Georgia AGI between a floor and a ceiling, both halved on separate returns. `single` covers head of household. |  | 1977-1986 | 1500 |  |
| `standard_deduction_percent.single.ceiling` | Before 1987: a percentage of Georgia AGI between a floor and a ceiling, both halved on separate returns. `single` covers head of household. |  | 1977-1986 | 2000 |  |
| `standard_deduction_percent.married.rate` | Before 1987: a percentage of Georgia AGI between a floor and a ceiling, both halved on separate returns. `single` covers head of household. |  | 1977-1986 | 0.18 |  |
| `standard_deduction_percent.married.floor` | Before 1987: a percentage of Georgia AGI between a floor and a ceiling, both halved on separate returns. `single` covers head of household. |  | 1977-1986 | 1700 |  |
| `standard_deduction_percent.married.ceiling` | Before 1987: a percentage of Georgia AGI between a floor and a ceiling, both halved on separate returns. `single` covers head of household. |  | 1977-1986 | 3000 |  |
| `retirement_exclusion_max` | Before 1989, per taxpayer 65 or older: the lesser of federal AGI and this amount, and none in 1986-1988 when earned income exceeds `earned_limit` per taxpayer. From 1989, per taxpayer 62 or older (TAXSIM 2026 build, `gatax77`): up to `earnings_cap` of the taxpayer's wages plus retirement and investment income (pensions, interest, dividends, business income, capital gains), the income split between spouses; at ages 62-64 the dollar limit is `max_age_62_to_64` (statute from 2012; TAXSIM from 2021). |  | 1977-2026 | 65000 |  |
| `low_income_credit_flat.per_taxpayer` | Low-income credit before 1987: an amount per taxpayer (heads of household count as two), reduced dollar for dollar above an AGI threshold. |  | 1977-1986 | 15 |  |
| `low_income_credit_flat.agi_threshold_per_taxpayer` | Low-income credit before 1987: an amount per taxpayer (heads of household count as two), reduced dollar for dollar above an AGI threshold. |  | 1977-1986 | 3000 |  |
| `low_income_credit_refundable` | Whether the low-income credit is refundable. |  | 1977-2026 | false |  |
| `child_care_credit_expenses.rate` | Child and dependent care credit, 1978-1986: a share of expenses up to a cap per dependent, kept between a minimum and maximum, and up to wages. |  | 1978-1986 | 0.02 |  |
| `child_care_credit_expenses.cap_per_dependent` | Child and dependent care credit, 1978-1986: a share of expenses up to a cap per dependent, kept between a minimum and maximum, and up to wages. |  | 1978-1986 | 2000 |  |
| `child_care_credit_expenses.cap_min` | Child and dependent care credit, 1978-1986: a share of expenses up to a cap per dependent, kept between a minimum and maximum, and up to wages. |  | 1978-1986 | 2000 |  |
| `child_care_credit_expenses.cap_max` | Child and dependent care credit, 1978-1986: a share of expenses up to a cap per dependent, kept between a minimum and maximum, and up to wages. |  | 1978-1986 | 4000 |  |
| `ira_addback.amount` | IRA adjustment: `amount` less the federal IRA limit (earnings up to the limit) is added back when positive. |  | 1982-1986 | 500 |  |
| `ira_addback.limit_joint` | IRA adjustment: `amount` less the federal IRA limit (earnings up to the limit) is added back when positive. |  | 1982-1986 | 4000 |  |
| `ira_addback.limit_other` | IRA adjustment: `amount` less the federal IRA limit (earnings up to the limit) is added back when positive. |  | 1982-1986 | 2000 |  |
| `unemployment_threshold.georgia.single` | Unemployment compensation: the difference between the taxable amounts under Georgia's and the federal income thresholds is added back. |  | 1982-1986 | 20000 |  |
| `unemployment_threshold.georgia.married_joint` | Unemployment compensation: the difference between the taxable amounts under Georgia's and the federal income thresholds is added back. |  | 1982-1986 | 25000 |  |
| `unemployment_threshold.georgia.head_of_household` | Unemployment compensation: the difference between the taxable amounts under Georgia's and the federal income thresholds is added back. |  | 1982-1986 | 20000 |  |
| `unemployment_threshold.georgia.married_separate` | Unemployment compensation: the difference between the taxable amounts under Georgia's and the federal income thresholds is added back. |  | 1982-1986 | 0 |  |
| `unemployment_threshold.federal.single` | Unemployment compensation: the difference between the taxable amounts under Georgia's and the federal income thresholds is added back. |  | 1982-1986 | 12000 |  |
| `unemployment_threshold.federal.married_joint` | Unemployment compensation: the difference between the taxable amounts under Georgia's and the federal income thresholds is added back. |  | 1982-1986 | 18000 |  |
| `unemployment_threshold.federal.head_of_household` | Unemployment compensation: the difference between the taxable amounts under Georgia's and the federal income thresholds is added back. |  | 1982-1986 | 20000 |  |
| `unemployment_threshold.federal.married_separate` | Unemployment compensation: the difference between the taxable amounts under Georgia's and the federal income thresholds is added back. |  | 1982-1986 | 0 |  |
| `retirement_exclusion_earned_limit` | Before 1989, per taxpayer 65 or older: the lesser of federal AGI and this amount, and none in 1986-1988 when earned income exceeds `earned_limit` per taxpayer. From 1989, per taxpayer 62 or older (TAXSIM 2026 build, `gatax77`): up to `earnings_cap` of the taxpayer's wages plus retirement and investment income (pensions, interest, dividends, business income, capital gains), the income split between spouses; at ages 62-64 the dollar limit is `max_age_62_to_64` (statute from 2012; TAXSIM from 2021). |  | 1986-1988 | 1200 |  |
| `standard_deduction.single` | From 1987: a flat amount, halved on separate returns. `single` covers head of household. |  | 1987-2026 | 15000 |  |
| `standard_deduction.married` | From 1987: a flat amount, halved on separate returns. `single` covers head of household. |  | 1987-2026 | 30000 |  |
| `aged_standard_deduction` | Additional standard deduction per taxpayer 65 or older. |  | 1987-2026 | 0 |  |
| `retirement_exclusion_earnings_cap` | Before 1989, per taxpayer 65 or older: the lesser of federal AGI and this amount, and none in 1986-1988 when earned income exceeds `earned_limit` per taxpayer. From 1989, per taxpayer 62 or older (TAXSIM 2026 build, `gatax77`): up to `earnings_cap` of the taxpayer's wages plus retirement and investment income (pensions, interest, dividends, business income, capital gains), the income split between spouses; at ages 62-64 the dollar limit is `max_age_62_to_64` (statute from 2012; TAXSIM from 2021). |  | 1989-2026 | 5000 |  |
| `low_income_credit_per_exemption` | From 1992: an amount per exemption (taxpayers, dependents and taxpayers 65 or older) by federal AGI, [AGI, amount], interpolated. None for dependent filers. |  | 1992-2026 | [[6000, 26], [8000, 20], [10000, 14], [15000, 8], [20000, 5]... |  |
| `dependent_exemption` | Exemption per dependent from 2003 (source for 2024: PolicyEngine-US gov.states.ga.tax.income.exemptions.dependent). |  | 2003-2026 | 5000 |  |
| `child_care_credit_federal_share` | From 2006: a share of the federal credit before its liability limit. |  | 2006-2026 | 0.5 |  |
| `retirement_exclusion_max_age_62_to_64` | Before 1989, per taxpayer 65 or older: the lesser of federal AGI and this amount, and none in 1986-1988 when earned income exceeds `earned_limit` per taxpayer. From 1989, per taxpayer 62 or older (TAXSIM 2026 build, `gatax77`): up to `earnings_cap` of the taxpayer's wages plus retirement and investment income (pensions, interest, dividends, business income, capital gains), the income split between spouses; at ages 62-64 the dollar limit is `max_age_62_to_64` (statute from 2012; TAXSIM from 2021). |  | 2012-2026 | 35000 |  |
| `married_exemption` | Exemption per taxpayer on joint and separate returns, 2013-2023. |  | 2013-2023 | 3700 |  |
| `flat_rate` | Flat income tax rate from 2024 | rate | 2024-2026 | 0.0499 | PolicyEngine-US gov.states.ga.tax.income.main. |
| `child_tax_credit_under_six` | Nonrefundable credit per child under 6 (HB 136 of 2025), from 2026. |  | 2026 | 250 |  |
