"""Conversões de unidades com registro explícito (mg/L != mol/kg de água)."""
from __future__ import annotations

# Massas molares dos elementos (g/mol), IUPAC 2021 (valores convencionais arredondados).
ATOMIC_MASS = {
    "Ca": 40.078, "Mg": 24.305, "Na": 22.98977, "K": 39.0983, "Cl": 35.45,
    "S": 32.06, "N": 14.007, "C": 12.011, "Si": 28.085, "Fe": 55.845,
    "Mn": 54.938, "Al": 26.982, "F": 18.998, "P": 30.974,
    "N(5)": 14.007, "N(-3)": 14.007,  # nitrato-N e amonio-N explicitos
}
# Nome do elemento no PHREEQC (estado de oxidação explícito onde há ambiguidade).
PHREEQC_ELEMENT = {"S": "S(6)", "N": "N(5)", "Fe": "Fe(2)"}

CACO3_EQ_WEIGHT = 50.043  # g/eq (CaCO3 / 2)


def water_density_kg_l(temp_c: float) -> float:
    """Densidade da água pura (Kell, 1975), kg/L. Aproximação para águas diluídas."""
    t = temp_c
    rho = (999.83952 + 16.945176 * t - 7.9870401e-3 * t**2 - 46.170461e-6 * t**3
           + 105.56302e-9 * t**4 - 280.54253e-12 * t**5) / (1 + 16.879850e-3 * t)
    return rho / 1000.0


def mg_l_to_mol_kgw(element: str, mg_l: float, temp_c: float) -> float:
    """mg/L do elemento -> mol/kg de água. Desconsidera a massa dos solutos (água diluída)."""
    if element not in ATOMIC_MASS:
        raise ValueError(f"elemento sem massa molar registrada: {element}")
    return (mg_l / 1000.0 / ATOMIC_MASS[element]) / water_density_kg_l(temp_c)


def alk_mg_l_caco3_to_eq_kgw(alk_mg_l: float, temp_c: float) -> float:
    return (alk_mg_l / 1000.0 / CACO3_EQ_WEIGHT) / water_density_kg_l(temp_c)


def mol_kgw_to_mg_l(element: str, mol_kgw: float, temp_c: float) -> float:
    return mol_kgw * ATOMIC_MASS[element] * 1000.0 * water_density_kg_l(temp_c)


def eq_kgw_to_alk_mg_l_caco3(eq_kgw: float, temp_c: float) -> float:
    return eq_kgw * CACO3_EQ_WEIGHT * 1000.0 * water_density_kg_l(temp_c)
