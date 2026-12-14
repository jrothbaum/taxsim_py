# Calculated values

Every value below can be requested by name with `calculate_taxes(..., outputs=[...])`,
in either engine; it is returned beside the default outputs. A value is 0 on rows
whose calculation does not set it: another state's value, or a year outside those
listed. A name that is not on this page gives a warning and a column of 0.

The names are the calculation's own working names. Dollar amounts are in the law
year's dollars, as the calculation holds them; yes/no values are 1 or 0. The
detailed outputs (`idtl=2`, see [Outputs](outputs.md)) can be requested by name too.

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

| Name | Years |
|---|---|
| `actc` | 1960-2026 |
| `amt` | 1960-2026 |
| `amt_income` | 1960-2026 |
| `analytic_alminc` | 1987-2000 |
| `analytic_amt_phasing` | 1987-2000 |
| `analytic_ccc_expense` | 1987-2000 |
| `analytic_ctc` | 1987-2000 |
| `analytic_ctc_phasing` | 1987-2000 |
| `analytic_dagidw` | 1987-2000 |
| `analytic_eitc_income` | 1987-2000 |
| `analytic_elder_excess` | 1987-2000 |
| `analytic_exemptions_base` | 1987-2000 |
| `analytic_pded` | 1987-2000 |
| `analytic_pexem` | 1987-2000 |
| `analytic_pssa` | 1987-2000 |
| `analytic_pssa1` | 1987-2000 |
| `analytic_rsave` | 1988-1990 |
| `analytic_rxmp` | 1988-1996 |
| `cares` | 1960-2026 |
| `ccc` | 1960-2026 |
| `ccc_expense` | 1987-2026 |
| `ccc_uncapped` | 1960-2026 |
| `credit` | 1960-2026 |
| `deduction_phaseout` | 1987-2026 |
| `economic_stimulus_rebate` | 1960-2026 |
| `eitc` | 1960-2026 |
| `eitc_age_tested_before_filer_test` | 1960-2026 |
| `eitc_before_age_test` | 1960-2026 |
| `eitc_before_filer_test` | 1960-2026 |
| `eitc_investment_disqualified` | 1960-2026 |
| `eitc_investment_income` | 1960-2026 |
| `elderly_credit` | 1987-2026 |
| `elderly_credit_raw` | 1987-2026 |
| `exemption_phaseout` | 1987-2026 |
| `exemption_surtax` | 1987-2026 |
| `federal_chcr` | 1960-2026 |
| `federal_earned_income` | 1987-2026 |
| `federal_elder` | 1960-2026 |
| `federal_source_rate` | 1960-2026 |
| `itemized_before_limit` | 1960-2026 |
| `itemized_deduction` | 1960-2026 |
| `itemizes` | 1960-2026 |
| `ltg` | 1960-2026 |
| `making_work_pay` | 1960-2026 |
| `max_credit` | 1987-2026 |
| `niit` | 1960-2026 |
| `nonrefundable_credits` | 1960-2026 |
| `num_children` | 1987-2026 |
| `odc` | 1960-2026 |
| `own_fica_primary` | 1960-2026 |
| `own_fica_secondary` | 1960-2026 |
| `own_wage_fica_primary` | 1960-2026 |
| `own_wage_fica_secondary` | 1960-2026 |
| `payroll_setax` | 1960-2026 |
| `payroll_setax_primary` | 1960-2026 |
| `payroll_setax_secondary` | 1960-2026 |
| `personal_exemptions` | 1960-2026 |
| `phaseout_start` | 1987-2026 |
| `pre1987_alminy` | 1960-1986 |
| `pre1987_almtax` | 1960-2026 |
| `pre1987_amex` | 1960-2026 |
| `pre1987_capded` | 1960-2026 |
| `pre1987_capgn` | 1960-2026 |
| `pre1987_chcr` | 1960-2026 |
| `pre1987_deduc` | 1960-2026 |
| `pre1987_earncr` | 1960-2026 |
| `pre1987_gencr` | 1960-1986 |
| `pre1987_itemizes` | 1977-1986 |
| `pre1987_pref` | 1960-2026 |
| `pre1987_pretax` | 1960-2026 |
| `pre1987_taxbc` | 1960-2026 |
| `pre1987_taxinc` | 1960-1986 |
| `pre1987_twoded` | 1960-2026 |
| `pre1987_zbr` | 1960-1986 |
| `qbi_deduction` | 1960-2026 |
| `rate_in` | 1987-2026 |
| `rate_out` | 1987-2026 |
| `recovery_rebate_credit` | 1960-2026 |
| `reported_child_credit` | 1987-2026 |
| `reported_nonrefundable_credits` | 1960-2026 |
| `salt_capped` | 1960-2026 |
| `schedule_tax` | 1960-2026 |
| `se_adjustment` | 1960-2026 |
| `senior_deduction` | 1987-2026 |
| `setax` | 1960-2026 |
| `setax_qbi` | 1987-2026 |
| `setax_sstb` | 1987-2026 |
| `social_security_earnings` | 1960-2026 |
| `standard_deduction` | 1960-2026 |
| `state_sales_or_income_tax_ded` | 1960-2026 |
| `tax_before_credits` | 1960-2026 |
| `taxable_social_security` | 1960-2026 |
| `telephone_excise_credit` | 1987-2026 |
| `wages` | 1960-2026 |
| `zero_bracket_zeroed` | 1960-2026 |

## State worksheet

Set by the states whose law has the item; the years are those in which any state sets it.

| Name | Years |
|---|---|
| `state_adjusted_gross_income` | 1977-2026 |
| `state_child_and_dependent_care_credit` | 1977-2026 |
| `state_earned_income_tax_credit` | 1977-2026 |
| `state_exemptions` | 1977-2026 |
| `state_itemized_deductions` | 1977-2026 |
| `state_marginal_rate` | 1977-2026 |
| `state_property_credit` | 1977-2026 |
| `state_standard_deduction` | 1977-2026 |
| `state_taxable_income` | 1977-2026 |
| `state_total_credits` | 1977-2026 |

## By state

### AL

| Name | Years |
|---|---|
| `al_agi` | 1977-2026 |
| `al_agimax` | 2007-2021 |
| `al_agimin` | 2007-2021 |
| `al_capital_loss_excess` | 1977-2026 |
| `al_deduc` | 1977-2026 |
| `al_deduc_before_fedtax` | 1977-2026 |
| `al_dep_exemp` | 1977-2026 |
| `al_dividend_addback` | 1977-2026 |
| `al_excess` | 2007-2021 |
| `al_exemp` | 1977-2026 |
| `al_exemp_base` | 1977-2026 |
| `al_fedtax` | 1977-2026 |
| `al_fica_addback` | 1982-2026 |
| `al_regtax` | 1977-2026 |
| `al_sep` | 1977-2026 |
| `al_setax` | 1977-2026 |
| `al_setax_addback` | 1977-2026 |
| `al_stat` | 1982-2026 |
| `al_stded` | 1977-2026 |
| `al_stmax` | 2007-2021 |
| `al_stmin` | 2007-2021 |
| `al_taxable_ui` | 1977-2026 |
| `al_taxinc` | 1977-2026 |
| `al_taxpayers` | 1977-2026 |
| `al_taxy` | 1982-2026 |
| `al_tga` | 2007-2021 |
| `al_twoded_addback` | 1977-2026 |
| `al_xitded` | 1977-2026 |
| `al_xitded_base` | 1977-2026 |

### AK

| Name | Years |
|---|---|
| `ak_flat_credit` | 1977-1979 |
| `ak_regtax` | 1977-1979 |
| `ak_stded` | 1977-1979 |
| `ak_taxinc` | 1977-1979 |

### AZ

| Name | Years |
|---|---|
| `az_after_famcr` | 1977-2026 |
| `az_ag` | 1977-2026 |
| `az_agi` | 1977-2026 |
| `az_agi_1` | 1977-2026 |
| `az_childcare_ded` | 1977-1990 |
| `az_cphase` | 2019-2026 |
| `az_credit` | 1977-2026 |
| `az_ctc` | 1977-2026 |
| `az_ctc_raw` | 2019-2026 |
| `az_deduc` | 1977-2026 |
| `az_div_addback` | 1977-2026 |
| `az_earncr` | 1977-2026 |
| `az_excise` | 1977-2026 |
| `az_exemp` | 1977-2026 |
| `az_fagi` | 1995-2026 |
| `az_famcr` | 1977-2026 |
| `az_famlim` | 1995-2026 |
| `az_fedtax` | 1977-1989 |
| `az_household_income` | 1977-2026 |
| `az_nchild` | 1977-2026 |
| `az_phas` | 1991-2017 |
| `az_raw_itemized` | 1977-2026 |
| `az_reduce_raw` | 1991-2017 |
| `az_regtax` | 1977-2026 |
| `az_rich` | 1977-2026 |
| `az_sep` | 1977-2026 |
| `az_stat` | 2019-2026 |
| `az_stded` | 1977-2026 |
| `az_taxinc` | 1977-2026 |
| `az_taxy` | 2019-2026 |
| `az_twoded_addback` | 1977-2026 |
| `az_txp` | 1977-2026 |
| `az_txp_raw` | 1977-2026 |
| `az_xitded` | 1977-2026 |
| `az_xitded_base` | 1991-2026 |

### AR

| Name | Years |
|---|---|
| `ar_ag` | 1977-2026 |
| `ar_agi` | 1977-2026 |
| `ar_agi_higher_earner` | 1977-2026 |
| `ar_agi_lower_earner` | 1977-2026 |
| `ar_business` | 1977-2026 |
| `ar_capgn` | 1977-2026 |
| `ar_chcr` | 1977-2026 |
| `ar_credit` | 1977-2026 |
| `ar_dedh` | 1977-2026 |
| `ar_deduc` | 1977-2026 |
| `ar_dedw` | 1977-2026 |
| `ar_gcred` | 1977-2026 |
| `ar_low_income_eligible` | 1977-2026 |
| `ar_override` | 1991-2021 |
| `ar_phas` | 1991-2009, 2013-2017 |
| `ar_reduce` | 1991-2017 |
| `ar_schede` | 1977-2026 |
| `ar_sep` | 1977-2026 |
| `ar_statax` | 1977-2026 |
| `ar_statutory_extra_credit` | 1977-2026 |
| `ar_stded` | 1977-2026 |
| `ar_taxinc` | 1977-2026 |
| `ar_taxinh` | 1977-2026 |
| `ar_taxinw` | 1977-2026 |
| `ar_taxpayers` | 1977-2026 |
| `ar_work` | 1977-2026 |
| `ar_xitded` | 1977-2026 |
| `ar_xitded_base` | 1977-2026 |
| `ar_xitdh` | 1977-2026 |
| `ar_xitdw` | 1977-2026 |

### CA

| Name | Years |
|---|---|
| `ca_agi` | 1977-2026 |
| `ca_ajnt` | 1977-2026 |
| `ca_amt` | 1977-2026 |
| `ca_cg` | 1977-1986 |
| `ca_chcr` | 1977-2026 |
| `ca_deduc` | 1977-2026 |
| `ca_earncr` | 1977-2026 |
| `ca_excrd` | 1977-2026 |
| `ca_gross_se` | 1977-1986 |
| `ca_hoh` | 1977-2026 |
| `ca_household_income` | 1977-2026 |
| `ca_lowcr` | 1977-2026 |
| `ca_noncr` | 1977-2026 |
| `ca_phaded2` | 1991-2026 |
| `ca_rcred` | 1977-2026 |
| `ca_reduce` | 1987-2026 |
| `ca_regtax` | 1977-2026 |
| `ca_sep` | 1977-2026 |
| `ca_setax` | 1977-2026 |
| `ca_statax` | 1977-2026 |
| `ca_stded` | 1977-2026 |
| `ca_subtra` | 1987-2026 |
| `ca_taxinc` | 1977-2026 |
| `ca_totinc` | 1977-1986 |
| `ca_txp` | 1977-2026 |
| `ca_txp_raw` | 1977-2026 |
| `ca_xitded` | 1977-2026 |
| `ca_xitded_base` | 1987-2026 |
| `ca_young` | 1977-2026 |

### CO

| Name | Years |
|---|---|
| `co_ag` | 1977-1986 |
| `co_agi` | 1977-2026 |
| `co_agi_1` | 1977-1986 |
| `co_altax` | 1987-2026 |
| `co_amt` | 1977-2026 |
| `co_chcr` | 1977-2026 |
| `co_deduc` | 1977-1986 |
| `co_earncr` | 1977-2026 |
| `co_exemp` | 1977-1986 |
| `co_exemps` | 1977-2026 |
| `co_fedded` | 1977-1986 |
| `co_foodcr` | 1977-2026 |
| `co_fuelcr` | 1977-2026 |
| `co_household_income` | 1977-2026 |
| `co_pension_exclusion` | 1977-2026 |
| `co_propcr` | 1977-2026 |
| `co_salesrefund` | 1977-2026 |
| `co_sep` | 1977-2026 |
| `co_statax` | 1977-2026 |
| `co_stded` | 1977-1986 |
| `co_taxinc` | 1977-2026 |
| `co_taxpayers` | 1977-2026 |
| `co_xitded` | 1977-1986 |

### CT

| Name | Years |
|---|---|
| `ct_agi` | 1977-2026 |
| `ct_amcred` | 1977-2026 |
| `ct_amt` | 1993-2026 |
| `ct_amt_final` | 2013-2026 |
| `ct_cgtax` | 1977-2026 |
| `ct_credp` | 1991-2026 |
| `ct_divtax` | 1977-2026 |
| `ct_earncr` | 1977-2026 |
| `ct_exemp` | 1977-2026 |
| `ct_household_income` | 1977-2026 |
| `ct_inctax` | 1991-2026 |
| `ct_pcred` | 1977-2026 |
| `ct_rich` | 1977-2026 |
| `ct_sep` | 1977-2026 |
| `ct_statax` | 1977-2026 |
| `ct_taxinc` | 1977-2026 |
| `ct_tmt` | 2013-2026 |
| `ct_tmt_base` | 2013-2026 |
| `ct_tmt_income` | 2013-2026 |
| `ct_tmt_ltg` | 2013-2026 |
| `ct_tmt_regular_ordinary` | 2013-2026 |
| `ct_xln11` | 1993-2026 |
| `ct_xln12` | 1993-2026 |
| `ct_xprefs` | 1993-2026 |
| `ct_xprefs_raw` | 1993-2026 |
| `ct_xtax` | 1991-2026 |

### DE

| Name | Years |
|---|---|
| `de_agi` | 1977-2026 |
| `de_agi_higher_earner` | 1977-1995 |
| `de_agi_lower_earner` | 1977-1995 |
| `de_agi_pre` | 1996-2026 |
| `de_chcr` | 1977-2026 |
| `de_credit` | 1977-2026 |
| `de_dedh` | 1977-2026 |
| `de_deduc` | 1977-2026 |
| `de_dedw` | 1977-2026 |
| `de_earncr` | 1977-2026 |
| `de_exemp` | 1977-2026 |
| `de_exemps_raw` | 1977-2026 |
| `de_num` | 1977-2026 |
| `de_pecred` | 1977-2026 |
| `de_raw_itemized` | 1977-2026 |
| `de_retdeds` | 1996-2026 |
| `de_retdedt` | 1996-2026 |
| `de_sep` | 1977-2026 |
| `de_statax` | 1977-2026 |
| `de_stded` | 1977-2026 |
| `de_taxinc` | 1977-2026 |
| `de_taxinh` | 1977-2026 |
| `de_taxinw` | 1977-2026 |
| `de_taxpayers` | 1977-2026 |
| `de_xitded` | 1977-2026 |
| `de_xitded_base` | 1977-2026 |

### DC

| Name | Years |
|---|---|
| `dc_agi` | 1977-2026 |
| `dc_agi_higher_earner` | 1977-2026 |
| `dc_agi_lower_earner` | 1977-2026 |
| `dc_chcr` | 1977-2026 |
| `dc_credit` | 1977-2026 |
| `dc_dedh` | 1977-2026 |
| `dc_deduc` | 1977-2026 |
| `dc_dedw` | 1977-2026 |
| `dc_earncr` | 1977-2026 |
| `dc_exemp` | 1977-2026 |
| `dc_exemph` | 1977-2026 |
| `dc_exempw` | 1977-2026 |
| `dc_household_income` | 1977-2026 |
| `dc_num` | 1977-2026 |
| `dc_pcred` | 1977-2026 |
| `dc_raw_itemized` | 1977-2026 |
| `dc_sep` | 1977-2026 |
| `dc_statax` | 1977-2026 |
| `dc_stded` | 1977-2026 |
| `dc_taxinc` | 1977-2026 |
| `dc_taxpayers` | 1977-2026 |
| `dc_taxyh` | 1977-2026 |
| `dc_taxyw` | 1977-2026 |
| `dc_xitded` | 1977-2026 |
| `dc_ycr` | 1977-2026 |

### GA

| Name | Years |
|---|---|
| `ga_agi` | 1977-2026 |
| `ga_chcr` | 1977-2026 |
| `ga_deduc` | 1977-2026 |
| `ga_exemp` | 1977-2026 |
| `ga_sep` | 1977-2026 |
| `ga_statax` | 1977-2026 |
| `ga_stded` | 1977-2026 |
| `ga_taxinc` | 1977-2026 |
| `ga_taxpayers` | 1977-2026 |
| `ga_xitded` | 1977-2026 |
| `ga_ycred` | 1977-2026 |
| `state_tax_before_credits` | 1977-2026 |

### HI

| Name | Years |
|---|---|
| `hi_agi` | 1977-2026 |
| `hi_chcr` | 1977-2026 |
| `hi_credit` | 1977-2026 |
| `hi_deduc` | 1977-2026 |
| `hi_earncr` | 1977-2026 |
| `hi_exc` | 1977-2026 |
| `hi_exema` | 1977-2026 |
| `hi_exemp` | 1977-2026 |
| `hi_foodcr` | 1977-2026 |
| `hi_gencr` | 1977-2026 |
| `hi_lowcr` | 1977-2026 |
| `hi_raw_itemized` | 1977-2026 |
| `hi_rcred` | 1977-2026 |
| `hi_sep` | 1977-2026 |
| `hi_statax` | 1977-2026 |
| `hi_stded` | 1977-2026 |
| `hi_taxinc` | 1977-2026 |
| `hi_taxpayers` | 1977-2026 |
| `hi_taxycg` | 1977-2026 |
| `hi_taxyng` | 1977-2026 |
| `hi_xitded` | 1977-2026 |

### ID

| Name | Years |
|---|---|
| `id_agi` | 1977-2026 |
| `id_credit` | 1977-2026 |
| `id_ctcred` | 1977-2026 |
| `id_deduc` | 1977-2026 |
| `id_exemp` | 1977-2026 |
| `id_grcred` | 1977-2026 |
| `id_household_income` | 1977-2026 |
| `id_raw_itemized` | 1977-2026 |
| `id_sep` | 1977-2026 |
| `id_statax` | 1977-2026 |
| `id_stded` | 1977-2026 |
| `id_taxinc` | 1977-2026 |
| `id_taxpayers` | 1977-2026 |
| `id_xitded` | 1977-2026 |
| `id_xitded_detail` | 1977-2026 |

### IL

| Name | Years |
|---|---|
| `il_agi` | 1977-2026 |
| `il_capgains_addback` | 1977-2026 |
| `il_dividend_addback` | 1977-2026 |
| `il_eitc` | 1977-2026 |
| `il_eitc_ceiling` | 2000-2002 |
| `il_eitc_raw` | 2000-2026 |
| `il_exemps` | 1977-2026 |
| `il_exemption` | 1977-2026 |
| `il_income_cap_multiplier` | 1991-2026 |
| `il_property_tax_credit` | 1977-2026 |
| `il_proptax` | 1977-2026 |
| `il_ptax_deduction` | 1977-2026 |
| `il_tax_after_eitc` | 1977-2026 |
| `il_tax_after_property_credit` | 1977-2026 |
| `il_tax_before_credits` | 1977-2026 |
| `il_taxinc` | 1977-2026 |

### IN

| Name | Years |
|---|---|
| `in_agi` | 1977-2026 |
| `in_credit` | 1977-2026 |
| `in_deduc` | 1977-2026 |
| `in_exemp` | 1977-2026 |
| `in_household_income` | 1977-2026 |
| `in_refund_cr` | 1977-2026 |
| `in_sep` | 1977-2026 |
| `in_statax` | 1977-2026 |
| `in_taxinc` | 1977-2026 |
| `in_taxpayers` | 1977-2026 |
| `in_untax` | 1977-2026 |

### IA

| Name | Years |
|---|---|
| `ia_addph` | 1977-2026 |
| `ia_agi` | 1977-2026 |
| `ia_agi_higher_earner` | 1977-2026 |
| `ia_agi_lower_earner` | 1977-2026 |
| `ia_chcr` | 1977-2026 |
| `ia_deduc` | 1977-2026 |
| `ia_earncr` | 1977-2026 |
| `ia_gcred` | 1977-2026 |
| `ia_penexc` | 1977-2026 |
| `ia_sep` | 1977-2026 |
| `ia_sepcmb` | 2019-2026 |
| `ia_setax` | 1977-2026 |
| `ia_statax` | 1977-2026 |
| `ia_stath` | 2019-2026 |
| `ia_statj` | 1987-2026 |
| `ia_statw` | 2019-2026 |
| `ia_stded` | 1977-2026 |
| `ia_taxinc` | 1977-2026 |
| `ia_taxinh` | 1977-2026 |
| `ia_taxinw` | 1977-2026 |
| `ia_taxpayers` | 1977-2026 |
| `ia_xitded` | 1977-2026 |
| `ia_yad` | 1977-2026 |

### KS

| Name | Years |
|---|---|
| `ks_agi` | 1977-2026 |
| `ks_chcr` | 1977-2026 |
| `ks_deduc` | 1977-2026 |
| `ks_earncr` | 1977-2026 |
| `ks_exemp` | 1977-2026 |
| `ks_fd` | 1977-2026 |
| `ks_household_income` | 1977-2026 |
| `ks_pcred` | 1977-2026 |
| `ks_sep` | 1977-2026 |
| `ks_setax` | 1977-2026 |
| `ks_statax` | 1977-2026 |
| `ks_stded` | 1977-2026 |
| `ks_taxinc` | 1977-2026 |
| `ks_taxpayers` | 1977-2026 |
| `ks_xitded` | 1977-2026 |

### KY

| Name | Years |
|---|---|
| `ky_agi` | 1977-2026 |
| `ky_ccc` | 1977-2026 |
| `ky_chcr` | 1977-2026 |
| `ky_deduc` | 1977-2026 |
| `ky_famcr` | 1977-2026 |
| `ky_gapcr` | 1977-2026 |
| `ky_gcred` | 1977-2026 |
| `ky_lowcrd` | 1977-2026 |
| `ky_sep` | 1977-2026 |
| `ky_setax` | 1977-2026 |
| `ky_statax` | 1977-2026 |
| `ky_stded` | 1977-2026 |
| `ky_taxinc` | 1977-2026 |
| `ky_taxinh` | 1977-2026 |
| `ky_taxinw` | 1977-2026 |
| `ky_taxpayers` | 1977-2026 |
| `ky_xitded` | 1977-2026 |

### LA

| Name | Years |
|---|---|
| `la_agi` | 1977-2026 |
| `la_deduc` | 1977-2026 |
| `la_exemp` | 1977-2026 |
| `la_sep` | 1977-2026 |
| `la_statax` | 1977-2026 |
| `la_taxinc` | 1977-2026 |
| `la_txp` | 1977-2026 |

### ME

| Name | Years |
|---|---|
| `me_agi` | 1977-2026 |
| `me_chcr` | 1977-2026 |
| `me_chcrr` | 1977-2026 |
| `me_credit` | 1977-2026 |
| `me_deduc` | 1977-2026 |
| `me_earncr` | 1977-2026 |
| `me_exemp` | 1977-2026 |
| `me_household_income` | 1977-2026 |
| `me_pcred` | 1977-2026 |
| `me_ptfc` | 1977-2026 |
| `me_sep` | 1977-2026 |
| `me_setax` | 1977-2026 |
| `me_statax` | 1977-2026 |
| `me_stded` | 1977-2026 |
| `me_stfc` | 1977-2026 |
| `me_taxinc` | 1977-2026 |
| `me_total_income` | 1977-2026 |
| `me_txp` | 1977-2026 |
| `me_xitded` | 1977-2026 |

### MD

| Name | Years |
|---|---|
| `md_agi` | 1977-2026 |
| `md_deduc` | 1977-2026 |
| `md_exemp` | 1977-2026 |
| `md_pretax` | 1977-2026 |
| `md_senior_credit` | 2022-2026 |
| `md_sep` | 1977-2026 |
| `md_statax` | 1977-2026 |
| `md_stded` | 1977-2026 |
| `md_taxbc` | 1977-2026 |
| `md_taxinc` | 1977-2026 |
| `md_taxpayers` | 1977-2026 |
| `md_txpded` | 1977-2026 |
| `md_xitded` | 1977-2026 |

### MA

| Name | Years |
|---|---|
| `ma_c183` | 1977-2026 |
| `ma_c183_spouse` | 1977-2026 |
| `ma_schede` | 1977-2026 |
| `ma_setax` | 1977-2026 |
| `ma_untax` | 1977-2026 |

### MI

| Name | Years |
|---|---|
| `mi_household_income` | 1977-2026 |
| `mi_household_income_undeflated` | 1977-2026 |
| `mi_setax` | 1977-2026 |

### MN

| Name | Years |
|---|---|
| `mn_agi` | 1977-2026 |
| `mn_agi_after_fedtax` | 1977-2026 |
| `mn_business` | 1977-2026 |
| `mn_chcr` | 1977-2026 |
| `mn_credit` | 1977-2026 |
| `mn_exemp` | 1977-2026 |
| `mn_fed_agi` | 1977-2026 |
| `mn_fedtax` | 1977-2026 |
| `mn_household_income` | 1977-2026 |
| `mn_pcred` | 1977-2026 |
| `mn_refund_income` | 1989-2026 |
| `mn_regular_tax` | 1977-2026 |
| `mn_setax` | 1977-2026 |
| `mn_stded` | 1977-2026 |
| `mn_tax_after_amt` | 1977-2026 |
| `mn_taxinc` | 1977-2026 |
| `mn_work` | 1977-2026 |
| `mn_xitded` | 1977-2026 |

### MS

| Name | Years |
|---|---|
| `ms_agi` | 1977-2026 |
| `ms_deduc` | 1977-2026 |
| `ms_divexc` | 1977-2026 |
| `ms_exemp` | 1977-2026 |
| `ms_setax` | 1977-2026 |
| `ms_stded` | 1977-2026 |
| `ms_table_tax` | 1977-2026 |
| `ms_taxinc` | 1977-2026 |
| `ms_xitded` | 1977-2026 |

### MO

| Name | Years |
|---|---|
| `mo_deduc` | 1977-2026 |
| `mo_exemp` | 1977-2026 |
| `mo_fedtax` | 1977-2026 |
| `mo_household_income` | 1977-2026 |
| `mo_setax` | 1977-2026 |
| `mo_taxinc` | 1977-2026 |
| `mo_taxinc_h` | 1977-2026 |
| `mo_taxinc_w` | 1977-2026 |

### MT

| Name | Years |
|---|---|
| `mt_agi` | 1977-2026 |
| `mt_capgn` | 1977-2026 |
| `mt_half_setax` | 1977-2026 |
| `mt_household_income_undeflated` | 1977-2026 |
| `mt_stded` | 1977-2026 |
| `mt_table_tax` | 1977-2026 |
| `mt_tax` | 1977-2026 |
| `mt_taxinc` | 1977-2026 |
| `mt_ui` | 1977-2026 |
| `mt_xitded` | 1977-2026 |

### NE

| Name | Years |
|---|---|
| `ne_rt` | 1993-2026 |
| `ne_table_tax` | 1993-2026 |
| `ne_tax_before_credits` | 1977-2026 |
| `ne_taxinc` | 1987-2026 |

### NH

| Name | Years |
|---|---|
| `nh_income` | 1977-2026 |

### NJ

| Name | Years |
|---|---|
| `nj_agi` | 1977-2026 |
| `nj_capgn` | 1977-2026 |
| `nj_dividends` | 1977-2026 |
| `nj_household_income_undeflated` | 1977-2026 |
| `nj_schede` | 1977-2026 |
| `nj_tax` | 1977-2026 |
| `nj_taxinc` | 1977-2026 |
| `nj_taxinc_final` | 1977-2026 |
| `nj_taxinc_property` | 1996-2026 |

### NM

| Name | Years |
|---|---|
| `nm_agi` | 1977-2026 |
| `nm_business` | 1977-2026 |
| `nm_deduc` | 1977-2026 |
| `nm_fed_agi` | 1977-2026 |
| `nm_household_income` | 1977-2026 |
| `nm_modagi` | 1977-2026 |
| `nm_stded` | 1977-2026 |
| `nm_table_tax` | 1977-2026 |
| `nm_taxinc` | 1977-2026 |
| `nm_xitded` | 1977-2026 |

### NY

| Name | Years |
|---|---|
| `ny_after_child_care` | 1977-2026 |
| `ny_after_credits` | 1977-2026 |
| `ny_after_household` | 1977-2026 |
| `ny_agi` | 1977-2026 |
| `ny_agieic` | 1977-2026 |
| `ny_before_relief` | 1977-2026 |
| `ny_capgn` | 1977-2026 |
| `ny_chcr` | 1977-2026 |
| `ny_chcr1` | 2018-2024 |
| `ny_ctcred` | 2018-2024 |
| `ny_deduc` | 1977-2026 |
| `ny_dividends` | 1977-2026 |
| `ny_eitc` | 2020-2026 |
| `ny_exemp` | 1977-2026 |
| `ny_famded` | 1977-2026 |
| `ny_fed_agi` | 1977-2026 |
| `ny_hcred` | 1977-2026 |
| `ny_household_income_undeflated` | 1977-2026 |
| `ny_pcred` | 1977-2026 |
| `ny_precrd` | 2018-2024 |
| `ny_reald` | 1977-2026 |
| `ny_recaptured` | 1977-2026 |
| `ny_rt` | 1977-2026 |
| `ny_stded` | 1977-2026 |
| `ny_table_tax` | 1977-2026 |
| `ny_taxbc` | 1977-2026 |
| `ny_taxbca` | 1977-2026 |
| `ny_taxinc` | 1977-2026 |
| `ny_taxy` | 1977-2026 |
| `ny_ui` | 1977-2026 |
| `ny_xitded` | 1977-2026 |

### NC

| Name | Years |
|---|---|
| `nc_agi` | 1977-2026 |
| `nc_ch` | 1977-2026 |
| `nc_chcr` | 1977-2026 |
| `nc_deduc` | 1989-2026 |
| `nc_detail_agi` | 1977-2026 |
| `nc_detail_exemp` | 1977-2026 |
| `nc_detail_lcred` | 1977-2026 |
| `nc_detail_rate` | 1977-2026 |
| `nc_detail_stded` | 1977-2026 |
| `nc_detail_xitded` | 1977-2026 |
| `nc_single_agi` | 1977-1988 |
| `nc_single_tax` | 1977-1988 |
| `nc_single_taxinc` | 1977-1988 |
| `nc_statax` | 1977-2026 |
| `nc_staxh` | 1977-1988 |
| `nc_staxh_lc` | 1977-1988 |
| `nc_staxw` | 1977-1988 |
| `nc_staxw_lc` | 1977-1988 |
| `nc_taxinc` | 1977-2026 |
| `nc_taxyh` | 1977-1988 |
| `nc_taxyw` | 1977-1988 |
| `nc_ui` | 1977-2026 |
| `nc_xitded` | 1977-1988 |
| `nc_yh` | 1977-1988 |
| `nc_yh_net` | 1977-1988 |
| `nc_yw_net` | 1977-1988 |

### ND

| Name | Years |
|---|---|
| `nd_agi` | 1977-1986 |
| `nd_statax` | 1977-2026 |
| `nd_tax_before_credits` | 1977-2026 |
| `nd_taxinc` | 1977-2026 |

### OH

| Name | Years |
|---|---|
| `oh_agi` | 1977-2026 |
| `oh_businc` | 1977-2026 |
| `oh_joint_eligible` | 1977-2026 |
| `oh_statax` | 1989-2026 |
| `oh_stax1` | 1983-1988 |
| `oh_stax2` | 1983-1988 |
| `oh_taxinc` | 1977-2026 |

### OK

| Name | Years |
|---|---|
| `ok_agi` | 1977-2026 |
| `ok_household_income` | 1977-2026 |
| `ok_household_income_undeflated` | 1977-2026 |
| `ok_perc2` | 1977-2005 |
| `ok_tax_before_credits` | 1977-2026 |
| `ok_taxinc` | 2006-2026 |
| `ok_taxya` | 1977-2005 |
| `ok_taxyb` | 1977-2005 |
| `ok_ui` | 1977-2026 |

### OR

| Name | Years |
|---|---|
| `or_agi` | 1977-2026 |
| `or_chcr` | 1977-2026 |
| `or_earncr` | 1977-2026 |
| `or_famcr` | 1977-2026 |
| `or_fedtax` | 1977-2026 |
| `or_gcred` | 1977-2026 |
| `or_taxbc` | 1977-2026 |
| `or_taxinc` | 1977-2026 |
| `or_ui` | 1977-2026 |

### PA

| Name | Years |
|---|---|
| `pa_schede` | 1977-2026 |
| `pa_taxinc` | 1977-2026 |

### RI

| Name | Years |
|---|---|
| `ri_agi` | 1977-2026 |
| `ri_household_income_undeflated` | 1977-2026 |
| `ri_statax` | 1977-2026 |
| `ri_taxinc` | 2001-2026 |
| `ri_ui` | 1977-2026 |

### SC

| Name | Years |
|---|---|
| `sc_agi` | 1977-2026 |
| `sc_federal_tax_1980` | 1981-1984 |
| `sc_tax_before_credits` | 1985-2026 |
| `sc_taxinc` | 1977-2026 |
| `sc_ui` | 1977-2026 |

### TN

| Name | Years |
|---|---|
| `tn_household_income` | 1977-2026 |

### UT

| Name | Years |
|---|---|
| `ut_taxinc` | 1977-2007 |

### VT

| Name | Years |
|---|---|
| `vt_household_income` | 1977-2026 |
| `vt_schede` | 1977-2026 |
| `vt_setax` | 1977-2026 |
| `vt_tax_before_credits` | 1977-2026 |
| `vt_taxinc` | 2001-2026 |
| `vt_ui` | 1977-2026 |

### VA

| Name | Years |
|---|---|
| `va_agi` | 1977-2026 |
| `va_agi_after_age` | 1977-2026 |
| `va_elder` | 1977-2026 |
| `va_schede` | 1977-2026 |
| `va_statax` | 1977-2026 |
| `va_stded` | 1977-2026 |
| `va_taxinc` | 1977-2026 |
| `va_xitded` | 1977-2026 |

### WA

No values beyond the state worksheet.

### WV

| Name | Years |
|---|---|
| `wv_agi` | 1977-2026 |
| `wv_tax_before_credits` | 1977-2026 |
| `wv_taxinc` | 1977-2026 |
| `wv_total_income` | 1977-2026 |

### WI

| Name | Years |
|---|---|
| `wi_after_amt` | 1977-2026 |
| `wi_agi` | 1977-2026 |
| `wi_amt` | 1977-2026 |
| `wi_household_income_undeflated` | 1977-2026 |
| `wi_stded` | 1977-2026 |
| `wi_tax_before_credits` | 1977-2026 |
| `wi_taxinc` | 1977-2026 |
| `wi_ui` | 1977-2026 |
| `wi_xitded` | 1977-2026 |
