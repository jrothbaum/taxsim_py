# MA parameters

See [Changing the law](index.md) for how to use these names.

## `states/ma`

Massachusetts individual income tax.

Source: 1977-2021 NBER TAXSIM (`matax`); 2022 on, M.G.L. Chapter 62, Form 1 instructions and PolicyEngine-US `gov.states.ma.tax.income`. Not modeled (no TAXSIM input): blindness, medical expenses, capital-loss carryovers and the energy credit.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `circuit_breaker_rent_share` | Senior circuit breaker credit (2001+, refundable): property tax (rent counts at this share) over 10% of household income, up to a maximum, for household income up to a limit by filing status. |  | 2001-2026 | 0.25 |  |
| `circuit_breaker_income_share` | Senior circuit breaker credit (2001+, refundable): property tax (rent counts at this share) over 10% of household income, up to a maximum, for household income up to a limit by filing status. |  | 2001-2026 | 0.1 |  |
| `interest_exclusion_per_taxpayer` | Interest exclusion per taxpayer. |  | 1977-2026 | 100 |  |
| `capital_loss_offset_limit` | Capital losses offset Part A interest and dividend income up to this amount. |  | 1977-1996 | 1000 |  |
| `federal_capital_loss_limit` | Federal net capital loss limit (halved for separate returns) and the Schedule B limit on dividends offsetting short-term losses (1999+). |  | 1999-2026 | 3000 |  |
| `schedule_b_offset_limit` | Federal net capital loss limit (halved for separate returns) and the Schedule B limit on dividends offsetting short-term losses (1999+). |  | 1999-2026 | 2000 |  |
| `payroll_tax_deduction_cap` | Payroll tax and Social Security benefits deductions, each up to this amount. |  | 1977-2026 | 2000 |  |
| `limited_income_credit_rate` | Limited Income Credit: tax above a share of income over the no-tax threshold, up to an income limit; thresholds rise per dependent from 1995. |  | 1984-2026 | 0.1 |  |
| `limited_income_credit_limit_single` | Limited Income Credit: tax above a share of income over the no-tax threshold, up to an income limit; thresholds rise per dependent from 1995. |  | 1984-2026 | 14000 |  |
| `no_tax_status_per_dependent` | Limited Income Credit: tax above a share of income over the no-tax threshold, up to an income limit; thresholds rise per dependent from 1995. |  | 1995-2026 | 1000 |  |
| `limited_income_credit_limit_per_dependent` | Limited Income Credit: tax above a share of income over the no-tax threshold, up to an income limit; thresholds rise per dependent from 1995. |  | 1995-2026 | 1750 |  |
| `part_b_rate` | Part B (wages and other "basic" income) rate. |  | 1977-2026 | 0.05 |  |
| `part_a_rate` | Part A (interest/dividends/short-term gains) rate. |  | 1977-2026 | 0.085 |  |
| `surtax` | Surtax multiplier on the whole pre-credit tax (1984: applied only to a part whose income exceeds $60,000 - see ma.py). |  | 1977-2026 | 1.0 |  |
| `capital_gains_exclusion` | Capital gains exclusion share (`gnx`), <=1996 Part A computation. |  | 1977-1996 | 0.5 |  |
| `personal_exemption` | Personal exemption; the joint exemption cap; 1977-1986 the married additional exemption base (plus the lower wage); the dependent exemption; and from 1994 the head-of-household exemption. |  | 1977-2026 | 4400 |  |
| `married_exemption_cap` | Personal exemption; the joint exemption cap; 1977-1986 the married additional exemption base (plus the lower wage); the dependent exemption; and from 1994 the head-of-household exemption. |  | 1977-2026 | 8800 |  |
| `married_additional_exemption_base` | Personal exemption; the joint exemption cap; 1977-1986 the married additional exemption base (plus the lower wage); the dependent exemption; and from 1994 the head-of-household exemption. |  | 1977-1986 | 1000 |  |
| `dependent_exemption` | Personal exemption; the joint exemption cap; 1977-1986 the married additional exemption base (plus the lower wage); the dependent exemption; and from 1994 the head-of-household exemption. |  | 1977-2026 | 1000 |  |
| `no_tax_status_single` | No Tax Status income ceilings (single; joint and head of household), the 1995+ married add-on, and the 1995+ Limited Income Credit upper limits. |  | 1984-2026 | 8000 |  |
| `no_tax_status_joint` | No Tax Status income ceilings (single; joint and head of household), the 1995+ married add-on, and the 1995+ Limited Income Credit upper limits. |  | 1984-2026 | 14400 |  |
| `aged_exemption` | Exemption per taxpayer 65 or older. |  | 1977-2026 | 700 |  |
| `dependent_deduction.flat` | Dependent deduction: a flat amount per return, or per child under 13 (at most two); 1982 limits it per child. |  | 1977-2000, 2021-2026 | 0 |  |
| `child_care_deduction_per_child` | Child care deduction per child under 13 (Form 1 line 10b through 2020; TAXSIM ends it after 2010); 2021+ credit. |  | 1977-2020 | 4800 |  |
| `personal_credit.per_taxpayer` | Credit before 1984: per taxpayer and per dependent. |  | 1977-1983 | 8 |  |
| `personal_credit.per_dependent` | Credit before 1984: per taxpayer and per dependent. |  | 1977-1983 | 4 |  |
| `rent_deduction_share` | Part B rent deduction from 1981: a share of rent paid, capped from 1982 (1997-2000 lower for married filing separately; from 2001 the cap is halved for separate filers). |  | 1981-2026 | 0.5 |  |
| `rent_deduction_cap` | Part B rent deduction from 1981: a share of rent paid, capped from 1982 (1997-2000 lower for married filing separately; from 2001 the cap is halved for separate filers). |  | 1982-2026 | 4000 |  |
| `dependent_deduction_cap_per_child` | Dependent deduction: a flat amount per return, or per child under 13 (at most two); 1982 limits it per child. |  | 1982 | 2000 |  |
| `surtax_income_threshold` | 1984: the surtax applies to Part A and Part B income above this amount. |  | 1984 | 60000 |  |
| `limited_income_credit_limit_joint` | Limited Income Credit: tax above a share of income over the no-tax threshold, up to an income limit; thresholds rise per dependent from 1995. |  | 1984-1994 | 21000 |  |
| `part_b_rate_first_part` | 1989: the Part B rate on the income taxed at the older rate. |  | 1989 | 0.05 |  |
| `head_of_household_exemption` | Personal exemption; the joint exemption cap; 1977-1986 the married additional exemption base (plus the lower wage); the dependent exemption; and from 1994 the head-of-household exemption. |  | 1994-2026 | 6800 |  |
| `no_tax_status_married_addon` | No Tax Status income ceilings (single; joint and head of household), the 1995+ married add-on, and the 1995+ Limited Income Credit upper limits. |  | 1995-2026 | 2000 |  |
| `limited_income_credit_limit_hoh` | No Tax Status income ceilings (single; joint and head of household), the 1995+ married add-on, and the 1995+ Limited Income Credit upper limits. |  | 1995-2026 | 25200 |  |
| `limited_income_credit_limit_married` | No Tax Status income ceilings (single; joint and head of household), the 1995+ married add-on, and the 1995+ Limited Income Credit upper limits. |  | 1995-2026 | 28700 |  |
| `part_c_rate` | Part C (long-term capital gains, 1997+) rate. |  | 1997-2026 | 0.05 |  |
| `eitc_rate` | Refundable earned income credit from 1997, a share of the federal credit. |  | 1997-2026 | 0.4 | for 2023: PolicyEngine-US gov.states.ma.tax.income.credits.eitc.match. |
| `rent_deduction_cap_separate` | Part B rent deduction from 1981: a share of rent paid, capped from 1982 (1997-2000 lower for married filing separately; from 2001 the cap is halved for separate filers). |  | 1997-2000 | 1250 |  |
| `circuit_breaker_max` | Senior circuit breaker credit (2001+, refundable): property tax (rent counts at this share) over 10% of household income, up to a maximum, for household income up to a limit by filing status. |  | 2001-2026 | 2820 |  |
| `circuit_breaker_income_limit.single` | Senior circuit breaker credit (2001+, refundable): property tax (rent counts at this share) over 10% of household income, up to a maximum, for household income up to a limit by filing status. |  | 2001-2026 | 75000 |  |
| `circuit_breaker_income_limit.head_of_household` | Senior circuit breaker credit (2001+, refundable): property tax (rent counts at this share) over 10% of household income, up to a maximum, for household income up to a limit by filing status. |  | 2001-2026 | 94000 |  |
| `circuit_breaker_income_limit.married_joint` | Senior circuit breaker credit (2001+, refundable): property tax (rent counts at this share) over 10% of household income, up to a maximum, for household income up to a limit by filing status. |  | 2001-2026 | 112000 |  |
| `dependent_deduction.per_child` | Dependent deduction: a flat amount per return, or per child under 13 (at most two); 1982 limits it per child. |  | 2001-2020 | 3600 |  |
| `ui_exclusion_poverty_level` | Unemployment exclusion 2020-2021: up to the cap per person when household income is at most twice the poverty level for the family size. |  | 2020-2021 | 12880 | St. 2021, c. 9, s. 26 (taxable years 2020 and 2021). |
| `ui_exclusion_cap_per_person` | Unemployment exclusion 2020-2021: up to the cap per person when household income is at most twice the poverty level for the family size. |  | 2020-2021 | 10200 | St. 2021, c. 9, s. 26 (taxable years 2020 and 2021). |
| `child_care_credit_per_child` | Child care deduction per child under 13 (Form 1 line 10b through 2020; TAXSIM ends it after 2010); 2021+ credit. |  | 2021-2026 | 240 |  |
| `dependent_credit_per_dependent` | 2021-2022 dependent credit per dependent (the larger of it and the child care credit). |  | 2021-2022 | 180 |  |
| `additional_tax.rate` | From 2023 (PolicyEngine-US gov.states.ma.tax.income): a 4% surtax on taxable income above the indexed threshold, and the child and family credit per child under 13 in place of the dependent and child care credits. |  | 2023-2026 | 0.04 |  |
| `additional_tax.threshold` | From 2023 (PolicyEngine-US gov.states.ma.tax.income): a 4% surtax on taxable income above the indexed threshold, and the child and family credit per child under 13 in place of the dependent and child care credits. |  | 2023-2026 | 1083150 |  |
| `child_and_family_credit_per_child` | From 2023 (PolicyEngine-US gov.states.ma.tax.income): a 4% surtax on taxable income above the indexed threshold, and the child and family credit per child under 13 in place of the dependent and child care credits. |  | 2023-2026 | 440 |  |
