# Federal parameters

See [Changing the law](index.md) for how to use these names.

## `national/amt`

Federal alternative minimum tax (AMT). AMT income is regular income without itemized deductions other than mortgage interest.

Source: IRC section 55, Form 6251 instructions and Revenue Procedures; checked against PolicyEngine-US

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `exemption.single` | AMT exemption by filing status | dollars | 1987-2026 | 90100 |  |
| `exemption.head_of_household` | AMT exemption by filing status | dollars | 1987-2026 | 90100 |  |
| `exemption.married_separate` | AMT exemption by filing status | dollars | 1987-2026 | 70100 |  |
| `exemption.married_joint` | AMT exemption by filing status | dollars | 1987-2026 | 140200 |  |
| `exemption_phaseout_threshold.single` | AMT income above which the exemption falls | dollars | 1987-2026 | 500000 |  |
| `exemption_phaseout_threshold.head_of_household` | AMT income above which the exemption falls | dollars | 1987-2026 | 500000 |  |
| `exemption_phaseout_threshold.married_separate` | AMT income above which the exemption falls | dollars | 1987-2026 | 500000 |  |
| `exemption_phaseout_threshold.married_joint` | AMT income above which the exemption falls | dollars | 1987-2026 | 1000000 |  |
| `exemption_phaseout_rate` | Share of AMT income over the threshold by which the exemption falls | rate | 1987-2026 | 0.5 | P.L. 119-21 |
| `rate_breakpoint` | AMT income after the exemption at which the higher AMT rate starts (halved for married filing separately) | dollars | 1987-2026 | 244500 |  |
| `rate_below_breakpoint` | AMT rate up to the breakpoint | rate | 1987-2026 | 0.26 |  |
| `rate_above_breakpoint` | AMT rate above the breakpoint | rate | 1987-2026 | 0.28 |  |
| `separate_return_addback_threshold` | AMT income above which a separate return adds back part of the excess | dollars | 1990-2026 | 745200 |  |
| `separate_return_addback_rate` | Share of AMT income over the threshold that a separate return adds back | rate | 1990-2026 | 0.25 |  |
| `young_filer_exemption_addition` | Amount added to earned income to cap the AMT exemption of a dependent or young filer | dollars | 1990-2026 | 9550 | Rev. Proc. 2022-38, 2023-34 and 2024-40, section .12 |
| `young_filer_age` | Age below which a filer's AMT exemption is capped by earned income | years of age | 1990-2026 | 0 |  |
| `cg_rate_15_ceiling.single` | Income at which the 15% rate on capital gains ends within the AMT | dollars | 1997-2026 | 545500 |  |
| `cg_rate_15_ceiling.head_of_household` | Income at which the 15% rate on capital gains ends within the AMT | dollars | 1997-2026 | 579600 |  |
| `cg_rate_15_ceiling.married_separate` | Income at which the 15% rate on capital gains ends within the AMT | dollars | 1997-2026 | 306850 |  |
| `cg_rate_15_ceiling.married_joint` | Income at which the 15% rate on capital gains ends within the AMT | dollars | 1997-2026 | 613700 |  |
| `gains_top_rate_addition` | Rate added to the 15% capital gains rate above its ceiling within the AMT | rate | 1997-2026 | 0.05 |  |

## `national/analytic_rate`

Constants of TAXSIM's analytic federal marginal tax rate, which some states read for 1977-2000.

Source: NBER TAXSIM (law79, law87)

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `social_security_first_tier_share` | Share of the bracket rate added while benefits phase in at the first tier | share | 1977-2000 | 0.5 |  |
| `social_security_second_tier_share` | Share of the bracket rate added while benefits phase in at the second tier | share | 1987-2000 | 0.85 |  |
| `partial_unemployment_share` | Share of the bracket rate added while unemployment compensation is partly taxable | share | 1977-1986 | 0.5 |  |
| `surtax_rate` | Rate added while the 1988-1996 surtaxes phase in | rate | 1988-1996 | 0.05 |  |
| `exemption_surtax_cap_share` | Share of exemptions at which the exemption surtax stops | share | 1988-1996 | 0.28 |  |
| `exemption_phaseout_rate` | Slope of the personal exemption phaseout per step | rate | 1988-2000 | 0.02 |  |
| `exemption_phaseout_step` | AGI step of the personal exemption phaseout | dollars | 1988-2000 | 2500.0 |  |
| `exemption_phaseout_range` | AGI range over which the personal exemption phaseout adds to the rate | dollars | 1991-2000 | 122500.0 |  |
| `gains_maximum_rate` | Maximum rate on long-term gains reported as the bracket rate | rate | 1987-2000 | 0.28 |  |
| `itemized_limitation_rate` | Slope of the itemized deduction limitation | rate | 1987-2000 | 0.03 |  |
| `child_care_rate_agi_start` | AGI at which the child care credit rate starts to fall | dollars | 1987-2000 | 10000.0 |  |
| `child_care_rate_agi_end` | AGI at which the child care credit rate stops falling | dollars | 1987-2000 | 30000.0 |  |
| `child_care_rate_step` | AGI that lowers the child care credit rate by one point | dollars | 1987-2000 | 2000.0 |  |
| `elderly_credit_share` | Rate of the credit for the elderly | rate | 1987-2000 | 0.15 |  |
| `elderly_credit_points` | Percentage points used in the slope of the credit for the elderly | percentage points | 1987-2000 | 50.0 |  |
| `child_tax_credit_points` | Slope of the child tax credit phaseout | rate | 1998-2000 | 0.05 |  |
| `amt_exemption_phaseout_coefficient` | Multiple of the AMT rate while the AMT exemption phases out | factor | 1987-2000 | 1.25 |  |
| `amt_breakpoint` | AMT income at which the higher AMT rate starts | dollars | 1993-2000 | 175000.0 |  |
| `amt_gains_margin` | Excess of gains over AMT income at which the rate on gains is used | dollars | 1997-2000 | 100.0 |  |
| `amt_gains_rate` | Rate on gains above the 15% bracket within the AMT | rate | 1997-2000 | 0.2 |  |
| `amt_gains_low_rate` | Rate on gains within the 15% bracket within the AMT | rate | 1997-2000 | 0.1 |  |
| `law79_child_care_rate_floor` | Lowest child care credit rate in the 1977-1986 rate | rate | 1977-1986 | 0.2 |  |
| `law79_child_care_rate_top` | Highest child care credit rate in the 1977-1986 rate | rate | 1977-1986 | 0.3 |  |
| `law79_child_care_slope_divisor` | Divisor in the slope of the 1977-1986 child care credit | factor | 1977-1986 | 2000.0 |  |
| `law79_child_care_low_rate_points` | Points taken off the rate at the lowest 1977-1986 child care credit rate | percentage points | 1977-1986 | 20.0 |  |
| `law79_child_care_high_rate_points` | Points taken off the rate at the highest 1977-1986 child care credit rate | percentage points | 1977-1986 | 30.0 |  |
| `amt_rate` | AMT rate | rate | 1987-2000 | 0.26 |  |
| `amt_high_rate` | AMT rate above the breakpoint | rate | 1993-2000 | 0.28 |  |

## `national/capital_gains`

Federal tax on long-term capital gains and qualified dividends. All dividends are treated as qualified.

Source: Rev. Proc. 2024-40

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `net_capital_loss_limit` | Largest net capital loss deducted against other income (halved for married filing separately) | dollars | 1987-2026 | 3000 |  |
| `maximum_rate` | Maximum rate on long-term gains before the 1997 preferential rates | rate | 1987-1996 | 0.28 |  |
| `rate_28_ceiling.single` | Top of the 28% bracket in 1987; the maximum gains rate applies above it | dollars | 1987 | 27000 |  |
| `rate_28_ceiling.married_joint` | Top of the 28% bracket in 1987; the maximum gains rate applies above it | dollars | 1987 | 45000 |  |
| `rate_28_ceiling.married_separate` | Top of the 28% bracket in 1987; the maximum gains rate applies above it | dollars | 1987 | 22500 |  |
| `rate_28_ceiling.head_of_household` | Top of the 28% bracket in 1987; the maximum gains rate applies above it | dollars | 1987 | 38000 |  |
| `rate_0_ceiling.single` | Taxable income at which the lowest rate on gains and dividends ends and the middle rate starts | dollars | 1987-2026 | 49450 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_0_ceiling.head_of_household` | Taxable income at which the lowest rate on gains and dividends ends and the middle rate starts | dollars | 1987-2026 | 66200 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_0_ceiling.married_separate` | Taxable income at which the lowest rate on gains and dividends ends and the middle rate starts | dollars | 1987-2026 | 49450 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_0_ceiling.married_joint` | Taxable income at which the lowest rate on gains and dividends ends and the middle rate starts | dollars | 1987-2026 | 98900 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_15_ceiling.single` | Taxable income at which the middle rate on gains and dividends ends and the top rate starts (a very large number where there is no top rate) | dollars | 1987-2026 | 545500 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_15_ceiling.head_of_household` | Taxable income at which the middle rate on gains and dividends ends and the top rate starts (a very large number where there is no top rate) | dollars | 1987-2026 | 579600 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_15_ceiling.married_separate` | Taxable income at which the middle rate on gains and dividends ends and the top rate starts (a very large number where there is no top rate) | dollars | 1987-2026 | 306850 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_15_ceiling.married_joint` | Taxable income at which the middle rate on gains and dividends ends and the top rate starts (a very large number where there is no top rate) | dollars | 1987-2026 | 613700 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_0` | Lowest rate on gains and dividends (10% before 2003) | rate | 1997-2026 | 0.0 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_15` | Middle rate on gains and dividends (20% before 2003) | rate | 1997-2026 | 0.15 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `rate_20` | Top rate on gains and dividends | rate | 1997-2000, 2004-2026 | 0.2 | 2024-2025: Rev. Proc. 2023-34 and 2024-40. |
| `transition_rates.dividends_low` | 2003 lower rate on qualified dividends | rate | 2003 | 0.05 |  |
| `transition_rates.gains_low` | 2003 lower rate on long-term gains | rate | 2003 | 0.1 |  |
| `transition_rates.dividends_high` | 2003 higher rate on qualified dividends | rate | 2003 | 0.15 |  |
| `transition_rates.gains_high` | 2003 higher rate on long-term gains | rate | 2003 | 0.2 |  |

## `national/credits`

Federal credits other than the earned income credit.

Source: Internal Revenue Code, Form 1040 instructions and Revenue Procedures; checked against PolicyEngine-US

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `child_care_credit.max_qualifying_persons` | Most children or dependents whose care expenses count | people | 1987-2026 | 2 | IRC section 21 |
| `child_tax_credit.phaseout_rate_per_1000` | Fall in the credits per $1,000 of AGI over the threshold | dollars | 1987-2026 | 50 | IRC section 24 |
| `child_care_credit.max_expense_per_person` | Largest care expense per child or dependent | dollars per person | 1987-2026 | 3000 | IRC section 21 |
| `child_care_credit.rate.top_rate` | Child care credit rate at low AGI | rate | 1987-2026 | 0.35 | IRC section 21 |
| `child_care_credit.rate.floor_rate` | Lowest child care credit rate | rate | 1987-2020, 2022-2026 | 0.2 | IRC section 21 |
| `child_care_credit.rate.phase_start` | AGI above which the child care credit rate falls | dollars | 1987-2020, 2022-2026 | 15000 | IRC section 21 |
| `child_care_credit.rate.step_amount` | AGI over the start that lowers the child care credit rate by one point | dollars | 1987-2020, 2022-2026 | 2000 | IRC section 21 |
| `child_care_credit.refundable` | Whether the child care credit is refundable | true or false | 1987-2026 | false | IRC section 21 |
| `child_tax_credit.phaseout_threshold.single` | AGI above which the child tax credit and other dependent credit fall | dollars | 1987-2026 | 200000 | IRC section 24 |
| `child_tax_credit.phaseout_threshold.married_joint` | AGI above which the child tax credit and other dependent credit fall | dollars | 1987-2026 | 400000 | IRC section 24 |
| `child_tax_credit.phaseout_threshold.married_separate` | AGI above which the child tax credit and other dependent credit fall | dollars | 1987-2026 | 200000 | IRC section 24 |
| `child_tax_credit.phaseout_threshold.head_of_household` | AGI above which the child tax credit and other dependent credit fall | dollars | 1987-2026 | 200000 | IRC section 24 |
| `child_tax_credit.amount_per_child` | Child tax credit per child | dollars per child | 1998-2020, 2022-2026 | 2200 | P.L. 119-21 sec. 70104 |
| `child_tax_credit.refundable_minimum_children` | Children needed for the credit to be refundable in 1998-2000 | children | 1998-2000 | 3 | IRC 24(d) as enacted by P.L. 105-34 |
| `child_tax_credit.actc_earned_income_floor` | Earned income above which part of the child tax credit is refundable | dollars | 2001-2020, 2022-2026 | 2500 | IRC section 24 |
| `child_tax_credit.actc_rate` | Share of earned income over the floor that is refundable | rate | 2001-2020, 2022-2026 | 0.15 | IRC section 24 |
| `telephone_excise_credit.per_exemption` | Refund per exemption | dollars | 2006 | 10 |  |
| `telephone_excise_credit.max_exemptions` | Most exemptions that count | exemptions | 2006 | 4 |  |
| `telephone_excise_credit.base_exemptions` | Exemptions added to every return's count | exemptions | 2006 | 2 |  |
| `economic_stimulus_rebate.per_filer` | Largest rebate per taxpayer | dollars per person | 2008 | 600 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.minimum_credit` | Smallest rebate per taxpayer who qualifies | dollars per person | 2008 | 300 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.per_child` | Rebate per qualifying child | dollars per child | 2008 | 300 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.phaseout_start` | AGI per taxpayer above which the rebate falls | dollars per person | 2008 | 75000 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.phaseout_rate` | Share of AGI over the start by which the rebate falls | rate | 2008 | 0.05 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.minimum_income` | Earned income plus Social Security benefits that qualify for the smallest rebate | dollars | 2008 | 3000 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.gross_income_threshold.single` | Gross income above which any tax qualifies for the smallest rebate | dollars | 2008 | 8950 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.gross_income_threshold.married_joint` | Gross income above which any tax qualifies for the smallest rebate | dollars | 2008 | 17900 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.gross_income_threshold.married_separate` | Gross income above which any tax qualifies for the smallest rebate | dollars | 2008 | 8950 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `economic_stimulus_rebate.gross_income_threshold.head_of_household` | Gross income above which any tax qualifies for the smallest rebate | dollars | 2008 | 11500 | Economic Stimulus Act of 2008; Form 1040 instructions, Recovery Rebate Credit Worksheet |
| `making_work_pay.rate` | Making Work Pay credit as a share of earned income | rate | 2009-2010 | 0.062 |  |
| `making_work_pay.max_credit` | Largest Making Work Pay credit per taxpayer | dollars per person | 2009-2010 | 400 |  |
| `making_work_pay.phaseout_start` | AGI per taxpayer above which the credit falls | dollars per person | 2009-2010 | 75000 |  |
| `making_work_pay.phaseout_rate` | Share of AGI over the start by which the credit falls | rate | 2009-2010 | 0.02 |  |
| `making_work_pay.income_ceiling` | AGI per taxpayer at which there is no credit | dollars per person | 2009-2010 | 95000 |  |
| `making_work_pay.benefit_offset` | Largest reduction of the credit for Social Security benefits | dollars per person | 2009-2010 | 250 |  |
| `child_tax_credit.actc_max_refundable_per_child` | Largest refundable child tax credit per child | dollars per child | 2018-2020, 2022-2026 | 1700 | IRC section 24 |
| `other_dependent_credit.amount` | Credit per dependent who does not qualify for the child tax credit | dollars per dependent | 2018-2026 | 500 | IRC section 24 |
| `recovery_rebate.phaseout_start.single` | AGI above which the payments fall | dollars | 2020-2021 | 75000 | IRC sections 6428 and 6428B |
| `recovery_rebate.phaseout_start.married_joint` | AGI above which the payments fall | dollars | 2020-2021 | 150000 | IRC sections 6428 and 6428B |
| `recovery_rebate.phaseout_start.head_of_household` | AGI above which the payments fall | dollars | 2020-2021 | 112500 | IRC sections 6428 and 6428B |
| `recovery_rebate.phaseout_start.married_separate` | AGI above which the payments fall | dollars | 2020-2021 | 75000 | IRC sections 6428 and 6428B |
| `recovery_rebate.phaseout_rate` | Share of AGI over the start by which each 2020 payment falls | rate | 2020 | 0.05 | IRC sections 6428 and 6428B |
| `recovery_rebate.payments` | The two 2020 payments, each per adult and per child under 13 | dollars per person | 2020 | [{"per_adult": 1200, "per_child": 500}, {"per_adult": 600, "... | IRC sections 6428 and 6428B |
| `child_care_credit.rate.mid_rate` | 2021 child care credit rate between the two phases | rate | 2021 | 0.2 | IRC section 21 |
| `child_care_credit.rate.first_phase_start` | 2021 AGI above which the rate falls from the top to the middle rate | dollars | 2021 | 125000 | IRC section 21 |
| `child_care_credit.rate.first_phase_ceiling` | 2021 AGI at which the rate reaches the middle rate | dollars | 2021 | 183000 | IRC section 21 |
| `child_care_credit.rate.first_phase_step_amount` | 2021 AGI that lowers the rate by one point in the first phase | dollars | 2021 | 2000 | IRC section 21 |
| `child_care_credit.rate.second_phase_start` | 2021 AGI above which the rate falls from the middle rate to zero | dollars | 2021 | 400000 | IRC section 21 |
| `child_care_credit.rate.second_phase_ceiling` | 2021 AGI at which the rate reaches zero | dollars | 2021 | 438000 | IRC section 21 |
| `child_care_credit.rate.second_phase_step_amount` | 2021 AGI that lowers the rate by one point in the second phase | dollars | 2021 | 2000 | IRC section 21 |
| `child_tax_credit.enhanced.young_child_amount` | 2021 credit per child under 6 | dollars per child | 2021 | 3600 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.older_child_amount` | 2021 credit per older child | dollars per child | 2021 | 3000 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.base_amount_offset` | Part of the 2021 credit per child that the first phaseout does not reduce | dollars per child | 2021 | 2000 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.low_income_phaseout_rate` | Share of AGI over the first threshold by which the 2021 increase falls | rate | 2021 | 0.05 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.enhanced_cap.single` | Largest reduction of the 2021 increase in the first phaseout | dollars | 2021 | 6250 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.enhanced_cap.married_joint` | Largest reduction of the 2021 increase in the first phaseout | dollars | 2021 | 12500 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.enhanced_cap.married_separate` | Largest reduction of the 2021 increase in the first phaseout | dollars | 2021 | 6250 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.enhanced_cap.head_of_household` | Largest reduction of the 2021 increase in the first phaseout | dollars | 2021 | 4375 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.low_income_phaseout_threshold.single` | AGI above which the 2021 increase falls | dollars | 2021 | 75000 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.low_income_phaseout_threshold.married_joint` | AGI above which the 2021 increase falls | dollars | 2021 | 150000 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.low_income_phaseout_threshold.married_separate` | AGI above which the 2021 increase falls | dollars | 2021 | 75000 | American Rescue Plan Act of 2021 |
| `child_tax_credit.enhanced.low_income_phaseout_threshold.head_of_household` | AGI above which the 2021 increase falls | dollars | 2021 | 112500 | American Rescue Plan Act of 2021 |
| `recovery_rebate.phaseout_end.single` | AGI at which the 2021 payment reaches zero | dollars | 2021 | 80000 | IRC sections 6428 and 6428B |
| `recovery_rebate.phaseout_end.married_joint` | AGI at which the 2021 payment reaches zero | dollars | 2021 | 160000 | IRC sections 6428 and 6428B |
| `recovery_rebate.phaseout_end.head_of_household` | AGI at which the 2021 payment reaches zero | dollars | 2021 | 120000 | IRC sections 6428 and 6428B |
| `recovery_rebate.phaseout_end.married_separate` | AGI at which the 2021 payment reaches zero | dollars | 2021 | 80000 | IRC sections 6428 and 6428B |
| `recovery_rebate.payment.per_adult` | 2021 payment per adult and per dependent | dollars per person | 2021 | 1400 | IRC sections 6428 and 6428B |
| `recovery_rebate.payment.per_dependent` | 2021 payment per adult and per dependent | dollars per person | 2021 | 1400 | IRC sections 6428 and 6428B |

## `national/dependent_ages`

Age limits that turn the child ages age1-age3 into the numbers of children who qualify. They have no effect on rows without child ages.

Source: NBER TAXSIM

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `child_care_age` | Age below which a child counts for the child care credit | years of age | 1960-2026 | 13 |  |
| `eitc_age` | Age below which a child counts for the earned income credit | years of age | 1960-2026 | 19 |  |
| `child_tax_credit_age` | Age below which a child counts for the child tax credit | years of age | 1960-2026 | 17 |  |
| `young_child_age` | Age below which a child counts as a young child | years of age | 1960-2026 | 6 |  |

## `national/eitc`

Federal earned income credit schedule by number of qualifying children.

Source: IRC section 32 and Revenue Procedures; checked against PolicyEngine-US

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `phase_in_rate.no_children` | Earned income credit as a share of earned income while it phases in | rate | 1987-2026 | 0.0765 |  |
| `phase_in_rate.one_child` | Earned income credit as a share of earned income while it phases in | rate | 1987-2026 | 0.34 |  |
| `phase_in_rate.two_children` | Earned income credit as a share of earned income while it phases in | rate | 1987-2026 | 0.4 |  |
| `phase_in_rate.three_or_more_children` | Earned income credit as a share of earned income while it phases in | rate | 1987-2026 | 0.45 |  |
| `max_credit.no_children` | Largest earned income credit | dollars | 1987-2026 | 664 |  |
| `max_credit.one_child` | Largest earned income credit | dollars | 1987-2026 | 4427 |  |
| `max_credit.two_children` | Largest earned income credit | dollars | 1987-2026 | 7316 |  |
| `max_credit.three_or_more_children` | Largest earned income credit | dollars | 1987-2026 | 8231 |  |
| `phaseout_rate.no_children` | Share of income over the start by which the earned income credit falls | rate | 1987-2026 | 0.0765 |  |
| `phaseout_rate.one_child` | Share of income over the start by which the earned income credit falls | rate | 1987-2026 | 0.1598 |  |
| `phaseout_rate.two_children` | Share of income over the start by which the earned income credit falls | rate | 1987-2026 | 0.2106 |  |
| `phaseout_rate.three_or_more_children` | Share of income over the start by which the earned income credit falls | rate | 1987-2026 | 0.2106 |  |
| `phaseout_start.single.no_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 10860 |  |
| `phaseout_start.single.one_child` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 23890 |  |
| `phaseout_start.single.two_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 23890 |  |
| `phaseout_start.single.three_or_more_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 23890 |  |
| `phaseout_start.married_joint.no_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 18140 |  |
| `phaseout_start.married_joint.one_child` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 31160 |  |
| `phaseout_start.married_joint.two_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 31160 |  |
| `phaseout_start.married_joint.three_or_more_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 31160 |  |
| `phaseout_start.head_of_household.no_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 10860 |  |
| `phaseout_start.head_of_household.one_child` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 23890 |  |
| `phaseout_start.head_of_household.two_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 23890 |  |
| `phaseout_start.head_of_household.three_or_more_children` | Earned income or AGI (the greater) above which the credit falls. Separate returns that may claim the credit use the single amounts. | dollars | 1987-2026 | 23890 |  |

## `national/eitc_misc`

Federal earned income credit rules other than the schedule.

Source: IRC section 32 and Revenue Procedures; checked against PolicyEngine-US

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `childless_aged_age` | Age above which a filer without qualifying children does not get the earned income credit | years of age | 1994-2020, 2022-2026 | 65 |  |
| `childless_minimum_age` | Youngest age at which a filer without qualifying children gets the earned income credit | years of age | 1994-2026 | 25 |  |
| `dylim` | Investment income above which there is no earned income credit | dollars | 1996-2026 | 12200 | Rev. Proc. 2024-40 |
| `loss_addback_share` | Share of business losses added back to the income that phases out the credit in 1996-2001 | share | 1996-2026 | 0.0 | Pub. 596 for 1996; IRC 32(c)(5)(B)(iv) as amended in 1997 |

## `national/income_tax`

Federal regular income tax, 1987 on.

Source: Internal Revenue Code, IRS Revenue Procedures and Form 1040 instructions; checked against PolicyEngine-US

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `exemption_surtax_rate` | 1988-1996 surtax that recaptured personal exemptions | rate | 1988-1996 | 0.05 |  |
| `exemption_surtax_cap_share` | Largest exemption surtax as a share of personal exemptions | share | 1988-1996 | 0.28 |  |
| `bubble_surtax_rate` | Rate of the 1988-1990 surtax recapturing the 15% bracket | rate | 1988-1990 | 0.05 |  |
| `elderly_credit.rate` | Rate of the credit for the elderly | rate | 1987-2026 | 0.15 |  |
| `elderly_credit.agi_share` | Share of AGI over the threshold that reduces the base of the credit for the elderly | share | 1987-2026 | 0.5 |  |
| `elderly_credit.base.one_aged` | Base amount of the credit for the elderly | dollars | 1987-2026 | 5000 |  |
| `elderly_credit.base.two_aged` | Base amount of the credit for the elderly | dollars | 1987-2026 | 7500 |  |
| `elderly_credit.agi_threshold.one_aged` | AGI above which the credit for the elderly falls | dollars | 1987-2026 | 7500 |  |
| `elderly_credit.agi_threshold.two_aged` | AGI above which the credit for the elderly falls | dollars | 1987-2026 | 10000 |  |
| `brackets.single` | Income tax rate schedule by filing status, as [start of bracket, rate] rows. Married filing separately uses the joint schedule with every threshold halved. | [dollars, rate] rows | 1987-2026 | [[0, 0.1], [12400, 0.12], [50400, 0.22], [105700, 0.24], [20... | Rev. Proc. 2024-40 |
| `brackets.married_joint` | Income tax rate schedule by filing status, as [start of bracket, rate] rows. Married filing separately uses the joint schedule with every threshold halved. | [dollars, rate] rows | 1987-2026 | [[0, 0.1], [24800, 0.12], [100800, 0.22], [211400, 0.24], [4... | Rev. Proc. 2024-40 |
| `brackets.married_separate` | Income tax rate schedule by filing status, as [start of bracket, rate] rows. Married filing separately uses the joint schedule with every threshold halved. | [dollars, rate] rows | 1987-2026 | [[0, 0.1], [12400, 0.12], [50400, 0.22], [105700, 0.24], [20... | Rev. Proc. 2024-40 |
| `brackets.head_of_household` | Income tax rate schedule by filing status, as [start of bracket, rate] rows. Married filing separately uses the joint schedule with every threshold halved. | [dollars, rate] rows | 1987-2026 | [[0, 0.1], [17700, 0.12], [67450, 0.22], [105700, 0.24], [20... | Rev. Proc. 2024-40 |
| `standard_deduction.single` | Basic standard deduction. Married filing separately gets half the joint amount. | dollars | 1987-2026 | 16100 | P.L. 119-21 (OBBBA) |
| `standard_deduction.married_joint` | Basic standard deduction. Married filing separately gets half the joint amount. | dollars | 1987-2026 | 32200 | P.L. 119-21 (OBBBA) |
| `standard_deduction.head_of_household` | Basic standard deduction. Married filing separately gets half the joint amount. | dollars | 1987-2026 | 24150 | P.L. 119-21 (OBBBA) |
| `aged_standard_deduction.single` | Additional standard deduction per taxpayer 65 or older. Married filing separately uses the joint amount. | dollars per person | 1987-2026 | 2050 |  |
| `aged_standard_deduction.married_joint` | Additional standard deduction per taxpayer 65 or older. Married filing separately uses the joint amount. | dollars per person | 1987-2026 | 1650 |  |
| `aged_standard_deduction.head_of_household` | Additional standard deduction per taxpayer 65 or older. Married filing separately uses the joint amount. | dollars per person | 1987-2026 | 2050 |  |
| `aged_standard_deduction.married_separate` | Additional standard deduction per taxpayer 65 or older. Married filing separately uses the joint amount. | dollars per person | 1987-2026 | 1650 |  |
| `dependent_standard_deduction.minimum` | Smallest standard deduction of a filer claimed as a dependent | dollars | 1987-2026 | 1350 |  |
| `dependent_standard_deduction.earned_income_addition` | Amount added to earned income in a dependent filer's standard deduction | dollars | 1987-2026 | 450 |  |
| `bubble_surtax_threshold.single` | Taxable income above which the 1988-1990 surtax recaptured the benefit of the 15% bracket | dollars | 1988-1990 | 47076.65 |  |
| `bubble_surtax_threshold.married_joint` | Taxable income above which the 1988-1990 surtax recaptured the benefit of the 15% bracket | dollars | 1988-1990 | 78442.9 |  |
| `bubble_surtax_threshold.married_separate` | Taxable income above which the 1988-1990 surtax recaptured the benefit of the 15% bracket | dollars | 1988-1990 | 39221.45 |  |
| `bubble_surtax_threshold.head_of_household` | Taxable income above which the 1988-1990 surtax recaptured the benefit of the 15% bracket | dollars | 1988-1990 | 67260.15 |  |
| `bubble_surtax_cap.single` | Largest 1988-1990 surtax recapturing the 15% bracket | dollars | 1988-1990 | 2531.6655 |  |
| `bubble_surtax_cap.married_joint` | Largest 1988-1990 surtax recapturing the 15% bracket | dollars | 1988-1990 | 4219.4425 |  |
| `bubble_surtax_cap.married_separate` | Largest 1988-1990 surtax recapturing the 15% bracket | dollars | 1988-1990 | 4219.4425 |  |
| `bubble_surtax_cap.head_of_household` | Largest 1988-1990 surtax recapturing the 15% bracket | dollars | 1988-1990 | 3389.737 |  |
| `standard_deduction_real_property_tax_cap` | Most real property tax a non-itemizer may add to the standard deduction (twice this on a joint return) | dollars per taxpayer | 2008-2009 | 500 |  |
| `unemployment_exclusion.per_return` | Unemployment compensation excluded per return | dollars | 2009 | 2400 |  |
| `qbi_deduction_rate` | Qualified business income deduction as a share of business income | rate | 2018-2026 | 0.2 |  |
| `qbi_phase_in_start.unmarried` | Taxable income at which professional-service income starts to lose the qualified business income deduction | dollars | 2018-2026 | 201775 |  |
| `qbi_phase_in_start.married_joint` | Taxable income at which professional-service income starts to lose the qualified business income deduction | dollars | 2018-2026 | 403500 |  |
| `qbi_phase_in_end.unmarried` | Taxable income at which professional-service income has lost the whole qualified business income deduction | dollars | 2018-2026 | 276775 |  |
| `qbi_phase_in_end.married_joint` | Taxable income at which professional-service income has lost the whole qualified business income deduction | dollars | 2018-2026 | 553500 |  |
| `qbi_phase_in_start.married_separate` | Taxable income at which professional-service income starts to lose the qualified business income deduction | dollars | 2019 | 160725 |  |
| `qbi_phase_in_end.married_separate` | Taxable income at which professional-service income has lost the whole qualified business income deduction | dollars | 2019 | 210725 |  |
| `unemployment_exclusion.per_spouse` | Unemployment compensation excluded per spouse | dollars per person | 2020 | 10200 |  |
| `unemployment_exclusion.agi_limit` | AGI (before unemployment compensation) at which the exclusion is lost | dollars | 2020 | 150000 |  |
| `excess_business_loss.threshold` | Largest net business loss allowed (twice this on a joint return) | dollars | 2021-2026 | 256000 | Rev. Proc. 2025-32 sec. 4.31 |
| `senior_deduction.amount` | Senior deduction per taxpayer 65 or older | dollars per person | 2025-2026 | 6000 | P.L. 119-21 sec. 70103 |
| `senior_deduction.phaseout_rate` | Share of AGI over the threshold by which each person's senior deduction falls | rate | 2025-2026 | 0.06 | P.L. 119-21 sec. 70103 |
| `senior_deduction.phaseout_threshold.joint` | AGI above which the senior deduction falls | dollars | 2025-2026 | 150000 | P.L. 119-21 sec. 70103 |
| `senior_deduction.phaseout_threshold.other` | AGI above which the senior deduction falls | dollars | 2025-2026 | 75000 | P.L. 119-21 sec. 70103 |

## `national/itemized`

Federal itemized deductions for state and local taxes, mortgage interest and cash charitable gifts.

Source: IRC sections 63, 68, 164 and 170 and Schedule A instructions; checked against PolicyEngine-US

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `cash_charity_agi_limit_share` | Cash charitable gifts deductible as a share of AGI (a very large number where there was no limit) | share | 1987-2026 | 0.5 |  |
| `pease_limitation_threshold.single` | AGI above which itemized deductions were reduced (the Pease limitation) | dollars | 1991-2009, 2013-2017 | 261500 |  |
| `pease_limitation_threshold.married_joint` | AGI above which itemized deductions were reduced (the Pease limitation) | dollars | 1991-2009, 2013-2017 | 313800 |  |
| `pease_limitation_threshold.married_separate` | AGI above which itemized deductions were reduced (the Pease limitation) | dollars | 1991-2009, 2013-2017 | 156900 |  |
| `pease_limitation_threshold.head_of_household` | AGI above which itemized deductions were reduced (the Pease limitation) | dollars | 1991-2009, 2013-2017 | 287650 |  |
| `pease_reduction_rate` | Share of AGI over the threshold by which itemized deductions were reduced | rate | 1991-2009, 2013-2017 | 0.03 |  |
| `pease_cap_rate` | Largest reduction as a share of itemized deductions | share | 1991-2009, 2013-2017 | 0.8 |  |
| `limitation_phasedown_share` | Share of the itemized deduction and personal exemption phaseouts in force while they were being repealed | share | 1991-2009, 2013-2017 | 1.0 |  |
| `salt_cap` | Largest state and local tax (SALT) deduction per return (halved for married filing separately) | dollars | 2018-2026 | 40400 | P.L. 119-21 sec. 70120 |
| `nonitemizer_charity_deduction` | Largest cash charity deduction for those who do not itemize, 2020 per return and 2021 per taxpayer | dollars | 2020-2021 | 300 |  |
| `salt_phaseout.rate` | Share of AGI over the threshold by which the SALT cap falls | rate | 2025-2026 | 0.3 | P.L. 119-21 sec. 70120 |
| `salt_phaseout.threshold` | AGI above which the SALT cap falls (halved for married filing separately) | dollars | 2025-2026 | 505000 | P.L. 119-21 sec. 70120 |
| `salt_phaseout.floor` | Lowest SALT cap at high AGI (halved for married filing separately) | dollars | 2025-2026 | 10000 | P.L. 119-21 sec. 70120 |

## `national/law60`

Federal income tax, 1960-1976.

Source: NBER TAXSIM (law60)

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `brackets.single` | Income tax rate schedule by filing status, as [start of bracket, rate] rows | [dollars, rate] rows | 1960-1976 | [[0, 0.14], [500, 0.15], [1000, 0.16], [1500, 0.17], [2000, ... |  |
| `brackets.married_joint` | Income tax rate schedule by filing status, as [start of bracket, rate] rows | [dollars, rate] rows | 1960-1976 | [[0, 0.14], [1000, 0.15], [2000, 0.16], [3000, 0.17], [4000,... |  |
| `brackets.head_of_household` | Income tax rate schedule by filing status, as [start of bracket, rate] rows | [dollars, rate] rows | 1960-1976 | [[0, 0.14], [1000, 0.16], [2000, 0.18], [4000, 0.19], [6000,... |  |
| `dividend_exclusion.single` | Dividends excluded from income | dollars | 1960-1976 | 100 |  |
| `dividend_exclusion.married_joint` | Dividends excluded from income | dollars | 1960-1976 | 200 |  |
| `dividend_exclusion.married_separate` | Dividends excluded from income | dollars | 1960-1976 | 100 |  |
| `dividend_exclusion.head_of_household` | Dividends excluded from income | dollars | 1960-1976 | 100 |  |
| `capital_gains_exclusion_rate` | Share of net long-term gains excluded from income | share | 1960-1976 | 0.5 |  |
| `net_capital_loss_limit` | Largest net capital loss deducted against other income | dollars | 1960-1976 | 1000 |  |
| `net_capital_loss_limit_married_separate` | Largest net capital loss deducted by a married person filing separately | dollars | 1960-1976 | 500 |  |
| `personal_exemption_amount` | Exemption per taxpayer and dependent | dollars per person | 1960-1976 | 750 |  |
| `standard_deduction_pct` | Standard deduction as a share of AGI | rate | 1960-1976 | 0.16 |  |
| `standard_deduction_ceiling_other` | Largest standard deduction except on joint returns that have their own | dollars | 1960-1976 | 2400 |  |
| `excess_itemized_preference.agi_floor_share` | Share of AGI above which itemized deductions are a preference | share | 1971-1976 | 0.6 |  |
| `excess_itemized_preference.cap_share` | Largest itemized deduction preference as a share of AGI | share | 1971-1976 | 0.4 |  |
| `preference_exemption` | Preferences that do not reduce income eligible for the maximum tax | dollars | 1971-1976 | 30000 |  |
| `addmin_rate` | Add-on minimum tax rate on preferences | rate | 1960-1976 | 0.15 |  |
| `addmin_offset_flat` | Preferences exempt from the add-on minimum tax (halved for married filing separately) | dollars | 1960-1975 | 30000 |  |
| `standard_deduction_per_exemption_base` | Fixed part of the 1964-1970 minimum standard deduction | dollars | 1964-1970 | 200 |  |
| `standard_deduction_per_exemption_amount` | 1964-1970 minimum standard deduction per exemption | dollars per exemption | 1964-1970 | 100 |  |
| `surtax_multiplier` | 1968-1970 surtax; tax before credits is multiplied by this | factor | 1968-1970 | 1.025 |  |
| `low_income_allowance.base` | Low income allowance before reductions | dollars | 1970 | 900 |  |
| `low_income_allowance.per_exemption` | Reduction of the allowance per exemption | dollars per exemption | 1970 | 100 |  |
| `low_income_allowance.income_base` | Fixed part of the AGI above which the allowance falls | dollars | 1970 | 1100 |  |
| `low_income_allowance.income_per_exemption` | AGI above which the allowance falls | dollars per exemption | 1970 | 625 |  |
| `low_income_allowance.phaseout_rate` | Share of AGI over the threshold by which the allowance falls | rate | 1970 | 0.5 |  |
| `alt_capital_gains_threshold` | Long-term gains above which the alternative capital gains tax applies (halved for married filing separately) | dollars | 1970-1975 | 50000 |  |
| `alt_capital_gains_cap_rate` | Largest rate on gains over the threshold (a very large number where there was no cap) | rate | 1970-1975 | 1000000000.0 |  |
| `alt_capital_gains_flat_component` | Alternative tax on gains up to the threshold | dollars | 1970-1975 | 12500 |  |
| `standard_deduction_floor_other` | Smallest standard deduction except on joint returns that have their own | dollars | 1971-1976 | 1700 |  |
| `standard_deduction_ceiling_joint` | Largest standard deduction on a joint return | dollars | 1975-1976 | 2800 |  |
| `standard_deduction_floor_joint` | Smallest standard deduction on a joint return | dollars | 1975-1976 | 2100 |  |
| `max_tax_earned_income_floor.single` | Personal-service taxable income above which the maximum tax applied | dollars | 1971-1976 | 38000 |  |
| `max_tax_earned_income_floor.married_joint` | Personal-service taxable income above which the maximum tax applied | dollars | 1971-1976 | 52000 |  |
| `max_tax_earned_income_floor.married_separate` | Personal-service taxable income above which the maximum tax applied | dollars | 1971-1976 | 38000 |  |
| `max_tax_earned_income_floor.head_of_household` | Personal-service taxable income above which the maximum tax applied | dollars | 1971-1976 | 38000 |  |
| `max_tax_earned_income_accumulated.single` | Regular tax up to the floor of the maximum tax on personal-service income | dollars | 1971-1976 | 13290 |  |
| `max_tax_earned_income_accumulated.married_joint` | Regular tax up to the floor of the maximum tax on personal-service income | dollars | 1971-1976 | 18060 |  |
| `max_tax_earned_income_accumulated.married_separate` | Regular tax up to the floor of the maximum tax on personal-service income | dollars | 1971-1976 | 13290 |  |
| `max_tax_earned_income_accumulated.head_of_household` | Regular tax up to the floor of the maximum tax on personal-service income | dollars | 1971-1976 | 12240 |  |
| `max_tax_earned_income_etop_multiplier` | Maximum tax rate on personal-service income | rate | 1971-1976 | 0.5 |  |
| `personal_exemption_credit_amount` | 1975 credit per exemption | dollars per exemption | 1975 | 30 |  |
| `eitc_rate_in` | Earned income credit as a share of earned income while it phases in | rate | 1975-1976 | 0.1 |  |
| `eitc_max_credit` | Largest earned income credit | dollars | 1975-1976 | 400 |  |
| `eitc_phaseout_start` | Income above which the earned income credit falls | dollars | 1975-1976 | 4000 |  |
| `eitc_rate_out` | Share of income over the start by which the earned income credit falls | rate | 1975-1976 | 0.1 |  |
| `addmin_offset_pct_floor` | Smallest amount of preferences exempt from the add-on minimum tax from 1976 | dollars | 1976 | 10000 |  |
| `child_care_credit_expense_cap` | Largest care expense per child for up to two children | dollars per child | 1976 | 2000 |  |
| `child_care_credit_flat_rate` | Child care credit as a share of expenses | rate | 1976 | 0.2 |  |
| `general_tax_credit.per_exemption` | General tax credit per exemption | dollars | 1976 | 35 |  |
| `general_tax_credit.cap` | Largest general tax credit based on taxable income | dollars | 1976 | 180 |  |
| `general_tax_credit.rate` | General tax credit as a share of taxable income | rate | 1976 | 0.02 |  |

## `national/niit`

Net investment income tax.

Source: IRC section 1411 and Form 8960 instructions

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `rate` | Tax rate on the lesser of net investment income and AGI over the threshold | rate | 1987-2026 | 0.038 |  |
| `threshold.single` | AGI above which net investment income is taxed | dollars | 1987-2026 | 200000 |  |
| `threshold.head_of_household` | AGI above which net investment income is taxed | dollars | 1987-2026 | 200000 |  |
| `threshold.married_separate` | AGI above which net investment income is taxed | dollars | 1987-2026 | 125000 |  |
| `threshold.married_joint` | AGI above which net investment income is taxed | dollars | 1987-2026 | 250000 |  |
| `expense_cap` | Largest state and local tax deduction counted against investment income | dollars | 2018-2026 | 10000 |  |

## `national/payroll_tax`

Social Security (OASDI) and Medicare (HI) taxes on wages and self-employment income.

Source: IRC sections 1401, 3101 and 3111, SSA wage bases and Schedule SE instructions

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `oasdi_wage_base` | Largest earnings per person subject to Social Security tax | dollars per person | 1960-2026 | 184500 | SSA contribution and benefit base |
| `hi_wage_base` | Largest earnings per person subject to Medicare tax (a very large number from 1994) | dollars per person | 1960-2026 | 1000000000000000.0 |  |
| `oasdi_rate_combined` | Social Security tax rate on wages | rate | 1960-2026 | 0.124 |  |
| `hi_rate_combined` | Medicare tax rate on wages | rate | 1960-2026 | 0.029 |  |
| `additional_medicare_rate` | Additional Medicare tax rate on earnings over the threshold | rate | 1960-2026 | 0.009 |  |
| `additional_medicare_threshold.single` | Household earnings above which the additional Medicare tax applies | dollars | 1960-2026 | 200000 |  |
| `additional_medicare_threshold.head_of_household` | Household earnings above which the additional Medicare tax applies | dollars | 1960-2026 | 200000 |  |
| `additional_medicare_threshold.married_separate` | Household earnings above which the additional Medicare tax applies | dollars | 1960-2026 | 125000 |  |
| `additional_medicare_threshold.married_joint` | Household earnings above which the additional Medicare tax applies | dollars | 1960-2026 | 250000 |  |
| `se_net_earnings_factor` | Share of self-employment income subject to self-employment tax | share | 1960-2026 | 0.9235 |  |
| `se_oasdi_rate` | Social Security part of the self-employment tax rate | rate | 1960-2026 | 0.124 |  |
| `se_hi_rate` | Medicare part of the self-employment tax rate | rate | 1960-2026 | 0.029 |  |
| `own_share_self_employment` | Share of the tax on each self-employment item counted as the taxpayer's own | share | 1960-2026 | 1.0 |  |
| `employer_oasdi_rate_excess` | Employer's Social Security rate less the employee's in the 2011-2012 payroll tax holiday | rate | 2011-2012 | 0.02 |  |
| `se_deduction_holiday.threshold_share` | Self-employment tax as a share of the wage base up to which the first deduction rate applies | share | 2011-2012 | 0.133 |  |
| `se_deduction_holiday.low_rate` | Share of self-employment tax deducted up to the threshold | share | 2011-2012 | 0.5751 |  |
| `se_deduction_holiday.addon_rate` | Rate in the fixed amount added to half the self-employment tax above the threshold | rate | 2011-2012 | 0.0751 |  |

## `national/personal_exemption`

Federal personal and dependent exemptions, 1987 on.

Source: IRC section 151

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `amount` | Exemption per taxpayer and dependent (none from 2018) | dollars per person | 1987-2017 | 4050 |  |
| `exemption_surtax_threshold.single` | Taxable income above which the 1988-1996 exemption surtax applied | dollars | 1988-1996 | 120637.32 |  |
| `exemption_surtax_threshold.married_joint` | Taxable income above which the 1988-1996 exemption surtax applied | dollars | 1988-1996 | 201039.75 |  |
| `exemption_surtax_threshold.married_separate` | Taxable income above which the 1988-1996 exemption surtax applied | dollars | 1988-1996 | 152615.1 |  |
| `exemption_surtax_threshold.head_of_household` | Taxable income above which the 1988-1996 exemption surtax applied | dollars | 1988-1996 | 166745.13 |  |
| `high_income_phaseout_threshold.single` | AGI above which personal exemptions fall | dollars | 1991-2009, 2013-2017 | 261500 |  |
| `high_income_phaseout_threshold.married_joint` | AGI above which personal exemptions fall | dollars | 1991-2009, 2013-2017 | 313800 |  |
| `high_income_phaseout_threshold.married_separate` | AGI above which personal exemptions fall | dollars | 1991-2009, 2013-2017 | 156900 |  |
| `high_income_phaseout_threshold.head_of_household` | AGI above which personal exemptions fall | dollars | 1991-2009, 2013-2017 | 287650 |  |
| `phaseout_rate` | Share of exemptions lost per step of AGI over the threshold | rate | 1991-2009, 2013-2017 | 0.02 |  |
| `phaseout_bracket_size` | AGI step of the exemption phaseout (halved for married filing separately) | dollars | 1991-2009, 2013-2017 | 2500 |  |

## `national/pre1987`

Federal income tax, 1977-1986.

Source: NBER TAXSIM (law79)

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `elderly_credit.rate` | Rate of the credit for the elderly | rate | 1977-1986 | 0.15 | IRC section 22, P.L. 98-21 |
| `elderly_credit.agi_share` | Share of AGI over the threshold that reduces the base | share | 1977-1986 | 0.5 | IRC section 22, P.L. 98-21 |
| `elderly_credit.agi_threshold.one_aged` | AGI above which the credit falls | dollars | 1977-1986 | 7500 | IRC section 22, P.L. 98-21 |
| `elderly_credit.agi_threshold.two_aged` | AGI above which the credit falls | dollars | 1977-1986 | 10000 | IRC section 22, P.L. 98-21 |
| `excess_itemized_preference.agi_floor_share` | Share of AGI above which itemized deductions are a preference | share | 1977-1978, 1982 | 0.6 |  |
| `excess_itemized_preference.cap_share` | Largest itemized deduction preference as a share of AGI | share | 1977-1978 | 0.4 |  |
| `brackets.single` | Income tax rate schedule by filing status, as [start of bracket, rate] rows; from 1979 the first bracket starts at the zero bracket amount | [dollars, rate] rows | 1977-1986 | [[2484, 0.11], [3672, 0.12], [4752, 0.14], [7020, 0.15], [91... |  |
| `brackets.married_joint` | Income tax rate schedule by filing status, as [start of bracket, rate] rows; from 1979 the first bracket starts at the zero bracket amount | [dollars, rate] rows | 1977-1986 | [[3672, 0.11], [5940, 0.12], [8208, 0.14], [12852, 0.16], [1... |  |
| `brackets.married_separate` | Income tax rate schedule by filing status, as [start of bracket, rate] rows; from 1979 the first bracket starts at the zero bracket amount | [dollars, rate] rows | 1977-1986 | [[1836, 0.11], [2970, 0.12], [4104, 0.14], [6426, 0.16], [86... |  |
| `brackets.head_of_household` | Income tax rate schedule by filing status, as [start of bracket, rate] rows; from 1979 the first bracket starts at the zero bracket amount | [dollars, rate] rows | 1977-1986 | [[2484, 0.11], [4752, 0.12], [7020, 0.14], [9396, 0.17], [12... |  |
| `standard_deduction.single` | Zero bracket amount (the standard deduction of these years) | dollars | 1977-1986 | 2484 |  |
| `standard_deduction.head_of_household` | Zero bracket amount (the standard deduction of these years) | dollars | 1977-1986 | 2484 |  |
| `standard_deduction.married_joint` | Zero bracket amount (the standard deduction of these years) | dollars | 1977-1986 | 3672 |  |
| `standard_deduction.married_separate` | Zero bracket amount (the standard deduction of these years) | dollars | 1977-1986 | 1836 |  |
| `personal_exemption_amount` | Exemption per taxpayer, dependent and taxpayer 65 or older | dollars per person | 1977-1986 | 1080 |  |
| `dividend_exclusion.single` | Dividends excluded from income (in 1981 interest and dividends together) | dollars | 1977-1986 | 100 |  |
| `dividend_exclusion.head_of_household` | Dividends excluded from income (in 1981 interest and dividends together) | dollars | 1977-1986 | 100 |  |
| `dividend_exclusion.married_separate` | Dividends excluded from income (in 1981 interest and dividends together) | dollars | 1977-1986 | 100 |  |
| `dividend_exclusion.married_joint` | Dividends excluded from income (in 1981 interest and dividends together) | dollars | 1977-1986 | 200 |  |
| `elderly_credit.base.one_aged` | Base amount with one or two people 65 or older | dollars | 1977-1986 | 5000 | IRC section 22, P.L. 98-21 |
| `elderly_credit.base.two_aged` | Base amount with one or two people 65 or older | dollars | 1977-1986 | 7500 | IRC section 22, P.L. 98-21 |
| `capital_gains_exclusion_rate` | Share of net long-term gains excluded from income | share | 1977-1986 | 0.6 |  |
| `net_capital_loss_limit` | Largest net capital loss deducted against other income (halved for married filing separately) | dollars | 1977-1986 | 3000 |  |
| `long_term_loss_share` | Share of long-term losses that is deductible | share | 1977-1986 | 0.5 |  |
| `alternative_capital_gains.threshold` | Gains taxed at the lower alternative rate (halved for married filing separately) | dollars | 1977-1978 | 50000 |  |
| `alternative_capital_gains.subd_rate` | Alternative rate on gains up to the threshold | rate | 1977-1978 | 0.25 |  |
| `alternative_capital_gains.capded_rate` | Alternative rate on the excluded gain | rate | 1977-1978 | 0.5 |  |
| `max_tax_earned_income_floor.single` | Personal-service taxable income above which the 50% maximum tax applied | dollars | 1977-1981 | 41500 |  |
| `max_tax_earned_income_floor.married_joint` | Personal-service taxable income above which the 50% maximum tax applied | dollars | 1977-1981 | 60000 |  |
| `max_tax_earned_income_floor.married_separate` | Personal-service taxable income above which the 50% maximum tax applied | dollars | 1977-1981 | 28300 |  |
| `max_tax_earned_income_floor.head_of_household` | Personal-service taxable income above which the 50% maximum tax applied | dollars | 1977-1981 | 44700 |  |
| `max_tax_earned_income_accumulated.single` | Regular tax up to the floor of the maximum tax on personal-service income | dollars | 1977-1981 | 13392 |  |
| `max_tax_earned_income_accumulated.married_joint` | Regular tax up to the floor of the maximum tax on personal-service income | dollars | 1977-1981 | 19678 |  |
| `max_tax_earned_income_accumulated.married_separate` | Regular tax up to the floor of the maximum tax on personal-service income | dollars | 1977-1981 | 9839 |  |
| `max_tax_earned_income_accumulated.head_of_household` | Regular tax up to the floor of the maximum tax on personal-service income | dollars | 1977-1981 | 13961 |  |
| `child_care_credit_expense_cap` | Largest care expense per child for up to two children | dollars per child | 1977-1986 | 2400 |  |
| `child_care_credit_rate` | Child care credit as a share of expenses | rate | 1977-1981 | 0.2 |  |
| `general_tax_credit.per_exemption` | General tax credit per exemption | dollars | 1977-1978 | 35 |  |
| `general_tax_credit.maximum` | Largest general tax credit based on taxable income | dollars | 1977-1978 | 180 |  |
| `general_tax_credit.taxable_income_rate` | General tax credit as a share of taxable income | rate | 1977-1978 | 0.02 |  |
| `eitc_rate_in` | Earned income credit as a share of earned income while it phases in | rate | 1977-1986 | 0.11 |  |
| `eitc_max_credit` | Largest earned income credit | dollars | 1977-1986 | 550 |  |
| `eitc_phaseout_start` | Income above which the earned income credit falls | dollars | 1977-1986 | 6500 |  |
| `eitc_rate_out` | Share of income over the start by which the earned income credit falls | rate | 1977-1986 | 0.1222 |  |
| `unemployment_exclusion_threshold.single` | Income above which half the excess makes unemployment compensation taxable | dollars | 1979-1986 | 12000 |  |
| `unemployment_exclusion_threshold.married_joint` | Income above which half the excess makes unemployment compensation taxable | dollars | 1979-1986 | 18000 |  |
| `unemployment_exclusion_threshold.married_separate` | Income above which half the excess makes unemployment compensation taxable | dollars | 1979-1986 | 0 |  |
| `unemployment_exclusion_threshold.head_of_household` | Income above which half the excess makes unemployment compensation taxable | dollars | 1979-1986 | 12000 |  |
| `minimum_tax_tier1_threshold` | Income at which the first minimum tax rate starts (halved for married filing separately) | dollars | 1979-1982 | 20000 |  |
| `minimum_tax_tier2_threshold` | Income at which the second minimum tax rate starts | dollars | 1979-1982 | 60000 |  |
| `minimum_tax_tier3_threshold` | Income at which the third minimum tax rate starts | dollars | 1979-1981 | 100000 |  |
| `minimum_tax_tier1_rate` | First minimum tax rate | rate | 1979-1982 | 0.1 |  |
| `minimum_tax_tier2_rate` | Second minimum tax rate | rate | 1979-1982 | 0.1 |  |
| `minimum_tax_tier3_rate` | Third minimum tax rate | rate | 1979-1981 | 0.05 |  |
| `rate_reduction_credit_multiplier` | 1981 rate reduction credit; regular tax is multiplied by this | factor | 1981 | 0.9875 |  |
| `alternative_capital_gains.excluded_share` | Share of long-term gains taken out of ordinary income in the 1981 alternative tax | share | 1981 | 0.4 |  |
| `alternative_capital_gains.rate` | 1981 alternative rate on long-term gains | rate | 1981 | 0.2 |  |
| `two_earner_deduction_rate` | Two-earner deduction as a share of the lower earner's wages | rate | 1982-1986 | 0.1 |  |
| `two_earner_deduction_cap` | Largest two-earner deduction | dollars | 1982-1986 | 3000 |  |
| `minimum_tax_excess_itemized_share` | Share of the excess itemized preference netted out of the 1982 marginal rate | share | 1982 | 0.6 |  |
| `child_care_credit_rate.max_rate` | Child care credit rate at low AGI | rate | 1982-1986 | 0.3 |  |
| `child_care_credit_rate.min_rate` | Lowest child care credit rate | rate | 1982-1986 | 0.2 |  |
| `child_care_credit_rate.agi_floor` | AGI above which the child care credit rate falls | dollars | 1982-1986 | 8000 |  |
| `child_care_credit_rate.agi_step` | AGI that lowers the child care credit rate by one point | dollars | 1982-1986 | 200000 |  |
| `minimum_tax_flat_rate` | Alternative minimum tax rate from 1983 | rate | 1983-1986 | 0.2 |  |
| `minimum_tax_offset_single_hoh` | Alternative minimum tax exemption of single and head of household filers | dollars | 1983-1986 | 30000 |  |
| `minimum_tax_offset_joint_sep` | Alternative minimum tax exemption of joint filers (halved for married filing separately) | dollars | 1983-1986 | 40000 |  |

## `national/sales_tax_deduction`

Federal deduction for state general sales tax, used in place of state income tax when larger.

Source: NBER TAXSIM (saletx), from the IRS optional sales tax tables

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `coefficients.1` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [1.2280000448226929, 0.4514000117778778, 0.23319999873638153... |  |
| `coefficients.2` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.0, 0.0, 0.0] |  |
| `coefficients.3` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.3569999933242798, 0.6173999905586243, 0.1504999995231628... |  |
| `coefficients.4` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.36800000071525574, 0.5690000057220459, 0.1591999977827072... |  |
| `coefficients.5` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.0560000017285347, 0.5968000292778015, 0.1347000002861023] |  |
| `coefficients.6` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.0820000022649765, 0.5180000066757202, 0.1578000038862228... |  |
| `coefficients.7` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.17800000309944153, 0.5814999938011169, 0.1395999938249588... |  |
| `coefficients.8` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.0, 0.0, 0.0] |  |
| `coefficients.9` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.6259999871253967, 0.6194000244140625, 0.1180000007152557... |  |
| `coefficients.10` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.004000000189989805, 0.5907999873161316, 0.13920000195503... |  |
| `coefficients.11` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.026000000536441803, 0.5390999913215637, 0.152300000190734... |  |
| `coefficients.12` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.16099999845027924, 0.5638999938964844, 0.2237000018358230... |  |
| `coefficients.13` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [1.5549999475479126, 0.46070000529289246, 0.2313999980688095... |  |
| `coefficients.14` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.8569999933242798, 0.5041999816894531, 0.1647000014781952] |  |
| `coefficients.15` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.9279999732971191, 0.5113999843597412, 0.15889999270439148... |  |
| `coefficients.16` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.0010000000474974513, 0.5932000279426575, 0.1600999981164... |  |
| `coefficients.17` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [1.2059999704360962, 0.5031999945640564, 0.22699999809265137... |  |
| `coefficients.18` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.5339999794960022, 0.5317999720573425, 0.15770000219345093... |  |
| `coefficients.19` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.4099999964237213, 0.5921000242233276, 0.1277000010013580... |  |
| `coefficients.20` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.6389999985694885, 0.6065999865531921, 0.1246000006794929... |  |
| `coefficients.21` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.10899999737739563, 0.5870000123977661, 0.153899997472763... |  |
| `coefficients.22` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.41499999165534973, 0.5278000235557556, 0.1243000030517578... |  |
| `coefficients.23` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.5339999794960022, 0.5278000235557556, 0.1468999981880188] |  |
| `coefficients.24` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.17100000381469727, 0.6067000031471252, 0.117399998009204... |  |
| `coefficients.25` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [1.3029999732971191, 0.5097000002861023, 0.2070000022649765] |  |
| `coefficients.26` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.2199999988079071, 0.5317999720573425, 0.1891999989748001] |  |
| `coefficients.27` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.0, 0.0, 0.0] |  |
| `coefficients.28` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.11800000071525574, 0.5956000089645386, 0.150199994444847... |  |
| `coefficients.29` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.8389999866485596, 0.511900007724762, 0.14390000700950623] |  |
| `coefficients.30` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.0, 0.0, 0.0] |  |
| `coefficients.31` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.023000000044703484, 0.5967000126838684, 0.10939999669790... |  |
| `coefficients.32` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.7570000290870667, 0.6488999724388123, 0.1632999926805496... |  |
| `coefficients.33` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.5419999957084656, 0.5938000082969666, 0.1097000017762184... |  |
| `coefficients.34` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.4230000078678131, 0.5367000102996826, 0.186599999666214] |  |
| `coefficients.35` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.4020000100135803, 0.5217000246047974, 0.16680000722408295... |  |
| `coefficients.36` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.019999999552965164, 0.5821999907493591, 0.128900006413459... |  |
| `coefficients.37` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.7059999704360962, 0.5164999961853027, 0.20550000667572021... |  |
| `coefficients.38` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.0, 0.0, 0.0] |  |
| `coefficients.39` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.12999999523162842, 0.5817999839782715, 0.123300001025199... |  |
| `coefficients.40` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.8050000071525574, 0.5115000009536743, 0.12620000541210175... |  |
| `coefficients.41` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.020999999716877937, 0.5860000252723694, 0.143299996852874... |  |
| `coefficients.42` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.6660000085830688, 0.5171999931335449, 0.21220000088214874... |  |
| `coefficients.43` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.9729999899864197, 0.5320000052452087, 0.19040000438690186... |  |
| `coefficients.44` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.11599999666213989, 0.5843999981880188, 0.1605000048875808... |  |
| `coefficients.45` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.46000000834465027, 0.5400999784469604, 0.1838999986648559... |  |
| `coefficients.46` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.35499998927116394, 0.5116000175476074, 0.0939999967813491... |  |
| `coefficients.47` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.5920000076293945, 0.4959999918937683, 0.18129999935626984... |  |
| `coefficients.48` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.09600000083446503, 0.5895000100135803, 0.1458999961614608... |  |
| `coefficients.49` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.05700000002980232, 0.5888000130653381, 0.164900004863739] |  |
| `coefficients.50` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [0.003000000026077032, 0.5770999789237976, 0.145099997520446... |  |
| `coefficients.51` | Coefficients [a, b, c] by TAXSIM state code; the deduction is exp(a + b ln(AGI) + c ln(family size)) | coefficients | 2004-2026 | [-0.36800000071525574, 0.5874000191688538, 0.130099996924400... |  |

## `national/social_security`

Taxation of Social Security benefits, from 1984.

Source: IRC section 86

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `first_tier_rate` | Largest share of benefits taxed in the first tier | share | 1984-2026 | 0.5 |  |
| `base_amount.single` | Provisional income (other income plus half of benefits) above which benefits are taxed | dollars | 1984-2026 | 25000 |  |
| `base_amount.head_of_household` | Provisional income (other income plus half of benefits) above which benefits are taxed | dollars | 1984-2026 | 25000 |  |
| `base_amount.married_joint` | Provisional income (other income plus half of benefits) above which benefits are taxed | dollars | 1984-2026 | 32000 |  |
| `base_amount.married_separate` | Provisional income (other income plus half of benefits) above which benefits are taxed | dollars | 1984-2026 | 0 |  |
| `first_tier_width.single` | Provisional income over the base amount at which the second tier starts | dollars | 1987-2026 | 9000 |  |
| `first_tier_width.head_of_household` | Provisional income over the base amount at which the second tier starts | dollars | 1987-2026 | 9000 |  |
| `first_tier_width.married_joint` | Provisional income over the base amount at which the second tier starts | dollars | 1987-2026 | 12000 |  |
| `first_tier_width.married_separate` | Provisional income over the base amount at which the second tier starts | dollars | 1987-2026 | 0 |  |
| `second_tier_rate` | Largest share of benefits taxed in the second tier (from 1994) | share | 1994-2026 | 0.85 |  |

## `national/state_adjustments`

Values shared by several state calculators.

Source: NBER TAXSIM

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `household_income_dividend_adjustment` | Fixed amount TAXSIM adds to dividends in household income | dollars | 1977-2026 | 0.001 |  |
| `household_income_record_adjustment` | Fixed amount TAXSIM adds to household income on every record after the first | dollars | 1977-2026 | 1 |  |
| `itemized_phaseout_inflation` | Inflation factor on state itemized deduction phaseout thresholds | factor | 1991-2017 | 1.046 |  |

## `national/state_cpi_extrapolation`

TAXSIM's price index.

Source: NBER TAXSIM (xndxa)

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `xndxa` | Price index by year, used to carry the sales tax deduction and projected state law across years | index | 2004-2026 | 3.10173 |  |

## `national/state_socsec`

Payroll tax as the states that deduct it count it.

Source: NBER TAXSIM (socsec)

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `rate_above_ceiling` | Medicare tax rate on wages above the ceiling | rate | 1977-2026 | 0.0145 |  |
| `rate` | Payroll tax rate up to the wage ceiling | rate | 1977-2026 | 0.0765 |  |
| `wage_ceiling` | Wages up to which the full payroll tax rate applies | dollars | 1977-2026 | 171300 |  |
