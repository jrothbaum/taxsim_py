# NC parameters

See [Changing the law](index.md) for how to use these names.

## `states/nc`

North Carolina individual income tax.

Source: 1977-2021 NBER TAXSIM (`nctax`); 2022 on, N.C.G.S. Chapter 105 Article 4, D-400 instructions and PolicyEngine-US `gov.states.nc.tax.income`.

| Name | Description | Unit | Years | Value in the last year | Source |
|---|---|---|---|---|---|
| `exemption_phaseout_agi.single` | 1995-2013 addition per exemption: worksheet A (federal AGI at or below the phaseout) and worksheet B (above, limited with the federal exemptions). |  | 1995-2013 | 60000.0 |  |
| `exemption_phaseout_agi.married_joint` | 1995-2013 addition per exemption: worksheet A (federal AGI at or below the phaseout) and worksheet B (above, limited with the federal exemptions). |  | 1995-2013 | 100000.0 |  |
| `exemption_phaseout_agi.head_of_household` | 1995-2013 addition per exemption: worksheet A (federal AGI at or below the phaseout) and worksheet B (above, limited with the federal exemptions). |  | 1995-2013 | 80000.0 |  |
| `exemption_phaseout_agi.married_separate` | 1995-2013 addition per exemption: worksheet A (federal AGI at or below the phaseout) and worksheet B (above, limited with the federal exemptions). |  | 1995-2013 | 50000.0 |  |
| `exemption_partial_phaseout_width` | 2006-2009: in the federal AGI band above the federal phaseout start only a share of the worksheet B addition applies. |  | 2006-2009 | 122500.0 |  |
| `child_credit_agi_limit.single` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 1995-2013 | 60000.0 |  |
| `child_credit_agi_limit.married_joint` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 1995-2013 | 100000.0 |  |
| `child_credit_agi_limit.head_of_household` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 1995-2013 | 80000.0 |  |
| `child_credit_agi_limit.married_separate` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 1995-2013 | 50000.0 |  |
| `charity_credit_floor_share` | 1997-2013 charitable credit for federal non-itemizers, on contributions above a share of AGI. |  | 1997-2013 | 0.02 |  |
| `brackets` | Rate schedules, [start of bracket, rate]. Through 1988 each spouse files on a share of income; 1989-1990 joint returns pay the lesser of income splitting and the spouses' shares on the married schedule; 1991-2013 separate returns use half the married schedule on twice their income. From 2014 a flat rate (source: PolicyEngine-US gov.states.nc.tax.income.rate). |  | 1977-1988 | [[0, 0.03], [2000, 0.04], [4000, 0.05], [6000, 0.06], [10000... |  |
| `standard_deduction_rate` | Standard deduction: a share of AGI up to the cap. |  | 1977-1988 | 0.1 |  |
| `standard_deduction_cap` | Standard deduction: a share of AGI up to the cap. |  | 1977-1988 | 550.0 |  |
| `exemption_taxpayer` | Exemptions: the taxpayer's (and on a joint return the wife's), the additional one (the husband's on a joint return, and each age addition), and per dependent. |  | 1977-1988 | 2100.0 |  |
| `exemption_additional` | Exemptions: the taxpayer's (and on a joint return the wife's), the additional one (the husband's on a joint return, and each age addition), and per dependent. |  | 1977-1988 | 1100.0 |  |
| `exemption_dependent` | Exemptions: the taxpayer's (and on a joint return the wife's), the additional one (the husband's on a joint return, and each age addition), and per dependent. |  | 1977-1988 | 800.0 |  |
| `charity_agi_limit` | Charitable contributions are deductible up to this share of AGI. |  | 1977-1988 | 0.15 |  |
| `child_care_deduction.cap` | Child care expenses are an itemized deduction, up to a cap (1977-1978) or per child (1979-1980). |  | 1977-1978 | 4800.0 |  |
| `retirement_deduction_per_taxpayer` | Retirement income deduction through 2013, per taxpayer (per taxpayer 65 or older when there is one). |  | 1977-2013 | 2000 |  |
| `child_care_deduction.per_child` | Child care expenses are an itemized deduction, up to a cap (1977-1978) or per child (1979-1980). |  | 1979-1980 | 2000.0 |  |
| `interest_exclusion` | 1980-1982 interest exclusion (split between spouses on a joint return). |  | 1980-1982 | 100.0 |  |
| `child_care_expense_per_child` | Child care credit 1981-2013: a rate on expenses up to the amount per child (at most 2); from 1994 the rate by federal AGI (married on AGI times `sep`). |  | 1981-2013 | 3000.0 |  |
| `child_care_rate` | Child care credit 1981-2013: a rate on expenses up to the amount per child (at most 2); from 1994 the rate by federal AGI (married on AGI times `sep`). |  | 1981-1993 | 0.1 |  |
| `low_income_credit` | 1986-1988 low income credit: [income upper bound, credit]. |  | 1986-1988 | [[5000, 25.0], [10000, 20.0], [15000, 15.0]] |  |
| `federal_exemption_amount` | The federal exemption amount per exemption before phaseout. |  | 1995-2013 | 3900.0 |  |
| `brackets.single` | Rate schedules, [start of bracket, rate]. Through 1988 each spouse files on a share of income; 1989-1990 joint returns pay the lesser of income splitting and the spouses' shares on the married schedule; 1991-2013 separate returns use half the married schedule on twice their income. From 2014 a flat rate (source: PolicyEngine-US gov.states.nc.tax.income.rate). |  | 1989-2013 | [[0, 0.06], [12750, 0.07], [60000, 0.0775]] |  |
| `brackets.head_of_household` | Rate schedules, [start of bracket, rate]. Through 1988 each spouse files on a share of income; 1989-1990 joint returns pay the lesser of income splitting and the spouses' shares on the married schedule; 1991-2013 separate returns use half the married schedule on twice their income. From 2014 a flat rate (source: PolicyEngine-US gov.states.nc.tax.income.rate). |  | 1989-2013 | [[0, 0.06], [17000, 0.07], [80000, 0.0775]] |  |
| `brackets.married` | Rate schedules, [start of bracket, rate]. Through 1988 each spouse files on a share of income; 1989-1990 joint returns pay the lesser of income splitting and the spouses' shares on the married schedule; 1991-2013 separate returns use half the married schedule on twice their income. From 2014 a flat rate (source: PolicyEngine-US gov.states.nc.tax.income.rate). |  | 1989-2013 | [[0, 0.06], [21250, 0.07], [100000, 0.0775]] |  |
| `standard_deduction.single` | Standard deduction (married halved on separate returns). |  | 1989-2026 | 12750.0 | for 2014 on: PolicyEngine-US gov.states.nc.tax.income.deductions.standard. |
| `standard_deduction.head_of_household` | Standard deduction (married halved on separate returns). |  | 1989-2026 | 19125.0 | for 2014 on: PolicyEngine-US gov.states.nc.tax.income.deductions.standard. |
| `standard_deduction.married` | Standard deduction (married halved on separate returns). |  | 1989-2026 | 25500.0 | for 2014 on: PolicyEngine-US gov.states.nc.tax.income.deductions.standard. |
| `standard_deduction_aged_addition.single` | 1989-2013: additional standard deduction per taxpayer 65 or older. |  | 1989-2013 | 750 |  |
| `standard_deduction_aged_addition.married` | 1989-2013: additional standard deduction per taxpayer 65 or older. |  | 1989-2013 | 600 |  |
| `exemption_amount` | 1990-1994 exemption per federal exemption. |  | 1990-1994 | 450.0 |  |
| `dependent_standard_deduction_floor` | 1994-2013: a dependent filer's standard deduction is at most the larger of the floor and earned income plus the addition. |  | 1994-2013 | 500 |  |
| `dependent_standard_deduction_earned_addition` | 1994-2013: a dependent filer's standard deduction is at most the larger of the floor and earned income plus the addition. |  | 1994-2013 | 300 |  |
| `child_care_rate_by_agi.married` | Child care credit 1981-2013: a rate on expenses up to the amount per child (at most 2); from 1994 the rate by federal AGI (married on AGI times `sep`). |  | 1994-2013 | [[25000, 0.09], [40000, 0.08], [1e+20, 0.07]] |  |
| `child_care_rate_by_agi.single` | Child care credit 1981-2013: a rate on expenses up to the amount per child (at most 2); from 1994 the rate by federal AGI (married on AGI times `sep`). |  | 1994-2013 | [[15000, 0.09], [24000, 0.08], [1e+20, 0.07]] |  |
| `child_care_rate_by_agi.head_of_household` | Child care credit 1981-2013: a rate on expenses up to the amount per child (at most 2); from 1994 the rate by federal AGI (married on AGI times `sep`). |  | 1994-2013 | [[20000, 0.09], [32000, 0.08], [1e+20, 0.07]] |  |
| `exemption_addition_a` | 1995-2013 addition per exemption: worksheet A (federal AGI at or below the phaseout) and worksheet B (above, limited with the federal exemptions). |  | 1995-2013 | 2500.0 |  |
| `exemption_addition_b` | 1995-2013 addition per exemption: worksheet A (federal AGI at or below the phaseout) and worksheet B (above, limited with the federal exemptions). |  | 1995-2013 | 2000.0 |  |
| `child_credit` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 1995-2017 | 100.0 |  |
| `charity_credit_rate` | 1997-2013 charitable credit for federal non-itemizers, on contributions above a share of AGI. |  | 1997-2013 | 0.07 |  |
| `exemption_partial_phaseout_start.single` | 2006-2009: in the federal AGI band above the federal phaseout start only a share of the worksheet B addition applies. |  | 2006-2009 | 166800.0 |  |
| `exemption_partial_phaseout_start.married_joint` | 2006-2009: in the federal AGI band above the federal phaseout start only a share of the worksheet B addition applies. |  | 2006-2009 | 250200.0 |  |
| `exemption_partial_phaseout_start.head_of_household` | 2006-2009: in the federal AGI band above the federal phaseout start only a share of the worksheet B addition applies. |  | 2006-2009 | 208500.0 |  |
| `exemption_partial_phaseout_start.married_separate` | 2006-2009: in the federal AGI band above the federal phaseout start only a share of the worksheet B addition applies. |  | 2006-2009 | 125000.0 |  |
| `exemption_partial_share` | 2006-2009: in the federal AGI band above the federal phaseout start only a share of the worksheet B addition applies. |  | 2006-2009 | 0.666 |  |
| `eitc_rate` | 2008-2013 earned income credit (refundable), a share of the federal credit. |  | 2008-2013 | 0.045 |  |
| `surtax.single` | 2009-2010 surtax on taxable income: [lower bound, multiplier] (married bounds halved on separate returns). |  | 2009-2010 | [[60000, 1.02], [150000, 1.03]] |  |
| `surtax.head_of_household` | 2009-2010 surtax on taxable income: [lower bound, multiplier] (married bounds halved on separate returns). |  | 2009-2010 | [[80000, 1.02], [200000, 1.03]] |  |
| `surtax.married` | 2009-2010 surtax on taxable income: [lower bound, multiplier] (married bounds halved on separate returns). |  | 2009-2010 | [[100000, 1.02], [250000, 1.03]] |  |
| `business_income_deduction` | 2012-2013 net business income deduction per taxpayer. |  | 2012-2013 | 50000.0 |  |
| `flat_rate` | Rate schedules, [start of bracket, rate]. Through 1988 each spouse files on a share of income; 1989-1990 joint returns pay the lesser of income splitting and the spouses' shares on the married schedule; 1991-2013 separate returns use half the married schedule on twice their income. From 2014 a flat rate (source: PolicyEngine-US gov.states.nc.tax.income.rate). |  | 2014-2026 | 0.0399 |  |
| `itemized_mortgage_property_tax_cap` | From 2014, the most mortgage interest and property tax that can be itemized | dollars | 2014-2026 | 20000.0 |  |
| `child_credit_low_income.amount` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 125.0 |  |
| `child_credit_low_income.low_agi.single` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 20000.0 |  |
| `child_credit_low_income.low_agi.married_joint` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 40000.0 |  |
| `child_credit_low_income.low_agi.head_of_household` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 32000.0 |  |
| `child_credit_low_income.low_agi.married_separate` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 20000.0 |  |
| `child_credit_low_income.high_agi.single` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 50000.0 |  |
| `child_credit_low_income.high_agi.married_joint` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 100000.0 |  |
| `child_credit_low_income.high_agi.head_of_household` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 80000.0 |  |
| `child_credit_low_income.high_agi.married_separate` | 1995-2017 child tax credit per child below the AGI limit; 2014-2017 a larger amount below the low limit. |  | 2014-2017 | 50000.0 |  |
| `child_deduction.married_joint` | 2018-2021 child deduction per child under 17 by federal AGI ([AGI, amount] interpolated). |  | 2018-2021 | [[40000, 2500.0], [60000, 2000.0], [80000, 1500.0], [100000,... |  |
| `child_deduction.single` | 2018-2021 child deduction per child under 17 by federal AGI ([AGI, amount] interpolated). |  | 2018-2021 | [[20000, 2500.0], [30000, 2000.0], [40000, 1500.0], [50000, ... |  |
| `child_deduction.head_of_household` | 2018-2021 child deduction per child under 17 by federal AGI ([AGI, amount] interpolated). |  | 2018-2021 | [[30000, 2500.0], [45000, 2000.0], [60000, 1500.0], [75000, ... |  |
| `charity_nonitemizer_addback` | 2020: the federal nonitemizer charitable deduction is added back. |  | 2020 | 300.0 |  |
| `child_deduction_steps.single` | From 2022 a step schedule of [AGI at least, amount per child]. |  | 2022-2026 | [[-1e+18, 3000], [20000, 2500], [30000, 2000], [40000, 1500]... | PolicyEngine-US gov.states.nc.tax.income.deductions.child. |
| `child_deduction_steps.married_joint` | From 2022 a step schedule of [AGI at least, amount per child]. |  | 2022-2026 | [[-1e+18, 3000], [40000, 2500], [60000, 2000], [80000, 1500]... | PolicyEngine-US gov.states.nc.tax.income.deductions.child. |
| `child_deduction_steps.head_of_household` | From 2022 a step schedule of [AGI at least, amount per child]. |  | 2022-2026 | [[-1e+18, 3000], [30000, 2500], [45000, 2000], [60000, 1500]... | PolicyEngine-US gov.states.nc.tax.income.deductions.child. |
