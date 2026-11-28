"""Hydra (n01Q), hydra family: a coiled black serpent with three necks, measured on
artifacts/model-sheets/refs/n01Q/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01Q.py -- <out.glb>

Scale read off the profile: 200 px per metre, coil centre at z=0, ground at y=0. The coil is a spiral of
frusta on spine.1/spine.2, the chest column on spine.3/4, each head rides its neck's last bone.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

# match camera: dark-teal body (the tone keeps its old name), cream-teal neck fronts, a brass valve ring per neck
PALETTE = {"black": 0x235052, "black_lt": 0x2F6664, "teal": 0x74B8A8, "cyan": 0x34EAD2, "grey": 0x9FC2B0,
           "cream": 0xBFE2CC, "brass": 0xCFA03A, "brass_dk": 0x8F6A22}

# (x of the neck, four points: base, bend, bend, head base): a fan, the middle neck tall, the left one out and
# level, the right one out, low and far forward, so the match camera counts three heads from either side
NECKS = (
    ("neck1", ((0.46, 1.25, -0.1), (0.72, 1.58, -0.06), (0.9, 1.78, 0.14), (0.96, 1.72, 0.58))),
    ("neck2", ((0.0, 1.25, -0.1), (0.0, 1.7, -0.2), (0.0, 2.1, -0.12), (0.0, 2.15, 0.28))),
    ("neck3", ((-0.46, 1.25, -0.1), (-0.7, 1.46, 0.0), (-0.88, 1.5, 0.3), (-0.96, 1.36, 0.74))),
)
NECK_R = ((0.2, 0.19), (0.17, 0.16), (0.15, 0.14), (0.14, 0.13))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b, k=1.0):
    return tuple(x + k * y for x, y in zip(a, b))


def unit(v):
    n = math.sqrt(sum(x * x for x in v))
    return tuple(x / n for x in v)


def coil():
    """A spiral of fat segments winding inwards, the tail tip flicking up at the back."""
    steps = 14
    prev = None
    for i in range(steps + 1):
        t = i / steps
        a = math.radians(200 + 400 * t)
        rad = 0.62 - 0.3 * t
        p = (rad * math.sin(a), 0.27 + 0.3 * t + (0.35 * t ** 4), rad * math.cos(a) - 0.0)
        r = 0.31 - 0.15 * t ** 1.5
        if prev:
            bone = "spine.1" if i <= 8 else "spine.2"
            q = add(p, unit(sub(p, prev[0])), 0.05)
            H.frustum(bone, "black", prev[0], q, (prev[1], prev[1] * 0.95), (r, r * 0.95))
        prev = (p, r)


def column():
    H.frustum("spine.2", "black", (0, 0.45, -0.12), (0, 0.8, -0.14), (0.4, 0.34), (0.36, 0.32))
    H.frustum("spine.3", "black", (0, 0.75, -0.14), (0, 1.1, -0.12), (0.36, 0.32), (0.32, 0.28))
    H.frustum("spine.4", "black", (0, 1.05, -0.12), (0, 1.35, -0.1), (0.32, 0.28), (0.34, 0.24))


def plates():
    for i, (y, w) in enumerate(((1.12, 0.17), (0.92, 0.15), (0.72, 0.13))):     # V of chest scales
        H.frustum("spine.3" if i else "spine.4", "teal", (0, y + 0.08, 0.14), (0, y - 0.1, 0.2), (w, 0.04), (w * 0.6, 0.05), sides=4)
    for y, z in ((1.15, -0.34), (0.95, -0.4), (0.75, -0.44), (0.55, -0.5)):         # back scales, a staircase
        H.frustum("spine.3", "teal", (0, y + 0.12, z + 0.04), (0, y - 0.08, z - 0.1), (0.2, 0.06), (0.14, 0.07), sides=4)
    for k in range(6):                                                              # plates on the coil
        a = math.radians(30 + k * 55)
        c = (0.62 * math.sin(a), 0.56, 0.62 * math.cos(a))
        d = (0.7 * math.sin(a), 0.4, 0.7 * math.cos(a))
        H.frustum("spine.1", "teal", c, d, (0.12, 0.05), (0.1, 0.06), sides=4)


def head(bone, p):
    f = unit((0.3 * (p[0] > 0) - 0.3 * (p[0] < 0), -0.2, 1))

    def at(t, h=0.0, w=0.0):
        return (p[0] + f[0] * t + w, p[1] + f[1] * t + h, p[2] + f[2] * t)
    H.frustum(bone, "black_lt", at(-0.05), at(0.3), (0.21, 0.18), (0.16, 0.13), sides=6)
    H.frustum(bone, "black_lt", at(0.25, 0.0), at(0.6, -0.03), (0.17, 0.12), (0.09, 0.07), sides=6)
    H.frustum(bone, "cyan", at(0.15, -0.1), at(0.55, -0.12), (0.12, 0.05), (0.07, 0.04), sides=4)
    H.frustum(bone, "grey", at(0.05, -0.15), at(0.52, -0.25), (0.15, 0.07), (0.08, 0.05), sides=4)
    H.frustum(bone, "teal", at(-0.05, 0.12), at(0.2, 0.2), (0.07, 0.05), (0.03, 0.03), sides=4)
    for sx in (-1, 1):
        H.frustum(bone, "cyan", at(0.12, 0.07, sx * 0.18), at(0.2, 0.07, sx * 0.18), (0.035, 0.035), (0.035, 0.035), sides=4)


def curve(pts, i, t):
    p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
    return tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
                 for a, b, c, d in zip(p0, p1, p2, p3))


def neck(bone, pts):
    for i in range(3):
        s = [curve(pts, i, t) for t in (0.0, 0.5, 1.0)]
        for j in range(2):
            ra, rb = (tuple(NECK_R[i][k] + (NECK_R[i + 1][k] - NECK_R[i][k]) * w for k in (0, 1)) for w in (j / 2, (j + 1) / 2))
            d = unit(sub(s[j + 1], s[j]))
            end = add(s[j + 1], d, 0.06)
            H.frustum(f"{bone}.{i + 1}", "black", s[j], end, ra, rb)
            front = (0, -0.06 * d[2], 0.06 * d[1])          # the belly side: forwards on the upright neck, down under the head
            # wraps the front and both flanks (the match camera sees the flanks), a dark strip stays down the back
            H.frustum(f"{bone}.{i + 1}", "cream", add(s[j], front), add(end, front),
                      (ra[0] * 1.1, ra[1]), (rb[0] * 1.1, rb[1]))
    d = unit(sub(pts[1], pts[0]))
    k = 0.3 if pts[0][0] == 0 else 0.08               # the middle ring sits higher: three rings, not one band
    a = add(pts[0], d, k)
    H.frustum(f"{bone}.1", "brass", a, add(a, d, 0.26), (0.3, 0.3), (0.28, 0.28), sides=8)                     # valve ring
    m = add(a, d, 0.13)
    H.frustum(f"{bone}.1", "brass_dk", add(m, (0, 0, 0.2)), add(m, (0, 0, 0.42)), (0.1, 0.1), (0.07, 0.07), sides=6)    # its valve stem
    head(f"{bone}.3", pts[3])


def make():
    coil()
    column()
    plates()
    for n in NECKS:
        neck(*n)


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
