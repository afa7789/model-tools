"""Xama de Sangue / Blood Shaman (o00G, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o00G.py OUT_ID=o00G-v2 tools/blender/hand_review.sh o00G biped

Same orc as tools/blender/units/o00G.py (skeleton, pose constants and build keywords unchanged): cream plague mask
with the long beak and its orange tip, lime arms, dark leather vest with the blood sash, charcoal breeches, the blood
cauldron on the back and, planted upright in the right fist, the thick staff with the blood banner under a gold
crossbar and spearhead. It is the senior form of the Shaman (o003): the same bone beak mask over a green orc head
(pointed ears, short tusks under the mask), the same thick upright staff in the right hand with a leather bracer on
each forearm; the skull totem became the banner, the quiver the cauldron, the bare chest got a vest and a sash.
What changed is the construction: one lofted skin per mass, a joint on every pivot, a sculpted mask, a turned pot
and staff, the cloth as one billowing sheet. The staff's two end pieces (ferrule, spearhead) are the original's: the
grip is measured on them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "green": 0x6EA82E, "green_dk": 0x4E8020, "green_lt": 0x9AD044, "green_sh": 0x3E6A1A,
    "pants": 0x2E2A36, "pants_lt": 0x403C4C, "boot": 0x3E2E24, "boot_lt": 0x5A4230,
    "red": 0xA01A22, "blood": 0xD0202A, "blood_dk": 0x8E1620,
    "gold": 0xE2AA20, "gold_dk": 0xB48216, "orange": 0xFF6A1E,
    "mask": 0xD9CBA8, "mask_lt": 0xF0E6C8, "mask_dk": 0xB3A27E, "hole": 0x3A2A30,
    "wood": 0x7A4A2C, "wood_dk": 0x5C3620,
    "cauldron": 0x3C2830, "cauldron_lt": 0x5C4650, "cauldron_dk": 0x2C1E26,
    "vest": 0x4C3A32, "vest_lt": 0x6A5444, "vest_dk": 0x3A2B28, "brass": 0x9A7428, "brass_lt": 0xBE9434,
}
SKIN = ("green_lt", "green", "green_dk")
LIMB = ("green", "green", "green_dk")
LOW = ("green", "green_dk", "green_sh")
MASK = ("mask_lt", "mask", "mask_dk")
VEST = ("vest_lt", "vest", "vest_dk")
POT = ("cauldron_lt", "cauldron", "cauldron_dk")
PANTS = ("pants_lt", "pants", "pants")
GOLD = ("gold", "gold", "gold_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.08, 0.58, 0.2, 0.26, 0.3
WAIST, NECK, TOP = 1.3, 2.05, 2.55
SH_X, SH_Y = 0.62, 2.0
# pose do papel (caster): de pé, reto; cajado alto e grosso plantado na vertical à frente do ombro direito, no punho
# direito; o estandarte de sangue pende da travessa no alto, acima dos ombros
POLE_X, POLE_Z, POLE_TOP = -0.88, 0.6, 2.9
ARM_L = ((0.8, 1.48, 0.0), (0.78, 0.98, 0.06))       # left arm hangs: elbow, wrist
ARM_R = ((-0.92, 1.5, 0.06), (-0.88, 1.52, 0.44))    # right arm folded forward onto the staff

# (height, half width, half depth front, back)
CHEST = S.body([(1.2, 0.38, 0.36, 0.32), (1.48, 0.46, 0.43, 0.36), (1.8, 0.6, 0.47, 0.42), (2.0, 0.6, 0.42, 0.42),
                (2.14, 0.4, 0.3, 0.32), (2.26, 0.24, 0.22, 0.24)])
HIPS = S.body([(0.84, 0.38, 0.34, 0.34), (1.0, 0.45, 0.39, 0.39), (1.2, 0.43, 0.38, 0.37), (1.36, 0.4, 0.37, 0.34)])
K45 = math.sqrt(0.5)


def head():
    """Green orc head under the mask: a cream skull cap (the light top), a face plate that widens at the brow, the
    long beak with the orange tip, two deep eye holes; pointed ears and short tusks as the Shaman's."""
    S.loft("head", LIMB, [((0, 1.98, 0.0), 0.24, 0.24, 0.25), ((0, 2.16, 0.04), 0.27, 0.27, 0.28), ((0, 2.38, 0.05), 0.26, 0.26, 0.27)],
           sides=8, axis=Y)
    S.loft("head", MASK, [((0, 2.28, 0.03), 0.3, 0.3, 0.3), ((0, 2.4, 0.05), 0.34, 0.36, 0.32), ((0, 2.52, 0.08), 0.29, 0.32, 0.3),
                          ((0, 2.6, 0.08), 0.14, 0.18, 0.16), ((0, 2.62, 0.08), 0.0)], sides=8, axis=Y)
    face = [(s * x, y, z) for s in (-1, 1) for x, y, z in
            ((0.3, 2.52, 0.16), (0.35, 2.38, 0.26), (0.25, 2.5, 0.4), (0.28, 2.3, 0.45), (0.2, 2.06, 0.42), (0.24, 2.0, 0.2),
             (0.1, 1.96, 0.38))] + [(0, 2.56, 0.34), (0, 2.34, 0.52)]
    S.mass("head", MASK, face)
    beak = S.loft("head", "mask", [((0, 2.3, 0.4), 0.17, 0.17), ((0, 2.1, 0.7), 0.13, 0.13), ((0, 1.88, 0.96), 0.085, 0.085),
                                   ((0, 1.74, 1.12), 0.04, 0.04)], sides=6)
    S.split(beak, (0, 1.91, 0.92), (0, -0.14, 0.16), tone="orange")
    for s in (-1, 1):
        S.box("head", "hole", (s * 0.155, 2.37, 0.43), (0.18, 0.21, 0.1), bevel=0.04, axes=(X - Z * (0.25 * s), Y, Z), taper=0.75)
        S.hull("head", LIMB, [(s * 0.22, 2.32, 0.12), (s * 0.22, 2.1, 0.06), (s * 0.24, 2.18, -0.18), (s * 0.62, 2.5, -0.16),
                              (s * 0.36, 2.4, 0.02), (s * 0.4, 2.24, -0.14)])
        S.loft("head", "mask_lt", [((s * 0.2, 2.0, 0.34), 0.07, 0.07), ((s * 0.27, 2.06, 0.5), 0.06, 0.06), ((s * 0.29, 2.24, 0.57), 0.0)],
               sides=4)


def torso():
    """One skin for the bare belly and one for the leather vest (shoulders in a ramp), the blood sash across the
    chest, breeches with a leather belt and a gold buckle."""
    S.loft("spine", LOW, [CHEST(y) for y in (1.2, 1.36, 1.52)], sides=12, **CHEST.frame)
    S.loft("spine", VEST, [CHEST(y, g) for y, g in ((1.44, 0.0), (1.5, 0.03), (1.8, 0.03), (2.0, 0.03), (2.14, 0.03), (2.26, 0.02))],
           sides=12, **CHEST.frame)
    S.band("spine", "red", CHEST, [(0.36, 2.12), (0.0, 1.74), (-0.36, 1.36)], 0.3, lift=0.06, sink=0.08)
    S.loft("pelvis", PANTS, [HIPS(y) for y in (0.84, 1.0, 1.2, 1.36)], sides=12, **HIPS.frame)
    S.belt("pelvis", ("boot_lt", "boot", "boot"), HIPS, 1.18, 1.35, lift=0.04)
    p, n = S.on(HIPS, 0.0, 1.26)
    S.box("pelvis", "gold", p + n * 0.05, (0.28, 0.26, 0.1), bevel=0.04, taper=0.7)


def cauldron():
    """Blood cauldron on the back: a turned pot, belly dark and top planes lighter, a broad brass rim, the blood
    surface darker than the banner (the top piece is the cloth), one drip down its back and the yoke to the neck."""
    c = lambda y: (0, y, -0.7)       # noqa: E731
    S.loft("spine", POT, [(c(1.2), 0.2, 0.17), (c(1.3), 0.44, 0.34), (c(1.5), 0.6, 0.45), (c(1.72), 0.64, 0.47), (c(1.94), 0.52, 0.4),
                          (c(2.06), 0.42, 0.34)], sides=10, axis=Y)
    S.loft("spine", ("brass_lt", "brass", "brass"), [(c(2.03), 0.42, 0.34), (c(2.07), 0.49, 0.41), (c(2.15), 0.49, 0.41), (c(2.19), 0.42, 0.35)],
           sides=10, axis=Y)
    S.loft("spine", "red", [(c(2.16), 0.4, 0.33), (c(2.24), 0.3, 0.24), (c(2.29), 0.12, 0.1), (c(2.3), 0.0)], sides=10, axis=Y)
    S.loft("spine", "blood", [((0, 2.14, -1.08), 0.13, 0.05), ((0, 1.84, -1.17), 0.11, 0.05), ((0, 1.56, -1.18), 0.08, 0.05),
                              ((0, 1.42, -1.14), 0.0)], shape="rect", axis=Y)
    S.loft("spine", "brass", [((0, 2.18, -0.16), 0.1, 0.07), ((0, 2.24, -0.3), 0.09, 0.06), ((0, 2.16, -0.44), 0.09, 0.06)],
           shape="rect", side=X, front=Y)


def leg(s, side):
    hip, knee, ankle = Vector((s * LEG_X, HIP - 0.02, 0)), Vector((s * KNEE_X, KNEE, 0)), Vector((s * KNEE_X, ANKLE + 0.06, 0))
    f = s * 0.3
    S.limb(f"thigh.{side}", PANTS, hip, knee, (0.27, 0.29), (0.23, 0.25), swell=1.05)
    S.joint(f"shin.{side}", "pants_lt", knee, 0.23, 0.24, grow=1.1)
    S.limb(f"shin.{side}", "pants", knee, ankle, (0.23, 0.24), (0.19, 0.2), bend=(0, 0, -0.02), swell=1.12)
    S.lathe(f"foot.{side}", ("boot_lt", "boot", "boot"), (f, 0.1, -0.02), (f, 0.44, -0.02), [(0.22, 0.0), (0.23, 0.5), (0.27, 0.86), (0.24, 1.0)],
            sides=8)        # boot shaft with a flared collar
    S.loft(f"foot.{side}", ("boot_lt", "boot", "boot"),
           [((f, 0.03, -0.26), 0.2, 0.2, 0.03), ((f, 0.03, -0.04), 0.25, 0.26, 0.03), ((f, 0.03, 0.26), 0.25, 0.17, 0.03),
            ((f, 0.03, 0.52), 0.18, 0.08, 0.03)], sides=6, side=X, front=Y, axis=Z)


def arm(s, side, elbow, wrist):
    """Shoulder cap on the pivot, upper arm with a belly, elbow ball, forearm into a leather bracer."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * 0.64, SH_Y, 0.0)), Vector(elbow), Vector(wrist)
    S.joint(up, SKIN, sh, 0.25, 0.25, grow=1.08)
    S.limb(up, SKIN, sh, elbow, (0.24, 0.25), (0.19, 0.2), swell=1.12)
    S.joint(fore, "green_dk", elbow, 0.2, 0.2, grow=1.08)
    S.limb(fore, LIMB, elbow, wrist, (0.2, 0.2), (0.16, 0.16))
    S.lathe(fore, VEST, elbow.lerp(wrist, 0.42), elbow.lerp(wrist, 1.0), [(0.2, 0.0), (0.22, 0.2), (0.2, 0.8), (0.17, 1.0)], sides=7)


def hands():
    """Left hand hanging open (palm and a thumb in one mass); right fist closed round the staff."""
    S.hull("forearm.L", LIMB, S.ball((0.78, 0.8, 0.1), (0.14, 0.2, 0.18), n=14) + [Vector((0.68, 0.84, 0.32)), Vector((0.78, 0.58, 0.16))])
    S.hull("forearm.R", LIMB, S.ring_points([((POLE_X, 1.36, POLE_Z), 0.19, 0.22, 0.17), ((POLE_X, 1.45, POLE_Z), 0.24, 0.29, 0.2),
                                              ((POLE_X, 1.6, POLE_Z), 0.25, 0.3, 0.21), ((POLE_X, 1.7, POLE_Z), 0.2, 0.2, 0.18)], sides=8, axis=Y))
    S.hull("forearm.R", "green_dk", [(POLE_X + o, y, POLE_Z + z) for o, y, z in     # thumb across the knuckles
                                      ((-0.2, 1.62, 0.2), (0.2, 1.7, 0.2), (-0.2, 1.76, 0.18), (0.2, 1.82, 0.16), (-0.16, 1.68, 0.36),
                                       (0.18, 1.76, 0.34), (-0.2, 1.7, 0.0), (0.2, 1.78, 0.0))])


def at(t, h, out=0.0):
    """A point of the banner: t along the crossbar (forward and outward +), h = height, `out` off the cloth's face."""
    return Vector((POLE_X - K45 * t + K45 * out, h, POLE_Z + K45 * t + K45 * out))


def banner():
    """Blood banner hanging from the gold crossbar at 45 degrees (both profiles and the front see its face): one
    billowing sheet with a swallow tail, a large gold lozenge each side of the pole and gold tail tips; the crossbar a
    turned bar with knobbed ends."""
    S.lathe("forearm.R", GOLD, at(-0.6, 2.84), at(0.6, 2.84),
            [(0.0, 0.0), (0.11, 0.03), (0.11, 0.1), (0.075, 0.16), (0.085, 0.5), (0.075, 0.84), (0.11, 0.9), (0.11, 0.97), (0.0, 1.0)], sides=6)
    grid = [[at(t, 2.8) for t in (-0.52, -0.26, 0.0, 0.26, 0.52)],
            [at(t, 2.42, o) for t, o in ((-0.53, 0.0), (-0.26, 0.05), (0.0, 0.0), (0.26, -0.05), (0.53, 0.0))],
            [at(t, 2.04, o) for t, o in ((-0.51, 0.03), (-0.26, 0.0), (0.0, -0.04), (0.26, 0.0), (0.51, 0.03))],
            [at(t, h, o) for t, h, o in ((-0.49, 1.94, 0.05), (-0.27, 1.6, 0.02), (0.0, 2.0, -0.04), (0.27, 1.6, 0.02), (0.49, 1.94, 0.05))]]
    S.sheet("forearm.R", "blood", grid, thick=0.09)
    for s in (-1, 1):       # proud of both faces of the cloth
        S.profile("forearm.R", "gold", [(0.0, 0.27), (0.16, 0.0), (0.0, -0.27), (-0.16, 0.0)], 0.3, origin=at(s * 0.34, 2.4),
                  u=(-K45, 0, K45), v=Y)
        S.profile("forearm.R", "gold", [(-0.15, 0.18), (0.15, 0.18), (0.0, -0.16)], 0.26, origin=at(s * 0.27, 1.74),
                  u=(-K45, 0, K45), v=Y)


def staff():
    """Thick turned staff seen end to end, a darker leather-bound grip under the fist; ferrule and spearhead are the
    original's pieces (the grip measure reads their far vertices)."""
    S.lathe("forearm.R", "wood", (POLE_X, 0.02, POLE_Z), (POLE_X, POLE_TOP, POLE_Z),
            [(0.16, 0.0), (0.17, 0.3), (0.15, 0.62), (0.155, 0.9), (0.14, 1.0)], sides=6)
    S.lathe("forearm.R", "wood_dk", (POLE_X, 1.14, POLE_Z), (POLE_X, 1.9, POLE_Z), [(0.16, 0.0), (0.2, 0.08), (0.19, 0.92), (0.16, 1.0)], sides=6)
    H.frustum("forearm.R", "brass", (POLE_X, 0.0, POLE_Z), (POLE_X, 0.2, POLE_Z), (0.14, 0.14), (0.19, 0.19), sides=6)     # ponteira de baixo
    S.lathe("forearm.R", GOLD, (POLE_X, 2.66, POLE_Z), (POLE_X, 2.98, POLE_Z), [(0.15, 0.0), (0.2, 0.2), (0.2, 0.75), (0.15, 1.0)], sides=6)
    H.frustum("forearm.R", "gold", (POLE_X, POLE_TOP - 0.02, POLE_Z), (POLE_X, 3.17, POLE_Z), (0.17, 0.17), (0.03, 0.03), sides=4)   # ponta de lança
    banner()
    hands()


def make():
    head()
    torso()
    cauldron()
    for s, side, arms in ((1, "L", ARM_L), (-1, "R", ARM_R)):
        leg(s, side)
        arm(s, side, *arms)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side, (elbow, wrist) in ((1, "L", ARM_L), (-1, "R", ARM_R)):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), elbow)
        out[f"forearm.{side}"] = (elbow, wrist)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o estandarte cai do porte para o chão ao lado do corpo
H.build("o00G", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
