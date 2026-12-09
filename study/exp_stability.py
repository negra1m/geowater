"""E10: estabilidade ao ar do efluente nominal de cada projeto (exposicao a atmosfera, precipitacao de calcita permitida)."""
from __future__ import annotations
import json
import design
from common import ATM, eq_request, run, save


def nominal(dz):
    r = run(design.request(dz, {"rough": 1.0, "calcite_model": "pwp", "dolomite_form": "sedimentary", "rain": "pure"}))
    s = r["series"][-1]
    return r, s


if __name__ == "__main__":
    ds = json.load(open("selected_designs.json", encoding="utf-8"))
    out = {}
    for name, dz in ds.items():
        r, s = nominal(dz)
        o = {"Ca": s["totals_mg_l"]["Ca"], "Mg": s["totals_mg_l"].get("Mg", 0.0), "pH": s["outlet"]["pH"], "alk": s["outlet"]["alkalinity_mg_l_as_caco3"]}
        w = {"pH": o["pH"], "temperature_c": 25.0, "elements_mg_l": {"Ca": o["Ca"], "Mg": max(o["Mg"], 0.0)}, "alkalinity_mg_l_as_caco3": o["alk"], "origin": "efluente simulado"}
        e = run(eq_request(w, [{"name": "Calcite", "moles": 1e-9}], {"mode": "open", "log_pco2": ATM}))
        if not e["status"].startswith("completed"):
            out[name] = {"nominal": o, "error": str(e.get("error"))}
            continue
        f = e["final"]; d = e["phases"]["Calcite"]["delta_moles"]
        out[name] = {"nominal": o, "after_air": {"Ca": f["totals_mg_l"]["Ca"], "Mg": f["totals_mg_l"].get("Mg", 0.0), "pH": f["pH"], "alk": f["alkalinity_mg_l_as_caco3"]},
                     "precip_caco3_mg_l": max(0.0, d) * 100087.0}
        print(name[:28], {k: round(v, 1) for k, v in o.items()}, "-> ar:", {k: round(v, 1) for k, v in out[name]["after_air"].items()}, "precip", round(out[name]["precip_caco3_mg_l"], 1), "mg/L")
    save("e10_stability", out)
