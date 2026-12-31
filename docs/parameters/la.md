# LA parameters

See [Changing the law](index.md) for how to use these names.

## `states/la`

Louisiana individual income tax.

Source: 1977-2021 NBER TAXSIM (`latax`); 2022 on, La. R.S. 47:290-300, IT-540 instructions and PolicyEngine-US `gov.states.la.tax.income`. Blindness has no TAXSIM input.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `exempt_income_tax.floor` | Federal income tax is deductible through 2021, less the federal tax attributable to exempt pensions and Social Security: `rate_low` of exempt income over `floor`, or `base_high` plus `rate_high` over `break`, up to federal tax times exempt income's share of federal AGI. |  | 1977-2026 | 15000 |  |
| `exempt_income_tax.rate_low` | Federal income tax is deductible through 2021, less the federal tax attributable to exempt pensions and Social Security: `rate_low` of exempt income over `floor`, or `base_high` plus `rate_high` over `break`, up to federal tax times exempt income's share of federal AGI. |  | 1977-2026 | 0.25 |  |
| `exempt_income_tax.break` | Federal income tax is deductible through 2021, less the federal tax attributable to exempt pensions and Social Security: `rate_low` of exempt income over `floor`, or `base_high` plus `rate_high` over `break`, up to federal tax times exempt income's share of federal AGI. |  | 1977-2026 | 50000 |  |
| `exempt_income_tax.base_high` | Federal income tax is deductible through 2021, less the federal tax attributable to exempt pensions and Social Security: `rate_low` of exempt income over `floor`, or `base_high` plus `rate_high` over `break`, up to federal tax times exempt income's share of federal AGI. |  | 1977-2026 | 8750 |  |
| `exempt_income_tax.rate_high` | Federal income tax is deductible through 2021, less the federal tax attributable to exempt pensions and Social Security: `rate_low` of exempt income over `floor`, or `base_high` plus `rate_high` over `break`, up to federal tax times exempt income's share of federal AGI. |  | 1977-2026 | 0.4 |  |
| `dependent_credit_rate` | Through 2021, tax is reduced by `dependent_credit_rate` of this amount per dependent and taxpayer 65 or older (heads of household: the rates below). |  | 1983-2021 | 0.02 |  |
| `brackets` | Rate schedules, [start of bracket, rate]; from 1983 by filing status (separate returns use `single`). From 2025 a flat rate (Act 11 of the 2024 Third Extraordinary Session). |  | 1977-1982 | [[0, 0.02], [10000, 0.04], [50000, 0.06]] |  |
| `federal_tax_deduction` | Federal income tax is deductible through 2021, less the federal tax attributable to exempt pensions and Social Security: `rate_low` of exempt income over `floor`, or `base_high` plus `rate_high` over `break`, up to federal tax times exempt income's share of federal AGI. |  | 1977-2026 | false |  |
| `combined_deduction_exemption.one` | Combined standard deduction and personal exemption by taxpayers (one for single and separate returns, two for joint and head of household). From 2022 dependents and taxpayers 65 or older add `additional_exemption` each, and the total reduces tax at the lowest rate instead of income. |  | 1977-2024 | 4500 |  |
| `combined_deduction_exemption.two` | Combined standard deduction and personal exemption by taxpayers (one for single and separate returns, two for joint and head of household). From 2022 dependents and taxpayers 65 or older add `additional_exemption` each, and the total reduces tax at the lowest rate instead of income. |  | 1977-2024 | 9000 |  |
| `dependent_tax_reduction_amount` | Through 2021, tax is reduced by `dependent_credit_rate` of this amount per dependent and taxpayer 65 or older (heads of household: the rates below). |  | 1977-2021 | 1000 |  |
| `dependent_credit_hoh.first` | Through 2021, tax is reduced by `dependent_credit_rate` of this amount per dependent and taxpayer 65 or older (heads of household: the rates below). |  | 1983-2002 | 0.02 |  |
| `dependent_credit_hoh.additional` | Through 2021, tax is reduced by `dependent_credit_rate` of this amount per dependent and taxpayer 65 or older (heads of household: the rates below). |  | 1983-2021 | 0.04 |  |
| `education_credit_per_dependent` | Education credit per dependent. |  | 1979-2026 | 0 |  |
| `excess_itemized_share` | From 1980, this share of federal itemized deductions in excess of the federal standard deduction is deductible; in 2008 the excess over the standard deduction plus property tax up to `excess_itemized_property_tax_addition` per taxpayer. |  | 1980-2026 | 1.0 |  |
| `federal_credit_share` | From 1980: this share of the federal child care and elderly credits (from 2022 child care only), capped from 1986. |  | 1980-2026 | 0.1 |  |
| `aged_pension_exemption` | Retirement income exemption per taxpayer 65 or older, from 1981. |  | 1981-2026 | 12000 |  |
| `brackets.single` | Rate schedules, [start of bracket, rate]; from 1983 by filing status (separate returns use `single`). From 2025 a flat rate (Act 11 of the 2024 Third Extraordinary Session). |  | 1983-2024 | [[0, 0.0185], [12500, 0.035], [50000, 0.0425]] |  |
| `brackets.married_joint` | Rate schedules, [start of bracket, rate]; from 1983 by filing status (separate returns use `single`). From 2025 a flat rate (Act 11 of the 2024 Third Extraordinary Session). |  | 1983-2024 | [[0, 0.0185], [25000, 0.035], [100000, 0.0425]] |  |
| `brackets.head_of_household` | Rate schedules, [start of bracket, rate]; from 1983 by filing status (separate returns use `single`). From 2025 a flat rate (Act 11 of the 2024 Third Extraordinary Session). |  | 1983-2024 | [[0, 0.0185], [12500, 0.035], [50000, 0.0425]] |  |
| `federal_credit_cap` | From 1980: this share of the federal child care and elderly credits (from 2022 child care only), capped from 1986. |  | 1986-2026 | 25.0 |  |
| `dependent_credit_hoh.first_three` | Through 2021, tax is reduced by `dependent_credit_rate` of this amount per dependent and taxpayer 65 or older (heads of household: the rates below). |  | 2003-2021 | 0.02 |  |
| `dependent_credit_hoh.fourth` | Through 2021, tax is reduced by `dependent_credit_rate` of this amount per dependent and taxpayer 65 or older (heads of household: the rates below). |  | 2003-2021 | 0.03 |  |
| `child_care_credit.tiers` | Child care credit from 2003: a share of the federal credit by Louisiana AGI, [AGI ceiling, share, refundable]; above the last tier `top_rate` up to `top_cap`. |  | 2003-2026 | [[25000, 0.5, true], [35000, 0.3, false], [60000, 0.1, false... |  |
| `child_care_credit.top_rate` | Child care credit from 2003: a share of the federal credit by Louisiana AGI, [AGI ceiling, share, refundable]; above the last tier `top_rate` up to `top_cap`. |  | 2003-2026 | 0.1 |  |
| `child_care_credit.top_cap` | Child care credit from 2003: a share of the federal credit by Louisiana AGI, [AGI ceiling, share, refundable]; above the last tier `top_rate` up to `top_cap`. |  | 2003-2026 | 25.0 |  |
| `excess_itemized_property_tax_addition` | From 1980, this share of federal itemized deductions in excess of the federal standard deduction is deductible; in 2008 the excess over the standard deduction plus property tax up to `excess_itemized_property_tax_addition` per taxpayer. |  | 2008 | 500 |  |
| `eitc_federal_share` | Earned income credit from 2008: a share of the federal credit. |  | 2008-2026 | 0.05 |  |
| `additional_exemption` | Combined standard deduction and personal exemption by taxpayers (one for single and separate returns, two for joint and head of household). From 2022 dependents and taxpayers 65 or older add `additional_exemption` each, and the total reduces tax at the lowest rate instead of income. |  | 2022-2024 | 1000 |  |
| `flat_rate` | Rate schedules, [start of bracket, rate]; from 1983 by filing status (separate returns use `single`). From 2025 a flat rate (Act 11 of the 2024 Third Extraordinary Session). |  | 2025-2026 | 0.03 |  |
| `standard_deduction.single` | From 2025: a standard deduction by filing status replaces them. |  | 2025-2026 | 12875 |  |
| `standard_deduction.married_joint` | From 2025: a standard deduction by filing status replaces them. |  | 2025-2026 | 25750 |  |
| `standard_deduction.head_of_household` | From 2025: a standard deduction by filing status replaces them. |  | 2025-2026 | 25750 |  |
