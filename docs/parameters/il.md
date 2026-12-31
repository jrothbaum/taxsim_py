# IL parameters

See [Changing the law](index.md) for how to use these names.

## `states/il`

Illinois individual income tax.

Source: 1977-2021 NBER TAXSIM (`iltax`); 2022 on, 35 ILCS 5 and PolicyEngine-US `gov.states.il.tax.income`. Not modeled (no TAXSIM input): education expense credit and state refund subtraction.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `exemption_income_limit.joint` | From 2017 (statutory mode): no exemption allowance when base income exceeds these amounts. |  | 2017-2026 | 500000 |  |
| `exemption_income_limit.other` | From 2017 (statutory mode): no exemption allowance when base income exceeds these amounts. |  | 2017-2026 | 250000 |  |
| `rate` | A flat rate on base income less exemptions. |  | 1977-2026 | 0.0495 |  |
| `personal_exemption` | Exemption per federal exemption; a dependent filer gets one only when income is at most the amount. |  | 1977-2026 | 2925 |  |
| `property_tax_deduction_multiple` | Property tax: 1983-1990 a deduction of this multiple of property tax paid; from 1991 a nonrefundable credit of `property_tax_credit_rate`, none from 2017 when federal AGI exceeds the cap per taxpayer. |  | 1983-1990 | 2.0 |  |
| `aged_exemption` | Additional exemption per taxpayer 65 or older from 1990. |  | 1990-2026 | 1000 |  |
| `property_tax_credit_rate` | Property tax: 1983-1990 a deduction of this multiple of property tax paid; from 1991 a nonrefundable credit of `property_tax_credit_rate`, none from 2017 when federal AGI exceeds the cap per taxpayer. |  | 1991-2026 | 0.05 |  |
| `eitc_match_rate` | Earned income credit from 2000: a share of the federal credit, nonrefundable through 2002. From 2023 childless filers qualify from `eitc_childless_minimum_age`. |  | 2000-2026 | 0.2 |  |
| `eitc_refundable` | Earned income credit from 2000: a share of the federal credit, nonrefundable through 2002. From 2023 childless filers qualify from `eitc_childless_minimum_age`. |  | 2000-2026 | true |  |
| `property_tax_credit_income_cap` | Property tax: 1983-1990 a deduction of this multiple of property tax paid; from 1991 a nonrefundable credit of `property_tax_credit_rate`, none from 2017 when federal AGI exceeds the cap per taxpayer. |  | 2017-2026 | 250000 |  |
| `eitc_childless_minimum_age` | Earned income credit from 2000: a share of the federal credit, nonrefundable through 2002. From 2023 childless filers qualify from `eitc_childless_minimum_age`. |  | 2023-2026 | 18 |  |
| `child_tax_credit_rate` | Child tax credit from 2024 (P.A. 103-0592): this share of the state EITC for a return with a child under 12. |  | 2024-2026 | 0.4 |  |
