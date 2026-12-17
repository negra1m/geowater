"""E3: razao calcita/dolomita com cinetica (H03: efeito das misturas). Em equilibrio a razao seria irrelevante."""
from __future__ import annotations
import itertools
from common import pmap, save
from design import evaluate

if __name__ == "__main__":
    grid = []
    for co2, charge in (("closed", -2.0), ("open", -2.0)):
        for s in (1.0, 0.75, 0.5, 0.25, 0.0):
            for res in (1.0, 4.0, 16.0):
                for form in ("sedimentary", "ordered"):
                    grid.append(({"reactive": 0.6, "calcite_share": s, "d_mm": 1.0, "res_h": res, "charge": charge, "co2": co2},
                                 {"rough": 3.0, "dolomite_form": form}))
    out = pmap(evaluate, grid)
    save("e3_ratio", out)
    print(len(out), sum("error" in o for o in out), "errors")
    for o in out:
        if "error" in o:
            print(o["error"][:200]); break
