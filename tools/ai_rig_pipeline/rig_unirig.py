"""Stage 3: Automatic skeleton generation via UniRig with multi-seed fallback (s1, s2, s3).

Multi-seed generation is key to autonomous skeleton repair: if seed 1 fails skel_gate
(e.g. merged legs or missing shoulder symmetry), the repair loop switches to s2 or s3
without re-running TRELLIS.2.
"""

import argparse
import json
import os
import subprocess
import time


def _unirig_env(unirig_env_bin: str | None, stubs_dir: str | None) -> dict:
    env = os.environ.copy()
    if unirig_env_bin:
        env["PATH"] = f"{unirig_env_bin}:{env.get('PATH', '')}"
    if stubs_dir:
        prev = env.get("PYTHONPATH", "")
        env["PYTHONPATH"] = f"{stubs_dir}:{prev}" if prev else stubs_dir
    return env


def rig_one(glb: str, out_fbx: str, seed: int, unirig_dir: str, env: dict, timeout: int) -> bool:
    cmd = [
        "bash", "launch/inference/generate_skeleton.sh",
        "--input", glb, "--output", out_fbx, "--seed", str(seed),
    ]
    proc = subprocess.run(cmd, cwd=unirig_dir, env=env, capture_output=True, text=True, timeout=timeout)
    ok = proc.returncode == 0 and os.path.exists(out_fbx)
    if not ok:
        print(f"UNIRIG_FAIL {os.path.basename(out_fbx)} rc={proc.returncode} {proc.stderr[-250:]}", flush=True)
    return ok


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spec", required=True, help="JSON file with 'units' list")
    ap.add_argument("--meshes", required=True, help="Directory with <id>.glb files")
    ap.add_argument("--outdir", default=None, help="Output directory for <id>_skel_s<seed>.fbx (defaults to --meshes)")
    ap.add_argument("--seeds", default="1", help="Comma-separated UniRig seeds (e.g. 1 or 1,2,3)")
    ap.add_argument("--unirig-dir", default=os.environ.get("UNIRIG_DIR", "./unirig"))
    ap.add_argument("--unirig-bin", default=os.environ.get("UNIRIG_ENV_BIN"))
    ap.add_argument("--stubs-dir", default=os.environ.get("UNIRIG_STUBS_DIR"))
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()

    units = json.load(open(args.spec, encoding="utf-8"))["units"]
    mdir = os.path.abspath(args.meshes)
    odir = os.path.abspath(args.outdir or mdir)
    os.makedirs(odir, exist_ok=True)
    seeds = [int(s.strip()) for s in args.seeds.split(",") if s.strip()]
    env = _unirig_env(args.unirig_bin, args.stubs_dir)

    for u in units:
        glb = os.path.join(mdir, f"{u['id']}.glb")
        if not os.path.exists(glb):
            continue
        for seed in seeds:
            fbx = os.path.join(odir, f"{u['id']}_skel_s{seed}.fbx")
            if os.path.exists(fbx):
                continue
            t0 = time.time()
            if rig_one(glb, fbx, seed, os.path.abspath(args.unirig_dir), env, args.timeout):
                print(f"UNIRIG_DONE {u['id']} s{seed} {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
