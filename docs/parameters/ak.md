# AK parameters

See [Changing the law](index.md) for how to use these names.

## `states/ak`

Alaska individual income tax, 1977-1979 (repealed from 1980). Source: NBER TAXSIM (`aktax`). Taxable income is federal AGI less the standard deduction; there are no exemptions. Separate returns use the single schedule with their own standard deduction; heads of household have their own schedule and the single standard deduction. The minimum tax and the small nonrefundable credit have no TAXSIM input.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `brackets_single` | Rate schedules, [start of bracket, rate]. |  | 1977-1979 | [[0, 0.03], [2000, 0.035], [4000, 0.04], [6000, 0.05], [8000... |  |
| `brackets_married_joint` | Rate schedules, [start of bracket, rate]. |  | 1977-1979 | [[0, 0.03], [4000, 0.035], [8000, 0.04], [12000, 0.05], [160... |  |
| `brackets_head_of_household` | Rate schedules, [start of bracket, rate]. |  | 1977-1979 | [[0, 0.03], [2000, 0.035], [4000, 0.04], [6000, 0.045], [800... |  |
| `standard_deduction_single` | Standard deduction, single and head of household | dollars | 1977-1979 | 2200 |  |
| `standard_deduction_married_joint` | Standard deduction, joint returns | dollars | 1977-1979 | 3200 |  |
| `standard_deduction_married_separate` | Standard deduction, separate returns | dollars | 1977-1979 | 1600 |  |
| `standard_deduction_head_of_household` | Standard deduction, head of household | dollars | 1977-1979 | 2200 |  |
| `flat_credit` | Flat credit, doubled on joint returns. |  | 1977-1979 | 200 |  |
