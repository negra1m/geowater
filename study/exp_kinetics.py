"""E4: cinetica de calcita (PWP 1978): grao x rugosidade x tempo de residencia."""
from __future__ import annotations
import itertools
from common import ATM, pure_rain, run, pmap, save, load

BED_L, POR = 10.0, 0.4


def col(water, co2, d, rough, res_h, cal_frac=0.6, cells=6, T=25.0):
    pore = BED_L * POR
    flow = pore / res_h
    return {"mode": "column", "water": water,
            "bed": {"volume_l": BED_L, "porosity": POR,
                    "layers": [{"material": "calcite", "fraction": cal_frac}] + ([{"material": "quartz", "fraction": round(1 - cal_frac, 6)}] if cal_frac < 1 else [])},
            "flow_l_h": flow, "hours": 3.5 * res_h, "cells": cells, "co2": co2,
            "kinetics": {"enabled": True, "grain_diameter_mm": d, "roughness": rough}}


def one(a):
    concept, d, rough, res = a
    if concept == "A_closed_charged_-2.0":
        req = col(pure_rain(-2.0), {"mode": "closed"}, d, rough, res)
    else:
        req = col(pure_rain(ATM), {"mode": "open", "log_pco2": ATM}, d, rough, res)
    r = run(req)
    if not r["status"].startswith("completed"):
        return {"concept": concept, "d": d, "rough": rough, "res_h": res, "error": str(r.get("error"))}
    s = r["series"][-1]
    return {"concept": concept, "d_mm": d, "rough": rough, "res_h": res, "Ca": s["totals_mg_l"]["Ca"],
            "pH": s["outlet"]["pH"], "alk": s["outlet"]["alkalinity_mg_l_as_caco3"], "SI": s["saturation_indices"]["Calcite"],
            "flow_l_h": r["hydraulics"]["time_step_s"] and BED_L * POR / res, "nominal_l_day": r["hydraulics"]["nominal_production_l_day"]}


if __name__ == "__main__":
    grid = list(itertools.product(["A_closed_charged_-2.0", "B_open_atm"], [0.5, 1.0, 2.0, 5.0], [0.05, 1.0, 10.0], [0.5, 1, 2, 4, 8, 16]))
    out = pmap(one, grid)
    save("e4_kinetics_grid", out)
    bad = [o for o in out if "error" in o]
    print(len(out), "runs;", len(bad), "errors", bad[:2])
