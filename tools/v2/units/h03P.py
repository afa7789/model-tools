"""Elemental do Raio (h03P, family wraith), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/h03P.py).

    UNIT_SCRIPT=tools/v2/units/h03P.py OUT_ID=h03P-v2 tools/blender/hand_review.sh h03P wraith

A storm cloud that floats on one thick lightning bolt: no legs, no head. The body is a heap of ten large cumulus puffs
(faceted domes with a flat foot, each leaning outward, lit cap and dark foot), a tier lighter the higher it sits (dark belly, slate middle, pale crown lit
by the electric core in the crater on top); under it a twisted funnel closes on the tail bolt, the only thing in the
hover gap. Lightning is four large zigzag slabs drawn in profile (tail, two shoulder antennas, the core's flare) and
a short spark in each cloud fist (inside the sleeve range of the grip measure: bare hands, as the original). Eight
point star on the chest, dark pauldron with a gold rim on the left shoulder only.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {     # the original's tones, plus a top tone for the pauldron
    "under": 0x3D4658, "cloud_dk": 0x525F70, "cloud": 0x708092, "cloud_lt": 0x9EADB9, "cloud_hi": 0xCFDCE6,
    "limb": 0x475362, "star": 0x4FE4FF, "bolt": 0x8FEFFF, "glow": 0xF4FFFF, "plate": 0x3F494A, "gold": 0xB89A4A,
    "plate_lt": 0x58646A,
}
LOW = ("cloud_dk", "cloud_dk", "under")
MID = ("cloud", "cloud", "cloud_dk")
HIGH = ("cloud_lt", "cloud_lt", "cloud")
CROWN = ("cloud_hi", "cloud_hi", "cloud_lt")
IRON = ("plate_lt", "plate", "plate")

SH_X = 0.6
SHOULDER, ELBOW, WRIST = (SH_X, 1.9, 0.1), (SH_X, 1.4, 0.1), (SH_X, 0.9, 0.1)
# the classic bolt, base to tip: (share of its length, share of its width across)
BOLT = [(0.0, 0.5), (0.44, 0.22), (0.36, 0.95), (1.0, 0.0), (0.56, -0.22), (0.64, -0.95), (0.0, -0.5)]
# a cumulus puff along its own axis: (position as a share of the up radius, share of the radius across)
DOME = [(-0.62, 0.0), (-0.6, 0.62), (-0.2, 1.0), (0.3, 0.94), (0.72, 0.62), (1.0, 0.0)]
# the storm body, few large puffs: (tones, centre, radii (side, up, front), lean of its axis (x, z), sides)
LOBES = (
    (LOW, (0.0, 1.46, -0.06), (0.50, 0.40, 0.44), (0.0, 0.0), 8),          # belly
    (MID, (0.0, 1.66, 0.08), (0.47, 0.36, 0.36), (0.0, 0.25), 7),          # chest: the star lies on it
    (MID, (-0.36, 1.66, -0.26), (0.36, 0.34, 0.34), (-0.4, -0.3), 7),      # flanks, billowing back
    (MID, (0.36, 1.66, -0.26), (0.36, 0.34, 0.34), (0.4, -0.3), 7),
    (HIGH, (-0.47, 1.93, 0.0), (0.34, 0.30, 0.33), (-0.45, 0.1), 7),       # shoulders of cloud
    (HIGH, (0.47, 1.93, 0.0), (0.34, 0.30, 0.33), (0.45, 0.1), 7),
    (HIGH, (0.0, 1.98, 0.2), (0.34, 0.24, 0.26), (0.0, 0.5), 6),           # brow over the star
    (HIGH, (0.0, 2.0, -0.32), (0.42, 0.30, 0.30), (0.0, -0.4), 7),         # back of the crown
    (CROWN, (-0.29, 2.14, -0.1), (0.25, 0.24, 0.26), (-0.5, 0.0), 6),      # the crater's rim round the core
    (CROWN, (0.29, 2.14, -0.1), (0.25, 0.24, 0.26), (0.5, 0.0), 6),
)
# the funnel under the body: (height, half width, half depth, twist in degrees, tone of the band under it)
FUNNEL = ((1.44, 0.44, 0.40, 0, "cloud_dk"), (1.28, 0.46, 0.41, 18, "cloud_dk"), (1.14, 0.33, 0.30, 40, "under"),
          (1.02, 0.21, 0.19, 66, "under"), (0.92, 0.11, 0.10, 96, "under"))


def bolt(bone, tone, base, tip, across, width, thick, bevel=0.02):
    """One large zigzag bolt drawn in profile from base to tip, `width` across in the plane of `across`."""
    base, tip = Vector(base), Vector(tip)
    run = tip - base
    u = run.normalized()
    v = (Vector(across) - u * u.dot(Vector(across))).normalized()
    outline = [(a * run.length, b * width) for a, b in BOLT]
    return S.profile(bone, tone, outline, thick, origin=base, u=u, v=v, bevel=bevel)


def puff(bone, tones, centre, radii, lean=(0.0, 0.0), sides=7, turn=0.0):
    """One cumulus puff: a faceted dome with a flat foot, leaning out along its own axis, lit cap and dark foot."""
    c, d = Vector(centre), Vector((lean[0], 1.0, lean[1])).normalized()
    rx, ry, rz = radii
    side = Vector((math.cos(turn), 0, math.sin(turn)))
    return S.loft(bone, tones, [(c + d * (ry * h), rx * w, rz * w) for h, w in DOME], sides=sides, axis=d, side=side)


def funnel():
    """A twisted, scalloped funnel that closes on the tail bolt: the storm's swirling underside."""
    rings = []
    for y, rw, rd, twist, _ in FUNNEL:
        ring = []
        for i in range(8):
            a = math.radians(twist) + i * math.pi / 4
            k = 1.0 if i % 2 else 0.8
            ring.append((rw * k * math.cos(a), y, -0.03 + rd * k * math.sin(a)))
        rings.append(ring)
    S.skin("spine", "under", rings, paint=lambda k, i: FUNNEL[k + 1][4])


def torso():
    funnel()
    for k, (tones, centre, radii, lean, sides) in enumerate(LOBES):
        puff("spine", tones, centre, radii, lean, sides, turn=0.37 * k)
    # eight point star on the chest: one drawn plate, four long points and four short, and a boss of light
    star = []
    for i in range(16):
        r = 0.13 if i % 2 else (0.42 if i % 4 == 0 else 0.27)
        star.append((r * math.sin(i * math.pi / 8), r * math.cos(i * math.pi / 8)))
    S.profile("spine", "star", star, 0.12, origin=(0, 1.68, 0.38), u=X, v=Y)
    S.lathe("spine", "glow", (0, 1.68, 0.4), (0, 1.68, 0.55), [(0.15, 0.0), (0.11, 0.55), (0.0, 1.0)], sides=6)


def core():
    """No head and no neck: a crystal of light in the crater of the crown, and one stout flare standing on it."""
    S.hull("spine", "glow", S.ball((0, 2.15, -0.04), (0.25, 0.2, 0.22), n=10))
    bolt("spine", "bolt", (0.0, 2.2, -0.04), (0.05, 2.58, -0.1), (1, 0, 0.4), 0.3, 0.14)


def tail():
    """One thick bolt under the funnel, swept back: all there is in the hover gap."""
    bolt("base", "bolt", (0.04, 1.14, 0.0), (0.0, 0.0, -0.4), (0.55, 0, 0.85), 0.5, 0.2, bevel=0.03)


def antennas():
    """The two shoulder bolts, swept out and back, each in a plane both the front and the lane profile show."""
    for s in (-1, 1):
        bolt("spine", "bolt", (s * 0.5, 1.94, -0.04), (s * 1.02, 2.95, -0.62), (s * 0.8, 0, 0.6), 0.44, 0.16)


def arm(s, side):
    """A puff on the shoulder pivot, a thin arm of vapour, an elbow ball, a forearm that swells into a heavy fist of
    cloud with one spark."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = (Vector(S.mirror(p, s)) for p in (SHOULDER, ELBOW, WRIST))
    puff(up, MID, sh + Vector((s * 0.04, -0.04, 0)), (0.25, 0.25, 0.25), (s * 0.5, 0.0), 6, turn=0.5)
    S.loft(up, "limb", [(sh, 0.19), (sh.lerp(el, 0.45), 0.17), (el, 0.125)], sides=6)
    S.joint(fore, "cloud_dk", el, 0.125, 0.13, grow=1.15, n=10)
    S.loft(fore, "limb", [(el, 0.12), (el.lerp(wr, 0.5), 0.15), (wr, 0.21)], sides=6)
    fist = wr + Vector((s * 0.03, -0.02, 0.07))
    puff(fore, MID, fist, (0.25, 0.22, 0.26), (s * 0.2, 0.3), 6, turn=0.2)
    bolt(fore, "bolt", fist + Vector((0, -0.08, 0.04)), fist + Vector((s * 0.04, -0.36, 0.2)), (s * 0.6, 0, 0.8), 0.3, 0.14)


def pauldron():
    """Dark plate with a gold rim, on the left shoulder (+x) only: a faceted cap turned on the shoulder's slope."""
    a, b = Vector((0.42, 2.14, 0.06)), Vector((0.8, 1.76, 0.08))
    S.lathe("arm.L", "gold", a, b, [(0.4, 0.74), (0.5, 0.8), (0.5, 0.97), (0.4, 0.99)], sides=7)      # a rim, not a lid
    S.lathe("arm.L", IRON, a, b, [(0.0, 0.0), (0.24, 0.08), (0.4, 0.4), (0.455, 0.84), (0.455, 1.0), (0.3, 1.02)], sides=7)


def make():
    torso()
    core()
    tail()
    antennas()
    for s, side in S.SIDES:
        arm(s, side)
    pauldron()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.9, 0.1), (s * SH_X, 1.4, 0.1))
        out[f"forearm.{side}"] = ((s * SH_X, 1.4, 0.1), (s * SH_X, 0.9, 0.1))
    return out


H.build("h03P", "wraith", PALETTE, make, joints())
