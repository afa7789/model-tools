#!/usr/bin/env python3
"""Write assets/unit_cloth.tsv: the cloth of each unit model (capes, cloaks, tabards, robe and coat skirts,
kilts, loincloths, banners), which the game's vertex shader swings after skinning (render/UnitCloth.hpp).

    CF_GAME=<castle_fight> python3 tools/cloth_table.py --units tools/blender/units   # rewrite (game: make cloth)
    ... --check   # exit 1 if a row is stale (in the game: make cloth-check)

A model built by the lowpoly-pipeline (hand_unit.py) is one mesh painted from a 64x64 palette of 8x8 flat cells;
the cell of tone i is (i % 8, i // 8) in the order of the unit script's PALETTE. The tone names come from those
scripts (each cell's colour is checked against the palette image inside the GLB, so a script from another tree
than the GLB is caught), the pieces from the GLB itself: the exporter splits vertices per face, so the faces are
welded by position into pieces. A piece is cloth when its tone names cloth AND it hangs from the torso: a thin
panel on the spine/pelvis (cape, tabard, banner) or a piece of the pelvis that falls below the hip (skirt, coat
tails, kilt). Touching cloth pieces make one garment; its row says which cells, the box that holds it (model
units, the GLB's own space) and the heights of its attachment (top) and hem. The game marks a vertex as cloth
when its cell is listed and it lies in the box; the weight grows from 0 at the top to 1 at the hem.

The table records each GLB's sha256 (data/models.tsv): --check fails when a model changed since, so the table
is regenerated with the model (tools/cloth_table.py --units ...), never silently wrong.
"""
import argparse
import ast
import json
import math
import pathlib
import re
import struct
import sys
import zlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "blender"))
import game_paths  # noqa: E402

ROOT = game_paths.game()  # the game checkout: CF_GAME, else ./game, else ../castle_fight
MODELS = ROOT / "data/models.tsv"
TABLE = ROOT / "assets/unit_cloth.tsv"  # vai no pacote (data/ não vai)
HEADER = "unit_id\tsha256\tcells\tbox\ttop\them\tverts\tnote"
CELLS = 8
CLOTH = re.compile(r"cape|cloak|mantle|robe|tabard|banner|flag|pennant|scarf|sash|skirt|kilt|loin|apron|coat|cloth|"
                   r"drape|veil|shawl|ribbon|streamer")
TORSO = re.compile(r"(^|\.)(spine(\.\d)?|pelvis|chest|hips?)$")
LIMB = re.compile(r"(arm|hand|head|neck|wing|jaw)")
HANGS = 0.3     # a hanging piece is at least this tall (model units; a biped stands ~2.7)
SKIRT_DROP = 0.2  # a pelvis piece reaching this far below the hip joint is a skirt
SIDE = 0.05       # a piece lies wholly this far behind or in front of the body's axis z = 0 (else it wraps it)
CLEAR = 0.08      # a hanging panel reaches this far past the torso behind/in front of it (a cape flares; the
                  # back half of a coat hugs the body)
BANNER = re.compile(r"banner|flag|pennant|streamer")  # swings wherever it hangs (a pole on the back, in a hand)
WELD = 1e-4
# Pieces the rules take that are body (seen on the weight sheet): the back half of u00D's coat, builder_corrupted's
# robe that ends at the waist. {unit_id: tones that stay rigid}.
RIGID = {"u00D": {"coat"}, "builder_corrupted": {"robe", "robe_dk"}}


# ---------------------------------------------------------------- glb
def read_glb(path):
    data = path.read_bytes()
    size = struct.unpack_from("<I", data, 12)[0]
    doc = json.loads(data[20:20 + size])
    at = 20 + size
    return doc, data[at + 8:at + 8 + struct.unpack_from("<I", data, at)[0]]


_FMT = {5126: "f", 5123: "H", 5125: "I", 5121: "B"}
_COMPONENTS = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def accessor(doc, blob, index):
    acc = doc["accessors"][index]
    view = doc["bufferViews"][acc["bufferView"]]
    fmt, count = _FMT[acc["componentType"]], _COMPONENTS[acc["type"]]
    stride = view.get("byteStride", struct.calcsize(fmt) * count)
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    return [struct.unpack_from("<" + fmt * count, blob, start + k * stride) for k in range(acc["count"])]


def png_rgb(data):
    """RGB(A) 8-bit PNG -> rows of (r, g, b): enough for the 64x64 palettes."""
    width, height, depth, kind = struct.unpack(">IIBB", data[16:26])
    if depth != 8 or kind not in (2, 6):
        return None
    at, idat = 8, b""
    while at < len(data):
        length, tag = struct.unpack_from(">I4s", data, at)
        if tag == b"IDAT":
            idat += data[at + 8:at + 8 + length]
        at += 12 + length
    channels = 3 if kind == 2 else 4
    raw, stride = zlib.decompress(idat), width * channels
    rows, prev = [], bytearray(stride)
    for y in range(height):
        line = _unfilter(raw[y * (stride + 1)], bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)]), prev,
                         channels)
        rows.append([tuple(line[x * channels:x * channels + 3]) for x in range(width)])
        prev = line
    return rows


def _unfilter(kind, line, prev, bpp):
    for i in range(len(line)):
        a = line[i - bpp] if i >= bpp else 0
        b, c = prev[i], prev[i - bpp] if i >= bpp else 0
        pred = (0, a, b, (a + b) // 2, _paeth(a, b, c))[kind]
        line[i] = (line[i] + pred) & 0xFF
    return line


def _paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    return a if pa <= pb and pa <= pc else (b if pb <= pc else c)


def palette_image(doc, blob):
    images = doc.get("images") or []
    if not images or "bufferView" not in images[0]:
        return None
    view = doc["bufferViews"][images[0]["bufferView"]]
    start = view.get("byteOffset", 0)
    return png_rgb(blob[start:start + view["byteLength"]])


# ---------------------------------------------------------------- tone names
def palette_names(units, unit_id):
    """The unit script's PALETTE as {tone: 0xRRGGBB} in order ({**Other.PALETTE, ...} followed)."""
    path = units / f"{unit_id}.py"
    if not path.exists():
        return None
    tree = ast.parse(path.read_text())
    imports = {a.asname or a.name: a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names}
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "PALETTE" for t in node.targets):
            return _dict_of(units, node.value, imports)
    return None


def _dict_of(units, node, imports):
    if not isinstance(node, ast.Dict):
        return None
    out = {}
    for key, value in zip(node.keys, node.values):
        if key is not None:
            out[ast.literal_eval(key)] = ast.literal_eval(value)
            continue
        other = imports.get(getattr(getattr(value, "value", None), "id", ""))
        merged = palette_names(units, other) if other else None
        if merged is None:
            return None
        out.update(merged)
    return out


def checked_names(names, image):
    """Tone names whose cell in the GLB's palette is the script's colour (None: the script is not this GLB's). Blender
    writes the image bottom row first, so tone i sits on PNG row CELLS - 1 - i // CELLS."""
    if image is None or len(image) < CELLS or len(names) > CELLS * CELLS:
        return None
    size = len(image) // CELLS
    for i, rgb in enumerate(names.values()):
        got = image[(CELLS - 1 - i // CELLS) * size + size // 2][(i % CELLS) * size + size // 2]  # PNG: top row first
        if got != ((rgb >> 16) & 0xFF, (rgb >> 8) & 0xFF, rgb & 0xFF):
            return None
    return list(names)


# ---------------------------------------------------------------- pieces
def cell_of(uv):
    return min(int((1.0 - uv[1]) * CELLS), CELLS - 1) * CELLS + min(int(uv[0] * CELLS), CELLS - 1)


class Mesh:
    def __init__(self, doc, blob):
        prim = doc["meshes"][0]["primitives"][0]
        attr = prim["attributes"]
        self.pos = accessor(doc, blob, attr["POSITION"])
        self.cell = [cell_of(uv) for uv in accessor(doc, blob, attr["TEXCOORD_0"])]
        names = [doc["nodes"][j]["name"] for j in doc["skins"][0]["joints"]]
        ids, weights = accessor(doc, blob, attr["JOINTS_0"]), accessor(doc, blob, attr["WEIGHTS_0"])
        self.bone = [names[i[max(range(4), key=w.__getitem__)]] for i, w in zip(ids, weights)]
        flat = [i[0] for i in accessor(doc, blob, prim["indices"])]
        self.tris = [flat[k:k + 3] for k in range(0, len(flat), 3)]
        self.joint_y = _joint_heights(doc, blob, names)
        self.core = None  # _core


def _joint_heights(doc, blob, names):
    """Rest height of each joint (from its inverse bind matrix)."""
    skin = doc["skins"][0]
    out = {}
    for name, m in zip(names, accessor(doc, blob, skin["inverseBindMatrices"])):
        r = [[m[c * 4 + r] for c in range(3)] for r in range(3)]   # column-major 3x3
        t = [m[12], m[13], m[14]]
        out[name] = -sum(r[k][1] * t[k] for k in range(3))     # y of -R^T t (rigid bind)
    return out


def pieces(mesh):
    """Vertex sets of the welded pieces (faces sharing a position belong together)."""
    parent = list(range(len(mesh.pos)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    first = {}
    for i, p in enumerate(mesh.pos):
        key = (mesh.cell[i],) + tuple(round(c / WELD) for c in p)
        parent[find(i)] = find(first.setdefault(key, i))
    for a, b, c in mesh.tris:
        parent[find(b)] = find(a)
        parent[find(c)] = find(a)
    groups = {}
    for i in range(len(mesh.pos)):
        groups.setdefault(find(i), []).append(i)
    return list(groups.values())


def box_of(mesh, verts):
    lo = [min(mesh.pos[v][k] for v in verts) for k in range(3)]
    hi = [max(mesh.pos[v][k] for v in verts) for k in range(3)]
    return lo, hi


def candidate(mesh, verts, tone):
    """A cloth tone and no arm, head or wing bone (a sleeve, a hood and a wing stay rigid); a banner anywhere."""
    if BANNER.search(tone):
        return True
    return bool(CLOTH.search(tone)) and not any(LIMB.search(mesh.bone[v]) for v in verts)


def hangs(mesh, verts, tone=""):
    """Hangs from the torso, starting below the shoulders: a pelvis piece falling below the hip (skirt, coat
    tails, kilt) or a panel wholly behind or in front of the body's axis z = 0 that flares past the torso (cape,
    tabard, apron; the torso of a coat or a robe wraps the axis, and the back half of one hugs it: both stay
    rigid). A banner hangs wherever it is."""
    bones = {mesh.bone[v] for v in verts}
    lo, hi = box_of(mesh, verts)
    if BANNER.search(tone):
        return hi[1] - lo[1] >= HANGS / 2
    if not any(TORSO.search(b) for b in bones) or hi[1] - lo[1] < HANGS or lo[1] > _joint(mesh, "arm") - 0.1:
        return False
    if any(b.endswith("pelvis") for b in bones) and lo[1] < _joint(mesh, "pelvis") - SKIRT_DROP:
        return True
    return _side(lo, hi) != 0 and _clears_body(mesh, verts, lo, hi)


def _clears_body(mesh, verts, lo, hi):
    """Near its hem (the lowest 30% of its height) the panel stands CLEAR off the torso: behind it for a cape, in
    front of it for a tabard (no torso there: it hangs free). A cape flares at the hem, the back half of a coat
    hugs the body all the way down. The torso is its pieces that wrap the axis (a quiver on the back is not)."""
    top = lo[1] + 0.3 * (hi[1] - lo[1])
    body = [p[2] for p in _core(mesh) if lo[1] <= p[1] <= top]
    if not body:
        return True
    hem = [mesh.pos[v][2] for v in verts if mesh.pos[v][1] <= top]
    return min(hem) < min(body) - CLEAR if _side(lo, hi) < 0 else max(hem) > max(body) + CLEAR


def _core(mesh):
    """Positions of the torso: pieces on the spine/pelvis around the body's axis, across x and z (a side flap of a
    cloak touches z = 0 but not x = 0). Cached on the mesh."""
    if mesh.core is None:
        wraps = [p for p in pieces(mesh) if _on_torso(mesh, p) and _around_axis(*box_of(mesh, p))]
        mesh.core = [mesh.pos[v] for p in wraps for v in p]
    return mesh.core


def _joint(mesh, part):
    """Highest rest height of the joints named <part> or <part>.L/.R (inf without one)."""
    return max((y for name, y in mesh.joint_y.items() if re.search(rf"(^|\.){part}(\.[LR])?$", name)),
               default=math.inf)


def garments(mesh, names):
    """Cloth garments: hanging pieces stacked into chains (the upper half of a cape on the spine, the lower on the
    pelvis), each with the loose cloth pieces that continue its hem (a hem tip skinned to the thighs).
    [(vertex list, cells)]."""
    found = [p for p in pieces(mesh) if mesh.cell[p[0]] < len(names) and candidate(mesh, p, names[mesh.cell[p[0]]])]
    seeds = _chains(mesh, [list(p) for p in found if hangs(mesh, p, names[mesh.cell[p[0]]])], names)
    loose = [p for p in found if not hangs(mesh, p, names[mesh.cell[p[0]]])]
    for g in seeds:
        lo, hi = box_of(mesh, g)
        for p in [p for p in loose if not _on_torso(mesh, p) and _hem_of(lo, hi, *box_of(mesh, p))]:
            g += p
            loose.remove(p)
    return [(g, sorted({mesh.cell[v] for v in g})) for g in seeds]


def _on_torso(mesh, verts):
    return any(TORSO.search(mesh.bone[v]) for v in verts)


def _around_axis(lo, hi):
    return lo[0] < 0.0 < hi[0] and _side(lo, hi) == 0


def _side(lo, hi):
    """-1 wholly behind the body's axis, +1 wholly in front, 0 wraps it."""
    return -1 if hi[2] < -SIDE else (1 if lo[2] > SIDE else 0)


def _hem_of(lo, hi, lo_p, hi_p):
    """A loose piece (off the torso: a hem tip skinned to the thighs) continues the garment's hem: it touches it
    and hangs below its bottom without rising above its top."""
    return _touch(lo, hi, lo_p, hi_p) and lo_p[1] <= lo[1] + 0.05 and hi_p[1] <= hi[1] + 0.02


def _chains(mesh, groups, names):
    """Join touching pieces of one tone (shades aside): the strips and stripes of one cape, its upper half on the
    spine and lower on the pelvis; a cape and the coat tail under it stay apart (each weighs from its own
    attachment)."""
    out = []
    for verts in groups:
        for g in [g for g in out if _base(names, mesh, g) == _base(names, mesh, verts) and
                  _joins(*box_of(mesh, g), *box_of(mesh, verts))]:
            out.remove(g)
            verts = verts + g
        out.append(verts)
    return out


def _base(names, mesh, verts):
    """The garment's tone without its shade (cape_dk -> cape): a cape never joins the coat tail under it."""
    return re.sub(r"_(dk|lt|md)$", "", names[mesh.cell[verts[0]]])


def _joins(lo_a, hi_a, lo_b, hi_b):
    """Touching on the same side of the body (or a strip within a skirt that wraps it): one garment, one weight
    from its top, so no seam opens between its pieces."""
    if not _touch(lo_a, hi_a, lo_b, hi_b):
        return False
    sides = _side(lo_a, hi_a), _side(lo_b, hi_b)
    if sides[0] == sides[1]:
        return True
    return 0 in sides and (_within(lo_a, hi_a, lo_b, hi_b) or _within(lo_b, hi_b, lo_a, hi_a))


def _within(lo_a, hi_a, lo_b, hi_b, pad=0.05):
    """b's height range lies inside a's (a stripe painted over a cape)."""
    return lo_b[1] >= lo_a[1] - pad and hi_b[1] <= hi_a[1] + pad


def _touch(lo_a, hi_a, lo_b, hi_b, gap=0.04):
    return all(lo_a[k] - gap <= hi_b[k] and lo_b[k] - gap <= hi_a[k] for k in range(3))


# ---------------------------------------------------------------- table
def rows_of(units, old):
    """(rows, units skipped, units that would lose their cloth). A unit whose palette these scripts cannot confirm
    (scripts from another tree than its GLB, a model without a script) keeps its rows while its GLB is the same;
    with a new GLB it is reported as lost, never dropped in silence. `old`: {unit_id: [rows]} of the table now."""
    out, skipped, lost = [], [], []
    for unit_id, url, sha in model_rows():
        rows = unit_rows(units, unit_id, ROOT / url, sha)
        if rows is None:
            kept = [r for r in old.get(unit_id, []) if r.split("\t")[1] == sha]
            skipped.append(unit_id)
            lost += [unit_id] if old.get(unit_id) and not kept else []
            rows = kept
        out += rows
    return out, skipped, lost


def unit_rows(units, unit_id, path, sha):
    """The unit's cloth rows, or None when its tone names cannot be confirmed."""
    if not path.exists():
        return None
    doc, blob = read_glb(path)
    raw = palette_names(units, unit_id)
    names = checked_names(raw, palette_image(doc, blob)) if raw else None
    if names is None:
        return None
    mesh = Mesh(doc, blob)
    rigid = RIGID.get(unit_id, set())
    return [row(unit_id, sha, mesh, verts, cells, names) for verts, cells in garments(mesh, names)
            if not {names[c] for c in cells} <= rigid]


def table_rows():
    out = {}
    for line in TABLE.read_text().splitlines()[1:] if TABLE.exists() else []:
        out.setdefault(line.split("\t")[0], []).append(line)
    return out


def row(unit_id, sha, mesh, verts, cells, names):
    lo, hi = box_of(mesh, verts)
    box = ",".join(f"{v:.3f}" for v in [c - 0.01 for c in lo] + [c + 0.01 for c in hi])
    marked = sum(1 for i, p in enumerate(mesh.pos) if mesh.cell[i] in cells and _inside(p, lo, hi, 0.01))
    note = "+".join(sorted({names[c] for c in cells}))
    return f"{unit_id}\t{sha}\t{','.join(map(str, cells))}\t{box}\t{hi[1]:.3f}\t{lo[1]:.3f}\t{marked}\t{note}"


def _inside(p, lo, hi, pad):
    return all(lo[k] - pad <= p[k] <= hi[k] + pad for k in range(3))


def model_rows():
    lines = MODELS.read_text().splitlines()
    cols = lines[0].split("\t")
    for line in lines[1:]:
        r = dict(zip(cols, line.split("\t")))
        yield r["unit_id"], r["url"], r["sha256"]


def check():
    """Every row's sha256 is still the model's (a changed GLB needs the table regenerated)."""
    shas = {unit_id: sha for unit_id, _, sha in model_rows()}
    stale = sorted({line.split("\t")[0] for line in TABLE.read_text().splitlines()[1:]
                    if shas.get(line.split("\t")[0]) != line.split("\t")[1]})
    if stale:
        print(f"cloth_table: modelos mudaram desde a tabela: {' '.join(stale)}; rode make cloth (no jogo)")
        return 1
    print("CLOTH_OK")
    return 0


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--units", type=pathlib.Path, help="tools/blender/units of the pipeline that built the GLBs")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    if args.check:
        return check()
    if args.units is None:
        parser.error("--units is required to regenerate")
    rows, skipped, lost = rows_of(args.units, table_rows())
    if lost:
        print(f"cloth_table: GLB novo sem paleta conferida por estes scripts: {' '.join(lost)}; "
              "rode com os scripts que geraram esses modelos (a tabela não mudou)")
        return 1
    TABLE.write_text("\n".join([HEADER, *rows]) + "\n")
    print(f"cloth_table: {len(rows)} peças em {len({r.split(chr(9))[0] for r in rows})} unidades; "
          f"sem paleta conferida: {' '.join(skipped) or '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
