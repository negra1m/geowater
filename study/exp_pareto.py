"""E8: busca inversa (LHS multiobjetivo) por projetos candidatos, robusta ao fator de area (0,05 a 10) e a forma da dolomita.
Objetivos: (1) pior violacao da janela exploratoria no conjunto de incerteza; (2) tempo de residencia (proxy de tamanho de reator).
Sementes fixas; todas as avaliacoes gravadas (nada descartado)."""
from __future__ import annotations
import itertools
import numpy as np
from scipy.stats import qmc
from common import pmap, save
from design import evaluate

N = 100
SEED = 20261209
UNC = [{"rough": r, "dolomite_form": f} for r in (0.05, 10.0) for f in ("sedimentary", "ordered")]

if __name__ == "__main__":
    jobs, designs = [], []
    for co2 in ("closed", "open"):
        u = qmc.LatinHypercube(d=5, seed=SEED).random(N)
        for row in u:
            dz = {"co2": co2, "reactive": float(0.3 + 0.6 * row[0]), "calcite_share": float(row[1]),
                  "d_mm": float(10 ** (np.log10(0.5) + row[2] * (np.log10(10) - np.log10(0.5)))),
                  "res_h": float(10 ** (np.log10(0.1) + row[3] * (np.log10(24) - np.log10(0.1)))),
                  "charge": float(-2.5 + 1.5 * row[4])}
            designs.append(dz)
            for un in UNC:
                jobs.append((dz, un))
    out = pmap(evaluate, jobs)
    save("e8_pareto_raw", out)
    print(len(out), "avaliacoes;", sum("error" in o for o in out), "erros")
