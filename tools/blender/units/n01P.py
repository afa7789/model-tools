"""Ancient Hydra (n01P), hydra family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01P.py OUT_ID=n01P-v2 tools/blender/hand_review.sh n01P hydra

Skeleton, joints and neck paths are the original's (tools/blender/units/n01P.py), unchanged. One skin per bone:
the trunk is three lofts sharing their end sections (dark teal, lighter top, tan belly by facet), each neck three
tapered links with a ball on every bend, split lengthwise into a brown nape and a tan throat, each head a wedge
skull in a LIGHTER teal than the body with an open tan jaw. Value ladder: body dark, necks light, heads middle.
The family has no leg or head bones: legs ride the spine bones, each head rides its neck's last bone.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "teal": 0x2A5C62, "teal_lt": 0x33696C, "teal_dk": 0x1F454D, "belly": 0xB39A7A,
    "head": 0x4FA59C, "head_lt": 0x74C6B8, "head_dk": 0x3A8280,
    "brown": 0xA9744C, "tan": 0xEFD9AE, "orange": 0xF07A28, "orange_dk": 0xC85A22,
    "lime": 0xB8D44A, "magenta": 0xA33B7E, "cyan": 0x50E4F4, "cream": 0xF6E8C8,
}
BODY = ("teal_lt", "teal", "belly")
LEG = ("teal", "teal_dk", "teal_dk")
HEAD = ("head_lt", "head", "head_dk")
FRILL = ("orange", "orange", "orange_dk")

# necks: (side, four points: base, bend, bend, head base) -- one segment per neck bone
NECKS = (
    (1, "neck1", ((0.35, 0.95, 0.1), (0.95, 1.4, 0.45), (1.4, 1.7, 0.85), (1.55, 1.7, 1.25))),
    (0, "neck2", ((0.0, 0.95, 0.05), (0.0, 1.9, -0.3), (0.0, 2.9, -0.45), (0.0, 3.3, -0.1))),
    (-1, "neck3", ((-0.35, 0.95, 0.1), (-0.9, 1.65, 0.2), (-1.35, 2.35, 0.35), (-1.5, 2.5, 0.7))),
)
NECK_R = ((0.33, 0.31), (0.29, 0.27), (0.26, 0.24), (0.23, 0.21))
THROAT = Vector((0, -0.6, 1))        # where a neck's tan underside faces: forward and down

# the trunk, tail to chest: (z, centre height, half width, half height up, half height down)
TRUNK = ((-1.55, 0.70, 0.36, 0.30, 0.24), (-0.95, 0.77, 0.56, 0.42, 0.34), (-0.4, 0.79, 0.66, 0.47, 0.40),
         (0.2, 0.78, 0.60, 0.44, 0.40), (0.52, 0.76, 0.40, 0.32, 0.30))
RIBS = [(1.0, 0.0), (0.86, 0.5), (0.5, 0.9), (0.0, 1.0), (-0.5, 0.9), (-0.86, 0.5), (-1.0, 0.0), (-0.8, -0.62),
        (-0.36, -1.0), (0.36, -1.0), (0.8, -0.62)]          # a flat belly, a round back
STAR = [((1.0 if i % 2 else 0.8) * math.cos(i * math.pi / 7), (1.0 if i % 2 else 0.8) * math.sin(i * math.pi / 7))
        for i in range(14)]                                   # the frill's folds


def ring(i):
    z, y, w, up, down = TRUNK[i]
    return ((0, y, z), w, up, down)


def trunk():
    kw = {"axis": S.Z, "side": S.X, "front": S.Y, "outline": RIBS}
    S.loft("spine.2", BODY, [ring(0), ring(1)], **kw)
    S.loft("spine.3", BODY, [ring(1), ring(2)], **kw)
    S.loft("spine.4", BODY, [ring(2), ring(3), ring(4)], **kw)
    S.loft("spine.1", BODY, [((0, 0.70, -1.5), 0.37, 0.31, 0.25), ((0, 0.66, -1.8), 0.25, 0.22, 0.17),
                             ((0, 0.62, -2.08), 0.13, 0.12, 0.09), ((0, 0.6, -2.32), 0.0, 0.0, 0.0)], **kw)
    # the lime breast plate: one shield let into the chest between the forelegs
    S.hull("spine.4", "lime", [(s * x, y, z) for s in (-1, 1) for x, y, z in
                               ((0.36, 0.84, 0.5), (0.42, 0.62, 0.56), (0.26, 0.4, 0.5), (0.0, 0.36, 0.5), (0.0, 0.62, 0.66),
                                (0.3, 0.6, 0.36))])


def frill():
    """The orange collar: one folded cone over the shoulders that the three necks rise out of."""
    a, b = Vector((0, 0.68, -0.1)), Vector((0, 1.42, 0.06))
    S.loft("spine.4", FRILL, [(a, 1.02, 0.62, 0.6), (a.lerp(b, 0.15), 1.08, 0.66, 0.64), (a.lerp(b, 0.85), 0.8, 0.48, 0.46),
                              (b, 0.66, 0.38, 0.38),
                              (a.lerp(b, 1.5), 0.0, 0.0, 0.0)], axis=b - a, side=S.X, front=S.Z, outline=STAR)


def fins():
    """Four swept dorsal plates, croup to tail: dark at the root, bright at the tip."""
    for bone, z, y, h in (("spine.3", -0.62, 1.16, 0.72), ("spine.2", -1.08, 1.08, 0.62), ("spine.2", -1.5, 0.92, 0.5),
                          ("spine.1", -1.88, 0.8, 0.38)):
        fin = S.profile(bone, "teal_dk", [(0.26, 0.0), (-0.3, 0.0), (-0.42, h), (-0.12, h * 0.62)], 0.2 + h * 0.1,
                        origin=(0, y, z), u=S.Z, v=S.Y, bevel=0.03)
        S.split(fin, (0, y + h * 0.42, z), (0, 1, 0.25), tone="orange")


def paw(bone, s, x, z):
    S.hull(bone, "teal_dk", [(s * (x + o * w), y, z + dz) for o in (-1, 1) for w, y, dz in
                             ((0.17, 0.0, -0.16), (0.14, 0.24, -0.1), (0.26, 0.0, 0.26), (0.2, 0.2, 0.18), (0.13, 0.3, 0.02))])
    for k in (-1, 0, 1):        # three thick claws, splayed
        S.loft(bone, "cream", [((s * (x + k * 0.17), 0.09, z + 0.2), 0.085), ((s * (x + k * 0.26), 0.03, z + 0.56), 0.0)], sides=4)


def leg(bone, s, hip, knee, ankle, r):
    hip, knee, ankle = (Vector(S.mirror(p, s)) for p in (hip, knee, ankle))
    S.hull(bone, LEG, S.ball(hip, (r * 1.05, r * 1.25, r * 1.3), n=16))         # the shoulder / haunch, sunk in the trunk
    S.limb(bone, LEG, hip, knee, r, r * 0.78, swell=1.1)
    S.joint(bone, "teal_dk", knee, r * 0.78, r * 0.72, grow=1.1)
    S.limb(bone, "teal_dk", knee, ankle + Vector((0, -0.08, 0)), r * 0.72, r * 0.58)
    paw(bone, s, abs(ankle.x), ankle.z)


def throat(d):
    t = THROAT - d * d.dot(THROAT)
    return t.normalized()


def neck(side, bone, pts):
    pts = [Vector(p) for p in pts]
    runs = [(b - a).normalized() for a, b in zip(pts, pts[1:])]
    for i in range(3):
        a, b, d, name = pts[i], pts[i + 1], runs[i], f"{bone}.{i + 1}"
        t = throat(d)
        link = S.limb(name, "brown", a - d * 0.03, b + d * 0.03, NECK_R[i], NECK_R[i + 1], sides=8, front=t)
        S.split(link, a.lerp(b, 0.5) - t * 0.04, t, tone="tan")
        if i:               # a ball on the bend, toned as the links
            tj = (t + throat(runs[i - 1])).normalized()
            ball = S.joint(name, "brown", a, NECK_R[i][0], NECK_R[i][0], grow=1.06)
            S.split(ball, a - tj * 0.04, tj, tone="tan")
    head(f"{bone}.3", pts[3], 1.0 if side else 1.3)


def head(bone, p, k):
    """A wedge skull, wider than its neck, over an open jaw. k: the centre head and its crown are larger."""
    f = Vector((0, -0.12, 1)).normalized()
    up = Vector((0, 1, 0.12)).normalized()

    def at(t, h=0.0, w=0.0):
        return p + f * (t * k) + up * (h * k) + S.X * (w * k)

    def sec(t, h, w, a, b):
        return (at(t, h), w * k, a * k, b * k)
    kw = {"axis": f, "side": S.X, "front": up}
    S.hull(bone, HEAD, S.ball(at(-0.02), (0.3 * k, 0.26 * k, 0.3 * k), n=14))                 # the occiput the neck sinks into
    S.loft(bone, HEAD, [sec(-0.22, 0.02, 0.2, 0.14, 0.12), sec(0.0, 0.04, 0.4, 0.24, 0.14), sec(0.32, 0.04, 0.38, 0.22, 0.12),
                        sec(0.7, 0.0, 0.24, 0.15, 0.1), sec(1.0, -0.03, 0.17, 0.09, 0.08), sec(1.08, -0.05, 0.1, 0.04, 0.04)],
           sides=8, **kw)
    S.loft(bone, "tan", [sec(-0.1, -0.16, 0.3, 0.1, 0.12), sec(0.3, -0.3, 0.3, 0.08, 0.14), sec(0.92, -0.5, 0.15, 0.06, 0.08)],
           sides=6, side=S.X, front=up)                                                        # the lower jaw, dropped open
    S.loft(bone, "magenta", [sec(0.0, -0.08, 0.24, 0.08, 0.1), sec(0.8, -0.22, 0.11, 0.12, 0.2)], sides=4, shape="rect", **kw)
    S.loft(bone, "orange", [(at(0.34, 0.1), 0.1 * k, 0.1 * k), (at(0.08, 0.2), 0.15 * k, 0.3 * k), (at(-0.3, 0.38), 0.1 * k, 0.2 * k),
                            (at(-0.66, 0.52), 0.0, 0.0)], sides=4, shape="point", side=S.X, front=f)   # the horn fin, swept back
    for s in (-1, 1):
        S.box(bone, "cyan", at(0.42, 0.17, s * 0.27), (0.17 * k, 0.15 * k, 0.3 * k), bevel=0.03,
              axes=(S.X, up, (f + S.X * (-s * 0.35)).normalized()))
        S.loft(bone, "cream", [(at(0.86, -0.06, s * 0.14), 0.07 * k), (at(0.9, -0.36, s * 0.14), 0.0)], sides=4)


def make():
    trunk()
    frill()
    fins()
    for s in (-1, 1):
        leg("spine.4", s, (0.52, 0.8, -0.2), (0.74, 0.46, -0.1), (0.68, 0.2, 0.02), 0.3)
        leg("spine.2", s, (0.48, 0.78, -1.2), (0.74, 0.5, -1.02), (0.66, 0.2, -1.22), 0.32)
    for n in NECKS:
        neck(*n)


def joints():
    out = {
        "spine.1": ((0, 0.7, -1.75), (0, 0.7, -1.5)), "spine.2": ((0, 0.7, -1.5), (0, 0.75, -0.95)),
        "spine.3": ((0, 0.75, -0.95), (0, 0.8, -0.4)), "spine.4": ((0, 0.8, -0.4), (0, 0.85, 0.2)),
    }
    for _, bone, pts in NECKS:
        for i in range(3):
            out[f"{bone}.{i + 1}"] = (pts[i], pts[i + 1])
    return out


H.build("n01P", "hydra", PALETTE, make, joints())
