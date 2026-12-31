# WA parameters

See [Changing the law](index.md) for how to use these names.

## `states/wa`

Washington: no wage income tax. Statutory mode models the Working Families Tax Credit (RCW 82.08.0206), a refundable credit reported as negative state income tax; TAXSIM computes no Washington tax.

Source: RCW 82.08.0206 and PolicyEngine-US `gov.states.wa.tax.income`. 2026 repeats the 2025 amounts and ceilings (the Department has not published 2026 ones); TAXSIM mode instead runs 2025 law on deflated incomes.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `working_families_credit_phaseout_start_below_ceiling` | The credit starts to fall this far below the federal EITC income ceiling. |  | 2022-2026 | [2500, 5000, 5000, 5000] |  |
| `working_families_credit_minimum` | A positive reduced credit is never below this amount. |  | 2022-2026 | 50 |  |
| `working_families_credit_amount` | Maximum credit by number of EITC children (0, 1, 2, 3 or more), from 2022. |  | 2022-2026 | [335, 660, 995, 1330] |  |
| `working_families_credit_income_ceiling.single` | Income ceilings (the federal EITC maximum qualifying income) by number of children (0 to 3), single filers and joint filers, from the Department of Revenue's eligibility page (workingfamiliescredit.wa.gov/eligibility). |  | 2022-2026 | [19104, 50434, 57310, 61555] |  |
| `working_families_credit_income_ceiling.joint` | Income ceilings (the federal EITC maximum qualifying income) by number of children (0 to 3), single filers and joint filers, from the Department of Revenue's eligibility page (workingfamiliescredit.wa.gov/eligibility). |  | 2022-2026 | [26214, 57554, 64430, 68675] |  |
