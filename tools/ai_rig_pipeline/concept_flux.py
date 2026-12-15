"""Stage 1: Batch concept-art generation on solid white (#FFFFFF) background via FLUX.3 Klein.

Reads a JSON spec:
  {"units": [{"id": "hero", "game_h": 1.8, "seed": 42, "prompt": "..."}]}

Env vars (or CLI flags):
  FLUX3_DIR      path to flux3 checkout (default: ./flux3)
  FLUX3_WEIGHTS  path to distilled model.safetensors
"""

import argparse
import json
import os
import sys
import time

from PIL import Image, ImageDraw


def build_contact_sheet(units: list[dict], outdir: str, out_path: str) -> None:
    cols = 4
    rows = (len(units) + cols - 1) // cols
    tw = 260
    sheet = Image.new("RGB", (cols * tw, max(1, rows) * (tw + 26)), (28, 30, 36))
    draw = ImageDraw.Draw(sheet)
    for idx, u in enumerate(units):
        p = os.path.join(outdir, f"{u['id']}.png")
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGB").resize((tw, tw), Image.LANCZOS)
        r, c = divmod(idx, cols)
        sheet.paste(im, (c * tw, r * (tw + 26) + 26))
        draw.text((c * tw + 6, r * (tw + 26) + 6), f"{u['id']} ({u.get('game_h', 1.8)}m)", fill=(255, 224, 128))
    sheet.save(out_path)


def generate_batch(units: list[dict], outdir: str, flux_dir: str, weights: str, size: int) -> None:
    os.makedirs(outdir, exist_ok=True)
    todo = [u for u in units if not os.path.exists(os.path.join(outdir, f"{u['id']}.png"))]
    if not todo:
        return
    os.chdir(flux_dir)
    sys.path.insert(0, os.path.join(flux_dir, "src"))
    from flux3.generate import Models, generate

    models = Models({"distilled": weights}, None, 0.35, offload=True)
    for u in todo:
        t0 = time.time()
        img, _ = generate(
            models, "distilled", u["prompt"],
            images=[], seed=int(u.get("seed", 42)), pup=False, width=size, height=size,
        )
        out_png = os.path.join(outdir, f"{u['id']}.png")
        img.save(out_png)
        print(f"FLUX_DONE {u['id']} {time.time() - t0:.1f}s", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spec", required=True, help="JSON file with 'units' list")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--flux-dir", default=os.environ.get("FLUX3_DIR", "./flux3"))
    ap.add_argument("--weights", default=os.environ.get("FLUX3_WEIGHTS", "weights/flux-3-image-klein/model.safetensors"))
    ap.add_argument("--size", type=int, default=832)
    args = ap.parse_args()

    units = json.load(open(args.spec, encoding="utf-8"))["units"]
    weights = args.weights if os.path.isabs(args.weights) else os.path.join(args.flux_dir, args.weights)
    generate_batch(units, os.path.abspath(args.outdir), os.path.abspath(args.flux_dir), weights, args.size)
    cs = os.path.join(os.path.abspath(args.outdir), "CONCEPTS_SHEET.png")
    build_contact_sheet(units, os.path.abspath(args.outdir), cs)
    print(f"CONCEPT_SHEET_OK {cs}", flush=True)


if __name__ == "__main__":
    main()
