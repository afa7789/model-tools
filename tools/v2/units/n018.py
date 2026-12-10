"""Polar Bear / Urso Polar (n018), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n018.py OUT_ID=n018-v2 tools/blender/hand_review.sh n018 quadruped

Same skeleton, joints, palette family and build call as tools/blender/units/n018.py. The middle of the chain Frost Wolf
(n017) -> Polar Bear -> Magnataur (n016): the wolf's animal of shaped masses toned by facet, the magnataur's barrel
section and ice-grey under tone. Construction: the trunk is ONE soft skin from rump over the shoulder hump to the neck
(white back, darker flank foot and belly); the harness (neck collar, girth, back strap, orange tag on the nape) is
bands of the same section grown proud of it; a leg is a shoulder / haunch loft that leaves the body side, a straight
thick shank and a dark paw with a toe pad and three claws; the head is a broad skull hull, a short grey muzzle, a
dark nose, sunk eyes and small round ears. Fur is clean: no tufts, the four ice flakes lie flat on the leg masses.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "fur": 0xE4ECF4, "fur_dk": 0xC9D6E4, "fur_low": 0xB4C6D6, "muzzle": 0xA9B8C6, "paw": 0x3B3733,
    "claw": 0x25221F, "collar": 0x43322A, "collar_lt": 0x5E4636, "tag": 0xF28A1E, "nose": 0x1E1E22, "ice": 0x9CC8E6,
    # v2: the top and under planes
    "fur_top": 0xF1F5F9, "fur_sh": 0x93A8BC, "paw_lt": 0x524C46, "tag_dk": 0xC96C10, "muzzle_dk": 0x8C9DAE,
}
BACK = ("fur_top", "fur", "fur_sh")          # trunk: white back, shadowed belly
FUR = ("fur_top", "fur", "fur_low")
SHANK = ("fur", "fur_dk", "fur_low")
PAW = ("paw_lt", "paw", "paw")

# hip, knee, ankle (x, y, z) per leg pair, measured on the profile and front/back views
# p3b: os ossos ficam na DIREÇÃO de descanso da família (rig_families.QUADRUPED): os clipes idle/walk giram a partir
# dela, e com as pernas inclinadas e a cabeça baixa o urso saía amassado parado e andando
FRONT = ((0.38, 0.95, -0.05), (0.42, 0.5, 0.0), (0.42, 0.1, 0.0))
HIND = ((0.4, 0.8, -0.85), (0.434, 0.42, -0.892), (0.434, 0.1, -0.892))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))


def mir(p, s):
    return (s * p[0], p[1], p[2])


# the trunk from rump to neck: (z, y of the centre, half width, up, down)
TRUNK = ((-1.24, 0.84, 0.1, 0.08, 0.1), (-1.15, 0.86, 0.36, 0.27, 0.28), (-0.95, 0.92, 0.52, 0.42, 0.40),
         (-0.7, 0.95, 0.56, 0.43, 0.42), (-0.4, 0.97, 0.53, 0.45, 0.43), (-0.08, 1.06, 0.57, 0.56, 0.5),
         (0.2, 1.05, 0.5, 0.5, 0.46), (0.42, 1.02, 0.4, 0.38, 0.36), (0.58, 1.0, 0.3, 0.3, 0.3))
# its section: broad back, widest above the middle, the flank tucking under to a flat belly
BARREL = [(1, 0.1), (0.9, 0.56), (0.62, 0.9), (0.24, 1), (-0.24, 1), (-0.62, 0.9), (-0.9, 0.56), (-1, 0.1), (-0.94, -0.4),
          (-0.7, -0.84), (-0.34, -1), (0.34, -1), (0.7, -0.84), (0.94, -0.4)]
FLANK = {7: "fur_dk", 13: "fur_dk", 8: "fur_low", 12: "fur_low"}      # section edges under the widest line: the shadow
HARNESS = 0.04      # how far the leather stands proud of the fur


def at(z):
    """(y of the centre, half width, up, down) of the trunk at z."""
    for a, b in zip(TRUNK, TRUNK[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return tuple(p + (q - p) * t for p, q in zip(a[1:], b[1:]))
    raise ValueError(z)


def ring(z, grow=0.0):
    """The trunk's section at z, `grow` metres proud of the fur."""
    y, w, up, down = at(z)
    return [((w + grow) * u, y + ((up if v > 0 else down) + grow) * v, z) for u, v in BARREL]


def bones(z):
    """The spine bones a trunk section at z follows."""
    if z > 0.3:
        k = min(1.0, (z - 0.3) / 0.56)
        return {"spine.2": 1 - k, "head": k}
    k = min(1.0, max(0.0, (z + 0.45) / 0.5))
    return {"spine.1": 1 - k, "spine.2": k} if 0 < k < 1 else {"spine.2" if k else "spine.1": 1.0}


def top(z, lift=0.0):
    y, _, up, _ = at(z)
    return (0, y + up + lift, z)


def trunk():
    zs = [row[0] for row in TRUNK]
    S.skin("spine.1", BACK, [ring(z) for z in zs], paint=lambda k, i: FLANK.get(i), weights=[bones(z) for z in zs])
    S.hull("tail.1", ("fur", "fur_dk", "fur_low"), S.ball((0, 0.9, -1.2), (0.13, 0.12, 0.12), n=12, axis=S.Z))


def band(tone, z0, z1, grow=HARNESS):
    """A leather band right round the trunk from z0 to z1, its two edges chamfered, soft on the trunk's bones."""
    e = 0.03
    zs = sorted({z0 + e, z1 - e, *(row[0] for row in TRUNK if z0 + e < row[0] < z1 - e)})
    rows = [(z0, grow * 0.2), *((z, grow) for z in zs), (z1, grow * 0.2)]
    S.skin("spine.1", tone, [ring(z, g) for z, g in rows], weights=[bones(z) for z, _ in rows])


def strip(bone, tone, zs, half, lift, sink=0.06):
    """A flat strap along the ridge of the back through the points at zs."""
    pts = []
    for z in zs:
        x, y, _ = top(z)
        pts += [(s * half * k, y + h, z) for s in (-1, 1) for k, h in ((1.0, lift * 0.6), (0.8, lift), (1.0, -sink))]
    return S.hull(bone, tone, pts)


def collar():
    """The wide dark harness: a band on the neck and a girth behind the shoulders joined by a strap over the hump;
    the orange tag on the nape."""
    band("collar", 0.14, 0.5)
    band("collar", -0.52, -0.2)
    strip("spine.2", "collar_lt", (0.2, 0.06, -0.08), 0.12, HARNESS + 0.012)
    strip("spine.1", "collar_lt", (-0.08, -0.2, -0.32), 0.12, HARNESS + 0.012)
    for z0, z1 in ((0.48, 0.42), (0.42, 0.24)):
        strip("spine.2", ("tag", "tag", "tag_dk"), (z0, z1), 0.21, HARNESS + 0.04)


def face(z, top_y, bot, w, crown=0.5, keel=0.5):
    """Ten points of a head section at z for a hull: narrow crown, widest above the middle, a keel."""
    h = top_y - bot
    prof = ((crown, top_y), (0.88, top_y - 0.2 * h), (1.0, top_y - 0.5 * h), (0.84, bot + 0.18 * h), (keel, bot))
    return [(s * w * k, y, z) for k, y in prof for s in (-1, 1)]


def head():
    """A broad flat skull that slopes into a short grey muzzle; dark nose pad, sunk eyes under the brow line, small
    round ears set wide."""
    S.hull("head", FUR, face(0.4, 1.25, 0.74, 0.27) + face(0.58, 1.28, 0.72, 0.31, crown=0.6) + face(0.72, 1.18, 0.76, 0.25, crown=0.55)
           + face(0.82, 1.07, 0.8, 0.17, crown=0.6))
    S.hull("head", ("muzzle", "muzzle", "muzzle_dk"), face(0.74, 1.08, 0.79, 0.175, crown=0.6, keel=0.7)
           + face(0.9, 1.02, 0.8, 0.15, crown=0.6, keel=0.7) + face(0.99, 0.97, 0.82, 0.115, crown=0.6, keel=0.7))
    S.hull("head", "nose", [(-0.085, 1.0, 0.95), (0.085, 1.0, 0.95), (-0.09, 0.95, 1.02), (0.09, 0.95, 1.02), (-0.06, 0.99, 1.03),
                            (0.06, 0.99, 1.03), (-0.07, 0.9, 1.02), (0.07, 0.9, 1.02), (0, 0.95, 1.045), (-0.07, 0.9, 0.96), (0.07, 0.9, 0.96)])
    for s in (-1, 1):
        S.hull("head", "paw", [(s * 0.1, 1.135, 0.78), (s * 0.215, 1.15, 0.72), (s * 0.225, 1.08, 0.73), (s * 0.12, 1.07, 0.8),
                               (s * 0.15, 1.1, 0.64)])                                         # eye, let into the slope of the face
        S.hull("head", ("fur_dk", "fur_dk", "fur_low"), S.ball((s * 0.24, 1.275, 0.5), (0.105, 0.11, 0.06), n=12))   # ear


def paw(bone, s, ank):
    x, _, z = ank
    x *= s
    pts = [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
           ((0.15, 0.27, -0.16), (0.16, 0.27, 0.1), (0.07, 0.28, 0.17), (0.07, 0.28, -0.2),         # cuff round the ankle
            (0.21, 0.13, -0.21), (0.1, 0.14, -0.25), (0.19, 0.0, -0.2), (0.09, 0.0, -0.23),         # heel
            (0.25, 0.1, 0.14), (0.25, 0.0, 0.16), (0.21, 0.09, 0.3), (0.2, 0.0, 0.33),              # the spread of the toes
            (0.09, 0.12, 0.33), (0.09, 0.0, 0.37))]
    S.hull(bone, PAW, pts)
    for k in (-1, 0, 1):
        cx, cz = x + k * 0.12, z + 0.35 - abs(k) * 0.045
        S.hull(bone, "claw", [(cx - 0.045, 0.1, cz - 0.06), (cx + 0.045, 0.1, cz - 0.06), (cx - 0.04, 0.0, cz - 0.06), (cx + 0.04, 0.0, cz - 0.06),
                              (cx, 0.0, cz + 0.1), (cx, 0.045, cz + 0.08)])


def flake(bone, s, x, a, b, c, d):
    """An ice flake lying flat on a leg mass: a four-point sliver in the plane x, a finger proud of the fur."""
    S.hull(bone, "ice", [(s * (x + t), y, z) for y, z in (a, b, c, d) for t in (0.012, -0.08)])


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    z = knee[2]
    if geo is HIND:      # haunch: out of the croup, full over the pivot, narrowing to the hock
        secs = [((s * 0.36, 1.22, -0.84), 0.14, 0.24, 0.22), ((s * 0.43, 1.0, -0.83), 0.24, 0.35, 0.33),
                ((s * 0.45, 0.72, -0.85), 0.26, 0.33, 0.31), (knee, 0.21, 0.23, 0.23)]
        flake(up, s, 0.665, (1.0, -0.76), (0.93, -0.9), (0.8, -0.96), (0.86, -0.82))
    else:                # shoulder: down from the hump over the pivot, narrowing to the elbow
        secs = [((s * 0.38, 1.38, -0.1), 0.14, 0.2, 0.2), ((s * 0.43, 1.14, -0.06), 0.23, 0.27, 0.27),
                ((s * 0.43, 0.8, -0.02), 0.25, 0.28, 0.28), (knee, 0.21, 0.23, 0.23)]
        flake(up, s, 0.655, (1.1, 0.0), (1.0, -0.12), (0.84, -0.16), (0.92, -0.03))
    S.loft(up, FUR, secs, sides=8, side=S.X, front=S.Z)
    S.joint(lo, "fur_dk", knee, 0.2, 0.2, grow=0.96, n=12)
    S.limb(lo, SHANK, knee, (knee[0], 0.2, z), (0.2, 0.22), (0.17, 0.2, 0.18), swell=1.04, sides=8, side=S.X, front=S.Z)
    paw(lo, s, geo[2])


def make():
    trunk()
    head()
    collar()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.95, -0.95), (0, 1.105, -0.1)), "spine.2": ((0, 1.105, -0.1), (0, 1.105, 0.5)),
        "head": ((0, 1.1, 0.5), (0, 1.225, 1.0)),
        "tail.1": ((0, 0.85, -1.0), (0, 0.825, -1.2)), "tail.2": ((0, 0.825, -1.2), (0, 0.804, -1.35)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n018", "quadruped", PALETTE, make, joints())
