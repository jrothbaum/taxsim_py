# TN parameters

See [Changing the law](index.md) for how to use these names.

## `states/tn`

Tennessee Hall income tax on interest and dividends. Source: NBER TAXSIM (`tntax`). Repealed from 2021.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `rate` | Interest and dividends tax rate (repealed from 2021) | rate | 1977-2026 | 0.0 |  |
| `minimum_income_per_taxpayer` | Through 1985 no tax when interest and dividends are at most this per taxpayer. |  | 1977-1985 | 25.0 |  |
| `aged_household_income_limit.single` | No tax for a return with a taxpayer 65 or older and household income up to (through 1985: at most; later: below) the limit. |  | 1977-2026 | 16200 |  |
| `aged_household_income_limit.married_joint` | No tax for a return with a taxpayer 65 or older and household income up to (through 1985: at most; later: below) the limit. |  | 1977-2026 | 27000 |  |
| `exemption` | 1986-2020: exemption per taxpayer. |  | 1986-2020 | 1250.0 |  |
