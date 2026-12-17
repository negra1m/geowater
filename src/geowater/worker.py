"""Worker isolado: le o request JSON do stdin, escreve o resultado JSON no stdout."""
import json
import sys


def main() -> int:
    from .engine import simulate_local
    from .geochemistry.phreeqc import PhreeqcError
    req = json.loads(sys.stdin.read())
    try:
        res = simulate_local(req)
    except (PhreeqcError, ValueError) as exc:
        print(json.dumps({"error": {"kind": "engine", "detail": str(exc)}}))
        return 2
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
