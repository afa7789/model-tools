"""Stage 2: Batch Image-to-3D reconstruction via TRELLIS.2 -> textured GLB.

Loads TRELLIS.2 ONCE for the whole batch and clears CUDA cache between units to avoid CuMesh OOM.
For Turing GPUs (e.g. TITAN RTX / RTX 20xx), sets ATTN_BACKEND=xformers automatically.
"""

import argparse
import gc
import json
import os
import sys
import time


def _configure_env(trellis_dir: str, attn_backend: str) -> None:
    os.environ.setdefault("OPENCV_IO_ENABLE_OPENEXR", "1")
    os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
    os.environ.setdefault("ATTN_BACKEND", attn_backend)
    os.environ.setdefault("SPARSE_ATTN_BACKEND", attn_backend)
    os.chdir(trellis_dir)
    if trellis_dir not in sys.path:
        sys.path.insert(0, trellis_dir)


def _convert_one(pipe, o_voxel, src_png: str, out_glb: str, decimation: int, tex_size: int) -> None:
    from PIL import Image

    img = Image.open(src_png).convert("RGBA")
    mesh = pipe.run(img)[0]
    mesh.simplify(16777216)
    glb = o_voxel.postprocess.to_glb(
        vertices=mesh.vertices, faces=mesh.faces, attr_volume=mesh.attrs,
        coords=mesh.coords, attr_layout=mesh.layout, voxel_size=mesh.voxel_size,
        aabb=[[-0.5, -0.5, -0.5], [0.5, 0.5, 0.5]],
        decimation_target=decimation, texture_size=tex_size, remesh=True, verbose=False,
    )
    glb.export(out_glb, extension_webp=True)


def run_batch(units: list[dict], concept_dir: str, outdir: str, args) -> None:
    import torch
    import o_voxel
    from trellis2.pipelines import Trellis2ImageTo3DPipeline

    os.makedirs(outdir, exist_ok=True)
    todo = [u for u in units if not os.path.exists(os.path.join(outdir, f"{u['id']}.glb"))]
    if not todo:
        return
    pipe = Trellis2ImageTo3DPipeline.from_pretrained(args.model)
    pipe.cuda()
    for u in todo:
        src = os.path.join(concept_dir, f"{u['id']}.png")
        out = os.path.join(outdir, f"{u['id']}.glb")
        if not os.path.exists(src):
            print(f"GLB_SKIP missing concept {src}", flush=True)
            continue
        t0 = time.time()
        try:
            _convert_one(pipe, o_voxel, src, out, args.decimation, args.tex_size)
            print(f"GLB_DONE {u['id']} {time.time() - t0:.1f}s", flush=True)
        except Exception as exc:
            print(f"GLB_FAIL {u['id']} {str(exc)[:200]}", flush=True)
        finally:
            gc.collect()
            torch.cuda.empty_cache()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spec", required=True, help="JSON file with 'units' list")
    ap.add_argument("--concepts", required=True, help="Directory containing <id>.png concepts")
    ap.add_argument("--outdir", required=True, help="Directory to write <id>.glb meshes")
    ap.add_argument("--trellis-dir", default=os.environ.get("TRELLIS2_DIR", "./TRELLIS.2"))
    ap.add_argument("--model", default="microsoft/TRELLIS.2-4B")
    ap.add_argument("--decimation", type=int, default=60000)
    ap.add_argument("--tex-size", type=int, default=1024)
    ap.add_argument("--attn", default="xformers")
    args = ap.parse_args()

    units = json.load(open(args.spec, encoding="utf-8"))["units"]
    cdir, odir = os.path.abspath(args.concepts), os.path.abspath(args.outdir)
    _configure_env(os.path.abspath(args.trellis_dir), args.attn)
    run_batch(units, cdir, odir, args)


if __name__ == "__main__":
    main()
