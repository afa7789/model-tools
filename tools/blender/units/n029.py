"""Bear (n029), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n029.py OUT_ID=n029-v2 tools/blender/hand_review.sh n029 quadruped

A heavy bear of shaped masses: the trunk is one skin per spine bone on a bear section (broad round back, flank tucking
under to a flat belly) that rises into the shoulder hump and falls to a low rump, toned by facet (light back, rust
flank, dark belly); a dark hackle ridge lies on the midline; the neck is a thick collar into a wedge head (broad
skull, cheek ruffs, dark eye mask, pale muzzle, short fangs, low amber crest); a leg is a shoulder or haunch mass on
the pivot, a knee knuckle, a column shin and a flat plantigrade paw with one pale claw plate.
Skeleton, joints and pose constants are the original's (tools/blender/units/n029.py), unchanged.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # rust-brown, darker and redder than the Ancient Bear's ochre (n02B)
    "fur": 0xA65A28, "fur_lt": 0xC07434, "fur_dk": 0x74401F, "mane": 0x47291A, "tan": 0x5E3620, "fang": 0xFBF3D8,
    "crest": 0xFFCC1E, "eye": 0xF0A020, "nose": 0x3E2C2A, "belly": 0x6A3C20, "muzzle": 0xD09A5A,
    "fur_sh": 0x8C4B22, "fur_top": 0xD08642, "muzzle_dk": 0xB07E48, "crest_dk": 0xD9A010,
}
HIDE = ("fur_top", "fur", "belly")           # top / side / under
HAUNCH = ("fur_lt", "fur_sh", "fur_dk")
ARM = ("fur", "fur_sh", "fur_dk")
SHIN_F = ("fur_dk", "fur_dk", "tan")        # front legs darker than the body, as the original's
SHIN_H = ("fur", "fur_sh", "fur_dk")
PAW = ("fur_dk", "tan", "mane")
RIDGE = ("tan", "mane", "mane")

FRONT = ((0.42, 0.95, 0.0), (0.4, 0.5, 0.1), (0.38, 0.1, 0.2))
HIND = ((0.4, 0.95, -0.75), (0.42, 0.5, -0.6), (0.4, 0.1, -0.72))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))

# the trunk along z: (z, half width, depth up, depth down) about y = 1.0; the hump is the section at z = 0.2
TRUNK = S.body([(-1.1, 0.26, 0.06, 0.2), (-0.98, 0.5, 0.3, 0.4), (-0.6, 0.64, 0.5, 0.48), (-0.2, 0.68, 0.52, 0.5),
                (0.2, 0.72, 0.76, 0.52), (0.44, 0.56, 0.52, 0.5), (0.6, 0.4, 0.3, 0.42)],
               origin=(0, 1.0, 0), along=Z, side=X, front=Y)
# a bear's section: broad crown, round shoulder, widest above the middle, flank tucking under to a flat belly
BEAR = [(1, 0.1), (0.9, 0.56), (0.62, 0.9), (0.24, 1), (-0.24, 1), (-0.62, 0.9), (-0.9, 0.56), (-1, 0.1), (-0.94, -0.4), (-0.7, -0.84),
        (-0.34, -1), (0.34, -1), (0.7, -0.84), (0.94, -0.4)]


def mir(p, s):
    return (s * p[0], p[1], p[2])


NECK, TILT = (0.7, 0.6), math.radians(50)


def hd(p):
    """A point of the head as the idle shows it -> where it is modelled. The quadruped idle and walk carry the
    head about 50 degrees above its rest and the bites snap it down to the rest: the head is drawn low, as it
    idles, and turned down about the neck here."""
    dy, dz = p[1] - NECK[0], p[2] - NECK[1]
    return (p[0], NECK[0] + dy * math.cos(TILT) - dz * math.sin(TILT), NECK[1] + dy * math.sin(TILT) + dz * math.cos(TILT))


def hs(p, k=1.3, about=(0.8, 0.4)):
    """hd of the point grown about the back of the skull: the whole head a size up, its neck end where it was."""
    return hd((p[0] * k, about[0] + (p[1] - about[0]) * k, about[1] + (p[2] - about[1]) * k))


def ring(z, top, bot, w, crown=0.5, keel=0.5, to=tuple):
    """Ten points of a section at z for a hull: narrow crown, widest above the middle, a keel. `to` = hd for the head."""
    h = top - bot
    prof = ((crown, top), (0.88, top - 0.2 * h), (1.0, top - 0.5 * h), (0.84, bot + 0.18 * h), (keel, bot))
    return [to((s * w * k, y, z)) for k, y in prof for s in (-1, 1)]


def top_y(z):
    c, _, up, _ = TRUNK(z)
    return c.y + up


def trunk():
    kw = {"outline": BEAR, **TRUNK.frame}
    S.tritone(S.loft("spine.1", "fur", [TRUNK(z) for z in (-1.1, -0.98, -0.8, -0.6, -0.4, -0.2, -0.1)] + [TRUNK(0.0, -0.03)], **kw), HIDE)
    S.tritone(S.loft("spine.2", "fur", [TRUNK(z) for z in (-0.1, 0.05, 0.2, 0.32, 0.44, 0.6)], **kw), HIDE)
    # hackle ridge: one dark keel sunk into the midline, tallest on the hump, fading out on the rump
    for bone, zs in (("spine.2", (0.5, 0.36, 0.2, 0.0, -0.12)), ("spine.1", (-0.1, -0.35, -0.6, -0.86, -1.0))):
        secs = []
        for z in zs:
            k = max(0.0, min(1.0, (z + 1.0) / 1.2))                     # 0 at the rump, 1 at the hump
            end = 0.45 if z in (0.5, -1.0) else 1.0
            secs.append(((0, top_y(z) - 0.06, z), (0.13 + 0.13 * k) * end, 0.06 + (0.04 + 0.06 * k) * end, 0.08))
        S.loft(bone, RIDGE, secs, outline=[(1, -1), (0.8, 0.1), (0.25, 1), (-0.25, 1), (-0.8, 0.1), (-1, -1)], **TRUNK.frame)
    # stub tail
    S.loft("tail.1", HIDE, [((0, 0.95, -0.98), 0.17, 0.15), ((0, 0.8, -1.2), 0.14, 0.12)], sides=6)
    S.loft("tail.2", ("fur_dk", "fur_dk", "tan"), [((0, 0.82, -1.17), 0.14, 0.12), ((0, 0.74, -1.26), 0.1, 0.09), ((0, 0.7, -1.3), 0.0)], sides=6)


def neck():
    """A thick collar from the chest onto the head's pivot, and a ruff under the throat."""
    S.hull("spine.2", HIDE, ring(0.42, 1.5, 0.52, 0.54) + ring(0.6, 1.3, 0.5, 0.42) + ring(0.5, 1.24, 0.56, 0.42, to=hd))
    S.hull("spine.2", ("fur", "fur_sh", "fur_dk"), [(-0.3, 0.9, 0.56), (0.3, 0.9, 0.56), (-0.34, 0.6, 0.5), (0.34, 0.6, 0.5), (0, 0.42, 0.62),
                                                    (-0.2, 0.5, 0.3), (0.2, 0.5, 0.3), (0, 0.66, 0.76)])


def face(s):
    S.hull("head", ("fur_lt", "fur_lt", "fur"), [hs(p) for p in (               # cheek ruff, swept back and down
        (s * 0.26, 0.98, 0.5), (s * 0.3, 0.92, 0.76), (s * 0.44, 0.84, 0.46), (s * 0.4, 0.66, 0.5), (s * 0.24, 0.62, 0.74),
        (s * 0.2, 0.7, 0.86), (s * 0.2, 0.8, 0.4))])
    S.hull("head", ("fur_dk", "fur_dk", "tan"), [hs(p) for p in (               # round ear, thick at the root
        (s * 0.14, 1.08, 0.56), (s * 0.34, 1.02, 0.54), (s * 0.24, 1.06, 0.42), (s * 0.2, 1.26, 0.5), (s * 0.36, 1.24, 0.47),
        (s * 0.29, 1.31, 0.46), (s * 0.27, 1.2, 0.4), (s * 0.26, 1.16, 0.58))])
    S.hull("head", "eye", [hs(p) for p in ((s * 0.08, 0.98, 0.88), (s * 0.22, 1.02, 0.84), (s * 0.23, 0.9, 0.86), (s * 0.09, 0.89, 0.91),
                                           (s * 0.14, 0.94, 0.78))])
    # short fang inside the jaw line
    S.loft("head", "fang", [(hs((s * 0.1, 0.73, 0.95)), 0.05), (hs((s * 0.105, 0.57, 0.97)), 0.0)], sides=4)


def head():
    """Carried low and forward: broad skull, dark mask, wedge snout with a pale muzzle, dark nose, lower jaw, short fangs."""
    S.hull("head", ("fur_lt", "fur", "fur_sh"), ring(0.38, 1.14, 0.62, 0.32, to=hs) + ring(0.62, 1.2, 0.62, 0.37, to=hs)
           + ring(0.84, 1.06, 0.68, 0.26, to=hs))
    # the dark mask: brow and eye band in one, proud of the skull's front
    S.hull("head", ("tan", "tan", "mane"), [hs(p) for p in ((-0.27, 1.07, 0.76), (0.27, 1.07, 0.76), (-0.3, 0.88, 0.78), (0.3, 0.88, 0.78),
                                                           (-0.2, 1.04, 0.88), (0.2, 1.04, 0.88), (-0.2, 0.86, 0.9), (0.2, 0.86, 0.9),
                                                           (0, 1.08, 0.9))])
    S.hull("head", ("muzzle", "muzzle", "muzzle_dk"), ring(0.8, 0.98, 0.7, 0.2, crown=0.6, keel=0.7, to=hs)
           + ring(1.0, 0.9, 0.7, 0.14, crown=0.6, keel=0.8, to=hs) + ring(1.06, 0.86, 0.71, 0.1, crown=0.6, keel=0.8, to=hs))
    S.hull("head", "nose", [hs(p) for p in ((-0.08, 0.9, 0.98), (0.08, 0.9, 0.98), (-0.09, 0.8, 1.07), (0.09, 0.8, 1.07), (-0.06, 0.88, 1.08),
                                            (0.06, 0.88, 1.08), (0, 0.84, 1.1), (-0.07, 0.78, 1.0), (0.07, 0.78, 1.0))])
    S.hull("head", ("belly", "belly", "tan"), [hs(p) for p in ((-0.2, 0.72, 0.5), (0.2, 0.72, 0.5), (-0.16, 0.58, 0.56), (0.16, 0.58, 0.56),
                                                              (-0.1, 0.7, 0.98), (0.1, 0.7, 0.98), (-0.07, 0.63, 0.98), (0.07, 0.63, 0.98),
                                                              (0, 0.56, 0.8))])
    for s in (-1, 1):
        face(s)
    # low amber ridge behind the ears: one serrated fin (its middle tip is the point farthest from the neck)
    S.hull("head", ("crest", "crest", "crest_dk"), [hs(p) for p in ((-0.09, 1.1, 0.76), (0.09, 1.1, 0.76), (-0.1, 1.1, 0.4), (0.1, 1.1, 0.4),
                                                                   (0, 1.27, 0.66), (0, 1.34, 0.54), (0, 1.29, 0.42))])


def paw(bone, s, ank, hind):
    """A flat plantigrade paw, wider at the toes, and one pale claw plate across its front."""
    x, _, z = ank
    x *= s
    S.hull(bone, PAW, [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                       ((0.2, 0.0, -0.2), (0.17, 0.2, -0.16), (0.26, 0.0, 0.3), (0.22, 0.17, 0.26), (0.2, 0.27, 0.02))])
    for k in (-1, 0, 1):        # three chunky claws, fanned
        cx, tip = x + k * 0.15, (x + k * 0.19, 0.0, z + 0.46 - abs(k) * 0.04)
        S.hull(bone, ("fang", "fang", "muzzle"), [(cx - 0.07, 0.0, z + 0.26), (cx + 0.07, 0.0, z + 0.26), (cx - 0.06, 0.13, z + 0.25),
                                                  (cx + 0.06, 0.13, z + 0.25), (cx, 0.1, z + 0.36), tip])


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    hind = geo is HIND
    if hind:        # haunch: a deep round mass over the pivot, behind and outside the flank
        pts = [(0.3, 1.36, -0.72), (0.34, 1.3, -0.46), (0.66, 1.12, -0.8), (0.7, 0.98, -0.58), (0.64, 1.14, -0.4), (0.5, 1.0, -1.0),
               (0.6, 0.7, -0.92), (0.52, 0.82, -0.3), (0.64, 0.56, -0.44), (0.24, 0.56, -0.44), (0.66, 0.44, -0.66), (0.22, 0.44, -0.66),
               (0.44, 0.4, -0.5), (0.26, 0.8, -0.98), (0.26, 0.8, -0.34), (0.44, 0.42, -0.8)]
        S.hull(up, HAUNCH, [mir(p, s) for p in pts])
    else:           # shoulder: a blade from the hump over the pivot, narrowing to the elbow
        pts = [(0.4, 1.56, 0.16), (0.42, 1.5, -0.14), (0.74, 1.3, 0.22), (0.8, 1.1, 0.04), (0.74, 1.26, -0.18), (0.62, 1.2, 0.36),
               (0.7, 0.8, 0.3), (0.72, 0.8, -0.2), (0.2, 0.8, 0.3), (0.2, 0.8, -0.2), (0.62, 0.42, 0.26), (0.62, 0.44, -0.08),
               (0.2, 0.42, 0.26), (0.2, 0.44, -0.08), (0.4, 0.36, 0.1)]
        S.hull(up, HAUNCH, [mir(p, s) for p in pts])
    S.joint(lo, "fur_dk" if not hind else "fur_sh", knee, 0.23, 0.23, grow=1.12, n=12)
    S.limb(lo, SHIN_H if hind else SHIN_F, knee, (ank[0], 0.2, ank[2]), (0.23, 0.24), (0.23, 0.26), swell=1.08, sides=10)
    if not hind:    # elbow tuft: a shaggy wedge behind the joint, fading up the arm
        S.hull(up, ("fur", "fur_sh", "fur_dk"), [mir(q, s) for q in ((0.24, 0.86, -0.1), (0.6, 0.86, -0.1), (0.26, 0.6, -0.3), (0.56, 0.6, -0.3),
                                                                   (0.3, 0.4, -0.2), (0.52, 0.4, -0.2), (0.3, 0.44, 0.0), (0.52, 0.44, 0.0))])
    paw(lo, s, geo[2], hind)


def make():
    trunk()
    neck()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.9, -0.95), (0, 1.0, -0.1)), "spine.2": ((0, 1.0, -0.1), (0, 1.0, 0.5)),
        "head": ((0, 0.7, 0.6), (0, 0.6, 1.1)),     # low neck: the crest is the point farthest from it (the maul is read off it)
        "tail.1": ((0, 0.85, -1.0), (0, 0.78, -1.22)), "tail.2": ((0, 0.78, -1.22), (0, 0.6, -1.4)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n029", "quadruped", PALETTE, make, joints())
