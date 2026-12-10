"""Forest Spider (n00T), spider family, geometry standard v2. The original is tools/blender/units/n00T.py (same
palette family, joints, pose constants and H.build call); sheet artifacts/model-sheets/refs/n00T/sheet.jpg.

    UNIT_SCRIPT=tools/v2/units/n00T.py OUT_ID=n00T-v2 tools/blender/hand_review.sh n00T spider

The Nature summon of the spider kin (n00U, n01N, n01W: the same construction language, copied here), on its own
original: an earth-brown spider with ONE marking, the wide lime saddle painted flat on the abdomen's back, broken
once by a jagged brown bar; a pale tan front pair of legs (the pair the bite lifts), olive knee caps, green eyes and
two green spinneret tips. Thorax and abdomen are one skin each with a lighter top tone. The original's knees stand a
metre up and 0.75 out, so the thorax carries the hip ring and the abdomen is the sheet's tall egg riding over the
rear femurs and knees: they leave the thorax under its lifted belly, not through it. The head is a cut hull with the eyes proud of
its brow, every leg a coxa ball, a tapered femur, a built knee cap, a tapered shin and a claw.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import rig_families as R  # noqa: E402

PALETTE = {
    "brown": 0x5B4636, "brown_dk": 0x3E3026, "brown_lt": 0x6E5642, "olive": 0x7A7A2C,
    "olive_dk": 0x5F5F22, "glow": 0xA4EA2C, "lime": 0xCDEB6A, "tan": 0xA88A5E,
    "brown_top": 0x7C624B, "leg": 0x45352A, "leg_dk": 0x372A22, "lime_dk": 0xB4D455,
    "tan_dk": 0x8C7049,
}
BROWN = ("brown_lt", "brown", "brown_dk")
CHEST = ("brown_top", "brown_lt", "brown")
OLIVE = ("olive", "olive_dk", "olive_dk")
KNEE_Y, KNEE_R = 1.0, 0.75
# feet read off the top panel (x, z) for the +x side; legs 4, 3, 5, 6 mirror 1, 2, 8, 7
FEET = {1: (0.95, 0.62), 2: (0.45, 1.05), 8: (1.05, -0.2), 7: (0.75, -0.8)}
MIRROR = {4: 1, 3: 2, 5: 8, 6: 7}   # the sheet's knees stand about a metre up and 0.7 out
# abdomen sections, back to front: (z, centre y, half width, reach up, reach down, wave). The sheet's tall egg: it
# hangs low behind the rear knees (leg 6 and 7: knee at z -0.69, 0.29 out, a metre up), its belly lifts over them
# and over the rear femurs, and its front comes down on the thorax's back. `wave` zigzags a ring along z (the
# marking's jagged edges)
ABD = ((-1.12, 0.78, 0.1, 0.12, 0.1, 0), (-1.05, 0.84, 0.3, 0.36, 0.24, 0), (-0.92, 0.98, 0.43, 0.5, 0.3, 0),
       (-0.71, 1.2, 0.47, 0.42, 0.12, 0.035), (-0.58, 1.21, 0.46, 0.4, 0.12, -0.035), (-0.4, 1.2, 0.43, 0.35, 0.12, 0),
       (-0.22, 1.16, 0.34, 0.28, 0.14, 0.03), (-0.02, 1.02, 0.2, 0.18, 0.14, 0), (0.1, 0.92, 0.08, 0.08, 0.08, 0))
# thorax sections, back to front: it carries the whole hip ring (radius 0.34)
THORAX = ((-0.5, 0.6, 0.12, 0.12, 0.1), (-0.3, 0.62, 0.31, 0.24, 0.25), (-0.02, 0.65, 0.4, 0.33, 0.3),
          (0.25, 0.63, 0.37, 0.27, 0.27), (0.5, 0.6, 0.22, 0.18, 0.16))
SIDES = 12      # abdomen section: point i at 30 i degrees from +x, edges 0 to 5 are its upper half
# the saddle: per band of the abdomen's skin (back to front), the section edges painted lime. One jagged brown bar
# crosses it at the crown (band 3)
SADDLE = ((), (2, 3), (1, 2, 3, 4), (), (1, 2, 3, 4), (2, 3), (), ())


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def abd_ring(z, cy, w, up, down, wave):
    turns = [(math.cos(i * 2 * math.pi / SIDES), math.sin(i * 2 * math.pi / SIDES)) for i in range(SIDES)]
    return [(w * c, cy + (up if s > 0 else down) * s, z + wave * (-1) ** i * (s > 0.2)) for i, (c, s) in enumerate(turns)]


def saddle(k, i):
    if i not in SADDLE[k]:
        return None
    return "lime" if i in (1, 2, 3, 4) else "lime_dk"


def abdomen():
    S.skin("abdomen", BROWN, [abd_ring(*row) for row in ABD], paint=saddle)
    for s in (-1, 1):   # the two green spinneret tips, on one dark root
        S.loft("abdomen", "glow", [((s * 0.09, 0.76, -1.06), 0.085), ((s * 0.1, 0.71, -1.16), 0.06), ((s * 0.11, 0.63, -1.27), 0.0)],
               sides=6)
    S.joint("abdomen", "brown_dk", (0, 0.77, -1.07), 0.15, 0.15, grow=1.0, n=10)


def thorax():
    S.sweep("body", CHEST, [((0, y, z), w, up, down) for z, y, w, up, down in THORAX], sides=10)


def head():
    pts = S.ring_points([((0, 0.6, 0.42), 0.23, 0.2, 0.18), ((0, 0.6, 0.72), 0.29, 0.23, 0.2),
                         ((0, 0.57, 0.97), 0.22, 0.17, 0.15)], sides=8, axis=(0, 0, 1), side=S.X, front=S.Y)
    S.mass("head", CHEST, pts, cuts=[((0, 0.72, 0.88), (0, 0.8, 1))])      # a sloped brow the eyes sit on
    for s in (-1, 1):
        # green eyes proud of the brow: one big pair and a small pair out and back
        S.hull("head", "glow", S.ball((s * 0.1, 0.73, 0.88), (0.1, 0.07, 0.1), n=9, axis=(0, 0.8, 1)))
        S.hull("head", "glow", S.ball((s * 0.24, 0.67, 0.78), (0.06, 0.05, 0.06), n=8, axis=(s, 0.6, 0.6)))
        # chelicera and the short hooked fang in the head's dark tone, its point green with venom
        S.joint("head", "brown", (s * 0.14, 0.5, 0.86), 0.14, 0.14, grow=1.0, n=10)
        path = [(s * 0.14, 0.5, 0.86), (s * 0.17, 0.43, 0.97), (s * 0.16, 0.33, 1.03), (s * 0.12, 0.25, 1.04), (s * 0.08, 0.18, 1.02)]
        S.sweep("head", ("brown", "brown_dk", "brown_dk"), [(path[0], 0.11, 0.115), (path[1], 0.115, 0.115), (path[2], 0.09, 0.09),
                                                            (path[3], 0.055, 0.06), (path[4], 0.0)], sides=6,
                paint=lambda k, i: "glow" if k == 3 else None)


def leg_joints(bone):
    """hip / knee / foot of a family leg, the knee raised to the sheet's arch."""
    n = bone.split(".")[0]
    table = {b[0]: b for b in R.SPIDER}
    hip, foot = table[f"{n}.upper"][2], table[f"{n}.lower"][3]
    r = math.hypot(hip[0], hip[2])
    k = KNEE_R / r
    m = int(n[3:])
    fx, fz = FEET.get(m) or FEET[MIRROR[m]]
    foot = (fx if m in FEET else -fx, foot[1], fz)
    return hip, (hip[0] * k, KNEE_Y, hip[2] * k), foot


def knee_cap(bone, knee, out, across, g):
    """A built knee: a faceted cap, long along the leg, with a ridge on top."""
    k, up = Vector(knee), Vector((0, 1, 0))
    out, across, up = out * g, across * g, up * g
    pts = [k + across * 0.12 - up * 0.02, k - across * 0.12 - up * 0.02,
           k + out * 0.16 - up * 0.11 + across * 0.07, k + out * 0.16 - up * 0.11 - across * 0.07,
           k - out * 0.15 - up * 0.12 + across * 0.08, k - out * 0.15 - up * 0.12 - across * 0.08,
           k + out * 0.11 + up * 0.08, k - out * 0.09 + up * 0.09, k + up * 0.13 + across * 0.06, k + up * 0.13 - across * 0.06,
           k - up * 0.13 + out * 0.02]
    S.mass(bone, OLIVE, pts)


def leg(n):
    hip, knee, foot = leg_joints(f"leg{n}")
    upper, lower = f"leg{n}.upper", f"leg{n}.lower"
    out = Vector((foot[0] - hip[0], 0, foot[2] - hip[2])).normalized()
    across = Vector((-out.z, 0, out.x))
    frame = {"side": across, "front": out}
    front = n in (2, 3)       # the pair the bite clip lifts: pale and a little heavier
    g = 1.3 if front else 1.0
    skin, dark = ("tan", "tan_dk") if front else ("leg", "leg_dk")
    S.joint(upper, dark, hip, 0.15 * g, 0.15 * g, grow=1.0, n=10)                                              # coxa
    S.limb(upper, skin, hip, knee, (0.125 * g, 0.155 * g), (0.105 * g, 0.125 * g), swell=1.1, sides=6, **frame)   # femur
    knee_cap(lower, knee, out, across, 1.15 * g)
    # the front shins bow outward between the fixed joints: ground shows between them and the head
    bow = (math.copysign(0.09, hip[0]), 0, 0) if front else None
    S.limb(lower, skin, knee, lerp(knee, foot, 0.7), (0.115 * g, 0.135 * g), (0.085 * g, 0.1 * g), bend=bow, swell=1.08, sides=6,
           **frame)
    S.loft(lower, dark, [(lerp(knee, foot, 0.62), 0.09 * g), (lerp(knee, foot, 0.74), 0.11 * g), (foot, 0.0)], sides=6)   # claw


def make():
    abdomen()
    thorax()
    head()
    for n in range(1, 9):
        leg(n)


def joints():
    out = {}
    for n in range(1, 9):
        hip, knee, foot = leg_joints(f"leg{n}")
        out[f"leg{n}.upper"], out[f"leg{n}.lower"] = (hip, knee), (knee, foot)
    return out


H.build("n00T", "spider", PALETTE, make, joints())
