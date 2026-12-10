"""E11: convergencia espacial da coluna (N de celulas) para P1-P3, R1, R2 (parametros nominais). Uma variavel: cells."""
from __future__ import annotations
import json
import design
from common import run, save

CELLS = [6, 12, 24, 48, 96]
NOM = {"rough": 1.0, "calcite_model": "pwp", "dolomite_form": "sedimentary", "rain": "pure"}

if __name__ == "__main__":
    ds = json.load(open("selected_designs.json", encoding="utf-8"))
    out = {}
    for name, dz in ds.items():
        out[name] = {}
        for n in CELLS:
            req = design.request(dz, NOM); req["cells"] = n
            r = run(req)
            if not r["status"].startswith("completed"):
                out[name][n] = {"error": str(r.get("error"))}; continue
            s = r["series"][-1]
            out[name][n] = {"Ca": s["totals_mg_l"]["Ca"], "Mg": s["totals_mg_l"].get("Mg", 0.0), "pH": s["outlet"]["pH"]}
        b = out[name][CELLS[-1]]
        print(name[:30], {n: (round(v["Ca"], 2), round(v["Mg"], 2), round(v["pH"], 2)) for n, v in out[name].items() if "Ca" in v})
    save("e11_convergence", out)
