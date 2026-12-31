# PA parameters

See [Changing the law](index.md) for how to use these names.

## `states/pa`

Pennsylvania personal income tax.

Source: 1977-2021 NBER TAXSIM (`patax`); 2022 on, 72 P.S. Article III and PolicyEngine-US `gov.states.pa.tax.income`. A flat rate on positive income classes (no capital losses, no unemployment compensation), less the tax forgiveness credit.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `rate` | Income tax rate | rate | 1977-2026 | 0.0307 |  |
| `forgiveness_allowance.base` | Tax forgiveness: the income allowance is `base` plus amounts for the first and the other claimants (see the calculator); tax is forgiven in full at or below it and phased out over `forgiveness_phaseout` above it. |  | 1977-1996 | 6300.0 |  |
| `forgiveness_allowance.first` | Tax forgiveness: the income allowance is `base` plus amounts for the first and the other claimants (see the calculator); tax is forgiven in full at or below it and phased out over `forgiveness_phaseout` above it. |  | 1977-1993, 1997-2026 | 6500.0 |  |
| `forgiveness_allowance.other` | Tax forgiveness: the income allowance is `base` plus amounts for the first and the other claimants (see the calculator); tax is forgiven in full at or below it and phased out over `forgiveness_phaseout` above it. |  | 1977-1993, 1997-2026 | 9500.0 |  |
| `forgiveness_phaseout` | Tax forgiveness: the income allowance is `base` plus amounts for the first and the other claimants (see the calculator); tax is forgiven in full at or below it and phased out over `forgiveness_phaseout` above it. |  | 1977-2021 | 2500.0 |  |
| `forgiveness_allowance.joint_base` | Tax forgiveness: the income allowance is `base` plus amounts for the first and the other claimants (see the calculator); tax is forgiven in full at or below it and phased out over `forgiveness_phaseout` above it. |  | 1994 | 9300.0 |  |
| `forgiveness_allowance.dependent` | Tax forgiveness: the income allowance is `base` plus amounts for the first and the other claimants (see the calculator); tax is forgiven in full at or below it and phased out over `forgiveness_phaseout` above it. |  | 1994-1996 | 3000.0 |  |
| `forgiveness_step.income` | From 2022 forgiveness falls by `share` for each `income` (or part) over the allowance. |  | 2022-2026 | 250 |  |
| `forgiveness_step.share` | From 2022 forgiveness falls by `share` for each `income` (or part) over the allowance. |  | 2022-2026 | 0.1 |  |
| `child_care_credit_share` | Child and Dependent Care Enhancement Tax Credit from 2023 (Act 56 of 2023): a share of the federal credit, up to an amount per child (at most two). |  | 2023-2026 | 1.0 |  |
| `child_care_credit_per_child_cap.income_limit` | Child and Dependent Care Enhancement Tax Credit from 2023 (Act 56 of 2023): a share of the federal credit, up to an amount per child (at most two). |  | 2023-2026 | 43000 |  |
| `child_care_credit_per_child_cap.low_income` | Child and Dependent Care Enhancement Tax Credit from 2023 (Act 56 of 2023): a share of the federal credit, up to an amount per child (at most two). |  | 2023-2026 | 1050 |  |
| `child_care_credit_per_child_cap.high_income` | Child and Dependent Care Enhancement Tax Credit from 2023 (Act 56 of 2023): a share of the federal credit, up to an amount per child (at most two). |  | 2023-2026 | 600 |  |
| `eitc_federal_share` | Working Pennsylvanians Tax Credit from 2025 (Act 56 of 2025): a refundable share of the federal earned income credit. |  | 2025-2026 | 0.1 | PolicyEngine-US gov.states.pa.tax.income.credits.eitc.match. |
