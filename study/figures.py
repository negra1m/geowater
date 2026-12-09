"""Figuras do estudo (matplotlib). Todas rotuladas como SIMULADO."""
from __future__ import annotations
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import FIG, load
from design import WINDOW

plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": .25, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 150, "savefig.bbox": "tight"})
C = {"main": "#0f766e", "alt": "#b45309", "bad": "#b91c1c", "gray": "#64748b", "blue": "#1d4ed8"}
TAG = "simulado (PHREEQC, phreeqc.dat) · sem dado medido"


def fig1():
    r = load("e1_pco2_ladder")
    x = [a["log_pco2"] for a in r]
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
    ax[0].plot(x, [a["Ca"] for a in r], "-o", ms=3, color=C["main"], label="Ca")
    ax[0].axhspan(*WINDOW["Ca"], color=C["main"], alpha=.1, label="janela exploratória Ca")
    ax[0].axvline(-3.4, color=C["gray"], ls="--", lw=.8); ax[0].text(-3.38, 75, "atmosfera", rotation=90, fontsize=7, color=C["gray"])
    ax[0].axvspan(-2.86, -1.57, color=C["alt"], alpha=.08); ax[0].text(-2.82, 140, "faixa de solo (modelo)", fontsize=7, color=C["alt"])
    ax[0].set(xlabel="log10 pCO2 (atm)", ylabel="Ca (mg/L)", title="Teto de Ca em sistema aberto"); ax[0].legend(fontsize=7, loc="upper left")
    ax[1].plot(x, [a["pH"] for a in r], "-o", ms=3, color=C["blue"])
    ax[1].axhspan(*WINDOW["pH"], color=C["blue"], alpha=.08)
    ax[1].set(xlabel="log10 pCO2 (atm)", ylabel="pH de equilíbrio", title="pH no equilíbrio com calcita")
    fig.text(.01, -.1, TAG, fontsize=6, color=C["gray"]); fig.savefig(FIG / "fig1_pco2_ladder.png")


def fig2():
    r = load("e2_closed_vs_open")
    ch = sorted({a["charge_log_pco2"] for a in r})
    fig, ax = plt.subplots(figsize=(4.2, 2.9))
    w = .38
    for i, mode, col in ((0, "closed", C["alt"]), (1, "open", C["main"])):
        ys = [next(a["Ca"] for a in r if a["charge_log_pco2"] == c and a["mode"] == mode) for c in ch]
        ax.bar(np.arange(len(ch)) + (i - .5) * w, ys, w, color=col, label="fechado (sem reposição de CO₂)" if mode == "closed" else "aberto (pCO₂ fixa)")
    ax.axhspan(*WINDOW["Ca"], color=C["main"], alpha=.1)
    ax.set_xticks(range(len(ch))); ax.set_xticklabels([f"{c:g}" for c in ch])
    ax.set(xlabel="água carregada com CO₂ a log10 pCO2 =", ylabel="Ca na saída (mg/L)", title="CO₂ é o fator limitante")
    ax.legend(fontsize=7); fig.text(.01, -.12, TAG, fontsize=6, color=C["gray"]); fig.savefig(FIG / "fig2_closed_open.png")


def fig3():
    r = load("e5_degassing")
    fig, ax = plt.subplots(figsize=(4.2, 2.9))
    x = [a["charge_log_pco2"] for a in r]
    ax.plot(x, [a["before"]["Ca"] for a in r], "-o", ms=3, color=C["main"], label="Ca na saída do leito")
    ax.plot(x, [a["after"]["Ca"] for a in r], "-s", ms=3, color=C["bad"], label="Ca após exposição ao ar (equilíbrio)")
    ax.fill_between(x, [a["after"]["Ca"] for a in r], [a["before"]["Ca"] for a in r], color=C["bad"], alpha=.12, label="precipitaria como CaCO₃")
    ax.set(xlabel="log10 pCO2 de carga", ylabel="Ca (mg/L)", title="Estabilidade ao ar: o excesso precipita"); ax.legend(fontsize=7)
    fig.text(.01, -.12, TAG, fontsize=6, color=C["gray"]); fig.savefig(FIG / "fig3_degassing.png")


def fig4():
    r = load("e6_temperature")
    fig, ax = plt.subplots(figsize=(4.2, 2.9))
    ax.plot([a["T"] for a in r], [a["Ca"] for a in r], "-o", ms=3, color=C["main"])
    ax.set(xlabel="temperatura (°C)", ylabel="Ca em equilíbrio, atmosfera (mg/L)", title="Calcita é menos solúvel a quente")
    fig.text(.01, -.12, TAG, fontsize=6, color=C["gray"]); fig.savefig(FIG / "fig4_temperature.png")


def fig5():
    rows = load("e4_kinetics_grid")
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True)
    for k, d in enumerate((0.5, 2.0, 5.0)):
        for rg, ls in ((0.05, ":"), (1.0, "-"), (10.0, "--")):
            sel = sorted([a for a in rows if a["concept"].startswith("A") and a["d_mm"] == d and a["rough"] == rg], key=lambda a: a["res_h"])
            ax[0].plot([a["res_h"] for a in sel], [a["Ca"] for a in sel], ls, marker="o", ms=3, color=["#0f766e", "#b45309", "#1d4ed8"][k], label=f"{d} mm, fator {rg:g}")
    ax[0].set_xscale("log"); ax[0].set(xlabel="tempo de residência (h)", ylabel="Ca na saída (mg/L)", title="Cinética (fechado, CO₂ carregado)")
    ax[0].legend(fontsize=6)
    eq = max(a["Ca"] for a in rows if a["concept"].startswith("A"))
    ax[0].axhline(eq, color=C["gray"], ls=":", lw=1); ax[0].text(0.55, eq * .96, "limite de equilíbrio", fontsize=6, color=C["gray"])
    # tempo para 90% do equilibrio
    for rg, mk in ((0.05, "^"), (1.0, "o"), (10.0, "s")):
        xs, ys = [], []
        for d in (0.5, 1.0, 2.0, 5.0):
            sel = sorted([a for a in rows if a["concept"].startswith("A") and a["d_mm"] == d and a["rough"] == rg], key=lambda a: a["res_h"])
            t90 = next((a["res_h"] for a in sel if a["Ca"] >= .9 * eq), np.nan)
            xs.append(d); ys.append(t90)
        ax[1].plot(xs, ys, "-" + mk, ms=4, label=f"fator de área {rg:g}")
    ax[1].set(xlabel="diâmetro do grão (mm)", title="Menor residência com ≥90% do equilíbrio"); ax[1].legend(fontsize=7)
    fig.text(.01, -.1, TAG + " · área geométrica; BET real não medida", fontsize=6, color=C["gray"]); fig.savefig(FIG / "fig5_kinetics.png")


def fig6():
    ds = load("e8_pareto_designs")
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.0))
    for mode, col, mk in (("closed", C["alt"], "o"), ("open", C["main"], "s")):
        sel = [d for d in ds if d["dz"]["co2"] == mode]
        ax[0].scatter([d["res_h"] for d in sel], [d["worst_violation"] + 1e-3 for d in sel], s=14, color=col, marker=mk, alpha=.7,
                      label="CO₂ fechado (água carregada)" if mode == "closed" else "CO₂ aberto (pCO₂ fixa)")
    ax[0].set_xscale("log"); ax[0].set_yscale("log"); ax[0].axhline(1.2e-3, color=C["gray"], ls=":", lw=.8)
    ax[0].text(0.11, 1.5e-3, "violação 0 = passa a janela em todo o conjunto", fontsize=6, color=C["gray"])
    ax[0].set(xlabel="tempo de residência (h) · menor = reator menor", ylabel="pior violação da janela (+0,001)", title="Busca inversa (200 projetos)"); ax[0].legend(fontsize=6)
    rp = [d for d in ds if d["robust_pass"]]
    for d in rp:
        col = C["alt"] if d["dz"]["co2"] == "closed" else C["main"]
        ca, mg = d["Ca_range"], d["Mg_range"]
        ax[1].add_patch(plt.Rectangle((ca[0], mg[0]), ca[1] - ca[0], mg[1] - mg[0], color=col, alpha=.35))
    ax[1].add_patch(plt.Rectangle((WINDOW["Ca"][0], WINDOW["Mg"][0]), WINDOW["Ca"][1] - WINDOW["Ca"][0], WINDOW["Mg"][1] - WINDOW["Mg"][0], fill=False, ec="k", ls="--", lw=.8))
    ax[1].set(xlim=(0, 70), ylim=(0, 25), xlabel="Ca na saída (mg/L)", ylabel="Mg na saída (mg/L)", title=f"{len(rp)} robustos: Ca × Mg")
    fig.text(.01, -.06, TAG + " · janela exploratória tracejada (proposta, não regulatória)", fontsize=6, color=C["gray"]); fig.savefig(FIG / "fig6_pareto.png")


def fig7():
    import numpy as np
    uq = load("e7_uq")
    names = list(uq)
    fig, ax = plt.subplots(1, 3, figsize=(7.4, 3.2))
    for j, (var, lab) in enumerate((("Ca", "Ca (mg/L)"), ("Mg", "Mg (mg/L)"), ("pH", "pH"))):
        data = [[o["out"][var] for o in uq[n]["samples"] if "out" in o] for n in names]
        bp = ax[j].boxplot(data, orientation="vertical", whis=(5, 95), showfliers=False, patch_artist=True)
        for patch, n in zip(bp["boxes"], names):
            patch.set_facecolor(C["main"] if n.startswith("P") else C["gray"]); patch.set_alpha(.6)
        lo, hi = WINDOW[var]
        ax[j].axhspan(lo, hi, color=C["main"], alpha=.1)
        ax[j].set_xticklabels([n.split("_")[0] for n in names]); ax[j].set(ylabel=lab, title=var)
    fig.subplots_adjust(wspace=.4)
    fig.text(.01, -.02, TAG + " · caixa p25-p75, bigodes p5-p95, 120 amostras por projeto; P = projetos propostos, R = referências", fontsize=6, color=C["gray"]); fig.savefig(FIG / "fig7_uq.png")


def fig8():
    rows = load("e3_ratio")
    fig, ax = plt.subplots(figsize=(4.4, 2.9))
    for co2, col in (("open", C["main"]), ("closed", C["alt"])):
        sel = sorted([o for o in rows if "out" in o and o["dz"]["co2"] == co2 and o["dz"]["res_h"] == 4.0 and o["un"]["dolomite_form"] == "sedimentary"], key=lambda o: o["dz"]["calcite_share"])
        ax.plot([o["dz"]["calcite_share"] for o in sel], [o["out"]["Ca"] for o in sel], "-o", ms=3, color=col, label=f"Ca, {co2}")
        ax.plot([o["dz"]["calcite_share"] for o in sel], [o["out"]["Mg"] for o in sel], "--s", ms=3, color=col, label=f"Mg, {co2}")
    ax.set(xlabel="fração de calcita entre os minerais reativos", ylabel="mg/L na saída", title="Razão calcita/dolomita (res. 4 h, grão 1 mm)"); ax.legend(fontsize=6)
    fig.text(.01, -.12, TAG, fontsize=6, color=C["gray"]); fig.savefig(FIG / "fig8_ratio.png")


if __name__ == "__main__":
    import sys
    which = sys.argv[1:] or ["1", "2", "3", "4"]
    for k in which:
        {"1": fig1, "2": fig2, "3": fig3, "4": fig4, "5": fig5, "6": fig6, "7": fig7, "8": fig8}[k]()
    print("figuras", which, "ok")
