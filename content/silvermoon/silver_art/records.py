"""Manifest fragments: one per group, merged into assets/sprites/manifest.json."""

import json

from . import projection as pj
from .stage import OUTPUT, RUNS

PROFILE = {"version": 1, "ppu": pj.PPU, "yaw": 45, "pitch": 55}


def clip(name, row=0, dirs=1, frames=1, fps=1):
    return {"name": name, "row": row, "dirs": dirs, "frames": frames, "fps": fps}


def sprite(name, file, cell, anchor, clips, density=1, crops=None):
    out = {"id": name, "file": file, "cell": list(cell), "anchor": list(anchor), "clips": clips}
    if crops:
        out["crops"] = crops
    return {**out, "density": density} if density != 1 else out


def save(group, data):
    RUNS.mkdir(parents=True, exist_ok=True)
    (RUNS / f"meta-{group}.json").write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")


def load(group):
    path = RUNS / f"meta-{group}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def merge():
    sprites = []
    for group in ("world", "creatures"):
        sprites += (load(group) or {}).get("sprites", [])
    manifest = {
        "profile": PROFILE,
        "ground": (load("ground") or {}).get("ground"),
        "sprites": sorted(sprites, key=lambda s: s["id"]),
    }
    lines = json.dumps(manifest, separators=(",", ":")).replace('{"id"', '\n{"id"').replace('"ground":', '\n"ground":')
    (OUTPUT / "manifest.json").write_text(lines + "\n", encoding="utf-8")
