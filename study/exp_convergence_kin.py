"""E11b: convergencia espacial em caso limitado por cinetica (grao 5 mm, fator de area 0,05, residencia 0,3 h, fechado, carga 10^-2)."""
from __future__ import annotations
import design
from common import run, save

if __name__ == "__main__":
    dz = {"co2": "closed", "reactive": 0.6, "calcite_share": 1.0, "d_mm": 5.0, "res_h": 0.3, "charge": -2.0}
    un = {"rough": 0.05, "calcite_model": "pwp", "dolomite_form": "sedimentary", "rain": "pure"}
    out = {}
    for n in [6, 12, 24, 48, 96]:
        req = design.request(dz, un); req["cells"] = n
        r = run(req); s = r["series"][-1]
        out[n] = {"Ca": s["totals_mg_l"]["Ca"], "pH": s["outlet"]["pH"]}
        print(n, round(out[n]["Ca"], 3), round(out[n]["pH"], 3), flush=True)
    save("e11b_convergence_kinetic", out)
