"""Janela-alvo exploratoria e avaliacao de projetos candidatos (coluna fechada ou aberta)."""
from __future__ import annotations
from common import ATM, rain, run

# JANELA EXPLORATORIA DE PROJETO: proposta do estudo, NAO regulatoria e NAO decidida pelo PO.
# Dureza maxima: VMP 300 mg/L CaCO3 (Portaria 888/2021, Anexo 11, conforme research/data_sources.md; confirmar com ADVOCLAUDIO).
WINDOW = {"Ca": (20.0, 60.0), "Mg": (5.0, 20.0), "pH": (6.5, 8.5), "hardness_max": 300.0}
BED_L, POR = 10.0, 0.4


def hardness(ca: float, mg: float) -> float:
    return ca * 2.497 + mg * 4.118  # mg/L como CaCO3


def violation(o: dict) -> dict:
    v = {}
    for k in ("Ca", "Mg"):
        lo, hi = WINDOW[k]
        v[k] = max(0.0, (lo - o[k]) / lo, (o[k] - hi) / hi)
    lo, hi = WINDOW["pH"]
    v["pH"] = max(0.0, lo - o["pH"], o["pH"] - hi)
    v["hardness"] = max(0.0, (o["hardness"] - WINDOW["hardness_max"]) / WINDOW["hardness_max"])
    v["total"] = sum(v.values())
    v["pass"] = v["total"] == 0.0
    return v


def request(dz: dict, un: dict) -> dict:
    """dz: variaveis de projeto; un: variaveis incertas."""
    r_react, s_cal = dz["reactive"], dz["calcite_share"]
    layers = []
    if r_react * s_cal > 1e-9:
        layers.append({"material": "calcite", "fraction": round(r_react * s_cal, 6)})
    if r_react * (1 - s_cal) > 1e-9:
        layers.append({"material": "dolomite", "fraction": round(r_react * (1 - s_cal), 6)})
    if r_react < 1 - 1e-9:
        layers.append({"material": "quartz", "fraction": round(1 - r_react, 6)})
    tot = sum(l["fraction"] for l in layers)
    layers[-1]["fraction"] = round(layers[-1]["fraction"] + (1 - tot), 6)
    T = un.get("T", 25.0)
    pore = BED_L * POR
    co2 = {"mode": "closed"} if dz["co2"] == "closed" else {"mode": "open", "log_pco2": dz["charge"]}
    return {"mode": "column", "water": rain(un.get("rain", "pure"), dz["charge"], T), "bed": {"volume_l": BED_L, "porosity": POR, "layers": layers},
            "flow_l_h": pore / dz["res_h"], "hours": 3.5 * dz["res_h"], "cells": 6, "co2": co2,
            "kinetics": {"enabled": True, "grain_diameter_mm": dz["d_mm"], "roughness": un.get("rough", 1.0),
                         "calcite_model": un.get("calcite_model", "pwp"), "dolomite_form": un.get("dolomite_form", "sedimentary")}}


def evaluate(args):
    dz, un = args
    r = run(request(dz, un))
    if not r["status"].startswith("completed"):
        return {"dz": dz, "un": un, "error": str(r.get("error"))}
    s = r["series"][-1]
    o = {"Ca": s["totals_mg_l"]["Ca"], "Mg": s["totals_mg_l"].get("Mg", 0.0), "pH": s["outlet"]["pH"],
         "alk": s["outlet"]["alkalinity_mg_l_as_caco3"], "SI_cal": s["saturation_indices"]["Calcite"],
         "SI_dol": s["saturation_indices"]["Dolomite"], "cb": s["outlet"]["charge_balance_pct"]}
    o["hardness"] = hardness(o["Ca"], o["Mg"])
    return {"dz": dz, "un": un, "out": o, "viol": violation(o), "nominal_l_day": r["hydraulics"]["nominal_production_l_day"]}
