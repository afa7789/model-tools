"""Read-only access to data/vale.json."""

import json

from .stage import ROOT


def load():
    return json.loads((ROOT / "data/vale.json").read_text(encoding="utf-8"))


def footprints(vale):
    out = {}
    for prop in vale["props"]:
        x0, y0, x1, y1 = prop["rect"]
        out.setdefault(prop["sprite"], (x1 - x0, y1 - y0))
    return out


def collapse_size(vale):
    x0, y0, x1, y1 = vale["mutations"]["collapse"]
    return x1 - x0, y1 - y0


def middle(rect):
    return (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2
