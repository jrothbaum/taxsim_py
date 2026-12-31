# IN parameters

See [Changing the law](index.md) for how to use these names.

## `states/in`

Indiana individual income tax.

Source: 1977-2021 NBER TAXSIM (`intax`); 2022 on, IC 6-3 and PolicyEngine-US `gov.states.in.tax.income`. Blindness and the solar/wind credit carryover have no TAXSIM input.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `ui_exclusion_threshold.single` | Indiana's unemployment compensation exclusion: half of income above the threshold is taxable (capped by what was excluded federally). |  | 1977-2026 | 12000 |  |
| `ui_exclusion_threshold.married_joint` | Indiana's unemployment compensation exclusion: half of income above the threshold is taxable (capped by what was excluded federally). |  | 1977-2026 | 18000 |  |
| `elderly_credit_agi_limit` | Credit for taxpayers 65 or older with federal AGI under the limit: through 1980 a flat amount when household income is under its limit; from 1981 by federal AGI, [AGI, amount] interpolated (steps from 2022), plus `elderly_credit_second_aged` on joint returns with two aged. |  | 1977-2026 | 10000 |  |
| `eitc_schedule_rates.phase_in_rate` | 2011-2021: at most Indiana's own schedule, by EITC children (0, 1, 2+): `phase_in_rate` of earnings up to `max_credit`, less `phaseout_rate` of the higher of earnings and federal AGI above `phaseout_start`. |  | 2011-2021 | [0.006885, 0.0306, 0.036] |  |
| `eitc_schedule_rates.phaseout_rate` | 2011-2021: at most Indiana's own schedule, by EITC children (0, 1, 2+): `phase_in_rate` of earnings up to `max_credit`, less `phaseout_rate` of the higher of earnings and federal AGI above `phaseout_start`. |  | 2011-2021 | [0.006885, 0.014382, 0.018954] |  |
| `rate` | A flat rate on Indiana AGI less deductions and exemptions. |  | 1977-2026 | 0.0295 | for 2022 on: PolicyEngine-US gov.states.in.tax.income.agi_rate. |
| `exemption_per_taxpayer` | Per taxpayer and taxpayer 65 or older (and per federal exemption from 1980); through 1979 dependents get `exemption_per_dependent`. |  | 1977-2026 | 1000 |  |
| `exemption_per_dependent` | Per taxpayer and taxpayer 65 or older (and per federal exemption from 1980); through 1979 dependents get `exemption_per_dependent`. |  | 1977-1979 | 500 |  |
| `dependent_exemption_addition` | Additional exemption per dependent from 1997. |  | 1997-2026 | 1500 |  |
| `property_credit.share_table` | Through 1980, property tax credit for taxpayers 65 or older: a share of property tax plus `rent_share` of rent by household income, [income, share] interpolated, up to `cap`. |  | 1977-1980 | [[500, 0.75], [1000, 0.7], [1500, 0.5], [2000, 0.4], [2500, ... |  |
| `property_credit.rent_share` | Through 1980, property tax credit for taxpayers 65 or older: a share of property tax plus `rent_share` of rent by household income, [income, share] interpolated, up to `cap`. |  | 1977-1980 | 0.2 |  |
| `property_credit.cap` | Through 1980, property tax credit for taxpayers 65 or older: a share of property tax plus `rent_share` of rent by household income, [income, share] interpolated, up to `cap`. |  | 1977-1980 | 500 |  |
| `elderly_credit_flat.amount` | Credit for taxpayers 65 or older with federal AGI under the limit: through 1980 a flat amount when household income is under its limit; from 1981 by federal AGI, [AGI, amount] interpolated (steps from 2022), plus `elderly_credit_second_aged` on joint returns with two aged. |  | 1977-1980 | 25 |  |
| `elderly_credit_flat.household_income_limit` | Credit for taxpayers 65 or older with federal AGI under the limit: through 1980 a flat amount when household income is under its limit; from 1981 by federal AGI, [AGI, amount] interpolated (steps from 2022), plus `elderly_credit_second_aged` on joint returns with two aged. |  | 1977-1980 | 15000 |  |
| `tax_share` | 1979: the tax is this share of the computed tax. |  | 1979 | 0.85 |  |
| `renter_deduction_cap` | Renter's deduction from 1979: rent up to the cap (halved on separate returns). |  | 1979-2026 | 3000 |  |
| `exemption_income_addition.floor` | 1980-1984: plus income above `floor` up to `maximum` (joint returns: per spouse, on a third and two thirds of income). |  | 1980-1984 | 500 |  |
| `exemption_income_addition.maximum` | 1980-1984: plus income above `floor` up to `maximum` (joint returns: per spouse, on a third and two thirds of income). |  | 1980-1984 | 500 |  |
| `dividend_exclusion_per_taxpayer` | 1981: the federal interest and dividend exclusion is added back and this dividend exclusion per taxpayer allowed instead. |  | 1981 | 100 |  |
| `elderly_credit_table` | Credit for taxpayers 65 or older with federal AGI under the limit: through 1980 a flat amount when household income is under its limit; from 1981 by federal AGI, [AGI, amount] interpolated (steps from 2022), plus `elderly_credit_second_aged` on joint returns with two aged. |  | 1981-2026 | [[1000, 100], [3000, 50], [10000, 40], [1e+20, 0]] |  |
| `elderly_credit_second_aged` | Credit for taxpayers 65 or older with federal AGI under the limit: through 1980 a flat amount when household income is under its limit; from 1981 by federal AGI, [AGI, amount] interpolated (steps from 2022), plus `elderly_credit_second_aged` on joint returns with two aged. |  | 1981-2026 | 40 |  |
| `earned_income_deduction.income_limit` | 1997-1998 earned income deduction: with dependents, income below the limit and earnings above `earnings_share` of income, the limit less income. |  | 1997-1998 | 12000 |  |
| `earned_income_deduction.earnings_share` | 1997-1998 earned income deduction: with dependents, income below the limit and earnings above `earnings_share` of income, the limit less income. |  | 1997-1998 | 0.8 |  |
| `homeowner_property_tax_deduction_cap` | Homeowner's property tax deduction from 1999: property tax up to the cap (halved on separate returns). |  | 1999-2026 | 2500 |  |
| `aged_low_income_exemption.amount` | From 1999: additional exemption per taxpayer 65 or older when federal AGI is under the limit. |  | 1999-2026 | 500 |  |
| `aged_low_income_exemption.agi_limit` | From 1999: additional exemption per taxpayer 65 or older when federal AGI is under the limit. |  | 1999-2026 | 40000 |  |
| `eitc_own.rate` | 1999-2002 earned income credit, with dependents: `rate` of the amount by which federal total income falls short of `income_cap`, when earnings are at least `earnings_share` of it. |  | 1999-2002 | 0.034 |  |
| `eitc_own.income_cap` | 1999-2002 earned income credit, with dependents: `rate` of the amount by which federal total income falls short of `income_cap`, when earnings are at least `earnings_share` of it. |  | 1999-2002 | 12000 |  |
| `eitc_own.earnings_share` | 1999-2002 earned income credit, with dependents: `rate` of the amount by which federal total income falls short of `income_cap`, when earnings are at least `earnings_share` of it. |  | 1999-2002 | 0.8 |  |
| `eitc_federal_share` | From 2003: a share of the federal credit when it is at least `eitc_federal_floor` (no floor from 2022). |  | 2003-2026 | 0.1 | for 2022 on: PolicyEngine-US gov.states.in.tax.income.credits.earned_income.match_rate. |
| `eitc_federal_floor` | From 2003: a share of the federal credit when it is at least `eitc_federal_floor` (no floor from 2022). |  | 2003-2026 | 6.0 | for 2022 on: PolicyEngine-US gov.states.in.tax.income.credits.earned_income.match_rate. |
| `ui_addback_per_taxpayer` | 2009: the federal unemployment exclusion, up to this amount per taxpayer, is added back. |  | 2009 | 2400 |  |
| `eitc_schedule.max_credit` | 2011-2021: at most Indiana's own schedule, by EITC children (0, 1, 2+): `phase_in_rate` of earnings up to `max_credit`, less `phaseout_rate` of the higher of earnings and federal AGI above `phaseout_start`. |  | 2011-2021 | [49.0, 326.0, 538.0] |  |
| `eitc_schedule.phaseout_start` | 2011-2021: at most Indiana's own schedule, by EITC children (0, 1, 2+): `phase_in_rate` of earnings up to `max_credit`, less `phaseout_rate` of the higher of earnings and federal AGI above `phaseout_start`. |  | 2011-2021 | [8950.0, 19550.0, 19550.0] |  |
| `automatic_taxpayer_refund_credit` | 2012 automatic taxpayer refund credit per taxpayer, when tax is positive. |  | 2012 | 111 |  |
