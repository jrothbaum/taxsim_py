# HI parameters

See [Changing the law](index.md) for how to use these names.

## `states/hi`

Hawaii individual income tax.

Source: 1977-2021 NBER TAXSIM (`hitax`); 2022 on, HRS Chapter 235, N-11 instructions and PolicyEngine-US `gov.states.hi.tax.income`. Not modeled (no TAXSIM input): the disability exemption, medical expenses and the charitable additions.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `capital_gains_floor_per_taxpayer` | Capital gains alternative tax: gains above the ordinary-income floor (per taxpayer, or for a head of household) are taxed at a flat rate. |  | 1977-2026 | 24000 |  |
| `capital_gains_floor_hoh` | Capital gains alternative tax: gains above the ordinary-income floor (per taxpayer, or for a head of household) are taxed at a flat rate. |  | 1977-2026 | 36000 |  |
| `capital_gains_rate` | Capital gains alternative tax: gains above the ordinary-income floor (per taxpayer, or for a head of household) are taxed at a flat rate. |  | 1977-2026 | 0.0725 |  |
| `itemized_phaseout_rate` | Itemized deduction limitation from 1991: `itemized_phaseout_rate` of AGI above the threshold (halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, none in 2010). |  | 1991-2026 | 0.03 |  |
| `itemized_phaseout_cap_rate` | Itemized deduction limitation from 1991: `itemized_phaseout_rate` of AGI above the threshold (halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, none in 2010). |  | 1991-2026 | 0.8 |  |
| `child_care_credit_max_dependents` | Child and dependent care credit: expenses up to `child_care_credit_cap_per_dependent` for up to `child_care_credit_max_dependents` (joint returns: up to the lower wage), times a rate of `max_pct` less one point per `step` of AGI above `start`, at least `min_pct`. |  | 1977-2026 | 2 |  |
| `renter_credit_min_rent` | Renter's credit per exemption (taxpayers, dependents and taxpayers 65 or older) for rent of at least the minimum and AGI under the limit, times the number of aged taxpayers (at least one), as TAXSIM has it. |  | 1977-2026 | 1000 |  |
| `brackets.single` | Rate schedules, [start of bracket, rate]. Joint returns are taxed on half their income on the `single` schedule and the tax doubled; heads of household have their own schedule. |  | 1977-2026 | [[0, 0.014], [9600, 0.032], [14400, 0.055], [19200, 0.064], ... | for 2025 on (Act 46 of 2024): PolicyEngine-US gov.states.hi.tax.income.rates. |
| `brackets.head_of_household` | Rate schedules, [start of bracket, rate]. Joint returns are taxed on half their income on the `single` schedule and the tax doubled; heads of household have their own schedule. |  | 1977-2026 | [[0, 0.014], [14400, 0.032], [21600, 0.055], [28800, 0.064],... | for 2025 on (Act 46 of 2024): PolicyEngine-US gov.states.hi.tax.income.rates. |
| `personal_exemption` | Per taxpayer, dependent and taxpayer 65 or older; none for dependent filers. |  | 1977-2026 | 1144 |  |
| `standard_deduction.single` | Standard deduction by filing status | dollars | 1977-2026 | 8000 |  |
| `standard_deduction.married_joint` | Standard deduction by filing status | dollars | 1977-2026 | 16000 |  |
| `standard_deduction.married_separate` | Standard deduction by filing status | dollars | 1977-2026 | 8000 |  |
| `standard_deduction.head_of_household` | Standard deduction by filing status | dollars | 1977-2026 | 12000 |  |
| `child_care_credit_cap_per_dependent` | Child and dependent care credit: expenses up to `child_care_credit_cap_per_dependent` for up to `child_care_credit_max_dependents` (joint returns: up to the lower wage), times a rate of `max_pct` less one point per `step` of AGI above `start`, at least `min_pct`. |  | 1977-2026 | 2500 |  |
| `child_care_credit_rate.min_pct` | Child and dependent care credit: expenses up to `child_care_credit_cap_per_dependent` for up to `child_care_credit_max_dependents` (joint returns: up to the lower wage), times a rate of `max_pct` less one point per `step` of AGI above `start`, at least `min_pct`. |  | 1977-2026 | 15 |  |
| `child_care_credit_rate.max_pct` | Child and dependent care credit: expenses up to `child_care_credit_cap_per_dependent` for up to `child_care_credit_max_dependents` (joint returns: up to the lower wage), times a rate of `max_pct` less one point per `step` of AGI above `start`, at least `min_pct`. |  | 1977-2026 | 25 |  |
| `child_care_credit_rate.start` | Child and dependent care credit: expenses up to `child_care_credit_cap_per_dependent` for up to `child_care_credit_max_dependents` (joint returns: up to the lower wage), times a rate of `max_pct` less one point per `step` of AGI above `start`, at least `min_pct`. |  | 1977-2026 | 25000 |  |
| `child_care_credit_rate.step` | Child and dependent care credit: expenses up to `child_care_credit_cap_per_dependent` for up to `child_care_credit_max_dependents` (joint returns: up to the lower wage), times a rate of `max_pct` less one point per `step` of AGI above `start`, at least `min_pct`. |  | 1977-2026 | 5000 |  |
| `general_credit_per_exemption` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 1977-2006, 2008-2026 | 0 |  |
| `renter_credit_per_exemption` | Renter's credit per exemption (taxpayers, dependents and taxpayers 65 or older) for rent of at least the minimum and AGI under the limit, times the number of aged taxpayers (at least one), as TAXSIM has it. |  | 1977-2026 | 50 |  |
| `renter_credit_agi_limit` | Renter's credit per exemption (taxpayers, dependents and taxpayers 65 or older) for rent of at least the minimum and AGI under the limit, times the number of aged taxpayers (at least one), as TAXSIM has it. |  | 1977-2026 | 30000 |  |
| `excise_credit` | Excise tax credit through 1994, per taxpayer (times the aged count, at least one) by Hawaii AGI, [AGI, amount] interpolated. |  | 1977-1994 | [[6000, 55], [8000, 45], [10000, 35], [12000, 25], [15000, 2... |  |
| `food_credit` | Food tax credit through 1998, per taxpayer and dependent. |  | 1977-1998 | 27 |  |
| `standard_deduction_agi_share` | 1980: the standard deduction is at most this share of AGI. |  | 1980 | 0.1 |  |
| `itemized_limitation.threshold` | Itemized deduction limitation from 1991: `itemized_phaseout_rate` of AGI above the threshold (halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, none in 2010). |  | 1991-2026 | 166800 |  |
| `itemized_limitation.reduction_share` | Itemized deduction limitation from 1991: `itemized_phaseout_rate` of AGI above the threshold (halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, none in 2010). |  | 1991-2026 | 1.0 |  |
| `low_income_credit.amounts` | Refundable low-income credit 1999-2007, per taxpayer and dependent: the amount for the first AGI ceiling not exceeded (the last inclusive). |  | 1999-2007 | [35, 25, 10] |  |
| `low_income_credit.ceilings` | Refundable low-income credit 1999-2007, per taxpayer and dependent: the amount for the first AGI ceiling not exceeded (the last inclusive). |  | 1999-2007 | [10000, 15000, 20000] |  |
| `general_credit_phaseout.head_of_household.max` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 140 |  |
| `general_credit_phaseout.head_of_household.slope` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 70 |  |
| `general_credit_phaseout.head_of_household.limit` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 60000 |  |
| `general_credit_phaseout.married_joint.max` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 160 |  |
| `general_credit_phaseout.married_joint.slope` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 90 |  |
| `general_credit_phaseout.married_joint.limit` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 60000 |  |
| `general_credit_phaseout.other.max` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 65 |  |
| `general_credit_phaseout.other.slope` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 25 |  |
| `general_credit_phaseout.other.limit` | General income tax credit per taxpayer and dependent; in 2007 instead `max - slope * agi / limit` below the limit. |  | 2007 | 30000 |  |
| `food_excise_credit.single` | Refundable food/excise tax credit from 2008, per taxpayer and dependent by federal AGI, [AGI, amount] interpolated. |  | 2008-2026 | [[14999, 220], [19999, 200], [24999, 170], [29999, 140], [39... | for 2023 on: the Department of Taxation's credit schedule. |
| `food_excise_credit.other` | Refundable food/excise tax credit from 2008, per taxpayer and dependent by federal AGI, [AGI, amount] interpolated. |  | 2008-2026 | [[14999, 220], [19999, 200], [24999, 170], [29999, 140], [39... | for 2023 on: the Department of Taxation's credit schedule. |
| `personal_exemption_phaseout.base` | 2009-2015: exemptions fall by `share_per_step` for each `step` (halved on separate returns) of AGI above `base` (times the head-of-household or married multiplier; married halved on separate returns). |  | 2009-2015 | 119963 |  |
| `personal_exemption_phaseout.step` | 2009-2015: exemptions fall by `share_per_step` for each `step` (halved on separate returns) of AGI above `base` (times the head-of-household or married multiplier; married halved on separate returns). |  | 2009-2015 | 2500 |  |
| `personal_exemption_phaseout.multiplier_hoh` | 2009-2015: exemptions fall by `share_per_step` for each `step` (halved on separate returns) of AGI above `base` (times the head-of-household or married multiplier; married halved on separate returns). |  | 2009-2015 | 1.25 |  |
| `personal_exemption_phaseout.multiplier_married` | 2009-2015: exemptions fall by `share_per_step` for each `step` (halved on separate returns) of AGI above `base` (times the head-of-household or married multiplier; married halved on separate returns). |  | 2009-2015 | 1.5 |  |
| `personal_exemption_phaseout.share_per_step` | 2009-2015: exemptions fall by `share_per_step` for each `step` (halved on separate returns) of AGI above `base` (times the head-of-household or married multiplier; married halved on separate returns). |  | 2009-2015 | 0.02 |  |
| `state_tax_deduction_agi_limit.head_of_household` | From 2011 the state tax deduction is removed above these federal AGI limits. |  | 2011-2026 | 150000 |  |
| `state_tax_deduction_agi_limit.single_or_separate` | From 2011 the state tax deduction is removed above these federal AGI limits. |  | 2011-2026 | 100000 |  |
| `state_tax_deduction_agi_limit.married_joint` | From 2011 the state tax deduction is removed above these federal AGI limits. |  | 2011-2026 | 200000 |  |
| `itemized_cap.threshold_hoh` | 2011-2015: above a federal AGI threshold itemized deductions are capped (per taxpayer, or for a head of household). |  | 2011-2015 | 150000 |  |
| `itemized_cap.threshold_per_taxpayer` | 2011-2015: above a federal AGI threshold itemized deductions are capped (per taxpayer, or for a head of household). |  | 2011-2015 | 100000 |  |
| `itemized_cap.amount_hoh` | 2011-2015: above a federal AGI threshold itemized deductions are capped (per taxpayer, or for a head of household). |  | 2011-2015 | 37500 |  |
| `itemized_cap.amount_per_taxpayer` | 2011-2015: above a federal AGI threshold itemized deductions are capped (per taxpayer, or for a head of household). |  | 2011-2015 | 25000 |  |
| `eitc_federal_share` | Earned income credit from 2018: a share of the federal credit, nonrefundable until 2023. |  | 2018-2026 | 0.4 |  |
| `eitc_refundable` | Earned income credit from 2018: a share of the federal credit, nonrefundable until 2023. |  | 2018-2026 | true |  |
