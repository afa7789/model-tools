#!/usr/bin/env python3
"""Install improved hand models into a game checkout so that a metre of model stays the same size on screen.

    python3.14 tools/models_improve_install.py --game <castle_fight checkout> [--base main] <unit id> [...]

The game scales a model so that max(height, 0.8 width, 0.8 depth) of its rest box is the unit's height times the
`scale` column of data/models.tsv (castle_fight src/render/UnitModels.cpp NormalizeModel, scripts/measure_models.mjs).
A rifle levelled ahead, a halo or a banner changes that box, and with it the size of the whole body. Per unit:

1. tools/hand_models_install.py copies artifacts/model-sheets/hand/<id>/model.glb (+ palette) into
   <game>/assets/units/<id>/ and updates the row (sha256, clips by name);
2. `scale` becomes base scale x new norm / base norm, where base is the row and the GLB at git ref --base of the game
   (not the working tree: installing twice gives the same number);
3. tools/assign_model_clips.py runs on the game (CF_GAME), then the unit's files in assets/models/ are removed (in a
   worktree they are links into the main checkout, and nothing may write through them) and the game's
   scripts/fetch_models.mjs prepares them again. assets/models/*.tsv that are links become real files first, for the
   same reason.

Prints one line per unit: norm, scale and footprint (the collision radius follows it: data/unit_collision.tsv)
before -> after. Cooked models (<id>.cook) are dropped, the game falls back to the GLB; `make cook` there remakes them.
"""
import argparse
import json
import math
import os
import pathlib
import re
import struct
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "blender"))
import hand_models_install as I  # noqa: E402
import hand_models_set as S  # noqa: E402

TABLES = ("manifest.tsv", "buildings.tsv", "scenery.tsv")
MODEL_FILES = (".glb", ".glb.sha256", ".glb.anim", ".rig", ".joints", ".cook")


def glb_json(data):
    return json.loads(data[20:20 + struct.unpack("<I", data[12:16])[0]])


def _matrix(node):
    if "matrix" in node:
        m = node["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    x, y, z, w = node.get("rotation", (0, 0, 0, 1))
    sx, sy, sz = node.get("scale", (1, 1, 1))
    tx, ty, tz = node.get("translation", (0, 0, 0))
    return [[(1 - 2 * (y * y + z * z)) * sx, 2 * (x * y - z * w) * sy, 2 * (x * z + y * w) * sz, tx],
            [2 * (x * y + z * w) * sx, (1 - 2 * (x * x + z * z)) * sy, 2 * (y * z - x * w) * sz, ty],
            [2 * (x * z - y * w) * sx, 2 * (y * z + x * w) * sy, (1 - 2 * (x * x + y * y)) * sz, tz],
            [0, 0, 0, 1]]


def _mul(a, b):
    return [[sum(a[r][k] * b[k][c] for k in range(4)) for c in range(4)] for r in range(4)]


def bounds(data):
    """(lo, hi) of a GLB's rest box, as scripts/measure_models.mjs measures it (accessor min/max through the nodes)."""
    doc = glb_json(data)
    lo, hi = [math.inf] * 3, [-math.inf] * 3

    def visit(index, parent):
        node = doc["nodes"][index]
        world = _mul(parent, _matrix(node))
        for prim in doc["meshes"][node["mesh"]]["primitives"] if "mesh" in node else ():
            acc = doc["accessors"][prim["attributes"]["POSITION"]]
            for corner in range(8):
                p = [acc["max"][i] if corner >> i & 1 else acc["min"][i] for i in range(3)] + [1]
                for i in range(3):
                    v = sum(world[i][k] * p[k] for k in range(4))
                    lo[i], hi[i] = min(lo[i], v), max(hi[i], v)
        for child in node.get("children", ()):
            visit(child, world)
    identity = [[float(r == c) for c in range(4)] for r in range(4)]
    for root in doc["scenes"][doc.get("scene", 0)]["nodes"]:
        visit(root, identity)
    return lo, hi


def box(data):
    """(dx, dy, dz) of a GLB's rest box."""
    lo, hi = bounds(data)
    return [h - low for h, low in zip(hi, lo)]


OFF_DISC = 0.20     # game units the body may stand off its team disc


def off_centre(data, height_u_per_m):
    """How far the root stands from the middle of the rest box on the ground, in game units: the game puts the box's
    middle, not the root, on the unit's position (NormalizeModel), so a weapon far ahead pushes the body back."""
    lo, hi = bounds(data)
    return math.hypot((lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2) * height_u_per_m


def norm(dims):
    return max(dims[1], 0.8 * dims[0], 0.8 * dims[2])


def footprint(dims, scale):
    return math.sqrt(dims[0] * dims[2]) / 2 / norm(dims) * scale


def kept_scale(base_scale, base_dims, new_dims):
    """The scale that shows a metre of the new model as large as a metre of the base one."""
    return round(base_scale * norm(new_dims) / norm(base_dims), 3)


def _git(game, *args):
    return subprocess.run(["git", "-C", str(game), *args], check=True, capture_output=True).stdout


def base_rows(game, ref):
    lines = _git(game, "show", f"{ref}:data/models.tsv").decode().splitlines()
    head = lines[0].split("\t")
    return {row["unit_id"]: row for row in (dict(zip(head, line.split("\t"))) for line in lines[1:])}


def rescale(game, ref, ids):
    """Rewrite the scale of `ids` in the game's data/models.tsv; returns the report lines."""
    base = base_rows(game, ref)
    path = game / "data/models.tsv"
    lines = path.read_text().splitlines()
    head = lines[0].split("\t")
    report = []
    for i, line in enumerate(lines[1:], start=1):
        row = dict(zip(head, line.split("\t")))
        if row["unit_id"] not in ids:
            continue
        old = base[row["unit_id"]]
        old_dims = box(_git(game, "show", f"{ref}:{old['url']}"))
        new_dims = box((game / row["url"]).read_bytes())
        scale = kept_scale(float(old["scale"]), old_dims, new_dims)
        row["scale"] = f"{scale:g}"
        lines[i] = "\t".join(row[c] for c in head)
        per_m = float(old["scale"]) / norm(old_dims)        # unit heights per metre of model (x the unit's size)
        off = off_centre((game / row["url"]).read_bytes(), per_m)
        report.append(f"{row['unit_id']}: norm {norm(old_dims):.2f} -> {norm(new_dims):.2f} m, scale {old['scale']} -> "
                      f"{row['scale']}, footprint {footprint(old_dims, float(old['scale'])):.3f} -> "
                      f"{footprint(new_dims, scale):.3f}, off disc {off:.2f}{' OVER' if off > OFF_DISC else ''}")
    path.write_text("\n".join(lines) + "\n")
    return report


def real_tables(game):
    """Make assets/models/*.tsv real files: in a worktree they are links into the main checkout, and
    tools/assign_model_clips.py writes manifest.tsv (2026-11-19: it wrote the main checkout's through the link)."""
    for name in TABLES:
        table = game / "assets/models" / name
        if table.is_symlink():
            text = table.read_bytes()
            table.unlink()
            table.write_bytes(text)


def unlink_prepared(game, ids):
    """Drop the prepared copies of `ids` (links into the main checkout in a worktree)."""
    models = game / "assets/models"
    for unit in ids:
        for suffix in MODEL_FILES:
            (models / f"{unit}{suffix}").unlink(missing_ok=True)
        (game / "assets/.cache/raw" / f"{unit}.glb").unlink(missing_ok=True)


def stale_stamp(game):
    """The stamp scripts/fetch_models.mjs writes next to a prepared model, as a format with the row's sha256."""
    text = (game / "scripts/fetch_models.mjs").read_text()
    return re.search(r"expectedStamp = `\$\{row\.sha256\}(.*?)`", text).group(1)


def unlink_stale(game):
    """Drop the links of every model whose prepared copy is not the one this checkout's tables ask for.

    fetch_models.mjs prepares any row whose stamp differs and writes the result through the link: a worktree whose
    building or scenery rows are older than the main checkout's would overwrite the main checkout's models with its
    own. Without the links it writes real files here."""
    models, suffix = game / "assets/models", stale_stamp(game)
    for table in ("data/models.tsv", "data/building_models.tsv", "data/scenery_models.tsv"):
        path = game / table
        lines = path.read_text().splitlines() if path.exists() else []
        head = lines[0].split("\t") if lines else []
        for line in lines[1:]:
            row = dict(zip(head, line.split("\t")))
            links = [f for f in (models / f"{row['unit_id']}{s}" for s in MODEL_FILES) if f.is_symlink()]
            stamp = models / f"{row['unit_id']}.glb.sha256"
            if links and not (stamp.exists() and stamp.read_text() == row["sha256"] + suffix):
                for link in links:
                    link.unlink()


def query(game, args):
    """--base-height: the base GLB's box height; --check: the built GLB's offset from its disc (no install)."""
    base = base_rows(game, args.base)
    for unit in args.ids:
        row = base.get(S.SHARED.get(unit, unit))
        if not row or not row["url"].startswith(I.UNITS):
            continue                    # a unit with no model of ours yet: the caller falls back
        dims = box(_git(game, "show", f"{args.base}:{row['url']}"))
        if args.base_height:
            print(f"{dims[1]:.3f}")
            continue
        built = S.HAND / unit / "model.glb"
        off = off_centre(built.read_bytes(), float(row["scale"]) / norm(dims))
        print(f"{unit}: off disc {off:.2f} u{' OVER ' + str(OFF_DISC) if off > OFF_DISC else ''}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--game", type=pathlib.Path, required=True, help="game checkout (a worktree of its own branch)")
    ap.add_argument("--base", default="main", help="git ref of the game whose scale and GLB are the reference")
    ap.add_argument("--base-height", action="store_true", help="only print the height (m) of each unit's base GLB box")
    ap.add_argument("--check", action="store_true", help="only print how far each built unit stands off its disc")
    ap.add_argument("ids", nargs="+", help="unit ids")
    args = ap.parse_args(argv)
    game = args.game.resolve()
    if args.base_height or args.check:
        return query(game, args)
    ids = set(args.ids)
    users = ids | {unit for unit, source in S.SHARED.items() if source in ids}     # a unit drawn with another's model
    text, changed, _, hand, copies = I.plan(game, users)
    missing = ids - {S.SHARED.get(u, u) for u in hand}
    if missing:
        raise SystemExit(f"no artifacts/model-sheets/hand/<id>/model.glb for: {' '.join(sorted(missing))}")
    I.write(game, text, copies, I.refresh(set())[0])
    for line in rescale(game, args.base, users):
        print(line)
    real_tables(game)       # before anything writes assets/models/manifest.tsv
    amc = pathlib.Path(__file__).resolve().parent / "assign_model_clips.py"  # ours, run on the game checkout
    subprocess.run([sys.executable, str(amc)], cwd=game, env={**os.environ, "CF_GAME": str(game)}, check=True)
    unlink_prepared(game, users)
    unlink_stale(game)
    subprocess.run(["node", "scripts/fetch_models.mjs"], cwd=game, check=True, stdout=subprocess.DEVNULL)
    print(f"installed {len(users)} unit(s) into {game}: {' '.join(sorted(users))} ({len(changed)} rows changed)")


if __name__ == "__main__":
    main()
