# Your own functions

`calculate_taxes(functions=...)` runs your own functions inside the calculation, for changes that
[a parameter](parameters/index.md) cannot express: a new deduction or credit, a different phase-out,
a tax in a state that has none. It works with the Python engine only, so pass `engine="python"`.

```python
import polars as pl
from taxsim_py import Point, calculate_taxes

households = pl.DataFrame({
    "year": [2025, 2025], "state": [21, 33], "mstat": [2, 1],
    "pwages": [90_000.0, 60_000.0], "tuition": [8_000.0, 2_000.0],
})


def tuition_deduction(df, year, parameters, context):
    """Maryland deducts tuition, up to $5,000."""
    if context.state != "MD":
        return None
    deduction = pl.col("tuition").clip(0, 5000)
    return {
        "tuition_deduction": deduction,
        context.column: (pl.col(context.column) - deduction).clip(0, None),
    }


calculate_taxes(
    households,
    functions={Point.STATE_TAXABLE_INCOME: tuition_deduction},
    outputs=["tuition_deduction"],
    engine="python",
)
```

What a function does to the results is up to you: nothing checks that they make sense.

## Where functions run

Each point is right after the number it is named for is calculated, and before anything uses it.

| Point | `context.column` |
| --- | --- |
| `Point.FEDERAL_AGI` | `agi` |
| `Point.FEDERAL_TAXABLE_INCOME` | `taxable_income` |
| `Point.FEDERAL_TAX` | `fiitax` |
| `Point.STATE_AGI` | the state's own, such as `md_agi` |
| `Point.STATE_TAXABLE_INCOME` | the state's own, such as `md_taxinc` |
| `Point.STATE_TAX` | `siitax` |

`functions` is `{point: function}`, or `{point: [function, function]}` to run several in order.
The text of a point, such as `"state_agi"`, works too.

## What a function gets and returns

A function is called as `function(df, year, parameters, context)`:

- `df`: the calculation so far, a Polars `LazyFrame`, with every input, every value calculated up to
  that point and any other column of your data;
- `year`: the tax year. A function sees one year, and one state, at a time;
- `parameters`: that year's tax law by [parameter name](parameters/index.md), with your own changes,
  as in `parameters["national/credits.child_tax_credit.amount_per_child"]`;
- `context`: `point`, `column` (the number just calculated), `year`, `state` (`"MD"`), `state_code`
  (TAXSIM's, `21`) and `calculation_mode`. The state is `None` at the federal points.

It returns a dictionary of the columns to change or add, each a Polars expression or a constant, or
`None` to change nothing. All of them are calculated from `df` as the function received it.

Columns you add are there for the functions that run later, and `outputs=` returns them. They are
null on rows where no function set them. Your input columns always come back as you gave them, so
return a new name to get a changed one back.

```python
def credit_amount(df, year, parameters, context):
    return {"new_credit": 500 * pl.col("dep17")}


def pay_credit(df, year, parameters, context):
    return {"fiitax": pl.col("fiitax") - pl.col("new_credit")}


functions = {Point.FEDERAL_AGI: credit_amount, Point.FEDERAL_TAX: pay_credit}
```

## Things to know

- **Write formulas that use one row at a time.** `pl.col("agi").sum()` or a sort would mix
  households, and rows appear more than once: each household is calculated both itemizing and not,
  and the better result is kept.
- **A function is called many times**: for each year and state, on each pass of the calculation (state
  tax is deducted federally and the reverse), and for marginal rates. Batches run at the same time, so
  do not count on the order of calls or keep results between them.
- **Later numbers follow from yours; earlier ones do not change.** A change to federal tax does not
  change the credits reported beside it.
- **Federal changes reach the states**, which start from federal values.
- **Years past a state's last coded law** use that year's law on incomes adjusted for inflation. At
  the two state income points amounts are then in dollars of the law's year; at `STATE_TAX` they are in
  dollars of the tax year.
- **In three states taxable income needs a closer look.** A change to Massachusetts taxable income is
  taxed at the rate on wages. Oklahoma's, through 2005, is before its deduction of federal tax. New
  Jersey's is after its property tax deduction (in TAXSIM mode, before it).
- **Couples taxed on each spouse's own income** (Arkansas, Delaware, Iowa and others): a change to a
  couple's taxable income is divided in proportion to the spouses' incomes.

## Where a point does not change the tax

In some states and years the law does not use the number, or does not have it, so a function there
runs without changing the tax or does not run. Florida, Nevada, South Dakota, Texas, Washington
and Wyoming have only `STATE_TAX`. With `state` 0 (no state), no state point runs.

The tables are for both calculation modes. TAXSIM's own rules add a few with
`calculation_mode="taxsim"`: AGI in Iowa from 2023, taxable income in Arkansas from 2022, and both in
Alaska in 1977-1978 and, for unmarried filers without children, in Maryland in 2020-2021.

### State AGI

| State | Years | Why |
| --- | --- | --- |
| AK | 1980-2026 | No income tax. |
| CO | 1987-2026 | The tax starts from federal taxable income. |
| CT | 1977-1990 | Only capital gains, dividends and interest were taxed. |
| MA | 1977-2026 | Each kind of income is taxed at its own rate. AGI matters only for low incomes: no-tax status and the limited income credit. |
| NC | 1989-2011 | The tax starts from federal taxable income. |
| ND | 1981-2026 | Through 2000, most returns pay a share of federal tax, which is lower. From 2001 the tax starts from federal taxable income. |
| NE | 1977-1986 | The tax is a share of federal tax. |
| NH | 2025-2026 | The tax on interest and dividends has ended. |
| RI | 1977-2002 | The tax is a share of federal tax through 2000, then starts from federal taxable income. |
| TN | 2021-2026 | The tax on interest and dividends has ended. |
| VT | 1977-2017 | The tax is a share of federal tax through 2000, then starts from federal taxable income. |

### State taxable income

| State | Years | Why |
| --- | --- | --- |
| AK | 1980-2026 | No income tax. |
| AR | 1982-1997 | Returns with the standard deduction are taxed from tables on AGI. |
| CT | 1977-1990 | Only capital gains, dividends and interest were taxed. |
| ND | 1981-2000 | Most returns pay a share of federal tax, which is lower. |
| NE | 1977-1986 | The tax is a share of federal tax. |
| NH | 2025-2026 | The tax on interest and dividends has ended. |
| RI | 1977-2000 | The tax is a share of federal tax. |
| TN | 2021-2026 | The tax on interest and dividends has ended. |
| UT | 2007 | Higher incomes pay the alternative tax, a flat rate on AGI, which is lower. |
| VT | 1977-2000 | The tax is a share of federal tax. |
