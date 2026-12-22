# Inputs

The inputs are TAXSIM's, with the same names, meanings and units. Dollar amounts are
annual and in nominal dollars of the tax year. Anything absent or null counts as 0,
except where noted. Extra columns in your data are carried through to the result
untouched.

## Required

| Column | Meaning |
|:--|:--|
| `year` | Tax year, 1960-2026. Not needed if you pass `year=` to `calculate_taxes`. |
| `state` | TAXSIM state code 1-51 (alphabetical, with DC as 9), or 0 for no state tax. With `state_id_type="fips"`, Census FIPS codes. |
| `mstat` | Filing status: `1` single (head of household if `depx > 0`), `2` joint, `6` married filing separately, `8` dependent filer. The older codes `3`, `33` and `66` are also accepted. |

## Household

| Column | Meaning |
|:--|:--|
| `taxsimid` | Your case identifier. Optional and carried through. |
| `page`, `sage` | Age of the taxpayer and spouse (0 if none). Used for age-65 and similar provisions. |
| `depx` | Number of dependents. |
| `dep13`, `dep17`, `dep18` | Dependents under 13, 17 and 18 (child care, child tax credit and similar). Default to `depx`. |
| `dep6`, `dep19` | Dependents under 6 and under 19 (or students). |
| `age1`, `age2`, `age3` | Ages of up to three dependents. If any is present, the age counts above come from these. |
| `children_under_3`, `children_under_4`, `children_under_7` | Optional extensions for survey data. Not part of TAXSIM's inputs; default to 0. |

## Income

| Column | Meaning |
|:--|:--|
| `pwages`, `swages` | Wages of the taxpayer and spouse subject to income tax (W-2 box 1). |
| `pdeferral`, `sdeferral` | Elective deferrals of the taxpayer and spouse to 401(k), 403(b) and 457 plans (W-2 box 5 less box 1). Optional; not part of TAXSIM's inputs. They are payroll-tax wages: social security and Medicare tax, the additional Medicare tax and the OASDI wage base count them. They are not income-tax wages, so AGI, the EITC and other earned-income tests leave them out. Pennsylvania, which taxes deferrals, adds them back to compensation. |
| `psemp`, `ssemp` | Self-employment income of the taxpayer and spouse. Gets no qualified business income deduction; use `pbusinc`/`pprofinc` for that. |
| `dividends`, `intrec` | Dividends and interest received. |
| `stcg`, `ltcg` | Short- and long-term capital gains. |
| `otherprop` | Other property income, subject to the net investment income tax. |
| `nonprop` | Other non-property income, such as alimony received. A negative amount stands for adjustments to income: it lowers AGI and the income that determines how much Social Security is taxable, but not earned income (in taxsim mode it lowers earned income before 2024, as TAXSIM does). |
| `pensions` | Taxable pensions and IRA distributions. |
| `gssi` | Gross Social Security benefits. |
| `pui`, `sui` | Unemployment compensation of the taxpayer and spouse. `ui` is the combined older form. |
| `transfers` | Non-taxable transfers, which count for state benefits tests. |
| `scorp` | S-corporation income from businesses other than specified service trades. It gets no self-employment tax, and the full qualified business income deduction at every income level (the W-2 wage and property limits above the threshold are not modeled). |
| `scorpprof` | S-corporation income from specified service trades. Optional; not part of TAXSIM's inputs. It is taxed like `scorp` except that its qualified business income deduction phases out like `pprofinc`'s. |
| `pbusinc`, `sbusinc` | Qualified business income of the taxpayer and spouse. |
| `pprofinc`, `sprofinc` | Qualified business income from specified service trades. |

## Deductions and expenses

| Column | Meaning |
|:--|:--|
| `rentpaid` | Rent paid (for state renter credits). |
| `proptax` | Real estate taxes paid. |
| `othersalt` | Other deductible state and local taxes, such as personal property (vehicle) taxes and local income taxes. Optional; not part of TAXSIM's inputs. They are an itemized deduction only: they share the state and local tax cap with `proptax` and the state income tax, the AMT adds them back, and the states that start from the federal deduction count them as they count `proptax`. Property tax credits and deductions limited to real property tax read `proptax` alone. |
| `otheritem` | Other itemized deductions, such as charity, medical expenses above the income floor and casualty losses. They are deducted in full: the state and local tax cap does not limit them and the AMT allows them. Leave out state income tax, which taxsim-py calculates and deducts itself, real estate taxes, which go in `proptax`, and other state and local taxes, which go in `othersalt`. |
| `childcare` | Child care expenses. |
| `mortgage` | Mortgage interest and other deductions that are not subject to the usual limits. |

## Calculation controls

| Column | Meaning |
|:--|:--|
| `mtr` | Marginal-rate code per row (see [Calculating](calculate.md#marginal-rates-mtr)). |
| `idtl` | `2` for the detailed worksheets on that row. |

!!! note
    Two conventions to know: `psemp`/`ssemp` get no qualified business income deduction
    (use `pbusinc`/`pprofinc`), and `pensions` is treated as the kind of pension each
    state exempts.
