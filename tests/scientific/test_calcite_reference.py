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


def _column(mode_kin: bool, charge: float):
    return simulate({"mode": "column",
                     "water": {"pH": 5.6, "temperature_c": 25, "elements_mg_l": {}, "initial_log_pco2": charge},
                     "bed": {"volume_l": 5, "porosity": 0.4, "layers": [{"material": "calcite", "fraction": 1.0}]},
                     "flow_l_h": 0.5 if mode_kin else 2.0, "hours": 30.0, "cells": 5, "co2": {"mode": "closed"},
                     "kinetics": {"enabled": mode_kin, "grain_diameter_mm": 0.3 if mode_kin else None}}, isolated=False)


@pytest.mark.parametrize("kin", [False, True])
def test_closed_column_steady_state_equals_closed_batch(kin):
    """Regressao: agua pre-carregada com CO2 que passa por leito FECHADO nao pode ganhar CO2 de uma fonte oculta.
    Cada parcela de agua e um sistema fechado: o Ca de saida deve ser o do lote fechado (calcita em excesso)."""
    charge = -2.0
    batch = simulate({"mode": "equilibrium",
                      "water": {"pH": 5.6, "temperature_c": 25, "elements_mg_l": {}, "initial_log_pco2": charge},
                      "phases": [{"name": "Calcite", "moles": 10.0}], "co2": {"mode": "closed"}}, isolated=False)
    col = _column(kin, charge)
    assert col["status"] == "completed", col.get("error")
    ca_col = col["series"][-1]["totals_mg_l"]["Ca"]
    assert ca_col == pytest.approx(batch["final"]["totals_mg_l"]["Ca"], rel=0.02)


def _cd_column(res_h, form="sedimentary", model="pk", q=1.0):
    pore = 4.0
    return simulate({"mode": "column",
                     "water": {"pH": 5.6, "temperature_c": 25, "elements_mg_l": {}, "initial_log_pco2": -2.0},
                     "bed": {"volume_l": 10, "porosity": 0.4, "layers": [{"material": "calcite", "fraction": 0.3}, {"material": "dolomite", "fraction": 0.3}, {"material": "quartz", "fraction": 0.4}]},
                     "flow_l_h": pore / res_h, "hours": 3.5 * res_h, "cells": 5, "co2": {"mode": "open", "log_pco2": -2.0},
                     "kinetics": {"enabled": True, "grain_diameter_mm": 2.0, "roughness": 1.0, "calcite_model": model,
                                  "dolomite_form": form, "affinity_exponent": q}}, isolated=False)


def test_dolomite_kinetics_monotonic_and_reaches_equilibrium():
    short, long_ = _cd_column(0.05), _cd_column(24.0)
    assert short["status"] == "completed" and long_["status"] == "completed"
    mg_s = short["series"][-1]["totals_mg_l"]["Mg"]
    mg_l = long_["series"][-1]["totals_mg_l"]["Mg"]
    assert mg_s < mg_l
    si = long_["series"][-1]["saturation_indices"]
    assert si["Calcite"] == pytest.approx(0.0, abs=0.05) and si["Dolomite"] == pytest.approx(0.0, abs=0.1)


def test_ordered_dolomite_not_faster_than_sedimentary():
    seds, ords = _cd_column(0.2, "sedimentary"), _cd_column(0.2, "ordered")
    assert ords["series"][-1]["totals_mg_l"]["Mg"] <= seds["series"][-1]["totals_mg_l"]["Mg"] + 1e-9


def test_affinity_exponent_slows_single_mineral_approach_to_equilibrium():
    """Mineral unico (calcita): q>1 so reduz a taxa (1-Omega<1) -> Ca de saida nao pode subir.
    (Com dois minerais acoplados nao ha garantia monotona: a dolomita lenta deixa a calcita supersaturar.)"""
    def run_(q):
        return simulate({"mode": "column",
                         "water": {"pH": 5.6, "temperature_c": 25, "elements_mg_l": {}, "initial_log_pco2": -2.0},
                         "bed": {"volume_l": 10, "porosity": 0.4, "layers": [{"material": "calcite", "fraction": 0.6}, {"material": "quartz", "fraction": 0.4}]},
                         "flow_l_h": 4.0 / 0.05, "hours": 0.2, "cells": 5, "co2": {"mode": "open", "log_pco2": -2.0},
                         "kinetics": {"enabled": True, "grain_diameter_mm": 2.0, "calcite_model": "pk", "affinity_exponent": q}}, isolated=False)
    lin, inhib = run_(1.0), run_(4.0)
    assert inhib["series"][-1]["totals_mg_l"]["Ca"] < lin["series"][-1]["totals_mg_l"]["Ca"]
