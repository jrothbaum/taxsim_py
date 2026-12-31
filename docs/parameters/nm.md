# NM parameters

See [Changing the law](index.md) for how to use these names.

## `states/nm`

New Mexico personal income tax.

Source: 1977-2021 NBER TAXSIM (`nmtax`); 2022 on, NMSA Chapter 7 Article 2, PIT-1 instructions and PolicyEngine-US `gov.states.nm.tax.income`. Blindness and the medical care expense deduction have no TAXSIM input.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `low_income_exemption_phaseout_rate.single` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 0.15 |  |
| `low_income_exemption_phaseout_rate.married_joint` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 0.1 |  |
| `low_income_exemption_phaseout_rate.head_of_household` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 0.1 |  |
| `low_income_exemption_phaseout_rate.married_separate` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 0.2 |  |
| `child_care_expense_share` | Child day care credit from 1981: a share of expenses up to a cap per child and in total, less the federal credit, below the income limit. |  | 1981-2026 | 0.4 |  |
| `child_care_cap_per_child` | Child day care credit from 1981: a share of expenses up to a cap per child and in total, less the federal credit, below the income limit. |  | 1981-2026 | 480 |  |
| `child_care_max_children` | Child day care credit from 1981: a share of expenses up to a cap per child and in total, less the federal credit, below the income limit. |  | 1981-2026 | 4 |  |
| `child_care_credit_cap` | Child day care credit from 1981: a share of expenses up to a cap per child and in total, less the federal credit, below the income limit. |  | 1981-2026 | 1200 |  |
| `property_rebate_income_limit` | Property tax rebate for taxpayers 65 or older with modified AGI up to the limit: property tax (rent at the share) over an amount by income, up to a maximum (halved on separate returns). |  | 1977-2026 | 16000 |  |
| `property_rebate_rent_share` | Property tax rebate for taxpayers 65 or older with modified AGI up to the limit: property tax (rent at the share) over an amount by income, up to a maximum (halved on separate returns). |  | 1977-2026 | 0.06 |  |
| `property_rebate_max` | Property tax rebate for taxpayers 65 or older with modified AGI up to the limit: property tax (rent at the share) over an amount by income, up to a maximum (halved on separate returns). |  | 1977-2026 | 250 |  |
| `property_rebate_threshold` | Property tax rebate for taxpayers 65 or older with modified AGI up to the limit: property tax (rent at the share) over an amount by income, up to a maximum (halved on separate returns). |  | 1977-2026 | [[1000, 20], [2000, 25], [3000, 30], [4000, 35], [5000, 40],... |  |
| `brackets_percent.single` | Through 1986: schedules of [start of bracket, rate in percent], rates times `rate_factor` rounded to 0.1 point (bracket 14 at `bracket_14_rate_percent` from 1983); `separate` for married filing separately, `married` for joint and head of household. |  | 1977-1986 | [[0, 0.8], [1000, 0.8], [2000, 0.9], [3000, 1.1], [4000, 1.3... |  |
| `brackets_percent.separate` | Through 1986: schedules of [start of bracket, rate in percent], rates times `rate_factor` rounded to 0.1 point (bracket 14 at `bracket_14_rate_percent` from 1983); `separate` for married filing separately, `married` for joint and head of household. |  | 1977-1986 | [[0, 0.8], [1000, 1.0], [2000, 1.4], [3000, 1.8], [4000, 2.2... |  |
| `brackets_percent.married` | Through 1986: schedules of [start of bracket, rate in percent], rates times `rate_factor` rounded to 0.1 point (bracket 14 at `bracket_14_rate_percent` from 1983); `separate` for married filing separately, `married` for joint and head of household. |  | 1977-1986 | [[0, 0.8], [2000, 1.0], [4000, 1.4], [6000, 1.8], [8000, 2.2... |  |
| `rate_factor` | Through 1986: schedules of [start of bracket, rate in percent], rates times `rate_factor` rounded to 0.1 point (bracket 14 at `bracket_14_rate_percent` from 1983); `separate` for married filing separately, `married` for joint and head of household. |  | 1977-1986 | 0.867 |  |
| `capital_gains_deduction_share` | Net capital gain deduction: the larger of the floor and this share, up to the gain, halved on separate returns. 2025 (HB 252): the business-sale share cannot be identified, so only the floor applies. |  | 1977-2026 | 0.0 |  |
| `capital_gains_deduction_floor` | Capital gains up to this amount are deducted in full | dollars | 1977-2026 | 2500 |  |
| `exemption_per_person` | Exemption per federal exemption; in 1984-1985 and from 1991 the federal exemption amount. |  | 1977-1983, 1986-1990 | 2050 |  |
| `dependent_deduction` | From 2019 joint and head-of-household filers deduct this per dependent after the first. |  | 1977-2026 | 4000 |  |
| `low_income_rebate` | Low-income comprehensive tax rebate through 2021: rows of [income, rebate for 1..6 persons], interpolated (taxpayers 65 or older count twice from 1985). |  | 1977-2021 | [[1001, 195, 260, 325, 390, 455, 520], [1501, 220, 315, 405,... |  |
| `food_credit` | Food and medical credits per person (through 1985; food 1986-1989 with a rebate). |  | 1977-1989 | 52.5 |  |
| `medical_credit` | Food and medical credits per person (through 1985; food 1986-1989 with a rebate). |  | 1977-1985 | 7.5 |  |
| `eitc_match_rate` | Earned income credit: a share of the federal credit. |  | 1977-2026 | 0.25 |  |
| `aged_deduction` | Deduction for taxpayers 65 or older: a flat amount each 1981-1984; from 1985 by AGI ([AGI, amount] interpolated, by filing class) per taxpayer 65 or older (from 1987 at most one per taxpayer). |  | 1981-1984 | 6000 |  |
| `child_care_income_limit` | Child day care credit from 1981: a share of expenses up to a cap per child and in total, less the federal credit, below the income limit. |  | 1981-2026 | 30160 |  |
| `bracket_14_rate_percent` | Through 1986: schedules of [start of bracket, rate in percent], rates times `rate_factor` rounded to 0.1 point (bracket 14 at `bracket_14_rate_percent` from 1983); `separate` for married filing separately, `married` for joint and head of household. |  | 1983-1986 | 5.6 |  |
| `aged_deduction.single` | Deduction for taxpayers 65 or older: a flat amount each 1981-1984; from 1985 by AGI ([AGI, amount] interpolated, by filing class) per taxpayer 65 or older (from 1987 at most one per taxpayer). |  | 1985-2026 | [[18000, 8000], [19500, 7000], [21000, 6000], [22500, 5000],... |  |
| `aged_deduction.married_separate` | Deduction for taxpayers 65 or older: a flat amount each 1981-1984; from 1985 by AGI ([AGI, amount] interpolated, by filing class) per taxpayer 65 or older (from 1987 at most one per taxpayer). |  | 1985-2026 | [[15000, 8000], [16500, 7000], [18000, 6000], [19500, 5000],... |  |
| `aged_deduction.married` | Deduction for taxpayers 65 or older: a flat amount each 1981-1984; from 1985 by AGI ([AGI, amount] interpolated, by filing class) per taxpayer 65 or older (from 1987 at most one per taxpayer). |  | 1985-2026 | [[30000, 8000], [33000, 7000], [36000, 6000], [39000, 5000],... |  |
| `standard_deduction.single` | 1986-1990 New Mexico's own standard deduction; otherwise the federal one. |  | 1986-1990 | 3250 |  |
| `standard_deduction.married_joint` | 1986-1990 New Mexico's own standard deduction; otherwise the federal one. |  | 1986-1990 | 5450 |  |
| `standard_deduction.married_separate` | 1986-1990 New Mexico's own standard deduction; otherwise the federal one. |  | 1986-1990 | 2725 |  |
| `standard_deduction.head_of_household` | 1986-1990 New Mexico's own standard deduction; otherwise the federal one. |  | 1986-1990 | 4750 |  |
| `brackets.single` | From 1987: [start of bracket, rate]. Through 2005 single, head of household and married (joint; separate returns half at twice their income, except 1995 with its own schedule); from 2006 single and married (everyone else). |  | 1987-2026 | [[0, 0.015], [5500, 0.032], [16500, 0.043], [33500, 0.047], ... |  |
| `brackets.head_of_household` | From 1987: [start of bracket, rate]. Through 2005 single, head of household and married (joint; separate returns half at twice their income, except 1995 with its own schedule); from 2006 single and married (everyone else). |  | 1987-2005 | [[0, 0.017], [7000, 0.032], [14000, 0.047], [20000, 0.057]] |  |
| `brackets.married` | From 1987: [start of bracket, rate]. Through 2005 single, head of household and married (joint; separate returns half at twice their income, except 1995 with its own schedule); from 2006 single and married (everyone else). |  | 1987-2026 | [[0, 0.015], [8000, 0.032], [25000, 0.043], [50000, 0.047], ... |  |
| `food_credit_by_income.single` | 1990: food credit per person by household income (married halves income on separate returns). |  | 1990 | [[6000, 52.5], [9000, 38], [10500, 14], [1e+20, 0]] |  |
| `food_credit_by_income.married` | 1990: food credit per person by household income (married halves income on separate returns). |  | 1990 | [[9000, 52.5], [14000, 38], [16000, 14], [1e+20, 0]] |  |
| `brackets.married_separate` | From 1987: [start of bracket, rate]. Through 2005 single, head of household and married (joint; separate returns half at twice their income, except 1995 with its own schedule); from 2006 single and married (everyone else). |  | 1995 | [[0, 0.022], [3000, 0.023], [4000, 0.032], [8000, 0.047], [1... |  |
| `low_income_exemption_amount` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 2500 |  |
| `low_income_exemption_income_limit.single` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 36667 |  |
| `low_income_exemption_income_limit.other` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 55000 |  |
| `low_income_exemption_phaseout_start.single` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 20000 |  |
| `low_income_exemption_phaseout_start.married_joint` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 30000 |  |
| `low_income_exemption_phaseout_start.head_of_household` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 30000 |  |
| `low_income_exemption_phaseout_start.married_separate` | From 2006: an extra exemption per person for low and middle incomes, phased out above the start. |  | 2006-2026 | 15000 |  |
| `social_security_exemption_agi_limit.single` | From 2022 taxable Social Security is exempt when federal AGI is below these limits (NM Form PIT-ADJ; TAXSIM uses the same amounts). |  | 2022-2026 | 100000.0 |  |
| `social_security_exemption_agi_limit.married_joint` | From 2022 taxable Social Security is exempt when federal AGI is below these limits (NM Form PIT-ADJ; TAXSIM uses the same amounts). |  | 2022-2026 | 150000.0 |  |
| `social_security_exemption_agi_limit.head_of_household` | From 2022 taxable Social Security is exempt when federal AGI is below these limits (NM Form PIT-ADJ; TAXSIM uses the same amounts). |  | 2022-2026 | 150000.0 |  |
| `social_security_exemption_agi_limit.married_separate` | From 2022 taxable Social Security is exempt when federal AGI is below these limits (NM Form PIT-ADJ; TAXSIM uses the same amounts). |  | 2022-2026 | 75000.0 |  |
| `low_income_rebate_steps` | From 2022: step schedules for 1..6 persons (one list each), [income, rebate] from the threshold up. |  | 2022-2026 | [[[0, 229], [1000, 258], [7500, 240], [8000, 217], [9000, 19... | PolicyEngine-US gov.states.nm.tax.income.rebates.low_income. |
| `child_tax_credit` | From 2023, child tax credit per child by federal AGI ([AGI above, amount]; the tier at a threshold belongs to the lower row), halved on separate returns. |  | 2023-2026 | [[-1e+18, 651], [25000, 434], [50000, 217], [75001, 108], [1... | PolicyEngine-US gov.states.nm.tax.income.credits.ctc. |
