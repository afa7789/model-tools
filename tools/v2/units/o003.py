"""Xama / Shaman (o003, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o003.py OUT_ID=o003-v2 tools/blender/hand_review.sh o003 biped

Same orc as tools/blender/units/o003.py (skeleton, pose constants and build keywords unchanged): bone beak mask with
the orange tip over a green orc head (pointed ears, short tusks), bare green chest under a small leather mantle, long
tan skirt with a pale hem, a front flap and bells at the belt, the quiver with its fan on the back, a leather bracer
on each forearm and, planted upright in the right fist, the thick staff with the skull totem over an orange collar.
It is the junior form of the Blood Shaman (tools/v2/units/o00G.py): the same head, arms and staff construction; here
the staff carries the skull (there the banner), the back the quiver (there the cauldron), the chest is bare.
What changed is the construction: one lofted skin per mass, a joint on every pivot, a sculpted mask, the skirt one
fluted bell, the totem one pale skull, shaped hands. The staff's two end pieces (ferrule, flame tip) are the
original's: the grip is measured on them.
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
    "skirt": 0xA9703A, "skirt_lt": 0xC48A4A, "skirt_dk": 0x8C5A2E, "flap": 0x74482A, "trim": 0xE6D6B4,
    "boot": 0x5A3322, "boot_lt": 0x74482E, "boot_dk": 0x44261A,
    "mask": 0xD4BE96, "mask_lt": 0xE8D6B0, "mask_dk": 0xA89470, "hole": 0x3A2420,
    "skull": 0xE9E0C6, "skull_lt": 0xFAF4E0, "skull_dk": 0xB8A884,
    "orange": 0xFF6A1E, "orange_dk": 0xC84A14,
    "bell": 0x7A7A82, "bell_lt": 0xA4A4AE, "bell_dk": 0x5A5A64,
    "wood": 0x6E4428, "wood_dk": 0x4E3020,
    "quiver": 0x5E3B28, "quiver_lt": 0x7A5036, "fan": 0x8C5C38, "fan_lt": 0xB07C4C, "fan_dk": 0x6B4630,
    "strap": 0x4A3228, "strap_lt": 0x66483A, "mantle": 0xC79A56, "mantle_lt": 0xDDB670, "mantle_dk": 0xA07C42,
}
SKIN = ("green_lt", "green", "green_dk")
LIMB = ("green", "green", "green_dk")
LOW = ("green", "green_dk", "green_sh")
MASK = ("mask_lt", "mask", "mask_dk")
SKULL = ("skull_lt", "skull", "skull_dk")
SKIRT = ("skirt_lt", "skirt", "skirt_dk")
BOOT = ("boot_lt", "boot", "boot_dk")
BELL = ("bell_lt", "bell", "bell_dk")
CUFF = ("strap_lt", "strap", "strap")

HIP, KNEE, ANKLE, LEG_X = 1.02, 0.6, 0.14, 0.32
WAIST, NECK, TOP = 1.42, 2.15, 2.75
SH_X, SH_Y = 0.5, 2.12
# pose do papel (caster): de pé, reto; cajado grosso plantado na vertical à frente do ombro direito, no punho direito;
# o totem de caveira 1,3x no alto do cajado, ao lado e à frente da cabeça
POLE_X, POLE_Z = -0.82, 0.62
EL_R, WR_R = (-0.8, 1.56, 0.06), (-0.82, 1.6, 0.46)
EL_L, WR_L = (0.68, 1.5, 0.04), (0.64, 0.98, 0.08)
SKIRT_MID = 0.95

# (height, half width, half depth front, back)
CHEST = S.body([(1.34, 0.36, 0.33, 0.3), (1.6, 0.41, 0.39, 0.33), (1.9, 0.5, 0.46, 0.39), (2.08, 0.5, 0.41, 0.39),
                (2.2, 0.34, 0.29, 0.31), (2.3, 0.23, 0.22, 0.24)])
HIPS = S.body([(1.26, 0.4, 0.36, 0.33), (1.46, 0.37, 0.34, 0.31)])
# the skirt's bell: height, half width, reach front, back, pleat depth
BELL_ROWS = ((1.44, 0.37, 0.33, 0.31, 0.0), (1.2, 0.5, 0.42, 0.39, 0.06), (0.68, 0.64, 0.54, 0.5, 0.14), (0.5, 0.68, 0.57, 0.53, 0.14))


def hem(p):
    """A barra da saia acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    """Green orc head under the mask, as the Blood Shaman's: a cream skull cap (the light top), a face plate that
    widens at the brow, the beak with the orange tip (shorter: the junior), two deep eye holes; pointed ears and
    short tusks."""
    S.loft("head", LIMB, [((0, 2.08, 0.0), 0.23, 0.23, 0.24), ((0, 2.26, 0.04), 0.27, 0.27, 0.28), ((0, 2.5, 0.05), 0.26, 0.26, 0.27)],
           sides=8, axis=Y)
    S.loft("head", MASK, [((0, 2.4, 0.03), 0.3, 0.3, 0.3), ((0, 2.52, 0.05), 0.34, 0.36, 0.32), ((0, 2.64, 0.08), 0.29, 0.32, 0.3),
                          ((0, 2.72, 0.08), 0.14, 0.18, 0.16), ((0, 2.74, 0.08), 0.0)], sides=8, axis=Y)
    face = [(s * x, y, z) for s in (-1, 1) for x, y, z in
            ((0.3, 2.64, 0.16), (0.35, 2.5, 0.26), (0.25, 2.62, 0.4), (0.28, 2.42, 0.45), (0.2, 2.18, 0.42), (0.24, 2.12, 0.2),
             (0.1, 2.08, 0.38))] + [(0, 2.68, 0.34), (0, 2.46, 0.52)]
    S.mass("head", MASK, face)
    beak = S.loft("head", "mask", [((0, 2.42, 0.4), 0.17, 0.17), ((0, 2.24, 0.68), 0.13, 0.13), ((0, 2.06, 0.9), 0.09, 0.09),
                                   ((0, 1.94, 1.04), 0.04, 0.04)], sides=6)
    S.split(beak, (0, 2.1, 0.85), (0, -0.14, 0.16), tone="orange")
    for s in (-1, 1):
        S.box("head", "hole", (s * 0.155, 2.49, 0.43), (0.18, 0.21, 0.1), bevel=0.04, axes=(X - Z * (0.25 * s), Y, Z), taper=0.75)
        S.hull("head", LIMB, [(s * 0.22, 2.44, 0.12), (s * 0.22, 2.22, 0.06), (s * 0.24, 2.3, -0.18), (s * 0.6, 2.62, -0.16),
                              (s * 0.36, 2.52, 0.02), (s * 0.4, 2.36, -0.14)])
        S.loft("head", "mask_lt", [((s * 0.2, 2.1, 0.34), 0.09, 0.09), ((s * 0.28, 2.16, 0.5), 0.08, 0.08), ((s * 0.31, 2.38, 0.58), 0.0)],
               sides=4)


def torso():
    """One skin for the bare trunk (chest forward, waist drawn in), a small leather mantle in a ramp on the
    shoulders, a dark belt between belly and skirt."""
    S.loft("spine", LOW, [CHEST(y) for y in (1.34, 1.5, 1.66)], sides=12, **CHEST.frame)
    S.loft("spine", SKIN, [CHEST(y) for y in (1.6, 1.9, 2.08, 2.2, 2.3)], sides=12, **CHEST.frame)
    S.loft("spine", ("mantle", "mantle", "mantle_dk"), [CHEST(y, g) for y, g in ((1.98, 0.02), (2.04, 0.06), (2.2, 0.06), (2.32, 0.03))],
           sides=12, **CHEST.frame)
    for s in (-1, 1):       # the chest: one light plate each side
        S.plate("spine", "green_lt", CHEST, [(s * 0.03, 2.0), (s * 0.37, 1.98), (s * 0.42, 1.84), (s * 0.25, 1.72), (s * 0.03, 1.76)], lift=0.045)
    S.belt("pelvis", CUFF, HIPS, 1.28, 1.46, lift=0.05)


def skirt():
    """Long skirt: one fluted bell from the belt to the hem, the hem band pale, a darker flap down the front; three
    large bells hang from the belt. Hem and flap follow the thigh of their side (hem)."""
    rings = [[(u, y, v) for u, v in S.pleated(w, f, b, folds=6, deep=deep)] for y, w, f, b, deep in BELL_ROWS]
    for part in S.skin("pelvis", SKIRT, rings, paint=lambda k, i: "trim" if k == 2 else None):
        H.soft(part, hem)
    flap = S.loft("pelvis", "flap", [((0, 1.36, 0.36), 0.21, 0.05), ((0, 0.98, 0.45), 0.2, 0.05), ((0, 0.6, 0.55), 0.18, 0.05)],
                  shape="rect", side=X, front=Z)
    H.soft(flap, hem)
    for deg in (-56, 0, 56):
        a = math.radians(deg)
        x, z = 0.5 * math.sin(a), 0.45 * math.cos(a)
        S.lathe("pelvis", BELL, (x, 1.32, z * 0.9), (x, 0.96, z * 1.08), [(0.05, 0.0), (0.12, 0.18), (0.15, 0.7), (0.19, 1.0)], sides=6)


def quiver():
    """Leather quiver flat on the back and, standing out of it and leaning back, the fan as one fluted blade with
    its own lighter value; two straps on the back up to the mantle."""
    S.loft("spine", ("quiver_lt", "quiver", "quiver"), [((0, 1.5, -0.5), 0.3, 0.16), ((0, 1.62, -0.52), 0.37, 0.2), ((0, 2.08, -0.54), 0.41, 0.2),
                                                        ((0, 2.16, -0.54), 0.35, 0.16)], sides=6, axis=Y)
    lean = Vector((0, 0.84, -0.54)).normalized()
    back = lean.cross(X)
    rings = [[Vector((0, y, z)) + X * u + back * v for u, v in S.pleated(w, d, folds=4, deep=0.4)]
             for y, z, w, d in ((1.95, -0.56, 0.28, 0.13), (2.3, -0.78, 0.4, 0.15), (2.54, -0.94, 0.47, 0.13))]
    S.skin("spine", "fan_lt", rings, paint=lambda k, i: ("fan", "fan_dk")[i % 2])
    for s in (-1, 1):
        S.band("spine", "strap", CHEST, [(s * 0.3, 2.04), (s * 0.26, 1.5)], 0.14, face=-1)


def leg(s, side):
    hip, knee = Vector((s * LEG_X, HIP, 0)), Vector((s * LEG_X, KNEE, 0))
    x = s * LEG_X
    S.limb(f"thigh.{side}", LIMB, hip, knee, (0.16, 0.24), (0.2, 0.22))
    S.joint(f"shin.{side}", "green_dk", knee, 0.22, 0.22, grow=1.05)
    S.limb(f"shin.{side}", "green_dk", knee, (x, 0.42, 0), (0.22, 0.22), (0.2, 0.2))
    S.lathe(f"shin.{side}", BOOT, (x, 0.1, -0.02), (x, 0.54, -0.02), [(0.23, 0.0), (0.24, 0.5), (0.29, 0.86), (0.26, 1.0)], sides=8)
    S.loft(f"foot.{side}", BOOT,
           [((x, 0.03, -0.26), 0.2, 0.2, 0.03), ((x, 0.03, -0.04), 0.26, 0.26, 0.03), ((x, 0.03, 0.26), 0.25, 0.17, 0.03),
            ((x, 0.03, 0.5), 0.18, 0.08, 0.03)], sides=6, side=X, front=Y, axis=Z)


def arm(s, side, elbow, wrist):
    """Shoulder cap on the pivot, upper arm with a belly, elbow ball, forearm into a leather bracer."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * 0.54, SH_Y - 0.04, 0.0)), Vector(elbow), Vector(wrist)
    S.joint(up, SKIN, sh, 0.23, 0.23, grow=1.08)
    S.limb(up, SKIN, sh, elbow, (0.22, 0.23), (0.18, 0.19), swell=1.12)
    S.joint(fore, "green", elbow, 0.19, 0.19, grow=1.04, n=20)
    S.limb(fore, LIMB, elbow, wrist, (0.19, 0.19), (0.15, 0.15))
    S.lathe(fore, CUFF, elbow.lerp(wrist, 0.42), elbow.lerp(wrist, 1.0), [(0.19, 0.0), (0.21, 0.2), (0.19, 0.8), (0.165, 1.0)], sides=7)


def hands():
    """Left hand hanging open: a palm, the four fingers as one slab curling in (a tone down) and a thumb to the
    front. Right fist round the staff: the back of the hand, the fingers wrapped over the front of the shaft (a
    tone down) and the thumb laid across them."""
    S.hull("forearm.L", "green", [(x, y, z) for x in (0.6, 0.77) for y, z in ((0.98, -0.04), (0.98, 0.2), (0.86, -0.09), (0.86, 0.27), (0.76, -0.07),
                                                                         (0.76, 0.25))] + [(0.8, 0.86, 0.09)])
    S.hull("forearm.L", "green_dk", [(0.61, 0.8, -0.07), (0.77, 0.8, -0.07), (0.61, 0.8, 0.25), (0.77, 0.8, 0.25), (0.6, 0.66, -0.06),
                                     (0.78, 0.66, -0.04), (0.6, 0.66, 0.24), (0.78, 0.66, 0.24), (0.58, 0.56, -0.02), (0.7, 0.55, -0.02),
                                     (0.58, 0.56, 0.2), (0.7, 0.55, 0.2)])
    S.loft("forearm.L", "green_lt", [((0.66, 0.93, 0.22), 0.07, 0.07), ((0.63, 0.8, 0.34), 0.065, 0.065), ((0.6, 0.68, 0.38), 0.04, 0.04)],
           sides=5)
    px, pz = POLE_X, POLE_Z
    S.hull("forearm.R", "green", S.ring_points([((px, 1.44, pz), 0.2, 0.2, 0.2), ((px, 1.51, pz), 0.24, 0.25, 0.23),
                                             ((px, 1.69, pz), 0.24, 0.25, 0.23), ((px, 1.76, pz), 0.2, 0.2, 0.2)], sides=8, axis=Y))
    S.hull("forearm.R", "green_dk", S.ring_points([((px - 0.06, 1.48, pz + 0.2), 0.25, 0.2, 0.06), ((px - 0.07, 1.6, pz + 0.22), 0.29, 0.25, 0.06),
                                                   ((px - 0.06, 1.71, pz + 0.2), 0.25, 0.2, 0.06)], sides=8, axis=Y))
    S.hull("forearm.R", "green_lt", [(px + o, y, pz + z) for o, y, z in     # thumb across the knuckles
                                     ((0.26, 1.66, -0.04), (0.27, 1.8, 0.04), (0.26, 1.68, 0.16), (0.04, 1.76, 0.36), (0.02, 1.87, 0.3),
                                      (-0.12, 1.8, 0.35), (-0.12, 1.87, 0.28), (0.22, 1.84, 0.18))])


def totem():
    """Skull totem on top of the staff, three masses: a plain orange collar, ONE pale skull (wide cranium, narrow
    jaw, two large dark sockets to the front) and the flame tip (the original's piece: the grip's tip)."""
    x, z = POLE_X, POLE_Z
    S.lathe("forearm.R", ("orange", "orange", "orange_dk"), (x, 1.86, z), (x, 2.14, z), [(0.2, 0.0), (0.38, 0.12), (0.36, 0.3), (0.2, 1.0)], sides=8)
    pts = [(x + s * a, y, z + b) for s in (-1, 1) for a, y, b in
           ((0.3, 2.5, -0.2), (0.34, 2.4, 0.04), (0.3, 2.52, 0.2), (0.27, 2.3, 0.3), (0.19, 2.08, 0.26), (0.2, 2.1, -0.06),
            (0.25, 2.28, -0.26), (0.18, 2.63, 0.0), (0.14, 2.6, -0.2), (0.14, 2.61, 0.2))]
    pts += [(x, 2.66, z), (x, 2.56, z + 0.34), (x, 2.06, z + 0.3), (x, 2.44, z - 0.36), (x, 2.14, z - 0.2)]
    S.mass("forearm.R", SKULL, pts)
    for s in (-1, 1):
        S.box("forearm.R", "hole", (x + s * 0.145, 2.37, z + 0.29), (0.2, 0.21, 0.12), bevel=0.04, axes=(X - Z * (0.3 * s), Y, Z), taper=0.75)
    H.frustum("forearm.R", "orange", (x, 2.58, z - 0.02), (x, 2.83, z - 0.02), (0.17, 0.17), (0.03, 0.03), sides=6)   # chama no topo


def staff():
    """Thick turned staff seen end to end, a darker bound grip under the fist; the ferrule is the original's piece
    (the grip measure reads its far vertices)."""
    S.lathe("forearm.R", "wood", (POLE_X, 0.02, POLE_Z), (POLE_X, 2.1, POLE_Z),
            [(0.15, 0.0), (0.165, 0.3), (0.145, 0.62), (0.15, 0.9), (0.14, 1.0)], sides=6)
    S.lathe("forearm.R", "wood_dk", (POLE_X, 1.2, POLE_Z), (POLE_X, 1.86, POLE_Z), [(0.15, 0.0), (0.19, 0.08), (0.18, 0.92), (0.15, 1.0)], sides=6)
    H.frustum("forearm.R", "bell", (POLE_X, 0.0, POLE_Z), (POLE_X, 0.2, POLE_Z), (0.12, 0.12), (0.18, 0.18), sides=6)  # ponteira de ferro
    totem()
    hands()


def make():
    head()
    torso()
    skirt()
    quiver()
    for s, side, elbow, wrist in ((1, "L", EL_L, WR_L), (-1, "R", EL_R, WR_R)):
        leg(s, side)
        arm(s, side, elbow, wrist)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = (EL_L, WR_L) if side == "L" else (EL_R, WR_R)
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), elbow)
        out[f"forearm.{side}"] = (elbow, wrist)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("o003", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
