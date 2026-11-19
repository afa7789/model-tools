#!/usr/bin/env python3
"""Plan one race of the model improvement: who models what, and the role columns of the registry.

    python3.14 tools/improve_dispatch.py --race Undead [--groups 3] [--write-roles]

Prints the race's units split into balanced groups (legendaries first), one line per unit: id, name, rig family,
role, height. --write-roles sets the idle/walk columns of <game>/data/unit_anim.tsv: `idle_<role>`/`walk_<role>` of
the final review for a family that stands on its own legs with arms, `idle_rider`/`walk_rider` for a family with a
rider. Only the coordinator runs this (one writer of the table).
"""
import argparse
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "blender"))
import game_paths  # noqa: E402
import make_briefs  # noqa: E402
import rig_motions  # noqa: E402

LEGENDARY = {"h074", "u00D", "e004", "h00W", "n02G", "n03O", "n034", "e00E", "n024", "n02J", "n01P", "n02I", "n027",
             "e00C", "h03V"}


def role_for(family, wanted):
    """The role a unit of `family` can take: the review's, a rider's, or None."""
    if rig_motions._has_role(family, "rider"):
        return "rider"
    return wanted if wanted and rig_motions._has_role(family, wanted) else None


def plan(game, race):
    table = make_briefs.units((game / make_briefs.REPORT).read_text())
    rows = []
    for unit, row in table.items():
        if row["race"].lower() != race.lower() or not (HERE / "blender/units" / f"{unit}.py").exists():
            continue
        family = make_briefs.anim_row(game, unit).get("rig", "?")
        rows.append({"id": unit, "name": row["name"], "family": family, "role": role_for(family, row["role"]),
                     "height": row["height"], "legendary": unit in LEGENDARY})
    return sorted(rows, key=lambda r: (not r["legendary"], r["family"], r["id"]))


def write_roles(game, rows):
    path = game / "data/unit_anim.tsv"
    lines = path.read_text().splitlines()
    head = lines[0].split("\t")
    roles = {r["id"]: r["role"] for r in rows if r["role"]}
    for i, line in enumerate(lines[1:], start=1):
        row = dict(zip(head, line.split("\t")))
        if row["unit_id"] in roles:
            row["idle"], row["walk"] = f"idle_{roles[row['unit_id']]}", f"walk_{roles[row['unit_id']]}"
            lines[i] = "\t".join(row[c] for c in head)
    path.write_text("\n".join(lines) + "\n")
    return len(roles)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--game", type=pathlib.Path)
    ap.add_argument("--race", required=True)
    ap.add_argument("--groups", type=int, default=3)
    ap.add_argument("--write-roles", action="store_true")
    args = ap.parse_args(argv)
    game = args.game.resolve() if args.game else game_paths.game()
    rows = plan(game, args.race)
    for g in range(args.groups):
        print(f"## grupo {g + 1}")
        for r in rows[g::args.groups]:
            star = " LENDÁRIA" if r["legendary"] else ""
            print(f"- `{r['id']}` {r['name']}{star} | família {r['family']} | papel {r['role'] or 'nenhum'} | UNIT_HEIGHT={r['height']:g}")
    if args.write_roles:
        print(f"roles written: {write_roles(game, rows)}", file=sys.stderr)


if __name__ == "__main__":
    main()
