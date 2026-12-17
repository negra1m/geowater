"""Orquestra: validar -> normalizar -> deck -> executar -> interpretar -> verificar -> proveniencia."""
from __future__ import annotations
import hashlib
import json
import math
import subprocess
import sys
from datetime import datetime, timezone

from . import SCHEMA_VERSION, __version__
from .domain import ColumnRequest, EquilibriumRequest, parse_request
from .geochemistry import deck as D
from .geochemistry.database import database_hash
from .geochemistry.phreeqc import PhreeqcError, clean, engine_version, run_deck
from .units import ATOMIC_MASS, PHREEQC_ELEMENT, eq_kgw_to_alk_mg_l_caco3, mol_kgw_to_mg_l

BALANCE_TOL = 1e-6        # residuo relativo maximo de balanco de massa
CHARGE_WARN_PCT = 5.0     # desbalanco de carga que gera aviso
DEFAULT_TIMEOUT_S = 120


def canonical_json(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def input_hash(request_dict: dict) -> str:
    return hashlib.sha256(canonical_json(request_dict).encode("utf-8")).hexdigest()


def _snapshot(row: dict, temp_c: float, elements: list[str]) -> dict:
    out = {"pH": row["pH"], "temperature_c": row["temp(C)"], "ionic_strength": row["mu"],
           "alkalinity_mg_l_as_caco3": eq_kgw_to_alk_mg_l_caco3(row["Alk(eq/kgw)"], temp_c),
           "alkalinity_eq_kgw": row["Alk(eq/kgw)"], "charge_balance_pct": row["pct_err"],
           "specific_conductance_us_cm": clean(row.get("SC_uS_cm")), "water_kg": row["mass_H2O"],
           "totals_mg_l": {}, "totals_mol_kgw": {}, "saturation_indices": {}, "species_mol_kgw": {}}
    for el in sorted(set(elements) | {"Ca", "Mg", "C"}):
        key = f"{PHREEQC_ELEMENT.get(el, el)}(mol/kgw)"
        # PHREEQC rotula totais pelo nome do mestre (S(6) -> S(6)); fallback para o elemento puro
        v = row.get(key, row.get(f"{el}(mol/kgw)"))
        if v is None:
            continue
        out["totals_mol_kgw"][el] = v
        out["totals_mg_l"][el] = mol_kgw_to_mg_l(el, v, temp_c)
    for k, v in row.items():
        if k.startswith("si_"):
            out["saturation_indices"][k[3:]] = clean(v)
        elif k.startswith("m_"):
            out["species_mol_kgw"][k[2:].replace("(mol/kgw)", "")] = v
    return out


def _select(snapshot: dict, outputs: list[str]) -> dict:
    sel = {}
    for name in outputs:
        if name == "pH":
            sel[name] = snapshot["pH"]
        elif name == "alkalinity":
            sel[name] = snapshot["alkalinity_mg_l_as_caco3"]
        elif name.startswith("SI_"):
            sel[name] = snapshot["saturation_indices"].get(name[3:])
        elif name in snapshot["totals_mg_l"]:
            sel[name] = snapshot["totals_mg_l"][name]
        else:
            sel[name] = None
    return sel


def _provenance(req, request_dict, deck_text, conversions, extra=None) -> dict:
    return {"engine": "PHREEQC via IPhreeqc", "engine_version": engine_version(),
            "geowater_version": __version__, "schema_version": SCHEMA_VERSION,
            "database_id": req.database_id, "database_sha256": database_hash(req.database_id),
            "input_sha256": input_hash(request_dict), "deck_sha256": hashlib.sha256(deck_text.encode()).hexdigest(),
            "seed": None, "deterministic": True, "unit_conversions": conversions, **(extra or {})}


def _simulate_equilibrium(req: EquilibriumRequest, request_dict: dict) -> dict:
    conversions: list = []
    deck_text, meta = D.equilibrium_deck(req, conversions)
    rows = run_deck(deck_text, req.database_id)
    T = req.water.temperature_c
    els = list(req.water.elements_mg_l)
    init_row = next(r for r in rows if r["sim"] == meta["initial_sim"] and r["state"] in ("i_soln", "react"))
    final_row = next(r for r in reversed(rows) if r["sim"] == meta["final_sim"])
    initial, final = _snapshot(init_row, T, els), _snapshot(final_row, T, els)
    phases = {}
    for name in meta["eq_phases"]:
        m_final = final_row.get(name)
        d = final_row.get(f"d_{name}")
        if m_final is None:
            continue
        phases[name] = {"moles_final": m_final, "delta_moles": d,
                        "moles_initial": (m_final - d) if d is not None else None}
    warnings, ok = [], True
    bal = _mass_balance(init_row, final_row, phases)
    for k, r in bal.items():
        if r is not None and abs(r) > BALANCE_TOL:
            warnings.append(f"balanco de massa de {k} fora da tolerancia ({r:.2e})")
            ok = False
    if abs(final["charge_balance_pct"]) > CHARGE_WARN_PCT:
        warnings.append(f"agua final com desbalanco de carga de {final['charge_balance_pct']:.1f}% "
                        "(composicao incompleta; ions nao informados nao foram estimados)")
    return {"mode": "equilibrium", "status": "completed" if ok else "completed_with_issues",
            "initial": initial, "final": final, "selected": _select(final, req.outputs),
            "phases": phases, "convergence": {"engine_errors": 0, "mass_balance_relative_residual": bal,
                                              "mass_balance_ok": ok, "charge_balance_pct_final": final["charge_balance_pct"]},
            "warnings": warnings, "_deck": deck_text, "_conversions": conversions}


def _mass_balance(init_row, final_row, phases) -> dict:
    """Conservacao de Ca, Mg e C entre agua pre-reacao e pos-reacao (mols no sistema)."""
    w0, w1 = init_row["mass_H2O"], final_row["mass_H2O"]
    def moles(row, w, el):
        v = row.get(f"{el}(mol/kgw)")
        return None if v is None else v * w
    d = lambda n: (phases.get(n) or {}).get("delta_moles") or 0.0
    out = {}
    # Ca: calcita + dolomita; Mg: dolomita; C: calcita + 2*dolomita + CO2(g)
    expected = {"Ca": -(d("Calcite") + d("Dolomite") + d("Aragonite")),
                "Mg": -d("Dolomite"),
                "C": -(d("Calcite") + 2 * d("Dolomite") + d("Aragonite") + d("CO2(g)"))}
    for el, exp in expected.items():
        a, b = moles(init_row, w0, el), moles(final_row, w1, el)
        if a is None or b is None:
            out[el] = None
            continue
        scale = max(abs(a), abs(b), abs(exp), 1e-12)
        out[el] = ((b - a) - exp) / scale
    return out


def _simulate_column(req: ColumnRequest, request_dict: dict) -> dict:
    conversions: list = []
    deck_text, meta = D.column_deck(req, conversions)
    rows = run_deck(deck_text, req.database_id)
    g = meta["geometry"]
    T = req.water.temperature_c
    els = list(req.water.elements_mg_l)
    N = req.cells
    trans = [r for r in rows if r["state"] == "transp"]
    by_step: dict[int, dict[int, dict]] = {}
    for r in trans:
        by_step.setdefault(int(r["step"]), {})[int(r["soln"])] = r
    series, warnings = [], []
    rho_w = 1.0
    shifts = sorted(by_step)
    for st in shifts:
        cells = by_step[st]
        eff = cells.get(N)
        if eff is None:
            continue
        snap = _snapshot(eff, T, els)
        t_h = eff["time"] / 3600.0
        remaining = {}
        for ph in meta["eq_phases"]:
            if ph != "CO2(g)":
                remaining[ph] = sum((c.get(ph) or 0.0) for c in cells.values())
        for ph in meta["kin_phases"]:
            remaining[ph] = sum((c.get(f"k_{ph}") or 0.0) for c in cells.values())
        series.append({"step": st, "time_h": t_h, "pore_volumes": st / N,
                       "outlet": {k: snap[k] for k in ("pH", "alkalinity_mg_l_as_caco3", "charge_balance_pct", "ionic_strength", "specific_conductance_us_cm")},
                       "totals_mg_l": snap["totals_mg_l"], "saturation_indices": snap["saturation_indices"],
                       "remaining_moles_per_kgw_cell_sum": remaining})
    if not series:
        raise PhreeqcError("sem linhas de transporte no resultado")
    last = series[-1]
    if abs(last["outlet"]["charge_balance_pct"]) > CHARGE_WARN_PCT:
        warnings.append("desbalanco de carga na saida acima de 5% (composicao incompleta)")
    if not req.kinetics.enabled:
        warnings.append("modo de EQUILIBRIO: resultado e um limite superior termodinamico (tempo de contato "
                        "nao limita a dissolucao). Ative a cinetica para efeito do tempo de residencia (H02).")
    else:
        k = req.kinetics
        warnings.append(f"cinetica: calcita pelo modelo {'Plummer-Wigley-Parkhurst 1978' if k.calcite_model == 'pwp' else 'Palandri-Kharaka 2004'}; "
                        f"dolomita (se presente) por Palandri-Kharaka 2004, forma {k.dolomite_form}, sem precipitacao; "
                        f"area GEOMETRICA (esferas de {k.grain_diameter_mm} mm, rugosidade {k.roughness}); area real (BET) nao medida: "
                        "resultado e dependente de premissa, nao de medicao.")
    inert = [l.material for l in req.bed.layers if not g["solids"][l.material]["material"]["reactive_default"]]
    if inert:
        warnings.append("materiais tratados como inertes por premissa (nao medida): " + ", ".join(inert))
    warnings.append("numero de celulas finito introduz dispersao numerica; contaminantes/tracos nao modelados sao desconhecidos.")
    if g["shifts"] * N > 2_000_000:
        warnings.append("simulacao muito longa")
    hyd = {"pore_volume_l": g["pore_volume_l"], "residence_time_h": g["residence_time_h"],
           "nominal_production_l_day": req.flow_l_h * 24.0,
           "nominal_production_note": "vazao x 24; pressupoe operacao continua e leito saturado",
           "time_step_s": g["dt_s"], "shifts": g["shifts"], "cells": N}
    solids = {k: {"mol_total": v["mol_total"], "mass_g": v["mass_g"],
                  **({"ssa_geometric_cm2_g": v.get("ssa_cm2_g")} if "ssa_cm2_g" in v else {})}
              for k, v in g["solids"].items()}
    return {"mode": "column", "status": "completed", "hydraulics": hyd, "solids": solids,
            "series": series, "selected_final": _select_series(last, req.outputs),
            "convergence": {"engine_errors": 0, "charge_balance_pct_outlet_final": last["outlet"]["charge_balance_pct"]},
            "warnings": warnings, "_deck": deck_text, "_conversions": conversions}


def _select_series(point: dict, outputs: list[str]) -> dict:
    sel = {}
    for name in outputs:
        if name == "pH":
            sel[name] = point["outlet"]["pH"]
        elif name == "alkalinity":
            sel[name] = point["outlet"]["alkalinity_mg_l_as_caco3"]
        elif name.startswith("SI_"):
            sel[name] = point["saturation_indices"].get(name[3:])
        else:
            sel[name] = point["totals_mg_l"].get(name)
    return sel


def simulate_local(request_dict: dict) -> dict:
    """Executa no processo atual (usado pelo worker isolado)."""
    req = parse_request(request_dict)
    res = _simulate_equilibrium(req, request_dict) if isinstance(req, EquilibriumRequest) \
        else _simulate_column(req, request_dict)
    deck_text, conv = res.pop("_deck"), res.pop("_conversions")
    res["provenance"] = _provenance(req, request_dict, deck_text, conv)
    return res


def simulate(request_dict: dict, timeout_s: int = DEFAULT_TIMEOUT_S, isolated: bool = True) -> dict:
    """Ponto de entrada. Em erro devolve status 'failed' com a causa; nunca inventa resultado."""
    created = datetime.now(timezone.utc).isoformat()
    try:
        parse_request(request_dict)
    except Exception as exc:
        return {"status": "rejected", "error": {"type": "validation", "detail": _validation_detail(exc)},
                "provenance": {"input_sha256": input_hash(request_dict), "geowater_version": __version__},
                "created_at": created, "warnings": []}
    try:
        if isolated:
            res = _run_worker(request_dict, timeout_s)
        else:
            res = simulate_local(request_dict)
    except subprocess.TimeoutExpired:
        return _failed(request_dict, created, "timeout", f"excedeu {timeout_s}s")
    except (PhreeqcError, ValueError) as exc:
        return _failed(request_dict, created, "engine", str(exc))
    except Exception as exc:  # falha inesperada do worker
        return _failed(request_dict, created, "internal", str(exc))
    res["created_at"] = created
    return res


def _validation_detail(exc: Exception):
    errs = getattr(exc, "errors", None)
    if callable(errs):
        return [{"loc": list(e["loc"]), "msg": e["msg"]} for e in errs()]
    return str(exc)


def _failed(request_dict, created, kind, detail) -> dict:
    return {"status": "failed", "error": {"type": kind, "detail": detail},
            "provenance": {"input_sha256": input_hash(request_dict), "geowater_version": __version__},
            "created_at": created, "warnings": []}


def _run_worker(request_dict: dict, timeout_s: int) -> dict:
    proc = subprocess.run([sys.executable, "-I", "-m", "geowater.worker"], input=json.dumps(request_dict),
                          capture_output=True, text=True, timeout=timeout_s, encoding="utf-8")
    if proc.returncode != 0:
        try:
            err = json.loads(proc.stdout)["error"]
        except Exception:
            err = proc.stderr.strip()[-500:] or f"worker saiu com codigo {proc.returncode}"
        if isinstance(err, dict) and err.get("kind") == "engine":
            raise PhreeqcError(err["detail"])
        raise RuntimeError(err if isinstance(err, str) else err.get("detail", str(err)))
    return json.loads(proc.stdout)
