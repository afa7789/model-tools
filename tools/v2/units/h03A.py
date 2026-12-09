"""Defender (h03A, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/h03A.py OUT_ID=h03A-v2 tools/blender/hand_review.sh h03A biped

Same skeleton, pose constants and build call as tools/blender/units/h03A.py. The upgrade of the Footman (hfoo): the
same stocky trench soldier in the Footman's construction (one trunk skin with the chest forward and a sloped lighter
yoke, leather straps lying on the body, a belted coat skirt soft on the thighs, shoulder caps and elbows on the
pivots, a heel-to-toe boot on a sole), here the senior form: a long greatcoat to the knee, an iron bucket helmet with
a visor slit under a flared crown, tall boots, and in place of the rifle the slate tower shield (one thick
three-plane mass, a pale crest, one cream cross that wraps onto the wings, a steel boss, the amber lamp on the
crest's left slope, clear of the visor) with a broad trench knife low in the right hand.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus an under tone for the steel, a boot top and a sole
    "coat": 0x55624C, "coat_dk": 0x3F4838, "coat_lt": 0x74826A, "helmet": 0xB4B9C0, "helmet_dk": 0x80858C, "visor": 0x33363C,
    "shield": 0x5A6172, "shield_dk": 0x454A58, "shield_lt": 0x8990A0, "cross": 0xE9DCC0, "strap": 0x5B3E2B, "pouch": 0x4A4C36,
    "boot": 0x3A3632, "breech": 0x3C4040, "glove": 0x5A3E2C, "blade": 0xDDE1E5, "lamp": 0xFFB02A, "lamp_fr": 0x5A4630,
    "steel_dk": 0x62676F, "boot_lt": 0x514A44, "sole": 0x24211F, "pouch_lt": 0x63654A, "glove_lt": 0x74523A,
}
STEEL = ("helmet", "helmet_dk", "steel_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_Z = 1.12, 0.62, 0.17, 0.22, 0.05
WAIST, NECK, TOP = 1.4, 2.15, 2.7
SKIRT_MID = 1.0
ZC = -0.03
# braços: o esquerdo dobra à frente até a barra de trás do escudo, o direito desce com a faca; mesmos comprimentos
SH_L, EL_L, WR_L = (0.5, 2.12, 0.0), (0.6, 1.62, 0.02), (0.46, 1.52, 0.5)
# o direito dobra à frente na altura do cinto, antebraço na linha da faca de trincheira (a estocada sai do braço todo)
SH_R, EL_R, WR_R = (-0.5, 2.12, 0.0), (-0.66, 1.52, -0.22), (-0.6, 1.42, 0.44)

# the trunk: (height, half width, front, back); the Footman's sections, a hand broader
CHEST = S.body([(1.28, 0.37, 0.3, 0.285), (1.4, 0.375, 0.305, 0.285), (1.6, 0.44, 0.345, 0.3), (1.86, 0.54, 0.4, 0.345),
                (2.02, 0.56, 0.375, 0.355), (2.11, 0.47, 0.32, 0.32), (2.2, 0.27, 0.235, 0.235)], origin=(0, 0, ZC))
SKIRT = ((1.36, 0.385, 0.32, 0.3), (1.14, 0.45, 0.375, 0.36), (0.86, 0.52, 0.44, 0.43), (0.58, 0.57, 0.485, 0.48))


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    """A section of an upright loft."""
    return ((x, y, z), rw, rf, rf if rb is None else rb)


FACE = [(0.21, -0.02), (0.235, 0.15), (0.12, 0.285), (0.0, 0.335), (-0.12, 0.285), (-0.235, 0.15), (-0.21, -0.02)]     # metres


def head():
    """Iron bucket helmet: a faceplate with a keel down its middle and one wide slit, a neck guard that flares and
    dips round the nape, a crown with the pale top the match camera sees."""
    b, z = "head", 0.08
    S.loft(b, "visor", [up(2.1, 0.15, 0.16, z=0.04), up(2.3, 0.2, 0.2, z=0.05), up(2.46, 0.2, 0.2, z=0.05)], sides=8, axis=Y)
    S.loft(b, ("helmet_dk", "helmet_dk", "steel_dk"), [up(2.22, 0.42, 0.06, 0.44, z=-0.02), up(2.27, 0.4, 0.14, 0.41, z=-0.02),
                                                       up(2.47, 0.3, 0.24, 0.31, z=0.02)], sides=10, axis=Y)
    S.loft(b, "helmet_dk", [((0, y, z), [(u * k, v * k) for u, v in FACE]) for y, k in ((2.19, 0.84), (2.25, 0.97), (2.5, 1.0))],
           axis=Y)
    S.box(b, "visor", (0, 2.395, z + 0.262), (0.4, 0.085, 0.16), bevel=0.02)                      # the slit
    S.loft(b, STEEL, [up(2.45, 0.31, 0.375, 0.31, z=z - 0.02), up(2.51, 0.31, 0.36, 0.31, z=z - 0.02),
                      up(2.61, 0.265, 0.29, 0.275, z=z - 0.02), up(2.685, 0.17, 0.185, 0.18, z=z - 0.02),
                      up(2.715, 0.06, 0.07, 0.07, z=z - 0.02)], sides=10, axis=Y)


def torso():
    """One coat skin, the yoke a tone up, the high collar standing round the neck, the leather X on the back."""
    b = "spine"
    S.loft(b, ("coat", "coat", "coat_dk"), [CHEST(t) for t in (1.34, 1.4, 1.6, 1.86, 2.02)], sides=12, **CHEST.frame)
    S.loft(b, "coat_lt", [CHEST(t) for t in (2.02, 2.11, 2.2)] + [up(2.23, 0.2, 0.18, z=ZC)], sides=12, **CHEST.frame)
    S.loft(b, "coat", [up(2.08, 0.22, 0.2, 0.22, z=ZC), up(2.16, 0.26, 0.235, 0.255, z=ZC), up(2.27, 0.295, 0.26, 0.29, z=ZC),
                       up(2.25, 0.2, 0.18, 0.2, z=ZC)], sides=8, axis=Y)
    for s in (-1, 1):
        S.band(b, "strap", CHEST, [(s * 0.36, 2.06), (0.0, 1.76), (-s * 0.31, 1.46)], 0.14, face=-1)


def coat():
    """Belt with a steel buckle, the greatcoat's skirt to the knee (open in a V at the front, lighter front panels, a
    dark pleat behind; the hem follows the thighs), two canvas pouches on the hips behind."""
    b = "pelvis"
    S.belt(b, "strap", CHEST, WAIST - 0.1, WAIST + 0.08, lift=0.035)
    p, n = S.on(CHEST, 0.0, WAIST - 0.01)
    S.box(b, "helmet_dk", p + n * 0.04, (0.22, 0.2, 0.08), bevel=0.03, axes=(X, Y, n))
    rings = [[(u, y, v + ZC) for u, v in S.pleated(w, f, k, folds=6, deep=0.05, gap=9, apex=0.84)] for y, w, f, k in SKIRT]

    def paint(_k, i):
        return "coat_lt" if i in (0, 1, 10, 11) else "coat_dk" if i in (5, 6, 12, 13) else None

    for part in S.skin(b, ("coat", "coat", "coat_dk"), rings, paint=paint):
        H.soft(part, hem)
    S.loft(b, "breech", [up(0.84, 0.3, 0.25), up(0.92, 0.4, 0.32), up(1.3, 0.37, 0.3)], sides=8, axis=Y)
    for c, n in (((0.45, 1.19, -0.25), (0.8, 0.1, -0.6)), ((-0.4, 1.2, -0.31), (-0.62, 0.1, -0.78))):
        c, n = Vector(c), Vector(n).normalized()
        ax = Y.cross(n).normalized()
        ay = n.cross(ax)
        S.box(b, "pouch", c, (0.27, 0.34, 0.2), bevel=0.04, axes=(ax, ay, n), taper=0.85)
        S.box(b, "pouch_lt", c + ay * 0.1 + n * 0.025, (0.29, 0.15, 0.2), bevel=0.035, axes=(ax, ay, n), taper=0.85)


def leg(s, side):
    """Breeches under the coat, a built knee, a tall boot with a turned top, a heel-to-toe foot on a sole."""
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, KNEE_Z)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", "breech", hip + Y * 0.04, knee, (0.21, 0.23), (0.18, 0.2), swell=1.1, sides=8)
    S.joint(f"shin.{side}", "boot_lt", knee, 0.19, 0.2, grow=1.08, n=12)
    S.limb(f"shin.{side}", "boot", knee, ankle, (0.195, 0.2, 0.21), (0.155, 0.165), swell=1.06, sides=8)
    f = f"foot.{side}"
    S.loft(f, "boot", [up(0.1, 0.18, 0.19, x=x, z=-0.03), up(0.26, 0.165, 0.175, x=x, z=-0.03), up(0.31, 0.15, 0.16, x=x, z=-0.03)],
           sides=8, axis=Y)
    S.loft(f, "boot", [((x, 0.115, -0.235), 0.12, 0.05, 0.06), ((x, 0.125, -0.2), 0.17, 0.085, 0.085), ((x, 0.13, 0.06), 0.195, 0.1, 0.09),
                       ((x, 0.115, 0.22), 0.195, 0.075, 0.075), ((x, 0.1, 0.38), 0.17, 0.065, 0.06), ((x, 0.085, 0.44), 0.11, 0.035, 0.045)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.03, -0.25), 0.15, 0.03), ((x, 0.03, -0.21), 0.18, 0.03), ((x, 0.03, 0.22), 0.21, 0.03),
                       ((x, 0.03, 0.4), 0.18, 0.03), ((x, 0.03, 0.46), 0.12, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def sleeve(side, shoulder, elbow, wrist):
    """Shoulder cap on the pivot, upper arm, elbow ball the forearm sinks into, a leather cuff flaring at the wrist."""
    a, f = f"arm.{side}", f"forearm.{side}"
    shoulder, elbow, wrist = Vector(shoulder), Vector(elbow), Vector(wrist)
    S.joint(a, ("coat_lt", "coat_lt", "coat"), shoulder + Vector((0, -0.03, 0)), 0.19, 0.19, grow=1.2, squash=0.85, n=14)
    S.limb(a, "coat_lt", shoulder, elbow, (0.165, 0.185), (0.14, 0.15), swell=1.08, sides=8)
    S.joint(f, "coat", elbow, 0.155, 0.16, grow=1.12, n=12)
    S.limb(f, "coat", elbow, elbow.lerp(wrist, 0.8), (0.16, 0.17), (0.125, 0.135), swell=1.06, sides=8)
    S.loft(f, "glove", [(elbow.lerp(wrist, 0.6), 0.13, 0.14), (elbow.lerp(wrist, 0.66), 0.165, 0.175),
                        (elbow.lerp(wrist, 0.82), 0.15, 0.16), (elbow.lerp(wrist, 0.97), 0.115, 0.125)], sides=8)


SHIELD_C, SHIELD_H, SHIELD_W, SHIELD_T = (0.14, 1.3, 0.78), 1.8, 0.33, 0.22
PITCH = math.radians(24)        # topo para trás, pé para a frente: a câmera alta vê a face dos DOIS lados
SY, SZ = Vector((0, math.cos(PITCH), -math.sin(PITCH))), Vector((0, math.sin(PITCH), math.cos(PITCH)))
SH_TOP, SH_BOT, WING = SHIELD_H / 2, -SHIELD_H / 2, 0.7
BOSS_Y, LAMP_X, GABLE = 0.14, 0.27, 0.12        # a low gable: the tower shield stays a tall rectangle


def sp(x, y, z=0.0):
    """Ponto do escudo (x para o lado, y ao longo da face, z para fora dela) em metros do modelo."""
    c, s = math.cos(PITCH), math.sin(PITCH)
    return (SHIELD_C[0] + x, SHIELD_C[1] + y * c + z * s, SHIELD_C[2] + z * c - y * s)


def wing_z(x):
    """The face of a wing: it leaves the middle plate's edge and folds back."""
    return 0.085 - (abs(x) - SHIELD_W) * 0.6


def shield_mass(fa):
    """Tower shield as one thick three-plane mass: a middle plate with a gabled top and chamfered foot, a wing each
    side folded back, the crest of all three a tone up (the edge the high camera sees)."""
    w = SHIELD_W
    outline = [(-w, SH_BOT + 0.1), (-0.22, SH_BOT), (0.22, SH_BOT), (w, SH_BOT + 0.1), (w, SH_TOP - GABLE), (0, SH_TOP), (-w, SH_TOP - GABLE)]
    pts = [sp(x * 0.9, (y - 0.02) * 0.95 + 0.02, SHIELD_T / 2) for x, y in outline]
    pts += [sp(x, y, z) for x, y in outline for z in (0.05, -SHIELD_T / 2)]
    plate = S.hull(fa, "shield", pts)
    S.split(plate, sp(0, SH_TOP - 0.28), SY, tone="shield_lt")
    for s in (-1, 1):
        pts = []
        for x, lo, hi in ((w - 0.03, SH_BOT + 0.1, SH_TOP - GABLE), (WING - 0.07, SH_BOT + 0.14, SH_TOP - 0.16), (WING, SH_BOT + 0.24, SH_TOP - 0.26)):
            pts += [sp(s * x, y, wing_z(x) - d) for y in (lo, hi) for d in (0.0, 0.18)]
        wing = S.hull(fa, "shield_dk", pts)
        S.split(wing, sp(0, SH_TOP - 0.4), SY, tone="shield_lt")


def shield_face(fa):
    """One bold cream cross with flared arms, its bar wrapping onto both wings (it reads from either team's side),
    the steel boss on its middle, the amber lamp standing on the crest's left slope."""
    w, z = SHIELD_W, SHIELD_T / 2 + 0.015
    cross = [(0.12, 0.12), (0.2, 0.42), (-0.2, 0.42), (-0.12, 0.12), (-w - 0.01, 0.2), (-w - 0.01, -0.2), (-0.12, -0.12),
             (-0.22, -0.62), (0.22, -0.62), (0.12, -0.12), (w + 0.01, -0.2), (w + 0.01, 0.2)]
    S.profile(fa, "cross", cross, 0.07, origin=sp(0, BOSS_Y, z), u=X, v=SY)
    for s in (-1, 1):
        pts = []
        for x, half in ((w - 0.02, 0.2), (WING + 0.015, 0.16)):
            pts += [sp(s * x, BOSS_Y + k * half, wing_z(x) + d) for k in (-1, 1) for d in (0.04, -0.1)]
        S.hull(fa, "cross", pts)
    c = Vector(sp(0, BOSS_Y, z))
    S.lathe(fa, ("helmet", "helmet_dk", "steel_dk"), c, c + SZ * 0.19, [(0.17, 0.0), (0.17, 0.25), (0.13, 0.6), (0.05, 1.0)], sides=8)
    lamp(fa, Vector(sp(LAMP_X, SH_TOP - GABLE * LAMP_X / w - 0.02, -0.02)))


def lamp(fa, foot):
    """The trench lantern on the crest's left slope, clear of the visor: a steel bracket shelf bolted to the shield,
    a dark foot, the amber glass inside four dark cage posts, a pitched dark cap with a carrying ring."""
    S.box(fa, "steel_dk", foot + Y * -0.03, (0.4, 0.1, 0.42), bevel=0.03)
    lo, hi = foot + Y * 0.0, foot + Y * 0.42
    S.lathe(fa, "lamp_fr", lo, hi, [(0.18, 0.0), (0.23, 0.05), (0.23, 0.17), (0.18, 0.21)], sides=4)
    S.lathe(fa, "lamp", lo, hi, [(0.2, 0.2), (0.2, 0.7)], sides=4)
    for sx, sz in S.CORNERS:
        S.box(fa, "lamp_fr", foot + Vector((sx * 0.145, 0.19, sz * 0.145)), (0.05, 0.24, 0.05), bevel=0.01)
    S.lathe(fa, "lamp_fr", lo, hi, [(0.2, 0.68), (0.26, 0.72), (0.11, 0.93), (0.06, 1.0)], sides=4)
    S.ring(fa, "steel_dk", hi + Y * 0.07, X, 0.08, 0.03, segments=8, sides=4)


def left_arm_shield():
    fa = "forearm.L"
    sleeve("L", SH_L, EL_L, WR_L)
    # barra de empunhadura atrás do escudo e a luva fechada nela: dorso da mão para trás, nós dos dedos para cima
    back = -SHIELD_T / 2 - 0.1
    S.lathe(fa, "strap", sp(-0.2, 0.38, back), sp(0.4, 0.38, back), [(0.04, 0.0), (0.055, 0.06), (0.055, 0.94), (0.04, 1.0)], sides=6)
    grip = Vector(sp(0.3, 0.38, back))
    S.hull(fa, ("glove_lt", "glove", "glove"), [grip + Vector((o * 0.135 * k, y, z)) for o in (-1, 1) for y, z, k in
                                                ((0.15, 0.03, 0.85), (0.13, -0.11, 1.0), (0.0, -0.17, 1.0), (-0.12, -0.12, 0.9),
                                                 (-0.14, 0.02, 0.8), (-0.05, 0.12, 0.9), (0.08, 0.13, 0.9))])
    shield_mass(fa)
    shield_face(fa)


KNIFE = (0.06, 0.98, 0.1)       # para fora, para a frente, para cima: faca de trincheira longa, à frente na altura do cinto


def right_arm_knife():
    """The closed glove (knuckles outward, thumb over the top) on a leather handle, a wide steel guard, a broad
    double-edged blade laid flat: pale on top, steel under, ending in the original's point."""
    fa = "forearm.R"
    sleeve("R", SH_R, EL_R, WR_R)
    grip = Vector(WR_R) + Vector((0, -0.02, 0.06))
    aim = Vector((-KNIFE[0], KNIFE[2], KNIFE[1])).normalized()
    kw = {"side": X, "front": Y, "axis": aim}
    S.loft(fa, "strap", [(grip - aim * 0.22, 0.05, 0.05), (grip - aim * 0.2, 0.07, 0.075), (grip + aim * 0.2, 0.06, 0.065)], sides=6, **kw)
    S.hull(fa, ("glove_lt", "glove", "glove"), [grip + aim * a + Vector((x, y, 0)) for a, k in ((-0.13, 0.9), (0.0, 1.0), (0.12, 0.88))
                                                for x, y in ((-0.16 * k, 0.03), (-0.14 * k, -0.11 * k), (0.0, -0.16 * k), (0.12 * k, -0.1 * k),
                                                             (0.13 * k, 0.07 * k), (0.03, 0.155 * k), (-0.09 * k, 0.14 * k))])
    S.loft(fa, "helmet_dk", [(grip + aim * 0.16, 0.17, 0.05), (grip + aim * 0.18, 0.235, 0.075), (grip + aim * 0.24, 0.235, 0.075),
                             (grip + aim * 0.26, 0.17, 0.05)], sides=4, shape="rect", **kw)
    S.loft(fa, ("blade", "blade", "helmet_dk"), [(grip + aim * 0.24, 0.13, 0.06), (grip + aim * 0.33, 0.2, 0.085),
                                                 (grip + aim * 0.72, 0.17, 0.07), (grip + aim * 0.95, 0.0, 0.0)],
           sides=4, shape="point", **kw)


def make():
    head()
    torso()
    coat()
    for s, side in S.SIDES:
        leg(s, side)
    left_arm_shield()
    right_arm_knife()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": (SH_L, EL_L), "forearm.L": (EL_L, (EL_L[0], EL_L[1] - 0.41, EL_L[2])),
           "arm.R": (SH_R, EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("h03A", "biped", PALETTE, make, joints(), hand="L:still;R:%s,%s,%s" % KNIFE)
