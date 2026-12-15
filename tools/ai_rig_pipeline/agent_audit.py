"""Generic 512px Art & Rig Vision Auditor via pluggable CLI agent (`claude`, `codex`, or `agy`).

Audits rendered high-resolution multi-view review boards (`REVIEW_BOARD_*.png`) against any
project-specific art direction & historical/style markdown documents (`--art-doc`).
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import glob
import os
import subprocess
import time


def _build_prompt(board_path: str, docs_text: str) -> str:
    bname = os.path.basename(board_path)
    return (
        "You are a Senior Art Director & Technical Rigger auditing high-resolution (512px) "
        "multi-view 3D renders (ISO 45 Idle / Side 90 / Action ISO 45).\n\n"
        f"PROJECT ART DIRECTION:\n{docs_text}\n\n"
        f"Inspect the image visually: {board_path}\n"
        "Evaluate EVERY unit row honestly against: (1) Style/Period accuracy, (2) Proportions & Silhouette, "
        "(3) Rig/Skinning/Pose defects (clipping, stretched UVs, floating limbs, unreadable attack).\n"
        f"Return a clean Markdown section `### {bname}` with a table:\n"
        "| Unit | Style (1-5) | Silhouette (1-5) | Rig/Pose (1-5) | Verdict | Objective defects & exact fix |\n"
        "(Verdict = PASS, MINOR_FIX, or REDO)."
    )


def _run_agent(tool: str, model: str, effort: str, prompt: str, timeout: int) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env.pop("ANTHROPIC_API_KEY", None)
    if tool == "claude":
        cmd = ["claude", "--model", model, "--effort", effort, "--dangerously-skip-permissions", "-p", prompt]
    elif tool == "agy":
        cmd = ["agy", "-p", prompt, "--effort", effort]
    else:
        cmd = ["codex", "exec", prompt]
    return subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=timeout)


def audit_board(board_path: str, docs_text: str, args) -> tuple[str, str]:
    bname = os.path.basename(board_path)
    t0 = time.time()
    proc = _run_agent(args.agent, args.model, args.effort, _build_prompt(board_path, docs_text), args.timeout)
    if proc.returncode != 0:
        return bname, f"### {bname}\nERROR rc={proc.returncode}: {proc.stderr[-300:]}\n"
    print(f"[audit] {bname} ok ({time.time() - t0:.1f}s)", flush=True)
    return bname, proc.stdout.strip()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--boards-dir", required=True, help="Directory containing REVIEW_BOARD_*.png")
    ap.add_argument("--art-doc", action="append", required=True, help="Path(s) to art/style direction markdown")
    ap.add_argument("--out", default=None, help="Output markdown report path")
    ap.add_argument("--agent", default="claude", choices=("claude", "agy", "codex"))
    ap.add_argument("--model", default="opus")
    ap.add_argument("--effort", default="high")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()

    docs_text = "\n\n".join(
        f"--- {os.path.basename(p)} ---\n{open(p, encoding='utf-8').read()}"
        for p in args.art_doc
    )
    boards = sorted(glob.glob(os.path.join(args.boards_dir, "REVIEW_BOARD_*.png")))
    if not boards:
        raise SystemExit(f"No REVIEW_BOARD_*.png found in {args.boards_dir}")

    results = {}
    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        futs = {ex.submit(audit_board, b, docs_text, args): b for b in boards}
        for fut in as_completed(futs):
            bn, md = fut.result()
            results[bn] = md

    out_md = args.out or os.path.join(args.boards_dir, "ART_AUDIT_REPORT.md")
    with open(out_md, "w", encoding="utf-8") as fh:
        fh.write("# High-Res Art & Rig Audit Report\n\n")
        for b in boards:
            fh.write(results[os.path.basename(b)] + "\n\n")
    print(f"AUDIT_DONE {out_md} boards={len(boards)}", flush=True)


if __name__ == "__main__":
    main()
