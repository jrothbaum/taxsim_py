# Calculated values

Every value below can be requested by name with `calculate_taxes(..., outputs=[...])`,
in either engine; it is returned beside the default outputs. A value is 0 on rows
whose calculation does not set it: another state's value, or a year outside those
listed. A name that is not on this page gives a warning and a column of 0.

The names are the calculation's own working names. Dollar amounts are in the law
year's dollars, as the calculation holds them; yes/no values are 1 or 0. The
detailed outputs (`idtl=2`, see [Outputs](outputs.md)) can be requested by name too.

## Example

A married couple with two children and $24,000 of wages in 2024, once in New York
(state 33) and once in California (state 5), asking for the federal EITC and three
New York values:

```python
import polars as pl
from taxsim_py import calculate_taxes

households = pl.DataFrame({
    "taxsim_id": [1, 2], "year": [2024, 2024], "state": [33, 5],
    "mstat": [2, 2], "depx": [2, 2], "age1": [6, 6], "age2": [9, 9],
    "pwages": [24000.0, 24000.0],
})
result = calculate_taxes(households, outputs=["eitc", "ny_agi", "ny_taxinc", "ny_eitc"])
result.select("taxsim_id", "state", "siitax", "eitc", "ny_agi", "ny_taxinc", "ny_eitc")
```

| taxsim_id | state | siitax | eitc | ny_agi | ny_taxinc | ny_eitc |
|---|---|---|---|---|---|---|
| 1 | 33 | -2510.00 | 6960.00 | 24000.00 | 5950.00 | 6960.00 |
| 2 | 5 | -333.42 | 6960.00 | 0.00 | 0.00 | 0.00 |

The requested columns come back beside the usual outputs (`siitax` here). The
New York household has its New York AGI, its taxable income ($24,000 less the
$16,050 standard deduction and two $1,000 dependent exemptions) and the federal
EITC that New York's credit is based on; the California household has 0 in the
New York columns, since its calculation does not set them.

## Detailed outputs

| Name | TAXSIM label |
|---|---|
| `federal_nonrefundable_credits` | `credits` |
| `federal_adjusted_gross_income` | `v10` |
| `federal_taxable_unemployment_compensation` | `v11` |
| `federal_taxable_social_security_benefits` | `v12` |
| `federal_standard_deduction` | `v13` |
| `federal_personal_exemptions` | `v14` |
| `federal_exemption_phaseout` | `v15` |
| `federal_itemized_deduction_phaseout` | `v16` |
| `federal_itemized_deductions` | `v17` |
| `federal_taxable_income` | `v18` |
| `federal_income_tax_before_credits` | `v19` |
| `federal_exemption_surtax` | `v20` |
| `federal_general_tax_credit` | `v21` |
| `federal_child_tax_credit` | `v22` |
| `federal_additional_child_tax_credit` | `v23` |
| `federal_child_and_dependent_care_credit` | `v24` |
| `federal_earned_income_tax_credit` | `v25` |
| `federal_alternative_minimum_taxable_income` | `v26` |
| `federal_alternative_minimum_tax` | `v27` |
| `federal_regular_income_tax` | `v28` |
| `federal_payroll_tax` | `v29` |
| `federal_social_security_taxable_earnings` | `v42` |
| `federal_net_investment_income_tax` | `v43` |
| `federal_additional_medicare_tax` | `v44` |
| `federal_recovery_rebate_credit` | `v45` |
| `federal_qualified_business_income_deduction` | `qbid` |
| `state_household_income` | `v30` |
| `state_rent_paid` | `v31` |
| `state_adjusted_gross_income` | `v32` |
| `state_exemptions` | `v33` |
| `state_standard_deduction` | `v34` |
| `state_itemized_deductions` | `v35` |
| `state_taxable_income` | `v36` |
| `state_property_tax_credit` | `v37` |
| `state_child_and_dependent_care_credit` | `v38` |
| `state_earned_income_tax_credit` | `v39` |
| `state_total_credits` | `v40` |
| `state_marginal_rate_percent` | `v41` |
| `state_tax_before_credits` | `staxbc` |

## Federal

| Name | Years | Meaning |
|---|---|---|
| `actc` | 1960-2026 | Additional child tax credit, the refundable part of the child tax credit. |
| `amt` | 1960-2026 | Alternative minimum tax, the amount owed on top of the regular tax. |
| `amt_income` | 1960-2026 | Alternative minimum taxable income before the exemption. |
| `analytic_alminc` | 1987-2000 | Analytic marginal rate (1987-2000) - AMT income above the exemption, which tells whether the AMT rate applies. |
| `analytic_amt_phasing` | 1987-2000 | Analytic marginal rate - 1 when the AMT exemption is phasing out, else 0. |
| `analytic_ccc_expense` | 1987-2000 | Analytic marginal rate - child care expenses that count for the child care credit. |
| `analytic_ctc` | 1987-2000 | Analytic marginal rate - child tax credit after the income phase-out. |
| `analytic_ctc_phasing` | 1987-2000 | Analytic marginal rate - 1 when the child tax credit is phasing out, else 0. |
| `analytic_dagidw` | 1987-2000 | Analytic marginal rate - how much AGI rises per dollar of wages (above 1 where Social Security benefits become taxable). |
| `analytic_eitc_income` | 1987-2000 | Analytic marginal rate - the income the EITC phase-out is measured on. |
| `analytic_elder_excess` | 1987-2000 | Analytic marginal rate - AGI above the elderly credit's income limit, for taxpayers 65 or older. |
| `analytic_exemptions_base` | 1987-2000 | Analytic marginal rate - personal exemptions before the phase-out. |
| `analytic_pded` | 1987-2000 | Analytic marginal rate - 1 when the itemized deduction limitation applies, else 0. |
| `analytic_pexem` | 1987-2000 | Analytic marginal rate - 1 when personal exemptions are phasing out, else 0. |
| `analytic_pssa` | 1987-2000 | Analytic marginal rate - 1 when Social Security benefits are being taxed at the 50% rate, else 0. |
| `analytic_pssa1` | 1987-2000 | Analytic marginal rate - 1 when Social Security benefits are being taxed at the 85% rate, else 0. |
| `analytic_rsave` | 1988-1990 | Analytic marginal rate (1988-1990) - the rate of the 33% bubble from phasing out the 15% bracket. |
| `analytic_rxmp` | 1988-1996 | Analytic marginal rate (1988-1996) - the added rate from the exemption surtax or phase-out. |
| `cares` | 1960-2026 | Recovery rebate credit (2020-2021 Economic Impact Payments). |
| `ccc` | 1960-2026 | Child and dependent care credit allowed, limited to tax. |
| `ccc_expense` | 1987-2026 | Child care expenses that count for the credit, after the dollar and earned income limits. |
| `ccc_uncapped` | 1960-2026 | Child and dependent care credit before the limit to tax. |
| `child_care_earnings_limit` | 1977-2026 | Earnings limit on child care expenses (Form 2441), the lower spouse's on a joint return. |
| `credit` | 1960-2026 | Through 1986 - nonrefundable credits (child care, general and elderly credits), limited to tax. |
| `deduction_phaseout` | 1987-2026 | Reduction of itemized deductions for high income (the Pease limitation). |
| `economic_stimulus_rebate` | 1960-2026 | 2008 economic stimulus rebate. |
| `eitc` | 1960-2026 | Federal earned income tax credit. |
| `eitc_age_tested_before_filer_test` | 1960-2026 | EITC that passes the age test, before the filing status test (read by Missouri). |
| `eitc_before_age_test` | 1960-2026 | EITC before the age test for filers without children (read by Maine and others). |
| `eitc_before_filer_test` | 1960-2026 | EITC before the filing status test (married filing separately, dependent filers). |
| `eitc_investment_disqualified` | 1960-2026 | 1 when investment income is over the EITC limit, else 0. |
| `eitc_investment_income` | 1960-2026 | Investment income measured for the EITC limit. |
| `elderly_credit` | 1987-2026 | Credit for the elderly, limited to tax. |
| `elderly_credit_raw` | 1987-2026 | Credit for the elderly before the limit to tax. |
| `excess_business_loss` | 1987-2026 | Net business loss beyond the Form 461 threshold, disallowed in AGI. |
| `exemption_phaseout` | 1987-2026 | Personal exemptions lost to the high-income phase-out. |
| `exemption_surtax` | 1987-2026 | 1988-1990 surtax recapturing the benefit of personal exemptions. |
| `federal_chcr` | 1960-2026 | Federal child and dependent care credit as the states read it. |
| `federal_earned_income` | 1960-2026 | Earned income - wages plus self-employment income, less the deduction for half of self-employment tax. |
| `federal_elder` | 1960-2026 | Federal credit for the elderly as the states read it. |
| `federal_source_rate` | 1960-2026 | Federal marginal rate on the income a state taxes, as some states use it. |
| `itemized_before_limit` | 1960-2026 | Itemized deductions before the high-income limitation. |
| `itemized_deduction` | 1960-2026 | Itemized deductions allowed. |
| `itemizes` | 1960-2026 | 1 when the return itemizes, else 0. |
| `ltg` | 1960-2026 | Long-term gains and qualified dividends taxed at the capital gains rates. |
| `making_work_pay` | 1960-2026 | Making Work Pay credit (2009-2010). |
| `max_credit` | 1987-2026 | EITC maximum credit for the household's number of children and filing status. |
| `niit` | 1960-2026 | Net investment income tax (3.8% from 2013). |
| `nonrefundable_credits` | 1960-2026 | Nonrefundable credits other than the child credits. |
| `num_children` | 1987-2026 | Children counted for the EITC (0 to 3). |
| `odc` | 1960-2026 | Nonrefundable child tax credit, including the credit for other dependents. |
| `own_fica_primary` | 1960-2026 | The primary earner's own payroll tax - the employee share on wages plus self-employment tax. |
| `own_fica_secondary` | 1960-2026 | The spouse's own payroll tax - the employee share on wages plus self-employment tax. |
| `own_wage_fica_primary` | 1960-2026 | The employee share of payroll tax on the primary earner's wages. |
| `own_wage_fica_secondary` | 1960-2026 | The employee share of payroll tax on the spouse's wages. |
| `payroll_setax` | 1960-2026 | Self-employment tax. |
| `payroll_setax_primary` | 1960-2026 | The primary earner's self-employment tax. |
| `payroll_setax_secondary` | 1960-2026 | The spouse's self-employment tax. |
| `personal_exemptions` | 1960-2026 | Personal exemptions allowed, after the phase-out. |
| `phaseout_start` | 1987-2026 | Income at which the EITC starts to phase out, for the household's children and filing status. |
| `pre1987_alminy` | 1960-1986 | Through 1986 - income subject to the alternative minimum tax. |
| `pre1987_almtax` | 1960-2026 | Through 1986 - minimum tax added to the regular tax. |
| `pre1987_amex` | 1960-2026 | Through 1986 - personal exemptions. |
| `pre1987_capded` | 1960-2026 | Through 1986 - capital gains deduction (the excluded share of long-term gains). |
| `pre1987_capgn` | 1960-2026 | Through 1986 - net capital gain included in AGI. |
| `pre1987_chcr` | 1960-2026 | Through 1986 - child and dependent care credit. |
| `pre1987_deduc` | 1960-2026 | Through 1986 - itemized deductions when the return itemizes, else 0. |
| `pre1987_earncr` | 1960-2026 | Through 1986 - earned income credit. |
| `pre1987_gencr` | 1960-1986 | Through 1986 - general tax credit. |
| `pre1987_itemizes` | 1977-1986 | Through 1986 - 1 when the return itemizes, else 0. |
| `pre1987_pref` | 1960-2026 | Through 1986 - tax preference income, as the states read it. |
| `pre1987_pretax` | 1960-2026 | Through 1986 - the largest of the tax measures (regular, before credits, minimum tax, final), as some states read it. |
| `pre1987_taxbc` | 1960-2026 | Through 1986 - income tax before credits. |
| `pre1987_taxinc` | 1960-1986 | Through 1986 - taxable income. |
| `pre1987_twoded` | 1960-2026 | 1982-1986 - deduction for two-earner married couples. |
| `pre1987_zbr` | 1960-1986 | Through 1986 - zero bracket amount (the standard deduction built into the tax tables). |
| `qbi_deduction` | 1960-2026 | Qualified business income deduction (2018 on). |
| `rate_in` | 1987-2026 | EITC phase-in rate for the household's children. |
| `rate_out` | 1987-2026 | EITC phase-out rate for the household's children. |
| `recovery_rebate_credit` | 1960-2026 | Recovery rebate credit (2020-2021 Economic Impact Payments). |
| `reported_child_credit` | 1987-2026 | The nonrefundable child credit as TAXSIM reports it in its credit total. |
| `reported_nonrefundable_credits` | 1960-2026 | Nonrefundable credits as TAXSIM reports them. |
| `salt_capped` | 1960-2026 | State and local taxes deducted, after the cap from 2018. |
| `schedule_tax` | 1960-2026 | Tax from the rate schedule, before surtaxes and the capital gains rates. |
| `se_adjustment` | 1960-2026 | Deduction for half of self-employment tax. |
| `senior_deduction` | 1987-2026 | Deduction for taxpayers 65 or older (2025-2028). |
| `setax` | 1960-2026 | Self-employment tax as the income tax uses it (1987 on; 0 before). |
| `setax_qbi` | 1987-2026 | Self-employment tax on qualified business income, which reduces that income for the QBI deduction. |
| `setax_sstb` | 1987-2026 | Self-employment tax on income from specified service businesses, for the QBI deduction. |
| `social_security_earnings` | 1960-2026 | Earnings subject to the Social Security wage base. |
| `standard_deduction` | 1960-2026 | Standard deduction, including the additional amounts for age and blindness. |
| `state_sales_or_income_tax_ded` | 1960-2026 | State income tax (or sales tax) deducted on the federal return. |
| `tax_before_credits` | 1960-2026 | Income tax before credits, including the AMT. |
| `taxable_social_security` | 1960-2026 | Taxable Social Security benefits. |
| `telephone_excise_credit` | 1987-2026 | 2006 telephone excise tax refund. |
| `wages` | 1960-2026 | Wages of primary and spouse. |
| `zero_bracket_zeroed` | 1960-2026 | 1 on the forced-itemizing pass before 2024, when states may not use the federal standard deduction, else 0. |

## State worksheet

Set by the states whose law has the item; the years are those in which any state sets it.

| Name | Years | Meaning |
|---|---|---|
| `state_adjusted_gross_income` | 1977-2026 | State adjusted gross income. |
| `state_child_and_dependent_care_credit` | 1977-2026 | State child and dependent care credit. |
| `state_earned_income_tax_credit` | 1977-2026 | State earned income tax credit. |
| `state_exemptions` | 1977-2026 | State personal exemptions. |
| `state_itemized_deductions` | 1977-2026 | State itemized deductions. |
| `state_marginal_rate` | 1977-2026 | State statutory marginal rate on the last dollar of taxable income (a share, not percent). |
| `state_property_credit` | 1977-2026 | State property tax credit. |
| `state_standard_deduction` | 1977-2026 | State standard deduction. |
| `state_taxable_income` | 1977-2026 | State taxable income. |
| `state_total_credits` | 1977-2026 | State credits in total. |

## By state

### AL

| Name | Years | Meaning |
|---|---|---|
| `al_agi` | 1977-2026 | Alabama AGI - federal AGI with the federal-only adjustments added back, less exempt pensions. |
| `al_agimax` | 2007-2021 | Income at which the standard deduction reaches its minimum (2007-2021). |
| `al_agimin` | 2007-2021 | Income at which the standard deduction starts to phase down (2007-2021). |
| `al_capital_loss_excess` | 1977-2026 | Capital loss beyond the federal limit, which Alabama deducts in full. |
| `al_deduc` | 1977-2026 | Total deductions - the larger of standard and itemized, plus federal income tax. |
| `al_deduc_before_fedtax` | 1977-2026 | The larger of the standard and itemized deductions. |
| `al_dep_exemp` | 1977-2026 | Dependent exemptions. |
| `al_dividend_addback` | 1977-2026 | Federal dividend exclusion added back (through 1986). |
| `al_excess` | 2007-2021 | AGI above the start of the standard deduction phase-down (2007-2021). |
| `al_exemp` | 1977-2026 | Personal plus dependent exemptions. |
| `al_exemp_base` | 1977-2026 | Personal exemption for the filing status. |
| `al_fedtax` | 1977-2026 | Federal income tax deducted. |
| `al_fica_addback` | 1982-2026 | Payroll tax on wages that Alabama allows as an itemized deduction. |
| `al_regtax` | 1977-2026 | Alabama income tax. |
| `al_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `al_setax` | 1977-2026 | Self-employment tax. |
| `al_setax_addback` | 1977-2026 | Federal deduction for half of self-employment tax, added back. |
| `al_stat` | 1982-2026 | Tax on half of taxable income for joint returns (doubled for the total), or on all of it otherwise. |
| `al_stded` | 1977-2026 | Standard deduction. |
| `al_stmax` | 2007-2021 | Largest standard deduction, below the phase-down (2007-2021). |
| `al_stmin` | 2007-2021 | Smallest standard deduction, above the phase-down (2007-2021). |
| `al_taxable_ui` | 1977-2026 | Unemployment compensation taxed federally, which Alabama exempts. |
| `al_taxinc` | 1977-2026 | Taxable income. |
| `al_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `al_taxy` | 1982-2026 | Income the tax table is applied to - half of taxable income for joint returns. |
| `al_tga` | 2007-2021 | Standard deduction lost per dollar of AGI in the phase-down (2007-2021). |
| `al_twoded_addback` | 1977-2026 | Federal two-earner deduction added back (1982-1986). |
| `al_xitded` | 1977-2026 | Itemized deductions, including payroll taxes paid. |
| `al_xitded_base` | 1977-2026 | Itemized deductions before payroll taxes. |

### AK

| Name | Years | Meaning |
|---|---|---|
| `ak_flat_credit` | 1977-1979 | Flat tax credit per return, doubled for joint returns (1977-1979). |
| `ak_regtax` | 1977-1979 | Tax from the rate schedule. |
| `ak_stded` | 1977-1979 | Standard deduction. |
| `ak_taxinc` | 1977-1979 | Taxable income - federal AGI less the standard deduction. |

### AZ

| Name | Years | Meaning |
|---|---|---|
| `az_after_famcr` | 1977-2026 | Tax after the family and dependent credits. |
| `az_ag` | 1977-2026 | Arizona AGI, floored at 0. |
| `az_agi` | 1977-2026 | Arizona AGI - after the federal income tax deduction through 1989. |
| `az_agi_1` | 1977-2026 | Federal AGI with Arizona's additions and subtractions, before the federal tax deduction. |
| `az_childcare_ded` | 1977-1990 | Child care expenses deducted (through 1990). |
| `az_cphase` | 2019-2026 | Income at which the dependent credit starts to phase out (2019 on). |
| `az_credit` | 1977-2026 | Property tax credit or renter credit, whichever is larger. |
| `az_ctc` | 1977-2026 | Dependent tax credit after the phase-out (2019 on). |
| `az_ctc_raw` | 2019-2026 | Dependent tax credit before the phase-out. |
| `az_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `az_div_addback` | 1977-2026 | Federal dividend exclusion added back (through 1980). |
| `az_earncr` | 1977-2026 | Federal earned income credit, deducted with federal tax (through 1989). |
| `az_excise` | 1977-2026 | Excise tax credit for low-income households. |
| `az_exemp` | 1977-2026 | Personal, dependent and age exemptions. |
| `az_fagi` | 1995-2026 | Income limit for the family income tax credit. |
| `az_famcr` | 1977-2026 | Family income tax credit. |
| `az_famlim` | 1995-2026 | Most the family income tax credit can be. |
| `az_fedtax` | 1977-1989 | Federal income tax deducted (through 1989). |
| `az_household_income` | 1977-2026 | Household income, for the property tax credit. |
| `az_nchild` | 1977-2026 | Dependents counted for exemptions. |
| `az_phas` | 1991-2017 | Income at which itemized deductions start to be limited (1991-2017). |
| `az_raw_itemized` | 1977-2026 | Property tax, other taxes and mortgage interest. |
| `az_reduce_raw` | 1991-2017 | Reduction of itemized deductions for high income, before the share applied. |
| `az_regtax` | 1977-2026 | Tax from the rate schedule. |
| `az_rich` | 1977-2026 | 1 for joint and head of household returns, which use the higher brackets, else 0. |
| `az_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `az_stat` | 2019-2026 | Tax on half of taxable income for joint and head of household returns (2019 on). |
| `az_stded` | 1977-2026 | Standard deduction. |
| `az_taxinc` | 1977-2026 | Taxable income. |
| `az_taxy` | 2019-2026 | Income the tax table is applied to - half of taxable income for joint and head of household returns. |
| `az_twoded_addback` | 1977-2026 | Federal two-earner deduction added back. |
| `az_txp` | 1977-2026 | Taxpayers counted for exemptions - 2 for head of household. |
| `az_txp_raw` | 1977-2026 | Number of taxpayers (1 or 2). |
| `az_xitded` | 1977-2026 | Itemized deductions allowed. |
| `az_xitded_base` | 1991-2026 | Itemized deductions before the high-income limitation. |

### AR

| Name | Years | Meaning |
|---|---|---|
| `ar_ag` | 1977-2026 | Arkansas AGI, floored at 0. |
| `ar_agi` | 1977-2026 | Arkansas gross income - wages, dividends, interest, capital gains, business, pension and Schedule E income, less exempt pensions. |
| `ar_agi_higher_earner` | 1977-2026 | The higher earner's share of Arkansas income, for spouses filing separately on one return. |
| `ar_agi_lower_earner` | 1977-2026 | The lower earner's share of Arkansas income. |
| `ar_business` | 1977-2026 | Business and professional income of both spouses. |
| `ar_capgn` | 1977-2026 | Capital gain included in income (the taxable share of long-term gains from 1999). |
| `ar_chcr` | 1977-2026 | Child and dependent care credit. |
| `ar_credit` | 1977-2026 | Credits subtracted from tax - child care, personal and other credits. |
| `ar_dedh` | 1977-2026 | The higher earner's deduction - half the standard deduction or their share of itemized deductions. |
| `ar_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `ar_dedw` | 1977-2026 | The lower earner's deduction. |
| `ar_gcred` | 1977-2026 | Personal tax credits for taxpayers, dependents and age. |
| `ar_low_income_eligible` | 1977-2026 | 1 when the low-income tax tables can apply (not married filing separately), else 0. |
| `ar_override` | 1991-2021 | Tax from the low-income tax tables where they apply, else 0 (1991-2021). |
| `ar_phas` | 1991-2009, 2013-2017 | Income at which itemized deductions start to be limited. |
| `ar_reduce` | 1991-2017 | Reduction of itemized deductions for high income. |
| `ar_schede` | 1977-2026 | Schedule E income - other property income and S corporation income. |
| `ar_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `ar_statax` | 1977-2026 | Tax before credits, after the low-income tables and the capital gains credit. |
| `ar_statutory_extra_credit` | 1977-2026 | Other income-tested credits (tax relief credits) under the law of the year. |
| `ar_stded` | 1977-2026 | Standard deduction. |
| `ar_taxinc` | 1977-2026 | Taxable income. |
| `ar_taxinh` | 1977-2026 | The higher earner's taxable income on a split joint return. |
| `ar_taxinw` | 1977-2026 | The lower earner's taxable income on a split joint return. |
| `ar_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `ar_work` | 1977-2026 | Working taxpayer credit (through the 1980s). |
| `ar_xitded` | 1977-2026 | Itemized deductions allowed. |
| `ar_xitded_base` | 1977-2026 | Itemized deductions before the high-income limitation. |
| `ar_xitdh` | 1977-2026 | The higher earner's share of itemized deductions. |
| `ar_xitdw` | 1977-2026 | The lower earner's share of itemized deductions. |

### CA

| Name | Years | Meaning |
|---|---|---|
| `ca_agi` | 1977-2026 | California AGI. |
| `ca_ajnt` | 1977-2026 | 2 for joint returns, which are taxed as twice the tax on half the income, else 1. |
| `ca_amt` | 1977-2026 | Alternative minimum tax (1987 on). |
| `ca_cg` | 1977-1986 | Capital gain included in income (through 1986). |
| `ca_chcr` | 1977-2026 | Child and dependent care credit. |
| `ca_deduc` | 1977-2026 | Deduction taken - the larger of standard and itemized (1982-1986 the itemized excess over the standard). |
| `ca_earncr` | 1977-2026 | California earned income tax credit. |
| `ca_excrd` | 1977-2026 | Exemption credits for taxpayers, age and dependents, after the phase-out. |
| `ca_gross_se` | 1977-1986 | Self-employment income of both spouses (through 1986). |
| `ca_hoh` | 1977-2026 | 1 for head of household returns, else 0. |
| `ca_household_income` | 1977-2026 | Household income, for the low-income credit. |
| `ca_lowcr` | 1977-2026 | Low-income credit. |
| `ca_noncr` | 1977-2026 | Nonrefundable credits - exemption credits plus the low-income credit. |
| `ca_phaded2` | 1991-2026 | Income at which exemption credits start to phase out. |
| `ca_rcred` | 1977-2026 | Renter's credit. |
| `ca_reduce` | 1987-2026 | Reduction of itemized deductions for high income (1987 on). |
| `ca_regtax` | 1977-2026 | Tax from the rate schedule. |
| `ca_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `ca_setax` | 1977-2026 | Self-employment tax. |
| `ca_statax` | 1977-2026 | Tax after credits and the AMT, before the EITC and young child credit. |
| `ca_stded` | 1977-2026 | Standard deduction. |
| `ca_subtra` | 1987-2026 | Subtractions from federal AGI - unemployment compensation and Social Security (1987 on). |
| `ca_taxinc` | 1977-2026 | Taxable income. |
| `ca_totinc` | 1977-1986 | Total income built from its parts (through 1986). |
| `ca_txp` | 1977-2026 | Taxpayers counted for the standard deduction - 2 for head of household. |
| `ca_txp_raw` | 1977-2026 | Number of taxpayers (1 or 2). |
| `ca_xitded` | 1977-2026 | Itemized deductions allowed. |
| `ca_xitded_base` | 1987-2026 | Itemized deductions before the high-income limitation (1987 on). |
| `ca_young` | 1977-2026 | Young child tax credit. |

### CO

| Name | Years | Meaning |
|---|---|---|
| `co_ag` | 1977-1986 | Colorado AGI, floored at 0 (through 1986). |
| `co_agi` | 1977-2026 | Colorado AGI (federal AGI from 1987). |
| `co_agi_1` | 1977-1986 | Colorado AGI before the pension exclusion (through 1986). |
| `co_altax` | 1987-2026 | Alternative minimum tax at Colorado's flat rate on the federal AMT base (1987 on). |
| `co_amt` | 1977-2026 | Minimum tax as a separate figure; always 0 (it is part of the tax). |
| `co_chcr` | 1977-2026 | Child and dependent care credit. |
| `co_deduc` | 1977-1986 | The larger of the standard and itemized deductions (through 1986). |
| `co_earncr` | 1977-2026 | Colorado earned income tax credit. |
| `co_exemp` | 1977-1986 | Personal exemptions (through 1986). |
| `co_exemps` | 1977-2026 | Number of exemptions - taxpayers, dependents and age. |
| `co_fedded` | 1977-1986 | Federal income tax deducted (through 1986). |
| `co_foodcr` | 1977-2026 | Food sales tax credit. |
| `co_fuelcr` | 1977-2026 | Heating fuel credit for taxpayers 65 or older. |
| `co_household_income` | 1977-2026 | Household income, for the property tax and heating credits. |
| `co_pension_exclusion` | 1977-2026 | Pension and Social Security subtraction. |
| `co_propcr` | 1977-2026 | Property tax credit for taxpayers 65 or older. |
| `co_salesrefund` | 1977-2026 | Sales tax refund (TABOR refund) and senior housing credit. |
| `co_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `co_statax` | 1977-2026 | Tax after the nonrefundable credits, before refundable credits. |
| `co_stded` | 1977-1986 | Standard deduction (through 1986). |
| `co_taxinc` | 1977-2026 | Taxable income. |
| `co_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `co_xitded` | 1977-1986 | Itemized deductions (through 1986). |

### CT

| Name | Years | Meaning |
|---|---|---|
| `ct_agi` | 1977-2026 | Connecticut AGI - federal AGI less the pension deduction and exempt Social Security. |
| `ct_amcred` | 1977-2026 | Minimum tax credit allowed, when there is federal AMT. |
| `ct_amt` | 1993-2026 | Net minimum tax added, when there is federal AMT (1993 on). |
| `ct_amt_final` | 2013-2026 | Minimum tax before the test for federal AMT (2013 on). |
| `ct_cgtax` | 1977-2026 | Tax on capital gains (through 1990 the capital gains tax; 0 under the brackets). |
| `ct_credp` | 1991-2026 | Personal tax credit, as a share of tax (1991 on). |
| `ct_divtax` | 1977-2026 | Tax on dividends and interest (through 1990). |
| `ct_earncr` | 1977-2026 | Connecticut earned income tax credit. |
| `ct_exemp` | 1977-2026 | Personal exemption after the phase-out. |
| `ct_household_income` | 1977-2026 | Household income. |
| `ct_inctax` | 1991-2026 | Income tax after the personal credit (1991 on). |
| `ct_pcred` | 1977-2026 | Property tax credit. |
| `ct_rich` | 1977-2026 | 1 for joint and head of household returns, else 0. |
| `ct_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `ct_statax` | 1977-2026 | Tax after the minimum tax and property tax credit, before the EITC. |
| `ct_taxinc` | 1977-2026 | Taxable income. |
| `ct_tmt` | 2013-2026 | Federal tentative minimum tax, rebuilt for Connecticut's minimum tax (2013 on). |
| `ct_tmt_base` | 2013-2026 | Federal AMT income less the exemption (2013 on). |
| `ct_tmt_income` | 2013-2026 | Federal AMT income, with the separate-return addback (2013 on). |
| `ct_tmt_ltg` | 2013-2026 | Long-term gains taxed at capital gains rates under the AMT (2013 on). |
| `ct_tmt_regular_ordinary` | 2013-2026 | Ordinary taxable income under the regular tax (2013 on). |
| `ct_xln11` | 1993-2026 | Minimum tax income less the exemption. |
| `ct_xln12` | 1993-2026 | Tentative minimum tax on that income. |
| `ct_xprefs` | 1993-2026 | Minimum tax income, with the separate-return adjustment. |
| `ct_xprefs_raw` | 1993-2026 | Minimum tax income - AGI less mortgage interest for itemizers. |
| `ct_xtax` | 1991-2026 | Tax from the rate schedule, with the add-back and recapture (1991 on). |

### DE

| Name | Years | Meaning |
|---|---|---|
| `de_agi` | 1977-2026 | Delaware AGI - federal AGI less taxable Social Security and the pension exclusion. |
| `de_agi_higher_earner` | 1977-1995 | The higher earner's share of AGI, for the joint-return split (through 1995). |
| `de_agi_lower_earner` | 1977-1995 | The lower earner's share of AGI (through 1995). |
| `de_agi_pre` | 1996-2026 | AGI before the pension exclusions (1996 on). |
| `de_chcr` | 1977-2026 | Child and dependent care credit. |
| `de_credit` | 1977-2026 | Child care credit plus personal credits. |
| `de_dedh` | 1977-2026 | The higher earner's deduction on a split joint return. |
| `de_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `de_dedw` | 1977-2026 | The lower earner's deduction. |
| `de_earncr` | 1977-2026 | Delaware earned income tax credit. |
| `de_exemp` | 1977-2026 | Personal exemptions (through 1995). |
| `de_exemps_raw` | 1977-2026 | Federal exemption count. |
| `de_num` | 1977-2026 | Exemptions counted for personal credits. |
| `de_pecred` | 1977-2026 | Personal credits (1996 on). |
| `de_raw_itemized` | 1977-2026 | Itemized deductions before removing state income tax. |
| `de_retdeds` | 1996-2026 | The spouse's pension exclusion (1996 on). |
| `de_retdedt` | 1996-2026 | The taxpayer's pension exclusion (1996 on). |
| `de_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `de_statax` | 1977-2026 | Delaware income tax after credits. |
| `de_stded` | 1977-2026 | Standard deduction. |
| `de_taxinc` | 1977-2026 | Taxable income. |
| `de_taxinh` | 1977-2026 | The higher earner's taxable income on a split joint return. |
| `de_taxinw` | 1977-2026 | The lower earner's taxable income. |
| `de_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `de_xitded` | 1977-2026 | Itemized deductions allowed. |
| `de_xitded_base` | 1977-2026 | Itemized deductions before the high-income limitation. |

### DC

| Name | Years | Meaning |
|---|---|---|
| `dc_agi` | 1977-2026 | District of Columbia AGI. |
| `dc_agi_higher_earner` | 1977-2026 | The higher earner's share of AGI, for the joint-return split. |
| `dc_agi_lower_earner` | 1977-2026 | The lower earner's share of AGI. |
| `dc_chcr` | 1977-2026 | Child and dependent care credit. |
| `dc_credit` | 1977-2026 | Credits - child care, the EITC or low-income credit taken, and the property tax credit. |
| `dc_dedh` | 1977-2026 | The higher earner's share of the deduction. |
| `dc_deduc` | 1977-2026 | Deduction taken - itemized when itemizing federally, else standard. |
| `dc_dedw` | 1977-2026 | The lower earner's share of the deduction. |
| `dc_earncr` | 1977-2026 | D.C. earned income tax credit. |
| `dc_exemp` | 1977-2026 | Personal exemptions after the phase-out. |
| `dc_exemph` | 1977-2026 | The higher earner's share of exemptions. |
| `dc_exempw` | 1977-2026 | The lower earner's share of exemptions. |
| `dc_household_income` | 1977-2026 | Household income, for the property tax credit. |
| `dc_num` | 1977-2026 | Number of exemptions - taxpayers, dependents and age. |
| `dc_pcred` | 1977-2026 | Property tax credit (Schedule H). |
| `dc_raw_itemized` | 1977-2026 | Itemized deductions before removing state income tax. |
| `dc_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `dc_statax` | 1977-2026 | D.C. income tax after all credits. |
| `dc_stded` | 1977-2026 | Standard deduction. |
| `dc_taxinc` | 1977-2026 | Taxable income. |
| `dc_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `dc_taxyh` | 1977-2026 | The higher earner's taxable income, for the joint-return split. |
| `dc_taxyw` | 1977-2026 | The lower earner's taxable income. |
| `dc_xitded` | 1977-2026 | Itemized deductions allowed. |
| `dc_ycr` | 1977-2026 | Low-income credit. |

### GA

| Name | Years | Meaning |
|---|---|---|
| `ga_agi` | 1977-2026 | Georgia AGI - federal AGI with state adjustments, less the retirement exclusion and taxable Social Security. |
| `ga_chcr` | 1977-2026 | Child and dependent care credit. |
| `ga_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `ga_exemp` | 1977-2026 | Personal, dependent and age exemptions. |
| `ga_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `ga_statax` | 1977-2026 | Tax, after the child care, low-income and other credits. |
| `ga_stded` | 1977-2026 | Standard deduction. |
| `ga_taxinc` | 1977-2026 | Taxable income. |
| `ga_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `ga_xitded` | 1977-2026 | Itemized deductions, less state income or sales tax, when the return itemizes federally. |
| `ga_ycred` | 1977-2026 | Low-income credit. |
| `state_tax_before_credits` | 1977-2026 | Tax before credits, which limits the one-time rebate. |

### HI

| Name | Years | Meaning |
|---|---|---|
| `hi_agi` | 1977-2026 | Hawaii AGI - federal AGI less taxable Social Security and unemployment. |
| `hi_chcr` | 1977-2026 | Child and dependent care credit. |
| `hi_credit` | 1977-2026 | Total of the general, renter, excise, food, child care and low-income credits. |
| `hi_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `hi_earncr` | 1977-2026 | Earned income credit - a share of the federal EITC. |
| `hi_exc` | 1977-2026 | Excise tax (food/excise) credit from the AGI table. |
| `hi_exema` | 1977-2026 | Exemptions before the high-income phase-out. |
| `hi_exemp` | 1977-2026 | Personal, dependent and age exemptions allowed. |
| `hi_foodcr` | 1977-2026 | Food tax credit per exemption. |
| `hi_gencr` | 1977-2026 | General income tax credit. |
| `hi_lowcr` | 1977-2026 | Low-income household credit. |
| `hi_raw_itemized` | 1977-2026 | Property tax, mortgage interest and other itemized deductions, before limits. |
| `hi_rcred` | 1977-2026 | Renter credit. |
| `hi_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `hi_statax` | 1977-2026 | Tax after credits and the earned income credit. |
| `hi_stded` | 1977-2026 | Standard deduction. |
| `hi_taxinc` | 1977-2026 | Taxable income. |
| `hi_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `hi_taxycg` | 1977-2026 | Capital gain part of taxable income, taxed at the capital gains rate. |
| `hi_taxyng` | 1977-2026 | Ordinary (non-gain) part of taxable income for the capital gains alternative tax. |
| `hi_xitded` | 1977-2026 | Itemized deductions allowed. |

### ID

| Name | Years | Meaning |
|---|---|---|
| `id_agi` | 1977-2026 | Idaho AGI - federal AGI less taxable Social Security and other subtractions. |
| `id_credit` | 1977-2026 | Child tax credit plus grocery credit. |
| `id_ctcred` | 1977-2026 | Child tax credit. |
| `id_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `id_exemp` | 1977-2026 | The federal personal exemption amount. |
| `id_grcred` | 1977-2026 | Grocery credit per exemption, plus the aged amount. |
| `id_household_income` | 1977-2026 | Household income, used for the permanent building fund tax. |
| `id_raw_itemized` | 1977-2026 | Property tax, mortgage interest and other itemized deductions, before limits. |
| `id_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `id_statax` | 1977-2026 | Tax after credits and the permanent building fund tax. |
| `id_stded` | 1977-2026 | Standard deduction. |
| `id_taxinc` | 1977-2026 | Taxable income. |
| `id_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `id_xitded` | 1977-2026 | Itemized deductions, less state income or sales tax. |
| `id_xitded_detail` | 1977-2026 | Itemized deductions as reported in the detail output. |

### IL

| Name | Years | Meaning |
|---|---|---|
| `il_agi` | 1977-2026 | Illinois base income - federal AGI with add-backs, less exempt retirement income. |
| `il_capgains_addback` | 1977-2026 | Through 1986 - the federal capital gains deduction, added back. |
| `il_dividend_addback` | 1977-2026 | The federal dividend exclusion, added back. |
| `il_eitc` | 1977-2026 | Earned income credit allowed. |
| `il_eitc_ceiling` | 2000-2002 | 2000-2002 - the cap on the earned income credit (the tax after the property tax credit). |
| `il_eitc_raw` | 2000-2026 | Earned income credit before any cap - a share of the federal EITC. |
| `il_exemps` | 1977-2026 | Number of exemptions. |
| `il_exemption` | 1977-2026 | Exemption amount (zero above the income limit in years with one). |
| `il_income_cap_multiplier` | 1991-2026 | Number of taxpayers, multiplying the property tax credit income limit. |
| `il_property_tax_credit` | 1977-2026 | Property tax credit. |
| `il_proptax` | 1977-2026 | Property tax paid. |
| `il_ptax_deduction` | 1977-2026 | Property tax deduction (years it was a deduction). |
| `il_tax_after_eitc` | 1977-2026 | Tax after the property tax, earned income and child credits and any rebate. |
| `il_tax_after_property_credit` | 1977-2026 | Tax after the property tax credit. |
| `il_tax_before_credits` | 1977-2026 | Flat-rate tax on taxable income. |
| `il_taxinc` | 1977-2026 | Taxable income. |

### IN

| Name | Years | Meaning |
|---|---|---|
| `in_agi` | 1977-2026 | Indiana AGI - federal AGI less taxable Social Security and the unemployment deduction. |
| `in_credit` | 1977-2026 | Property tax, elderly and earned income credits. |
| `in_deduc` | 1977-2026 | Renter, homeowner property tax and low-income deductions. |
| `in_exemp` | 1977-2026 | Personal, dependent and age exemptions. |
| `in_household_income` | 1977-2026 | Household income, used for the property and elderly credits. |
| `in_refund_cr` | 1977-2026 | Automatic taxpayer refund credit, paid when there is tax. |
| `in_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `in_statax` | 1977-2026 | Tax after credits. |
| `in_taxinc` | 1977-2026 | Taxable income. |
| `in_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `in_untax` | 1977-2026 | Unemployment compensation taxable federally. |

### IA

| Name | Years | Meaning |
|---|---|---|
| `ia_addph` | 1977-2026 | The Social Security benefits added back in years that taxed half of them. |
| `ia_agi` | 1977-2026 | Iowa net income - federal AGI with half the self-employment tax added back, less exclusions. |
| `ia_agi_higher_earner` | 1977-2026 | The higher earner's income on a split joint return. |
| `ia_agi_lower_earner` | 1977-2026 | The lower earner's income on a split joint return. |
| `ia_chcr` | 1977-2026 | Child and dependent care credit. |
| `ia_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `ia_earncr` | 1977-2026 | Earned income credit - a share of the federal EITC. |
| `ia_gcred` | 1977-2026 | Personal exemption credit for taxpayers, dependents and the aged. |
| `ia_penexc` | 1977-2026 | Pension exclusion. |
| `ia_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `ia_sepcmb` | 2019-2026 | 1 when married filing separately on a combined return gives less tax than joint. |
| `ia_setax` | 1977-2026 | Self-employment tax. |
| `ia_statax` | 1977-2026 | Tax before credits. |
| `ia_stath` | 2019-2026 | The higher earner's tax when filing separately on a combined return. |
| `ia_statj` | 1987-2026 | Tax on the joint return. |
| `ia_statw` | 2019-2026 | The lower earner's tax when filing separately on a combined return. |
| `ia_stded` | 1977-2026 | Standard deduction. |
| `ia_taxbc_detail` | 1977-2026 | Tax before credits as the reported total credits are measured. |
| `ia_taxinc` | 1977-2026 | Taxable income - after the federal tax and business income deductions and the standard or itemized deduction. |
| `ia_taxinh` | 1977-2026 | The higher earner's taxable income on a split joint return. |
| `ia_taxinw` | 1977-2026 | The lower earner's taxable income on a split joint return. |
| `ia_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `ia_xitded` | 1977-2026 | Itemized deductions, less state income or sales tax. |
| `ia_yad` | 1977-2026 | Income after the federal tax and business income deductions, before the standard or itemized deduction. |

### KS

| Name | Years | Meaning |
|---|---|---|
| `ks_agi` | 1977-2026 | Kansas AGI - federal AGI with state adjustments. |
| `ks_chcr` | 1977-2026 | Child and dependent care credit. |
| `ks_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `ks_earncr` | 1977-2026 | Earned income credit - a share of the federal EITC. |
| `ks_exemp` | 1977-2026 | Personal and dependent exemptions. |
| `ks_fd` | 1977-2026 | Food sales tax refund. |
| `ks_household_income` | 1977-2026 | Household income, used for the homestead and food refunds. |
| `ks_pcred` | 1977-2026 | Homestead property tax refund. |
| `ks_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `ks_setax` | 1977-2026 | Self-employment tax. |
| `ks_statax` | 1977-2026 | Tax before credits. |
| `ks_stded` | 1977-2026 | Standard deduction. |
| `ks_taxinc` | 1977-2026 | Taxable income, after the federal income tax deduction in years with one. |
| `ks_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `ks_xitded` | 1977-2026 | Itemized deductions allowed. |

### KY

| Name | Years | Meaning |
|---|---|---|
| `ky_agi` | 1977-2026 | Kentucky AGI - federal AGI with state adjustments and the pension exclusion. |
| `ky_ccc` | 1977-2026 | The federal child and dependent care credit. |
| `ky_chcr` | 1977-2026 | Child and dependent care credit - a share of the federal credit. |
| `ky_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `ky_famcr` | 1977-2026 | Family size tax credit - a share of tax by income relative to the poverty level. |
| `ky_gapcr` | 1977-2026 | Income gap credit. |
| `ky_gcred` | 1977-2026 | Personal tax credit per person, plus the aged amount. |
| `ky_lowcrd` | 1977-2026 | Low-income credit - a share of the tax. |
| `ky_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `ky_setax` | 1977-2026 | Self-employment tax. |
| `ky_statax` | 1977-2026 | Tax after credits. |
| `ky_stded` | 1977-2026 | Standard deduction. |
| `ky_taxinc` | 1977-2026 | Taxable income. |
| `ky_taxinh` | 1977-2026 | The higher earner's taxable income on a split joint return. |
| `ky_taxinw` | 1977-2026 | The lower earner's taxable income on a split joint return. |
| `ky_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `ky_xitded` | 1977-2026 | Itemized deductions allowed. |

### LA

| Name | Years | Meaning |
|---|---|---|
| `la_agi` | 1977-2026 | Louisiana AGI - federal AGI less state subtractions. |
| `la_deduc` | 1977-2026 | Excess federal itemized deductions allowed. |
| `la_exemp` | 1977-2026 | Combined standard deduction and personal exemption, plus dependent and age exemptions. |
| `la_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `la_statax` | 1977-2026 | Tax before credits. |
| `la_taxinc` | 1977-2026 | Taxable income, after the federal income tax deduction. |
| `la_txp` | 1977-2026 | 2 for joint and head of household returns, else 1. |

### ME

| Name | Years | Meaning |
|---|---|---|
| `me_agi` | 1977-2026 | Maine AGI - federal AGI with state adjustments. |
| `me_chcr` | 1977-2026 | Child and dependent care credit, nonrefundable part. |
| `me_chcrr` | 1977-2026 | Child and dependent care credit, refundable part. |
| `me_credit` | 1977-2026 | Nonrefundable credits - child care, dependent, per-exemption and other credits. |
| `me_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `me_earncr` | 1977-2026 | Earned income credit - a share of the federal EITC. |
| `me_exemp` | 1977-2026 | Personal and dependent exemptions. |
| `me_household_income` | 1977-2026 | Household income, used for the property tax credits. |
| `me_pcred` | 1977-2026 | 1977-1988 - property tax credit for taxpayers 65 or older. |
| `me_ptfc` | 1977-2026 | Property tax fairness credit (refundable). |
| `me_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `me_setax` | 1977-2026 | Self-employment tax. |
| `me_statax` | 1977-2026 | Tax before credits. |
| `me_stded` | 1977-2026 | Standard deduction. |
| `me_stfc` | 1977-2026 | Sales tax fairness credit (refundable). |
| `me_taxinc` | 1977-2026 | Taxable income. |
| `me_total_income` | 1977-2026 | Federal AGI plus half the self-employment tax. |
| `me_txp` | 1977-2026 | 2 for joint returns, else 1. |
| `me_xitded` | 1977-2026 | Itemized deductions allowed. |

### MD

| Name | Years | Meaning |
|---|---|---|
| `md_agi` | 1977-2026 | Maryland AGI - federal AGI less the child care and pension subtractions. |
| `md_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `md_exemp` | 1977-2026 | Personal, dependent and age exemptions. |
| `md_pretax` | 1977-2026 | Tax after the earned income credit, floored at 0. |
| `md_senior_credit` | 2022-2026 | Senior tax credit, up to the tax. |
| `md_sep` | 1977-2026 | 2 for married filing separately, else 1. |
| `md_statax` | 1977-2026 | Tax after credits. |
| `md_stded` | 1977-2026 | Standard deduction - a share of AGI between a floor and a ceiling. |
| `md_taxbc` | 1977-2026 | Tax before credits. |
| `md_taxinc` | 1977-2026 | Taxable income. |
| `md_taxpayers` | 1977-2026 | Number of taxpayers (1 or 2). |
| `md_txpded` | 1977-2026 | Taxpayers plus 1 for head of household, the multiplier for the standard deduction limits. |
| `md_xitded` | 1977-2026 | Itemized deductions, less state and local tax. |

### MA

| Name | Years | Meaning |
|---|---|---|
| `ma_c183` | 1977-2026 | The primary earner's Social Security and Medicare tax, for the payroll tax deduction. |
| `ma_c183_spouse` | 1977-2026 | The spouse's Social Security and Medicare tax, for the payroll tax deduction. |
| `ma_schede` | 1977-2026 | Federal Schedule E income - other property income plus S corporation income. |
| `ma_setax` | 1977-2026 | Self-employment tax. |
| `ma_untax` | 1977-2026 | Unemployment compensation taxable federally. |

### MI

| Name | Years | Meaning |
|---|---|---|
| `mi_household_income` | 1977-2026 | Household income for the homestead property tax credit (deflated in projected years). |
| `mi_household_income_undeflated` | 1977-2026 | Household income for the homestead credit, before deflation. |
| `mi_setax` | 1977-2026 | Self-employment tax. |

### MN

| Name | Years | Meaning |
|---|---|---|
| `mn_agi` | 1977-2026 | Minnesota income before the federal tax deduction - federal AGI with state adjustments. |
| `mn_agi_after_fedtax` | 1977-2026 | Minnesota income after the federal income tax deduction (years with one). |
| `mn_business` | 1977-2026 | Business income, counted in earnings for the marriage credit. |
| `mn_chcr` | 1977-2026 | Child and dependent care credit. |
| `mn_credit` | 1977-2026 | Nonrefundable credits - personal, elderly, low-income and marriage credits. |
| `mn_exemp` | 1977-2026 | Personal and dependent exemptions. |
| `mn_fed_agi` | 1977-2026 | Federal AGI as Minnesota uses it. |
| `mn_fedtax` | 1977-2026 | Federal income tax deducted (years with the deduction). |
| `mn_household_income` | 1977-2026 | Household income. |
| `mn_pcred` | 1977-2026 | Property tax refund. |
| `mn_refund_income` | 1989-2026 | Household income for the property tax refund - federal AGI plus nontaxable Social Security, losses added back. |
| `mn_regular_tax` | 1977-2026 | Tax from the rate schedule. |
| `mn_setax` | 1977-2026 | Self-employment tax. |
| `mn_stded` | 1977-2026 | Standard deduction. |
| `mn_tax_after_amt` | 1977-2026 | Tax after adding the Minnesota alternative minimum tax. |
| `mn_taxinc` | 1977-2026 | Taxable income. |
| `mn_work` | 1977-2026 | Working family credit. |
| `mn_xitded` | 1977-2026 | Itemized deductions allowed. |

### MS

| Name | Years | Meaning |
|---|---|---|
| `ms_agi` | 1977-2026 | Mississippi gross income less adjustments. |
| `ms_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `ms_divexc` | 1977-2026 | The federal dividend exclusion, added back. |
| `ms_exemp` | 1977-2026 | Personal, dependent and age exemptions. |
| `ms_setax` | 1977-2026 | Self-employment tax. |
| `ms_stded` | 1977-2026 | Standard deduction. |
| `ms_table_tax` | 1977-2026 | Tax from the rate schedule. |
| `ms_taxinc` | 1977-2026 | Taxable income. |
| `ms_xitded` | 1977-2026 | Itemized deductions allowed. |

### MO

| Name | Years | Meaning |
|---|---|---|
| `mo_deduc` | 1977-2026 | The standard deduction, or itemized deductions when the return itemizes federally and they are larger. |
| `mo_exemp` | 1977-2026 | Personal and dependent exemptions. |
| `mo_fedtax` | 1977-2026 | Federal income tax deducted, within the cap. |
| `mo_household_income` | 1977-2026 | Household income, used for the property tax credit. |
| `mo_setax` | 1977-2026 | Self-employment tax. |
| `mo_taxinc` | 1977-2026 | Taxable income. |
| `mo_taxinc_h` | 1977-2026 | The higher earner's share of taxable income on a joint return. |
| `mo_taxinc_w` | 1977-2026 | The lower earner's share of taxable income on a joint return. |

### MT

| Name | Years | Meaning |
|---|---|---|
| `mt_agi` | 1977-2026 | Montana AGI - federal AGI with state adjustments and Montana's taxable Social Security. |
| `mt_capgn` | 1977-2026 | Net capital gain, with losses limited as federally. |
| `mt_half_setax` | 1977-2026 | Half the self-employment tax. |
| `mt_household_income_undeflated` | 1977-2026 | Household income for the elderly homeowner/renter credit, before deflation. |
| `mt_stded` | 1977-2026 | Standard deduction. |
| `mt_table_tax` | 1977-2026 | Tax from the rate schedule (the two-rate ordinary and capital gain tax from 2024). |
| `mt_tax` | 1977-2026 | Tax including the surtax in years with one. |
| `mt_taxinc` | 1977-2026 | Taxable income. |
| `mt_ui` | 1977-2026 | Unemployment compensation. |
| `mt_xitded` | 1977-2026 | Itemized deductions allowed. |

### NE

| Name | Years | Meaning |
|---|---|---|
| `ne_rt` | 1993-2026 | Marginal rate from the rate schedule. |
| `ne_table_tax` | 1993-2026 | Tax from the rate schedule. |
| `ne_tax_before_credits` | 1977-2026 | Tax before credits. |
| `ne_taxinc` | 1987-2026 | Taxable income. |

### NH

| Name | Years | Meaning |
|---|---|---|
| `nh_income` | 1977-2026 | Interest and dividends subject to the interest and dividends tax. |

### NJ

| Name | Years | Meaning |
|---|---|---|
| `nj_agi` | 1977-2026 | New Jersey gross income. |
| `nj_capgn` | 1977-2026 | Net capital gain. |
| `nj_dividends` | 1977-2026 | Dividends. |
| `nj_household_income_undeflated` | 1977-2026 | Household income for the property tax credit, before deflation. |
| `nj_schede` | 1977-2026 | Federal Schedule E income - other property income plus S corporation income. |
| `nj_tax` | 1977-2026 | Tax before credits (0 at or below the filing threshold). |
| `nj_taxinc` | 1977-2026 | Taxable income before the property tax deduction. |
| `nj_taxinc_final` | 1977-2026 | Taxable income (0 at or below the filing threshold). |
| `nj_taxinc_property` | 1996-2026 | Taxable income after the property tax deduction. |

### NM

| Name | Years | Meaning |
|---|---|---|
| `nm_agi` | 1977-2026 | New Mexico income - federal AGI with state adjustments. |
| `nm_business` | 1977-2026 | Positive business, professional and S corporation income. |
| `nm_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `nm_fed_agi` | 1977-2026 | Federal AGI as New Mexico uses it. |
| `nm_household_income` | 1977-2026 | Household income. |
| `nm_modagi` | 1977-2026 | Modified gross income for the low-income rebates - all income including Social Security. |
| `nm_stded` | 1977-2026 | Standard deduction. |
| `nm_table_tax` | 1977-2026 | Tax from the rate schedule. |
| `nm_taxinc` | 1977-2026 | Taxable income, after the elderly, dependent and other deductions. |
| `nm_xitded` | 1977-2026 | Itemized deductions allowed. |

### NY

| Name | Years | Meaning |
|---|---|---|
| `ny_after_child_care` | 1977-2026 | Tax after the household and child care credits. |
| `ny_after_credits` | 1977-2026 | Tax after nonrefundable credits, plus the minimum income tax. |
| `ny_after_household` | 1977-2026 | Tax after the household credit. |
| `ny_agi` | 1977-2026 | New York AGI - federal AGI with state adjustments, less exempt pensions and Social Security. |
| `ny_agieic` | 1977-2026 | New York AGI before the pension and Social Security subtractions, used for the earned income credit. |
| `ny_before_relief` | 1977-2026 | Tax after the refundable earned income, Empire State child and property tax credits. |
| `ny_capgn` | 1977-2026 | Net capital gain. |
| `ny_chcr` | 1977-2026 | Child and dependent care credit. |
| `ny_chcr1` | 2018-2024 | 2018-2024 - the federal refundable child credit as computed for the Empire State child credit. |
| `ny_ctcred` | 2018-2024 | 2018-2024 - the federal nonrefundable child credit as computed for the Empire State child credit. |
| `ny_deduc` | 1977-2026 | The larger of the standard and itemized deductions. |
| `ny_dividends` | 1977-2026 | Dividends. |
| `ny_eitc` | 2020-2026 | The federal earned income credit New York matches. |
| `ny_exemp` | 1977-2026 | Dependent exemptions. |
| `ny_famded` | 1977-2026 | Family adjustment for married couples (years it existed). |
| `ny_fed_agi` | 1977-2026 | Federal AGI as New York uses it. |
| `ny_hcred` | 1977-2026 | Household credit. |
| `ny_hcred_taken` | 1977-2026 | Household credit taken (limited to the tax). |
| `ny_household_income_undeflated` | 1977-2026 | Household income for the real property tax credit, before deflation. |
| `ny_pcred` | 1977-2026 | Real property tax credit. |
| `ny_precrd` | 2018-2024 | 2018-2024 - the federal child tax credit, per child less the phase-out, for the Empire State child credit. |
| `ny_reald` | 1977-2026 | 1979 - real property tax deduction for taxpayers 65 or older. |
| `ny_recaptured` | 1977-2026 | Tax after the recapture of the lower brackets' benefit at high incomes. |
| `ny_rt` | 1977-2026 | Marginal rate from the rate schedule. |
| `ny_stded` | 1977-2026 | Standard deduction. |
| `ny_table_tax` | 1977-2026 | Tax from the rate schedule. |
| `ny_taxbc` | 1977-2026 | Tax before credits (0 for those below the filing threshold). |
| `ny_taxbca` | 1977-2026 | Federal tax before credits - regular tax plus AMT. |
| `ny_taxinc` | 1977-2026 | Taxable income. |
| `ny_taxy` | 1977-2026 | Taxable income for the family adjustment (doubled for married filing separately). |
| `ny_ui` | 1977-2026 | Unemployment compensation. |
| `ny_xitded` | 1977-2026 | Itemized deductions allowed. |

### NC

| Name | Years | Meaning |
|---|---|---|
| `nc_agi` | 1977-2026 | North Carolina income - federal AGI with state adjustments. |
| `nc_ch` | 1977-2026 | Children counted for the child care credit (through 1988 a joint return uses the husband's share). |
| `nc_chcr` | 1977-2026 | Child and dependent care credit. |
| `nc_deduc` | 1989-2026 | The standard or itemized deduction plus the exemptions, taken from income. |
| `nc_detail_agi` | 1977-2026 | AGI as reported in the detail output (the spouses' combined income on a joint return). |
| `nc_detail_exemp` | 1977-2026 | Exemptions as reported (0 on a joint return through 1988). |
| `nc_detail_lcred` | 1977-2026 | 1986-1988 - low-income credit as reported. |
| `nc_detail_rate` | 1977-2026 | Marginal rate as reported (through 1988 the average of the spouses' rates on a joint return). |
| `nc_detail_stded` | 1977-2026 | Standard deduction as reported (0 on a joint return through 1988). |
| `nc_detail_xitded` | 1977-2026 | Itemized deductions as reported. |
| `nc_single_agi` | 1977-1988 | Through 1988 - income on a return that is not joint. |
| `nc_single_tax` | 1977-1988 | Through 1988 - tax on a return that is not joint, after the low-income credit. |
| `nc_single_taxinc` | 1977-1988 | Through 1988 - taxable income on a return that is not joint. |
| `nc_statax` | 1977-2026 | Tax before credits (through 1988 the sum of the spouses' taxes on a joint return). |
| `nc_staxh` | 1977-1988 | Through 1988 - the husband's tax on a joint return. |
| `nc_staxh_lc` | 1977-1988 | Through 1988 - the husband's tax after the low-income credit. |
| `nc_staxw` | 1977-1988 | Through 1988 - the wife's tax on a joint return. |
| `nc_staxw_lc` | 1977-1988 | Through 1988 - the wife's tax after the low-income credit. |
| `nc_taxinc` | 1977-2026 | Taxable income (through 1988 the sum of the spouses' on a joint return). |
| `nc_taxyh` | 1977-1988 | Through 1988 - the husband's taxable income on a joint return. |
| `nc_taxyw` | 1977-1988 | Through 1988 - the wife's taxable income on a joint return. |
| `nc_ui` | 1977-2026 | Unemployment compensation. |
| `nc_xitded` | 1977-1988 | Through 1988 - itemized deductions. |
| `nc_yh` | 1977-1988 | Through 1988 - the husband's share of joint AGI - his own wages plus half the other income. |
| `nc_yh_net` | 1977-1988 | Through 1988 - the husband's income after adjustments. |
| `nc_yw_net` | 1977-1988 | Through 1988 - the wife's income after adjustments. |

### ND

| Name | Years | Meaning |
|---|---|---|
| `nd_agi` | 1977-1986 | Through 1986 - North Dakota AGI. |
| `nd_statax` | 1977-2026 | Tax after credits. |
| `nd_tax_before_credits` | 1977-2026 | Tax before credits. |
| `nd_taxinc` | 1977-2026 | Taxable income. |

### OH

| Name | Years | Meaning |
|---|---|---|
| `oh_agi` | 1977-2026 | Ohio AGI - federal AGI with state adjustments, less taxable Social Security. |
| `oh_businc` | 1977-2026 | Business income taxed separately after the business income deduction. |
| `oh_joint_eligible` | 1977-2026 | 1 when both spouses have enough income for the joint filing credit. |
| `oh_statax` | 1989-2026 | Tax after credits. |
| `oh_stax1` | 1983-1988 | 1983-1988 - tax with a deduction per exemption (method 1). |
| `oh_stax2` | 1983-1988 | 1983-1988 - tax with a credit per exemption (method 2). |
| `oh_taxinc` | 1977-2026 | Taxable income, after exemptions and the business income deduction. |

### OK

| Name | Years | Meaning |
|---|---|---|
| `ok_agi` | 1977-2026 | Oklahoma AGI - federal AGI with state adjustments. |
| `ok_household_income` | 1977-2026 | Household income for the sales tax relief credit (deflated in projected years). |
| `ok_household_income_undeflated` | 1977-2026 | Household income, before deflation. |
| `ok_perc2` | 1977-2005 | Through 2005 - Oklahoma's share of federal AGI, which scales the federal tax deduction. |
| `ok_tax_before_credits` | 1977-2026 | Tax before credits. |
| `ok_taxinc` | 2006-2026 | Taxable income. |
| `ok_taxya` | 1977-2005 | Through 2005 - taxable income before the federal tax deduction. |
| `ok_taxyb` | 1977-2005 | Through 2005 - taxable income after the federal tax deduction. |
| `ok_ui` | 1977-2026 | Unemployment compensation. |

### OR

| Name | Years | Meaning |
|---|---|---|
| `or_agi` | 1977-2026 | Oregon income - federal AGI with state adjustments. |
| `or_chcr` | 1977-2026 | Child and dependent care credit. |
| `or_earncr` | 1977-2026 | Earned income credit - a share of the federal EITC. |
| `or_famcr` | 1977-2026 | Working family child care credit. |
| `or_fedtax` | 1977-2026 | Federal income tax subtraction, up to the limit. |
| `or_gcred` | 1977-2026 | Personal exemption credit. |
| `or_taxbc` | 1977-2026 | Tax before credits. |
| `or_taxinc` | 1977-2026 | Taxable income, after the federal tax subtraction. |
| `or_ui` | 1977-2026 | Unemployment compensation. |

### PA

| Name | Years | Meaning |
|---|---|---|
| `pa_schede` | 1977-2026 | Federal Schedule E income - other property income plus S corporation income. |
| `pa_taxinc` | 1977-2026 | Taxable income - the sum of the positive income classes. |

### RI

| Name | Years | Meaning |
|---|---|---|
| `ri_agi` | 1977-2026 | Rhode Island AGI - federal AGI with state adjustments. |
| `ri_household_income_undeflated` | 1977-2026 | Household income for the property tax relief credit, before deflation. |
| `ri_statax` | 1977-2026 | Tax after credits. |
| `ri_taxinc` | 2001-2026 | Taxable income. |
| `ri_ui` | 1977-2026 | Unemployment compensation. |

### SC

| Name | Years | Meaning |
|---|---|---|
| `sc_agi` | 1977-2026 | South Carolina AGI - federal AGI with state adjustments. |
| `sc_federal_tax_1980` | 1981-1984 | 1981-1984 - the federal tax as South Carolina reads it. |
| `sc_tax_before_credits` | 1985-2026 | Tax before credits. |
| `sc_taxinc` | 1977-2026 | Taxable income. |
| `sc_ui` | 1977-2026 | Unemployment compensation. |

### TN

| Name | Years | Meaning |
|---|---|---|
| `tn_household_income` | 1977-2026 | Household income. |

### UT

| Name | Years | Meaning |
|---|---|---|
| `ut_taxinc` | 1977-2007 | Taxable income. |

### VT

| Name | Years | Meaning |
|---|---|---|
| `vt_household_income` | 1977-2026 | Household income. |
| `vt_schede` | 1977-2026 | Federal Schedule E income. |
| `vt_setax` | 1977-2026 | Self-employment tax. |
| `vt_tax_before_credits` | 1977-2026 | Tax before credits. |
| `vt_taxinc` | 2001-2026 | Taxable income. |
| `vt_ui` | 1977-2026 | Unemployment compensation. |

### VA

| Name | Years | Meaning |
|---|---|---|
| `va_agi` | 1977-2026 | Virginia AGI - federal AGI with state adjustments. |
| `va_agi_after_age` | 1977-2026 | Virginia AGI after the age deduction. |
| `va_elder` | 1977-2026 | Age deduction (retirement subtraction in 1989). |
| `va_schede` | 1977-2026 | Federal Schedule E income. |
| `va_statax` | 1977-2026 | Tax after credits. |
| `va_stded` | 1977-2026 | Standard deduction. |
| `va_taxinc` | 1977-2026 | Taxable income. |
| `va_xitded` | 1977-2026 | Itemized deductions allowed. |

### WA

No values beyond the state worksheet.

### WV

| Name | Years | Meaning |
|---|---|---|
| `wv_agi` | 1977-2026 | West Virginia AGI - federal AGI with state adjustments. |
| `wv_tax_before_credits` | 1977-2026 | Tax before credits. |
| `wv_taxinc` | 1977-2026 | Taxable income. |
| `wv_total_income` | 1977-2026 | Federal total income. |

### WI

| Name | Years | Meaning |
|---|---|---|
| `wi_after_amt` | 1977-2026 | Tax including the Wisconsin alternative minimum tax. |
| `wi_agi` | 1977-2026 | Wisconsin income - federal AGI with state adjustments. |
| `wi_amt` | 1977-2026 | Wisconsin alternative minimum tax. |
| `wi_household_income_undeflated` | 1977-2026 | Household income for the homestead credit, before deflation. |
| `wi_stded` | 1977-2026 | Standard deduction. |
| `wi_tax_before_credits` | 1977-2026 | Tax before credits. |
| `wi_taxinc` | 1977-2026 | Taxable income. |
| `wi_ui` | 1977-2026 | Unemployment compensation. |
| `wi_xitded` | 1977-2026 | Itemized deductions, used for the itemized deduction credit. |
