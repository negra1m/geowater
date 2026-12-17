"""Utilitarios do estudo computacional GeoWater. Tudo aqui e SIMULADO; nenhum dado medido."""
from __future__ import annotations
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from geowater.engine import simulate

HERE = Path(__file__).parent
RES = HERE / "results"
FIG = HERE / "figures"
ATM = -3.4  # log10 pCO2 atmosferico (~400 ppm); ver research/data_sources.md


def pure_rain(log_pco2: float = ATM, T: float = 25.0) -> dict:
    """Agua pluvial IDEALIZADA: so CO2 dissolvido (sem ions de chuva). Controle de referencia."""
    return {"pH": 5.6, "temperature_c": T, "elements_mg_l": {}, "initial_log_pco2": log_pco2,
            "origin": "agua idealizada em equilibrio com CO2(g); sem ions (controle)"}


def eq_request(water: dict, phases: list[dict], co2: dict) -> dict:
    return {"mode": "equilibrium", "water": water, "phases": phases, "co2": co2, "database_id": "phreeqc.dat"}


def run(req: dict) -> dict:
    return simulate(req, isolated=False)


def pmap(fn, items, workers: int = 5):
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return list(ex.map(fn, items, chunksize=2))


def save(name: str, obj) -> None:
    (RES / f"{name}.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")


def load(name: str):
    return json.loads((RES / f"{name}.json").read_text(encoding="utf-8"))


# --- composicoes de chuva brasileiras (research/data_sources.md, secao 1), VWM em ueq/L ----------
# A: Araraquara SP (Oliveira et al. 2012, Tab.1; n=21, dois blocos curtos). B: Niteroi RJ bulk (Souza & Mello 2025, Tab.2).
# C: Balbina AM wet-only (Pauliquevis et al. 2007, Tab.5; preprint). Nenhuma reporta alcalinidade.
RAIN_UEQ = {
    "A_interior": {"H": 5.9, "Na": 4.0, "NH4": 7.8, "K": 3.8, "Ca": 20.2, "Mg": 2.4, "Cl": 9.5, "NO3": 10.1, "SO4": 6.0},
    "B_costeira": {"H": 1.2, "Na": 92.5, "NH4": 20.4, "K": 8.4, "Ca": 23.2, "Mg": 22.2, "Cl": 103.2, "NO3": 22.3, "SO4": 35.2},
    "C_remota": {"H": 12.6, "Na": 3.8, "NH4": 3.7, "K": 1.5, "Ca": 1.8, "Mg": 1.9, "Cl": 5.2, "NO3": 5.4, "SO4": 3.4},
}
_M = {"Na": 22.98977, "K": 39.0983, "Ca": 40.078, "Mg": 24.305, "Cl": 35.45}
_CHG = {"Na": 1, "K": 1, "Ca": 2, "Mg": 2, "Cl": 1}


def rain(name: str, log_pco2: float = ATM, T: float = 25.0, gap_to_alkalinity: bool = True) -> dict:
    """Agua de chuva a partir de VWM. O deficit de anions (excesso de cations) NAO medido e atribuido a
    alcalinidade quando gap_to_alkalinity=True: premissa EXPLICITA (a fonte nao mede HCO3-/organicos)."""
    if name == "pure":
        return pure_rain(log_pco2, T)
    c = RAIN_UEQ[name]
    el = {k: c[k] / _CHG[k] * _M[k] / 1000.0 for k in _M}                      # ueq/L -> mg/L
    el["S"] = c["SO4"] / 2 * 32.06 / 1000.0                                      # SO4 como S
    el["N(5)"] = c["NO3"] * 14.007 / 1000.0
    el["N(-3)"] = c["NH4"] * 14.007 / 1000.0
    cat = c["H"] + c["Na"] + c["NH4"] + c["K"] + c["Ca"] + c["Mg"]
    an = c["Cl"] + c["NO3"] + c["SO4"]
    w = {"pH": 5.6, "temperature_c": T, "elements_mg_l": el, "initial_log_pco2": log_pco2,
         "origin": f"VWM {name} (data_sources.md); gap cat-an = {cat - an:.1f} ueq/L"}
    if gap_to_alkalinity and cat - an > 0:
        w["alkalinity_mg_l_as_caco3"] = (cat - an - c["H"]) * 50.043 / 1000.0 if cat - an - c["H"] > 0 else 0.0
    return w
