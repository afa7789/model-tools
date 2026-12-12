#!/usr/bin/env python3
"""Write assets/model_team.tsv: the team-colour pieces of each unit and building model (banners, pennants, shoulder
pads, tabards, shield trims; roof flags and banners on buildings), which the game paints with the owner's colour
at draw time (render/TeamParts.hpp, render/StyleShader.cpp).

    CF_GAME=<castle_fight> python3 tools/team_table.py --units tools/blender/units   # rewrite (game: make team)
    ... --check   # exit 1 if a row is stale or wrong (in the game: make team-check)
    python3 tools/team_table.py --units ... --tones 'banner|tabard' --out /tmp/x.tsv   # dev stand-in (--team-table)

A team piece is painted in a neutral light grey (#C8C8C8 shows the player's exact colour; darker/lighter greys are
shades of it) and named after the team:
 - unit (lowpoly-pipeline hand_unit.py, one mesh on a 64x64 palette of 8x8 flat cells): the tones "team",
   "team_dk", "team_lt", "team_md" of the unit script's PALETTE; the row lists their cells (tone i = cell i),
   checked against the palette image inside the GLB like tools/cloth_table.py does ("_dark"/"_light" too).
 - building (hand-modelled, one material per colour, merged into vertex colours when the game loads it): the
   glTF materials named "team" or "<anything>_team" (+ _dk/_lt/_md/_dark/_light, the buildings' spelling); the row
   lists their colours as raylib loads them (int(baseColorFactor * 255) in float32, rmodels.c), and no other
   material of that model may have a colour within 1 of one of them (the game marks by colour).
Raylib drops material names on load, hence this sidecar. Each row records the GLB's sha256 (data/models.tsv,
data/building_models.tsv): --check fails when a model changed since, when a building's team materials differ from
its row, or when a team piece is not neutral grey.
"""
import argparse
import pathlib
import re
import struct
import sys

import cloth_table as C

ROOT = C.ROOT
UNITS = ROOT / "data/models.tsv"
BUILDINGS = ROOT / "data/building_models.tsv"
TABLE = ROOT / "assets/model_team.tsv"  # vai no pacote (data/ não vai)
HEADER = "model_id\tsha256\tkey\tnote"
TONE = re.compile(r"^team(_(dk|lt|md|dark|light))?$")
MATERIAL = re.compile(r"(^|_)team(_(dk|lt|md|dark|light))?$")
GREY = 8  # a team piece is neutral: its channels differ by at most this


def rows(path):
    lines = path.read_text().splitlines()
    cols = lines[0].split("\t")
    for line in lines[1:]:
        r = dict(zip(cols, line.split("\t")))
        yield r["unit_id"], ROOT / r["url"], r["sha256"]


def neutral(rgb):
    return max(rgb) - min(rgb) <= GREY


def f32(x):
    return struct.unpack("<f", struct.pack("<f", x))[0]


def loaded_rgb(factor):
    """The 8-bit colour raylib gives a glTF baseColorFactor: (unsigned char)(f * 255) in float32."""
    return tuple(int(f32(f32(c) * 255.0)) for c in factor[:3])


# ---------------------------------------------------------------- units
def unit_row(units, unit_id, path, sha, tone):
    """(row or "" without team tones), or None when the tone names cannot be confirmed for this GLB."""
    if not path.exists():
        return None
    doc, blob = C.read_glb(path)
    raw = C.palette_names(units, unit_id)
    names = C.checked_names(raw, C.palette_image(doc, blob)) if raw else None
    if names is None:
        return None
    cells = [i for i, name in enumerate(names) if tone.search(name)]
    if not cells:
        return ""
    note = "+".join(names[i] for i in cells)
    return f"{unit_id}\t{sha}\tcells:{','.join(map(str, cells))}\t{note}"


def cell_rgb(image, cell):
    size = len(image) // C.CELLS
    return image[(C.CELLS - 1 - cell // C.CELLS) * size + size // 2][(cell % C.CELLS) * size + size // 2]


# ---------------------------------------------------------------- buildings
def materials(path):
    doc, _ = C.read_glb(path)
    out = []
    for m in doc.get("materials", []):
        factor = m.get("pbrMetallicRoughness", {}).get("baseColorFactor", [1.0, 1.0, 1.0, 1.0])
        out.append((m.get("name", ""), loaded_rgb(factor)))
    return out


def building_row(model_id, path, sha, pattern):
    if not path.exists():
        return ""
    team = [(name, rgb) for name, rgb in materials(path) if pattern.search(name)]
    if not team:
        return ""
    colours = ",".join(dict.fromkeys("{:02x}{:02x}{:02x}".format(*rgb) for _, rgb in team))
    return f"{model_id}\t{sha}\trgb:{colours}\t{'+'.join(name for name, _ in team)}"


def building_problems(model_id, path, pattern):
    """Team materials that are not neutral grey, or another material the game would also mark."""
    mats = materials(path)
    team = [rgb for name, rgb in mats if pattern.search(name)]
    out = [f"{model_id}: {name} não é cinza neutro" for name, rgb in mats if pattern.search(name) and not neutral(rgb)]
    for name, rgb in mats:
        if not pattern.search(name) and any(max(abs(a - b) for a, b in zip(rgb, t)) <= 1 for t in team):
            out.append(f"{model_id}: {name} tem a cor de uma peça do time")
    return out


# ---------------------------------------------------------------- table
def table_rows():
    out = {}
    for line in TABLE.read_text().splitlines()[1:] if TABLE.exists() else []:
        out[line.split("\t")[0]] = line
    return out


def build(units, tone, material, old):
    """(rows, units skipped). A unit whose palette these scripts cannot confirm keeps its row while its GLB is the
    same (like tools/cloth_table.py)."""
    out, skipped = [], []
    for unit_id, path, sha in rows(UNITS):
        row = unit_row(units, unit_id, path, sha, tone) if units else None
        if row is None:
            skipped.append(unit_id)
            kept = old.get(unit_id, "")
            row = kept if kept.split("\t")[1:2] == [sha] else ""
        out += [row] if row else []
    for model_id, path, sha in rows(BUILDINGS):
        row = building_row(model_id, path, sha, material)
        out += [row] if row else []
    return out, skipped


def check():
    """Every row is of the current GLB; buildings re-derived from their GLB; team pieces neutral grey."""
    problems = []
    current = table_rows()
    units = {unit_id: (path, sha) for unit_id, path, sha in rows(UNITS)}
    for model_id, line in current.items():
        if model_id in units:
            problems += unit_problems(model_id, line, *units[model_id])
    for model_id, path, sha in rows(BUILDINGS):
        if not path.exists():
            continue
        if building_row(model_id, path, sha, MATERIAL) != current.get(model_id, ""):
            problems.append(f"{model_id}: linha diferente das peças do time do GLB")
        problems += building_problems(model_id, path, MATERIAL)
    unknown = sorted(set(current) - set(units) - {m for m, _, _ in rows(BUILDINGS)})
    problems += [f"{m}: modelo fora de data/models.tsv e data/building_models.tsv" for m in unknown]
    for p in problems:
        print(f"team_table: {p}")
    if problems:
        print("team_table: rode make team (no jogo)")
        return 1
    print("TEAM_OK")
    return 0


def unit_problems(unit_id, line, path, sha):
    if line.split("\t")[1] != sha:
        return [f"{unit_id}: o modelo mudou desde a tabela"]
    if not path.exists():
        return []
    doc, blob = C.read_glb(path)
    image = C.palette_image(doc, blob)
    cells = [int(c) for c in line.split("\t")[2].removeprefix("cells:").split(",")]
    if image is None:
        return [f"{unit_id}: GLB sem paleta"]
    return [f"{unit_id}: célula {c} não é cinza neutro" for c in cells if not neutral(cell_rgb(image, c))]


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--units", type=pathlib.Path, help="tools/blender/units of the pipeline that built the GLBs")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--tones", help="dev: regex of stand-in tones/materials (never written to assets/)")
    parser.add_argument("--out", type=pathlib.Path, help="with --tones: where to write the stand-in table")
    args = parser.parse_args(argv)
    if args.check:
        return check()
    if args.tones and (args.out is None or args.out.resolve() == TABLE.resolve()):
        parser.error("--tones precisa de --out fora de assets/model_team.tsv")
    tone = re.compile(args.tones) if args.tones else TONE
    material = re.compile(args.tones) if args.tones else MATERIAL
    out, skipped = build(args.units, tone, material, {} if args.tones else table_rows())
    target = args.out or TABLE
    target.write_text("\n".join([HEADER] + out) + "\n")
    print(f"team_table: {len(out)} modelos com peças do time em {target}"
          + (f"; {len(skipped)} unidades sem script confirmado" if skipped else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
