"""API de aplicacao (FastAPI) + Studio estatico. Modo sincrono no MVP (spec secao 05)."""
from __future__ import annotations
import json
import uuid
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from .. import __version__
from ..economics import cost_per_liter
from ..engine import simulate
from ..hydraulics import nominal_production_l_day, residence_time_h
from ..registry import load_materials, repo_root

STATIC = Path(__file__).parent / "static"
RUNS = repo_root() / "runs"

app = FastAPI(title="GeoWater API", version=__version__)


@app.get("/v1/health")
def health():
    return {"status": "ok", "version": __version__}


@app.get("/v1/materials")
def materials(validation_status: str | None = None):
    items = list(load_materials().values())
    if validation_status:
        items = [m for m in items if m["validation_status"] == validation_status]
    return {"materials": items}


@app.post("/v1/simulations")
def create_simulation(payload: dict):
    result = simulate(payload)
    sim_id = uuid.uuid4().hex[:12]
    record = {"id": sim_id, "input": payload, "result": result}
    RUNS.mkdir(exist_ok=True)
    (RUNS / f"{sim_id}.json").write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    code = 201 if result["status"].startswith("completed") else (422 if result["status"] == "rejected" else 500)
    return JSONResponse(record, status_code=code)


@app.get("/v1/simulations/{sim_id}")
def get_simulation(sim_id: str):
    if not sim_id.isalnum():
        raise HTTPException(404)
    p = RUNS / f"{sim_id}.json"
    if not p.is_file():
        raise HTTPException(404, "simulacao nao encontrada")
    return json.loads(p.read_text(encoding="utf-8"))


@app.post("/v1/hydraulics")
def hydraulics(payload: dict):
    try:
        v, p, q = float(payload["bed_volume_l"]), float(payload["porosity"]), float(payload["flow_l_h"])
        if v <= 0 or q <= 0 or not 0 < p < 1:
            raise ValueError
    except (KeyError, ValueError, TypeError):
        raise HTTPException(422, "bed_volume_l, porosity (0-1) e flow_l_h (>0) obrigatorios")
    return {"residence_time_h": residence_time_h(v, p, q), "nominal_production_l_day": nominal_production_l_day(q),
            "note": "producao nominal pressupoe operacao continua e leito saturado"}


@app.post("/v1/economics")
def economics(payload: dict):
    try:
        return cost_per_liter(**{k: float(payload[k]) for k in
                                 ("capex", "nominal_l_day", "years", "annual_maintenance", "monthly_operation", "utilization")})
    except (KeyError, ValueError, TypeError, ZeroDivisionError):
        raise HTTPException(422, "parametros invalidos")


@app.get("/v1/presets")
def presets():
    """Cenarios do estudo (examples/recommended/*.json): entradas + metadados do que cada um demonstra."""
    out = []
    d = repo_root() / "examples" / "recommended"
    for f in sorted(d.glob("*.json")) if d.is_dir() else []:
        out.append(json.loads(f.read_text(encoding="utf-8")))
    return {"presets": out}


@app.get("/")
def index():
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
