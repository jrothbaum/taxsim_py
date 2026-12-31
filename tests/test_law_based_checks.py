"""Federal outputs checked directly against published law, not TAXSIM or an
independent tax calculator. TAXSIM and PolicyEngine can share a bug; this
file exists to catch one that both of them would miss.

Every expected value below is cited to a primary or IRS-sourced reference
directly in the case table, mostly IRS Rev. Proc. 2023-34 (TY2024) and Rev.
Proc. 2024-40 (TY2025), cross-checked against PolicyEngine-US's own sourced
parameters (``policyengine_us/parameters/gov/irs/...``). Cases use
``calculation_mode="statutory"``: TAXSIM-compatibility mode is not expected
to match law where a documented TAXSIM bug applies (see
``docs/statutory_corrections.md``).

Run with ``uv run --group test pytest tests/test_law_based_checks.py -q``.
"""

import polars as pl
import pytest

from taxsim_py import calculate_taxes


def _wage_case(year: int, mstat: int, wages: float, **extra) -> dict:
    return {
        "year": year,
        "state": 0,
        "mstat": mstat,
        "page": 40,
        "sage": 40 if mstat == 2 else 0,
        "pwages": wages,
        **extra,
    }


# (description, case, output column, expected value) - each expected value
# traces to a specific statute or published IRS/SSA figure, independent of
# both TAXSIM and the port's own parameter files.
CASES = [
    (
        "2022 single standard deduction ($12,950, Rev. Proc. 2021-45 p.4):"
        " wages at exactly the deduction leave zero taxable income",
        _wage_case(2022, 1, 12_950),
        "taxable_income",
        0.0,
    ),
    (
        "2023 single standard deduction ($13,850, Rev. Proc. 2022-38 p.4):"
        " wages at exactly the deduction leave zero taxable income",
        _wage_case(2023, 1, 13_850),
        "taxable_income",
        0.0,
    ),
    (
        "2022 single 10% bracket top ($10,275, Rev. Proc. 2021-45 p.4)",
        _wage_case(2022, 1, 12_950 + 10_275),
        "fiitax",
        1_027.50,
    ),
    (
        "2023 single 10% bracket top ($11,000, Rev. Proc. 2022-38 p.4)",
        _wage_case(2023, 1, 13_850 + 11_000),
        "fiitax",
        1_100.0,
    ),
    (
        "2024 single standard deduction ($14,600, Rev. Proc. 2023-34 p.14):"
        " wages at exactly the deduction leave zero taxable income",
        _wage_case(2024, 1, 14_600),
        "taxable_income",
        0.0,
    ),
    (
        "2025 single standard deduction ($15,750, OBBBA H.R.1 2025-07-04,"
        " not a plain inflation step from 2024): wages at exactly the"
        " deduction leave zero taxable income",
        _wage_case(2025, 1, 15_750),
        "taxable_income",
        0.0,
    ),
    (
        "2024 single 10% bracket top ($11,600, Rev. Proc. 2023-34 p.5):"
        " taxable income exactly there owes exactly 10% of it (wages set"
        " well above the childless-EITC phase-out ceiling so the credit"
        " doesn't confound the tax-before-credits check)",
        _wage_case(2024, 1, 14_600 + 11_600),
        "fiitax",
        1_160.0,
    ),
    (
        "2024 qualified business income deduction (IRC 199A, Form 8995 lines 1-15):"
        " $50,000 of business income less half the self-employment tax"
        " (0.9235 x 15.3% = $7,064.78, half $3,532.39, Schedule SE) is $46,467.61"
        " of QBI; 20% of taxable income before the deduction ($46,467.61 - $14,600"
        " = $31,867.61) is $6,373.52, below 20% of QBI ($9,293.52)",
        _wage_case(2024, 1, 0, pbusinc=50_000),
        "qbi_deduction",
        6_373.52,
    ),
    (
        "2024 qualified business income deduction (Form 8995): with $100,000 of"
        " wages, 20% of QBI ($20,000 less half the $2,825.91 SE tax = $18,587.05)"
        " is $3,717.41, below the taxable income limit",
        _wage_case(2024, 1, 100_000, pbusinc=20_000),
        "qbi_deduction",
        3_717.41,
    ),
    (
        "2024 specified service income above the threshold plus phase-in range"
        " ($191,950 + $50,000 single, Rev. Proc. 2023-34 sec. 3.27; IRC"
        " 199A(d)(3)) earns no deduction",
        _wage_case(2024, 1, 300_000, pprofinc=50_000),
        "qbi_deduction",
        0.0,
    ),
    (
        "2023 qualified business income is combined across businesses and spouses"
        " (Form 8995 line 5; IRC 199A(c)(2)): $100,000 of the taxpayer's business"
        " income less half its $14,129.55 self-employment tax, plus the spouse's"
        " $100,000 business loss, is a net loss, so there is no deduction",
        _wage_case(2023, 2, 200_000, pbusinc=100_000, sbusinc=-100_000),
        "qbi_deduction",
        0.0,
    ),
    (
        "2023 a net qualified business loss gives no deduction, never a negative"
        " one (Form 8995 lines 5 and 16): $50,000 of professional income and a"
        " $200,000 S corporation loss",
        _wage_case(2023, 2, 300_000, pprofinc=50_000, scorp=-200_000),
        "qbi_deduction",
        0.0,
    ),
    (
        "2023 the taxable income limit subtracts net capital gain, not short-term"
        " gains (IRC 199A(a)(1)(B), 1(h)): $100,000 of business income less half"
        " the $14,129.55 self-employment tax gives 20% of $92,935.23 = $18,587.05,"
        " below 20% of the $129,085.23 taxable income before the deduction",
        _wage_case(2023, 1, 0, pbusinc=100_000, stcg=50_000),
        "qbi_deduction",
        18_587.05,
    ),
    (
        "2023 net capital gain nets a short-term loss against long-term gain"
        " (IRC 1(h)(11), 1222(11)): with $120,000 of long-term gain and a $20,000"
        " short-term loss the limit is 20% of ($179,085.23 - $100,000) = $15,817.05",
        _wage_case(2023, 1, 0, pbusinc=100_000, ltcg=120_000, stcg=-20_000),
        "qbi_deduction",
        15_817.05,
    ),
    (
        "2011 self-employment tax during the payroll tax holiday (2011 Schedule SE"
        " line 5: 13.3%): $50,000 x 92.35% x 13.3% = $6,141.28",
        _wage_case(2011, 1, 0, psemp=50_000),
        "fica",
        6_141.28,
    ),
    (
        "2024 separate return with a qualifying child claims the earned income"
        " credit on the single schedule (IRC 32(d)(2), ARPA sec. 9621; Rev. Proc."
        " 2023-34 sec. 3.06: one child, $4,213 maximum)",
        _wage_case(2024, 6, 15_000, depx=1, age1=5),
        "eitc",
        4_213.0,
    ),
    (
        "2024 separate return without a qualifying child gets no earned income"
        " credit (IRC 32(d)(2)(B))",
        _wage_case(2024, 6, 10_000, page=30),
        "eitc",
        0.0,
    ),
    (
        "2008 recovery rebate: $105 of tax is raised to the $300 minimum for"
        " qualifying income of at least $3,000 (2008 Form 1040 instructions,"
        " Recovery Rebate Credit Worksheet lines 9-20)",
        _wage_case(2008, 1, 10_000),
        "economic_stimulus_rebate",
        300.0,
    ),
    (
        "2008 recovery rebate: $300 minimum plus $300 for the qualifying child"
        " (worksheet lines 18-22)",
        _wage_case(2008, 1, 5_000, depx=1, dep17=1, dep18=1, dep13=1),
        "economic_stimulus_rebate",
        600.0,
    ),
    (
        "2008 recovery rebate: Social Security benefits are qualifying income"
        " (worksheet lines 12 and 17)",
        _wage_case(2008, 1, 0, gssi=12_000),
        "economic_stimulus_rebate",
        300.0,
    ),
    (
        "2008 recovery rebate: tax with gross income over $8,950 but no"
        " qualifying income gets the tax, with no minimum (worksheet line 11)",
        _wage_case(2008, 1, 0, intrec=12_000),
        "economic_stimulus_rebate",
        305.0,
    ),
    (
        "2008 recovery rebate: no tax and qualifying income under $3,000 gets"
        " nothing, children included (worksheet lines 10 and 18)",
        _wage_case(2008, 1, 2_000, depx=1, dep17=1, dep18=1, dep13=1),
        "economic_stimulus_rebate",
        0.0,
    ),
    (
        "2008 recovery rebate phases out at 5% of AGI over $75,000 (worksheet"
        " lines 23-27): $600 less $750",
        _wage_case(2008, 1, 90_000),
        "economic_stimulus_rebate",
        0.0,
    ),
    (
        "No qualified business income deduction before 2018 (IRC 199A(i):"
        " tax years beginning after December 31, 2017)",
        _wage_case(2017, 1, 0, pbusinc=50_000),
        "qbi_deduction",
        0.0,
    ),
    (
        "2024 married-joint standard deduction ($29,200, Rev. Proc. 2023-34"
        " p.14)",
        _wage_case(2024, 2, 29_200),
        "taxable_income",
        0.0,
    ),
    (
        "2024 dependent standard deduction: earned income plus $450 (Rev. Proc."
        " 2023-34 sec. 3.15): $5,000 of wages and $1,000 of interest leave $550",
        {**_wage_case(2024, 8, 5_000), "intrec": 1_000},
        "taxable_income",
        550.0,
    ),
    (
        "2024 elective deferrals are FICA wages (IRC 3121(v)(1)(A)) but not income-tax wages: $50,000 of wages"
        " and $10,000 of 401(k) deferrals pay 15.3% on $60,000",
        {**_wage_case(2024, 1, 50_000), "pdeferral": 10_000},
        "fica",
        9_180.0,
    ),
    (
        "2024 elective deferrals leave AGI at box 1 wages",
        {**_wage_case(2024, 1, 50_000), "pdeferral": 10_000},
        "agi",
        50_000.0,
    ),
    (
        "2024 deferrals count toward the $168,600 OASDI wage base: 12.4% of $168,600 plus 2.9% of $180,000",
        {**_wage_case(2024, 1, 160_000), "pdeferral": 20_000},
        "fica",
        26_126.40,
    ),
    (
        "2024 non-service S corporation income gets the full 20% QBI deduction above the threshold"
        " (IRC 199A(d)(3) limits only specified service trades), capped at 20% of $285,400 taxable income",
        {**_wage_case(2024, 1, 0), "scorp": 300_000},
        "qbi_deduction",
        57_080.0,
    ),
    (
        "2024 service-business S corporation income above the phase-in range ($191,950 + $50,000,"
        " Rev. Proc. 2023-34 sec. 3.27) gets no QBI deduction",
        {**_wage_case(2024, 1, 0), "scorpprof": 300_000},
        "qbi_deduction",
        0.0,
    ),
    (
        "2024 other state and local taxes share the $10,000 SALT cap (IRC 164(b)(6)) with real estate tax:"
        " $6,000 of each plus $30,000 of mortgage interest itemize $40,000",
        {**_wage_case(2024, 2, 200_000), "proptax": 6_000, "othersalt": 6_000, "mortgage": 30_000},
        "itemized_deduction",
        40_000.0,
    ),
    (
        "2024 other state and local taxes are not deductible for the AMT (IRC 56(b)(1)(A)(ii))",
        {**_wage_case(2024, 2, 200_000), "proptax": 6_000, "othersalt": 6_000, "mortgage": 30_000},
        "amt_income",
        170_000.0,
    ),
    (
        "2020 Maine property tax fairness credit: income adds back a business loss (Schedule PTFC/STFC"
        " line 2d), so $35,000 less 5% of $35,000 from the $2,100 single base is $350",
        {**_wage_case(2020, 1, 35_000), "state": 20, "psemp": -3_000, "proptax": 3_000},
        "me_ptfc",
        350.0,
    ),
    (
        "2020 Maine property tax fairness credit: income counts Social Security once (AGI with its $2,500"
        " taxable part, plus the $17,500 left out), so $2,100 less 5% of $40,000 is $100",
        {**_wage_case(2020, 1, 0), "state": 20, "page": 70, "pensions": 20_000, "gssi": 20_000, "proptax": 3_000},
        "me_ptfc",
        100.0,
    ),
]


@pytest.mark.parametrize(
    "description,case,column,expected",
    CASES,
    ids=[c[0] for c in CASES],
)
def test_against_published_law(description, case, column, expected) -> None:
    result = calculate_taxes(
        pl.DataFrame([case]), calculation_mode="statutory", keep_intermediate=True
    )
    assert result.get_column(column).item() == pytest.approx(expected, abs=0.01), description


def test_2024_oasdi_wage_base_caps_payroll_tax() -> None:
    """$168,600 (SSA Contribution and Benefit Base, ssa.gov/oact/cola/cbb.html)."""
    cases = pl.DataFrame(
        [
            _wage_case(2024, 1, 168_600),
            _wage_case(2024, 1, 168_601),
        ]
    )
    result = calculate_taxes(cases, calculation_mode="statutory")
    fica = result.get_column("fica").to_list()
    # The next dollar of wages only owes the combined 2.9% Medicare rate,
    # since OASDI (12.4% combined) is fully capped by $168,600.
    assert fica[1] - fica[0] == pytest.approx(0.029, abs=0.0005)


@pytest.mark.parametrize(
    "year,wage_base",
    [(2022, 147_000), (2023, 160_200)],
)
def test_recent_oasdi_wage_bases_cap_payroll_tax(year: int, wage_base: int) -> None:
    """SSA Contribution and Benefit Base for TY2022 and TY2023."""
    cases = pl.DataFrame(
        [
            _wage_case(year, 1, wage_base),
            _wage_case(year, 1, wage_base + 1),
        ]
    )
    result = calculate_taxes(cases, calculation_mode="statutory")
    fica = result.get_column("fica").to_list()
    assert fica[1] - fica[0] == pytest.approx(0.029, abs=0.0005)


@pytest.mark.parametrize(
    "year,expected",
    [(2022, 4_800.0), (2023, 4_800.0), (2024, 4_800.0)],
)
def test_recent_eitc_two_children_matches_published_phase_in(year: int, expected: float) -> None:
    """Two qualifying children at $12,000 earned income are in the 40% phase-in."""
    case = _wage_case(year, 1, 12_000, page=30, depx=2, dep17=2, dep18=2, age1=4, age2=8)
    result = calculate_taxes(
        pl.DataFrame([case]), calculation_mode="statutory", keep_intermediate=True
    )
    assert result.get_column("eitc").item() == pytest.approx(expected, abs=0.01)


def test_2025_oasdi_wage_base_caps_payroll_tax() -> None:
    """$176,100 (SSA Contribution and Benefit Base, ssa.gov/oact/cola/cbb.html)."""
    cases = pl.DataFrame(
        [
            _wage_case(2025, 1, 176_100),
            _wage_case(2025, 1, 176_101),
        ]
    )
    result = calculate_taxes(cases, calculation_mode="statutory")
    fica = result.get_column("fica").to_list()
    assert fica[1] - fica[0] == pytest.approx(0.029, abs=0.0005)


def test_2024_eitc_two_children_matches_published_phase_in() -> None:
    """40% phase-in rate, Rev. Proc. 2023-34 p.10 / 26 U.S.C. Sec 32(b): a
    single parent with $12,000 of earned income, still in the phase-in
    range (completes at $17,400 = $6,960 max credit / 40%), gets exactly
    40% of it."""
    case = _wage_case(
        2024, 1, 12_000, page=30, depx=2, dep17=2, dep18=2, age1=4, age2=8
    )
    result = calculate_taxes(
        pl.DataFrame([case]), calculation_mode="statutory", keep_intermediate=True
    )
    assert result.get_column("eitc").item() == pytest.approx(0.40 * 12_000, abs=0.01)


def test_2025_additional_medicare_threshold_unchanged_by_statute() -> None:
    """$200,000 single (26 U.S.C. Sec 3101(b)(2)): statutorily fixed, never
    inflation-indexed, since its 2013 inception - confirm it still applies
    at exactly that dollar threshold in 2025."""
    cases = pl.DataFrame(
        [
            _wage_case(2025, 1, 200_000),
            _wage_case(2025, 1, 200_001),
        ]
    )
    result = calculate_taxes(cases, calculation_mode="statutory", keep_intermediate=True)
    addmed = result.get_column("addmed").to_list()
    assert addmed[0] == pytest.approx(0.0, abs=0.01)
    assert addmed[1] == pytest.approx(0.009, abs=0.001)


@pytest.mark.parametrize("year", [2022, 2023, 2024, 2025])
def test_other_dependent_credit_applies_after_2021(year: int) -> None:
    """IRC 24(h)(4): $500 nonrefundable credit per dependent who is not a
    CTC-qualifying child. The 2026 TAXSIM build includes it (earlier builds
    computed it for 2022+ but dropped it from the credit total, FED-INCOME-002)."""
    base = _wage_case(year, 2, 90_000)
    cases = pl.DataFrame([base, {**base, "depx": 1, "dep17": 0, "dep18": 0}])
    statutory = calculate_taxes(cases, calculation_mode="statutory").get_column("fiitax")
    compat = calculate_taxes(cases, calculation_mode="taxsim").get_column("fiitax")
    assert statutory[0] - statutory[1] == pytest.approx(500.0, abs=0.01)
    assert compat[0] - compat[1] == pytest.approx(500.0, abs=0.01)


def test_california_yctc_needs_a_young_child() -> None:
    """R&TC 17052.1: the Young Child Tax Credit needs a child under six.
    The 2024 TAXSIM build paid it above the earnings threshold without that
    test; the 2026 build applies it (FED/CA-004 in docs/statutory_corrections.md)."""
    base = {**_wage_case(2019, 1, 26_000), "state": 5, "depx": 1, "dep17": 1, "dep18": 1, "dep13": 1}
    older_child = pl.DataFrame([base])
    statutory = calculate_taxes(older_child, calculation_mode="statutory").get_column("siitax").item()
    compat = calculate_taxes(older_child, calculation_mode="taxsim").get_column("siitax").item()
    assert compat == pytest.approx(statutory)


def test_2025_federal_obbba_provisions() -> None:
    """2025: $2,200 child credit, $6,000 senior deduction, and the SALT cap that phases down above $500,000."""
    base = {"year": 2025, "state": 44, "mstat": 1}
    cases = pl.DataFrame(
        [
            {**base, "pwages": 40_000.5, "depx": 1, "dep17": 1, "dep18": 1},
            {**base, "pwages": 40_000.5, "depx": 0},
            {**base, "pwages": 40_000.5, "depx": 0, "page": 70},
            {**base, "pwages": 600_000.5, "depx": 0, "proptax": 50_000.0, "mortgage": 30_000.0},
        ]
    )
    result = calculate_taxes(cases, calculation_mode="statutory", keep_intermediate=True)
    no_child_tax = result["fiitax"][1]

    # Child credit: the 2025 amount is $2,200 per child (2024: $2,000).
    assert result["actc"][0] + result["odc"][0] > 2_000
    # Senior deduction: $6,000 less 6% of income over $75,000, at the 12% bracket here.
    assert abs((no_child_tax - result["fiitax"][2]) - 0.12 * 6_000 - 0.12 * 2_000) < 5
    # SALT cap: $40,000 less 30% of AGI over $500,000, but never below $10,000.
    assert result["salt_capped"][3] == 10_000.0


# Year, filing status, state, wages, and the state tax that counts against $100,000 of interest: California's income tax
# up to the return's limit ($40,000 in 2025, less 30% of AGI over $500,000 to a floor of $10,000; all halved on a separate return).
NIIT_ALLOWANCES = [
    (2024, 1, 5, 300_000.0, 10_000.0),
    (2024, 6, 5, 300_000.0, 5_000.0),
    (2025, 1, 5, 300_000.0, None),  # the income tax itself, under the limit
    (2025, 1, 5, 450_000.0, 25_000.0),
    (2025, 1, 5, 700_000.0, 10_000.0),
    (2025, 6, 5, 300_000.0, 5_000.0),
    (2017, 1, 5, 300_000.0, None),
    (2025, 1, 44, 300_000.0, 0.0),  # Texas: sales tax does not count
]


@pytest.mark.parametrize("engine", ["python", "rust"])
@pytest.mark.parametrize(("year", "mstat", "state", "wages", "allowance"), NIIT_ALLOWANCES)
def test_state_tax_against_investment_income(year, mstat, state, wages, allowance, engine) -> None:
    """Form 8960, line 9b: income tax only, limited by IRC 164(b)(6), shared out by income."""
    household = pl.DataFrame([dict(year=year, state=state, mstat=mstat, page=40, pwages=wages, intrec=100_000.0, proptax=5_000.0, mortgage=30_000.0)])
    result = calculate_taxes(household, engine=engine, idtl=2)
    if allowance is None:
        allowance = result["siitax"][0]
        assert allowance > 10_000.0
    expected = 0.038 * (100_000.0 - allowance * 100_000.0 / (wages + 100_000.0))
    assert result["federal_net_investment_income_tax"][0] == pytest.approx(expected, abs=0.05)


@pytest.mark.parametrize(("change", "allowance"), [({"national/itemized.salt_cap": 15_000}, 15_000.0), ({"national/itemized.salt_cap": 0}, 0.0)])
@pytest.mark.parametrize("engine", ["python", "rust"])
def test_investment_income_allowance_follows_a_changed_salt_cap(change, allowance, engine) -> None:
    household = pl.DataFrame([dict(year=2024, state=5, mstat=1, page=40, pwages=300_000.0, intrec=100_000.0, mortgage=30_000.0)])
    result = calculate_taxes(household, engine=engine, idtl=2, parameters={2024: change})
    assert result["federal_net_investment_income_tax"][0] == pytest.approx(0.038 * (100_000.0 - allowance / 4), abs=0.01)
