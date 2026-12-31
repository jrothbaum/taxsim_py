# DE parameters

See [Changing the law](index.md) for how to use these names.

## `states/de`

Delaware individual income tax.

Source: 1977-2021 NBER TAXSIM (`detax`); 2022 on, Del. Code Title 30 Chapter 11, PIT-RES instructions and PolicyEngine-US `gov.states.de.tax.income`. The energy credit has no TAXSIM input.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `pension_exclusion_young_per_taxpayer` | Pension exclusion: with no taxpayer 65 or older, pensions up to `pension_exclusion_young_per_taxpayer` per taxpayer; otherwise pensions plus interest, dividends and gains (half of them with one aged taxpayer) up to `pension_exclusion_aged` per aged taxpayer. |  | 1977-1995 | 2000 |  |
| `brackets` | Rate schedules, [start of bracket, rate]. Joint returns pay the lesser of the joint tax and the tax on each earner's share. |  | 1977-2026 | [[0, 0.0], [2000, 0.022], [5000, 0.039], [10000, 0.048], [20... |  |
| `pension_exclusion_aged` | Pension exclusion: with no taxpayer 65 or older, pensions up to `pension_exclusion_young_per_taxpayer` per taxpayer; otherwise pensions plus interest, dividends and gains (half of them with one aged taxpayer) up to `pension_exclusion_aged` per aged taxpayer. |  | 1977-1995 | 3000 |  |
| `standard_deduction_percent.rate` | Through 1987: the lesser of `cap_per_taxpayer` (halved on separate returns) and `rate` of AGI. |  | 1977-1987 | 0.1 |  |
| `standard_deduction_percent.cap_per_taxpayer` | Through 1987: the lesser of `cap_per_taxpayer` (halved on separate returns) and `rate` of AGI. |  | 1977-1987 | 1000 |  |
| `personal_exemption` | Per federal exemption, through 1995. |  | 1977-1995 | 1250 |  |
| `federal_tax_exemption_per_taxpayer` | Through 1987 federal income tax up to this amount per taxpayer adds to exemptions. |  | 1977-1987 | 300 |  |
| `child_care_credit_federal_share` | Child and dependent care credit: a share of the federal credit, capped from 1999. |  | 1977-2026 | 0.5 |  |
| `aged_low_income_exclusion.exclusion` | From 1984: `exclusion` per taxpayer 65 or older when earned income is below `earned_limit` and AGI at most `agi_limit` per aged taxpayer. |  | 1984-1999 | 2000 |  |
| `aged_low_income_exclusion.earned_limit` | From 1984: `exclusion` per taxpayer 65 or older when earned income is below `earned_limit` and AGI at most `agi_limit` per aged taxpayer. |  | 1984-1999 | 2500 |  |
| `aged_low_income_exclusion.agi_limit` | From 1984: `exclusion` per taxpayer 65 or older when earned income is below `earned_limit` and AGI at most `agi_limit` per aged taxpayer. |  | 1984-1999 | 10000 |  |
| `aged_standard_deduction` | Additional standard deduction per taxpayer 65 or older. |  | 1987-2026 | 2500 |  |
| `itemized_deduction_multiplier` | 1987 itemized deductions are multiplied by this factor. |  | 1987 | 1.12 |  |
| `standard_deduction.single_or_hoh` | 1988-1999: a flat amount, `married` halved on separate returns. |  | 1988-1999 | 3250 |  |
| `standard_deduction.married` | 1988-1999: a flat amount, `married` halved on separate returns. |  | 1988-1999 | 4000 |  |
| `itemized_limitation.rate` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 1991-2017 | 0.03 |  |
| `itemized_limitation.cap_rate` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 1991-2017 | 0.8 |  |
| `itemized_limitation.reduction_share` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 1991-2017 | 1.0 |  |
| `itemized_limitation.threshold` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 1991-2012 | 100000 |  |
| `itemized_limitation_index` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 1991-2017 | 1.046 |  |
| `personal_exemption_credit` | From 1996: a credit per federal exemption and taxpayer 65 or older. |  | 1996-2026 | 110 |  |
| `child_care_credit_cap` | Child and dependent care credit: a share of the federal credit, capped from 1999. |  | 1999-2026 | 4000 |  |
| `standard_deduction_per_taxpayer` | From 2000: per taxpayer. |  | 2000-2026 | 3250 |  |
| `eitc_federal_share` | Earned income credit from 2006: a nonrefundable share of the federal credit; from 2021 a refundable share instead when that is larger than the remaining tax. |  | 2006-2026 | 0.2 |  |
| `itemized_limitation.threshold.single` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 2013-2017 | 250000 |  |
| `itemized_limitation.threshold.married_joint` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 2013-2017 | 300000 |  |
| `itemized_limitation.threshold.head_of_household` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 2013-2017 | 275000 |  |
| `itemized_limitation.threshold.married_separate` | Itemized deduction limitation, 1991-2017: `rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `cap_rate` of itemized deductions, times `reduction_share` (phased out 2006-2009, suspended 2010-2012). |  | 2013-2017 | 150000 |  |
| `state_tax_deduction_cap` | 2018: property, other and state taxes deductible up to this amount per return (halved on separate returns). |  | 2018 | 10000 |  |
| `eitc_refundable_share` | Earned income credit from 2006: a nonrefundable share of the federal credit; from 2021 a refundable share instead when that is larger than the remaining tax. |  | 2021-2026 | 0.045 |  |
