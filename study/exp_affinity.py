"""E9: o que-se (what-if) do expoente de afinidade q: cinetica perto do equilibrio mais lenta que o modelo linear."""
from __future__ import annotations
import json
from common import pmap, save, rain, run
import design

def one(a):
    name, dz, q, rough = a
    req = design.request(dz, {"rough": rough, "calcite_model": "pk", "dolomite_form": "sedimentary"})
    req["kinetics"]["affinity_exponent"] = q
    r = run(req)
    if not r["status"].startswith("completed"):
        return {"design": name, "q": q, "rough": rough, "error": str(r.get("error"))}
    s = r["series"][-1]
    o = {"Ca": s["totals_mg_l"]["Ca"], "Mg": s["totals_mg_l"].get("Mg", 0.0), "pH": s["outlet"]["pH"]}
    o["hardness"] = design.hardness(o["Ca"], o["Mg"])
    return {"design": name, "q": q, "rough": rough, "out": o, "viol": design.violation(o)}

if __name__ == "__main__":
    ds = json.load(open("selected_designs.json", encoding="utf-8"))
    jobs = [(n, ds[n], q, rg) for n in ("R2_spec_aberto_atmosfera", "P2_aberto_CO2solo", "P1_fechado_CO2carregado_rapido") for q in (1.0, 2.0, 4.0) for rg in (0.05, 1.0, 10.0)]
    out = pmap(one, jobs)
    save("e9_affinity", out)
    for o in out:
        print(o["design"][:6], "q", o["q"], "fator_area", o["rough"], "->", {k: round(v, 1) for k, v in o["out"].items()} if "out" in o else o["error"][:80], "passa" if o.get("viol", {}).get("pass") else "")
