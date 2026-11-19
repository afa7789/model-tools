#!/usr/bin/env python3
"""Rebuild review.png / review-before.png of units from the renders already on disk (no Blender), after
tools/review_pack.py changed: python3.14 tools/review_repack.py [unit id ...]   (default: every folder of hand/)."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "blender"))
import game_paths  # noqa: E402
import make_briefs  # noqa: E402
import review_pack  # noqa: E402

HAND = HERE.parent / "artifacts/model-sheets/hand"


def main(ids):
    heights = {u: row["height"] for u, row in make_briefs.units((game_paths.game() / make_briefs.REPORT).read_text()).items()}
    done = 0
    for folder in sorted(HAND.iterdir()):
        unit = folder.name.removesuffix("_b")
        if ids and folder.name not in ids:
            continue
        for prefix, out in ((folder / "work/v", "review.png"), (folder / "before/v", "review-before.png")):
            if pathlib.Path(f"{prefix}_pose.json").exists():
                review_pack.pack(str(prefix), heights.get(unit, 1.0)).save(folder / out)
                done += 1
    print(f"repacked {done} picture(s)")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
