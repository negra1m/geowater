import copy
import pytest
from pydantic import ValidationError

from geowater import units, hydraulics, economics
from geowater.domain import parse_request
from geowater.engine import input_hash, simulate


def test_mg_l_to_mol_kgw_roundtrip_and_value():
    v = units.mg_l_to_mol_kgw("Ca", 40.078, 25.0)       # 40,078 mg/L -> ~1 mmol/L -> /rho
    assert v == pytest.approx(1e-3 / units.water_density_kg_l(25.0), rel=1e-12)
    assert units.mol_kgw_to_mg_l("Ca", v, 25.0) == pytest.approx(40.078, rel=1e-12)


def test_mg_l_is_not_mol_kgw():
    # a densidade da agua a 25 C nao e 1: mg/L e mol/kgw diferem em ~0,3%
    assert units.water_density_kg_l(25.0) == pytest.approx(0.99705, abs=2e-4)
    assert units.mg_l_to_mol_kgw("Ca", 10.0, 25.0) != pytest.approx(10.0 / 1000 / 40.078, rel=1e-4)


def test_alkalinity_conversion():
    eq = units.alk_mg_l_caco3_to_eq_kgw(100.0, 25.0)
    assert units.eq_kgw_to_alk_mg_l_caco3(eq, 25.0) == pytest.approx(100.0)


def test_unknown_element_rejected(calcite_request):
    bad = copy.deepcopy(calcite_request)
    bad["water"]["elements_mg_l"]["Xx"] = 1.0
    with pytest.raises(ValidationError):
        parse_request(bad)


def test_carbon_system_must_be_defined(calcite_request):
    bad = copy.deepcopy(calcite_request)
    del bad["water"]["initial_log_pco2"]
    with pytest.raises(ValidationError, match="carbono"):
        parse_request(bad)


def test_open_co2_requires_pressure(calcite_request):
    bad = copy.deepcopy(calcite_request)
    bad["co2"] = {"mode": "open"}
    with pytest.raises(ValidationError):
        parse_request(bad)


def test_layer_fractions_must_sum_to_one():
    with pytest.raises(ValidationError, match="somam"):
        parse_request({"mode": "column", "water": {"pH": 6, "temperature_c": 25, "alkalinity_mg_l_as_caco3": 5},
                       "bed": {"volume_l": 1, "porosity": 0.4, "layers": [{"material": "calcite", "fraction": 0.5}]},
                       "flow_l_h": 1, "hours": 1})


def test_extra_fields_forbidden(calcite_request):
    bad = copy.deepcopy(calcite_request)
    bad["raw_phreeqc"] = "END"
    with pytest.raises(ValidationError):
        parse_request(bad)


@pytest.mark.parametrize("name", ["Calcite\nEND\nRUN_CELLS", "a b", "", "x;y"])
def test_phase_name_injection_rejected(calcite_request, name):
    bad = copy.deepcopy(calcite_request)
    bad["phases"][0]["name"] = name
    with pytest.raises(ValidationError):
        parse_request(bad)


def test_spec_hydraulics_example():
    # spec secao 06: leito 20 L, vazao 2 L/h, porosidade 40% -> 4 h, 48 L/dia
    assert hydraulics.residence_time_h(20, 0.40, 2) == pytest.approx(4.0)
    assert hydraulics.nominal_production_l_day(2) == pytest.approx(48.0)


def test_spec_economics_example():
    r = economics.cost_per_liter(2000, 20, 10, 200, 15, 0.80)
    assert r["volume_l"] == pytest.approx(58400)
    assert r["cost_total"] == pytest.approx(5800)
    assert r["cost_per_l"] == pytest.approx(0.0993, abs=1e-4)
    assert r["cost_per_20l"] == pytest.approx(1.99, abs=0.01)
    assert r["monthly_amortized"] == pytest.approx(48.33, abs=0.01)


def test_input_hash_stable_and_key_order_independent():
    a = {"b": 1, "a": {"y": 2, "x": 1}}
    b = {"a": {"x": 1, "y": 2}, "b": 1}
    assert input_hash(a) == input_hash(b)


def test_invalid_input_never_returns_results(calcite_request):
    bad = copy.deepcopy(calcite_request)
    bad["water"]["pH"] = 99
    res = simulate(bad, isolated=False)
    assert res["status"] == "rejected"
    assert "final" not in res and "selected" not in res


def test_engine_error_does_not_invent_results(calcite_request):
    bad = copy.deepcopy(calcite_request)
    bad["phases"][0]["name"] = "FaseQueNaoExiste"
    res = simulate(bad, isolated=False)
    assert res["status"] == "failed"
    assert "final" not in res and "selected" not in res
    assert res["error"]["type"] == "engine"
