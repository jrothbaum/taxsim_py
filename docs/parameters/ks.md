# KS parameters

See [Changing the law](index.md) for how to use these names.

## `states/ks`

Kansas individual income tax.

Source: 1977-2021 NBER TAXSIM (`kstax`); 2022 on, K.S.A. 79-32 and PolicyEngine-US `gov.states.ks.tax.income`. Not modeled (no TAXSIM input): blindness, medical and casualty deductions and the energy credit.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `brackets` | Rate schedules, [start of bracket, rate]. A single schedule: joint returns are taxed on half their income, doubled, or on each earner's share if lower. By status: `joint` for joint returns, `other` for the rest. |  | 1977-1987, 2013-2023 | [[0, 0.031], [15000, 0.0525], [30000, 0.057]] |  |
| `standard_deduction_percent.rate` | Through 1987: `rate` of AGI between a floor and a cap (`married` halved on separate returns; `single` covers head of household). |  | 1977-1987 | 0.16 |  |
| `standard_deduction_percent.single.floor` | Through 1987: `rate` of AGI between a floor and a cap (`married` halved on separate returns; `single` covers head of household). |  | 1977-1987 | 1700 |  |
| `standard_deduction_percent.single.cap` | Through 1987: `rate` of AGI between a floor and a cap (`married` halved on separate returns; `single` covers head of household). |  | 1977-1987 | 2400 |  |
| `standard_deduction_percent.married.floor` | Through 1987: `rate` of AGI between a floor and a cap (`married` halved on separate returns; `single` covers head of household). |  | 1977-1987 | 2100 |  |
| `standard_deduction_percent.married.cap` | Through 1987: `rate` of AGI between a floor and a cap (`married` halved on separate returns; `single` covers head of household). |  | 1977-1987 | 2800 |  |
| `payroll_tax_deduction_cap.payroll` | Through 1987 payroll and self-employment tax are deductible up to these amounts per taxpayer (no cap 1985-1987). |  | 1977-1984 | 2532.6 |  |
| `payroll_tax_deduction_cap.self_employment` | Through 1987 payroll and self-employment tax are deductible up to these amounts per taxpayer (no cap 1985-1987). |  | 1977-1984 | 4271.4 |  |
| `personal_exemption` | Per federal exemption, plus one for a head of household. From 2024 by filing status, plus an amount per dependent and a head-of-household addition. |  | 1977-2023 | 2250 |  |
| `child_care_credit_federal_share` | Child care credit: a share of the federal credit (up to regular tax), by Kansas AGI ([AGI, share] interpolated) or a single share; none 2013-2018. |  | 1977-2026 | 0.5 |  |
| `homestead_rent_share` | Homestead property tax refund on property tax plus `homestead_rent_share` of rent. Through 1996, at household income up to `income_ceiling`: the full amount up to `homestead_full_refund_income`, otherwise up to `cap` less the reduction schedule ([income, rate] brackets). |  | 1977-2026 | 0.0 |  |
| `homestead_refund.income_ceiling` | Homestead property tax refund on property tax plus `homestead_rent_share` of rent. Through 1996, at household income up to `income_ceiling`: the full amount up to `homestead_full_refund_income`, otherwise up to `cap` less the reduction schedule ([income, rate] brackets). |  | 1977-1995 | 17200 |  |
| `homestead_refund.cap` | Homestead property tax refund on property tax plus `homestead_rent_share` of rent. Through 1996, at household income up to `income_ceiling`: the full amount up to `homestead_full_refund_income`, otherwise up to `cap` less the reduction schedule ([income, rate] brackets). |  | 1977-1996 | 590 |  |
| `homestead_full_refund_income` | Homestead property tax refund on property tax plus `homestead_rent_share` of rent. Through 1996, at household income up to `income_ceiling`: the full amount up to `homestead_full_refund_income`, otherwise up to `cap` less the reduction schedule ([income, rate] brackets). |  | 1977-1996 | 3400 |  |
| `homestead_reduction_schedule` | Homestead property tax refund on property tax plus `homestead_rent_share` of rent. Through 1996, at household income up to `income_ceiling`: the full amount up to `homestead_full_refund_income`, otherwise up to `cap` less the reduction schedule ([income, rate] brackets). |  | 1977-1996 | [[0, 0.0], [3400, 0.02], [4200, 0.04], [4600, 0.045]] |  |
| `food_refund_aged.amount` | Food sales tax refund. Through 1985: `amount` per taxpayer 65 or older (up to the number of exemptions) at household income up to `income_limit`. |  | 1977-1985 | 20 |  |
| `food_refund_aged.income_limit` | Food sales tax refund. Through 1985: `amount` per taxpayer 65 or older (up to the number of exemptions) at household income up to `income_limit`. |  | 1977-1985 | 10000 |  |
| `federal_tax_deduction_caps.cap` | Federal tax deduction: in full through 1982 and 1987-1988; 1983-1984 up to `cap` per taxpayer, `cap` again up to `upper_cap`, and half above; 1985-1986 in proportion to Kansas AGI; none from 1989. |  | 1983-1984 | 5000 |  |
| `federal_tax_deduction_caps.upper_cap` | Federal tax deduction: in full through 1982 and 1987-1988; 1983-1984 up to `cap` per taxpayer, `cap` again up to `upper_cap`, and half above; 1985-1986 in proportion to Kansas AGI; none from 1989. |  | 1983-1984 | 10000 |  |
| `food_refund_tiers` | 1986-1997: [income limit, base, per additional exemption]; the first two limits are exclusive, the last inclusive. |  | 1986-1997 | [[5000, 40, 30], [10000, 30, 25], [13000, 20, 15]] |  |
| `brackets.other` | Rate schedules, [start of bracket, rate]. A single schedule: joint returns are taxed on half their income, doubled, or on each earner's share if lower. By status: `joint` for joint returns, `other` for the rest. |  | 1988-2012, 2024-2026 | [[0, 0.052], [23000, 0.0558]] |  |
| `brackets.joint` | Rate schedules, [start of bracket, rate]. A single schedule: joint returns are taxed on half their income, doubled, or on each earner's share if lower. By status: `joint` for joint returns, `other` for the rest. |  | 1988-2012, 2024-2026 | [[0, 0.052], [46000, 0.0558]] |  |
| `standard_deduction.single` | Standard deduction by filing status from 1988 | dollars | 1988-2026 | 3605 |  |
| `standard_deduction.married_joint` | Standard deduction by filing status from 1988 | dollars | 1988-2026 | 8240 |  |
| `standard_deduction.head_of_household` | Standard deduction by filing status from 1988 | dollars | 1988-2026 | 6180 |  |
| `standard_deduction.married_separate` | Standard deduction by filing status from 1988 | dollars | 1988-2026 | 4120 |  |
| `aged_standard_deduction` | Additional standard deduction per taxpayer 65 or older (single-type, married-type). |  | 1988-2026 | [850, 700] |  |
| `itemized_limitation.threshold` | 1991-2009 itemized limitation: the state tax deduction is reduced in the share of the federal limitation, `rate` of AGI above the threshold (times `itemized_limitation_index`, halved on separate returns) at most `cap_rate` of itemized deductions. |  | 1991-2009 | 100000 |  |
| `itemized_limitation.rate` | 1991-2009 itemized limitation: the state tax deduction is reduced in the share of the federal limitation, `rate` of AGI above the threshold (times `itemized_limitation_index`, halved on separate returns) at most `cap_rate` of itemized deductions. |  | 1991-2009 | 0.03 |  |
| `itemized_limitation.cap_rate` | 1991-2009 itemized limitation: the state tax deduction is reduced in the share of the federal limitation, `rate` of AGI above the threshold (times `itemized_limitation_index`, halved on separate returns) at most `cap_rate` of itemized deductions. |  | 1991-2009 | 0.8 |  |
| `itemized_limitation_index` | 1991-2009 itemized limitation: the state tax deduction is reduced in the share of the federal limitation, `rate` of AGI above the threshold (times `itemized_limitation_index`, halved on separate returns) at most `cap_rate` of itemized deductions. |  | 1991-2009 | 1.668 |  |
| `homestead_property_tax_cap` | From 1997: property tax (up to `homestead_property_tax_cap`) times a share by income ([income, share] interpolated) below the income limit. |  | 1997-2026 | 700 |  |
| `homestead_refund_income_limit` | From 1997: property tax (up to `homestead_property_tax_cap`) times a share by income ([income, share] interpolated) below the income limit. |  | 1997-2026 | 43390 |  |
| `homestead_refund_share` | From 1997: property tax (up to `homestead_property_tax_cap`) times a share by income ([income, share] interpolated) below the income limit. |  | 1997-2026 | [[6000, 1.0], [7000, 0.96], [8000, 0.92], [9000, 0.88], [100... |  |
| `dependent_standard_deduction_minimum` | From 1998 a dependent filer's standard deduction is at most the greater of this and earned income. |  | 1998-2026 | 500 |  |
| `food_sales_tax_credit_amount` | From 1998, with a dependent or taxpayer 65 or older: per exemption, twice the amount up to the AGI ceiling and the amount up to twice it (from 2013 the amount up to the ceiling). Repealed for 2025. |  | 1998-2026 | 0.0 |  |
| `food_sales_tax_refund_agi_ceiling` | From 1998, with a dependent or taxpayer 65 or older: per exemption, twice the amount up to the AGI ceiling and the amount up to twice it (from 2013 the amount up to the ceiling). Repealed for 2025. |  | 1998-2026 | 30615 |  |
| `eitc_rate` | Earned income credit from 1998: a share of the federal credit. |  | 1998-2026 | 0.17 |  |
| `social_security_agi_limit` | Social Security benefits are exempt at federal AGI up to this amount. |  | 2007-2026 | 1e+20 |  |
| `senior_property_relief_share` | From 2008, property tax relief for low-income seniors replaces it: this share of property tax when household income is under the limit. |  | 2008-2026 | 0.75 |  |
| `senior_property_relief_income_limit` | From 2008, property tax relief for low-income seniors replaces it: this share of property tax when household income is under the limit. |  | 2008-2026 | 25380 |  |
| `itemized_scaling` | From 2013 itemized deductions are scaled by this share. |  | 2013-2020 | 1.0 |  |
| `zero_tax_taxable_income.single` | 2015-2023: no tax at taxable income up to these amounts. From 2024: no tax at Kansas AGI up to `zero_tax_agi`. |  | 2015-2023 | 2500 |  |
| `zero_tax_taxable_income.joint` | 2015-2023: no tax at taxable income up to these amounts. From 2024: no tax at Kansas AGI up to `zero_tax_agi`. |  | 2015-2023 | 5000 |  |
| `zero_tax_agi.joint` | 2015-2023: no tax at taxable income up to these amounts. From 2024: no tax at Kansas AGI up to `zero_tax_agi`. |  | 2024-2026 | 26560 |  |
| `zero_tax_agi.other` | 2015-2023: no tax at taxable income up to these amounts. From 2024: no tax at Kansas AGI up to `zero_tax_agi`. |  | 2024-2026 | 12765 |  |
| `exemptions_by_status.by_status.single` | Per federal exemption, plus one for a head of household. From 2024 by filing status, plus an amount per dependent and a head-of-household addition. |  | 2024-2026 | 9160 |  |
| `exemptions_by_status.by_status.married_joint` | Per federal exemption, plus one for a head of household. From 2024 by filing status, plus an amount per dependent and a head-of-household addition. |  | 2024-2026 | 18320 |  |
| `exemptions_by_status.by_status.married_separate` | Per federal exemption, plus one for a head of household. From 2024 by filing status, plus an amount per dependent and a head-of-household addition. |  | 2024-2026 | 9160 |  |
| `exemptions_by_status.by_status.head_of_household` | Per federal exemption, plus one for a head of household. From 2024 by filing status, plus an amount per dependent and a head-of-household addition. |  | 2024-2026 | 9160 |  |
| `exemptions_by_status.dependent` | Per federal exemption, plus one for a head of household. From 2024 by filing status, plus an amount per dependent and a head-of-household addition. |  | 2024-2026 | 2320 |  |
| `exemptions_by_status.head_of_household_addition` | Per federal exemption, plus one for a head of household. From 2024 by filing status, plus an amount per dependent and a head-of-household addition. |  | 2024-2026 | 2320 |  |
