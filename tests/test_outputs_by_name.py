"""`calculate_taxes(outputs=[...])`: values requested by name, in both engines.

One table of requests, each run through every available engine on the same
households: a New York and a California return. Each row lists the names asked
for and what each column must hold. The engines must also agree with each other.
The last checks confirm the catalog `variables.yaml` still lists every column the
Python calculation creates in a sample of states and years, and that
`variable_descriptions.yaml` describes exactly the catalog's names.
"""

import unittest
import warnings
from pathlib import Path

import polars as pl
import yaml
from polars.testing import assert_frame_equal

import taxsim_py
from taxsim_py import calculate_taxes
from taxsim_py.calculators.states import STATE_CALCULATOR_PATHS
from taxsim_py.engine import rust_backend
from taxsim_py.engine.variables import catalog

NY, CA = 33, 5
HOUSEHOLDS = pl.DataFrame(
    {
        "taxsimid": [1, 2],
        "year": [2023, 2023],
        "state": [NY, CA],
        "mstat": [2, 1],
        "depx": [2, 0],
        "dep17": [2, 0],
        "pwages": [45000.0, 80000.0],
        "swages": [20000.0, 0.0],
        "proptax": [6000.0, 0.0],
        "rentpaid": [0.0, 12000.0],
    }
)
ENGINES = ["python"] + (["rust"] if rust_backend._plugin_path() is not None else [])

# outputs asked for; the columns that must be 0 on the New York row and on the California row
# (None: no requirement); whether a warning is expected.
CASES = [
    {
        "outputs": ["eitc", "ny_agi", "ca_agi"],
        "zero_ny": ["ca_agi"],
        "zero_ca": ["ny_agi"],
        "nonzero_ny": ["ny_agi"],
        "nonzero_ca": ["ca_agi"],
        "warns": False,
    },
    {   # detail lines by name and by TAXSIM label, without idtl
        "outputs": ["federal_taxable_income", "v36"],
        "zero_ny": [],
        "zero_ca": [],
        "nonzero_ny": ["federal_taxable_income", "v36"],
        "nonzero_ca": ["federal_taxable_income", "v36"],
        "warns": False,
    },
    {   # a name nothing sets: a warning and a column of 0
        "outputs": ["ny_agi", "not_a_value"],
        "zero_ny": ["not_a_value"],
        "zero_ca": ["not_a_value", "ny_agi"],
        "nonzero_ny": ["ny_agi"],
        "nonzero_ca": [],
        "warns": True,
    },
    {   # a default output asked for again is returned once
        "outputs": ["fiitax", "ny_agi"],
        "zero_ny": [],
        "zero_ca": ["ny_agi"],
        "nonzero_ny": ["fiitax", "ny_agi"],
        "nonzero_ca": ["fiitax"],
        "warns": False,
    },
]


def _run(engine: str, outputs: list[str]) -> tuple[pl.DataFrame, list[warnings.WarningMessage]]:
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = calculate_taxes(HOUSEHOLDS, engine=engine, outputs=outputs)
    return result, [w for w in caught if "No calculation sets" in str(w.message)]


class OutputsByNameTests(unittest.TestCase):
    def test_requests(self):
        for case in CASES:
            results = {}
            for engine in ENGINES:
                with self.subTest(engine=engine, outputs=case["outputs"]):
                    result, warned = _run(engine, case["outputs"])
                    self.assertEqual(bool(warned), case["warns"])
                    self.assertEqual(len(result.columns), len(set(result.columns)))
                    for name in case["outputs"]:
                        self.assertIn(name, result.columns)
                    ny, ca = result.row(0, named=True), result.row(1, named=True)
                    for name in case["zero_ny"]:
                        self.assertEqual(ny[name], 0.0, name)
                    for name in case["zero_ca"]:
                        self.assertEqual(ca[name], 0.0, name)
                    for name in case["nonzero_ny"]:
                        self.assertNotEqual(ny[name], 0.0, name)
                    for name in case["nonzero_ca"]:
                        self.assertNotEqual(ca[name], 0.0, name)
                    results[engine] = result.select(case["outputs"])
            if len(results) == 2:
                assert_frame_equal(results["python"], results["rust"], check_exact=False, abs_tol=0.01)

    def test_outputs_must_be_a_list(self):
        with self.assertRaises(TypeError):
            calculate_taxes(HOUSEHOLDS, engine="python", outputs="eitc")

    @unittest.skipIf("rust" not in ENGINES, "the compiled calculator is not installed")
    def test_lazy_input(self):
        eager = calculate_taxes(HOUSEHOLDS, engine="rust", outputs=["ny_agi", "v36"])
        lazy = calculate_taxes(HOUSEHOLDS.lazy(), engine="rust", outputs=["ny_agi", "v36"]).collect()
        # A plan cannot see its years, so it also carries every year output; compare the values asked for.
        assert_frame_equal(eager.select("ny_agi", "v36"), lazy.select("ny_agi", "v36"))

    def test_catalog_lists_every_calculated_column(self):
        """A sample of states and years: every numeric column the Python calculation creates
        is in the catalog, under federal, the state worksheet or that state."""
        data = catalog()
        known = {*data["federal"], *data["state_worksheet"]}
        for state, year in [(NY, 2023), (CA, 1985), (36, 2010), (14, 2000)]:
            module = STATE_CALCULATOR_PATHS[state][0].rstrip("_")
            frame = HOUSEHOLDS.head(1).with_columns(state=pl.lit(state), year=pl.lit(year))
            plain = calculate_taxes(frame, engine="python")
            full = calculate_taxes(frame, engine="python", keep_intermediate=True)
            created = [
                c for c in full.columns
                if c not in plain.columns and not c.startswith("__")
                and (full.schema[c].is_numeric() or full.schema[c] == pl.Boolean)
                and c.startswith(f"{module}_")
            ]
            with self.subTest(state=module, year=year):
                missing = [c for c in created if c not in known and c not in data["states"].get(module, {})]
                self.assertEqual(missing, [], "rerun scripts/build_variable_catalog.py")

    def test_every_catalog_name_has_a_description(self):
        data = catalog()
        descriptions = yaml.safe_load((Path(taxsim_py.__file__).parent / "variable_descriptions.yaml").read_text())
        sections = [("federal", data["federal"], descriptions["federal"]),
                    ("state_worksheet", data["state_worksheet"], descriptions["state_worksheet"])]
        sections += [(state, names, (descriptions["states"].get(state) or {})) for state, names in data["states"].items()]
        for section, names, described in sections:
            with self.subTest(section=section):
                self.assertEqual(sorted(set(names) - set(described)), [], "add a description")
                self.assertEqual(sorted(set(described) - set(names)), [], "not in the catalog")
                self.assertEqual([n for n, text in described.items() if not str(text or "").strip()], [])


if __name__ == "__main__":
    unittest.main()
