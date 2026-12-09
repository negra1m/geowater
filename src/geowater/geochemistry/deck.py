"""Gera decks PHREEQC a partir de requests validados. Nunca executa texto PHREEQC de usuarios."""
from __future__ import annotations
import math

from ..units import (ATOMIC_MASS, PHREEQC_ELEMENT, alk_mg_l_caco3_to_eq_kgw, mg_l_to_mol_kgw,
                     water_density_kg_l)
from ..domain import WaterProfile
from ..registry import get_material

SI_ALWAYS = ["Calcite", "Aragonite", "Dolomite", "Quartz"]
SPECIES = ["Ca+2", "Mg+2", "HCO3-", "CO3-2", "CO2", "CaCO3", "CaHCO3+", "MgHCO3+", "OH-", "H+"]


def _num(x: float) -> str:
    return repr(float(x))


def solution_block(sol: str, water: WaterProfile, conversions: list | None = None) -> str:
    T = water.temperature_c
    lines = [f"SOLUTION {sol}", " units mol/kgw", f" temp {_num(T)}",
             f" pH {_num(water.pH)}" + (" charge" if water.charge_balance == "pH" else "")]
    for el, mg in sorted(water.elements_mg_l.items()):
        v = mg_l_to_mol_kgw(el, mg, T)
        lines.append(f" {PHREEQC_ELEMENT.get(el, el)} {_num(v)}")
        if conversions is not None:
            conversions.append({"quantity": el, "original_value": mg, "original_unit": "mg/L",
                                "converted_value": v, "converted_unit": "mol/kgw",
                                "method": f"mg/L / M({ATOMIC_MASS[el]} g/mol) / 1000 / rho_agua({water_density_kg_l(T):.5f} kg/L); massa dos solutos desprezada"})
    if water.alkalinity_mg_l_as_caco3 is not None:
        v = alk_mg_l_caco3_to_eq_kgw(water.alkalinity_mg_l_as_caco3, T)
        lines.append(f" Alkalinity {_num(v)}")
        if conversions is not None:
            conversions.append({"quantity": "alkalinity", "original_value": water.alkalinity_mg_l_as_caco3,
                                "original_unit": "mg/L as CaCO3", "converted_value": v,
                                "converted_unit": "eq/kgw", "method": "mg/L / 50043 mg/eq / rho_agua"})
    lines.append(" -water 1")
    return "\n".join(lines)


def selected_output(elements: list[str], phases_extra: list[str], eq_phases: list[str],
                    kin_phases: list[str]) -> str:
    els = sorted(set(elements) | {"Ca", "Mg", "C"})
    si = list(dict.fromkeys(SI_ALWAYS + phases_extra))
    ls = ["SELECTED_OUTPUT 1", " -reset false", " -high_precision true", " -simulation true",
          " -state true", " -solution true", " -step true", " -time true", " -pH true", " -pe true",
          " -temperature true", " -alkalinity true", " -ionic_strength true", " -water true",
          " -charge_balance true", " -percent_error true",
          " -totals " + " ".join(PHREEQC_ELEMENT.get(e, e) for e in els),
          " -molalities " + " ".join(SPECIES),
          " -saturation_indices " + " ".join(si)]
    if eq_phases:
        ls.append(" -equilibrium_phases " + " ".join(eq_phases))
    if kin_phases:
        ls.append(" -kinetic_reactants " + " ".join(kin_phases))
    ls.append("USER_PUNCH 1\n -headings SC_uS_cm\n -start\n 10 PUNCH SC\n -end")
    return "\n".join(ls)


def pre_equilibrate_block(sol: str, log_pco2: float) -> str:
    # numero 9999 (> maximo de celulas): o conjunto de fases do pre-equilibrio nao pode ser herdado por celulas
    return (f"USE solution {sol}\nEQUILIBRIUM_PHASES 9999\n CO2(g) {_num(log_pco2)} 10\n"
            f"SAVE solution {sol}\nEND")


def equilibrium_deck(req, conversions: list) -> tuple[str, dict]:
    w = req.water
    phase_names = [p.name for p in req.phases]
    meta = {"initial_sim": 1, "final_sim": 3 if w.initial_log_pco2 is not None else 2,
            "eq_phases": phase_names + (["CO2(g)"] if req.co2.mode == "open" else [])}
    parts = [f"TITLE geowater equilibrium\n{solution_block('1', w, conversions)}\n"
             f"{selected_output(list(w.elements_mg_l), phase_names, meta['eq_phases'], [])}\nEND"]
    sim = 2
    if w.initial_log_pco2 is not None:
        parts.append(pre_equilibrate_block("1", w.initial_log_pco2))
        meta["initial_sim"] = 2
        sim = 3
    eq = ["EQUILIBRIUM_PHASES 2"] + [f" {p.name} 0 {_num(p.moles)}" for p in req.phases]
    if req.co2.mode == "open":
        eq.append(f" CO2(g) {_num(req.co2.log_pco2)} 10")
    parts.append("USE solution 1\n" + "\n".join(eq) + "\nEND")
    return "\n".join(parts) + "\n", meta


# --- cinetica de calcita (Plummer, Wigley & Parkhurst, 1978) ---------------------------------
PWP_RATE = """RATES
Calcite
 -start
 10 si_cc = SI("Calcite")
 20 m0_ = M0
 30 if (M <= 0 and si_cc < 0) then goto 200
 40 tkel = TC + 273.16
 50 k1 = 10^(0.198 - 444.0 / tkel)
 60 k2 = 10^(2.84 - 2177.0 / tkel)
 70 if (tkel <= 298.15) then k3 = 10^(-5.86 - 317.0 / tkel)
 80 if (tkel > 298.15) then k3 = 10^(-1.1 - 1737.0 / tkel)
 90 t = 1
 100 if (m0_ > 0) then t = M / m0_
 110 if (t <= 0) then t = 1
 120 rate = 1e-3 * PARM(1) * t^0.67 * (k1 * ACT("H+") + k2 * ACT("CO2") + k3 * ACT("H2O"))
 130 rate = rate * (1 - 10^(2/3 * si_cc))
 140 moles = rate * TIME
 150 if (moles > M) then moles = M
 160 if (moles >= 0) then goto 200
 170 tmp = TOT("Ca")
 180 mc = TOT("C(4)")
 190 if (mc < tmp) then tmp = mc
 195 if (-moles > tmp) then moles = -tmp
 200 SAVE moles
 -end
"""


def pk_rate_block(name: str, phase: str, params: dict, precipitation: bool, q: float = 1.0) -> str:
    """Lei de taxa de 3 mecanismos (Palandri & Kharaka 2004, Eq. 6-7): acido (a_H+^n), neutro e carbonato (PCO2^n),
    com Arrhenius em relacao a 25 C e fator (1 - Omega). PARM(1) = area superficial (m2) por kg de agua."""
    ac, ne, ca = params["acid"], params["neutral"], params["carbonate"]
    ex = lambda E: f"exp(-{_num(E)} / rgas * (1 / tkel - 1 / 298.15))"
    guard = "" if precipitation else " 25 if (sicc >= 0) then goto 200\n"
    return f"""RATES
{name}
 -start
 10 sicc = SI("{phase}")
 20 m0_ = M0
 30 if (M <= 0 and sicc < 0) then goto 200
 40 tkel = TC + 273.15
 45 rgas = 8.314e-3
{guard} 50 pco2 = 10^SI("CO2(g)")
 60 rate = {_num(10 ** ac['log_k'])} * {ex(ac['E_kj_mol'])} * ACT("H+")^{_num(ac['n'])}
 62 rate = rate + {_num(10 ** ne['log_k'])} * {ex(ne['E_kj_mol'])}
 64 rate = rate + {_num(10 ** ca['log_k'])} * {ex(ca['E_kj_mol'])} * pco2^{_num(ca['n'])}
 70 t = 1
 80 if (m0_ > 0) then t = M / m0_
 90 if (t <= 0) then t = 1
 98 fq = 1 - 10^sicc
 99 if (fq < 0) then fq = -((-fq)^{_num(q)}) else fq = fq^{_num(q)}
 100 rate = rate * PARM(1) * t^0.67 * fq
 110 moles = rate * TIME
 120 if (moles > M) then moles = M
 130 if (moles >= 0) then goto 200
 140 tmp = TOT("Ca")
 150 mc = TOT("C(4)")
 160 if (mc < tmp) then tmp = mc
 170 if (-moles > tmp) then moles = -tmp
 200 SAVE moles
 -end
"""


def column_geometry(req) -> dict:
    """Moles de solido por kg de agua de poro em cada celula e tempo por 'shift'."""
    bed = req.bed
    T = req.water.temperature_c
    rho_w = water_density_kg_l(T)
    pore_l = bed.volume_l * bed.porosity
    pore_l_cell = pore_l / req.cells
    kg_water_cell = pore_l_cell * rho_w
    flow_kg_s = req.flow_l_h * rho_w / 3600.0
    dt_s = kg_water_cell / flow_kg_s
    solids = {}
    for layer in bed.layers:
        m = get_material(layer.material)
        vol_l = bed.volume_l * (1 - bed.porosity) * layer.fraction
        mass_g = vol_l * m["density_g_cm3"] * 1000.0
        mol = mass_g / m["molar_mass_g_mol"]
        solids[layer.material] = {"material": m, "mol_total": mol, "mass_g": mass_g,
                                  "mol_per_cell_per_kgw": mol / req.cells / kg_water_cell,
                                  "mass_g_per_cell_per_kgw": mass_g / req.cells / kg_water_cell}
    return {"pore_volume_l": pore_l, "pore_l_cell": pore_l_cell, "kg_water_cell": kg_water_cell,
            "dt_s": dt_s, "shifts": max(1, math.ceil(req.hours * 3600.0 / dt_s)), "solids": solids,
            "residence_time_h": pore_l / req.flow_l_h}


def column_deck(req, conversions: list) -> tuple[str, dict]:
    g = column_geometry(req)
    w = req.water
    N = req.cells
    eq_names, kin_names, eq_lines, kin_blocks, rate_blocks = [], [], [], [], {}
    for mid, s in g["solids"].items():
        m = s["material"]
        if not m["reactive_default"]:
            continue
        phase = m["phreeqc_phase"]
        if req.kinetics.enabled:
            model = m["kinetics_model"]
            if model is None:
                raise ValueError(f"cinetica nao implementada para o material '{mid}'; "
                                 "use modo de equilibrio ou remova o material reativo")
            if mid == "calcite" and req.kinetics.calcite_model == "pk":
                model = "palandri_kharaka_2004"
            d_cm = req.kinetics.grain_diameter_mm / 10.0
            ssa_cm2_g = 6.0 / (m["density_g_cm3"] * d_cm) * req.kinetics.roughness
            area_cm2 = ssa_cm2_g * s["mass_g_per_cell_per_kgw"]
            formula = {"calcite": "CaCO3 1", "dolomite": "CaMg(CO3)2 1"}[mid]
            if model == "plummer_wigley_parkhurst_1978":
                rate_name, parm = "Calcite", area_cm2
                rate_blocks.setdefault("Calcite", PWP_RATE)
            else:
                variant = req.kinetics.dolomite_form if mid == "dolomite" else "default"
                rate_name = f"{phase}_PK{int(round(req.kinetics.affinity_exponent * 100))}"
                parm = area_cm2 / 1e4  # m2
                rate_blocks.setdefault(rate_name, pk_rate_block(rate_name, phase, m["kinetics_pk"]["variants"][variant],
                                                                m["kinetics_pk"]["precipitation_allowed"], req.kinetics.affinity_exponent))
            kin_names.append(rate_name)
            kin_blocks.append(f"{rate_name}\n -formula {formula}\n -m {_num(s['mol_per_cell_per_kgw'])}\n"
                              f" -m0 {_num(s['mol_per_cell_per_kgw'])}\n -parms {_num(parm)}")
            s["area_cm2_per_kgw"] = area_cm2
            s["ssa_cm2_g"] = ssa_cm2_g
            s["kinetic_model"] = model
        else:
            eq_names.append(phase)
            eq_lines.append(f" {phase} 0 {_num(s['mol_per_cell_per_kgw'])}")
    meta = {"geometry": g, "eq_phases": eq_names, "kin_phases": kin_names, "sims": {}}
    parts = [f"TITLE geowater column\n{solution_block('0', w, conversions)}\n"
             f"{selected_output(list(w.elements_mg_l), eq_names + kin_names, eq_names, kin_names)}\nEND"]
    if w.initial_log_pco2 is not None:
        parts.append(pre_equilibrate_block("0", w.initial_log_pco2))
    parts.append(f"COPY solution 0 1-{N}\nEND")
    body = []
    if req.co2.mode == "open":
        eq_lines.append(f" CO2(g) {_num(req.co2.log_pco2)} 10")
        eq_names.append("CO2(g)")
    if eq_lines:
        body.append(f"EQUILIBRIUM_PHASES 1-{N}\n" + "\n".join(eq_lines))
    if kin_blocks:
        body.extend(rate_blocks.values())
        body.append(f"KINETICS 1-{N}\n" + "\n".join(kin_blocks) +
                    f"\n -tol 1e-8\n -bad_step_max 100000\n -steps {_num(g['dt_s'])} in 1\n -runge_kutta 3")
    body.append(f"TRANSPORT\n -cells {N}\n -lengths {_num(1.0 / N)}\n -shifts {g['shifts']}\n"
                f" -time_step {_num(g['dt_s'])}\n -flow_direction forward\n -boundary_conditions flux flux\n"
                f" -diffusion_coefficient 0\n -dispersivities {_num(0.0)}\n -punch_cells 1-{N}\n -punch_frequency 1\n"
                " -print_cells 1\n -print_frequency 0")
    parts.append("\n".join(body) + "\nEND")
    return "\n".join(parts) + "\n", meta
