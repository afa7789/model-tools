"""Lesser Hydra (n01R), hydra family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01R.py OUT_ID=n01R-v2 UNIT_HEIGHT=1.1 tools/blender/hand_review.sh n01R hydra

Skeleton, joints and neck points are the original's (tools/blender/units/n01R.py), unchanged. The serpent is ONE
soft skin swept from the tail tip round the coil and up the chest column (blended spine.1 -> spine.4), each neck
one soft skin across its three bones, each head a wedge skull under a brow over a dropped jaw with the cyan maw
between them. One brass valve collar joins the two necks. The family has no leg or head bones and this serpent no
legs: each head rides its neck's last bone.

The parts take points and tones, so the Hydra (n01Q: three necks, teal) is built from the same functions:
body_skin(path, tones), collar(centre, tones), neck(bone, root, pts, radii, tones), head(bone, p, k, tones).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

# the original's slate-charcoal, brass and cyan, plus a light and a dark step of the large masses
PALETTE = {"black": 0x3A3E49, "black_lt": 0x4C515D, "band": 0xCFA03A, "band_dk": 0x8F6A22, "cyan": 0x34EAD2, "grey": 0x55596A,
           "black_top": 0x444855, "black_dk": 0x2D3039, "head_lt": 0x5A6070, "band_lt": 0xE0B248, "cyan_dk": 0x1FA898, "belly": 0x77745A}
BODY = ("black_top", "black", "black_dk")
BRASS = ("band_lt", "band", "band_dk")
HEAD = {"skull": ("head_lt", "black_lt", "black"), "jaw": "grey", "maw": ("cyan", "cyan", "cyan_dk"), "fang": "head_lt", "eye": "cyan", "crest": "black_dk",
        "brow": "black", "rim": "black"}

# (bone of the neck, four points: base, bend, bend, head base)
NECKS = (
    ("neck1", ((0.12, 1.15, -0.05), (0.2, 1.55, -0.07), (0.3, 1.85, -0.02), (0.32, 1.98, 0.12))),
    ("neck3", ((-0.12, 1.15, -0.05), (-0.2, 1.55, -0.07), (-0.3, 1.85, -0.02), (-0.32, 1.98, 0.12))),
)
NECK_R = (0.225, 0.2, 0.18, 0.165)
SPINE = ((0.0, "spine.1"), (0.44, "spine.1"), (0.6, "spine.2"), (0.8, "spine.2"), (0.9, "spine.3"), (0.95, "spine.3"),
         (1.0, "spine.4"))                # where along the body each spine bone holds the skin


def smooth(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def blend(keys, t):
    """{bone: weight} at t from keys = ((t, bone), ...): one bone on a key, two between keys."""
    for (ta, a), (tb, b) in zip(keys, keys[1:]):
        if t <= tb:
            k = (t - ta) / (tb - ta)
            return {a: 1.0} if a == b else {a: 1 - k, b: k}
    return {keys[-1][1]: 1.0}


def coil_path(steps=32, turn=880.0, rad=(0.8, 0.72, 0.4), r=0.27, top=1.2, centre_z=-0.05):
    """The serpent, tail tip to the top of the chest column: [(centre, belly direction, half width, reach to the
    belly, reach to the back, t)]. A wide turn on the ground, a tighter one lying on it, then the inner end turns
    in and rises as the column."""
    out = []
    up = Vector((0, 1, 0))
    for i in range(steps + 1):
        t = i / steps
        a = math.radians(150 + turn * t)
        spiral = rad[0] + (rad[1] - rad[0]) * min(t / 0.42, 1.0) + (rad[2] - rad[1]) * smooth((t - 0.42) / 0.16)
        spiral *= 1 - smooth((t - 0.78) / 0.14)                    # the inner end turns in under the column
        tip = max(0.0, 1 - t / 0.22)                               # the tail tip: thin, flicked up and outward
        out_dir = Vector((math.sin(a), 0, math.cos(a)))
        y = max(r * 0.94 * (1 - tip) ** 0.6, 0.07) + 0.43 * smooth((t - 0.3) / 0.3) + (top - 0.69) * smooth((t - 0.78) / 0.22) + 0.6 * tip ** 2
        c = out_dir * (spiral + 0.42 * tip ** 1.5) + up * y + Vector((0, 0, centre_z * smooth((t - 0.7) / 0.25)))
        k = smooth((t - 0.8) / 0.14)                               # 0 on the coil, 1 on the column
        belly = (out_dir - up * 0.8).lerp(Vector((0, -0.1, 1)), k).normalized()
        w = r * (1 - tip) ** 0.6 * (1 + 0.45 * k * (1 - smooth((t - 0.93) / 0.07) * 0.35))
        d = r * (1 - tip) ** 0.6 * (1 + 0.15 * k)
        out.append((c, belly, w, d, d, t))
    return out


def body_skin(path, tones, belly, bones=SPINE):
    """One soft skin through coil_path's samples: lighter top, dark side, darker under by facet, and the two
    facets of the ten-sided section that face the belly direction in the `belly` tone, tail tip to chest."""
    return S.sweep(bones[0][1], tones, [(c, w, f, b) for c, _, w, f, b, _ in path], fronts=[p[1] for p in path],
                   sides=10, paint=lambda _, i: belly if i in (1, 2) else None, weights=[blend(bones, p[5]) for p in path])


def collar(bone, centre, tones, w=0.56, d=0.45):
    """The valve collar: one band with a rolled rim top and bottom, a hinge lug on each side and the valve boss
    in front (a dark flange, a bright hub)."""
    c = Vector(centre)
    rows = ((-0.22, 0.86), (-0.19, 1.0), (-0.13, 1.0), (-0.1, 0.92), (0.1, 0.9), (0.13, 0.98), (0.19, 0.98), (0.22, 0.84))
    S.loft(bone, tones, [(c + S.Y * h, w * k, d * k) for h, k in rows], sides=12, axis=S.Y)
    for s in (-1, 1):
        S.box(bone, tones[1], c + S.X * (s * w * 0.97), (0.18, 0.3, 0.24), bevel=0.04)
    front = c + S.Z * (d * 0.86)
    S.lathe(bone, tones[2], front, front + S.Z * 0.2, [(0.2, 0.0), (0.25, 0.3), (0.25, 0.75), (0.19, 1.0)], sides=8)
    S.lathe(bone, tones[0], front, front + S.Z * 0.2, [(0.13, 0.9), (0.13, 1.2), (0.07, 1.42)], sides=8)


def curve(pts, i, t):
    p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
    return 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)


def neck(bone, root, pts, radii, tones, sink=0.24, steps=3):
    """One soft skin from inside the collar (on `root`) through the three neck bones to the head base: every bend
    is shared by the two bones that meet there, so it folds without a gap."""
    pts = [Vector(p) for p in pts]
    sections = [(pts[0] + (pts[0] - pts[1]).normalized() * sink, radii[0] * 1.05, radii[0] * 1.05)]
    weights = [{root: 1.0}]
    names = [root] + [f"{bone}.{i + 1}" for i in range(3)]
    for i in range(3):
        for j in range(steps):
            f = j / steps
            r = radii[i] + (radii[i + 1] - radii[i]) * f
            sections.append((curve(pts, i, f), r, r * 0.95))
            near = 0.5 - 1.1 * f if f < 0.4 else 0.0            # share of the bone before this one
            far = 1.1 * f - 0.6 if f > 0.6 and i < 2 else 0.0   # and of the one after
            w = {names[i + 1]: 1.0 - near - far}
            if near:
                w[names[i]] = near
            if far:
                w[names[i + 2]] = far
            weights.append(w)
    end = pts[3] + (pts[3] - pts[2]).normalized() * 0.04
    sections.append((end, radii[3], radii[3] * 0.95))
    weights.append({names[3]: 1.0})
    return S.sweep(names[1], tones, sections, side=S.X, sides=8, weights=weights)


def head(bone, p, k, tones):
    """A wedge skull wider than its neck under a brow ridge, a dropped lower jaw, the glowing maw between them
    (inside a dark upper lip and the jaw's rim, fangs across it), small eyes under the brow, three swept crest blades.
    k scales it; tones = {skull: (top, side, under), jaw, rim, maw: (top, side, under), fang, eye, crest, brow}."""
    p = Vector(p)
    f = Vector((0, -0.1, 1)).normalized()
    up = Vector((0, 1, 0.1)).normalized()

    def at(t, h=0.0, w=0.0):
        return p + f * (t * k) + up * (h * k) + S.X * (w * k)

    def sec(t, h, w, a, b):
        return (at(t, h), w * k, a * k, b * k)
    kw = {"axis": f, "side": S.X, "front": up}
    S.hull(bone, tones["skull"], S.ball(at(-0.02, 0.02), (0.21 * k, 0.2 * k, 0.24 * k), n=14))     # the occiput the neck sinks into
    S.loft(bone, tones["skull"], [sec(-0.16, 0.03, 0.15, 0.12, 0.1), sec(0.02, 0.06, 0.23, 0.17, 0.11), sec(0.28, 0.07, 0.21, 0.14, 0.09),
                                  sec(0.5, 0.07, 0.15, 0.09, 0.07), sec(0.72, 0.06, 0.11, 0.07, 0.06), sec(0.8, 0.04, 0.06, 0.03, 0.03)],
           sides=8, **kw)
    S.loft(bone, tones["jaw"], [sec(-0.12, -0.18, 0.2, 0.05, 0.08), sec(0.22, -0.32, 0.25, 0.05, 0.08), sec(0.62, -0.43, 0.2, 0.05, 0.06),
                                sec(0.86, -0.47, 0.1, 0.03, 0.04)], sides=6, side=S.X, front=up)   # the lower jaw, dropped open
    S.hull(bone, tones["rim"], [at(t, h, s * w) for s in (-1, 1) for t, h, w in
                                ((0.06, 0.03, 0.24), (0.06, -0.06, 0.235), (0.5, 0.03, 0.17), (0.5, -0.03, 0.17),
                                 (0.82, 0.03, 0.07), (0.82, -0.01, 0.07))])                        # the upper lip: a dark rim over the maw
    S.hull(bone, tones["maw"], [at(t, h, s * w) for s in (-1, 1) for t, h, w in
                                ((0.04, -0.04, 0.2), (0.04, -0.2, 0.2), (0.3, -0.03, 0.2), (0.24, -0.31, 0.22), (0.76, 0.0, 0.07),
                                 (0.62, -0.42, 0.17), (0.82, -0.45, 0.07))])                         # the maw: glowing inside the jaws
    S.hull(bone, tones["brow"], [at(t, h, s * w) for s in (-1, 1) for t, h, w in
                                 ((0.12, 0.16, 0.27), (0.42, 0.14, 0.2), (0.08, 0.23, 0.15), (0.5, 0.16, 0.08), (-0.02, 0.2, 0.23))])
    for s in (-1, 1):
        S.box(bone, tones["eye"], at(0.26, 0.09, s * 0.2), (0.12 * k, 0.09 * k, 0.19 * k), bevel=0.02,
              axes=(S.X, up, (f + S.X * (-s * 0.3)).normalized()))
        S.loft(bone, tones["fang"], [(at(0.66, -0.01, s * 0.1), 0.06 * k), (at(0.7, -0.26, s * 0.1), 0.0)], sides=4)   # fangs
        S.loft(bone, tones["fang"], [(at(0.48, -0.38, s * 0.17), 0.055 * k), (at(0.45, -0.17, s * 0.17), 0.0)], sides=4)
        S.loft(bone, tones["crest"], [(at(0.06, 0.12, s * 0.17), 0.1 * k, 0.08 * k), (at(-0.14, 0.13, s * 0.23), 0.1 * k, 0.08 * k),
                                      (at(-0.36, 0.14, s * 0.26), 0.0, 0.0)], sides=4, shape="point", side=S.X, front=f)
    S.loft(bone, tones["crest"], [(at(0.2, 0.16), 0.07 * k, 0.1 * k), (at(-0.08, 0.25), 0.1 * k, 0.2 * k), (at(-0.3, 0.3), 0.07 * k, 0.13 * k),
                                  (at(-0.54, 0.33), 0.0, 0.0)], sides=4, shape="point", side=S.X, front=f)   # the horn fin


def make():
    body_skin(coil_path(), BODY, "belly")
    collar("spine.4", (0, 1.14, -0.05), BRASS)
    for bone, pts in NECKS:
        neck(bone, "spine.4", pts, NECK_R, BODY)
        head(f"{bone}.3", pts[3], 1.1, HEAD)


def joints():
    out = {
        "spine.1": ((0, 0.3, -0.6), (0, 0.3, -0.3)), "spine.2": ((0, 0.35, -0.3), (0, 0.6, -0.1)),
        "spine.3": ((0, 0.6, -0.1), (0, 1.0, -0.05)), "spine.4": ((0, 1.0, -0.05), (0, 1.15, -0.05)),
    }
    for bone, pts in NECKS:
        for i in range(3):
            out[f"{bone}.{i + 1}"] = (pts[i], pts[i + 1])
    return out


H.build("n01R", "hydra", PALETTE, make, joints())
