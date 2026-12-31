# Calculating

## `calculate_row`

```python
calculate_row(record: Mapping[str, Any], **options) -> dict
```

One household in, one dict out. `record` maps [input names](inputs.md) to values;
`options` are any of the keyword options of `calculate_taxes` below.

```python
from taxsim_py import calculate_row

calculate_row({"year": 2023, "state": 5, "mstat": 1, "pwages": 60_000}, mtr=85)
```

It builds a one-row dataframe and calls `calculate_taxes`, so for more than a handful
of households use `calculate_taxes` directly.

## `calculate_taxes`

```python
calculate_taxes(df, *, year=None, mtr=None, idtl=None, ...) -> pl.DataFrame
```

`df` is a Polars `DataFrame` or `LazyFrame`. The result is an eager `DataFrame`:
the input, unchanged and in order, plus the [output columns](outputs.md).

```python
from taxsim_py import calculate_taxes

calculate_taxes(households)
```

## Options

Everything below is a keyword argument, and each is optional.

### Which year, which state coding

| Option | Default | Meaning |
|:--|:--|:--|
| `year` | the `year` column | Use this tax year for every row. Without it the frame needs a `year` column, and rows may mix years. |
| `year_column` | `"year"` | Name of the year column. |
| `state_column` | `"state"` | Name of the state column. |
| `state_id_type` | `"taxsim"` | `"taxsim"` (codes 1-51, 0 for no state) or `"fips"` (Census state FIPS codes). |

```python
calculate_taxes(df, year=2024)
calculate_taxes(df, state_id_type="fips")   # state=6 is California, not Colorado
```

### Marginal rates: `mtr`

`mtr` adds `frate` (federal) and `srate` (state) marginal rates, in percent, with respect
to one kind of income or deduction. Pass a `MarginalInput` or TAXSIM's own numeric code,
or put an integer `mtr` column in the frame to choose per row. `0` means no rates.

```python
from taxsim_py import MarginalInput

calculate_taxes(df, mtr=MarginalInput.PRIMARY_WAGES)   # same as mtr=85
```

| `MarginalInput` | Code | | `MarginalInput` | Code |
|:--|--:|:--|:--|--:|
| `NONE` | 0 | | `OTHER_PROPERTY_INCOME` | 79 |
| `BOTH_WAGES` | 11 | | `PRIMARY_UNEMPLOYMENT` | 82 |
| `DIVIDENDS` | 12 | | `PRIMARY_WAGES` | 85 |
| `INTEREST_RECEIVED` | 14 | | `SPOUSE_WAGES` | 86 |
| `PRIMARY_SELF_EMPLOYMENT_INCOME` | 17 | | `SOCIAL_SECURITY_BENEFITS` | 91 |
| `PENSIONS` | 20 | | `RENT_PAID` | 160 |
| `NONPROPERTY_INCOME` | 30 | | `SPOUSE_UNEMPLOYMENT` | 180 |
| `TRANSFERS` | 41 | | `PRIMARY_BUSINESS_INCOME` | 211 |
| `PROPERTY_TAX` | 51 | | `PRIMARY_PROFESSIONAL_INCOME` | 212 |
| `OTHER_ITEMIZED_DEDUCTIONS` | 54 | | `S_CORPORATION_INCOME` | 213 |
| `MORTGAGE_INTEREST` | 56 | | `SPOUSE_BUSINESS_INCOME` | 214 |
| `CHILDCARE_EXPENSES` | 64 | | `SPOUSE_PROFESSIONAL_INCOME` | 215 |
| `SHORT_TERM_CAPITAL_GAINS` | 68 | | | |
| `LONG_TERM_CAPITAL_GAINS` | 70 | | | |

Marginal rates cost extra calculations, so leave `mtr` off when you do not need them.

### Detail: `idtl`, `taxsim_names`, `keep_intermediate`, `outputs`

- `idtl=2` (or an `idtl` column holding 2) adds the federal and state worksheet lines
  with descriptive names, such as `federal_taxable_income` and
  `state_adjusted_gross_income`. See [Outputs](outputs.md).
- `taxsim_names=True` renames only those worksheet columns to TAXSIM's labels
  (`credits`, `v10` to `v45`, `staxbc`, and this package's `qbid`).
- `keep_intermediate=True` also returns every intermediate federal and state column,
  for auditing.

```python
calculate_taxes(df, idtl=2)
calculate_taxes(df, idtl=2, taxsim_names=True)
```

### More values by name: `outputs`

`outputs` takes a list of further values to return beside the default outputs, in
either engine. Any name on the [Calculated values](variables.md) page works: a
federal value such as `eitc` or `ctc`, one of a state's own working values such as
`ny_hcred` or `ca_excrd`, or a detailed-output line by its name or TAXSIM label (`v18`).

```python
calculate_taxes(df, outputs=["eitc", "ny_hcred", "ca_excrd"])
```

A value is 0 on rows whose calculation does not set it: `ny_hcred` is 0 for a
California household, and for a year outside those the page lists. A name nothing
calculates gives a warning and a column of 0, so a list can be tried without
checking each name first.

### Changing the law: `parameters`

`parameters` changes tax-law values for one calculation, one value in one tax year at a time:

```python
calculate_taxes(df, parameters={2025: {"national/credits.child_tax_credit.amount_per_child": 3000}})
```

An unknown name, a parameter not used in that year and a value of the wrong kind are errors.
See [Changing the law](parameters/index.md) for the names and how to find them.

### Your own functions: `functions`

`functions` runs your own functions inside the calculation, for changes no parameter can express.
Each runs right after federal or state AGI, taxable income or tax is calculated, and can change
that number or add new ones, in every state or only in those you name:

```python
from taxsim_py import Point

def surtax(df, year, parameters, context):
    return {"fiitax": pl.col("fiitax") + 0.01 * (pl.col("agi") - 500_000).clip(0, None)}

calculate_taxes(df, functions={Point.FEDERAL_TAX: surtax})
```

Those households then use the Python engine. See [Your own functions](functions.md).

### Calculation mode

| `calculation_mode` | Behavior |
|:--|:--|
| `"statutory"` (default) | Uses the current-law parameter tables and the reviewed corrections to TAXSIM. Use this for new analysis. |
| `"taxsim"` | Reproduces the compiled TAXSIM, known bugs included, for replication and comparison. |

You can also pass `taxsim_py.CalculationMode.STATUTORY` or `.TAXSIM`. The list of
differences is in [Statutory corrections](statutory_corrections.md).

### Engine: `engine`

| `engine` | Behavior |
|:--|:--|
| `"rust"` (default) | The compiled calculator, built into the platform wheels. About 4 to 8 times faster than Python, and it streams, so large files run in far less memory. Statutory mode only: it raises an error for taxsim mode and `keep_intermediate`, and for a state or year it has no law for (states from 1977, federal from 1960). It never falls back to Python. |
| `"python"` | The slower, pure-Python implementation. It is the only engine for taxsim mode and `keep_intermediate`, and the one to use on a platform without the compiled calculator. Always eager. |

Both engines give the same statutory-mode results, to floating-point round-off. Set the
default for a whole session with the `TAXSIM_PY_ENGINE` environment variable (`rust` or
`python`).

The engine also decides laziness. Give `engine="rust"` a `LazyFrame` and you get a
`LazyFrame` back: the input plus the output columns (and `frate`/`srate` with `mtr`), a plan
nothing has run yet. Collect it, or stream it into any Polars sink so the data never has to
fit in memory:

```python
lf = pl.scan_parquet("households.parquet")
calculate_taxes(lf, year=2022, mtr=85).sink_parquet("taxes.parquet")
```

The year can come from a column (`year_column`, default `"year"`), so one pass can cover many
years and states. Checks of the data itself (a null or unsupported `mstat`, years after 2026)
raise when the plan runs, and a `DataFrame` input is checked up front. `engine="python"`
collects a `LazyFrame` and returns a `DataFrame`. With `functions`, the plan calculates `batch_rows`
rows at a time (500,000 by default).

### Speed and memory

| Option | Meaning |
|:--|:--|
| `batch_rows` | (Python engine) Maximum input rows per batch. Lower it to cap memory on very large inputs. |
| `max_year_workers` | (Python engine) Threads used to run years and row batches concurrently. The default is Polars' thread pool size (set `POLARS_MAX_THREADS` to change it). |

See [Performance](performance.md) for timings and memory.

## Errors

`calculate_taxes` raises `ValueError` for a missing `state`, `mstat` or year column; a
null `mstat` or year; an unsupported `mstat`; an empty frame; and years outside 1960-2026
(state tax from 1977).
