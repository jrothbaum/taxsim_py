# MT parameters

See [Changing the law](index.md) for how to use these names.

## `states/mt`

Montana individual income tax.

Source: 1977-2021 NBER TAXSIM (`mttax`); 2022 on, MCA Title 15 Chapter 30, Form 2 instructions and PolicyEngine-US `gov.states.mt.tax.income`. Not modeled (no TAXSIM input): the 1981-1986 spouse annuity exclusion, investment credit recapture and energy credits.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `head_of_household_standard_deduction_taxpayers` | Taxpayers a head of household counts as for the standard deduction, through 2023 | people | 1977-2026 | 2 |  |
| `itemized_limit_status_multiplier.single` | share of the limit applied; none 2010-2012 (the 2011 Form 2 has no limitation; TAXSIM suspends it in 2010 only) |  | 2013-2017 | 1.0 |  |
| `itemized_limit_status_multiplier.married_joint` | share of the limit applied; none 2010-2012 (the 2011 Form 2 has no limitation; TAXSIM suspends it in 2010 only) |  | 2013-2017 | 1.2 |  |
| `itemized_limit_status_multiplier.married_separate` | share of the limit applied; none 2010-2012 (the 2011 Form 2 has no limitation; TAXSIM suspends it in 2010 only) |  | 2013-2017 | 0.6 |  |
| `itemized_limit_status_multiplier.head_of_household` | share of the limit applied; none 2010-2012 (the 2011 Form 2 has no limitation; TAXSIM suspends it in 2010 only) |  | 2013-2017 | 1.1 |  |
| `social_security_base.single` | Social Security (1984+): Montana taxes benefits on its own worksheet, with its subtractions counted against provisional income. |  | 1984-2026 | 25000 |  |
| `social_security_base.married` | Social Security (1984+): Montana taxes benefits on its own worksheet, with its subtractions counted against provisional income. |  | 1984-2026 | 32000 |  |
| `social_security_second_base.single` | Social Security (1984+): Montana taxes benefits on its own worksheet, with its subtractions counted against provisional income. |  | 1984-2026 | 9000 |  |
| `social_security_second_base.married` | Social Security (1984+): Montana taxes benefits on its own worksheet, with its subtractions counted against provisional income. |  | 1984-2026 | 12000 |  |
| `social_security_rate_1` | Social Security (1984+): Montana taxes benefits on its own worksheet, with its subtractions counted against provisional income. |  | 1984-2026 | 0.5 |  |
| `social_security_rate_2` | Social Security (1984+): Montana taxes benefits on its own worksheet, with its subtractions counted against provisional income. |  | 1984-2026 | 0.85 |  |
| `elderly_credit_rent_share` | Elderly homeowner/renter credit (1981+), for taxpayers 65 or older. Rent counts at this share (in 1981 the larger of property tax and rent share). |  | 1981-2026 | 0.15 |  |
| `elderly_credit_income_share` | 1981-1982: up to the maximum. From 1983: property tax less a share of household income over an exclusion, up to the maximum. |  | 1983-2026 | [[1999, 0.0], [2999, 0.006], [3999, 0.016], [4999, 0.024], [... |  |
| `elderly_credit_multiplier` | From 1999 a multiplier by household income; in 1981-1982 the same table is a share of income subtracted from property tax. |  | 1981-2026 | [[35000, 1.0], [37500, 0.4], [40000, 0.3], [42500, 0.2], [44... |  |
| `capital_gains_exclusion_rate` | Share of net capital gains excluded from income | share | 1977-2026 | 0.0 |  |
| `standard_deduction_pct` | Through 2023, the standard deduction as a share of AGI | share | 1977-2026 | 0.2 |  |
| `standard_deduction_cap` | Through 2023, the greatest standard deduction per taxpayer (a head of household counts as two) | dollars | 1977-2026 | 5540 |  |
| `standard_deduction_floor` | Through 2023, the least standard deduction per taxpayer (a head of household counts as two) | dollars | 1977-2026 | 2460 |  |
| `conforms_to_federal_standard_deduction` | From 2024 the federal standard deduction. |  | 1977-2026 | true |  |
| `federal_tax_deduction` | Federal income tax paid is deductible through 2023, capped per taxpayer from 2005; in 2008 reduced by the stimulus rebate first. |  | 1977-2026 | false |  |
| `child_care_expense_cap` | Child care expenses (itemized) through 2023: cap by number of dependents (1, 2, 3+), reduced by a share of AGI above a threshold. |  | 1977-2023 | [2400, 3600, 4800] |  |
| `child_care_phaseout_start` | Child care expenses (itemized) through 2023: cap by number of dependents (1, 2, 3+), reduced by a share of AGI above a threshold. |  | 1977-2023 | 18000 |  |
| `child_care_phaseout_rate` | Child care expenses (itemized) through 2023: cap by number of dependents (1, 2, 3+), reduced by a share of AGI above a threshold. |  | 1977-2023 | 0.5 |  |
| `exemption` | Exemption per taxpayer, taxpayer 65 or older and dependent, through 2023 | dollars | 1977-2026 | 0 |  |
| `brackets` | Through 2023: [start of bracket, rate], with starts times `bracket_inflation` (1977-1989). |  | 1977-2023 | [[0, 0.01], [3600, 0.02], [6300, 0.03], [9700, 0.04], [13000... | for 2022-2023: PolicyEngine-US gov.states.mt.tax.income.main. Married couples may instead be taxed as two returns (through 2023). |
| `bracket_inflation` | Through 2023: [start of bracket, rate], with starts times `bracket_inflation` (1977-1989). |  | 1977-2023 | 1.0 | for 2022-2023: PolicyEngine-US gov.states.mt.tax.income.main. Married couples may instead be taxed as two returns (through 2023). |
| `surtax` | Multiplier applied to the tax: 1.1 is a 10 percent surtax | multiplier | 1977-2026 | 1.0 | for 2022-2023: PolicyEngine-US gov.states.mt.tax.income.main. Married couples may instead be taxed as two returns (through 2023). |
| `capital_gains_credit_rate` | A credit of this share of net capital gains. |  | 1977-2026 | 0.02 |  |
| `eitc_match_rate` | State earned income credit as a share of the federal credit | share | 1977-2026 | 0.2 |  |
| `joint_split_other_income_share` | Married couples may be taxed as two separate returns: the higher earner takes their own wages plus this share of the couple's other income, and itemized deductions are split by `joint_split_itemized_share`. |  | 1977-2023 | 0.5 |  |
| `joint_split_itemized_share` | Married couples may be taxed as two separate returns: the higher earner takes their own wages plus this share of the couple's other income, and itemized deductions are split by `joint_split_itemized_share`. |  | 1977-2023 | 0.5 |  |
| `aged_interest_exclusion` | Interest exclusion per taxpayer 65 or older, 1981-2023. |  | 1981-2023 | 800 |  |
| `elderly_credit_max` | Greatest elderly homeowner and renter credit | dollars | 1981-2026 | 1150 |  |
| `elderly_credit_income_exclusion` | 1981-1982: up to the maximum. From 1983: property tax less a share of household income over an exclusion, up to the maximum. |  | 1983-2026 | 12600 |  |
| `itemized_limit_rate` | 1991-2017 high-income limit on itemized deductions: `itemized_limit_rate` of AGI above the threshold (times the inflation factor; before 2013 halved on separate returns), at most `itemized_limit_max_share`, times the fraction. |  | 1991-2017 | 0.03 |  |
| `itemized_limit_max_share` | 1991-2017 high-income limit on itemized deductions: `itemized_limit_rate` of AGI above the threshold (times the inflation factor; before 2013 halved on separate returns), at most `itemized_limit_max_share`, times the fraction. |  | 1991-2017 | 0.8 |  |
| `itemized_limit_fraction` | share of the limit applied; none 2010-2012 (the 2011 Form 2 has no limitation; TAXSIM suspends it in 2010 only) |  | 1991-2017 | 1.0 |  |
| `itemized_limit_threshold_base` | share of the limit applied; none 2010-2012 (the 2011 Form 2 has no limitation; TAXSIM suspends it in 2010 only) |  | 1991-2017 | 250000 |  |
| `itemized_limit_inflation` | share of the limit applied; none 2010-2012 (the 2011 Form 2 has no limitation; TAXSIM suspends it in 2010 only) |  | 1991-2017 | 1.046 |  |
| `retirement_exclusion_max` | Retirement income exclusion for taxpayers 65 or older (1991-2023): up to the maximum, per taxpayer 65 or older from 2010; reduced by twice federal AGI (per taxpayer 65 or older) over the income start. From 2010 the amounts are indexed. |  | 1991-2023 | 3600 |  |
| `retirement_exclusion_per_taxpayer` | Retirement income exclusion for taxpayers 65 or older (1991-2023): up to the maximum, per taxpayer 65 or older from 2010; reduced by twice federal AGI (per taxpayer 65 or older) over the income start. From 2010 the amounts are indexed. |  | 1991-2023 | 1800 |  |
| `retirement_exclusion_income_start` | Retirement income exclusion for taxpayers 65 or older (1991-2023): up to the maximum, per taxpayer 65 or older from 2010; reduced by twice federal AGI (per taxpayer 65 or older) over the income start. From 2010 the amounts are indexed. |  | 1991-2023 | 30000 |  |
| `retirement_exclusion_phaseout_rate` | Retirement income exclusion for taxpayers 65 or older (1991-2023): up to the maximum, per taxpayer 65 or older from 2010; reduced by twice federal AGI (per taxpayer 65 or older) over the income start. From 2010 the amounts are indexed. |  | 1991-2023 | 2 |  |
| `retirement_exclusion_inflation` | Retirement income exclusion for taxpayers 65 or older (1991-2023): up to the maximum, per taxpayer 65 or older from 2010; reduced by twice federal AGI (per taxpayer 65 or older) over the income start. From 2010 the amounts are indexed. |  | 1991-2023 | 1.405556 |  |
| `elderly_credit_income_limit` | 1998: no credit at household income of this amount or more. |  | 1998 | 35000 |  |
| `federal_tax_deduction_cap_per_taxpayer` | Federal income tax paid is deductible through 2023, capped per taxpayer from 2005; in 2008 reduced by the stimulus rebate first. |  | 2005-2026 | 5000 |  |
| `homeowner_credit` | 2007 homeowner credit. |  | 2007 | 140 |  |
| `federal_tax_rebate.per_taxpayer` | Federal income tax paid is deductible through 2023, capped per taxpayer from 2005; in 2008 reduced by the stimulus rebate first. |  | 2008 | 600 |  |
| `federal_tax_rebate.per_dependent` | Federal income tax paid is deductible through 2023, capped per taxpayer from 2005; in 2008 reduced by the stimulus rebate first. |  | 2008 | 300 |  |
| `two_rate_schedule.single.threshold` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 47500 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.single.rate_low` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.047 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.single.rate_high` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.0565 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.married_separate.threshold` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 47500 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.married_separate.rate_low` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.047 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.married_separate.rate_high` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.0565 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.head_of_household.threshold` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 71250 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.head_of_household.rate_low` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.047 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.head_of_household.rate_high` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.0565 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.married_joint.threshold` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 95000 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.married_joint.rate_low` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.047 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.married_joint.rate_high` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.0565 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.gains_rate_low` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.03 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `two_rate_schedule.gains_rate_high` | From 2024: two ordinary rates below and above `threshold`, and net long-term gains on their own two rates stacked above ordinary income. |  | 2024-2026 | 0.041 | PolicyEngine-US gov.states.mt.tax.income.main. |
| `old_age_subtraction` | From 2024, a subtraction for each taxpayer 65 or older replaces the retirement exclusion. |  | 2024-2026 | 5660 | PolicyEngine-US gov.states.mt.tax.income.subtractions.old_age. |
