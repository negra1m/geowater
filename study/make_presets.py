"""Gera examples/recommended/*.json a partir dos projetos do estudo + metadados (UQ, estabilidade)."""
from __future__ import annotations
import json
import numpy as np
import design
from common import load

TITLES = {
    "P1_fechado_CO2carregado_rapido": ("P1 · leito fechado, água carregada com CO₂ 10^-1,5 atm, 0,7 h", "Alternativa compacta (140 L/dia por 10 L de leito). Exige fonte de CO₂ e armazenamento selado: exposta ao ar, perde ~30 mg/L como CaCO₃."),
    "P2_aberto_CO2solo": ("P2 · CO₂ fixo em 10^-2,25 atm (análogo de solo), 3 h", "Mais próximo do mecanismo natural (CO₂ de solo). Ca 38-40 mg/L, Mg 17 mg/L. Exposto ao ar, precipita ~73 mg/L como CaCO₃."),
    "P3_fechado_CO2carregado_calcita": ("P3 · fechado, CO₂ 10^-1,5 atm, 2,5 h, grão fino", "Variante de P1 com mais tempo de contato e grão de 0,5 mm."),
    "R1_spec_chuva_atmosferica_fechado": ("R1 · referência da spec: chuva atmosférica em leito fechado", "REPROVA em 100% das amostras: pH ~10 e Ca ~4 mg/L (falta carbono inorgânico: o sistema é limitado por CO₂)."),
    "R2_spec_aberto_atmosfera": ("R2 · referência da spec: leito aberto à atmosfera", "Estável ao ar, mas Ca ~15 mg/L e Mg ~7 mg/L: passa só em ~6% das amostras. Teto de calcita+dolomita em CO₂ atmosférico."),
}

if __name__ == "__main__":
    ds = json.load(open("selected_designs.json", encoding="utf-8"))
    uq, st = load("e7_uq"), load("e10_stability")
    for name, dz in ds.items():
        ok = [o for o in uq[name]["samples"] if "out" in o]
        pr = float(np.mean([o["viol"]["pass"] for o in ok]))
        pc = lambda v: [round(float(np.percentile([o["out"][v] for o in ok], q)), 2) for q in (5, 50, 95)]
        req = design.request(dz, {"rough": 1.0, "calcite_model": "pwp", "dolomite_form": "sedimentary", "rain": "pure"})
        meta = {"title": TITLES[name][0], "note": TITLES[name][1] + f" · aprovação na janela exploratória (Monte Carlo, n={len(ok)}): {pr:.0%}",
                "uq": {"pass_rate": pr, "Ca_p5_p50_p95": pc("Ca"), "Mg_p5_p50_p95": pc("Mg"), "pH_p5_p50_p95": pc("pH")},
                "stability_air": st[name], "window": design.WINDOW, "status": "SIMULADO; janela é proposta exploratória do estudo, não regulatória; sem validação experimental"}
        json.dump({"_meta": meta, "request": req}, open(f"../examples/recommended/{name}.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(name, f"{pr:.0%}", meta["uq"]["Ca_p5_p50_p95"], meta["uq"]["Mg_p5_p50_p95"], meta["uq"]["pH_p5_p50_p95"])
