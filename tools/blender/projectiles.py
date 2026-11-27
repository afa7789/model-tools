#!/usr/bin/env python3
"""Projectile meshes for the game: the piece a unit throws, built from that unit's own script.

    blender -b --factory-startup -P tools/blender/projectiles.py -- <outdir> [look ...]

A projectile is not redrawn: the unit script runs with hand_unit.build stubbed, and only the pieces of its weapon
are made (the function of the script that models them, or the pieces on its prop bone), painted with the unit's own
palette. So the spear in the air is the spear in the hand, same size and colours. Shots that are not a held piece
(a flame, an arrow nocked on no model, a spell) are small solids in the unit's palette tones.

Each mesh is exported static, in the unit's own metres (the game scales it by the shooter's drawn scale), centred,
with its long axis on +X (tip ahead), its second axis on Y and its thin axis up: a spinning blade lies flat, as it
reads from the match camera. Writes <outdir>/proj_<look>.glb for every look of SPECS (the look names of the game's
assets/projectiles.tsv, '-' as '_') and prints one line per mesh with its size.
"""
import pathlib
import runpy
import sys

import bpy
from mathutils import Matrix, Vector

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hand_unit as H  # noqa: E402

UNITS = HERE / "units"


def piece_fn(name, *args, drop=(), keep=None):
    """The pieces one function of the unit script makes; `drop`: tones left out (the fist closed on the haft),
    `keep`: indices of the pieces kept (one quill of a fan)."""
    return {"fn": name, "args": args, "drop": drop, "keep": keep}


def on_bone(bone, tip):
    """Every piece the script puts on this prop bone; `tip`: the script's names of the butt and the tip points."""
    return {"bone": bone, "tip": tip}


def solid(make):
    """A shape that is on no model, made with hand_unit pieces in the unit's palette tones: make(H)."""
    return {"solid": make, "tip": (0.0, 0.0, 1.0)}           # the solids below are drawn tip at +z


def _flame(H_):
    """A short flame bolt: hot core, orange body tapering to the tail (the Salamander's lamp colours)."""
    H_.frustum("root", "orange", (0, 0, -0.42), (0, 0, 0.1), (0.03, 0.03), (0.17, 0.17), sides=6)
    H_.frustum("root", "orange", (0, 0, 0.1), (0, 0, 0.34), (0.17, 0.17), (0.05, 0.05), sides=6)
    H_.frustum("root", "glow", (0, 0, -0.12), (0, 0, 0.22), (0.05, 0.05), (0.11, 0.11), sides=6)
    H_.frustum("root", "glow", (0, 0, 0.22), (0, 0, 0.4), (0.11, 0.11), (0.02, 0.02), sides=6)


def _arrow(H_):
    """An arrow at the size of the Archer's bow: shaft in the bow's wood, brass head, cream fletching."""
    H_.frustum("root", "bow", (0, 0, -0.6), (0, 0, 0.5), (0.03, 0.03), (0.03, 0.03), sides=4)
    H_.frustum("root", "brass", (0, 0, 0.5), (0, 0, 0.78), (0.09, 0.04), (0.01, 0.01), sides=4)
    for dx, dy in ((0.07, 0.0), (0.0, 0.07)):
        H_.frustum("root", "cream", (0, 0, -0.62), (0, 0, -0.34), (0.02 + dx, 0.02 + dy), (0.02, 0.02), sides=4)


def _orb(H_):
    """A caster's bolt: a faceted gem, light core tone over the robe's accent."""
    H_.frustum("root", "orb", (0, 0, -0.2), (0, 0, 0.0), (0.03, 0.03), (0.17, 0.17), sides=6)
    H_.frustum("root", "orb", (0, 0, 0.0), (0, 0, 0.24), (0.17, 0.17), (0.03, 0.03), sides=6)
    H_.frustum("root", "orb_lt", (0, 0.1, -0.06), (0, 0.19, 0.04), (0.07, 0.07), (0.02, 0.02), sides=4)


# look of assets/projectiles.tsv -> (unit script, what to take, extra palette tones for solids)
SPECS = {
    "orc-forest-spear": ("n02G", on_bone("spear", ("BUTT", "TIP")), {}),
    "chaos-satyr-dart": ("n00A", on_bone("dart", ("JAV_BUTT", "JAV_TIP")), {}),
    "ne-moon-glaive": ("e002", piece_fn("rotor", keep=(2, 3, 4, 5)), {}),             # the gold hub and the three blades
    "orc-berserker-cleaver": ("n00V", piece_fn("cleavers", keep=(0, 3, 4)), {}),      # left cleaver: haft, block, blade
    "orc-trapper-cleaver": ("n01O", piece_fn("cleaver", 1, "L"), {}),
    "chaos-quill": ("z000", piece_fn("quills", keep=(6,)), {}),                       # one of the two middle quills
    "corr-incubus-acid": ("h04I", piece_fn("blade", 1, "L"), {}),
    "desert-salamander-spit": ("n02Z", solid(_flame), {}),
    "elf-arrow": ("n022", solid(_arrow), {}),
    "elf-sorceress-orb": ("h07B", solid(_orb), {"orb": 0xE0409A, "orb_lt": 0xFFD0F0}),
}


def unit_script(unit):
    """(globals of the unit script, its palette): the script run with build() stubbed, nothing made yet."""
    seen = {}
    real = H.build

    def stub(_unit, _family, palette, make, *_args, **_more):
        seen["palette"], seen["make"] = dict(palette), make

    H.build = stub
    try:
        scope = runpy.run_path(str(UNITS / f"{unit}.py"), run_name="projectile")
    finally:
        H.build = real
    return scope, seen["palette"], seen["make"]


def make_pieces(scope, make, what):
    H.PIECES.clear()
    H.WEIGHTS.clear()
    if "solid" in what:
        what["solid"](H)
    elif "bone" in what:
        make()
        for obj, bone in list(H.PIECES):
            if bone != what["bone"]:
                bpy.data.objects.remove(obj, do_unlink=True)
        H.PIECES[:] = [(o, b) for o, b in H.PIECES if b == what["bone"]]
    else:
        scope[what["fn"]](*what["args"])
        kept = []
        for i, (obj, bone) in enumerate(list(H.PIECES)):
            if obj["tone"] in what["drop"] or (what["keep"] is not None and i not in what["keep"]):
                bpy.data.objects.remove(obj, do_unlink=True)
            else:
                kept.append((obj, bone))
        H.PIECES[:] = kept
    if not H.PIECES:
        raise SystemExit(f"no piece for {what}")
    for obj, _ in H.PIECES:                       # rigid on one bone: a static mesh, the groups are not exported
        H.WEIGHTS.pop(obj.name, None)


def _axes(points):
    """Principal axes of the points, longest first (power iteration on the covariance: no numpy in the tree)."""
    centre = sum(points, Vector()) / len(points)
    rel = [p - centre for p in points]
    cov = Matrix([[sum(p[i] * p[j] for p in rel) for j in range(3)] for i in range(3)])
    axes = []
    for _ in range(2):
        v = Vector((1.0, 0.7, 0.4))
        for _ in range(60):
            v = cov @ v
            for a in axes:
                v -= a * v.dot(a)
            if v.length < 1e-12:
                v = Vector((0, 0, 1)) if not axes else axes[0].orthogonal()
                break
            v.normalize()
        axes.append(v.normalized())
    axes.append(axes[0].cross(axes[1]).normalized())
    return centre, axes


def orient(body, ahead=None):
    """Long axis on +X with the tip ahead (`ahead`: where it points in Blender axes; else the thin end), second axis
    on Y, thin axis up; centred on its box."""
    points = [v.co.copy() for v in body.data.vertices]
    _, (a, b, c) = _axes(points)
    along = [p.dot(a) for p in points]
    lo, hi = min(along), max(along)
    span = max(hi - lo, 1e-6)

    def girth(end):
        near = [p for p, t in zip(points, along) if abs(t - end) < 0.2 * span]
        mid = sum(near, Vector()) / len(near)
        return max((p - mid - a * (p - mid).dot(a)).length for p in near)

    if (a.dot(ahead) < 0) if ahead is not None else (girth(lo) < girth(hi)):
        a, b = -a, -b
    if c.z < 0:                                   # keep the piece's own up where it has one
        b, c = -b, -c
    turn = Matrix((a, b, c))                      # rows: the new x, y, z in old coordinates
    for v in body.data.vertices:
        v.co = turn @ v.co
    xs = [v.co for v in body.data.vertices]
    mid = Vector(((min(p[i] for p in xs) + max(p[i] for p in xs)) / 2 for i in range(3)))
    for v in body.data.vertices:
        v.co -= mid
    body.data.update()
    return [max(p[i] for p in xs) - min(p[i] for p in xs) for i in range(3)]


def build(look, outdir):
    unit, what, tones = SPECS[look]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scope, palette, make = unit_script(unit)
    bpy.ops.wm.read_factory_settings(use_empty=True)        # the script only declared: start clean
    palette.update(tones)
    make_pieces(scope, make, what)
    out = pathlib.Path(outdir) / f"proj_{look.replace('-', '_')}.glb"
    out.parent.mkdir(parents=True, exist_ok=True)
    for obj, _ in H.PIECES:
        obj.vertex_groups.clear()
    body = H._join(palette, out)
    body.vertex_groups.clear()
    tip = what.get("tip")
    if tip and isinstance(tip[0], str):
        tip = Vector(scope[tip[1]]) - Vector(scope[tip[0]])
    size = orient(body, H.to_blender(tip) if tip else None)
    bpy.ops.object.select_all(action="DESELECT")
    body.select_set(True)
    bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", export_yup=True, use_selection=True,
                              export_animations=False, export_skins=False, export_morph=False)
    out.with_suffix(".palette.png").unlink(missing_ok=True)   # packed in the GLB; the side file is the units' own need
    tris = sum(len(p.vertices) - 2 for p in body.data.polygons)
    print(f"PROJECTILE {look}: unit={unit} tris={tris} size={size[0]:.2f}x{size[1]:.2f}x{size[2]:.2f} m -> {out.name}", flush=True)


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    for look in args[1:] or list(SPECS):
        build(look, args[0])


if __name__ == "__main__":
    main()
