# AL parameters

See [Changing the law](index.md) for how to use these names.

## `states/al`

Alabama individual income tax.

Source: 1977-2021 NBER TAXSIM (`altax`); 2022 on, Alabama Code Title 40 Chapter 18, ADOR Form 40 instructions and PolicyEngine-US `gov.states.al.tax.income`. The solar energy credit and other items with no TAXSIM input are not modeled.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `personal_exemption.joint_or_hoh` | Personal exemption: joint and head-of-household returns, and other returns | dollars | 1977-2026 | 3000 |  |
| `personal_exemption.other` | Personal exemption: joint and head-of-household returns, and other returns | dollars | 1977-2026 | 1500 |  |
| `brackets` | Rate schedule, [start of bracket, rate]. From 1982 joint returns are taxed on half their income and the tax doubled. |  | 1977-2026 | [[0, 0.02], [500, 0.04], [3000, 0.05]] |  |
| `standard_deduction_percent.rate` | Through 2006: a percentage of AGI, capped per taxpayer. |  | 1977-2006 | 0.2 |  |
| `standard_deduction_percent.cap_per_taxpayer` | Through 2006: a percentage of AGI, capped per taxpayer. |  | 1977-2006 | 2000 |  |
| `dependent_exemption_flat` | Exemption per dependent through 2006 | dollars | 1977-2006 | 300 |  |
| `standard_deduction_phasedown.income_floor` | 2007-2021: falls linearly from the maximum to the minimum as AGI rises from `income_floor` to `income_ceiling`. The minimum is per taxpayer; the income range and the married maximum are halved on separate returns. |  | 2007-2021 | 23500 |  |
| `standard_deduction_phasedown.income_ceiling` | 2007-2021: falls linearly from the maximum to the minimum as AGI rises from `income_floor` to `income_ceiling`. The minimum is per taxpayer; the income range and the married maximum are halved on separate returns. |  | 2007-2021 | 33000 |  |
| `standard_deduction_phasedown.min_per_taxpayer` | 2007-2021: falls linearly from the maximum to the minimum as AGI rises from `income_floor` to `income_ceiling`. The minimum is per taxpayer; the income range and the married maximum are halved on separate returns. |  | 2007-2021 | 2000 |  |
| `standard_deduction_phasedown.max.single` | 2007-2021: falls linearly from the maximum to the minimum as AGI rises from `income_floor` to `income_ceiling`. The minimum is per taxpayer; the income range and the married maximum are halved on separate returns. |  | 2007-2021 | 2500 |  |
| `standard_deduction_phasedown.max.head_of_household` | 2007-2021: falls linearly from the maximum to the minimum as AGI rises from `income_floor` to `income_ceiling`. The minimum is per taxpayer; the income range and the married maximum are halved on separate returns. |  | 2007-2021 | 4700 |  |
| `standard_deduction_phasedown.max.married` | 2007-2021: falls linearly from the maximum to the minimum as AGI rises from `income_floor` to `income_ceiling`. The minimum is per taxpayer; the income range and the married maximum are halved on separate returns. |  | 2007-2021 | 7500 |  |
| `dependent_exemption_by_agi.high` | From 2007, per dependent by AGI: `high` up to the first breakpoint, `mid` up to the second, `low` above. Through 2021 TAXSIM moves linearly between the amounts; from 2022 they are steps. Act 2022-297 raised the first breakpoint. |  | 2007-2026 | 1000 |  |
| `dependent_exemption_by_agi.mid` | From 2007, per dependent by AGI: `high` up to the first breakpoint, `mid` up to the second, `low` above. Through 2021 TAXSIM moves linearly between the amounts; from 2022 they are steps. Act 2022-297 raised the first breakpoint. |  | 2007-2026 | 500 |  |
| `dependent_exemption_by_agi.low` | From 2007, per dependent by AGI: `high` up to the first breakpoint, `mid` up to the second, `low` above. Through 2021 TAXSIM moves linearly between the amounts; from 2022 they are steps. Act 2022-297 raised the first breakpoint. |  | 2007-2026 | 300 |  |
| `dependent_exemption_by_agi.breakpoints` | From 2007, per dependent by AGI: `high` up to the first breakpoint, `mid` up to the second, `low` above. Through 2021 TAXSIM moves linearly between the amounts; from 2022 they are steps. Act 2022-297 raised the first breakpoint. |  | 2007-2026 | [50000, 100000] |  |
| `se_deduction_holiday.threshold` | 2011-2012 federal self-employment tax deduction during the payroll tax holiday, as TAXSIM rounds it: a rate on the tax up to the threshold, then half the tax plus a flat amount. Other years add back half the tax. |  | 2011-2012 | 14204 |  |
| `se_deduction_holiday.rate` | 2011-2012 federal self-employment tax deduction during the payroll tax holiday, as TAXSIM rounds it: a rate on the tax up to the threshold, then half the tax plus a flat amount. Other years add back half the tax. |  | 2011-2012 | 0.5751 |  |
| `se_deduction_holiday.flat` | 2011-2012 federal self-employment tax deduction during the payroll tax holiday, as TAXSIM rounds it: a rate on the tax up to the threshold, then half the tax plus a flat amount. Other years add back half the tax. |  | 2011-2012 | 1067 |  |
| `standard_deduction_steps.single.minimum` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 2500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.single.maximum` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 3000 | ADOR Form 40 instructions. |
| `standard_deduction_steps.single.threshold` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 25500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.single.increment` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.single.reduction` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 25 | ADOR Form 40 instructions. |
| `standard_deduction_steps.head_of_household.minimum` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 2500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.head_of_household.maximum` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 5200 | ADOR Form 40 instructions. |
| `standard_deduction_steps.head_of_household.threshold` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 25500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.head_of_household.increment` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.head_of_household.reduction` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 135 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_joint.minimum` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 5000 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_joint.maximum` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 8500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_joint.threshold` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 25500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_joint.increment` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_joint.reduction` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 175 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_separate.minimum` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 2500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_separate.maximum` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 4250 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_separate.threshold` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 12750 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_separate.increment` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 500 | ADOR Form 40 instructions. |
| `standard_deduction_steps.married_separate.reduction` | From 2022 (Act 2022-297): the maximum less `reduction` for each `increment` of AGI above `threshold`, but not below the minimum. |  | 2022-2026 | 88 | ADOR Form 40 instructions. |
| `retirement_exemption_cap` | Retirement income exemption per taxpayer 65 or older (source: PolicyEngine-US gov.states.al.tax.income.exemptions.retirement). |  | 2022-2026 | 6000 |  |
