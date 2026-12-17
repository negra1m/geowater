"""Adaptador isolado para IPhreeqc (via phreeqpython). Unico ponto que toca o motor."""
from __future__ import annotations
import phreeqpython

from .database import database_path

SENTINEL = -999.0  # PHREEQC usa -999.999 para SI de fase ausente


class PhreeqcError(RuntimeError):
    pass


def engine_version() -> dict:
    return {"phreeqpython": _pkg_version(),
            "iphreeqc_binary": "bundled with phreeqpython"}


def _pkg_version() -> str | None:
    try:
        from importlib.metadata import version
        return version("phreeqpython")
    except Exception:
        return None


def run_deck(deck: str, database_id: str) -> list[dict]:
    """Executa o deck e devolve as linhas de SELECTED_OUTPUT como dicts (colunas duplicadas sufixadas)."""
    # Carrega o banco por string: o caminho com acentos (ex.: "ACADÊMICO") quebra o load por arquivo no Windows.
    from phreeqpython.viphreeqc import VIPhreeqc
    ip = VIPhreeqc()
    err = ip.load_database_string(database_path(database_id).read_text(encoding="utf-8", errors="replace"))
    if err:
        raise PhreeqcError(f"falha ao carregar banco {database_id}")
    try:
        ip.run_string(deck)
    except Exception as exc:  # erro do PHREEQC -> sem resultados inventados
        raise PhreeqcError(str(exc)) from exc
    arr = ip.get_selected_output_array()
    if not arr or len(arr) < 2:
        raise PhreeqcError("PHREEQC nao produziu SELECTED_OUTPUT")
    header = arr[0]
    seen: dict[str, int] = {}
    names = []
    for h in header:
        n = seen.get(h, 0)
        seen[h] = n + 1
        names.append(h if n == 0 else f"{h}#{n}")
    return [dict(zip(names, row)) for row in arr[1:]]


def clean(x):
    if isinstance(x, (int, float)) and x <= SENTINEL:
        return None
    return x
