"""Hydra (n01Q), hydra family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01Q.py OUT_ID=n01Q-v2 UNIT_HEIGHT=1.43 tools/blender/hand_review.sh n01Q hydra

The same serpent as the Lesser Hydra (n01R v2), the senior form: three necks in a fan instead of two, dark teal
instead of slate, a brass valve ring on each neck instead of one collar, cream neck fronts. Skeleton, joints, neck
points and the keyed walk / spell / death are the original's (tools/blender/units/n01Q.py), unchanged. The serpent
is ONE soft skin swept from the tail tip round the coil and up the chest column, which spreads into a shoulder the
three necks sink into; each neck is one soft skin across its three bones (cream front and flanks, a dark strip
down the back, painted on the skin); each head a wedge skull under a brow over a dropped jaw with the cyan maw
between them. The teal scales of the original are painted flat on the skin (chest, back, coil), not raised.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

# the original's dark teal, cream-teal, mid teal, brass and cyan, plus a light and a dark step of the large masses
PALETTE = {"black": 0x235052, "black_lt": 0x2F6664, "teal": 0x74B8A8, "cyan": 0x34EAD2, "grey": 0x9FC2B0,
           "cream": 0xBFE2CC, "brass": 0xCFA03A, "brass_dk": 0x8F6A22,
           "black_top": 0x295B5C, "black_dk": 0x1B4245, "brass_lt": 0xE0B248, "cyan_dk": 0x1FA898, "head_lt": 0x3A7572}
BODY = ("black_top", "black", "black_dk")
BRASS = ("brass_lt", "brass", "brass_dk")
HEAD = {"skull": ("head_lt", "black_lt", "black"), "jaw": "grey", "maw": "black_dk", "glow": ("cyan", "cyan", "cyan_dk"), "fang": "cream", "eye": "cyan",
        "crest": "teal", "brow": "black", "rim": "black"}

# (bone of the neck, four points: base, bend, bend, head base): a fan, the middle neck tall, the left one out and
# level, the right one out, low and far forward, so the match camera counts three heads from either side
NECKS = (
    ("neck1", ((0.46, 1.25, -0.1), (0.72, 1.58, -0.06), (0.9, 1.78, 0.14), (0.96, 1.72, 0.58))),
    ("neck2", ((0.0, 1.25, -0.1), (0.0, 1.7, -0.2), (0.0, 2.1, -0.12), (0.0, 2.15, 0.28))),
    ("neck3", ((-0.46, 1.25, -0.1), (-0.7, 1.46, 0.0), (-0.88, 1.5, 0.3), (-0.96, 1.36, 0.74))),
)
NECK_R = (0.22, 0.19, 0.17, 0.16)
SPLAY = 0.18                              # how far the side heads stand out past their bones
SPINE = ((0.0, "spine.1"), (0.44, "spine.1"), (0.6, "spine.2"), (0.8, "spine.2"), (0.9, "spine.3"), (0.95, "spine.3"),
         (1.0, "spine.4"))                # where along the body each spine bone holds the skin
STEPS = 36
# the teal scales, painted on the skin: (first band, last band, section edges), few, large and irregular
# the teal scales, painted on the skin: (first band, last band, section edges), few, large and irregular. Edges of
# the coil's section: 0 outer face, 1-2 belly (outer-lower), 3-4 under, 5-7 inner, 8 top, 9 outer-top
SCALES = ((4, 7, (8, 9)), (9, 13, (8, 9)), (16, 19, (8, 9)), (21, 24, (8, 9)), (26, 27, (8, 9)),    # along the coil's top
          (30, 31, (6, 7)), (33, 35, (6, 7)),                            # down the back of the column
          (29, 30, (1, 2)), (32, 35, (1, 2)))                            # the chest
GROOVE = 15                               # bands of the lower turn: its inner face is the dark gap under the upper turn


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


def coil_path(steps=STEPS, turn=880.0, rad=(0.72, 0.64, 0.37), r=0.3, top=1.3, centre_z=-0.1, shoulder=0.64, lean=(0.1, -0.2), flat=0.82):
    """The serpent, tail tip to the top of the chest column: [(centre, belly direction, half width, reach to the
    belly, reach to the back, t)]. A wide turn on the ground, a tighter one lying on it, then the inner end turns
    in and rises as the column (the upper turn sits `lean` (x, z) off the lower one's centre and tilted; the section is `flat`, wider than deep), which spreads to `shoulder` (half width) where the necks root."""
    out = []
    up = Vector((0, 1, 0))
    base, lift = r * flat * 0.94, r * 1.2
    for i in range(steps + 1):
        t = i / steps
        a = math.radians(150 + turn * t)
        spiral = rad[0] + (rad[1] - rad[0]) * min(t / 0.42, 1.0) + (rad[2] - rad[1]) * smooth((t - 0.42) / 0.16)
        spiral *= 1 + 0.09 * math.sin(2 * a + 0.7)                 # not a turned disc: each turn a loose oval
        spiral *= 1 - smooth((t - 0.78) / 0.14)                    # the inner end turns in under the column
        tip = max(0.0, 1 - t / 0.22)                               # the tail tip: thin, flicked up and outward
        out_dir = Vector((math.sin(a), 0, math.cos(a)))
        y = max(base * (1 - tip) ** 0.6, 0.07) + lift * smooth((t - 0.3) / 0.3) + (top - base - lift) * smooth((t - 0.78) / 0.22) + 0.6 * tip ** 2
        y += 0.06 * math.sin(a + 1.0) * smooth((t - 0.34) / 0.2) * (1 - smooth((t - 0.74) / 0.1))    # the upper turn lies tilted
        c = out_dir * (spiral + 0.42 * tip ** 1.5) + up * y + Vector((lean[0], 0, lean[1])) * (smooth((t - 0.3) / 0.3) - smooth((t - 0.7) / 0.25)) + Vector((0, 0, centre_z * smooth((t - 0.7) / 0.25)))
        k = smooth((t - 0.8) / 0.14)                               # 0 on the coil, 1 on the column
        belly = (out_dir - up * 0.55).lerp(Vector((0, -0.1, 1)), k).normalized()
        w = r * (1 - tip) ** 0.6 * (1.12 + 0.13 * k) + (shoulder - r * 1.25) * smooth((t - 0.86) / 0.09)
        w *= 1 - 0.25 * smooth((t - 0.92) / 0.08)                  # the shoulder rolls in at the top
        d = r * (1 - tip) ** 0.6 * (flat + (1.12 - flat) * k) * (1 - 0.3 * smooth((t - 0.92) / 0.08))
        out.append((c, belly, w, d, d, t))
    return out


def body_skin(path, tones, belly, scale, scales=SCALES, groove=GROOVE, bones=SPINE):
    """One soft skin through coil_path's samples: lighter top, dark side, darker under by facet, the outer-lower
    facet of the ten-sided section in the `belly` tone on the coil, the lower turn's inner face dark, and the `scales` (band
    range, section edges) in the `scale` tone."""
    column = next(k for k, p in enumerate(path) if p[5] > 0.8)

    def paint(k, i):
        if any(a <= k <= b and i in edges for a, b, edges in scales):
            return scale
        if k < groove and i in (5, 6, 7):
            return tones[2]
        return belly if k < column and i == 1 else None     # one broad band low on the outer face
    return S.sweep(bones[0][1], tones, [(c, w, f, b) for c, _, w, f, b, _ in path], fronts=[p[1] for p in path],
                   sides=10, paint=paint, weights=[blend(bones, p[5]) for p in path])


def valve_ring(bone, centre, along, tones, r=0.37, h=0.32):
    """A brass valve ring round a neck: one band with a rolled rim at each end and the valve boss in front (a brass
    flange, a dark stem)."""
    c, d = Vector(centre), Vector(along).normalized()
    rows = ((0.0, 0.88), (0.1, 1.0), (0.3, 1.0), (0.4, 0.9), (0.6, 0.9), (0.7, 1.0), (0.9, 1.0), (1.0, 0.86))
    S.loft(bone, tones, [(c + d * (h * t), r * k, r * k) for t, k in rows], sides=10, axis=d)
    m = c + d * (h * 0.5)
    front = m + S.Z * (r * 0.8)
    S.lathe(bone, tones[1], front, front + S.Z * 0.17, [(0.12, 0.0), (0.13, 0.4), (0.12, 1.0)], sides=6)
    S.lathe(bone, tones[2], front, front + S.Z * 0.17, [(0.08, 0.9), (0.08, 1.15), (0.05, 1.3)], sides=6)


def curve(pts, i, t):
    p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
    return 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)


def neck(bone, root, pts, radii, tones, front, dark=(11, 0, 1), sink=0.24, steps=3):
    """One soft skin from inside the shoulder (on `root`) through the three neck bones to the head base: every bend
    is shared by the two bones that meet there, so it folds without a gap. Its section edges `dark` (the strip
    down the back) keep `tones`; the front and both flanks are painted `front`."""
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
    cs = [s[0] for s in sections]
    backs = []                                                  # the back of the neck: behind it upright, on top under the head
    for a, b in zip([cs[0]] + cs[:-1], cs[1:] + [cs[-1]]):
        d = (b - a).normalized()
        backs.append(Vector((0, d.z, -d.y)))
    return S.sweep(names[1], tones, sections, fronts=backs, sides=12, weights=weights,
                   paint=lambda _, i: None if i in dark else front)


def head(bone, p, k, tones, toward=(0, -0.1, 1), gape=0.45):
    """A wedge skull wider than its neck under a brow ridge, a dropped lower jaw, the glowing maw between them
    (inside a dark upper lip and the jaw's rim, fangs across it), small eyes under the brow, one swept crest fin.
    k scales it, `toward` aims it; tones = {skull: (top, side, under), jaw, rim, maw, glow: (top, side, under), fang,
    eye, crest, brow}."""
    p = Vector(p)
    f = Vector(toward).normalized()
    x = S.Y.cross(f).normalized()
    up = f.cross(x)

    def at(t, h=0.0, w=0.0):
        return p + f * (t * k) + up * (h * k) + x * (w * k)

    def sec(t, h, w, a, b):
        return (at(t, h), w * k, a * k, b * k)

    def low(h):                                                  # a height on the lower jaw: `gape` 1 drops it wide open
        return -0.1 + (h + 0.1) * gape
    kw = {"axis": f, "side": x, "front": up}
    S.hull(bone, tones["skull"], S.ball(at(-0.02, 0.02), (0.21 * k, 0.2 * k, 0.24 * k), n=14))     # the occiput the neck sinks into
    S.loft(bone, tones["skull"], [sec(-0.16, 0.03, 0.15, 0.12, 0.1), sec(0.02, 0.06, 0.23, 0.17, 0.11), sec(0.28, 0.07, 0.21, 0.14, 0.09),
                                  sec(0.5, 0.07, 0.15, 0.09, 0.07), sec(0.72, 0.06, 0.11, 0.07, 0.06), sec(0.8, 0.04, 0.06, 0.03, 0.03)],
           sides=8, **kw)
    S.loft(bone, tones["jaw"], [sec(-0.12, low(-0.18), 0.2, 0.05, 0.08), sec(0.22, low(-0.32), 0.25, 0.05, 0.08), sec(0.62, low(-0.43), 0.2, 0.05, 0.06),
                                sec(0.86, low(-0.47), 0.1, 0.03, 0.04)], sides=6, side=x, front=up)   # the lower jaw, dropped open
    S.hull(bone, tones["rim"], [at(t, h, s * w) for s in (-1, 1) for t, h, w in
                                ((0.06, 0.03, 0.24), (0.06, -0.06, 0.235), (0.5, 0.03, 0.17), (0.5, -0.03, 0.17),
                                 (0.82, 0.03, 0.07), (0.82, -0.01, 0.07))])                        # the upper lip: a dark rim over the maw
    S.hull(bone, tones["maw"], [at(t, h, s * w) for s in (-1, 1) for t, h, w in
                                ((0.04, -0.04, 0.2), (0.04, low(-0.2), 0.2), (0.3, -0.03, 0.2), (0.24, low(-0.31), 0.22), (0.76, 0.0, 0.07),
                                 (0.62, low(-0.42), 0.17), (0.82, low(-0.45), 0.07))])                         # the maw: dark inside the jaws
    S.hull(bone, tones["glow"], [at(t, h, s * w) for s in (-1, 1) for t, h, w in
                                 ((0.64, -0.02, 0.125), (0.6, low(-0.41), 0.185), (0.76, 0.0, 0.08), (0.66, low(-0.42), 0.175),
                                  (0.82, low(-0.45), 0.08))])                                        # its glow, small, at the front
    S.hull(bone, tones["brow"], [at(t, h, s * w) for s in (-1, 1) for t, h, w in
                                 ((0.12, 0.16, 0.27), (0.42, 0.14, 0.2), (0.08, 0.23, 0.15), (0.5, 0.16, 0.08), (-0.02, 0.2, 0.23))])
    for s in (-1, 1):
        S.box(bone, tones["eye"], at(0.26, 0.09, s * 0.2), (0.09 * k, 0.07 * k, 0.11 * k), bevel=0.02,
              axes=(x, up, (f + x * (-s * 0.3)).normalized()))
        S.loft(bone, tones["fang"], [(at(0.66, -0.01, s * 0.1), 0.06 * k), (at(0.7, low(-0.26) - 0.04, s * 0.1), 0.0)], sides=4)   # fangs
        S.loft(bone, tones["fang"], [(at(0.48, low(-0.38), s * 0.17), 0.055 * k), (at(0.45, low(-0.38) + 0.17, s * 0.17), 0.0)], sides=4)
    S.loft(bone, tones["crest"], [(at(0.24, 0.15), 0.08 * k, 0.09 * k), (at(0.0, 0.24), 0.13 * k, 0.17 * k), (at(-0.24, 0.28), 0.09 * k, 0.12 * k),
                                  (at(-0.44, 0.3), 0.0, 0.0)], sides=4, shape="point", side=x, front=f)   # the crest fin


def make():
    body_skin(coil_path(), BODY, "cream", "teal")
    for bone, pts in NECKS:
        side = (pts[0][0] > 0) - (pts[0][0] < 0)
        pts = [Vector(q) + S.X * (side * SPLAY * i / 3) for i, q in enumerate(pts)]   # the skin fans wider than the bones
        neck(bone, "spine.4", pts, NECK_R, BODY, "cream")
        a, b = pts[0], pts[1]
        d = (b - a).normalized()
        valve_ring(f"{bone}.1", a + d * (0.3 if pts[0][0] == 0 else 0.08), d, BRASS)   # the middle ring sits higher: three rings, not one band
        head(f"{bone}.3", pts[3], 0.92, HEAD, (0.42 * side, -0.2, 1))


def joints():
    out = {
        "spine.1": ((0, 0.3, -0.6), (0, 0.3, -0.3)), "spine.2": ((0, 0.35, -0.3), (0, 0.6, -0.2)),
        "spine.3": ((0, 0.6, -0.2), (0, 1.0, -0.15)), "spine.4": ((0, 1.0, -0.15), (0, 1.3, -0.1)),
    }
    for bone, pts in NECKS:
        for i in range(3):
            out[f"{bone}.{i + 1}"] = (pts[i], pts[i + 1])
    return out


# ---------------------------------------------------------------- andar e morte (unit_keys)
# O andar da familia so balancava os pescocos de leve: aqui a espiral e a coluna serpenteiam com amplitude legivel na
# camera de partida (giro/rolo/avanco da base, contragiro na coluna e balanco defasado dos tres pescocos).
def slither(f, first, last, _hit):
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, c2 = math.sin(a), math.cos(2 * a)
    return {
        "root": (5 * math.sin(2 * a), 22 * s, 10 * math.sin(a + 0.4), 0.14 * s, 0.09 * (1 - c2) / 2, 0.10 * c2),
        "spine.1": (8 * math.sin(2 * a + 0.8), -12 * math.sin(a + 0.4), 0),
        "spine.2": (0, -16 * math.sin(a + 0.3), -10 * math.sin(a + 0.8)),
        "spine.3": (0, -8 * math.sin(a + 0.7), -8 * math.sin(a + 1.2)),
        "spine.4": (8 * math.sin(2 * a + 1.2), 6 * math.sin(a + 1.2), 0),
        "neck1.1": (10 * math.sin(a), 16 * math.sin(a + 0.6), 0),
        "neck2.1": (12 * math.sin(a + 2.1), 16 * math.sin(a + 2.6), 0),
        "neck3.1": (10 * math.sin(a + 4.2), 16 * math.sin(a + 4.8), 0),
    }, {}


def _hydra_roar(f, first, last, _hit):
    """Rugido das tres cabecas (spell): ergue a coluna e TODOS os tres pescocos bem altos e abertos em leque para
    fora (nunca deixando os dois laterais caidos contra a espiral)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.14, (-0.16,)), (0.36, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine.3": sc(-12.0, 0.0, 0.0),
        "spine.4": sc(-14.0, 0.0, 0.0),
        "neck1.1": sc(-34.0, 28.0, 16.0), "neck1.2": sc(-16.0, 10.0, 8.0), "neck1.3": sc(14.0, 0.0, 0.0),
        "neck2.1": sc(-38.0, 0.0, 0.0), "neck2.2": sc(-18.0, 0.0, 0.0), "neck2.3": sc(16.0, 0.0, 0.0),
        "neck3.1": sc(-34.0, -28.0, -16.0), "neck3.2": sc(-16.0, -10.0, -8.0), "neck3.3": sc(14.0, 0.0, 0.0),
    }, {}


def _death_pose(f, first, last, _hit):
    """Queda suave da hidra: mantem a base espiralada PLANA em y=0 (inclinacao <= 8 deg, sem empinar 55 deg nem
    saltar em f3->f4) enquanto a coluna e TODOS os tres pescocos desabam espalhados no chao."""
    t = (f - first) / max(last - first, 1)
    k = K.ease([(0.0, (0.0,)), (0.12, (-0.12,)), (0.44, (0.62,)), (0.76, (1.0,)), (1.0, (1.0,))], t)[0]
    w = max(0.0, k)
    sc = lambda a, b, c: (a * k, b * k, c * k)       # noqa: E731
    return {
        "root": (6.0 * w, 8.0 * w, 5.0 * w, 0.0, 0.0, 0.14 * w),
        "spine.1": (4.0 * w, 0.0, 0.0),
        "spine.2": (18.0 * w, -4.0 * w, 0.0),
        "spine.3": (28.0 * w, 0.0, 0.0),
        "spine.4": (30.0 * w, 0.0, 0.0),
        "neck1.1": sc(38.0, 28.0, -22.0), "neck1.2": sc(28.0, 12.0, -10.0), "neck1.3": sc(14.0, 6.0, 0.0),
        "neck2.1": sc(46.0, -6.0, 0.0), "neck2.2": sc(32.0, -4.0, 0.0), "neck2.3": sc(18.0, 0.0, 0.0),
        "neck3.1": sc(34.0, -28.0, 22.0), "neck3.2": sc(26.0, -12.0, 10.0), "neck3.3": sc(14.0, -6.0, 0.0),
    }, {}


def _ground_death(arm):
    """Assenta o vertice mais baixo da malha em z=0 em cada quadro da morte para a hidra nem flutuar nem afundar."""
    import bpy
    act = bpy.data.actions.get("death")
    if not act:
        return
    body = next(o for o in bpy.data.objects if o.type == "MESH" and o.parent == arm)
    first, last = (int(round(v)) for v in act.frame_range)
    arm.animation_data.action = act
    pb = arm.pose.bones["root"]
    lifts = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        ev = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
        low = min((ev.matrix_world @ v.co).z for v in ev.data.vertices)
        lifts[f] = pb.location.copy()
        lifts[f].y -= low          # root aponta ao longo de +Z do Blender (eixo Y local da bone)
    for f, loc in lifts.items():
        pb.location = loc
        pb.keyframe_insert("location", frame=f)
    pb.location = (0.0, 0.0, 0.0)
    arm.animation_data.action = None


def animate(arm):
    necks = tuple(f"neck{n}.{i}" for n in (1, 2, 3) for i in (1, 2, 3))
    walk_bones = ("root", "spine.1", "spine.2", "spine.3", "spine.4", "neck1.1", "neck2.1", "neck3.1")
    spell_bones = ("spine.3", "spine.4", *necks)
    death_bones = ("root", "spine.1", "spine.2", "spine.3", "spine.4", *necks)
    K.overlay(arm, {
        "walk": (slither, walk_bones, True),
        "spell": (_hydra_roar, spell_bones),
        "death": (_death_pose, death_bones),
    })
    _ground_death(arm)


H.build("n01Q", "hydra", PALETTE, make, joints(), keyed=animate)
