"""One row per statutory correction: an input record, the column it changes,
and that column's value in each calculation mode. Run by
tests/test_statutory_corrections.py. The taxsim values are taxsim mode's, which
matches taxsim2026.exe (compiled from taxsim_2026_11_09.f) on every row's federal
and state tax."""

from typing import Any


def _case(
    correction: str,
    description: str,
    column: str,
    taxsim: float,
    statutory: float,
    **inputs: Any,
) -> dict[str, Any]:
    return {
        "correction": correction,
        "description": description,
        "column": column,
        "taxsim": taxsim,
        "statutory": statutory,
        "inputs": {"mstat": 1, "state": 0, **inputs},
    }


CASES = [
    # Provisional income adds tax-exempt interest, not nontaxable transfers.
    # Statutory: 0.5 * ($20,000 of pensions + half of $20,000 of benefits - $25,000).
    _case(
        "FED-INCOME-003", "single retiree with transfers", "taxable_social_security",
        9_600.0, 2_500.0, year=2019, page=70, gssi=20_000, pensions=20_000, transfers=10_000,
    ),
    # The spouse's business income is taxed in the spouse's own wage-base room:
    # 12.4% * 92.35% * $50,000 more OASDI.
    _case(
        "FED-PAYROLL-005", "spouse business income with primary wages over the base", "fica",
        28_044.57, 27_604.38, year=2019, mstat=2, pwages=140_000, sbusinc=50_000,
    ),
    # The employer's OASDI half has no wage-base cap in the 2026 build:
    # 6.2% * ($300,000 - $132,900) more.
    _case(
        "FED-PAYROLL-007", "wages over the base", "fica",
        36_439.80, 26_079.60, year=2019, pwages=300_000,
    ),
    # Self-employment Medicare tax is capped by itself in the 2026 build, not after wages.
    _case(
        "FED-PAYROLL-008", "1980 wages over the Medicare base with self-employment income", "fica",
        3_698.62, 3_175.34, year=1980, pwages=30_000, psemp=50_000,
    ),
    # TAXSIM gives separate returns the $200,000 single Additional Medicare threshold ($125,000 in law).
    _case(
        "FED-PAYROLL-009", "2013 married separate return with $260,000 of wages", "addmed",
        540.0, 1_215.0, year=2013, mstat=6, pwages=260_000,
    ),
    # TAXSIM's regular-tax 20% threshold for single filers is $100 below the published one.
    _case(
        "FED-INCOME-015", "2022 single with large capital gains", "fiitax",
        145_670.50, 145_665.50, year=2022, pwages=400_000, dividends=50_000, ltcg=100_000, stcg=10_000,
    ),
    # TAXSIM's dependent standard deduction minimum is stale.
    _case(
        "FED-INCOME-016", "2022 dependent filer", "standard_deduction",
        1_100.0, 1_150.0, year=2022, mstat=8, pwages=500,
    ),
    _case(
        "FED-INCOME-016", "1995 dependent filer", "standard_deduction",
        600.0, 650.0, year=1995, mstat=8, pwages=500,
    ),
    # The 2011-2012 payroll tax holiday cut self-employment OASDI to 10.4%; TAXSIM keeps 11.4%.
    # Statutory: $50,000 x 92.35% x 13.3%.
    _case(
        "FED-PAYROLL-010", "2011 self-employment income", "fica",
        6_603.03, 6_141.28, year=2011, psemp=50_000,
    ),
    # TAXSIM gives every 2021 separate return the credit; the law requires a qualifying child.
    _case(
        "FED-INCOME-017", "2021 childless separate return", "eitc",
        1_502.0, 0.0, year=2021, mstat=6, pwages=10_000, page=30,
    ),
    # TAXSIM's 2008 rebate has no $300 minimum; the worksheet raises $105 of tax to $300.
    _case(
        "FED-INCOME-018", "2008 low-wage single filer", "economic_stimulus_rebate",
        105.0, 300.0, year=2008, pwages=10_000,
    ),
    # TAXSIM's 2011-2012 earned income subtracts S corporation income it never added.
    _case(
        "FED-INCOME-019", "2011 wages and S corporation income", "federal_earned_income",
        0.0, 40_000.0, year=2011, pwages=40_000, scorp=60_000,
    ),
    # TAXSIM keeps this record's itemize-forced pass (its 2008 rebate pays $300 per child there) and,
    # with no taxable income, drops the itemizing and reports no itemized total. Statutory: $20,000.
    _case(
        "FED-INCOME-020", "2008 low-wage itemizer with children", "itemized_deduction",
        0.0, 20_000.0, year=2008, pwages=2_000, mortgage=20_000, depx=2, dep13=2, dep17=2, dep18=2,
    ),
    # TAXSIM's 2011-2012 payroll-tax step of the additional child credit reads a figure it never sets. Interest above the
    # investment income limit removes the EITC; statutory: 5.65% of the $4,000 of wages.
    _case(
        "FED-INCOME-021", "2012 parent of three with low wages and interest", "federal_additional_child_tax_credit",
        150.0, 226.0, year=2012, pwages=4_000, intrec=4_000, depx=3, dep13=3, dep17=3, dep18=3,
    ),
    # TAXSIM's child care limit before 1987 is the couple's combined earnings; statutory: the lower spouse's ($0).
    _case(
        "FED-INCOME-022", "1984 couple with one earner and child care", "federal_child_and_dependent_care_credit",
        480.0, 0.0, year=1984, mstat=2, pwages=30_000, childcare=3_000, depx=1, dep13=1, dep17=1, dep18=1,
    ),
    # From 1987 TAXSIM counts 92.35% of the spouse's $2,000 of self-employment income; statutory: $2,000 less half the
    # self-employment tax.
    _case(
        "FED-INCOME-022", "2015 couple, one spouse self-employed, with child care", "federal_child_and_dependent_care_credit",
        490.76, 483.26, year=2015, mstat=2, pwages=30_000, ssemp=2_000, childcare=3_000, depx=1, dep13=1, dep17=1, dep18=1,
    ),
    # TAXSIM's taxable income floors a dependent's deduction at its offset 2015 minimum ($1,250); statutory: $1,050.
    _case(
        "FED-INCOME-023", "2015 dependent with a self-employment loss", "federal_taxable_income",
        8_850.0, 9_050.0, year=2015, mstat=8, pwages=1_000, psemp=-900, intrec=10_000,
    ),
    # TAXSIM adds a net Schedule E loss (S corporation included) back to the earned income credit's phase-out income
    # after 2001; statutory: AGI from 2002.
    _case(
        "FED-INCOME-027", "2012 parent with an S corporation loss", "federal_earned_income_tax_credit",
        2385.98, 2625.68, year=2012, pwages=20_000, intrec=2_000, scorp=-1_500, depx=1, age1=5, dep13=1, dep17=1, dep18=1,
    ),
    # TAXSIM adds back a capital loss before 1996; statutory: AGI.
    _case(
        "FED-INCOME-027", "1995 parent with a capital loss", "federal_earned_income_tax_credit",
        1820.74, 2060.44, year=1995, pwages=11_000, intrec=2_000, ltcg=-1_500, depx=1, age1=5, dep13=1, dep17=1, dep18=1,
    ),
    # TAXSIM adds nothing back for a 1996 Schedule E loss; statutory: modified AGI adds it back.
    _case(
        "FED-INCOME-027", "1996 parent with a rental loss", "federal_earned_income_tax_credit",
        2152.0, 1929.88, year=1996, pwages=11_000, intrec=2_000, otherprop=-1_500, depx=1, age1=5, dep13=1, dep17=1, dep18=1,
    ),
    # State income tax counts against investment income up to the itemized deduction's limit; TAXSIM stops at $10,000.
    # Statutory: 3.8% of $100,000 less a quarter of the $31,232 deducted.
    _case(
        "FED-INCOME-028", "2025 California single with $100,000 of interest", "federal_net_investment_income_tax",
        3_705.00, 3_503.29, year=2025, state=5, page=40, pwages=300_000, intrec=100_000, proptax=5_000, mortgage=30_000,
    ),
    # Sales tax does not count (3.8% of $100,000); TAXSIM counts it.
    _case(
        "FED-INCOME-028", "2025 Texas single with $100,000 of interest", "federal_net_investment_income_tax",
        3_776.81, 3_800.00, year=2025, state=44, page=40, pwages=300_000, intrec=100_000, proptax=5_000, mortgage=30_000,
    ),
    # TAXSIM's 2026 excess business loss threshold is the 2025 $313,000; statutory: $256,000.
    _case(
        "FED-INCOME-024", "2026 wages and a large self-employment loss", "federal_adjusted_gross_income",
        187_000.0, 244_000.0, year=2026, pwages=500_000, psemp=-400_000,
    ),
    # TAXSIM gives a dependent's return a $0 excess business loss threshold; statutory: the single threshold.
    _case(
        "FED-INCOME-025", "2024 dependent with a self-employment loss", "federal_adjusted_gross_income",
        11_000.0, 10_100.0, year=2024, mstat=8, pwages=1_000, psemp=-900, intrec=10_000,
    ),
    # TAXSIM's excess business loss leaves out the business inputs; statutory: the loss beyond $305,000 is disallowed.
    _case(
        "FED-INCOME-026", "2024 wages and a large business-input loss", "federal_adjusted_gross_income",
        100_000.0, 195_000.0, year=2024, pwages=500_000, pbusinc=-400_000,
    ),
    # v42 reports earnings under the wage base: $168,600 for the primary earner in 2024
    # plus the spouse's $40,000.
    _case(
        "FED-PAYROLL-006", "couple with one earner over the wage base", "federal_social_security_taxable_earnings",
        0.0, 208_600.0, year=2024, mstat=2, pwages=200_000, swages=40_000,
    ),
    # AMT is owed before 2000.
    _case(
        "FED-INCOME-004", "1995 itemizer owing AMT", "fiitax",
        66_500.00, 66_500.00, year=1995, pwages=250_000, proptax=60_000,
    ),
    # Nonrefundable credits apply before 1998: 20% of $2,400 of child care.
    _case(
        "FED-INCOME-005", "1995 child care credit", "ccc",
        0.0, 480.0, year=1995, depx=1, dep13=1, dep17=1, dep18=1, pwages=30_000, childcare=2_400,
    ),
    # The 1995 elderly credit ($637.50) limited to tax.
    _case(
        "FED-INCOME-005", "1995 elderly credit", "elderly_credit",
        0.0, 247.50, year=1995, page=70, pensions=9_000,
    ),
    # A joint return's AGI threshold is $10,000 with one spouse 65 or older:
    # 15% * ($5,000 - 0.5 * ($12,000 - $10,000)).
    _case(
        "FED-INCOME-006", "couple with one spouse 65", "federal_elder",
        412.50, 600.0, year=2019, mstat=2, page=70, sage=60, pensions=12_000,
    ),
    # The itemized-deduction limit (3% of AGI over $100,000) is not added to
    # AMT income from 1991.
    _case(
        "FED-INCOME-007", "1991 itemizer AMT income", "amt_income",
        151_500.0, 150_000.0, year=1991, pwages=150_000, proptax=20_000,
    ),
    # The young-filer AMT exemption cap applies only to dependents. The
    # executable ignores ages, so its taxsim value is 0 (the source gives 397.50).
    _case(
        "FED-INCOME-008", "12-year-old filer with dividends, not a dependent", "amt",
        397.50, 0.0, year=2010, page=12, dividends=60_000,
    ),
    # 1998-2000: three children make the unused $352.50 of credit refundable,
    # within employee payroll tax ($1,912.50) less the EITC ($1,175.08).
    _case(
        "FED-INCOME-009", "1999 head of household with three children", "actc",
        0.0, 352.50, year=1999, depx=3, dep13=3, dep17=3, dep18=3, pwages=25_000,
    ),
    # Business income is income before 1987.
    _case(
        "FED-INCOME-010", "1985 business income", "agi",
        50_000.0, 50_000.0, year=1985, pwages=30_000, pbusinc=20_000,
    ),
    _case(
        "FED-INCOME-010", "1975 business income", "agi",
        50_000.0, 50_000.0, year=1975, pwages=30_000, pbusinc=20_000,
    ),
    # The 1979 dividend exclusion ($200 joint).
    _case(
        "FED-INCOME-011", "1979 couple with dividends", "agi",
        35_000.0, 34_800.0, year=1979, mstat=2, pwages=30_000, dividends=5_000,
    ),
    # The elderly credit, 15% * ($5,000 - 0.5 * $500), limited to $438.80 of tax.
    _case(
        "FED-INCOME-012", "1985 aged single with pensions", "fiitax",
        438.80, 0.0, year=1985, page=70, pensions=8_000,
    ),
    # Housing interest reduces the 1983-1986 minimum-tax base.
    _case(
        "FED-INCOME-013", "1985 itemizer with gains and mortgage interest", "pre1987_alminy",
        500_000.0, 440_000.0, year=1985, mstat=2, pwages=200_000, ltcg=300_000, mortgage=60_000, proptax=5_000,
    ),
    # 1977-1978 preference income is the excluded half of the gain, not wages.
    _case(
        "FED-INCOME-014", "1977 itemizer with gains", "pre1987_pref",
        170_000.0, 20_000.0, year=1977, mstat=2, pwages=150_000, ltcg=40_000, proptax=40_000, mortgage=20_000,
    ),
    # The analytic federal rate that piggyback states report keeps the 1981
    # rate reduction (Nebraska: 22% of 30% * 0.9875) and counts the child
    # tax credit phaseout as 5 points (Vermont: 25% of 36%).
    _case(
        "FED-RATE-001", "Nebraska 1981 bracket rate", "state_marginal_rate_percent",
        6.60, 6.5175, year=1981, state=28, pwages=30_000,
    ),
    _case(
        "FED-RATE-001", "Vermont 1999 couple in the child credit phaseout", "state_marginal_rate_percent",
        7.7625, 9.0, year=1999, state=46, mstat=2, depx=2, dep13=2, dep17=2, dep18=2, pwages=125_000,
    ),
    # Before 1987 state child care credits read the federal credit, which
    # TAXSIM's early federal routine never fills (DC: 30% of $480).
    _case(
        "STATE-CCC-001", "DC 1985 child care", "dc_chcr",
        0.0, 144.0, year=1985, state=9, depx=1, dep13=1, pwages=20_000, childcare=2_000,
    ),
    # The 2007 married split uses 2007 rates, not 2006's.
    _case(
        "DC-004", "DC 2007 two-earner couple", "siitax",
        3_315.0, 2_870.0, year=2007, state=9, mstat=2, pwages=30_000, swages=30_000,
    ),
    # The dependent-filer low-income credit uses the year's rates: 4% of
    # $1,300 in 2010, not the 2000 table's 5%.
    _case(
        "DC-005", "DC 2010 dependent filer", "dc_ycr",
        65.0, 52.0, year=2010, state=9, mstat=8, pwages=5_000,
    ),
    # The reported rate is that of DC taxable income ($12,500: 6%), not of
    # the dependent filer's credit, which TAXSIM looks up last (5%).
    _case(
        "DC-006", "DC 2010 dependent filer's reported rate", "state_marginal_rate_percent",
        5.0, 6.0, year=2010, state=9, mstat=8, pwages=4_500, ltcg=12_000,
    ),
    # Iowa 1980: 5% of the $400 federal credit. New York 1985: 20% of $480.
    _case(
        "STATE-CCC-001", "Iowa 1980 child care", "state_child_and_dependent_care_credit",
        0.0, 20.0, year=1980, state=16, depx=1, dep13=1, dep17=1, dep18=1, pwages=15_000, childcare=2_000,
    ),
    _case(
        "STATE-CCC-001", "New York 1985 child care", "state_child_and_dependent_care_credit",
        0.0, 96.0, year=1985, state=33, depx=1, dep13=1, dep17=1, dep18=1, pwages=20_000, childcare=2_000,
    ),
    _case(
        "STATE-CCC-001", "Minnesota 1985 child care", "state_child_and_dependent_care_credit",
        616.0, 456.0, year=1985, state=24, depx=1, dep13=1, dep17=1, dep18=1, pwages=12_000, childcare=2_000,
    ),
    # Iowa's 2010 joint caps by number of children ($38,665 for one child),
    # and no caps outside 2010: 7% and 15% of the federal credit.
    _case(
        "IA-001", "Iowa 2010 couple with one child", "ia_earncr",
        0.0, 213.50, year=2010, state=16, mstat=2, depx=1, dep13=1, dep17=1, dep18=1, pwages=20_000,
    ),
    _case(
        "IA-001", "Iowa 2019 single parent above the 2010 cap", "ia_earncr",
        74.19, 74.19, year=2019, state=16, depx=1, dep13=1, dep17=1, dep18=1, pwages=38_000,
    ),
    # Illinois 2000-2002: the EITC is limited to tax after the property tax
    # credit, subtracted once ($165 left, not $90).
    _case(
        "IL-002", "Illinois 2001 parent with property tax", "il_eitc",
        190.82, 165.0, year=2001, state=14, depx=2, dep13=2, dep17=2, dep18=2, pwages=14_000, proptax=1_500,
    ),
    # Kentucky suspends the itemized limitation 2010-2012 (the 2011 Schedule
    # A has none).
    _case(
        "KY-002", "Kentucky 2011 high-income itemizer", "state_itemized_deductions",
        43_086.50, 50_000.0, year=2011, state=18, mstat=2, pwages=400_000, proptax=20_000, mortgage=30_000,
    ),
    # Massachusetts: the child care deduction ($4,800 per child) through 2020,
    # and no exemption carryover to interest on a separate return.
    _case(
        "MA-002", "Massachusetts 2015 parent with child care", "siitax",
        2_163.0, 2_039.40, year=2015, state=22, depx=2, dep13=2, dep17=2, dep18=2, pwages=60_000, childcare=10_000,
    ),
    _case(
        "MA-003", "Massachusetts 1986 separate return with interest", "siitax",
        872.85, 1_000.0, year=1986, state=22, mstat=6, pwages=1_000, intrec=10_000,
    ),
    # Maryland 2021 single minimum standard deduction ($1,550; Resident
    # Booklet Instruction 16), in both modes. The executable gives $2,300.
    _case(
        "MD-BOTH-001", "Maryland 2021 dependent filer", "state_standard_deduction",
        1_550.0, 1_550.0, year=2021, state=21, mstat=8, pwages=5_000,
    ),
    # TAXSIM limits Maryland's child care subtraction to wages; statutory: the federal Form 2441 earnings limit, which
    # counts self-employment income.
    _case(
        "MD-001", "Maryland 2023 single parent with self-employment income", "state_adjusted_gross_income",
        18_587.05, 16_587.05, year=2023, state=21, pwages=1_000, psemp=20_000, depx=1, age1=4, dep13=1, dep17=1, dep18=1,
        childcare=3_000,
    ),
    # Michigan 2013-2022 retirement tiers by birth year: born before 1946,
    # pensions up to the cap; born 1946-1952 and under 67, at most $20,000
    # of pensions.
    _case(
        "MI-001", "Michigan 2017 age 80 with $30,000 of pensions", "state_taxable_income",
        36_000.0, 36_000.0, year=2017, state=23, page=80, pwages=40_000, pensions=30_000,
    ),
    _case(
        "MI-001", "Michigan 2017 age 66 with $10,000 of pensions", "state_taxable_income",
        36_000.0, 36_000.0, year=2017, state=23, page=66, pwages=40_000, pensions=10_000,
    ),
    # Minnesota: the 1978-1984 homemaker credit goes to filers who are not
    # dependents; the Working Family Credit's 1998 childless phase-in (1.2%
    # of $4,000), 2012 joint thresholds, and 2014-2021 tables by children.
    _case(
        "MN-002", "Minnesota 1980 single parent homemaker", "siitax",
        1_278.12, 1_228.12, year=1980, state=24, depx=1, dep13=1, dep17=1, dep18=1, intrec=20_000,
    ),
    _case(
        "MN-003", "Minnesota 1998 childless worker", "mn_work",
        70.20, 48.0, year=1998, state=24, pwages=4_000,
    ),
    _case(
        "MN-004", "Minnesota 2012 couple with one child", "mn_work",
        680.26, 949.0, year=2012, state=24, mstat=2, depx=1, dep13=1, dep17=1, dep18=1, pwages=25_000,
    ),
    _case(
        "MN-005", "Minnesota 2019 single parent of two", "mn_work",
        2_156.0, 2_156.0, year=2019, state=24, depx=2, dep13=2, dep17=2, dep18=2, pwages=25_000,
    ),
    _case(
        "MN-005", "Minnesota 2019 couple with three children", "mn_work",
        2_500.0, 2_500.0, year=2019, state=24, mstat=2, depx=3, dep13=3, dep17=3, dep18=3, pwages=33_000,
    ),
    # Minnesota 2017 on: above the threshold the credit is the lesser of the
    # federal-based credit ($400) and $600 less 5% of the excess; TAXSIM pays the whole $400 within
    # $50,000 of the threshold.
    _case(
        "MN-006", "Minnesota 2018 parent above the threshold", "state_child_and_dependent_care_credit",
        400.0, 399.50, year=2018, state=24, depx=1, dep13=1, dep17=1, dep18=1, pwages=55_000, childcare=2_000,
    ),
    # Minnesota: a household with rent and property tax gets both refunds.
    _case(
        "MN-007", "Minnesota 2015 renter who also paid property tax", "mn_pcred",
        0.0, 1_855.10, year=2015, state=24, pwages=20_000, rentpaid=6_000, proptax=2_000,
    ),
    # Missouri: before 1991 no Medicare tax on wages above the Social
    # Security base (1.45% of $20,400 less in the payroll deduction).
    _case(
        "STATE-SOCSEC-001", "Missouri 1985 itemizing couple", "state_itemized_deductions",
        0.0, 11_496.80, year=1985, state=26, mstat=2, pwages=60_000, swages=10_000, proptax=8_000,
    ),
    # Missouri property credit: tax paid up to the maximum, less the income
    # percentage (1/16 of 1% in the first step above the base).
    _case(
        "MO-001", "Missouri 2010 aged owner with $300 of property tax", "state_property_tax_credit",
        293.75, 300.0, year=2010, state=26, page=70, pensions=10_000, proptax=300,
    ),
    _case(
        "MO-001", "Missouri 2010 aged owner just above the base", "state_property_tax_credit",
        0.0, 291.0, year=2010, state=26, page=70, pensions=14_400, proptax=300,
    ),
    # Mississippi 1977-1978: excess charity is floored at 0, so 20% of AGI
    # is not added to itemized deductions.
    _case(
        "MS-001", "Mississippi 1977 single", "siitax",
        394.26, 540.0, year=1977, state=25, pwages=20_000,
    ),
    # Montana: subtract only the federally taxed unemployment ($5,600 of
    # $8,000 in 2009); a separate filer's capital loss once; no itemized
    # limit 2010-2012; the Social Security worksheet floored at 0.
    _case(
        "MT-001", "Montana 2009 single with unemployment", "state_adjusted_gross_income",
        17_600.0, 20_000.0, year=2009, state=27, pwages=20_000, ui=8_000,
    ),
    _case(
        "MT-002", "Montana 2015 separate filer with a capital loss", "state_adjusted_gross_income",
        37_000.0, 38_500.0, year=2015, state=27, mstat=6, pwages=40_000, ltcg=-5_000,
    ),
    _case(
        "MT-003", "Montana 2011 high-income itemizer", "state_itemized_deductions",
        53_086.50, 60_000.0, year=2011, state=27, mstat=2, pwages=400_000, proptax=20_000, mortgage=30_000,
    ),
    _case(
        "MT-004", "Montana 2015 retiree below the Social Security base", "state_adjusted_gross_income",
        18.4, 18.40, year=2015, state=27, page=70, gssi=20_000, pensions=4_000,
    ),
    # North Carolina: the joint child care credit counts both children (7%
    # of $4,400) and comes off one spouse's tax; 1989-1990 joint returns use
    # the married table without income splitting.
    _case(
        "NC-001", "North Carolina 1985 couple with two children", "nc_chcr",
        154.0, 308.0, year=1985, state=34, mstat=2, depx=2, dep13=2, dep17=2, dep18=2,
        pwages=30_000, swages=25_000, childcare=5_000,
    ),
    _case(
        "NC-002", "North Carolina 1985 couple with similar earnings", "siitax",
        1_653.0, 1_793.0, year=1985, state=34, mstat=2, depx=1, dep13=1, dep17=1, dep18=1,
        pwages=20_000, swages=19_000, childcare=2_000,
    ),
    _case(
        "NC-003", "North Carolina 1989 one-earner couple", "siitax",
        1_860.0, 1_952.50, year=1989, state=34, mstat=2, pwages=40_000,
    ),
    # North Dakota 1987-2000 long form: state income tax is added back only
    # when it was deducted federally.
    _case(
        "ND-001", "North Dakota 1995 nonitemizer", "nd_taxinc",
        20_527.65, 20_027.50, year=1995, state=35, pwages=30_000,
    ),
    # Nebraska 1993-2017: a single filer's additional tax is added once.
    _case(
        "NE-001", "Nebraska 1995 single with $200,000", "siitax",
        13_661.60, 13_351.98, year=1995, state=28, pwages=200_000,
    ),
    # New Jersey allows no capital-loss deduction.
    _case(
        "NJ-002", "New Jersey 2015 single with a $12,000 loss", "nj_agi",
        40_000.0, 40_000.0, year=2015, state=31, pwages=40_000, ltcg=-12_000,
    ),
    # New Mexico: 1984-1989 benefits are subtracted, not added again; the
    # low-income rebate counts a taxpayer 65 or older once.
    _case(
        "NM-001", "New Mexico 1986 retiree", "state_adjusted_gross_income",
        31_000.0, 25_000.0, year=1986, state=32, page=70, pensions=25_000, gssi=12_000,
    ),
    _case(
        "NM-002", "New Mexico 1995 low-income retiree", "siitax",
        -30.0, -20.0, year=1995, state=32, page=70, pensions=5_000, gssi=6_000,
    ),
    # New York: before 1987 a head of household uses the single standard
    # deduction; the 1986 maximum tax table's sixth row; the 1987 tax on
    # unearned income (3% of $70,000 times 70% phased in); no minimum tax
    # without preference items; worksheet 6 phases in from its own bound.
    _case(
        "NY-002", "New York 1985 head of household", "siitax",
        1_129.89, 894.61, year=1985, state=33, depx=1, dep13=1, dep17=1, dep18=1, pwages=20_000,
    ),
    _case(
        "NY-003", "New York 1986 one-earner couple", "siitax",
        4_678.5, 4_678.50, year=1986, state=33, mstat=2, pwages=60_000,
    ),
    _case(
        "NY-004", "New York 1987 couple with dividends and interest", "siitax",
        13_130.0, 14_600.0, year=1987, state=33, mstat=2, pwages=100_000, dividends=50_000, intrec=20_000,
    ),
    _case(
        "NY-005", "New York 2021 low-income head of household", "siitax",
        -4_452.90, -5_889.90, year=2021, state=33, depx=3, dep13=3, dep17=3, dep18=3,
        pwages=16_000, childcare=6_000,
    ),
    _case(
        "NY-006", "New York 2015 single at $230,000", "siitax",
        15_213.85, 14_964.04, year=2015, state=33, pwages=230_000,
    ),
    # The 25% itemized deduction adjustment phases in over $50,000 above $150,000 for a head of household and
    # $100,000 for a separate return; TAXSIM swaps the two.
    _case(
        "NY-008", "New York 2023 head of household over the itemized adjustment threshold", "siitax",
        7_740.00, 7_260.13, year=2023, state=33, depx=1, dep13=1, dep17=1, dep18=1, pwages=160_000,
        proptax=20_000, mortgage=20_000,
    ),
    _case(
        "NY-008", "New York 2023 separate return over the itemized adjustment threshold", "siitax",
        7_325.81, 7_799.75, year=2023, state=33, mstat=6, pwages=160_000, proptax=20_000, mortgage=20_000,
    ),
    _case(
        "NY-009", "New York 2024 separate return with a dependent", "siitax",
        2_171.37, 2_530.00, year=2024, state=33, mstat=6, depx=1, dep13=1, dep17=1, dep18=1, page=40,
        pwages=90_000, proptax=20_000, mortgage=20_000,
    ),
    # New York deducts its own tax over $10,000, so the taxsim value depends on what the first pass deducts (by $0.17).
    # Most of the difference between the modes is New York's own limit on the deduction from 2025.
    _case(
        "STATE-PASS-001", "New York 2025 single with a state tax over the limit", "fiitax",
        44_342.55, 44_174.51, year=2025, state=33, page=40, pwages=250_000, proptax=5_000, mortgage=20_000,
    ),
    # Ohio: before 1989 only joint returns get the joint filing credit; in
    # 1983-1988 the exemption credit is subtracted once.
    _case(
        "OH-001", "Ohio 1980 single with self-employment income", "siitax",
        880.5, 880.50, year=1980, state=36, pwages=30_000, psemp=10_000,
    ),
    _case(
        "OH-002", "Ohio 1988 single with unemployment", "siitax",
        733.39, 737.79, year=1988, state=36, pwages=20_000, ui=8_000,
    ),
    # Oregon: 1981-1984 Oregon's taxable unemployment replaces the federal
    # amount; the 2015 and 2017 surplus credits are paid.
    _case(
        "OR-004", "Oregon 1982 single with unemployment", "or_agi",
        32_000.0, 24_000.0, year=1982, state=38, pwages=20_000, ui=8_000,
    ),
    _case(
        "OR-005", "Oregon 2017 single", "siitax",
        3_361.79, 3_162.50, year=2017, state=38, pwages=50_000,
    ),
    # Oregon in the 2026 build: the 2021 surplus credit is paid, a dependent
    # filer pays no tax from 2022, and the Kids Credit counts children under 13.
    _case(
        "OR-006", "Oregon 2021 single", "siitax",
        3_398.28, 4_155.89, year=2021, state=38, pwages=60_000,
    ),
    _case(
        "OR-008", "Oregon 2022 dependent filer", "siitax",
        0.0, 118.28, year=2022, state=38, mstat=8, pwages=1_000, intrec=3_000,
    ),
    _case(
        "OR-009", "Oregon 2023 parent of a child under 13", "siitax",
        -1_359.55, -359.55, year=2023, state=38, depx=1, dep13=1, dep17=1, dep18=1, pwages=12_000,
    ),
    # Pennsylvania tax forgiveness: eligibility income includes unemployment
    # compensation, and forgiveness falls in 10% steps.
    _case(
        "PA-001", "Pennsylvania 2020 single with unemployment", "siitax",
        147.36, 245.60, year=2020, state=39, pwages=8_000, ui=5_000,
    ),
    _case(
        "PA-001", "Pennsylvania 2020 single $100 over the allowance", "siitax",
        8.10, 20.26, year=2020, state=39, pwages=6_600,
    ),
    # Rhode Island: the 2003-2009 gains rates apply to net long-term gain
    # only; separate returns get half the married standard deduction; the
    # minimum tax subtracts the regular tax once; the 2011-2021 deduction
    # phaseout uses its 20% steps only.
    _case(
        "RI-001", "Rhode Island 2005 short-term gain", "siitax",
        3_160.40, 3_360.40, year=2005, state=40, pwages=60_000, stcg=10_000,
    ),
    _case(
        "RI-002", "Rhode Island 2005 separate return", "siitax",
        2_588.32, 2_878.82, year=2005, state=40, mstat=6, pwages=60_000,
    ),
    _case(
        "RI-003", "Rhode Island 2006 itemizer owing minimum tax", "siitax",
        67_630.26, 69_125.0, year=2006, state=40, pwages=1_000_000, proptax=200_000,
    ),
    _case(
        "RI-004", "Rhode Island 2011 single at $180,000", "state_standard_deduction",
        6_000.0, 4_500.0, year=2011, state=40, pwages=180_000,
    ),
    # South Carolina 1981-1984: the federal tax deduction uses 1980-law tax.
    # South Carolina (2018 on) and Virginia (2000 on) give each spouse their
    # own business income.
    _case(
        "SC-001", "South Carolina 1983 head of household", "siitax",
        209.74, 215.0, year=1983, state=41, depx=1, dep13=1, dep17=1, dep18=1, pwages=12_000, childcare=3_000,
    ),
    _case(
        "FED-PAYROLL-005", "South Carolina 2019 couple with spouse business income", "siitax",
        293.32, 1_936.25, year=2019, state=41, mstat=2, pwages=40_000, sbusinc=30_000,
    ),
    _case(
        "FED-PAYROLL-005", "Virginia 2010 couple with spouse business income", "siitax",
        1_249.05, 2_936.18, year=2010, state=47, mstat=2, pwages=40_000, sbusinc=30_000,
    ),
    # Virginia: the 2003 child care deduction (the $3,000 federal limit);
    # the 2021 itemized limit uses the scaled threshold throughout.
    _case(
        "VA-001", "Virginia 2003 parent with child care", "siitax",
        1_203.0, 1_030.50, year=2003, state=47, depx=1, dep13=1, dep17=1, dep18=1, pwages=30_000, childcare=3_000,
    ),
    _case(
        "VA-002", "Virginia 2021 itemizer at $340,000", "siitax",
        17_332.70, 16_835.39, year=2021, state=47, pwages=340_000, proptax=15_000, mortgage=20_000,
    ),
    # Vermont 1977-1988: no student credit (there is no student input).
    _case(
        "VT-001", "Vermont 1985 single", "siitax",
        746.52, 756.52, year=1985, state=46, pwages=20_000,
    ),
    # Wisconsin: indexed 2015-2018 joint brackets; a 1986 separate-return
    # schedule; the 1983 homestead credit above $10 (80%); the renter school
    # property credit on rent; standard-deduction tiers from their own
    # start; no negative gain exclusion; 1989-1990 homestead reduction on net
    # income; mortgage interest with cents; a halved separate AMT exemption.
    _case(
        "WI-001", "Wisconsin 2016 couple", "siitax",
        2_568.84, 2_561.38, year=2016, state=50, mstat=2, pwages=60_000,
    ),
    _case(
        "WI-002", "Wisconsin 1986 separate return", "siitax",
        1_197.10, 1_197.10, year=1986, state=50, mstat=6, pwages=20_000,
    ),
    _case(
        "WI-003", "Wisconsin 1983 homeowner", "siitax",
        228.82, -566.66, year=1983, state=50, pwages=8_000, proptax=1_000,
    ),
    _case(
        "WI-004", "Wisconsin 2005 renter", "siitax",
        360.19, 160.19, year=2005, state=50, pwages=20_000, rentpaid=6_000,
    ),
    _case(
        "WI-005", "Wisconsin 2005 head of household at $35,000", "siitax",
        1_644.50, 1_644.50, year=2005, state=50, depx=1, dep13=1, dep17=1, dep18=1, pwages=35_000,
    ),
    _case(
        "WI-005", "Wisconsin 1995 separate return at $5,200", "siitax",
        50.21, 52.02, year=1995, state=50, mstat=6, pwages=5_200,
    ),
    _case(
        "WI-006", "Wisconsin 1990 long-term loss and short-term gain", "siitax",
        2_410.10, 2_348.01, year=1990, state=50, pwages=30_000, stcg=10_000, ltcg=-2_000,
    ),
    _case(
        "WI-007", "Wisconsin 1990 homeowner with three dependents", "siitax",
        34.57, -520.43, year=1990, state=50, depx=3, dep13=3, dep17=3, dep18=3, pwages=15_000, proptax=1_500,
    ),
    _case(
        "WI-008", "Wisconsin 2010 separate return with gains", "siitax",
        2_729.18, 3_412.50, year=2010, state=50, mstat=6, pwages=10_000, ltcg=50_000,
    ),
    # West Virginia: the 1984-1986 head-of-household table's 13% row; the
    # disability deduction for filers under 65 with Social Security; no state
    # income tax in 1977-1986 itemized deductions.
    _case(
        "WV-001", "West Virginia 1985 head of household at $90,000", "siitax",
        8_011.62, 8_957.0, year=1985, state=49, depx=1, dep13=1, dep17=1, dep18=1, pwages=90_000,
    ),
    _case(
        "WV-002", "West Virginia 1990 disabled filer under 65", "siitax",
        670.0, 350.0, year=1990, state=49, page=55, gssi=15_000, pensions=20_000,
    ),
    _case(
        "WV-003", "West Virginia 1982 itemizer", "siitax",
        1_204.09, 1_282.0, year=1982, state=49, pwages=40_000, proptax=3_000, mortgage=8_000,
    ),
    # Household income has no leftover $1 from TAXSIM's input reader, and the
    # state worksheet comes from the base calculation, not the marginal-rate
    # run.
    _case(
        "STATE-HHY-002", "Michigan 2015 household income", "state_household_income",
        20_000.0, 20_000.0, year=2015, state=23, pwages=20_000, proptax=2_000,
    ),
    # Ohio through 1988 reports the tax, negated, as its credit total; Wisconsin through 2022 reports none; New
    # York through 2021 counts the household credit twice.
    _case(
        "STATE-CREDIT-001", "Ohio 1985 single filer", "state_total_credits",
        -472.22, 20.0, year=1985, state=36, pwages=20_000,
    ),
    _case(
        "STATE-CREDIT-001", "Wisconsin 2015 couple with two children", "state_total_credits",
        0.0, 610.28, year=2015, state=50, mstat=2, pwages=20_000, depx=2, dep13=2, dep17=2, dep18=2,
    ),
    _case(
        "STATE-CREDIT-001", "New York 1985 head of household", "state_total_credits",
        87.22, 41.39, year=1985, state=33, depx=1, dep13=1, dep17=1, dep18=1, pwages=20_000,
    ),
    # Ohio 1983-1988: both methods get the joint filing credit and the lower
    # tax applies.
    _case(
        "OH-002", "Ohio 1988 two-earner couple", "siitax",
        861.72, 1_020.85, year=1988, state=36, mstat=2, pwages=20_000, swages=20_000,
    ),
]
