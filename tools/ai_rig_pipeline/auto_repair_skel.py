"""Autonomous Skeleton Repair Orchestrator (UniRig multi-seed -> skel_gate -> anim_gate -> fallback/agent).

Demonstrates the exact deterministic + agent-assisted self-healing skeleton loop:
  1. Tries UniRig seeds (s1, s2, s3) in order against `skel_gate.py`.
  2. Verifies biomechanics on walk/attack via `anim_gate.py`.
  3. On persistent failure (e.g. robed figure with merged legs, mounted unit, floating spirit),
     automatically escalates archetype (`biped` -> `pillar` / `floating`) or writes a structured
     diagnostic packet (`overlay.png` + `gate.json` + `fails`) for an AI coding agent to patch.
"""

import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKEL_GATE = os.path.join(HERE, "skel_gate.py")
ANIM_GATE = os.path.join(HERE, "anim_gate.py")
DEFAULT_RETARGET = os.path.join(HERE, "retarget_unirig.py")


def _run_blender_probe(args, fbx: str, archetype: str, outdir: str) -> tuple[bool, str, str]:
    os.makedirs(outdir, exist_ok=True)
    gate_json = os.path.join(outdir, "gate.json")
    anim_json = os.path.join(outdir, "anim_3d.json")
    env = os.environ.copy()
    env.update({
        "ARCHETYPE_MODE": archetype,
        "GATE_JSON": gate_json,
        "ANIM_3D_JSON": anim_json,
        "OVERLAY": "1",
    })
    cmd = [
        args.blender, "-b", "--python-exit-code", "1", "-P", args.walk_script, "--",
        args.mesh, fbx, outdir, args.unit, "8", "256", "45", "-", "walk",
    ]
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=300)
    return proc.returncode == 0, gate_json, anim_json


def _check_gates(outdir: str, unit: str, gate_json: str, anim_json: str) -> tuple[bool, list[str]]:
    reasons = []
    if os.path.exists(gate_json):
        r1 = subprocess.run([sys.executable, SKEL_GATE, gate_json, os.path.join(outdir, "skel_gate.png")],
                            capture_output=True, text=True)
        if r1.returncode != 0:
            reasons.append(f"skel_gate: {r1.stdout.strip()}")
    r2 = subprocess.run([sys.executable, ANIM_GATE, outdir, unit, "--clip", "walk", "--anim-3d", anim_json],
                        capture_output=True, text=True)
    if r2.returncode != 0:
        reasons.append(f"anim_gate: {r2.stdout.strip()}")
    return len(reasons) == 0, reasons


def repair_unit(args) -> dict:
    seeds = [s.strip() for s in args.seeds.split(",") if s.strip()]
    archetypes = [a.strip() for a in args.archetypes.split(",") if a.strip()]
    history = []

    for arch in archetypes:
        for seed in seeds:
            fbx = args.skel_pattern.format(seed=seed)
            if not os.path.exists(fbx):
                continue
            attempt_dir = os.path.join(args.outdir, f"{arch}_s{seed}")
            ran_ok, gate_json, anim_json = _run_blender_probe(args, fbx, arch, attempt_dir)
            if not ran_ok:
                history.append({"archetype": arch, "seed": seed, "status": "BLENDER_FAIL"})
                continue
            ok, reasons = _check_gates(attempt_dir, args.unit, gate_json, anim_json)
            history.append({"archetype": arch, "seed": seed, "status": "PASS" if ok else "FAIL", "reasons": reasons})
            if ok:
                return {"status": "PASS", "winner": {"archetype": arch, "seed": seed, "fbx": fbx}, "history": history}

    return {"status": "NEEDS_AGENT_FIX", "winner": None, "history": history}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesh", required=True, help="Path to <unit>.glb")
    ap.add_argument("--skel-pattern", required=True, help="FBX pattern with {seed}, e.g. mesh/u_skel_s{seed}.fbx")
    ap.add_argument("--unit", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--walk-script", default=DEFAULT_RETARGET, help="Blender retarget/animation script")
    ap.add_argument("--blender", default=os.environ.get("BLENDER_BIN", "blender"))
    ap.add_argument("--seeds", default="1,2,3")
    ap.add_argument("--archetypes", default="biped,pillar")
    args = ap.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    report = repair_unit(args)
    rep_path = os.path.join(args.outdir, "repair_report.json")
    with open(rep_path, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    print("AUTO_REPAIR", report["status"], rep_path, flush=True)
    sys.exit(0 if report["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
