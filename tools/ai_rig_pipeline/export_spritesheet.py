"""Game-agnostic 8-direction orthographic multi-pass sprite sheet exporter (albedo + normal + height).

Outputs:
  <outdir>/<unit>.png           albedo atlas
  <outdir>/<unit>.normal.png    camera-space normal map (for real-time 2D dynamic lighting)
  <outdir>/<unit>.height.png    world-Z height map (for height-marched shadows)
  <outdir>/<unit>_manifest.json grid/crop/clip metadata

Game-specific visual styles (toon, pixel shaders, custom palettes) stay in the game repo;
this script provides the clean general-purpose orthographic bake + optional shelf packing
and optional Dota 2 vertical value/highlight grade.
"""

import argparse
import json
import os
import statistics
import subprocess
import tempfile

import numpy as np
from PIL import Image

from shelf_pack import apply_dota_value_grade, pack, repack

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_RETARGET = os.path.join(HERE, "retarget_unirig.py")
YAWS = (315, 0, 45, 90, 135, 180, 225, 270)
CLIP_FRAMES = {"idle": 8, "walk": 8, "run": 8, "attack": 6, "die": 6}
CLIP_FPS = {"idle": 6, "walk": 12, "run": 16, "attack": 14, "die": 8}


def _render_dir(args, clip: str, yaw: int, workdir: str) -> str:
    env = os.environ.copy()
    env["BAKE_PASSES"] = "1"
    for k, v in (("ARCHETYPE_MODE", args.archetype), ("ORTHO_WORLD_SCALE", args.ortho_scale),
                 ("GAME_H_OVERRIDE", args.game_h), ("FUR_PRESET", args.fur_preset)):
        if v is not None:
            env[k] = str(v)
    script = args.quad_script if args.quadruped else args.walk_script
    tail = [str(args.game_h or 1.1), clip] if args.quadruped else ["-", clip]
    cmd = [
        args.blender, "-b", "--python-exit-code", "1", "-P", script, "--",
        args.mesh, args.skel, workdir, args.unit, str(CLIP_FRAMES[clip]), str(args.px), str(yaw), *tail,
    ]
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=900)
    if proc.returncode != 0:
        raise RuntimeError(f"blender failed ({clip} yaw={yaw}): {proc.stdout[-300:]}{proc.stderr[-300:]}")
    return workdir


def _load_rgba(path: str, px: int) -> np.ndarray:
    im = Image.open(path).convert("RGBA")
    if im.size != (px, px):
        raise RuntimeError(f"{path}: size {im.size}, expected {(px, px)}")
    return np.asarray(im, dtype=np.float32) / 255.0


def _save_rgba(arr: np.ndarray, path: str) -> None:
    u8 = np.clip(np.round(arr * 255.0), 0, 255).astype(np.uint8)
    Image.fromarray(u8, mode="RGBA").save(path)


def _collect_grids(args, clips: list[str], workdir: str):
    cols = max(CLIP_FRAMES[c] for c in clips)
    rows = 8 * len(clips)
    px = args.px
    alb_g = np.zeros((rows * px, cols * px, 4), dtype=np.float32)
    nrm_g = np.zeros_like(alb_g)
    hgt_g = np.zeros_like(alb_g)
    bottoms = []

    for ci, clip in enumerate(clips):
        n = CLIP_FRAMES[clip]
        for di, yaw in enumerate(YAWS):
            wd = _render_dir(args, clip, yaw, os.path.join(workdir, f"{clip}_{yaw}"))
            y0 = (ci * 8 + di) * px
            for f in range(n):
                x0 = f * px
                alb = _load_rgba(os.path.join(wd, f"{args.unit}_f{f:02d}.png"), px)
                nrm = _load_rgba(os.path.join(wd, f"{args.unit}_normal_f{f:02d}.png"), px)
                hgt = _load_rgba(os.path.join(wd, f"{args.unit}_height_f{f:02d}.png"), px)
                nrm[..., 3] = alb[..., 3]
                hgt[..., 3] = alb[..., 3]
                if args.dota_grade:
                    alb = apply_dota_value_grade(alb, nrm, hgt)
                alb_g[y0:y0 + px, x0:x0 + px] = alb
                nrm_g[y0:y0 + px, x0:x0 + px] = nrm
                hgt_g[y0:y0 + px, x0:x0 + px] = hgt
                ys = np.nonzero((alb[..., 3] > 0.5).any(axis=1))[0]
                if len(ys):
                    bottoms.append(int(ys[-1]) + 1)
    ground_y = int(statistics.median(bottoms)) if bottoms else px - 1
    return alb_g, nrm_g, hgt_g, ground_y


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesh", required=True)
    ap.add_argument("--skel", required=True)
    ap.add_argument("--unit", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--walk-script", default=DEFAULT_RETARGET, help="Blender biped animation script")
    ap.add_argument("--quad-script", default=None, help="Blender quadruped animation script")
    ap.add_argument("--blender", default=os.environ.get("BLENDER_BIN", "blender"))
    ap.add_argument("--clips", default="idle,walk,run,attack,die")
    ap.add_argument("--px", type=int, default=164)
    ap.add_argument("--quadruped", action="store_true")
    ap.add_argument("--game-h", default=None)
    ap.add_argument("--archetype", default=None)
    ap.add_argument("--fur-preset", default=None)
    ap.add_argument("--ortho-scale", default=None)
    ap.add_argument("--shelf-pack", action="store_true", help="Tight alpha-crop pack atlas (recommended)")
    ap.add_argument("--dota-grade", action="store_true", help="Apply Valve Dota 2 vertical value/highlight grade")
    args = ap.parse_args()

    clips = [c.strip() for c in args.clips.split(",") if c.strip()]
    os.makedirs(args.outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as wd:
        alb_g, nrm_g, hgt_g, ground_y = _collect_grids(args, clips, wd)

    crops = None
    if args.shelf_pack:
        alb_g, crops = pack(alb_g, (args.px, args.px))
        nrm_g = repack(nrm_g, (args.px, args.px), crops)
        hgt_g = repack(hgt_g, (args.px, args.px), crops)

    _save_rgba(alb_g, os.path.join(args.outdir, f"{args.unit}.png"))
    _save_rgba(nrm_g, os.path.join(args.outdir, f"{args.unit}.normal.png"))
    _save_rgba(hgt_g, os.path.join(args.outdir, f"{args.unit}.height.png"))
    manifest = {
        "id": args.unit,
        "file": f"{args.unit}.png",
        "cell": [args.px, args.px],
        "anchor": [args.px // 2, ground_y],
        "density": 1,
        "height": True,
        "crops": crops,
        "clips": [{"name": c, "row": i * 8, "dirs": 8, "frames": CLIP_FRAMES[c], "fps": CLIP_FPS[c]} for i, c in enumerate(clips)],
    }
    with open(os.path.join(args.outdir, f"{args.unit}_manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
    print(f"EXPORT_OK {args.unit} {alb_g.shape[1]}x{alb_g.shape[0]} packed={args.shelf_pack}", flush=True)


if __name__ == "__main__":
    main()
