"""Deterministic 2D + 3D biomechanical animation gate for bipedal clips.

Usage:
  python tools/ai_rig_pipeline/anim_gate.py <outdir> <name> [--clip walk|run|idle|attack|die] [--anim-3d path]

Exits 0 on PASS, 1 on FAIL.
"""

import argparse
import glob
import json
import os
import sys

import numpy as np
from PIL import Image

MAX_GROUND_DRIFT_3D = 0.03
MIN_MOTION_RATIO = 0.015


def load_frames(outdir: str, name: str):
    paths = sorted(glob.glob(os.path.join(outdir, f"{name}_f[0-9][0-9].png")))
    return paths, [np.array(Image.open(p).convert("RGBA")) for p in paths]


def measure_boxes(frames: list[np.ndarray]) -> list[dict | None]:
    boxes = []
    for arr in frames:
        ys, xs = np.where(arr[:, :, 3] > 128)
        if len(xs) == 0:
            boxes.append(None)
            continue
        boxes.append({
            "w": int(xs.max() - xs.min() + 1),
            "h": int(ys.max() - ys.min() + 1),
            "y1": int(ys.max()),
            "area": int(len(xs)),
        })
    return boxes


def max_motion_ratio(frames: list[np.ndarray], boxes: list[dict]) -> float:
    if len(frames) < 2:
        return 0.0
    ref_area = max(b["area"] for b in boxes)
    best = 0.0
    for i in range(len(frames)):
        for j in range(i + 1, len(frames)):
            diff = np.abs(frames[i].astype(np.int16) - frames[j].astype(np.int16)).max(axis=2)
            best = max(best, int((diff > 20).sum()) / max(ref_area, 1))
    return best


def check_2d_stride(boxes: list[dict], has_3d: bool, clip: str) -> list[str]:
    fails = []
    ws = [b["w"] for b in boxes]
    hs = [b["h"] for b in boxes]
    bots = [b["y1"] for b in boxes]
    h_max = max(hs)
    max_w = 1.75 if has_3d else 1.40
    min_h = 0.82 if has_3d else 0.86
    max_g = (0.20 if clip == "run" else 0.17) if has_3d else 0.14
    if max(ws) / max(min(ws), 1) > max_w:
        fails.append(f"2D squat/splay: width ratio > {max_w:.2f}")
    if min(hs) / max(h_max, 1) < min_h:
        fails.append(f"2D height collapse: min/max < {min_h:.2f}")
    if (max(bots) - min(bots)) / max(h_max, 1) > max_g:
        fails.append(f"2D ground drift > {max_g:.2f}H")
    return fails


def _extract_3d_signals(frames: list[dict]) -> dict:
    return {
        "ankle_ry": np.array([f["LEG_R"][1]["tail"][1] for f in frames]),
        "ankle_ly": np.array([f["LEG_L"][1]["tail"][1] for f in frames]),
        "knee_dx": np.array([abs(f["LEG_R"][0]["tail"][0] - f["LEG_L"][0]["tail"][0]) for f in frames]),
        "hip_dx": float(np.mean([abs(f["LEG_R"][0]["head"][0] - f["LEG_L"][0]["head"][0]) for f in frames])),
        "pelvis_z": np.array([f["PELVIS"]["head"][2] for f in frames]),
        "hand_gap": float(np.min([f["ARM_R"][1]["tail"][0] - f["ARM_L"][1]["tail"][0] for f in frames])),
        "low_foot_z": np.array([min(f["LEG_R"][-1]["tail"][2], f["LEG_L"][-1]["tail"][2]) for f in frames]),
        "high_foot_z": np.array([max(f["LEG_R"][-1]["tail"][2], f["LEG_L"][-1]["tail"][2]) for f in frames]),
    }


def _check_stride_3d(sig: dict, game_h: float, floor_z: float, clip: str, frames: list[dict]) -> list[str]:
    fails = []
    sr = float(sig["ankle_ry"].max() - sig["ankle_ry"].min())
    sl = float(sig["ankle_ly"].max() - sig["ankle_ly"].min())
    corr = float(np.corrcoef(sig["ankle_ry"], sig["ankle_ly"])[0, 1]) if sr > 1e-4 and sl > 1e-4 else 0.0
    if sr < 0.08 * game_h or sl < 0.08 * game_h:
        fails.append(f"3D tiny stride: R={sr:.3f}m L={sl:.3f}m")
    if corr > -0.65:
        fails.append(f"3D legs not alternating: corr={corr:.2f}")
    if abs(sr - sl) > 0.05 * game_h:
        fails.append(f"3D uneven stride: R={sr:.3f}m vs L={sl:.3f}m")
    if float(sig["knee_dx"].max()) / max(sig["hip_dx"], 1e-4) > 1.35:
        fails.append("3D knee frog-splay > 1.35x hip width")
    if float(sig["pelvis_z"].max() - sig["pelvis_z"].min()) / game_h > 0.08:
        fails.append("3D pelvis bob > 0.08H")
    if float(floor_z - sig["low_foot_z"].min()) / game_h > MAX_GROUND_DRIFT_3D:
        fails.append("3D foot sinks below floor")
    if clip == "run":
        leg_h = max(float(frames[0]["LEG_R"][0]["head"][2] - floor_z), 0.25)
        if float(sig["high_foot_z"].max() - floor_z) < max(0.025, min(0.050, leg_h * 0.06)):
            fails.append("3D run lacks swing foot lift")
    return fails


def check_3d_biomechanics(path: str | None, clip: str) -> tuple[list[str], dict]:
    if not path or not os.path.exists(path):
        return [], {}
    d = json.load(open(path, encoding="utf-8"))
    game_h, floor_z, frames = float(d["game_h"]), float(d["floor_z"]), d["frames"]
    sig = _extract_3d_signals(frames)
    fails = _check_stride_3d(sig, game_h, floor_z, clip, frames) if clip in ("walk", "run") else []
    if clip in ("walk", "run", "idle") and sig["hand_gap"] < sig["hip_dx"] * 1.15:
        fails.append(f"3D hands clumping near centerline: {sig['hand_gap']:.3f}m")
    if clip == "die" and frames[-1]["HEAD"]["tail"][2] > floor_z + 0.50 * game_h:
        fails.append("3D die does not reach ground")
    info = {
        "hip_width_m": round(sig["hip_dx"], 3),
        "min_hand_gap_m": round(sig["hand_gap"], 3),
        "planted_foot_z_span_m": round(float(sig["low_foot_z"].max() - sig["low_foot_z"].min()), 4),
    }
    return fails, info


def run_gate(outdir: str, name: str, clip: str = "walk", anim_3d: str | None = None):
    _, frames = load_frames(outdir, name)
    if len(frames) < 2:
        return False, [f"need >=2 frames matching {outdir}/{name}_fNN.png"], {}
    boxes = measure_boxes(frames)
    if any(b is None for b in boxes):
        return False, ["empty transparent frames detected"], {}
    fails = []
    motion = max_motion_ratio(frames, boxes)
    if clip != "idle" and motion < MIN_MOTION_RATIO:
        fails.append(f"frozen animation: diff={motion:.4f}")
    a3d = anim_3d or os.path.join(outdir, "anim_3d.json")
    has_3d = bool(a3d and os.path.exists(a3d))
    if clip in ("walk", "run"):
        fails.extend(check_2d_stride(boxes, has_3d, clip))
    f3d, info3d = check_3d_biomechanics(a3d, clip)
    fails.extend(f3d)
    return len(fails) == 0, fails, {"clip": clip, "frames": len(frames), "motion_ratio": round(motion, 4), **info3d}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("outdir")
    ap.add_argument("name")
    ap.add_argument("--clip", default="walk", choices=("walk", "run", "idle", "attack", "die"))
    ap.add_argument("--anim-3d", default=None)
    ap.add_argument("--json-out", default=None)
    args = ap.parse_args()

    ok, fails, metrics = run_gate(args.outdir, args.name, args.clip, args.anim_3d)
    result = {"status": "PASS" if ok else "FAIL", "fails": fails, "metrics": metrics}
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as fh:
            json.dump(result, fh, indent=2)
    print("ANIM_GATE", result["status"])
    for f in fails:
        print("  -", f)
    print("METRICS", json.dumps(metrics))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
