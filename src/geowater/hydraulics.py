"""Hidráulica do leito, separada da química (spec seção 06)."""
from __future__ import annotations


def residence_time_h(bed_volume_l: float, porosity: float, flow_l_h: float) -> float:
    """Tempo de residência ideal = volume do leito x porosidade / vazão."""
    return bed_volume_l * porosity / flow_l_h


def nominal_production_l_day(flow_l_h: float) -> float:
    """Produção nominal = vazão x 24 (pressupõe operação contínua e leito saturado)."""
    return flow_l_h * 24.0
