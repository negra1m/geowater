"""E7: propagacao de incerteza (Monte Carlo, LHS) e sensibilidade (Spearman) para projetos escolhidos.
Incertas: diametro efetivo do grao, fator de area, temperatura, pCO2 de carga (desvio), modelo da calcita, forma da dolomita, chuva."""
from __future__ import annotations
import json
import sys
import numpy as np
from scipy.stats import qmc, spearmanr
from common import pmap, save, load
from design import evaluate

N = 120
SEED = 424242
RAINS = ["pure", "A_interior", "B_costeira", "C_remota"]


def samples(dz, n=N, seed=SEED):
    u = qmc.LatinHypercube(d=7, seed=seed).random(n)
    jobs = []
    for r in u:
        d = dict(dz)
        d["d_mm"] = float(dz["d_mm"] * 10 ** (-0.3 + 0.6 * r[0]))          # +-factor 2 no diametro efetivo
        d["charge"] = float(dz["charge"] + (-0.25 + 0.5 * r[3]))   # +-0.25 log (sem corte global: o corte antigo em -2.8 invalidou as referencias atmosfericas)
        un = {"rough": float(10 ** (np.log10(0.05) + r[1] * (1 - np.log10(0.05)))),     # 0.05 a 10
              "T": float(10 + 20 * r[2]),
              "calcite_model": "pwp" if r[4] < .5 else "pk",
              "dolomite_form": "sedimentary" if r[5] < .5 else "ordered",
              "rain": RAINS[min(3, int(r[6] * 4))]}
        jobs.append((d, un))
    return jobs


if __name__ == "__main__":
    designs = json.load(open("selected_designs.json", encoding="utf-8"))
    only = sys.argv[1:]
    if only:
        designs = {k: v for k, v in designs.items() if k.split("_")[0] in only}
    allout = load("e7_uq") if only else {}
    for name, dz in designs.items():
        out = pmap(evaluate, samples(dz))
        ok = [o for o in out if "out" in o]
        allout[name] = {"design": dz, "n": len(out), "errors": len(out) - len(ok), "samples": out}
        pass_rate = np.mean([o["viol"]["pass"] for o in ok])
        print(name, "n", len(ok), "taxa de aprovacao na janela:", round(float(pass_rate), 3))
        X = np.array([[o["dz"]["d_mm"], o["un"]["rough"], o["un"]["T"], o["dz"]["charge"]] for o in ok])
        for var in ("Ca", "Mg", "pH"):
            y = np.array([o["out"][var] for o in ok])
            rho = [round(float(spearmanr(X[:, i], y)[0]), 2) for i in range(4)]
            print("  ", var, "p5/p50/p95:", [round(float(np.percentile(y, q)), 2) for q in (5, 50, 95)], "spearman[d,fator_area,T,charge]:", rho)
    save("e7_uq", allout)
