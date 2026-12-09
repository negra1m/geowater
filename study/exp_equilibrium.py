"""E1, E2, E5, E6: experimentos de equilibrio (limite superior termodinamico)."""
from __future__ import annotations
import numpy as np
from common import ATM, eq_request, pure_rain, run, pmap, save

CAL = [{"name": "Calcite", "moles": 1.0}]


def snap(r):
    f = r["final"]
    return {"pH": f["pH"], "Ca": f["totals_mg_l"]["Ca"], "Mg": f["totals_mg_l"].get("Mg", 0.0),
            "alk": f["alkalinity_mg_l_as_caco3"], "SI_cal": f["saturation_indices"]["Calcite"],
            "SI_dol": f["saturation_indices"]["Dolomite"], "ok": r["convergence"]["mass_balance_ok"],
            "cbal": f["charge_balance_pct"], "C": f["totals_mg_l"]["C"]}


def e1(p):  # sistema aberto, calcita em excesso, agua pre-equilibrada com o mesmo CO2
    return {"log_pco2": p, **snap(run(eq_request(pure_rain(p), CAL, {"mode": "open", "log_pco2": p})))}


def e2(args):  # agua carregada com CO2 a 'charge', depois contato com calcita FECHADO ou ABERTO
    charge, mode = args
    co2 = {"mode": "closed"} if mode == "closed" else {"mode": "open", "log_pco2": charge}
    r = run(eq_request(pure_rain(charge), CAL, co2))
    return {"charge_log_pco2": charge, "mode": mode, **snap(r)}


def e6(T):  # temperatura, aberto atmosferico
    r = run(eq_request(pure_rain(ATM, T), CAL, {"mode": "open", "log_pco2": ATM}))
    return {"T": T, **snap(r)}


def e5(charge):
    """Estabilidade: agua que saiu do leito em equilibrio com calcita (CO2 aberto a 'charge') e depois e
    exposta a atmosfera (degaseifica). Quanto CaCO3 precipita e quanto Ca resta."""
    r0 = run(eq_request(pure_rain(charge), CAL, {"mode": "open", "log_pco2": charge}))
    f = r0["final"]
    water = {"pH": f["pH"], "temperature_c": 25.0, "elements_mg_l": {"Ca": f["totals_mg_l"]["Ca"]},
             "alkalinity_mg_l_as_caco3": f["alkalinity_mg_l_as_caco3"], "origin": "saida simulada do leito"}
    r1 = run(eq_request(water, [{"name": "Calcite", "moles": 1e-9}], {"mode": "open", "log_pco2": ATM}))
    if not r1["status"].startswith("completed"):
        return {"charge_log_pco2": charge, "error": r1.get("error")}
    ph = r1["phases"]["Calcite"]
    precip_mg_l = max(0.0, ph["delta_moles"]) * 100087.0
    return {"charge_log_pco2": charge, "before": snap(r0), "after": snap(r1),
            "precip_caco3_mg_l": precip_mg_l, "initial_si_after_exposure_note": r1["initial"]["saturation_indices"]["Calcite"]}


if __name__ == "__main__":
    ladder = [round(x, 2) for x in np.arange(-3.5, -0.99, 0.25)]
    save("e1_pco2_ladder", pmap(e1, ladder))
    save("e2_closed_vs_open", pmap(e2, [(c, m) for c in (-3.4, -2.5, -2.0, -1.5, -1.0) for m in ("closed", "open")]))
    save("e6_temperature", pmap(e6, [5, 10, 15, 20, 25, 30, 35, 40]))
    save("e5_degassing", pmap(e5, [-3.4, -2.5, -2.0, -1.5, -1.0]))
    print("ok")
