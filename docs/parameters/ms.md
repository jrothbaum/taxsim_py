# MS parameters

See [Changing the law](index.md) for how to use these names.

## `states/ms`

Mississippi individual income tax.

Source: 1977-2021 NBER TAXSIM (`mstax`); 2022 on, Miss. Code Title 27 Chapter 7 and PolicyEngine-US `gov.states.ms.tax.income`. Not modeled (no TAXSIM input): IRA/Keogh, blindness, and charitable and medical detail before 1979.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `itemized_limit_status_multiplier.single` | 1991-2017: above this AGI threshold (times the inflation factor; before 2013 halved on separate returns, then times the status multiplier) the federal limited itemized deductions less the state tax share are used. |  | 2013-2017 | 1.0 |  |
| `itemized_limit_status_multiplier.married_joint` | 1991-2017: above this AGI threshold (times the inflation factor; before 2013 halved on separate returns, then times the status multiplier) the federal limited itemized deductions less the state tax share are used. |  | 2013-2017 | 1.2 |  |
| `itemized_limit_status_multiplier.married_separate` | 1991-2017: above this AGI threshold (times the inflation factor; before 2013 halved on separate returns, then times the status multiplier) the federal limited itemized deductions less the state tax share are used. |  | 2013-2017 | 0.6 |  |
| `itemized_limit_status_multiplier.head_of_household` | 1991-2017: above this AGI threshold (times the inflation factor; before 2013 halved on separate returns, then times the status multiplier) the federal limited itemized deductions less the state tax share are used. |  | 2013-2017 | 1.1 |  |
| `brackets` | Rate schedule, [start of bracket, rate]. Married couples may instead be taxed as two returns, each on their share. |  | 1977-2026 | [[0, 0.0], [10000, 0.04]] | for 2022 on: PolicyEngine-US gov.states.ms.tax.income.rate. |
| `self_employment_tax_addback_rate` | Mississippi adds back the federal deduction for half of self-employment tax (2011-2012 the payroll-tax-holiday deduction as TAXSIM rounds it), then phases in its own deduction (a share of self-employment tax). |  | 1977-2010, 2013-2026 | 0.5 |  |
| `self_employment_tax_deduction_rate` | Mississippi adds back the federal deduction for half of self-employment tax (2011-2012 the payroll-tax-holiday deduction as TAXSIM rounds it), then phases in its own deduction (a share of self-employment tax). |  | 1977-2026 | 0.5 |  |
| `exemption.single` | By filing status, plus per dependent and per taxpayer 65 or older; all halved on separate returns. |  | 1977-2026 | 6000 |  |
| `exemption.married_joint` | By filing status, plus per dependent and per taxpayer 65 or older; all halved on separate returns. |  | 1977-2026 | 12000 |  |
| `exemption.married_separate` | By filing status, plus per dependent and per taxpayer 65 or older; all halved on separate returns. |  | 1977-2026 | 12000 |  |
| `exemption.head_of_household` | By filing status, plus per dependent and per taxpayer 65 or older; all halved on separate returns. |  | 1977-2026 | 8000 |  |
| `dependent_exemption` | By filing status, plus per dependent and per taxpayer 65 or older; all halved on separate returns. |  | 1977-2026 | 1500 |  |
| `standard_deduction_pct` | Through 1979: a share of AGI, capped per taxpayer. From 1980 by filing status (separate returns half the married amount). |  | 1977-1979 | 0.15 |  |
| `standard_deduction_cap_per_taxpayer` | Through 1979: a share of AGI, capped per taxpayer. From 1980 by filing status (separate returns half the married amount). |  | 1977-1979 | 1500 |  |
| `charity_agi_limit` | Through 1978, excess charitable contributions over this share of AGI are removed from itemized deductions. |  | 1977-1978 | 0.2 |  |
| `joint_split_other_income_share` | Married couples may be taxed as two separate returns: the higher earner takes their own wages plus this share of the couple's other income. |  | 1977-2026 | 0.5 |  |
| `retirement_exclusion_per_taxpayer` | Retirement income exclusion per taxpayer through 1993; all retirement income is excluded from 1994. |  | 1977-1993 | 6000 |  |
| `aged_exemption` | Exemption per taxpayer 65 or older. |  | 1977-2026 | 1500 |  |
| `standard_deduction.single` | Standard deduction by filing status from 1980 | dollars | 1980-2026 | 2300 |  |
| `standard_deduction.married_joint` | Standard deduction by filing status from 1980 | dollars | 1980-2026 | 4600 |  |
| `standard_deduction.married_separate` | Standard deduction by filing status from 1980 | dollars | 1980-2026 | 4600 |  |
| `standard_deduction.head_of_household` | Standard deduction by filing status from 1980 | dollars | 1980-2026 | 3400 |  |
| `itemized_limit_threshold_base` | 1991-2017: above this AGI threshold (times the inflation factor; before 2013 halved on separate returns, then times the status multiplier) the federal limited itemized deductions less the state tax share are used. |  | 1992-2017 | 250000 |  |
| `itemized_limit_inflation` | 1991-2017: above this AGI threshold (times the inflation factor; before 2013 halved on separate returns, then times the status multiplier) the federal limited itemized deductions less the state tax share are used. |  | 1992-2017 | 1.046 |  |
| `self_employment_tax_addback_holiday.threshold` | Mississippi adds back the federal deduction for half of self-employment tax (2011-2012 the payroll-tax-holiday deduction as TAXSIM rounds it), then phases in its own deduction (a share of self-employment tax). |  | 2011-2012 | 14204 |  |
| `self_employment_tax_addback_holiday.lower_rate` | Mississippi adds back the federal deduction for half of self-employment tax (2011-2012 the payroll-tax-holiday deduction as TAXSIM rounds it), then phases in its own deduction (a share of self-employment tax). |  | 2011-2012 | 0.5751 |  |
| `self_employment_tax_addback_holiday.upper_rate` | Mississippi adds back the federal deduction for half of self-employment tax (2011-2012 the payroll-tax-holiday deduction as TAXSIM rounds it), then phases in its own deduction (a share of self-employment tax). |  | 2011-2012 | 0.5 |  |
| `self_employment_tax_addback_holiday.amount` | Mississippi adds back the federal deduction for half of self-employment tax (2011-2012 the payroll-tax-holiday deduction as TAXSIM rounds it), then phases in its own deduction (a share of self-employment tax). |  | 2011-2012 | 1067 |  |
| `charity_nonitemizer_addback` | 2020: the federal nonitemizer charitable deduction is added back. |  | 2020 | 300 |  |
