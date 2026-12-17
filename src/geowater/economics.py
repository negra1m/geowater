"""Custo por litro: fórmulas da especificação v0.1 (seção 10). Hipóteses, não orçamento."""
from __future__ import annotations


def cost_per_liter(capex: float, nominal_l_day: float, years: float, annual_maintenance: float,
                   monthly_operation: float, utilization: float) -> dict:
    volume = nominal_l_day * 365.0 * years * utilization
    cost = capex + years * (annual_maintenance + 12.0 * monthly_operation)
    per_l = cost / volume
    return {
        "volume_l": volume, "cost_total": cost, "cost_per_l": per_l,
        "cost_per_20l": per_l * 20.0, "monthly_amortized": cost / (years * 12.0),
        "scope_note": ("Modelo simplificado da spec v0.1: nao inclui captacao, cisterna, perdas, "
                       "energia, certificacao, falhas nem inflacao; nao representa volume seguro entregue."),
    }
