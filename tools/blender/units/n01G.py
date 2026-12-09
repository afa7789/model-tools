"""Felhound / Tar Hound (n01G), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01G.py OUT_ID=n01G-v2 tools/blender/hand_review.sh n01G quadruped

A hunched corrupted hound of shaped masses: the trunk is one skin per spine bone on a hound section (ridged back,
deep keel) that peaks over the shoulders, tucks at the waist and falls to a low rump, toned by facet (light back,
purple flank, dark belly); three broad olive ribs lie on each flank and an olive plate on every shoulder and haunch;
a fel keel runs down the midline with three bone spikes raked back out of it; a thick bone collar sits on the head's
pivot; the head is a long low wedge with a blunt plum snout, a big dark nose, a lower jaw and two fangs; a leg is a
shoulder or haunch mass on the pivot, a knuckle, a plum shin and a splayed three-toed paw.
Skeleton, joints and pose constants are the original's (tools/blender/units/n01G.py), unchanged.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "purple": 0x84589E, "purple_dk": 0x5C3E78, "olive": 0x807A48, "olive_dk": 0x4E4230,
    "snout": 0x6E3468, "purple_lt": 0x9E76BA, "paw": 0x463A34, "bone": 0xEEE2C4, "fel": 0x48F03C, "horn": 0xA89868,
    "snout_lt": 0x86447E, "olive_lt": 0x989258, "fel_dk": 0x2EB030, "bone_dk": 0xCFC09A,
}
HIDE = ("purple_lt", "purple", "purple_dk")         # top / side / under
LIMB = ("purple", "purple_dk", "purple_dk")
SHIN = ("snout_lt", "snout", "snout")
PLATE = ("olive_lt", "olive", "olive_dk")
PAW = ("olive_dk", "paw", "paw")
BONE = ("bone", "bone_dk", "horn")
SPIKE = ("bone", "bone_dk", "horn")
FEL = ("fel", "fel", "fel_dk")

# juntas (metros), medidas na vista de lado/frente: (x, y, z) do quadril, joelho e pata
FRONT = ((0.32, 0.95, 0.08), (0.3, 0.5, 0.11), (0.34, 0.06, 0.16))
HIND = ((0.32, 0.92, -0.62), (0.36, 0.42, -0.93), (0.34, 0.06, -0.72))
PAW_Y = 0.2
LEGS = ((1, FRONT, 1, 0.4), (-1, FRONT, 2, 0.4), (1, HIND, 3, -0.45), (-1, HIND, 4, -0.45))   # lado, perna, numero, ponta dos dedos

# the trunk along z: (z, half width, depth up, depth down) about y = 1.0; the hunch is the section at z = -0.05
TRUNK = S.body([(-1.02, 0.14, 0.0, 0.16), (-0.9, 0.3, 0.1, 0.28), (-0.66, 0.33, 0.13, 0.28), (-0.42, 0.25, 0.15, 0.2),
                (-0.05, 0.4, 0.38, 0.32), (0.2, 0.38, 0.33, 0.33), (0.42, 0.3, 0.2, 0.3), (0.56, 0.2, 0.06, 0.24)],
               origin=(0, 1.0, 0), along=Z, side=X, front=Y)
# a hound's section: a ridged back, the widest point above the middle, the flank falling to a deep keel
HOUND = [(1, 0.05), (0.86, 0.55), (0.5, 0.9), (0.16, 1), (-0.16, 1), (-0.5, 0.9), (-0.86, 0.55), (-1, 0.05), (-0.9, -0.45),
         (-0.55, -0.85), (-0.2, -1), (0.2, -1), (0.55, -0.85), (0.9, -0.45)]
KEEL = [(1, -1), (0.8, 0.1), (0.25, 1), (-0.25, 1), (-0.8, 0.1), (-1, -1)]


def mir(p, s):
    return (s * p[0], p[1], p[2])


def ring(z, top, bot, w, crown=0.5, keel=0.5):
    """Ten points of a section at z for a hull: narrow crown, widest above the middle, a keel."""
    h = top - bot
    prof = ((crown, top), (0.88, top - 0.2 * h), (1.0, top - 0.5 * h), (0.84, bot + 0.18 * h), (keel, bot))
    return [(s * w * k, y, z) for k, y in prof for s in (-1, 1)]


def top_y(z):
    c, _, up, _ = TRUNK(z)
    return c.y + up


def rib(bone, s, z, lean=0.14, width=0.08):
    """One broad rib lying on the flank at z, raked back toward the belly: a band on the trunk's own outline."""
    _, w, up, down = TRUNK(z)
    pts = []
    for k, v in ((0.34, 0.97), (0.6, 0.86), (0.9, 0.5), (1.0, 0.05), (0.92, -0.4), (0.7, -0.74)):
        y = 1.0 + v * (up if v > 0 else down)
        back = lean * (0.97 - v)
        for dz in (-width, width):
            pts += [(s * (w * k + 0.05), y, z - back + dz * 0.8), (s * w * k * 0.7, y, z - back + dz)]
    S.hull(bone, PLATE, pts)


def trunk():
    kw = {"outline": HOUND, **TRUNK.frame}
    S.tritone(S.loft("spine.1", "purple", [TRUNK(z) for z in (-1.02, -0.9, -0.66, -0.42, -0.25)] + [TRUNK(-0.1, -0.02)], **kw), HIDE)
    S.tritone(S.loft("spine.2", "purple", [TRUNK(z) for z in (-0.2, -0.05, 0.2, 0.42, 0.56)], **kw), HIDE)
    for s in (-1, 1):
        rib("spine.1", s, -0.19)
        rib("spine.1", s, -0.41)
    # the fel keel: one glowing ridge sunk into the midline, widest on the hunch, fading out before the rump
    for bone, zs in (("spine.2", (0.36, 0.22, -0.05, -0.16)), ("spine.1", (-0.14, -0.42, -0.62, -0.74))):
        secs = []
        for z in zs:
            end = 0.4 if z in (0.36, -0.74) else 1.0
            secs.append(((0, top_y(z) - 0.05, z), 0.21 * end, 0.05 + 0.09 * end, 0.07))
        S.loft(bone, FEL, secs, outline=KEEL, **TRUNK.frame)
    # three bone spikes out of the keel, raked back, the tallest behind the shoulders
    for bone, z, h, r in (("spine.2", 0.1, 0.34, 0.13), ("spine.1", -0.26, 0.44, 0.15), ("spine.1", -0.58, 0.34, 0.12)):
        y = top_y(z) - 0.04
        S.loft(bone, SPIKE, [((0, y, z), r, r * 1.2), ((0, y + h * 0.5, z - h * 0.2), r * 0.62, r * 0.75), ((0, y + h, z - h * 0.62), 0.0)],
               sides=5, side=X, front=Z)
    S.loft("tail.1", ("purple", "purple_dk", "purple_dk"), [((0, 0.92, -0.82), 0.17, 0.15), ((0, 0.87, -1.1), 0.12, 0.11)], sides=6)
    S.loft("tail.2", ("purple", "purple_dk", "purple_dk"), [((0, 0.87, -1.08), 0.12, 0.11), ((0, 0.82, -1.24), 0.08, 0.07), ((0, 0.78, -1.34), 0.0)], sides=6)


def collar():
    """A thick ring of bone round the neck, on the head's pivot (the neck's joint), its back rim dark."""
    S.loft("head", "olive_dk", [((0, 0.97, 0.24), 0.3, 0.3), ((0, 0.97, 0.29), 0.4, 0.37), ((0, 0.96, 0.4), 0.4, 0.37)], sides=8)
    S.loft("head", BONE, [((0, 0.96, 0.33), 0.32, 0.3), ((0, 0.96, 0.38), 0.42, 0.39), ((0, 0.95, 0.5), 0.43, 0.395),
                          ((0, 0.94, 0.6), 0.38, 0.345), ((0, 0.93, 0.66), 0.3, 0.27)], sides=8)


def head():
    """A long low wedge thrust ahead of the chest: it says where the hound goes, seen from above."""
    S.hull("head", HIDE, ring(0.4, 1.2, 0.68, 0.28) + ring(0.7, 1.18, 0.66, 0.3, crown=0.6) + ring(1.0, 1.0, 0.7, 0.23, crown=0.6))
    S.hull("head", SHIN, ring(0.92, 1.0, 0.72, 0.23, crown=0.6, keel=0.7) + ring(1.2, 0.92, 0.7, 0.19, crown=0.6, keel=0.8)
           + ring(1.3, 0.88, 0.7, 0.15, crown=0.6, keel=0.8))                                   # blunt snout
    S.hull("head", "paw", [(-0.13, 0.9, 1.24), (0.13, 0.9, 1.24), (-0.15, 0.7, 1.24), (0.15, 0.7, 1.24), (-0.1, 0.87, 1.37),
                           (0.1, 0.87, 1.37), (-0.11, 0.7, 1.36), (0.11, 0.7, 1.36), (0, 0.77, 1.4)])  # the dark nose block
    S.hull("head", ("purple_dk", "purple_dk", "snout"), [(-0.22, 0.74, 0.56), (0.22, 0.74, 0.56), (-0.18, 0.58, 0.62), (0.18, 0.58, 0.62),
                                                         (-0.14, 0.72, 1.26), (0.14, 0.72, 1.26), (-0.1, 0.62, 1.26), (0.1, 0.62, 1.26),
                                                         (0, 0.56, 0.9)])                         # lower jaw
    for s in (-1, 1):
        S.loft("head", "bone", [((s * 0.17, 0.76, 1.16), 0.065), ((s * 0.185, 0.5, 1.2), 0.0)], sides=4)       # fang
        S.hull("head", ("purple", "purple_dk", "purple_dk"), [(s * 0.2, 1.1, 0.74), (s * 0.3, 1.02, 0.72), (s * 0.24, 1.06, 0.58),
                                                              (s * 0.36, 1.34, 0.54), (s * 0.43, 1.24, 0.48), (s * 0.3, 1.16, 0.52)])  # torn ear, laid back
    collar()


def paw(bone, s, p, toe_z):
    """A broad pad and three long toes splaying out toward toe_z, each a wedge that ends in a claw point."""
    x, _, z = p
    x *= s
    k = 1 if toe_z > z else -1
    S.hull(bone, PAW, [(x + o * w, y, z + dz * k) for o in (-1, 1) for w, y, dz in
                       ((0.12, 0.0, -0.12), (0.1, PAW_Y + 0.08, -0.08), (0.17, 0.0, 0.1), (0.13, 0.17, 0.08), (0.11, PAW_Y + 0.1, 0.04))])
    reach = abs(toe_z - z)
    for t in (-1, 0, 1):
        cx, tip = x + t * 0.1, (x + t * 0.22, 0.0, z + k * (reach - abs(t) * 0.06))
        S.hull(bone, PAW, [(cx - 0.055, 0.0, z + k * 0.06), (cx + 0.055, 0.0, z + k * 0.06), (cx - 0.045, 0.13, z + k * 0.05),
                           (cx + 0.045, 0.13, z + k * 0.05), ((cx + tip[0]) / 2, 0.1, z + k * reach * 0.6), tip])


def leg(s, geo, n, toe_z):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    if geo is HIND:     # haunch: a deep thigh over the pivot, swept back to the hock
        mass = [(0.24, 1.14, -0.62), (0.26, 1.1, -0.42), (0.5, 1.0, -0.72), (0.55, 0.9, -0.56), (0.5, 0.98, -0.42), (0.4, 0.94, -0.92),
                (0.52, 0.64, -0.88), (0.5, 0.7, -0.44), (0.2, 0.7, -0.44), (0.5, 0.4, -0.82), (0.24, 0.4, -0.82), (0.48, 0.34, -1.0),
                (0.26, 0.34, -1.0), (0.37, 0.48, -1.07), (0.2, 0.84, -0.9)]
        plate = [(0.53, 1.0, -0.66), (0.53, 0.98, -0.46), (0.585, 0.86, -0.42), (0.555, 0.7, -0.5), (0.54, 0.52, -0.8), (0.52, 0.5, -0.92),
                 (0.565, 0.7, -0.86), (0.575, 0.9, -0.76), (0.4, 0.86, -0.6), (0.4, 0.6, -0.8)]
    else:               # shoulder: a blade from the hunch over the pivot, narrowing to the elbow
        mass = [(0.28, 1.32, 0.14), (0.28, 1.28, -0.14), (0.52, 1.12, 0.22), (0.57, 0.96, 0.06), (0.52, 1.08, -0.16), (0.5, 0.8, 0.28),
                (0.5, 0.78, -0.12), (0.2, 0.8, 0.26), (0.2, 0.8, -0.12), (0.45, 0.44, 0.24), (0.45, 0.44, -0.02), (0.17, 0.44, 0.24),
                (0.17, 0.44, -0.02), (0.3, 0.38, 0.11)]
        plate = [(0.555, 1.1, 0.15), (0.555, 1.08, -0.08), (0.61, 0.92, -0.12), (0.565, 0.72, -0.05), (0.52, 0.58, 0.1), (0.565, 0.74, 0.25),
                 (0.61, 0.96, 0.24), (0.4, 0.96, 0.04), (0.4, 0.7, 0.1)]
    S.hull(up, HIDE, [mir(p, s) for p in mass])
    S.hull(up, PLATE, [mir(p, s) for p in plate])
    S.joint(lo, "purple_dk", knee, 0.15, 0.15, grow=1.1, n=12)
    S.limb(lo, SHIN, knee, (ank[0], PAW_Y, ank[2]), (0.15, 0.16), (0.12, 0.13), swell=1.1)
    paw(lo, s, geo[2], toe_z)


def make():
    trunk()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.95, -0.85), (0, 1.0, -0.15)), "spine.2": ((0, 1.0, -0.15), (0, 1.0, 0.45)),
        "head": ((0, 1.0, 0.45), (0, 0.78, 1.4)),
        "tail.1": ((0, 0.92, -0.85), (0, 0.88, -1.1)), "tail.2": ((0, 0.88, -1.1), (0, 0.8, -1.34)),
    }
    for s, geo, n, _ in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n01G", "quadruped", PALETTE, make, joints())
