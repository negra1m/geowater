import json
from fastapi.testclient import TestClient
from geowater.api.app import app

client = TestClient(app)


def test_health_and_materials():
    assert client.get("/v1/health").json()["status"] == "ok"
    mats = client.get("/v1/materials").json()["materials"]
    assert {"calcite", "dolomite", "quartz"} <= {m["id"] for m in mats}
    assert all(m["validation_status"] == "unvalidated_no_lab_data" for m in mats)


def test_simulation_roundtrip(calcite_request):
    r = client.post("/v1/simulations", json=calcite_request)
    assert r.status_code == 201
    rec = r.json()
    assert rec["result"]["selected"]["pH"] > 8
    got = client.get(f"/v1/simulations/{rec['id']}").json()
    assert got["result"]["provenance"]["input_sha256"] == rec["result"]["provenance"]["input_sha256"]


def test_invalid_rejected_without_results(calcite_request):
    calcite_request["co2"] = {"mode": "open"}
    r = client.post("/v1/simulations", json=calcite_request)
    assert r.status_code == 422 and "selected" not in r.json()["result"]


def test_hydraulics_endpoint():
    r = client.post("/v1/hydraulics", json={"bed_volume_l": 20, "porosity": 0.4, "flow_l_h": 2}).json()
    assert r["residence_time_h"] == 4.0 and r["nominal_production_l_day"] == 48.0


def test_index_served():
    assert "GeoWater Studio" in client.get("/").text


def test_unknown_simulation_404():
    assert client.get("/v1/simulations/zzzz").status_code == 404


def test_presets_valid_and_labelled_simulated():
    from geowater.domain import parse_request
    ps = client.get("/v1/presets").json()["presets"]
    assert len(ps) >= 5
    for p in ps:
        parse_request(p["request"])
        assert "SIMULADO" in p["_meta"]["status"]
