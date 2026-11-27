#!/usr/bin/env python3
"""Install the projectile meshes (tools/blender/projectiles.py) into a game checkout.

    python3 tools/projectiles_install.py --game <castle_fight> <meshdir>            # dry run
    python3 tools/projectiles_install.py --game <castle_fight> <meshdir> --write

Copies every <meshdir>/proj_*.glb to <game>/assets/scenery/projectiles/ and adds or updates its row in the game's
data/scenery_models.tsv (the key is the file name: proj_<look>, the look of assets/projectiles.tsv with '-' as '_';
the renderer draws a look's mesh when that key exists, else its sprite). Afterwards, in the game:
`node scripts/fetch_models.mjs && ./build/model_cook cook assets/models`.
"""
import argparse
import hashlib
import pathlib
import shutil

DEST = "assets/scenery/projectiles"
CREDIT = "projétil 3D: a peça do próprio modelo (model-tools tools/blender/projectiles.py)"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--game", type=pathlib.Path, required=True)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("meshdir", type=pathlib.Path)
    args = ap.parse_args()
    table = args.game / "data/scenery_models.tsv"
    lines = table.read_text().splitlines()
    header = lines[0].split("\t")
    rows = {line.split("\t")[0]: i for i, line in enumerate(lines)}
    changed = []
    for glb in sorted(args.meshdir.glob("proj_*.glb")):
        key = glb.stem
        row = dict.fromkeys(header, "")
        row.update(unit_id=key, name=key, url=f"{DEST}/{glb.name}", sha256=hashlib.sha256(glb.read_bytes()).hexdigest(),
                   clip_idle="-1", clip_walk="-1", clip_attack="-1", clip_death="-1", yaw_deg="0", scale="1.0000",
                   tint="ffffff", instances="1", motion="none", license="project-own", credit=CREDIT)
        text = "\t".join(row[c] for c in header)
        if key in rows and lines[rows[key]] == text:
            continue
        changed.append(key)
        if key in rows:
            lines[rows[key]] = text
        else:
            lines.append(text)
        if args.write:
            (args.game / DEST).mkdir(parents=True, exist_ok=True)
            shutil.copyfile(glb, args.game / DEST / glb.name)
    if args.write:
        table.write_text("\n".join(lines) + "\n")
    print(f"{table}: {len(changed)} rows {'written' if args.write else 'would change'}: {' '.join(changed) or '-'}")


if __name__ == "__main__":
    main()
