# Architecture

Tax calculations are split into policy data and calculation mechanics.

## Policy data

All values set by tax law live under `src/taxsim_py/parameters/` in YAML files: rates,
thresholds, caps, exemptions, phaseouts, and year-specific adjustment factors.
Values are keyed by the first year they apply and forward-filled by
`resolve_year`, so a value is repeated only when it changes; `null` marks the
year a provision ended. Parameter names describe the concept, never a year.
Adding a tax year should normally need parameter edits and test cases; change a
calculator only when the shape of the law changes (see
[Updating the Tax Law](updating.md)).

A caller's changes (`calculate_taxes(parameters=...)`) are checked by
`engine.parameters.ParameterOverrides` before anything is calculated. While a tax
year is calculated, `schema.overridden` puts that year's changed entries in front
of the files, so calculators read them like any other value; the compiled engine
receives the same entries by year. `load_yaml` therefore returns a view that must be
read at calculation time: a value copied from it when a module is imported does not
see changes. `parameter_catalog.yaml` lists the years in which calculations read each
parameter, and is what makes a change that could have no effect an error
(`scripts/build_parameter_catalog.py`).

A caller's functions (`calculate_taxes(functions=...)`) run in the Python engine. When all of them
are given by state, `api` sends only those states' households there and the rest to the compiled
calculator; a `LazyFrame` is calculated a batch of rows at a time. The functions are held in
`engine.functions.UserFunctions`. `functions.running` makes them current while a batch is
calculated and `functions.in_state` names the state. The federal calculators run them at the AGI
and taxable income points, each state calculator at its own two, and `engine.federal_state` at the
two tax points. `run_functions` returns the frame it was given when there are none, so an unused
point adds nothing to the calculation. Columns the functions add are recorded in
`UserFunctions.added`, which `engine.federal_state` and `api` carry to the output.

## Calculators

Calculators build Polars expressions from input columns and resolved parameters.
State calculators use the shared functions in `taxsim_py.engine.state` and other
engine modules before adding local helpers (see [Shared Functions](shared_functions.md)).
They are called as `compute_xx_tax(df, year, behavior)` and read the itemize
choice through `engine.state.itemize_choice`, `forced_itemized` and
`forced_standard`.

`engine.federal_state.resolve_federal_and_state` runs the federal and state
calculators together. Each record is stacked twice, itemizing and not
(`force_itemize` True and False). Three passes feed the state income tax (or the
estimated sales tax, if larger) back into the federal itemized deduction, and the
choice with the lower combined tax is kept. Each pass builds one federal plan,
splits the result by state, and runs the state plans together. State calculators
see every federal column any state reads, with 0 for the ones an era does not
compute. Payroll and self-employment tax follow TAXSIM's `sstax`
(`engine.payroll_tax`).

`taxsim_py.calculate_taxes` takes an eager or lazy frame with one or more years and
states, splits it into batches (see [Performance](performance.md)), and returns the
input plus the output columns (`api.OUTPUT_COLUMNS`). TAXSIM state codes are the
default; `state_id_type="fips"` accepts Census codes. State 0 and states without a
broad income tax use a zero-tax calculator. Missing inputs default to 0 (`dep13`,
`dep17` and `dep18` default to `depx`, or come from child ages when any age column
is present). `children_under_3`, `children_under_4` and `children_under_7` are
optional extensions for age cutoffs TAXSIM's counts cannot express. Tax years after
`api.LAST_SUPPORTED_YEAR` (`law_coded_through` in
`src/taxsim_py/parameters/national/income_tax.yaml`) raise an error.

## Compiled calculator

`rust/` holds a Rust crate that maturin builds into the package as `taxsim_py/_internal*`: the
platform wheels carry it, and there is one package, not two. It is a Polars
expression plugin: one expression takes the prepared household inputs and the law year (an
integer or a column) and returns a struct of the outputs, with federal tax, payroll tax, the
state tax, the itemizing choice, the state-tax feedback passes and the marginal rates all
computed per household inside it, in parallel. It reads the same YAML parameters as the Python
calculators (`rust/src/params.rs`); `tests/test_rust_parameters.py` checks that both resolve
them identically. The Python side (`engine/rust_backend.py`) only prepares the inputs with
`engine.inputs.with_input_defaults` and builds the plan, so lazy and eager input share one
path. Python stays the reference: `tests/test_rust_backend.py` and `scripts/validate_rust.py`
compare the two engines, and a change to a calculator or parameter file must be made in both
(`rust/src/states/<state>.rs` mirrors `calculators/states/<state>.py`). It implements
statutory mode only.

## Calculation modes

`calculation_mode` resolves once to an immutable behavior profile that calculators
receive explicitly. `"statutory"` (default) enables the corrections in
[Statutory corrections](statutory_corrections.md); `"taxsim"` reproduces the
compiled model for replication and oracle testing.

## Detailed output

`idtl=2` adds meaningfully named federal outputs and a state worksheet. Each line
is a `DetailLine` row in the `FEDERAL_DETAIL` or `STATE_DETAIL` table of
`engine/detail.py`: its public name, its TAXSIM label, and its source, either a
working column or a formula over working columns that lists the columns it reads.
`detail_sources()` gives every working column the tables read. Each state
calculator ends with `engine.state.with_state_detail(df, agi=..., rate=..., ...)`,
which stores the values under `state_*` names; values a state never sets report 0,
as in TAXSIM. `taxsim_names=True` renames the detail columns to TAXSIM's `credits`,
`v10`-`v45` and `staxbc` (and this package's `qbid`) as a final step; nothing
internal uses those labels. In taxsim mode a marginal-rate request takes the state
worksheet from the perturbed row, as TAXSIM does; statutory mode reports the base
calculation, and the federal detail always comes from the base run.

The compiled calculator produces the same lines from the same tables. Its
expression takes a list of value names (`outputs` in `engine.rust_backend.expression`)
and adds one struct field per name, under the Python column name. A name is either
a federal result, listed with its accessor in `FEDERAL_FIELDS` (`rust/src/trace.rs`),
or a value a state calculation records: each state ends by filling a
`states::Detail` and recording it into a `trace::Trace`, which keeps only the
names requested. A name nothing sets comes back as 0. Only the last pass of the
chosen itemizing variant is recorded, and the marginal-rate runs record nothing.
`rust_backend.lazy_taxes` requests `detail_sources()` and applies the Python detail
formulas to the result, so the two engines share one definition of every line. 

`calculate_taxes(outputs=[...])` returns further values by name in either engine.
The names are the catalog `src/taxsim_py/variables.yaml` (written by
`scripts/build_variable_catalog.py` from the Python engine): federal values, the
state worksheet, and each state's own working values, each with the years the
calculation sets it. `engine/variables.py` sorts a request into catalog values,
detail lines (by name or TAXSIM label) and unknown names (a warning, and a column
of 0). Both engines pass each catalog value through `variables.reported`, which
gives 0 outside the catalog's years and, for a state's value, outside that state.
That masking is what makes the engines agree: the compiled calculator records
some values in years or states where the Python column does not exist.

Some states (Nebraska, North Dakota's short form, Rhode Island and Vermont
through 2000) use TAXSIM's analytic federal marginal rate, exported as
`federal_source_rate` (constants in `src/taxsim_py/parameters/national/analytic_rate.yaml`).

## Vectorization contract

Calculations operate on whole Polars columns. Production calculators must not
iterate over taxpayer rows, use Python row callbacks, or choose a formula from a
dataframe-wide reduction; use `pl.when`, joins and column expressions. Python loops
may walk fixed policy structures (filing statuses, brackets, credit tiers, feedback
passes) but never the records. `uv run scripts/check_vectorization.py` rejects
row-wise APIs and oversized expressions.

## Expression size

Reusing an intermediate expression copies its whole tree each time, and Polars
evaluates every copy, so nested reuse grows exponentially. Store an intermediate
used more than once as a column with `engine.state.checkpoint`, and use the
lookup-based helpers (`bracket_tax`, `bracket_rate`, `interpolate_table`) for
tables. `check_vectorization.py` fails on expressions over 150,000 characters.

## Validation

The compiled TAXSIM is the regression oracle (`scripts/validate_federal.py`,
`scripts/validate_states.py`, `scripts/compare_cps.py`). Confirmed oracle errors are
documented and allowed explicitly; published law is the source of truth. Test
cases stay in the dataframe-driven tables under `tests/`. A new state is registered
once, in `calculators.states.STATE_CALCULATOR_PATHS`, with its cases in
`tests/<xx>_cases.py`. Docstrings state the public contract of a function; history
and oracle notes belong in the docs or version control.
