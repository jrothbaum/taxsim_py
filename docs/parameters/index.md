# Changing the law

`calculate_taxes(parameters=...)` changes tax-law values for one calculation: a rate, a
threshold, a credit amount, a bracket table. It works with both engines.

```python
import polars as pl
from taxsim_py import calculate_taxes

households = pl.DataFrame({
    "year": [2024, 2025], "state": [21, 21], "mstat": [2, 2], "depx": [2, 2],
    "age1": [6, 6], "age2": [9, 9], "pwages": [60_000.0, 60_000.0],
})

calculate_taxes(
    households,
    parameters={
        2025: {
            "national/credits.child_tax_credit.amount_per_child": 3000,
            "states/md.refundable_eitc_rate": 0.6,
        }
    },
)
```

`parameters` is `{year: {name: value}}`. **Each entry changes one value in one tax year and
nothing else.** Above, the 2024 household is unaffected, and 2026 would be too. To change
several years, give each its own entry:

```python
name = "national/credits.child_tax_credit.amount_per_child"
parameters = {year: {name: 3000} for year in (2024, 2025, 2026)}
```

What a new value means is up to you: nothing checks that a changed law is sensible.

For a change that no value can express, such as a new deduction or credit, write
[your own function](../functions.md).

## Finding a parameter

A name is the file, then the place in it: `national/...` for federal law, `states/xx` for a
state. The pages below list them all, and these functions look them up from Python:

```python
from taxsim_py import describe_parameter, get_parameter, list_parameters

list_parameters(2025, state="federal", search="child tax credit")   # a DataFrame
list_parameters(2025, state="md")
describe_parameter("national/credits.child_tax_credit.amount_per_child")
get_parameter("states/md.brackets.joint_or_hoh", 2025)
```

`list_parameters` gives each parameter's value in that year, description, unit, the years it is
used in and the source of the law. `describe_parameter` gives every year in which the value changed.

- [Federal parameters](federal.md)
- States: [AK](ak.md) · [AL](al.md) · [AR](ar.md) · [AZ](az.md) · [CA](ca.md) · [CO](co.md) · [CT](ct.md) · [DC](dc.md) · [DE](de.md) · [GA](ga.md) · [HI](hi.md) · [IA](ia.md) · [ID](id.md) · [IL](il.md) · [IN](in.md) · [KS](ks.md) · [KY](ky.md) · [LA](la.md) · [MA](ma.md) · [MD](md.md) · [ME](me.md) · [MI](mi.md) · [MN](mn.md) · [MO](mo.md) · [MS](ms.md) · [MT](mt.md) · [NC](nc.md) · [ND](nd.md) · [NE](ne.md) · [NH](nh.md) · [NJ](nj.md) · [NM](nm.md) · [NY](ny.md) · [OH](oh.md) · [OK](ok.md) · [OR](or.md) · [PA](pa.md) · [RI](ri.md) · [SC](sc.md) · [TN](tn.md) · [UT](ut.md) · [VA](va.md) · [VT](vt.md) · [WA](wa.md) · [WI](wi.md) · [WV](wv.md)

## Tables

Some parameters are tables, such as tax brackets, whose rows are `[start, rate]`. Give the
whole table; it can have more or fewer rows than the current one. Starting from the current
values is easiest:

```python
name = "states/md.brackets.joint_or_hoh"
brackets = get_parameter(name, 2025)
brackets[-1][1] = 0.07          # the top rate
calculate_taxes(households, parameters={2025: {name: brackets}})
```

## Errors

Mistakes raise a `ValueError` before anything is calculated:

- a name that does not exist, with the closest names;
- a parameter that calculations of that year do not use, with the years that do, such as a
  credit that has ended;
- a group of parameters instead of one of them, with the names in the group;
- a value of the wrong kind: text for a number, a table with rows of the wrong length, or
  bracket starts that do not increase.

A provision that has ended, or not begun, in a year cannot be switched on there: change a year
in which it is law.

## State taxes and federal values

State calculations start from the federal ones, so a federal change can also change state
taxes. Some state values are copies: a state that sets its own amount equal to a federal one
keeps its own.

## Calculation modes

The pages list what the default `calculation_mode="statutory"` uses. With
`calculation_mode="taxsim"`, some values are replaced by TAXSIM's own, under names that contain
`taxsim_`; `list_parameters(2025, calculation_mode="taxsim")` lists what that mode uses. A
name the chosen mode does not use is an error.
