"""Banco termodinamico fixado: caminho e hash SHA-256 (rastreabilidade)."""
from __future__ import annotations
import hashlib
from pathlib import Path
import phreeqpython

from ..domain import ALLOWED_DATABASES


def database_path(database_id: str) -> Path:
    if database_id not in ALLOWED_DATABASES:
        raise ValueError(f"banco nao permitido: {database_id}")
    p = Path(phreeqpython.__file__).parent / "database" / database_id
    if not p.is_file():
        raise FileNotFoundError(p)
    return p


def database_hash(database_id: str) -> str:
    return hashlib.sha256(database_path(database_id).read_bytes()).hexdigest()
