"""Night Elf Wisp Builder (builder_nightelf, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/builder_nightelf.py OUT_ID=builder_nightelf-v2 tools/blender/hand_review.sh builder_nightelf biped

Same skeleton, pose constants, overlays and build call as tools/blender/units/builder_nightelf.py. The hooded elf
surveyor of the night: an orchid hood drawn as one skin from the silver rim round the face over the crown to a tip
hanging behind (the faction's hood: n01Z, e007), glowing eyes on a dark face inside it, a slate-violet poncho as one
skin with lighter shoulders and a silver hem that falls to a point in front and to a long one behind, two silver straps
crossed on it, the grey satchel on the right hip, the lit lantern on the left, tall folded boots, and the thick staff
with the pale crescent in the profile plane in the left fist.
The grip is measured from two vertices on forearm.L (anim_refresh.grips): the highest one, the crescent's upper horn
(PEAK), and the one farthest from it, on the foot ring of the shaft. The shaft and its ring are the original's pieces;
the crescent is one skin whose upper horn ends in PEAK and which nowhere stands higher.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's, plus a step up or down for the masses built as one skin
    "cloak": 0x5A4F8C, "cloak_dk": 0x443A6C, "trim": 0xA2A4AE, "legs": 0x3A3356, "boot": 0x4F446C, "boot_dk": 0x3B3253,
    "skin": 0x4C4568, "face": 0x2A2438, "ear": 0x7A56A4, "eye": 0xD060FF, "staff": 0x8A82B4, "silver": 0xB4B7BF,
    "lantern": 0x2E2A3C, "glow": 0xE6C8FF, "bag": 0x8E9098, "clasp": 0x9A58D0, "belt": 0x2F2A42,
    "hood": 0xB060C8, "hood_lt": 0xD08CE4, "moon": 0xDDE2EC,
    "cloak_lt": 0x7468A8,
    "hood_dk": 0x8E4AA6, "moon_lt": 0xF0F3F8, "moon_dk": 0xB6BDD0, "legs_lt": 0x4A4270, "boot_lt": 0x62568A,
    "skin_lt": 0x645C88, "bag_dk": 0x70727C, "staff_dk": 0x6A6296, "sole": 0x2A2440,
    "cloak_sh": 0x332B55, "hood_top": 0xDA94F0, "legs_dk": 0x2C2744,
}
HOOD_SIDE = ("hood_top", "hood_lt", "hood", "hood_dk", "hood_dk", "hood", "hood", "hood_lt")
LEGS = ("legs_lt", "legs", "legs_dk")
BOOT = ("boot_lt", "boot", "boot_dk")
SKIN = ("skin_lt", "skin", "skin")

HIP, KNEE, ANKLE, WAIST, NECK, TOP = 1.25, 0.7, 0.2, 1.58, 2.2, 2.72
LEG_X, KNEE_X, SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.18, 0.2, 0.36, 2.15, 0.42, 1.6, 1.3
HAND = (0.6, 1.76, 0.47)      # punho esquerdo medido na prancha
STAFF_A, STAFF_B = (0.6, 0.0, 0.3), (0.6, 2.72, 0.56)    # cajado quase a prumo, passa pelo punho: pe e topo
STAFF_DIR = tuple(STAFF_B[i] - STAFF_A[i] for i in range(3))

CHEST = S.body([(1.5, 0.26, 0.22), (1.6, 0.26, 0.21), (1.86, 0.34, 0.26), (2.1, 0.36, 0.27), (2.24, 0.2, 0.18)])
HIPS = S.body([(1.03, 0.21, 0.18), (1.14, 0.29, 0.22), (1.29, 0.31, 0.24), (1.48, 0.27, 0.22), (1.56, 0.255, 0.21)])
PONCHO = S.body([(1.6, 0.61, 0.45), (1.8, 0.59, 0.43), (2.05, 0.49, 0.37), (2.3, 0.27, 0.27)], origin=(0, 0, -0.015))


# ---------------------------------------------------------------- head: face, ears, hood
def head():
    """A narrow dark face with a lighter brow and nose plane and two large glowing eyes; a short ear out of each side
    of the hood."""
    z = 0.05
    S.loft("head", SKIN, [((0, 2.15, z), 0.08, 0.09), ((0, 2.23, z), 0.105, 0.15, 0.11), ((0, 2.34, z), 0.15, 0.19, 0.13),
                          ((0, 2.47, z), 0.16, 0.19, 0.13), ((0, 2.58, z - 0.01), 0.125, 0.14, 0.11)], sides=8, axis=Y)
    S.hull("head", "skin_lt", [(-0.15, 2.47, z + 0.1), (0.15, 2.47, z + 0.1), (-0.12, 2.46, z + 0.21), (0.12, 2.46, z + 0.21),
                               (-0.11, 2.56, z + 0.1), (0.11, 2.56, z + 0.1), (0, 2.57, z + 0.15), (0, 2.46, z + 0.24)])     # brow
    S.hull("head", "skin_lt", [(0, 2.47, z + 0.2), (-0.05, 2.3, z + 0.17), (0.05, 2.3, z + 0.17), (0, 2.3, z + 0.28),
                               (0, 2.27, z + 0.18)])                                                                        # nose
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.085, 2.405, z + 0.185), (0.11, 0.065, 0.06), bevel=0.012)
        S.loft("head", ("ear", "ear", "skin"), [((s * 0.2, 2.42, 0.02), 0.1, 0.055), ((s * 0.36, 2.53, -0.04), 0.075, 0.045),
                                                ((s * 0.52, 2.66, -0.13), 0.0, 0.0)], sides=4, shape="point", side=Y, front=Z)


def hood():
    """The orchid hood: one skin from the silver rim round the face, leaned back so the match camera looks in, over
    the crown (lighter on top) to a tip hanging behind; its cowl lies on the poncho's neck."""
    def ring(c, hw, hh, peak=0.0, lean=0.0):
        pts = []
        for i in range(8):
            a = math.pi * i / 4
            up = math.cos(a)
            pts.append(Vector((c[0] + hw * math.sin(a), c[1] + hh * up + (peak if i == 0 else 0.0), c[2] + lean * up)))
        return pts
    tip = Vector((0, 2.36, -0.58))
    rings = [ring((0, 2.41, 0.19), 0.225, 0.27, peak=0.05, lean=-0.07), ring((0, 2.415, 0.14), 0.26, 0.3, peak=0.06, lean=-0.065),
             ring((0, 2.43, 0.02), 0.335, 0.33, peak=0.04, lean=-0.03), ring((0, 2.45, -0.14), 0.34, 0.32),
             ring((0, 2.5, -0.36), 0.21, 0.19), [tip] * 8]
    S.skin("head", "face", rings, paint=lambda k, i: "trim" if k == 0 else HOOD_SIDE[i])
    S.loft("spine", ("hood", "hood_dk", "hood_dk"), [((0, 2.13, -0.015), 0.395, 0.3, 0.3), ((0, 2.2, -0.015), 0.37, 0.285, 0.285),
                                                     ((0, 2.32, -0.015), 0.22, 0.2, 0.21)], sides=16, axis=Y)


# ---------------------------------------------------------------- trunk, poncho, straps, satchel, lantern
DROP = {0: 0.2, 1: 0.11, 15: 0.11, 8: 0.42, 7: 0.24, 9: 0.24, 6: 0.07, 10: 0.07}       # the hem's two points: front and back


def poncho_ring(t, k, under=0.0):
    """16 points round the poncho at height t (point 0 in front), each lowered by its share k of the hem's drop;
    `under` draws the ring in (the lip under the hem)."""
    c, w, f, b = PONCHO(t)
    out = []
    for i in range(16):
        a = i * math.pi / 8
        d = (f if math.cos(a) > 0 else b) - under
        back = -0.1 * k * DROP.get(i, 0.0) if 6 <= i <= 10 else 0.0             # the back point hangs clear of the hips
        out.append((c.x + (w - under) * math.sin(a), t - k * DROP.get(i, 0.0), c.z + d * math.cos(a) + back))
    return out


def torso():
    S.loft("spine", LEGS, [CHEST(t) for t in (1.5, 1.6, 1.86, 2.1, 2.24)], sides=10, **CHEST.frame)
    S.loft("pelvis", LEGS, [HIPS(t) for t in (1.03, 1.14, 1.29, 1.48, 1.56)], sides=10, **HIPS.frame)
    S.belt("pelvis", "belt", HIPS, WAIST - 0.14, WAIST + 0.04, lift=0.03, sides=10)


def poncho():
    """One broad skin to the elbows: lighter shoulders, the body tone, a darker under-plane above a broad silver hem
    falling to a point in front and a long one behind, a dark lip under it. Two silver straps crossed on the chest."""
    rings = [poncho_ring(2.3, 0.0), poncho_ring(2.05, 0.12), poncho_ring(1.86, 0.5), poncho_ring(1.73, 0.9),
             poncho_ring(1.61, 1.0), poncho_ring(1.63, 1.0, under=0.14)]
    tones = ("cloak_lt", "cloak", "cloak_sh", "trim", "cloak_dk")
    S.skin("spine", "cloak_dk", rings, paint=lambda k, i: tones[k])
    for s in (-1, 1):
        S.band("spine", "silver", PONCHO, [(s * 0.38, 2.08), (-s * 0.3, 1.82)], 0.12, lift=0.04, sink=0.07)


def carry():
    """The grey satchel on the right hip with its silver flap and violet clasp; the lantern beside the left hip on a
    silver hook from the belt: dark foot and roof, a tall lit glass between, clear of the thigh and of the staff's
    swing (the attack sweeps the shaft past x 0.63)."""
    b = "pelvis"
    S.box(b, ("bag", "bag", "bag_dk"), (-0.31, 1.32, 0.02), (0.42, 0.34, 0.17), bevel=0.035, axes=(Z, Y, -X), taper=0.85)
    S.box(b, "silver", (-0.37, 1.43, 0.02), (0.44, 0.17, 0.1), bevel=0.03, axes=(Z, Y, -X), taper=0.9)
    S.box(b, "clasp", (-0.42, 1.36, 0.02), (0.11, 0.15, 0.06), bevel=0.02, axes=(Z, Y, -X))
    a, e = Vector((0.49, 0.84, 0.0)), Vector((0.49, 1.4, 0.0))     # tall and narrow: between the thigh and the staff's swing
    S.lathe(b, "lantern", a, e, [(0.07, 0.0), (0.13, 0.05), (0.145, 0.15), (0.12, 0.18)], sides=6)
    S.lathe(b, "glow", a, e, [(0.12, 0.15), (0.14, 0.19), (0.14, 0.7), (0.12, 0.74)], sides=6)
    S.lathe(b, "lantern", a, e, [(0.11, 0.7), (0.145, 0.74), (0.08, 0.9), (0.03, 0.98)], sides=6)
    S.ring(b, "silver", (0.49, 1.44, 0.0), Z, 0.065, 0.028, segments=8, sides=4)
    S.limb(b, "silver", Vector((0.27, 1.52, 0.0)), Vector((0.465, 1.5, 0.0)), (0.035, 0.035), (0.03, 0.03), sides=4)


# ---------------------------------------------------------------- limbs
def leg(s, side):
    """Slim dark thigh, a knee mass, a tall boot with a calf under its turned-down cuff, a foot with a toe and a sole."""
    x = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.04, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", LEGS, hip, knee, (0.17, 0.22), (0.14, 0.16), swell=1.06, sides=8)
    sh = f"shin.{side}"
    S.joint(sh, "boot_dk", knee + Z * 0.02, 0.15, 0.15, grow=1.08, n=12)
    S.loft(sh, BOOT, [(knee.lerp(ankle, -0.1), 0.145, 0.16), (knee.lerp(ankle, 0.06), 0.165, 0.18), (knee.lerp(ankle, 0.36), 0.165, 0.17, 0.2),
                      (ankle + Y * 0.02, 0.13, 0.145)], sides=8)
    S.loft(sh, "boot_dk", [(knee.lerp(ankle, -0.14), 0.155, 0.17), (knee.lerp(ankle, -0.1), 0.185, 0.2), (knee.lerp(ankle, 0.1), 0.195, 0.21),
                           (knee.lerp(ankle, 0.17), 0.165, 0.18)], sides=8)
    f = f"foot.{side}"
    S.loft(f, BOOT, [((x, 0.13, -0.16), 0.09, 0.06, 0.06), ((x, 0.15, -0.1), 0.13, 0.1, 0.09), ((x, 0.17, 0.03), 0.14, 0.13, 0.1),
                     ((x, 0.13, 0.2), 0.135, 0.09, 0.07), ((x, 0.1, 0.34), 0.11, 0.06, 0.05), ((x, 0.09, 0.41), 0.065, 0.04, 0.04)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.03, -0.17), 0.1, 0.03), ((x, 0.03, -0.1), 0.135, 0.03), ((x, 0.03, 0.2), 0.145, 0.03),
                       ((x, 0.03, 0.36), 0.115, 0.03), ((x, 0.03, 0.42), 0.07, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def sleeve(side, shoulder, elbow, wrist):
    """A dark sleeve to the elbow from under the poncho, an elbow mass, a bare forearm, a flared silver cuff."""
    up_, fore = f"arm.{side}", f"forearm.{side}"
    d = (wrist - elbow).normalized()
    S.joint(up_, "cloak_dk", shoulder, 0.13, 0.135, grow=1.05, n=12)
    S.limb(up_, "cloak_dk", shoulder, elbow, (0.13, 0.14), (0.11, 0.115), swell=1.04, sides=8)
    S.joint(fore, "cloak", elbow, 0.11, 0.115, grow=1.12, n=12)
    S.limb(fore, SKIN, elbow, wrist, (0.1, 0.105), (0.08, 0.085), swell=1.15, sides=8)
    a, b = elbow.lerp(wrist, 0.6), elbow.lerp(wrist, 0.97)
    S.loft(fore, "silver", [(a - d * 0.01, 0.085, 0.09), (a + d * 0.03, 0.12, 0.125), (b - d * 0.02, 0.115, 0.12), (b, 0.085, 0.09)], sides=8)


def arms():
    """Right: hanging, an open violet hand. Left: bent forward to the staff, the fist closed round it, thumb along
    the shaft."""
    wr = Vector((-EL_X, WR_Y - 0.1, 0.04))
    sleeve("R", Vector((-SH_X, SH_Y + 0.02, 0)), Vector((-EL_X, EL_Y, -0.04)), wr)
    S.loft("forearm.R", ("ear", "ear", "skin"), [(wr + Y * 0.02, 0.07, 0.075), (wr + Vector((0, -0.09, 0.02)), 0.085, 0.1),
                                                 (wr + Vector((0, -0.18, 0.04)), 0.08, 0.09), (wr + Vector((0, -0.25, 0.05)), 0.045, 0.05)],
           sides=6)
    S.loft("forearm.R", "ear", [(wr + Vector((0.03, -0.04, 0.08)), 0.035, 0.04), (wr + Vector((0.04, -0.12, 0.12)), 0.04, 0.045),
                                (wr + Vector((0.04, -0.17, 0.13)), 0.02, 0.025)], sides=6)
    hand = Vector(HAND)
    sleeve("L", Vector((SH_X, SH_Y + 0.02, 0)), Vector((EL_X, EL_Y, 0.04)), hand + Vector((-0.03, -0.06, -0.1)))
    run = Vector(STAFF_DIR).normalized()
    S.hull("forearm.L", ("ear", "ear", "skin"), S.ball(hand + Vector((-0.02, 0.0, -0.01)), (0.135, 0.12, 0.135), n=14, axis=run))
    S.loft("forearm.L", "ear", [(hand + Vector((-0.07, -0.02, 0.09)), 0.04, 0.045), (hand + Vector((-0.07, 0.1, 0.1)), 0.04, 0.045),
                                (hand + Vector((-0.06, 0.16, 0.1)), 0.02, 0.025)], sides=6)


# ---------------------------------------------------------------- the moon staff
MOON = (STAFF_B[0], STAFF_B[1] + 0.3, STAFF_B[2] - 0.02)        # the crescent's centre, the original's
PEAK = Vector((0.6, 3.44604, 0.40604))      # the original's highest vertex: the tip the grip is measured to
# turn round MOON (0 = forward, 90 = up), outer reach, width: from the upper horn round the back and under to the front
CRESCENT = ((128, 0.478, 0.16), (154, 0.515, 0.26), (192, 0.545, 0.33), (240, 0.555, 0.36), (288, 0.545, 0.33), (326, 0.515, 0.26),
            (352, 0.478, 0.16))


def moon_ring(turn, reach, width):
    """One section of the crescent: a lens, an edge outside and inside, thick between."""
    t = math.radians(turn)
    e, c = Vector((0, math.sin(t), math.cos(t))), Vector(MOON)
    thick = min(0.13, 0.04 + 0.3 * width)
    outer, inner = c + e * reach, c + e * (reach - width)
    a, b = c + e * (reach - width * 0.3), c + e * (reach - width * 0.72)
    return [outer, a + X * thick, b + X * thick, inner, b - X * thick, a - X * thick]


def staff():
    """The original's thick shaft and silver ring (the foot ring carries the grip's other end); a dark wrap where the
    fist holds it and a silver shoe; the crescent is one pale skin in the profile plane, horns up and forward."""
    f = "forearm.L"
    bx, by, bz = STAFF_B
    H.frustum(f, "staff", STAFF_A, STAFF_B, (0.085, 0.085), (0.075, 0.075), sides=6)
    H.frustum(f, "silver", (bx, by - 0.14, bz - 0.013), STAFF_B, (0.095, 0.095), (0.1, 0.1), sides=6)     # anel sob a lua
    S.lathe(f, "staff_dk", STAFF_A, STAFF_B, [(0.08, 0.53), (0.1, 0.55), (0.1, 0.74), (0.08, 0.76)], sides=6)
    S.lathe(f, "silver", STAFF_A, STAFF_B, [(0.08, 0.025), (0.1, 0.04), (0.1, 0.1), (0.08, 0.12)], sides=6)
    t = math.radians(374)
    front = Vector(MOON) + Vector((0, math.sin(t), math.cos(t))) * 0.45
    rings = [[PEAK] * 6, *(moon_ring(*row) for row in CRESCENT), [front] * 6]
    tones = ("moon_lt", "moon", "moon_dk", "moon_dk", "moon", "moon_lt")
    S.skin(f, "moon", rings, paint=lambda k, i: tones[i])


def make():
    head()
    hood()
    torso()
    poncho()
    carry()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arms()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0.04)), "forearm.L": ((EL_X, EL_Y, 0.04), HAND),
           "arm.R": ((-SH_X, SH_Y, 0), (-EL_X, EL_Y, 0)), "forearm.R": ((-EL_X, EL_Y, 0), (-EL_X, WR_Y - 0.1, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.07, 0.45))
    return out


def _hammer_arm(f, first, last, _hit):
    """Three builder staff-chops synced to tool_hammer's spine lean, keeping elbow.L bent naturally down/back."""
    t = (f - first) / max(last - first, 1)
    # (arm_pitch, arm_roll, fore_pitch, fore_roll): negative arm_pitch lifts upper arm forward-up;
    # fore_pitch stays <= +60 so the ~103 deg rest elbow always keeps >= 43 deg anatomical forward flexion.
    track = [
        (0.00, (-8, 6, 8, 0)),
        (0.03, (-52, 12, 18, -4)),      # wind-up 1: staff cocked high (-34 deg)
        (0.09, (-12, 6, 56, 0)),        # strike 1: staff chops crisp forward (+44 deg)
        (0.14, (-16, 6, 46, 0)),
        (0.22, (-30, 10, 22, -2)),
        (0.32, (-56, 12, 16, -4)),      # wind-up 2
        (0.41, (-12, 6, 58, 0)),        # strike 2
        (0.46, (-16, 6, 46, 0)),
        (0.55, (-30, 10, 22, -2)),
        (0.65, (-58, 12, 14, -4)),      # wind-up 3
        (0.74, (-12, 6, 58, 0)),        # strike 3
        (0.80, (-18, 8, 36, 0)),
        (0.90, (-12, 6, 16, 0)),
        (1.00, (-8, 6, 8, 0)),
    ]
    ap, ar, fp, fr = K.ease(track, t)
    return {"arm.L": (ap, 0, ar), "forearm.L": (fp, 0, fr)}, {}


def _cast_arm(f, first, last, _hit):
    """Staff lift in cast_staff: staff raised upright high ahead with anatomical elbow bend."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.30, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    return {"arm.L": (-62 * w, 0, 14 * w), "forearm.L": (56 * w, 0, -6 * w)}, {}


def animate(arm):
    K.overlay(arm, {"attack": (_hammer_arm, ("arm.L", "forearm.L")), "spell": (_cast_arm, ("arm.L", "forearm.L"))})


H.build("builder_nightelf", "biped", PALETTE, make, joints(), dropped="ground", flat=True, faced=True, keyed=animate)
