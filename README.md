# taxsim-py

`taxsim-py` is a dataframe-oriented Python implementation of NBER TAXSIM,
independent of and not affiliated with NBER. It calculates federal income tax,
payroll tax, and state income tax for household records, using Polars
`DataFrame` or `LazyFrame` inputs and clear variable names (TAXSIM's `v1`-style
names only on request).

**[Documentation](https://jrothbaum.github.io/taxsim_py/)** ·
**[Try the calculator in your browser](https://jrothbaum.github.io/taxsim_py/calculator/)**

## Install

```bash
pip install taxsim-py
```

On platforms without a prebuilt compiled calculator, pass `engine="python"` (slower).

## Basic use

Every row needs `mstat` and `state` (TAXSIM codes, or Census FIPS with
`state_id_type="fips"`). Include `year` in the data or pass `year=`.

```python
import polars as pl

from taxsim_py import calculate_taxes

households = pl.DataFrame(
    {
        "year": [2021, 2021],
        "state": [6, 36],       # California, New York
        "mstat": [1, 2],        # single, married filing jointly
        "page": [45, 50],
        "pwages": [50_000, 80_000],
        "swages": [0, 40_000],
        "depx": [0, 2],
    }
)

taxes = calculate_taxes(households)
print(taxes.select("fiitax", "fica", "siitax"))
```

The result is the input plus `fiitax` (federal income tax), `fica` (payroll
taxes), `siitax` (state income tax) and other outputs, and `frate`/`srate`
(marginal rates) when requested. Missing inputs default to zero (`dep13`,
`dep17` and `dep18` default to `depx`). `idtl=2` adds detailed federal and state
worksheets, `taxsim_names=True` renames them to TAXSIM's labels,
`outputs=["eitc", "ny_hcred", ...]` adds any calculated value by name (the list is on the
Calculated values page of the documentation), and `keep_intermediate=True` keeps every
intermediate column for auditing.

## Changing the law

`parameters={year: {name: value}}` changes any tax-law value for one calculation, in one tax
year at a time:

```python
calculate_taxes(households, parameters={2021: {"national/credits.child_tax_credit.enhanced.older_child_amount": 4000}})
```

`list_parameters(2021, state="federal", search="child tax credit")` finds names, with their values,
descriptions and sources; the documentation lists them all.

`functions={point: function}` runs your own Python function right after federal or state AGI,
taxable income or tax is calculated, for changes no parameter can express (in every
state, or in some with `{point: {"MD": function}}`; those households then use the Python engine):

```python
import polars as pl
from taxsim_py import Point

def surtax(df, year, parameters, context):
    return {"fiitax": pl.col("fiitax") + 0.01 * (pl.col("agi") - 500_000).clip(0, None)}

calculate_taxes(households, functions={Point.FEDERAL_TAX: surtax})
```

## Calculation modes

`statutory` (default) follows the tax law, correcting known TAXSIM errors, so it can
differ from TAXSIM. `calculation_mode="taxsim"` reproduces TAXSIM's own results (agreement
is described under Accuracy below); use it to replicate or compare, not for new analysis.

## In the browser

The [calculator](https://jrothbaum.github.io/taxsim_py/calculator/) runs taxsim-py in
the page through Pyodide: a form for one household, and a CSV upload for many. Nothing
is sent to a server. From Python, `taxsim_py.calculate_row({...})` takes a dict of
TAXSIM inputs and returns a dict of inputs plus results.

## Command line

```bash
taxsim-py households.csv taxes.parquet
taxsim-py households.dta                 # CSV on standard output
taxsim-py households.csv taxes.csv --mode taxsim --batch-rows 50000 --workers 4
```

File types come from the extensions: `csv`, `tsv`, `parquet`, `arrow`, `ndjson`,
and Stata (`dta`), SPSS (`sav`, `zsav`) and SAS (`sas7bdat`, read only) with the
optional reader (`pip install "taxsim-py[readstat]"`, which adds
[polars-readstat](https://github.com/jrothbaum/polars_readstat)). Use
`--input-format`/`--output-format` when the extension is not useful and
`--lowercase` for SAS files with uppercase names. The same readers are
`taxsim_py.io.tables.read_table` and `write_table`.

## What is supported

- **Years:** federal tax 1960-2026 and state tax 1977-2026, all actual law. Other
  years raise an error.
- **States:** all 50 states and DC (TAXSIM codes 1-51; 0 means no state). States
  without an income tax return 0, except Washington's Working Families credit in
  statutory mode.
- **Inputs:** TAXSIM's 35 inputs, with the same meanings and units, plus the
  optional `children_under_3`, `children_under_4` and `children_under_7`, and
  `scorpprof` (service-business S corporation income), `pdeferral`/`sdeferral`
  (retirement-plan deferrals) and `othersalt` (other state and local taxes). Two
  conventions: `psemp`/`ssemp` get no qualified business income deduction (use
  `pbusinc`/`pprofinc`), and `pensions` is the kind of pension each state exempts.
- **Accuracy:** in `taxsim` mode, to the cent against the compiled TAXSIM on the
  validation matrix, apart from logged TAXSIM errors. On about 84,000 real households
  (Census CPS) in every state for every year 1977-2026, `taxsim` mode matches TAXSIM's state tax to within
  $1 for all but 1,864 of 4,206,050 state-year calculations (99.96%). `statutory` mode follows the law where TAXSIM is
  wrong ([Statutory corrections](https://jrothbaum.github.io/taxsim_py/statutory_corrections/)); its remaining
  differences from PolicyEngine-US (2022-2026) are in the
  [PolicyEngine comparison](https://jrothbaum.github.io/taxsim_py/policyengine_recent_state_comparison/). Agreement with TAXSIM and
  PolicyEngine for every state and year, on CPS households, is on the
  [comparison page](https://jrothbaum.github.io/taxsim_py/comparisons/).
- **Not modelled:** items TAXSIM has no input for, such as 2025 deductions for tips,
  overtime and car-loan interest, and Washington's capital gains tax.
- **Speed:** on a mixed 42-state batch, 1,000,000 rows including marginal rates take
  about 0.5 s and 1.1 GiB with the default compiled engine
  (`engine="rust"`), or 8.1 s and 3.1 GiB with the Python reference
  (`engine="python"`, for developing and testing changes). The Fortran TAXSIM takes 16.6 s, and PolicyEngine's TAXSIM runner about 44 s and 8 GiB for only 15,000 rows (it hits an 8 GiB limit at 20,000). A
  `LazyFrame` input streams into any Polars sink with memory that depends mainly on the thread
  count, not the rows. See [Performance](https://jrothbaum.github.io/taxsim_py/performance/) for
  the full tables and the [raw results](https://github.com/jrothbaum/taxsim_py/tree/main/docs/benchmarks).

## Documentation

Start with the [user guide](https://jrothbaum.github.io/taxsim_py/). Also:
[TAXSIM errors and corrections](https://jrothbaum.github.io/taxsim_py/statutory_corrections/),
[Performance](https://jrothbaum.github.io/taxsim_py/performance/) and
[PolicyEngine comparison](https://jrothbaum.github.io/taxsim_py/policyengine_recent_state_comparison/).

To add a tax year, change the law or add an output, see
[Updating the tax law](https://jrothbaum.github.io/taxsim_py/updating/).

## License

MIT; see [LICENSE](https://github.com/jrothbaum/taxsim_py/blob/main/LICENSE).
