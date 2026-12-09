"""Holy Warrior (h074, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/h074.py OUT_ID=h074-v2 tools/blender/hand_review.sh h074 biped

Same skeleton, pose constants and build call as tools/blender/units/h074.py. The upgrade of the Paladin (h03C): the
same knight on foot, in the rider's construction (one coat skin with a flared skirt, hull pauldrons over steel arms
with couters, leather belt with a gold plate), here the senior form in a bone-white tabard with the gold cross, a
gold-edged hem, a crested right pauldron, the thin halo and the greatsword laid on the left shoulder.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus a lighter top tone for steel and tabard and a shaded gold
    "armor": 0xA4A8B2, "armor_dk": 0x7C7F8A, "tabard": 0xE6DFCB, "tabard_dk": 0xCFC6AE, "under": 0x3E3E47,
    "cream": 0xC9B98E, "cream_dk": 0xA3946B, "skin": 0xD09B80, "hair": 0x5A4636, "boot": 0x4A352E,
    "sole": 0x2E2A2C, "strap": 0x6A4A32, "gold": 0xE0A820, "halo": 0xF6CE4A, "blade": 0xDCE0E6, "guard": 0x8A6A20,
    "armor_lt": 0xC2C7D0, "tabard_lt": 0xF1EBDB, "gold_dk": 0xA87A18, "blade_dk": 0xB4BAC4,
}
STEEL = ("armor_lt", "armor", "armor_dk")
TABARD = ("tabard_lt", "tabard", "tabard_dk")

HIP, KNEE, ANKLE, LEG_X = 1.08, 0.55, 0.17, 0.23
WAIST, NECK, TOP = 1.53, 2.2, 2.7
SH_X, SH_Y, EL_Y = 0.5, 2.2, 1.72
# pose do papel (idle_shoulder / walk_shoulder): a mão esquerda segura o montante à frente do ombro, a lâmina deita
# no ombro e aponta para trás e para cima (56 graus: mais deitada, a câmera de partida a achata e a unidade parece olhar para trás)
ELBOW_L, HAND = (0.66, 1.68, 0.0), (0.68, 1.78, 0.42)
AIM = Vector((0, 0.83, -0.56))
SKIRT_MID = 1.15
HALO_Y, HALO_Z, HALO_R, HALO_TUBE = 3.0, -0.1, 0.28, 0.055      # v2: smaller and paler, it led the eye at true size

# the trunk: (height, half width, front, back); chest forward, waist drawn in, sloped yoke
CHEST = S.body([(1.4, 0.31, 0.26, 0.24), (1.58, 0.31, 0.265, 0.235), (1.86, 0.41, 0.33, 0.27), (2.04, 0.43, 0.31, 0.285),
                (2.16, 0.32, 0.25, 0.25), (2.27, 0.2, 0.19, 0.19)])


def hem(p):
    """A barra da túnica acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def soft(made, weigh):
    for part in made if isinstance(made, list) else [made]:
        H.soft(part, weigh)


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    return ((x, y, z), rw, rf, rf if rb is None else rb)


def head():
    """Bare head: a wedge face narrowing to the chin, a nose, the hair as one cap that overhangs the brow and runs
    down the nape; the thin halo lying above it."""
    b = "head"
    S.loft(b, "under", [up(2.12, 0.17, 0.16), up(2.3, 0.14, 0.14)], sides=8, axis=Y)
    S.loft(b, "skin", [up(2.2, 0.085, 0.1, 0.09, z=0.06), up(2.27, 0.14, 0.16, 0.14, z=0.03), up(2.4, 0.17, 0.18, 0.16, z=0.02),
                       up(2.58, 0.165, 0.175, 0.16, z=0.02)], sides=8, axis=Y)
    S.hull(b, "skin", [(-0.04, 2.36, 0.19), (0.04, 2.36, 0.19), (0, 2.36, 0.26), (0, 2.5, 0.19), (0, 2.42, 0.16)])      # nose
    hair = [(0.15, 2.6, 0.185), (0.175, 2.67, 0.08), (0.2, 2.5, -0.02), (0.19, 2.6, -0.14), (0.16, 2.33, -0.2), (0.1, 2.69, 0.0)]
    S.hull(b, "hair", [S.mirror(p, s) for p in hair for s in (-1, 1)] + [(0, 2.71, 0.02), (0, 2.3, -0.215), (0, 2.63, 0.2)])
    S.ring(b, "halo", (0, HALO_Y, HALO_Z), Y, HALO_R, HALO_TUBE, segments=12, sides=6, squash=0.75)


def torso():
    """One tabard skin, a steel yoke over the shoulders into the gorget, the gold cross as plates on chest and back."""
    b = "spine"
    S.loft(b, TABARD, [CHEST(t) for t in (1.42, 1.58, 1.86, 2.04, 2.12)], sides=10, **CHEST.frame)
    S.loft(b, STEEL, [CHEST(2.06, 0.015), CHEST(2.1, 0.03), CHEST(2.16, 0.03), CHEST(2.27, 0.03), up(2.33, 0.19, 0.18)],
           sides=10, **CHEST.frame)
    for face in (1, -1):
        S.plate(b, "gold", CHEST, [(-0.085, 1.58), (0.085, 1.58), (0.085, 2.03), (-0.085, 2.03)], face=face, lift=0.04)
        S.plate(b, "gold", CHEST, [(-0.25, 1.76), (0.25, 1.76), (0.25, 1.9), (-0.25, 1.9)], face=face, lift=0.04)


def pelvis():
    """Leather belt with a gold plate, the tabard's skirt flaring to a gold hem, longer behind."""
    b = "pelvis"
    S.belt(b, "strap", CHEST, 1.42, 1.57, lift=0.035, sides=10)
    p, n = S.on(CHEST, 0, 1.495)
    S.box(b, "gold", p + n * 0.035, (0.19, 0.16, 0.07), bevel=0.025, axes=(X, Y, n))
    S.loft(b, "under", [up(0.93, 0.26, 0.21), up(1.0, 0.29, 0.23), up(1.22, 0.29, 0.23)], sides=8, axis=Y)
    soft(S.loft(b, ("tabard", "tabard_dk", "tabard_dk"),
                [up(0.84, 0.4, 0.31, 0.34), up(0.9, 0.42, 0.33, 0.36), up(1.2, 0.36, 0.3, 0.29), up(1.46, 0.31, 0.265, 0.24)],
                sides=10, axis=Y), hem)
    soft(S.loft(b, ("gold", "gold", "gold_dk"),
                [up(0.72, 0.4, 0.31, 0.34), up(0.75, 0.435, 0.34, 0.375), up(0.86, 0.44, 0.345, 0.38), up(0.89, 0.41, 0.32, 0.35)],
                sides=10, axis=Y), hem)


def leg(s, side):
    """Dark breeches, a steel poleyn on the knee, the wrapped shin with its calf and a calf, a boot with a
    collar, a wedge toe and a sole."""
    kx = s * LEG_X
    knee, ankle = Vector((kx, KNEE, 0)), Vector((kx, ANKLE, 0))
    S.limb(f"thigh.{side}", "under", (kx * 0.8, HIP + 0.04, 0), knee, (0.13, 0.18), (0.16, 0.17), swell=1.1, sides=6)
    S.hull(f"shin.{side}", "armor_dk", [(kx + o * w, y, z) for o in (-1, 1) for w, y, z in
                                         ((0.17, 0.68, 0.1), (0.19, 0.55, 0.22), (0.16, 0.42, 0.17), (0.17, 0.64, -0.16),
                                          (0.16, 0.46, -0.16), (0.07, 0.56, 0.27))])
    S.loft(f"shin.{side}", "cream", [(knee.lerp(ankle, -0.1), 0.15, 0.16), (knee.lerp(ankle, 0.3), 0.19, 0.19, 0.22),
                                     (knee.lerp(ankle, 1.0), 0.15, 0.16)], sides=6)
    f = f"foot.{side}"
    S.loft(f, "boot", [up(0.1, 0.19, 0.2, x=kx, z=-0.02), up(0.24, 0.175, 0.185, x=kx, z=-0.02), up(0.275, 0.2, 0.21, x=kx, z=-0.02),
                       up(0.31, 0.17, 0.18, x=kx, z=-0.02)], sides=8, axis=Y)
    S.loft(f, "boot", [((kx, 0.115, -0.225), 0.12, 0.05, 0.06), ((kx, 0.125, -0.19), 0.175, 0.085, 0.085),
                       ((kx, 0.13, 0.06), 0.2, 0.1, 0.09), ((kx, 0.115, 0.22), 0.2, 0.075, 0.075),
                       ((kx, 0.1, 0.38), 0.17, 0.065, 0.06), ((kx, 0.085, 0.44), 0.11, 0.035, 0.045)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((kx, 0.03, -0.24), 0.15, 0.03), ((kx, 0.03, -0.2), 0.185, 0.03), ((kx, 0.03, 0.22), 0.21, 0.03),
                       ((kx, 0.03, 0.4), 0.18, 0.03), ((kx, 0.03, 0.455), 0.12, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def pauldron(s, side):
    """The Paladin's pauldron (a faceted cap, a darker lame under it). The left one sits lower: the blade lies on it;
    the right one stands taller and carries the gold crest."""
    a = f"arm.{side}"
    lift = 0.0 if side == "L" else 0.1
    cap = [(0.22, 2.24, 0.0), (0.36, 2.31, 0.2), (0.36, 2.31, -0.2), (0.58, 2.25, 0.27), (0.58, 2.25, -0.25), (0.76, 2.08, 0.24),
           (0.76, 2.08, -0.22), (0.8, 1.9, 0.0), (0.5, 2.0, 0.3), (0.5, 2.0, -0.28), (0.7, 1.88, 0.22), (0.7, 1.88, -0.2)]
    S.hull(a, STEEL, [(s * x, y + lift * max(0.0, 1 - abs(x - 0.42) / 0.4), z) for x, y, z in cap])
    S.loft(a, "armor_dk", [((s * 0.56, 1.98, 0), 0.24, 0.26), ((s * 0.63, 1.8, 0), 0.27, 0.28), ((s * 0.62, 1.74, 0), 0.22, 0.24)], sides=6)
    if side == "R":      # crest: a gold fin rising toward the neck
        S.profile(a, ("gold", "gold", "gold_dk"), [(-0.19, 2.3), (0.17, 2.3), (0.15, 2.48), (0.02, 2.68), (-0.12, 2.5)], 0.13,
                  origin=(s * 0.42, 0, -0.04), u=X, v=Y, bevel=0.02)


def right_arm():
    """Hanging arm: dark sleeve with the gold arm band, a couter on the elbow, steel vambrace, bare fist."""
    sh, elbow = (-0.5, 2.1, 0), (-0.52, EL_Y, 0)
    S.limb("arm.R", "under", sh, elbow, (0.19, 0.2), (0.15, 0.16), swell=1.05, sides=6)
    S.loft("arm.R", "gold", [((-0.515, 1.8, 0), 0.165, 0.175), ((-0.515, 1.83, 0), 0.19, 0.2), ((-0.51, 1.93, 0), 0.2, 0.21),
                             ((-0.51, 1.96, 0), 0.175, 0.185)], sides=6, axis=Y)
    S.joint("forearm.R", "armor_dk", elbow, 0.16, 0.16, grow=1.12, n=10)
    S.loft("forearm.R", STEEL, [((-0.52, 1.74, 0), 0.14, 0.15), ((-0.525, 1.6, 0), 0.18, 0.19, 0.2), ((-0.53, 1.3, 0), 0.15, 0.16),
                                ((-0.53, 1.27, 0), 0.17, 0.18)], sides=6)
    S.hull("forearm.R", "skin", S.ball((-0.53, 1.17, 0.02), (0.14, 0.16, 0.15), n=10))


def left_arm_and_sword():
    """Left arm folded, the fist on the grip ahead of the shoulder; the greatsword on the original's line (pommel,
    cross and tip where they were): a broad pale blade with a ridge, flared gold cross, dark grip, gold pommel."""
    f, elbow, hand = "forearm.L", Vector(ELBOW_L), Vector(HAND)
    S.limb("arm.L", "under", (0.52, 2.12, 0), elbow, (0.18, 0.2), (0.16, 0.17), sides=6)
    S.joint(f, "armor_dk", elbow, 0.16, 0.16, grow=1.15, n=10)
    S.loft(f, STEEL, [(elbow.lerp(hand, 0.0), 0.15, 0.16), (elbow.lerp(hand, 0.3), 0.18, 0.19), (elbow.lerp(hand, 0.75), 0.15, 0.16),
                      (elbow.lerp(hand, 0.82), 0.17, 0.18)], sides=6)
    S.hull(f, "skin", S.ball(elbow.lerp(hand, 1.0), (0.15, 0.17, 0.15), n=10, axis=AIM))
    at = lambda d: hand + AIM * d       # noqa: E731
    S.lathe(f, "guard", at(-0.4), at(0.24), [(0.06, 0.0), (0.07, 0.5), (0.06, 1.0)], sides=6)                 # grip
    H.frustum(f, "gold", at(-0.48), at(-0.36), (0.1, 0.1), (0.08, 0.08), sides=6)      # pommel: the original's piece, the grip is measured on it
    cross = at(0.26)
    S.loft(f, ("gold", "gold", "gold_dk"), [(cross - X * 0.36, 0.06, 0.05), (cross - X * 0.32, 0.1, 0.085), (cross - X * 0.1, 0.085, 0.075),
                                            (cross, 0.12, 0.1), (cross + X * 0.1, 0.085, 0.075), (cross + X * 0.32, 0.1, 0.085),
                                            (cross + X * 0.36, 0.06, 0.05)], sides=6, axis=X, side=AIM, front=Z)

    # the grip is measured on the blade's far vertices (anim_refresh.grips): the original's two rings at 1.6 and 1.9
    # stay where they were and no ring stands between the cross and 1.6; the section gains a ridge
    def sec(d, w, e, t):
        return (at(d), [(w, e), (w * 0.4, t), (-w * 0.4, t), (-w, e), (-w, -e), (-w * 0.4, -t), (w * 0.4, -t), (w, -e)])

    S.loft(f, ("blade", "blade", "blade_dk"), [sec(0.3, 0.2, 0.05, 0.09), sec(1.6, 0.17, 0.045, 0.08)], axis=AIM, side=X, front=Y)
    H.frustum(f, "blade", at(1.6), at(1.9), (0.17, 0.045), (0.02, 0.02), sides=4)


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        pauldron(s, side)
    right_arm()
    left_arm_and_sword()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), ELBOW_L)
    out["forearm.L"] = (ELBOW_L, HAND)
    out["arm.R"] = ((-SH_X, SH_Y, 0), (-0.52, EL_Y, 0))
    out["forearm.R"] = ((-0.52, EL_Y, 0), (-0.53, 1.2, 0))
    return out


H.build("h074", "biped", PALETTE, make, joints())
