"""blender -b --factory-startup --python tools/art_pipeline/render.py -- [group ...]"""

import importlib
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# model-tools: the engine is this repo.
sys.path.insert(1, str(Path(__file__).resolve().parents[2]))
sys.dont_write_bytecode = True

from silver_art import records
from silver_art.stage import Stage

GROUPS = ("world", "creatures", "ground", "icons", "title")
REVIEW = ("check", "compose")
# Partial bakes, never run by default.
PARTS = ("beast_sheet", "people_sheet", "ranch_sheet", "troop_sheet", "household", "menace_sheet", "hub")


def main():
    wanted = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for group in wanted or GROUPS:
        if group not in GROUPS + REVIEW + PARTS:
            raise SystemExit(f"unknown group {group}; choose from {GROUPS + REVIEW + PARTS}")
        began = time.time()
        importlib.import_module(f"silver_art.{group}").build(Stage())
        print(f"ART_GROUP_OK {group} {time.time() - began:.1f}s")
    records.merge()


try:
    main()
except BaseException:
    import traceback

    traceback.print_exc()
    sys.exit(1)
