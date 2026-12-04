"""Forest Troll Trapper (n02G), lendária, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n02G.py OUT_ID=n02G-v2 tools/blender/hand_review.sh n02G biped

Same troll as tools/blender/units/n02G.py (skeleton, pose constants, spear bone, grip word and build keywords
unchanged): lean and tall, a thick spear level at the left flank, bone beak mask, big burnt-orange head cloth with
its long end falling behind, petrol cape, cream net thrown over the shoulders and back, a skull on the belt.
What changed is the construction: one lofted skin per mass, a joint on every pivot, drawn outlines for cape, net
and kilt, hulls for skull, fists and scarf, a turned and lashed spear with a leaf blade.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "green": 0x5E9478, "green_dk": 0x44705A, "cape": 0x2C3A40, "cape_lt": 0x3C4E54, "cloth": 0xE0661C, "cloth_dk": 0xB04A16,
    "bone": 0xE6DCB8, "net": 0xDCCFA4, "net_dk": 0xB4A67C, "rope": 0xF07A1E, "wood": 0x7A4A2A, "iron": 0xC8CCD0,
    "belt": 0x7A4A2A, "shaft": 0xD0AE78, "arm": 0x82B898, "arm_dk": 0x669C80, "kilt": 0x8A3A22, "dark": 0x33282A,
    # v2: a light and a dark step of the masses
    "green_lt": 0x72A88A, "green_sh": 0x37594A, "cape_dk": 0x232E34, "cloth_lt": 0xF2853A, "bone_dk": 0xBDB28C,
    "iron_lt": 0xE6E9EC, "iron_dk": 0x8C929A, "shaft_dk": 0xA68856, "rope_dk": 0xC05C12, "arm_lt": 0x9CCDB0,
    "kilt_dk": 0x6A2A18, "pouch": 0x5C4838, "net_sh": 0x8E8260,
}
SKIN = ("green_lt", "green", "green_dk")
LEG = ("green", "green_dk", "green_sh")
ARM = ("arm_lt", "arm", "arm_dk")
FORE = ("arm", "arm_dk", "arm_dk")
CAPE = ("cape_lt", "cape", "cape_dk")
CLOTH = ("cloth_lt", "cloth", "cloth_dk")
BONE = ("bone", "bone", "bone_dk")
IRON = ("iron_lt", "iron", "iron_dk")
SHAFT = ("shaft", "shaft", "shaft_dk")
ROPE = ("rope", "rope", "rope_dk")

SH_X, SH_Y = 0.5, 2.0
# pose do papel (idle_caster / walk_caster): lança nivelada à frente na mão esquerda, por fora do flanco; mão direita livre
BUTT, TIP = Vector((0.68, 1.46, -0.90)), Vector((0.64, 1.68, 1.65))
ELBOW = {"L": (0.66, 1.52, -0.22), "R": (-0.60, 1.48, 0.06)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.36)), "R": (-0.58, 1.04, 0.24)}
AXIS = (TIP - BUTT).normalized()

# sections (height, half width, half depth front, back)
CHEST = S.body([(1.40, 0.27, 0.20, 0.19), (1.52, 0.265, 0.20, 0.18), (1.78, 0.37, 0.28, 0.23), (1.98, 0.42, 0.27, 0.25),
                (2.10, 0.30, 0.21, 0.21), (2.22, 0.17, 0.16, 0.16)])
HIPS = S.body([(1.00, 0.20, 0.17, 0.17), (1.10, 0.31, 0.23, 0.23), (1.32, 0.31, 0.23, 0.22), (1.48, 0.275, 0.205, 0.195),
               (1.56, 0.27, 0.20, 0.19)])
PEL = S.body([(1.46, 0.56, 0.30, 0.36), (1.56, 0.63, 0.34, 0.40), (1.70, 0.66, 0.37, 0.38), (1.92, 0.69, 0.37, 0.38), (2.07, 0.64, 0.32, 0.33),
              (2.15, 0.46, 0.27, 0.28), (2.2, 0.27, 0.23, 0.24)], origin=(0, 0, -0.03))
TURB = S.body([(2.50, 0.26, 0.24, 0.28), (2.58, 0.34, 0.30, 0.36), (2.72, 0.34, 0.32, 0.37), (2.85, 0.26, 0.27, 0.31),
               (2.94, 0.12, 0.13, 0.17)], origin=(0, 0, -0.01))
BACK = Vector((0, 1, 0.15)).normalized()        # the cape's fall: down and a little back


def head():
    # skull and jaw: one skin, jaw pushed ahead of the brow
    S.loft("head", SKIN, [((0, 2.08, 0.03), 0.15, 0.15, 0.15), ((0, 2.18, 0.07), 0.2, 0.23, 0.17), ((0, 2.3, 0.08), 0.215, 0.25, 0.19),
                          ((0, 2.46, 0.06), 0.21, 0.2, 0.2), ((0, 2.62, 0.04), 0.18, 0.18, 0.18)], sides=8, axis=Y)
    # scarf round the neck, its point hanging on the chest
    S.hull("head", "cloth_dk", S.ring_points([((0, 2.0, 0.0), 0.33, 0.29, 0.27), ((0, 2.14, 0.02), 0.31, 0.29, 0.25),
                                              ((0, 2.3, 0.03), 0.21, 0.2, 0.21)], sides=8, axis=Y) + [Vector((0, 1.8, 0.3))])
    # head cloth (the legendary's top piece): a wound turban, one wrap across it, a knot, the long end falling behind
    S.loft("head", CLOTH, [TURB(y) for y in (2.50, 2.58, 2.72, 2.85, 2.94)], sides=9, **TURB.frame)
    S.band("head", "cloth_dk", TURB, [(-0.3, 2.56), (0.0, 2.66), (0.3, 2.8)], 0.11, lift=0.04)
    S.band("head", "cloth_dk", TURB, [(0.3, 2.58), (-0.28, 2.76)], 0.11, face=-1, lift=0.04)
    S.hull("head", "cloth_lt", S.ball((0.0, 2.88, -0.2), (0.17, 0.13, 0.17), n=10), jitter=0.08, seed=2)
    tail = [((0, 2.84, -0.22), 0.2, 0.1), ((0, 2.7, -0.6), 0.25, 0.1), ((0, 2.36, -0.94), 0.22, 0.09), ((0, 1.9, -1.14), 0.17, 0.07),
            ((0, 1.56, -1.2), 0.0, 0.0)]
    S.loft("head", ("cloth", "cloth", "cloth_dk"), tail, sides=6, side=X, front=(0, 1, -1))
    # bone mask: a brow plate with a ridge, then the long beak
    S.hull("head", BONE, [Vector(p) for p in ((0.23, 2.62, 0.22), (-0.23, 2.62, 0.22), (0.26, 2.44, 0.26), (-0.26, 2.44, 0.26),
                                              (0.14, 2.3, 0.31), (-0.14, 2.3, 0.31), (0, 2.66, 0.31), (0, 2.48, 0.4), (0, 2.28, 0.35),
                                              (0.22, 2.6, 0.1), (-0.22, 2.6, 0.1), (0.25, 2.44, 0.12), (-0.25, 2.44, 0.12))])
    S.loft("head", BONE, [((0, 2.48, 0.3), 0.125, 0.11), ((0, 2.41, 0.58), 0.09, 0.09), ((0, 2.3, 0.96), 0.0, 0.0)],
           sides=4, shape="point", side=X, front=Y)
    for s in (-1, 1):
        # slanted eye slots, tusks up from the jaw, long ears
        S.box("head", "dark", (s * 0.12, 2.5, 0.325), (0.14, 0.065, 0.06), bevel=0.012, axes=(X + Y * (0.35 * s), Y, Z))
        S.loft("head", "bone", [((s * 0.13, 2.17, 0.24), 0.05, 0.05), ((s * 0.15, 2.28, 0.31), 0.04, 0.04), ((s * 0.16, 2.38, 0.33), 0.0, 0.0)],
               sides=4)
        S.loft("head", ("green_lt", "green", "green_dk"),
               [((s * 0.17, 2.4, 0.02), 0.07, 0.11), ((s * 0.36, 2.5, -0.03), 0.055, 0.1), ((s * 0.64, 2.66, -0.12), 0.0, 0.0)],
               sides=4, shape="point", side=Z, front=Y)


def cape():
    # pelerine: one skin over both shoulders, the arms come out from under it
    pel = S.loft("spine", "cape", [PEL(y) for y in (1.46, 1.56, 1.70, 1.92, 2.07, 2.15, 2.2)], sides=12, **PEL.frame)
    S.cut(pel, (0, 1.66, 0.0), (0, -1, 0.42))            # hem: long behind, rising to the chest in front
    S.tritone(pel, CAPE)
    # the long cape behind: a ragged hem drawn in outline
    hem = [(0.58, 0.05), (-0.58, 0.05), (-0.66, -0.6), (-0.6, -1.04), (-0.42, -0.9), (-0.22, -1.14), (0.0, -0.94), (0.22, -1.16),
           (0.42, -0.92), (0.6, -1.06), (0.66, -0.6)]
    S.profile("spine", "cape", hem, 0.12, origin=(0, 1.95, -0.27), u=X, v=BACK)
    # the net: a yoke over the shoulders and a pointed fall on the back, two wide dark meshes across it, sinkers on the hem
    yoke = S.belt("spine", "net", PEL, 1.84, 2.17, lift=0.05)
    S.cut(yoke, (0, 2.08, 0.16), (0, -1, 0.9))           # it lies on the shoulders and back, not across the chest
    o = (0, 2.06, -0.4)
    fall = [(0.5, 0.0), (-0.5, 0.0), (-0.54, -0.46), (-0.32, -0.84), (-0.1, -0.62), (0.14, -0.9), (0.36, -0.6), (0.54, -0.46)]
    S.profile("spine", "net", fall, 0.18, origin=o, u=X, v=BACK)
    S.profile("spine", "net_dk", [(-0.5, -0.1), (-0.5, -0.24), (0.2, -0.8), (0.3, -0.7)], 0.22, origin=o, u=X, v=BACK)
    S.profile("spine", "net_dk", [(0.5, -0.06), (0.5, -0.2), (-0.26, -0.74), (-0.36, -0.64)], 0.22, origin=o, u=X, v=BACK)
    for a, b in ((-0.32, -0.86), (0.14, -0.92)):
        S.hull("spine", "net_sh", S.ball(Vector(o) + X * a + BACK * b, 0.1, n=8))


def torso():
    S.loft("spine", SKIN, [CHEST(y) for y in (1.40, 1.52, 1.78, 1.98, 2.10, 2.22)], sides=12, **CHEST.frame)
    S.loft("pelvis", LEG, [HIPS(y) for y in (1.00, 1.10, 1.32, 1.48, 1.56)], sides=12, **HIPS.frame)
    S.belt("pelvis", "belt", HIPS, 1.40, 1.56, lift=0.035)
    p, n = S.on(HIPS, 0.0, 1.48)
    S.box("pelvis", "rope", p + n * 0.04, (0.2, 0.16, 0.08), bevel=0.025)                       # buckle: the low accent
    # loincloth: a ragged apron in front, a shorter one behind
    S.profile("pelvis", "kilt", [(0.25, 0.0), (-0.25, 0.0), (-0.22, -0.34), (-0.1, -0.3), (0.0, -0.52), (0.1, -0.38), (0.2, -0.44)],
              0.07, origin=(0, 1.46, 0.235), u=X, v=(0, 1, -0.06))
    S.profile("pelvis", "kilt_dk", [(0.27, 0.0), (-0.27, 0.0), (-0.24, -0.3), (0.0, -0.4), (0.24, -0.3)], 0.07,
              origin=(0, 1.44, -0.22), u=X, v=(0, 1, 0.08))
    # the skull at the left hip: cranium, muzzle, two dark sockets
    c = Vector((0.37, 1.33, 0.22))
    S.hull("pelvis", BONE, S.ball(c, (0.17, 0.16, 0.19), n=14) + [c + Vector(q) for q in ((0.09, -0.26, 0.1), (-0.07, -0.26, 0.12),
                                                                                         (0.08, -0.24, 0.0), (-0.06, -0.24, 0.02))])
    for dx in (-0.065, 0.085):
        S.box("pelvis", "dark", c + Vector((dx, -0.03, 0.165)), (0.085, 0.08, 0.06), bevel=0.015)
    # the fire pot at the right hip: a turned pouch with a neck
    S.lathe("pelvis", ("pouch", "pouch", "dark"), (-0.38, 1.12, 0.14), (-0.36, 1.48, 0.14),
            [(0.0, 0.0), (0.13, 0.1), (0.17, 0.4), (0.13, 0.72), (0.075, 0.8), (0.095, 1.0)], sides=7)


def fist(bone, tone, centre, axis, r):
    S.hull(bone, tone, S.ball(centre, (r, r * 0.8, r * 1.05), n=12, axis=axis), jitter=0.06, seed=5)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, 0.0)), Vector(ELBOW[side]), Vector(WRIST[side])
    # the shoulder mass stays on the trunk (the throwing arm never comes loose), the arm's own cap turns inside it
    S.hull("spine", "arm_dk", S.ball((s * (SH_X - 0.04), SH_Y, 0.0), (0.17, 0.2, 0.2), n=12))
    S.joint(up, ARM, sh, 0.17, 0.17, grow=1.12)
    S.limb(up, ARM, sh, elbow, (0.165, 0.175), (0.13, 0.135), swell=1.1)
    S.joint(fore, "arm_dk", elbow, 0.135, 0.14, grow=1.12)
    if s > 0:           # the spear hand: forearm into a fist closed round the shaft
        S.limb(fore, FORE, elbow, elbow.lerp(wrist, 0.86), 0.135, (0.125, 0.115), swell=1.2)
        fist(fore, "arm", wrist, AXIS, 0.185)
    else:               # the free hand hangs open and heavy; the rope coil is wound on this forearm
        S.limb(fore, FORE, elbow, wrist, 0.135, (0.12, 0.11), swell=1.2)
        fist(fore, "arm", elbow.lerp(wrist, 1.22), wrist - elbow, 0.17)
        S.lathe(fore, ROPE, elbow.lerp(wrist, 0.2), elbow.lerp(wrist, 0.86),
                [(0.15, 0.0), (0.215, 0.1), (0.18, 0.3), (0.225, 0.45), (0.185, 0.64), (0.215, 0.82), (0.15, 1.0)], sides=7)


def leg(s, side):
    hip, knee, ankle = Vector((s * 0.22, 1.25, 0.0)), Vector((s * 0.25, 0.65, 0.02)), Vector((s * 0.27, 0.1, 0.0))
    x = s * 0.27
    S.joint(f"thigh.{side}", "green", hip, 0.2, 0.2, grow=1.0)
    S.limb(f"thigh.{side}", LEG, hip, knee, (0.2, 0.21), (0.145, 0.15), bend=(s * 0.02, 0, 0.03), swell=1.12)
    S.joint(f"shin.{side}", "green_dk", knee, 0.15, 0.15, grow=1.12)
    S.limb(f"shin.{side}", ("green_dk", "green_dk", "green_sh"), knee, ankle + Vector((0, 0.06, 0)), (0.145, 0.14, 0.16), (0.105, 0.11),
           bend=(0, 0, -0.03), swell=1.15)
    S.joint(f"foot.{side}", "green_dk", ankle + Vector((0, 0.06, 0)), 0.115, 0.115, grow=1.15)
    # a long bare troll foot: heel, instep, then two broad toes
    S.loft(f"foot.{side}", ("green", "green_dk", "green_sh"),
           [((x, 0.1, -0.16), 0.09, 0.08), ((x, 0.12, -0.04), 0.13, 0.12), ((x, 0.1, 0.2), 0.165, 0.1), ((x, 0.075, 0.36), 0.175, 0.075)],
           sides=6, side=X, front=Y, axis=Z)
    for dx, w, reach in ((-s * 0.085, 0.095, 0.6), (s * 0.085, 0.08, 0.54)):
        S.loft(f"foot.{side}", ("green", "green_dk", "green_sh"),
               [((x + dx, 0.075, 0.3), w, 0.075), ((x + dx, 0.07, reach - 0.08), w * 0.9, 0.065), ((x + dx, 0.045, reach), w * 0.5, 0.035)],
               sides=5, side=X, front=Y, axis=Z)


def spear():
    """On its own bone (thrown): a turned shaft with a butt knob, an orange lashing, a broad leaf blade lying flat."""
    def at(t):
        return BUTT.lerp(TIP, t)
    S.lathe("spear", SHAFT, BUTT, at(0.72), [(0.0, -0.035), (0.15, -0.015), (0.16, 0.03), (0.115, 0.07), (0.115, 0.6), (0.125, 1.0)], sides=6)
    S.lathe("spear", ROPE, at(0.635), at(0.735), [(0.13, 0.0), (0.2, 0.15), (0.17, 0.5), (0.2, 0.8), (0.13, 1.0)], sides=6)
    blade = [(at(0.725), 0.1, 0.09), (at(0.775), 0.15, 0.1), (at(0.85), 0.35, 0.1), (at(0.92), 0.24, 0.075), (TIP, 0.0, 0.0)]
    S.loft("spear", IRON, blade, sides=4, shape="point", side=X, front=Y, axis=AXIS)


def make():
    head()
    cape()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
    spear()


def joints():
    out = {"head": ((0, 2.2, 0.08), (0, 2.72, 0.1))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * 0.22, 1.25, 0), (s * 0.25, 0.65, 0.02))
        out[f"shin.{side}"] = ((s * 0.25, 0.65, 0.02), (s * 0.27, 0.1, 0))
        out[f"foot.{side}"] = ((s * 0.27, 0.1, 0), (s * 0.27, 0.06, 0.5))
    return out


# a lança é arremessada: osso próprio na mão esquerda, some depois do golpe e volta no fim do clipe (hand_unit._thrown)
BLADE = TIP - Vector(WRIST["L"])
SPEAR = [("spear", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (TIP - BUTT).normalized() * 0.6))]
H.build("n02G", "biped", PALETTE, make, joints(), extras=SPEAR, thrown="spear",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f};R:-", own_arm=True, faced=True,
        dropped=(0.25, -0.15, -0.95))
