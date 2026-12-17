"""Agrega E8: por projeto, pior caso no conjunto de incerteza; fronteira de Pareto (violacao, residencia)."""
from __future__ import annotations
import json
from collections import defaultdict
from common import load, save


def key(dz):
    return json.dumps(dz, sort_keys=True)


def aggregate():
    raw = load("e8_pareto_raw")
    g = defaultdict(list)
    errors = 0
    for o in raw:
        if "error" in o:
            errors += 1
            continue
        g[key(o["dz"])].append(o)
    designs = []
    for k, lst in g.items():
        dz = lst[0]["dz"]
        worst = max(l["viol"]["total"] for l in lst)
        designs.append({"dz": dz, "n_eval": len(lst), "worst_violation": worst, "robust_pass": all(l["viol"]["pass"] for l in lst),
                        "any_pass": any(l["viol"]["pass"] for l in lst),
                        "Ca_range": [min(l["out"]["Ca"] for l in lst), max(l["out"]["Ca"] for l in lst)],
                        "Mg_range": [min(l["out"]["Mg"] for l in lst), max(l["out"]["Mg"] for l in lst)],
                        "pH_range": [min(l["out"]["pH"] for l in lst), max(l["out"]["pH"] for l in lst)],
                        "nominal_l_day": lst[0]["nominal_l_day"], "res_h": dz["res_h"]})
    return designs, errors


def pareto(designs):
    front = []
    for d in designs:
        dominated = any((e["worst_violation"] <= d["worst_violation"] and e["res_h"] <= d["res_h"] and
                         (e["worst_violation"] < d["worst_violation"] or e["res_h"] < d["res_h"])) for e in designs)
        if not dominated:
            front.append(d)
    return sorted(front, key=lambda d: d["res_h"])


if __name__ == "__main__":
    designs, errors = aggregate()
    print(len(designs), "projetos;", errors, "avaliacoes com erro")
    for mode in ("closed", "open"):
        ds = [d for d in designs if d["dz"]["co2"] == mode]
        rp = [d for d in ds if d["robust_pass"]]
        print(f"\n[{mode}] projetos={len(ds)} robustos(passam em todo o conjunto)={len(rp)} passam em algum={sum(d['any_pass'] for d in ds)}")
        for d in pareto(ds)[:8]:
            z = d["dz"]
            print(f"  res={z['res_h']:.2f}h d={z['d_mm']:.2f}mm react={z['reactive']:.2f} cal_share={z['calcite_share']:.2f} charge={z['charge']:.2f} | worst_viol={d['worst_violation']:.3f} Ca{[round(x) for x in d['Ca_range']]} Mg{[round(x,1) for x in d['Mg_range']]} pH{[round(x,2) for x in d['pH_range']]} L/dia={d['nominal_l_day']:.0f}")
    save("e8_pareto_designs", designs)
