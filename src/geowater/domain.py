"""Modelos de dominio e validacao de entrada (pydantic v2). Schemas discriminados por modo."""
from __future__ import annotations
import re
from typing import Annotated, Literal, Union
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from .units import ATOMIC_MASS

PHASE_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_().\-]{0,39}$")
ALLOWED_DATABASES = ("phreeqc.dat",)


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class CO2Condition(Strict):
    """Condicao explicita do CO2 durante a reacao (spec secao 05)."""
    mode: Literal["open", "closed"]
    log_pco2: float | None = Field(default=None, ge=-8, le=1)

    @model_validator(mode="after")
    def _open_needs_pco2(self):
        if self.mode == "open" and self.log_pco2 is None:
            raise ValueError("co2.mode='open' exige co2.log_pco2 (log10 da pressao parcial em atm)")
        if self.mode == "closed" and self.log_pco2 is not None:
            raise ValueError("co2.mode='closed' nao aceita log_pco2")
        return self


class WaterProfile(Strict):
    pH: float = Field(ge=0, le=14)
    temperature_c: float = Field(ge=0, le=100)
    elements_mg_l: dict[str, float] = Field(default_factory=dict)
    alkalinity_mg_l_as_caco3: float | None = Field(default=None, ge=0)
    initial_log_pco2: float | None = Field(default=None, ge=-8, le=1,
        description="Se definido, a agua inicial e pre-equilibrada com CO2(g) a esta pressao (o pH informado passa a ser apenas o chute inicial).")
    charge_balance: Literal["none", "pH"] = "none"
    origin: str | None = None
    uncertainty: dict[str, float] | None = None

    @field_validator("elements_mg_l")
    @classmethod
    def _elements(cls, v):
        for k, x in v.items():
            if k not in ATOMIC_MASS:
                raise ValueError(f"elemento nao suportado: {k}")
            if x < 0:
                raise ValueError(f"concentracao negativa: {k}")
        return v

    @model_validator(mode="after")
    def _carbon_defined(self):
        if self.alkalinity_mg_l_as_caco3 is None and self.initial_log_pco2 is None and "C" not in self.elements_mg_l:
            raise ValueError("sistema do carbono indefinido: informe alkalinity_mg_l_as_caco3, "
                             "initial_log_pco2 ou elements_mg_l.C (o motor nao estima carbono silenciosamente)")
        return self


class PhaseSpec(Strict):
    name: str
    moles: float = Field(gt=0)

    @field_validator("name")
    @classmethod
    def _name(cls, v):
        if not PHASE_NAME_RE.match(v):
            raise ValueError("nome de fase invalido")
        return v


class EquilibriumRequest(Strict):
    mode: Literal["equilibrium"] = "equilibrium"
    water: WaterProfile
    phases: list[PhaseSpec] = Field(min_length=1)
    co2: CO2Condition
    database_id: Literal["phreeqc.dat"] = "phreeqc.dat"
    outputs: list[str] = Field(default_factory=lambda: ["pH", "Ca", "Mg", "alkalinity", "SI_Calcite"])


class Layer(Strict):
    material: str
    fraction: float = Field(gt=0, le=1, description="fracao do volume de solidos")


class Bed(Strict):
    volume_l: float = Field(gt=0, le=5000)
    porosity: float = Field(gt=0, lt=1)
    layers: list[Layer] = Field(min_length=1)

    @model_validator(mode="after")
    def _sum(self):
        s = sum(l.fraction for l in self.layers)
        if abs(s - 1.0) > 1e-6:
            raise ValueError(f"fracoes das camadas somam {s}, devem somar 1")
        return self


class KineticsOptions(Strict):
    enabled: bool = False
    grain_diameter_mm: float | None = Field(default=None, gt=0)
    roughness: float = Field(default=1.0, ge=0.01, le=1000.0,
        description="Fator multiplicador da area geometrica: area real (BET)/geometrica x eficiencia de contato. >1 se a area real for maior; <1 se canais preferenciais/incrustacao reduzirem o contato. Premissa a calibrar.")
    calcite_model: Literal["pwp", "pk"] = "pwp"
    affinity_exponent: float = Field(default=1.0, ge=1.0, le=6.0,
        description="Expoente q do termo (1-Omega)^q nos modelos Palandri-Kharaka. Fonte usa q=1 (padrao); q>1 representa inibicao perto do equilibrio (ex.: q~3.9 para calcita em agua do mar, Subhas et al. 2015). Premissa a calibrar.")
    dolomite_form: Literal["sedimentary", "ordered"] = "sedimentary"

    @model_validator(mode="after")
    def _need_d(self):
        if self.enabled and self.grain_diameter_mm is None:
            raise ValueError("cinetica exige grain_diameter_mm")
        return self


class ColumnRequest(Strict):
    mode: Literal["column"] = "column"
    water: WaterProfile
    bed: Bed
    flow_l_h: float = Field(gt=0, le=10000)
    hours: float = Field(gt=0, le=720)
    cells: int = Field(default=10, ge=2, le=100)
    co2: CO2Condition = CO2Condition(mode="closed")
    kinetics: KineticsOptions = KineticsOptions()
    database_id: Literal["phreeqc.dat"] = "phreeqc.dat"
    outputs: list[str] = Field(default_factory=lambda: ["pH", "Ca", "Mg", "alkalinity", "SI_Calcite"])


SimulationRequest = Annotated[Union[EquilibriumRequest, ColumnRequest], Field(discriminator="mode")]


def parse_request(data: dict):
    from pydantic import TypeAdapter
    return TypeAdapter(SimulationRequest).validate_python(data)
