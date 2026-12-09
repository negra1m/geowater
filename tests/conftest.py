import json
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def calcite_request():
    return json.loads((ROOT / "examples" / "calcite.json").read_text(encoding="utf-8"))
