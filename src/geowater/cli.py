"""CLI: python -m geowater simulate examples/calcite.json"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

from .engine import simulate


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="geowater", description="GeoWater: motor geoquimico")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("simulate", help="executa uma simulacao a partir de um JSON")
    s.add_argument("input")
    s.add_argument("-o", "--output", help="arquivo de saida (padrao: stdout)")
    s.add_argument("--timeout", type=int, default=120)
    s.add_argument("--no-isolation", action="store_true", help="executa no mesmo processo (debug)")
    sv = sub.add_parser("serve", help="sobe a API + Studio local")
    sv.add_argument("--host", default="127.0.0.1")
    sv.add_argument("--port", type=int, default=8000)
    args = ap.parse_args(argv)
    if args.cmd == "simulate":
        try:
            data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"erro lendo entrada: {exc}", file=sys.stderr)
            return 1
        res = simulate(data, timeout_s=args.timeout, isolated=not args.no_isolation)
        text = json.dumps(res, indent=2, ensure_ascii=False)
        if args.output:
            Path(args.output).write_text(text, encoding="utf-8")
        else:
            print(text)
        return 0 if res["status"].startswith("completed") else 1
    if args.cmd == "serve":
        import uvicorn
        uvicorn.run("geowater.api.app:app", host=args.host, port=args.port)
        return 0
    return 1
