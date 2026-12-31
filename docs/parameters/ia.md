# IA parameters

See [Changing the law](index.md) for how to use these names.

## `states/ia`

Iowa individual income tax.

Source: 1977-2021 NBER TAXSIM (`iatax`); 2022 on, Iowa Code Chapter 422, IA 1040 instructions and PolicyEngine-US `gov.states.ia.tax.income`. Not modeled (no TAXSIM input): blindness and casualty, medical, miscellaneous, investment-interest and charitable deductions. The minimum tax's preference income is property tax only.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `social_security_base.single` | Through 2013 Iowa taxes half of Social Security benefits above a base (none for married separate), less `social_security_phaseout_share` 2007-2013, in place of the federal amount. |  | 1977-2026 | 25000 |  |
| `social_security_base.joint` | Through 2013 Iowa taxes half of Social Security benefits above a base (none for married separate), less `social_security_phaseout_share` 2007-2013, in place of the federal amount. |  | 1977-2026 | 32000 |  |
| `social_security_base.married_separate` | Through 2013 Iowa taxes half of Social Security benefits above a base (none for married separate), less `social_security_phaseout_share` 2007-2013, in place of the federal amount. |  | 1977-2026 | 0 |  |
| `itemized_phaseout_rate` | Itemized deduction limitation 1991-2019: `itemized_phaseout_rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions. |  | 2018-2019 | 0.03 |  |
| `itemized_phaseout_cap_rate` | Itemized deduction limitation 1991-2019: `itemized_phaseout_rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions. |  | 2018-2019 | 0.8 |  |
| `amt_exclusion_base_by_status.single` | Alternative minimum tax exemption by filing status | dollars | 1985-2022 | 26000 |  |
| `amt_exclusion_base_by_status.married_joint` | Alternative minimum tax exemption by filing status | dollars | 1985-2022 | 35000 |  |
| `amt_exclusion_base_by_status.head_of_household` | Alternative minimum tax exemption by filing status | dollars | 1985-2022 | 26000 |  |
| `amt_exclusion_base_by_status.married_separate` | Alternative minimum tax exemption by filing status | dollars | 1985-2022 | 17500 |  |
| `amt_exclusion_phaseout_threshold_by_status.single` | Income above which the alternative minimum tax exemption is reduced | dollars | 1985-2022 | 112500 |  |
| `amt_exclusion_phaseout_threshold_by_status.married_joint` | Income above which the alternative minimum tax exemption is reduced | dollars | 1985-2022 | 150000 |  |
| `amt_exclusion_phaseout_threshold_by_status.head_of_household` | Income above which the alternative minimum tax exemption is reduced | dollars | 1985-2022 | 112500 |  |
| `amt_exclusion_phaseout_threshold_by_status.married_separate` | Income above which the alternative minimum tax exemption is reduced | dollars | 1985-2022 | 75000 |  |
| `amt_exclusion_phaseout_rate` | Rate at which the alternative minimum tax exemption is reduced | rate | 1985-2022 | 0.25 |  |
| `amt_aged_exempt_income.single` | Also, from 2022, the no-tax limits with a taxpayer 65 or older. |  | 1982-2026 | 24000 |  |
| `amt_aged_exempt_income.other` | Also, from 2022, the no-tax limits with a taxpayer 65 or older. |  | 1982-2020, 2022-2026 | 32000 |  |
| `eitc_eligibility_caps_year` | None when earned income or Iowa AGI exceeds the cap for the number of dependents. The caps apply in `eitc_eligibility_caps_year`, when Iowa did not adopt the 2009 federal changes; TAXSIM applies them 1990-2021. |  | 1990-2026 | 2010 |  |
| `combined_return_allowed` | Married couples may file separately on a combined return (each spouse taxed on their own share, when lower) through 2022; from 2023 the Iowa filing status follows the federal return (Iowa DOR, 2023 changes). |  | 1977-2026 | false |  |
| `brackets` | Rate schedules, [start of bracket, rate], applied to taxable income divided by `bracket_inflation` (the tax multiplied back). Joint returns may instead file combined, each spouse on their own share. |  | 1977-2022 | [[0, 0.0033], [1000, 0.0067], [2000, 0.0225], [4000, 0.0414]... |  |
| `bracket_inflation` | Rate schedules, [start of bracket, rate], applied to taxable income divided by `bracket_inflation` (the tax multiplied back). Joint returns may instead file combined, each spouse on their own share. |  | 1977-2022 | 1.743 |  |
| `no_tax_income_limit.single` | AGI at or below which no tax is owed (`single`; `other` for the rest), also the alternate tax exemption. |  | 1977-2026 | 9000 |  |
| `no_tax_income_limit.other` | AGI at or below which no tax is owed (`single`; `other` for the rest), also the alternate tax exemption. |  | 1977-2026 | 13500 |  |
| `federal_tax_deduction` | Federal income tax is deductible through 2022. |  | 1977-2026 | false |  |
| `standard_deduction_pct` | Standard deduction: a share of AGI up to the cap (single and separate returns; joint and head of household). From 2023 the federal standard deduction. |  | 1977-2026 | 1.0 |  |
| `standard_deduction_cap.single` | Standard deduction: a share of AGI up to the cap (single and separate returns; joint and head of household). From 2023 the federal standard deduction. |  | 1977-2026 | 2210 |  |
| `standard_deduction_cap.joint_or_hoh` | Standard deduction: a share of AGI up to the cap (single and separate returns; joint and head of household). From 2023 the federal standard deduction. |  | 1977-2026 | 5450 |  |
| `conforms_to_federal_standard_deduction` | Standard deduction: a share of AGI up to the cap (single and separate returns; joint and head of household). From 2023 the federal standard deduction. |  | 1977-2026 | true |  |
| `itemized_limitation_threshold` | Itemized deduction limitation 1991-2019: `itemized_phaseout_rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions. |  | 1977-2012 | 100000 |  |
| `itemized_limitation_index` | Itemized deduction limitation 1991-2019: `itemized_phaseout_rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions. |  | 1977-2019 | 1.0 |  |
| `personal_exemption_credit` | Personal exemption credit per exemption; through 1994 each taxpayer (and taxpayer 65 or older) gets `personal_credit_taxpayer_addition` more. |  | 1977-2026 | 40 |  |
| `personal_credit_taxpayer_addition` | Personal exemption credit per exemption; through 1994 each taxpayer (and taxpayer 65 or older) gets `personal_credit_taxpayer_addition` more. |  | 1977-1994 | 5 |  |
| `child_care_credit_federal_share` | Child care credit: 1982-1985 a share of expenses; otherwise a share of the federal credit before its liability limit, a single share or by AGI, [AGI, share] interpolated (1990-1992 on federal AGI, then Iowa AGI). |  | 1977-1981, 1986-2026 | [[10000, 0.75], [20000, 0.65], [25000, 0.55], [35000, 0.5], ... |  |
| `eitc_rate` | Earned income credit from 1990: a share of the federal credit below the Iowa AGI cap. |  | 1990-2026 | 0.15 |  |
| `eitc_agi_cap` | Earned income credit from 1990: a share of the federal credit below the Iowa AGI cap. |  | 1990-2026 | 100000000 |  |
| `dividend_interest_exclusion_per_taxpayer` | 1981: interest and dividends excluded up to this amount per taxpayer, in place of the federal exclusion. |  | 1981 | 100 |  |
| `amt_share_of_federal` | 1982-1984: a share of federal AMT. |  | 1982-1984 | 0.7 |  |
| `child_care_credit_expense_rate` | Child care credit: 1982-1985 a share of expenses; otherwise a share of the federal credit before its liability limit, a single share or by AGI, [AGI, share] interpolated (1990-1992 on federal AGI, then Iowa AGI). |  | 1982-1985 | 0.1 |  |
| `amt_rate` | Alternative minimum tax rate | rate | 1985-2022 | 0.064 |  |
| `alternate_tax_rate` | Alternate tax for non-single returns from 1987: this rate on AGI (from 1998 plus excluded pensions and Social Security) above `no_tax_income_limit` (from 2007 `alternate_tax_aged_floor` with a taxpayer 65 or older), when lower. |  | 1987-2026 | 0.043 | for 2022 on: PolicyEngine-US gov.states.ia.tax.income.alternate_tax. |
| `eitc_eligibility_caps.none` | None when earned income or Iowa AGI exceeds the cap for the number of dependents. The caps apply in `eitc_eligibility_caps_year`, when Iowa did not adopt the 2009 federal changes; TAXSIM applies them 1990-2021. |  | 2010 | 13460 |  |
| `eitc_eligibility_caps.one` | None when earned income or Iowa AGI exceeds the cap for the number of dependents. The caps apply in `eitc_eligibility_caps_year`, when Iowa did not adopt the 2009 federal changes; TAXSIM applies them 1990-2021. |  | 2010 | 35535 |  |
| `eitc_eligibility_caps.two_or_more` | None when earned income or Iowa AGI exceeds the cap for the number of dependents. The caps apply in `eitc_eligibility_caps_year`, when Iowa did not adopt the 2009 federal changes; TAXSIM applies them 1990-2021. |  | 2010 | 40363 |  |
| `pension_exclusion` | From 1995: pension exclusion per taxpayer when a taxpayer is 55 or older. |  | 1995-2021 | 6000 |  |
| `alternate_tax_aged_floor` | Alternate tax for non-single returns from 1987: this rate on AGI (from 1998 plus excluded pensions and Social Security) above `no_tax_income_limit` (from 2007 `alternate_tax_aged_floor` with a taxpayer 65 or older), when lower. |  | 2007-2026 | 32000 | for 2022 on: PolicyEngine-US gov.states.ia.tax.income.alternate_tax. |
| `social_security_phaseout_share` | Through 2013 Iowa taxes half of Social Security benefits above a base (none for married separate), less `social_security_phaseout_share` 2007-2013, in place of the federal amount. |  | 2007-2013 | 0.89 |  |
| `unemployment_addback_per_taxpayer` | 2009: unemployment compensation excluded federally, up to this amount per taxpayer, is taxable. |  | 2009 | 2400 |  |
| `eitc_joint_worksheet.share` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 0.07 |  |
| `eitc_joint_worksheet.phaseout_start.none` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 10590 |  |
| `eitc_joint_worksheet.phaseout_start.one_or_two` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 19540 |  |
| `eitc_joint_worksheet.phaseout_start.more` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 16420 |  |
| `eitc_joint_worksheet.maximum.none` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 457 |  |
| `eitc_joint_worksheet.maximum.one` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 3043 |  |
| `eitc_joint_worksheet.maximum.more` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 5028 |  |
| `eitc_joint_worksheet.phaseout_rate.none` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 0.0765 |  |
| `eitc_joint_worksheet.phaseout_rate.one` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 0.1598 |  |
| `eitc_joint_worksheet.phaseout_rate.more` | 2009 joint returns: `share` of the credit figured under the federal schedule without the 2009 changes. |  | 2009 | 0.2106 |  |
| `eitc_joint_eligibility_caps.none` | 2010 joint returns use these caps instead (the federal pre-2009 limits plus the joint increase). TAXSIM applies each to one more child than intended. |  | 2010 | 16590 |  |
| `eitc_joint_eligibility_caps.one` | 2010 joint returns use these caps instead (the federal pre-2009 limits plus the joint increase). TAXSIM applies each to one more child than intended. |  | 2010 | 38665 |  |
| `eitc_joint_eligibility_caps.two_or_more` | 2010 joint returns use these caps instead (the federal pre-2009 limits plus the joint increase). TAXSIM applies each to one more child than intended. |  | 2010 | 43493 |  |
| `itemized_limitation_threshold.single` | Itemized deduction limitation 1991-2019: `itemized_phaseout_rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions. |  | 2013-2019 | 250000 |  |
| `itemized_limitation_threshold.married_joint` | Itemized deduction limitation 1991-2019: `itemized_phaseout_rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions. |  | 2013-2019 | 300000 |  |
| `itemized_limitation_threshold.head_of_household` | Itemized deduction limitation 1991-2019: `itemized_phaseout_rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions. |  | 2013-2019 | 275000 |  |
| `itemized_limitation_threshold.married_separate` | Itemized deduction limitation 1991-2019: `itemized_phaseout_rate` of AGI above the threshold (times `itemized_limitation_index`; before 2013 halved on separate returns), at most `itemized_phaseout_cap_rate` of itemized deductions. |  | 2013-2019 | 150000 |  |
| `qbi_deduction_share` | Share of the federal QBI deduction allowed, from 2019. |  | 2019-2026 | 0.75 |  |
| `retirement_exclusion.minimum_age` | From 2022, replacing it: retirement income excluded from `minimum_age`, up to the cap per taxpayer (unlimited from 2023). |  | 2022-2026 | 55 | PolicyEngine-US gov.states.ia.tax.income.pension_exclusion. |
| `retirement_exclusion.cap_per_taxpayer` | From 2022, replacing it: retirement income excluded from `minimum_age`, up to the cap per taxpayer (unlimited from 2023). |  | 2022-2026 | 1000000000000.0 | PolicyEngine-US gov.states.ia.tax.income.pension_exclusion. |
| `brackets_by_status.other` | From 2023 the main tax uses these schedules by filing status (not inflated); `other` covers every non-joint status. 2025: a flat 3.8% (S.F. 2442). |  | 2023-2026 | [[0, 0.038]] | PolicyEngine-US gov.states.ia.tax.income.rates.by_filing_status. |
| `brackets_by_status.joint` | From 2023 the main tax uses these schedules by filing status (not inflated); `other` covers every non-joint status. 2025: a flat 3.8% (S.F. 2442). |  | 2023-2026 | [[0, 0.038]] | PolicyEngine-US gov.states.ia.tax.income.rates.by_filing_status. |
