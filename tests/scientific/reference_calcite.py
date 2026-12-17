"""Solver INDEPENDENTE de calcita em sistema aberto (nao usa PHREEQC).

Resolve, com scipy, o equilibrio calcita-CO2-H2O a 25 C com pCO2 fixa, balanco de carga,
atividades de Davies e os pares ionicos CaHCO3+ e CaCO3(aq). Constantes de Plummer & Busenberg (1982)
a 25 C (log10 K): K_H(CO2)=-1.468, K1=-6.352, K2=-10.329, Kcalcita=-8.48, CaHCO3+=1.106, CaCO3(aq)=3.224, Kw=-13.995.
Fonte das constantes: Plummer, L.N. & Busenberg, E. (1982) Geochim. Cosmochim. Acta 46, 1011-1040.
O PHREEQC (phreeqc.dat) usa conjunto de constantes e modelo de atividade proprios: a diferenca esperada e pequena.
"""
from __future__ import annotations
import math
from scipy.optimize import brentq

A_DAVIES = 0.5085
LOGK = {"H": -1.468, "K1": -6.352, "K2": -10.329, "Kc": -8.48, "CaHCO3": 1.106, "CaCO3": 3.224, "Kw": -13.995}
MW_CA = 40.078


def _gamma(z: int, I: float) -> float:
    sI = math.sqrt(I)
    return 10 ** (-A_DAVIES * z * z * (sI / (1 + sI) - 0.3 * I))


def solve_open_calcite(log_pco2: float) -> dict:
    K = {k: 10 ** v for k, v in LOGK.items()}
    co2 = K["H"] * 10 ** log_pco2  # mol/L, H2CO3*

    def state(logH_act: float, I: float):
        g1, g2 = _gamma(1, I), _gamma(2, I)
        aH = 10 ** logH_act
        a_hco3 = K["K1"] * co2 / aH
        a_co3 = K["K2"] * a_hco3 / aH
        a_ca = K["Kc"] / a_co3
        m_h, m_oh = aH / g1, (K["Kw"] / aH) / g1
        m_hco3, m_co3, m_ca = a_hco3 / g1, a_co3 / g2, a_ca / g2
        m_cahco3 = K["CaHCO3"] * a_ca * a_hco3 / g1 if False else (10 ** LOGK["CaHCO3"]) * a_ca * a_hco3 / g1
        m_caco3 = (10 ** LOGK["CaCO3"]) * a_ca * a_co3
        return m_h, m_oh, m_hco3, m_co3, m_ca, m_cahco3, m_caco3

    def solve_at_I(I):
        def f(logH):
            m_h, m_oh, m_hco3, m_co3, m_ca, m_cahco3, _ = state(logH, I)
            return 2 * m_ca + m_cahco3 + m_h - m_hco3 - 2 * m_co3 - m_oh
        logH = brentq(f, -10.5, -5.0, xtol=1e-13)
        return logH, state(logH, I)

    I = 1e-3
    for _ in range(200):
        logH, (m_h, m_oh, m_hco3, m_co3, m_ca, m_cahco3, m_caco3) = solve_at_I(I)
        I_new = 0.5 * (m_h + m_oh + m_hco3 + 4 * m_co3 + 4 * m_ca + m_cahco3)
        if abs(I_new - I) < 1e-14:
            break
        I = 0.5 * (I + I_new)
    ca_total = m_ca + m_cahco3 + m_caco3
    return {"pH": -logH, "ca_total_mol_l": ca_total, "ca_total_mg_l": ca_total * MW_CA * 1000, "I": I}
