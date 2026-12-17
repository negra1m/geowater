"""Registro de materiais rastreável (datasets/minerals)."""
from __future__ import annotations
import json
from functools import lru_cache
from pathlib import Path


def repo_root() -> Path:
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / "datasets").is_dir():
            return p
    raise FileNotFoundError("diretório datasets/ não encontrado")


@lru_cache(maxsize=1)
def load_materials() -> dict[str, dict]:
    path = repo_root() / "datasets" / "minerals" / "minerals.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    return {m["id"]: m for m in data["materials"]}


def get_material(material_id: str) -> dict:
    mats = load_materials()
    if material_id not in mats:
        raise KeyError(f"material desconhecido: {material_id}")
    return mats[material_id]
