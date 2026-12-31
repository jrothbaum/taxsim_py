# ID parameters

See [Changing the law](index.md) for how to use these names.

## `states/id`

Idaho individual income tax.

Source: 1977-2021 NBER TAXSIM (`idtax`); 2022 on, Idaho Code Title 63 Chapter 30, Form 40 instructions and PolicyEngine-US `gov.states.id.tax.income`. Not modeled (no TAXSIM input): blindness, the alternative energy deduction and the political contribution, jobs and investment credits.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `dependent_standard_deduction_earned_addition` | From 1987: a dependent filer's standard deduction is at most the greater of the minimum and earned income plus `dependent_standard_deduction_earned_addition`. |  | 1987-2026 | 350 |  |
| `building_fund_limit_aged` | Permanent building fund tax from 1978: a flat amount when household income exceeds the limit (raised by `building_fund_limit_aged` per taxpayer 65 or older, except on separate returns). |  | 1978-2021 | 1000 |  |
| `brackets` | Rate schedules, [start of bracket, rate], applied to taxable income per taxpayer (joint and head-of-household returns halve it and double the tax) divided by `bracket_inflation`. |  | 1977-2026 | [[0, 0.0], [4920.03, 0.053]] | for 2022 on: PolicyEngine-US gov.states.id.tax.income.main. |
| `bracket_inflation` | Rate schedules, [start of bracket, rate], applied to taxable income per taxpayer (joint and head-of-household returns halve it and double the tax) divided by `bracket_inflation`. |  | 1977-2026 | 1.0 | for 2022 on: PolicyEngine-US gov.states.id.tax.income.main. |
| `standard_deduction_percent.rate` | 1977: `rate` of AGI between a floor and ceiling (`single` covers head of household). 1978-1992: the federal standard deduction (zero bracket amount through 1986). |  | 1977 | 0.16 |  |
| `standard_deduction_percent.single.floor` | 1977: `rate` of AGI between a floor and ceiling (`single` covers head of household). 1978-1992: the federal standard deduction (zero bracket amount through 1986). |  | 1977 | 1700 |  |
| `standard_deduction_percent.single.ceiling` | 1977: `rate` of AGI between a floor and ceiling (`single` covers head of household). 1978-1992: the federal standard deduction (zero bracket amount through 1986). |  | 1977 | 2400 |  |
| `standard_deduction_percent.married.floor` | 1977: `rate` of AGI between a floor and ceiling (`single` covers head of household). 1978-1992: the federal standard deduction (zero bracket amount through 1986). |  | 1977 | 2100 |  |
| `standard_deduction_percent.married.ceiling` | 1977: `rate` of AGI between a floor and ceiling (`single` covers head of household). 1978-1992: the federal standard deduction (zero bracket amount through 1986). |  | 1977 | 2800 |  |
| `itemized_limitation_threshold` | Itemized deductions over the 1991-2017 federal limitation threshold (times `itemized_limitation_index`; before 2013 halved on separate returns) are the federal limited amount less the state tax share. |  | 1991-2012 | 100000 |  |
| `itemized_limitation_index` | Itemized deductions over the 1991-2017 federal limitation threshold (times `itemized_limitation_index`; before 2013 halved on separate returns) are the federal limited amount less the state tax share. |  | 1991-2017 | 1.046 |  |
| `grocery_credit` | Grocery credit per taxpayer and dependent, plus `grocery_credit_aged` per taxpayer 65 or older. |  | 1977-2026 | 155 | for 2023 on: PolicyEngine-US gov.states.id.tax.income.credits.grocery. |
| `grocery_credit_aged` | The supplement for taxpayers 65 or older ends in 2025 (H.B. 231). |  | 1977-2026 | 0 |  |
| `grocery_credit_excludes_separate_filers` | 2012-2016: no credit for separate filers without a taxpayer 65 or older. |  | 1977-2026 | false |  |
| `child_care_deduction_per_dependent` | Child care deduction from 1978, per dependent (up to two). |  | 1978-2026 | 3000 |  |
| `building_fund_tax.amount` | Permanent building fund tax from 1978: a flat amount when household income exceeds the limit (raised by `building_fund_limit_aged` per taxpayer 65 or older, except on separate returns). |  | 1978-2026 | 10 |  |
| `building_fund_tax.limit.single_or_hoh` | Permanent building fund tax from 1978: a flat amount when household income exceeds the limit (raised by `building_fund_limit_aged` per taxpayer 65 or older, except on separate returns). |  | 1978-2021 | 3300 |  |
| `building_fund_tax.limit.married_joint` | Permanent building fund tax from 1978: a flat amount when household income exceeds the limit (raised by `building_fund_limit_aged` per taxpayer 65 or older, except on separate returns). |  | 1978-2021 | 5400 |  |
| `building_fund_tax.limit.married_separate` | Permanent building fund tax from 1978: a flat amount when household income exceeds the limit (raised by `building_fund_limit_aged` per taxpayer 65 or older, except on separate returns). |  | 1978-2021 | 1000 |  |
| `aged_standard_deduction.single` | 1987: the standard deduction with taxpayers 65 or older, by filing status: the first amount plus the step for each further aged taxpayer. |  | 1987 | [3750, 750] |  |
| `aged_standard_deduction.married_joint` | 1987: the standard deduction with taxpayers 65 or older, by filing status: the first amount plus the step for each further aged taxpayer. |  | 1987 | [5600, 600] |  |
| `aged_standard_deduction.married_separate` | 1987: the standard deduction with taxpayers 65 or older, by filing status: the first amount plus the step for each further aged taxpayer. |  | 1987 | [3100, 600] |  |
| `aged_standard_deduction.head_of_household` | 1987: the standard deduction with taxpayers 65 or older, by filing status: the first amount plus the step for each further aged taxpayer. |  | 1987 | [5100, 800] |  |
| `dependent_standard_deduction_minimum` | From 1987: a dependent filer's standard deduction is at most the greater of the minimum and earned income plus `dependent_standard_deduction_earned_addition`. |  | 1987-2026 | 1350 |  |
| `separate_aged_reduction` | 1988-1992: separate returns lose this amount per aged taxpayer. |  | 1988-1992 | 200 |  |
| `standard_deduction_separate_addition` | 1990: separate returns add this amount. |  | 1990 | 25 |  |
| `standard_deduction.single` | From 1993 Idaho's own amounts; before 1999 separate returns get half the joint amount, from 1999 half of `married_separate`. From 2022 the federal amounts (Rev. Proc. 2021-45, 2022-38, 2023-34). |  | 1993-2026 | 16100 |  |
| `standard_deduction.head_of_household` | From 1993 Idaho's own amounts; before 1999 separate returns get half the joint amount, from 1999 half of `married_separate`. From 2022 the federal amounts (Rev. Proc. 2021-45, 2022-38, 2023-34). |  | 1993-2026 | 24150 |  |
| `standard_deduction.married_joint` | From 1993 Idaho's own amounts; before 1999 separate returns get half the joint amount, from 1999 half of `married_separate`. From 2022 the federal amounts (Rev. Proc. 2021-45, 2022-38, 2023-34). |  | 1993-2026 | 32200 |  |
| `standard_deduction.married_separate` | From 1993 Idaho's own amounts; before 1999 separate returns get half the joint amount, from 1999 half of `married_separate`. From 2022 the federal amounts (Rev. Proc. 2021-45, 2022-38, 2023-34). |  | 1999-2026 | 32200 |  |
| `standard_deduction_property_tax_addition` | 2008-2009: property tax up to this amount per taxpayer is added. |  | 2008-2009 | 500 |  |
| `grocery_credit_low_income_bonus.amount` | 2008-2014: an extra amount per taxpayer and dependent at taxable income up to the limit. |  | 2008-2014 | 10 |  |
| `grocery_credit_low_income_bonus.taxable_income_limit` | 2008-2014: an extra amount per taxpayer and dependent at taxable income up to the limit. |  | 2008-2014 | 1000 |  |
| `itemized_limitation_threshold.single` | Itemized deductions over the 1991-2017 federal limitation threshold (times `itemized_limitation_index`; before 2013 halved on separate returns) are the federal limited amount less the state tax share. |  | 2013-2017 | 250000 |  |
| `itemized_limitation_threshold.married_joint` | Itemized deductions over the 1991-2017 federal limitation threshold (times `itemized_limitation_index`; before 2013 halved on separate returns) are the federal limited amount less the state tax share. |  | 2013-2017 | 300000 |  |
| `itemized_limitation_threshold.head_of_household` | Itemized deductions over the 1991-2017 federal limitation threshold (times `itemized_limitation_index`; before 2013 halved on separate returns) are the federal limited amount less the state tax share. |  | 2013-2017 | 275000 |  |
| `itemized_limitation_threshold.married_separate` | Itemized deductions over the 1991-2017 federal limitation threshold (times `itemized_limitation_index`; before 2013 halved on separate returns) are the federal limited amount less the state tax share. |  | 2013-2017 | 150000 |  |
| `child_tax_credit_per_child` | Nonrefundable child tax credit from 2018, per child under 17. The credit expired after 2025 (Idaho State Tax Commission, 2026 withholding tables). |  | 2018-2025 | 205 |  |
| `building_fund_filing_requirement` | From 2022 the limit is the federal filing requirement by status, higher when a taxpayer is 65 or older: [single, single aged, head of household, head of household aged, joint, joint aged]. |  | 2022-2026 | [15000, 17000, 22500, 24500, 30000, 33200] |  |
