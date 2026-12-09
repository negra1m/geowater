"""Teste cientifico: PHREEQC (via GeoWater) vs solver independente (scipy) para calcita-CO2."""
import math
import pytest

from geowater.engine import simulate
from .reference_calcite import solve_open_calcite

pytestmark = pytest.mark.scientific


def _run(log_pco2: float) -> dict:
    return simulate({
        "mode": "equilibrium",
        "water": {"pH": 7.0, "temperature_c": 25, "elements_mg_l": {}, "initial_log_pco2": log_pco2},
        "phases": [{"name": "Calcite", "moles": 0.1}],
        "co2": {"mode": "open", "log_pco2": log_pco2},
        "database_id": "phreeqc.dat",
    }, isolated=False)


@pytest.mark.parametrize("log_pco2", [-3.5, -3.4, -2.5, -2.0, -1.5])
def test_matches_independent_solver(log_pco2):
    res = _run(log_pco2)
    ref = solve_open_calcite(log_pco2)
    assert res["status"] == "completed", res.get("warnings")
    assert res["final"]["pH"] == pytest.approx(ref["pH"], abs=0.05)
    ca = res["final"]["totals_mg_l"]["Ca"]
    assert ca == pytest.approx(ref["ca_total_mg_l"], rel=0.03)


def test_saturation_and_mass_balance():
    res = _run(-3.4)
    assert res["final"]["saturation_indices"]["Calcite"] == pytest.approx(0.0, abs=1e-6)
    assert res["convergence"]["mass_balance_ok"]
    assert abs(res["final"]["charge_balance_pct"]) < 5.0


def test_ca_vs_pco2_slope_matches_independent_and_exceeds_ideal_one_third():
    """Ideal (gamma=1, sem pares): Ca ~ pCO2^(1/3). Com forca ionica crescente os gamma caem e a inclinacao
    fica um pouco acima de 1/3. PHREEQC deve concordar com o solver independente (que inclui Davies e pares)."""
    a, b = _run(-2.0), _run(-1.0)
    slope = math.log10(b["final"]["totals_mg_l"]["Ca"] / a["final"]["totals_mg_l"]["Ca"])
    ref = math.log10(solve_open_calcite(-1.0)["ca_total_mg_l"] / solve_open_calcite(-2.0)["ca_total_mg_l"])
    assert slope == pytest.approx(ref, abs=0.01)
    assert 1 / 3 < slope < 0.40


def test_more_calcite_than_needed_does_not_change_equilibrium():
    r1 = _run(-3.4)
    r2 = simulate({"mode": "equilibrium",
                   "water": {"pH": 7.0, "temperature_c": 25, "elements_mg_l": {}, "initial_log_pco2": -3.4},
                   "phases": [{"name": "Calcite", "moles": 10.0}], "co2": {"mode": "open", "log_pco2": -3.4}}, isolated=False)
    assert r2["final"]["pH"] == pytest.approx(r1["final"]["pH"], abs=1e-6)


def test_deterministic_runs_identical():
    a, b = _run(-3.4), _run(-3.4)
    assert a["final"] == b["final"]
    assert a["provenance"]["input_sha256"] == b["provenance"]["input_sha256"]
    assert a["provenance"]["deck_sha256"] == b["provenance"]["deck_sha256"]


def test_kinetics_approach_equilibrium_from_below():
    """Cinetica PWP: Ca na saida cresce com o tempo de residencia e nunca ultrapassa o equilibrio."""
    def col(flow):
        return simulate({"mode": "column",
                         "water": {"pH": 5.6, "temperature_c": 25, "elements_mg_l": {}, "initial_log_pco2": -3.4},
                         "bed": {"volume_l": 5, "porosity": 0.4, "layers": [{"material": "calcite", "fraction": 0.6},
                                                                              {"material": "quartz", "fraction": 0.4}]},
                         "flow_l_h": flow, "hours": 1.0, "cells": 5, "co2": {"mode": "open", "log_pco2": -3.4},
                         "kinetics": {"enabled": True, "grain_diameter_mm": 10.0}}, isolated=False)
    eq = _run(-3.4)["final"]["totals_mg_l"]["Ca"]
    fast, slow = col(50.0), col(5.0)
    ca_fast = fast["series"][-1]["totals_mg_l"]["Ca"]
    ca_slow = slow["series"][-1]["totals_mg_l"]["Ca"]
    assert ca_fast < ca_slow <= eq * 1.001
