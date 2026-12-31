# Documentation

- [Project README](../README.md): install, use, supported years and inputs
- [TAXSIM errors and corrections](statutory_corrections.md): every apparent TAXSIM error, how it is handled, and where the default mode departs from compiled TAXSIM
- [PolicyEngine comparison](policyengine_recent_state_comparison.md): remaining differences from PolicyEngine-US
- [Changing the law](parameters/index.md): changing any parameter for a calculation, and the list of parameters
- [Your own functions](functions.md): running Python functions inside a calculation
- [Architecture](architecture.md): calculators, parameters, and the public API
- [Shared functions](shared_functions.md): reusable calculation helpers
- [Performance](performance.md): benchmarks and memory
- [Pending issues](pending_issues.md): open work and known gaps
- [Parameter tables](../src/taxsim_py/parameters/README.md): editing the YAML tax-law data

## Development

- Set up from a checkout: `uv sync --group dev --group test` (needs Rust; after changing Rust code, `uv run maturin develop --release`)
- Compiled vs Python engine: `uv run scripts/validate_rust.py`
- Tests: `uv run pytest -q`
- Full validation matrix: `uv run scripts/validate_all.py`
- Every CPS household of every state against the compiled TAXSIM (taxsim mode), 2022-2026:
  `uv run scripts/cps_full_state_check.py PATH/TO/cps_2011 --years 2022,2023,2024,2025,2026`
  (run under `ulimit -v 14000000` and `POLARS_MAX_THREADS=4`; results in `docs/data/cps_full_state_check/`)
- CPS comparison with the compiled TAXSIM: `uv run scripts/compare_cps.py PATH/TO/cps_2011 --tax-year 2021`
  (uses the `policyengine-taxsim` test dependency)
- Check each logic-error switch against the compiled TAXSIM: `uv run scripts/confirm_logic_switches.py PATH/TO/cps_2011`,
  then `uv run scripts/confirm_unreached_switches.py` for the switches no CPS household reaches (random households)
- Docs and browser calculator: `uv run --no-project --with mkdocs --with mkdocs-material python scripts/build_docs.py`
  builds `site/` (preview with `python -m http.server -d site`); add `--deploy` to publish to `gh-pages`
- Calculator alone: `uv run python scripts/build_web.py`, then `python -m http.server -d web`
