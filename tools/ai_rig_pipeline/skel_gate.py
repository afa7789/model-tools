"""Deterministic skeleton-to-mesh containment gate + front/side visual diagnostic PNG.

Usage:
  python tools/ai_rig_pipeline/skel_gate.py <gate.json> <out.png>

Input `gate.json` schema:
  {"game_h": 1.8, "mesh": [[x,y,z], ...], "bones": [{"name": "...", "head": [x,y,z], "tail": [x,y,z]}]}

Exits 0 on PASS, 1 on FAIL.
"""

import json
import sys

import numpy as np
from PIL import Image, ImageDraw

TOL_HEAD = 0.05
HOOD_BAND = 0.15
TOL_FLOOR = -0.03
TOL_FEET = 0.05
TOL_SLICE = 0.035
SLAB = 0.03
SIZE = 800


def _outside_joints(joints: np.ndarray, mesh: np.ndarray, tol: float, slab: float) -> list[int]:
    outside = []
    for i, p in enumerate(joints):
        near = mesh[np.abs(mesh[:, 2] - p[2]) <= slab]
        if len(near) == 0:
            outside.append(i)
            continue
        out_x = p[0] < near[:, 0].min() - tol or p[0] > near[:, 0].max() + tol
        out_y = p[1] < near[:, 1].min() - tol or p[1] > near[:, 1].max() + tol
        if out_x or out_y:
            outside.append(i)
    return outside


def evaluate_skeleton(data: dict) -> tuple[list[str], np.ndarray, np.ndarray]:
    game_h = float(data["game_h"])
    mesh = np.asarray(data["mesh"], dtype=np.float32)
    bones = data["bones"]
    joints = np.vstack([np.array([b["head"] for b in bones]), np.array([b["tail"] for b in bones])])
    lo, hi = mesh.min(axis=0), mesh.max(axis=0)
    fails = []

    top_j = float(joints[:, 2].max())
    if top_j > hi[2] + TOL_HEAD * game_h or top_j < hi[2] - HOOD_BAND * game_h:
        fails.append(f"head joint {top_j:.3f} outside [{hi[2] - HOOD_BAND * game_h:.3f}, {hi[2] + TOL_HEAD * game_h:.3f}]")
    low_j = float(joints[:, 2].min())
    if low_j < lo[2] + TOL_FLOOR * game_h:
        fails.append(f"foot joint {low_j:.3f} below floor {lo[2]:.3f}")
    if abs(low_j - lo[2]) > TOL_FEET * game_h:
        fails.append(f"lowest joint {low_j:.3f} off floor {lo[2]:.3f}")

    outside = _outside_joints(joints, mesh, TOL_SLICE * game_h, SLAB * game_h)
    if outside:
        fails.append(f"{len(outside)} joint(s) outside mesh slice envelope")
    return fails, mesh, lo


def _draw_panel(mesh: np.ndarray, bones: list[dict], lo: np.ndarray, hi: np.ndarray,
                axis_h: int, label: str, status: str) -> Image.Image:
    scale = (SIZE * 0.8) / max(float(hi[2] - lo[2]), 1e-6)
    cx, base_z = SIZE / 2.0, SIZE * 0.9

    def to_px(x, z):
        return (cx + x * scale, base_z - (z - lo[2]) * scale)

    im = Image.new("RGB", (SIZE, SIZE), (30, 30, 30))
    d = ImageDraw.Draw(im)
    d.line([(0, base_z), (SIZE, base_z)], fill=(200, 60, 60), width=2)
    for p in mesh[:: max(1, len(mesh) // 3000)]:
        d.point(to_px(float(p[axis_h]), float(p[2])), fill=(120, 120, 120))
    for b in bones:
        h = to_px(b["head"][axis_h], b["head"][2])
        t = to_px(b["tail"][axis_h], b["tail"][2])
        d.line([h, t], fill=(0, 255, 0), width=4)
        d.ellipse([h[0] - 5, h[1] - 5, h[0] + 5, h[1] + 5], fill=(0, 255, 0))
    d.text((10, 10), f"{label}  GATE {status}", fill=(255, 255, 255))
    return im


def render_diagnostic(data: dict, status: str, out_png: str) -> None:
    mesh = np.asarray(data["mesh"], dtype=np.float32)
    lo, hi = mesh.min(axis=0), mesh.max(axis=0)
    p0 = _draw_panel(mesh, data["bones"], lo, hi, 0, "front X-Z", status)
    p1 = _draw_panel(mesh, data["bones"], lo, hi, 1, "side Y-Z", status)
    out = Image.new("RGB", (SIZE * 2, SIZE), (0, 0, 0))
    out.paste(p0, (0, 0))
    out.paste(p1, (SIZE, 0))
    out.save(out_png)


def main() -> None:
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    out_png = sys.argv[2]
    fails, _, _ = evaluate_skeleton(data)
    status = "PASS" if not fails else "FAIL"
    print("GATE", status)
    for msg in fails:
        print("  -", msg)
    render_diagnostic(data, status, out_png)
    print("PNG", out_png)
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
