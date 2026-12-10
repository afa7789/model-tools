"""Rouba-Feitico / Infostealer (o00F, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o00F.py OUT_ID=o00F-v2 tools/blender/hand_review.sh o00F biped

Same unit as tools/blender/units/o00F.py (skeleton, pose constants and build keywords unchanged): a hooded orc under
a wide wine-brown shoulder cape with a torn hem and two ochre patches, the tan hood pointed and falling back, the big
eye amulet on the chest (gold rim, orange iris, slit pupil), a charcoal body with an ochre belt, a pouch and a horn at
the hips, the huge pipe slung on the back and, leaning forward in the right fist, the funnel staff with its gold rim
and orange flame. It is an upgrade of the Shaman (tools/v2/units/o003.py), sibling of the Blood Shaman (o00G.py): the
same orc build (heavy jaw, tusks, big fists), here in the original's rust skin, the same arm construction (shoulder cap, elbow ball, bracer)
and a turned staff in the right hand; where the Shaman wears a bone mask and bare chest and the Blood Shaman a vest and
banner, the thief is all cloth: hood, cape, the eye and the funnel.
What changed is the construction: one skin per mass, a joint on every pivot, a sculpted head in a cowl with a peak,
the cape one skin with a torn hem, a turned pipe strapped to the back, a turned staff and funnel, shaped hands. The
staff's two end pieces (butt ferrule, flame) are the original's: the grip is measured on them.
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
    "cloak": 0x6E4238, "cloak_lt": 0x8C5848, "cloak_dk": 0x4A2C28,
    "hood": 0xB4845C, "hood_lt": 0xD2A478, "hood_dk": 0x8C6444, "shade": 0x33242A,
    "black": 0x3A3034, "black_lt": 0x51464C,
    "skin": 0x7A3424, "skin_dk": 0x5E2819, "skin_lt": 0x964630,      # the original's rust skin, a lighter step on top
    "boot": 0x7A3424, "boot_lt": 0x964630, "boot_dk": 0x5E2819,
    "orange": 0xFF5A1E, "patch": 0xC0902E, "patch_lt": 0xD8AA44,
    "pipe": 0x6E686C, "pipe_lt": 0x928C90, "pipe_dk": 0x524C52, "pipe_in": 0x2E2628,
    "wood": 0x6B3A22, "wood_dk": 0x4C2818,
    "bag": 0x7A5538, "bag_lt": 0x96704A, "horn": 0xC9B08A, "tusk": 0xEDE3C8,
    "funnel": 0x5A4A50, "funnel_lt": 0x77646C, "gold": 0xE2B040, "gold_dk": 0xB4882A, "pupil": 0x3A2420,
}
SKIN = ("skin_lt", "skin", "skin_dk")
LIMB = ("skin", "skin", "skin_dk")
CLOAK = ("cloak_lt", "cloak", "cloak_dk")
HOOD = ("hood_lt", "hood", "hood_dk")
DARK = ("black_lt", "black", "black")
BOOT = ("boot_lt", "boot", "boot_dk")
PIPE = ("pipe_lt", "pipe", "pipe_dk")
GOLD = ("gold", "gold", "gold_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.08, 0.58, 0.2, 0.3, 0.32
WAIST, NECK, TOP = 1.34, 2.05, 2.72
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.74, 2.0, 0.82, 1.5, 1.04
# pose do papel (caster): cajado-funil inclinado à frente na mão direita, a boca do funil acima e à frente do ombro
BUTT, HEAD = (-0.92, 0.6, -0.55), (-0.7, 2.3, 1.2)
EL_R, WR_R = (-0.93, 1.56, -0.08), (-0.83, 1.45, 0.34)

# (height, half width, half depth front, back)
CHEST = S.body([(1.26, 0.45, 0.37, 0.35), (1.6, 0.54, 0.42, 0.4), (2.0, 0.6, 0.44, 0.42), (2.16, 0.38, 0.3, 0.3)])
HIPS = S.body([(0.84, 0.4, 0.33, 0.33), (1.0, 0.45, 0.37, 0.37), (1.22, 0.47, 0.38, 0.37), (1.42, 0.46, 0.38, 0.36)])
CAPE = S.body([(1.5, 1.1, 0.62, 0.6), (1.8, 1.07, 0.6, 0.57), (2.04, 1.0, 0.54, 0.52), (2.2, 0.88, 0.48, 0.48), (2.3, 0.56, 0.36, 0.4), (2.36, 0.36, 0.26, 0.32)])
SKIRT_MID = 1.0


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def hem(p):
    """A barra da túnica acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    """Orc head built as the Shaman's, rust-skinned, here in a cowl: the heavy jaw with two tusks stands out of the hood's mouth,
    the eyes are a band of shadow under the hood's peak; the hood is one skin, wide on the shoulders, its point
    falling back (the light top of the unit)."""
    S.loft("head", SKIN, [((0, 2.02, 0.04), 0.22, 0.24, 0.22), ((0, 2.2, 0.1), 0.27, 0.3, 0.24), ((0, 2.44, 0.08), 0.27, 0.28, 0.26),
                          ((0, 2.58, 0.04), 0.2, 0.2, 0.2)], sides=8, axis=Y)
    jaw = [(s * x, y, z) for s in (-1, 1) for x, y, z in
           ((0.27, 2.26, 0.2), (0.25, 2.06, 0.24), (0.2, 2.02, 0.44), (0.22, 2.22, 0.5), (0.12, 2.3, 0.46))]
    S.mass("head", SKIN, jaw)
    S.box("head", "shade", (0, 2.3, 0.22), (0.66, 0.5, 0.1), bevel=0.03)        # the dark inside of the cowl
    S.box("head", "shade", (0, 2.41, 0.3), (0.5, 0.16, 0.16), bevel=0.04)       # the eyes: a band of shadow
    rim = [(x, y, z) for x, y, z in ((-0.4, 1.98, 0.2), (-0.43, 2.26, 0.24), (-0.34, 2.5, 0.36), (0, 2.6, 0.46), (0.34, 2.5, 0.36),
                                     (0.43, 2.26, 0.24), (0.4, 1.98, 0.2))]
    S.sweep("head", ("hood_lt", "hood_dk", "hood_dk"), [(p, 0.1, 0.1) for p in rim], side=Z, sides=6)      # the cowl's rolled edge
    S.box("head", "skin_lt", (0, 2.31, 0.42), (0.16, 0.18, 0.14), bevel=0.04, taper=0.7)
    for s in (-1, 1):
        S.loft("head", "tusk", [((s * 0.19, 2.16, 0.42), 0.085, 0.085), ((s * 0.21, 2.3, 0.48), 0.07, 0.07), ((s * 0.22, 2.46, 0.5), 0.0)],
               sides=4)
    S.loft("head", HOOD, [((0, 1.98, -0.04), 0.48, 0.26, 0.44), ((0, 2.3, -0.02), 0.48, 0.26, 0.46), ((0, 2.42, -0.02), 0.46, 0.3, 0.46),
                          ((0, 2.52, -0.02), 0.43, 0.5, 0.45), ((0, 2.62, -0.04), 0.38, 0.44, 0.42), ((0, 2.78, -0.14), 0.27, 0.3, 0.3),
                          ((0, 2.9, -0.3), 0.15, 0.15, 0.16), ((0, 2.98, -0.46), 0.0)], sides=10, axis=Y)


def cape():
    """Wide shoulder cape, one skin from the collar to a torn hem of seven large points (a tone down); two big ochre
    patches stitched on it, one on the left shoulder to the front, one on the right to the back."""
    def ring(y, grow=0.0):
        _, w, f, b = CAPE(y, grow)
        return [(u, y, v) for u, v in S.pleated(w, f, b, folds=7)]

    low = [(x * 1.05, y - (0.34 if i % 2 else 0.0), z * 1.05) for i, (x, y, z) in enumerate(ring(1.5))]
    S.skin("spine", CLOAK, [low, ring(1.56), ring(1.8), ring(2.04), ring(2.2), ring(2.3), ring(2.36)],
           paint=lambda k, i: "cloak_dk" if k == 0 else None)
    S.plate("spine", "patch", CAPE, [(0.56, 2.04), (0.9, 1.96), (0.96, 1.64), (0.6, 1.62)], lift=0.05)
    S.plate("spine", "patch", CAPE, [(-0.3, 2.04), (-0.62, 2.0), (-0.72, 1.68), (-0.36, 1.64)], face=-1, lift=0.05)


def amulet():
    """The eye amulet, ONE bold mass on the chest tilted up to the match camera: a gold rim, the orange iris as a
    low dome, a dark slit pupil."""
    c, a = Vector((0, 1.72, 0.55)), Vector((0, 0.5, 0.86)).normalized()
    side = a.cross(X)       # the eye's own "up", in the plane of its face
    S.lathe("spine", GOLD, c - a * 0.08, c + a * 0.16, [(0.34, 0.0), (0.42, 0.3), (0.42, 0.7), (0.35, 1.0)], sides=8)
    S.lathe("spine", "orange", c + a * 0.1, c + a * 0.27, [(0.34, 0.0), (0.31, 0.5), (0.2, 1.0)], sides=8)
    S.box("spine", "pupil", c + a * 0.27, (0.15, 0.4, 0.06), bevel=0.02, axes=(X, -side, a))


def torso():
    """Charcoal trunk under the cape, breeches, the ochre belt with a gold buckle; the tunic's front and back flaps
    hang from the belt to torn ends and follow the thighs (hem); a pouch on the right hip, a horn on the left."""
    S.loft("spine", DARK, [CHEST(y) for y in (1.26, 1.6, 2.0, 2.16)], sides=12, **CHEST.frame)
    S.loft("pelvis", DARK, [HIPS(y) for y in (0.84, 1.0, 1.22, 1.42)], sides=12, **HIPS.frame)
    S.belt("pelvis", ("patch_lt", "patch", "patch"), HIPS, 1.22, 1.42, lift=0.045)
    p, n = S.on(HIPS, 0.0, 1.32)
    S.box("pelvis", "gold", p + n * 0.06, (0.3, 0.28, 0.1), bevel=0.04, taper=0.7)
    for face, tone, x in ((1, "cloak", 0.03), (-1, "cloak_dk", -0.04)):
        z = face * 0.37
        flap = S.loft("pelvis", tone, [((0, 1.26, z), 0.3, 0.05), ((x, 0.9, z * 1.08), 0.25, 0.05), ((x, 0.72, z * 1.1), 0.2, 0.05),
                                       ((x * 2, 0.56, z * 1.12), 0.0)], shape="rect", side=X, front=Z)
        H.soft(flap, hem)
    S.lathe("pelvis", ("bag_lt", "bag", "bag"), (-0.58, 0.86, 0.06), (-0.55, 1.3, 0.04),
            [(0.1, 0.0), (0.23, 0.18), (0.24, 0.55), (0.1, 0.8), (0.15, 1.0)], sides=7)
    S.sweep("pelvis", "horn", [((0.56, 1.3, 0.02), 0.14), ((0.6, 1.12, 0.06), 0.14), ((0.62, 0.96, 0.2), 0.1), ((0.6, 0.9, 0.42), 0.0)],
            sides=6)


def pipe():
    """The huge pipe slung on the back: a turned tube with a flange at each end, a dark bore at its mouth, held to
    the back by two leather straps, each a hoop round the tube and a lug into the cape."""
    a, b = Vector((0.17, 1.25, -0.86)), Vector((0.17, 3.05, -0.48))
    S.lathe("spine", PIPE, a, b, [(0.19, 0.0), (0.28, 0.02), (0.28, 0.08), (0.23, 0.1), (0.25, 0.55), (0.22, 0.9), (0.29, 0.93),
                                  (0.29, 1.0), (0.2, 1.01)], sides=8)
    S.lathe("spine", "pipe_in", a.lerp(b, 0.99), a.lerp(b, 1.016), [(0.21, 0.0), (0.21, 1.0)], sides=8)
    for t in (0.3, 0.56):
        c = a.lerp(b, t)
        S.lathe("spine", ("bag_lt", "bag", "bag"), a.lerp(b, t - 0.06), a.lerp(b, t + 0.06), [(0.26, 0.0), (0.3, 0.2), (0.3, 0.8), (0.26, 1.0)],
                sides=8)
        S.box("spine", "bag", c + Vector((-0.1, 0.0, 0.3)), (0.4, 0.2, 0.5), bevel=0.04)


def leg(s, side):
    """Charcoal leg with a knee, a rust boot with a folded cuff and a wedge toe."""
    hip, knee, ankle = Vector((s * LEG_X, HIP - 0.02, 0)), Vector((s * KNEE_X, KNEE, 0.03)), Vector((s * KNEE_X, ANKLE + 0.06, 0))
    f = s * 0.32
    S.limb(f"thigh.{side}", DARK, hip, knee, (0.26, 0.27), (0.21, 0.22), swell=1.05)
    S.joint(f"shin.{side}", "black_lt", knee, 0.21, 0.22, grow=1.08)
    S.limb(f"shin.{side}", "black", knee, ankle, (0.21, 0.22), (0.18, 0.19), swell=1.1)
    S.lathe(f"shin.{side}", BOOT, (s * KNEE_X, 0.22, 0), (s * KNEE_X, 0.56, 0), [(0.21, 0.0), (0.22, 0.4), (0.28, 0.6), (0.28, 0.9), (0.24, 1.0)],
            sides=8)
    S.loft(f"foot.{side}", BOOT,
           [((f, 0.03, -0.28), 0.2, 0.22, 0.03), ((f, 0.03, -0.04), 0.25, 0.3, 0.03), ((f, 0.03, 0.26), 0.24, 0.18, 0.03),
            ((f, 0.03, 0.5), 0.18, 0.08, 0.03)], sides=6, side=X, front=Y, axis=Z)


def arm(s, side, elbow, wrist):
    """A caster's arm, tapering: a shoulder cap on the pivot under the cape, a charcoal sleeve with a belly, an
    elbow ball, the bare forearm into an ochre bracer."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, 0.0)), Vector(elbow), Vector(wrist)
    S.joint(up, DARK, sh, 0.2, 0.2, grow=1.05)
    S.limb(up, DARK, sh, elbow, (0.22, 0.22), (0.16, 0.17), swell=1.08)
    S.joint(fore, "black_lt", elbow, 0.16, 0.17, grow=1.02)
    S.limb(fore, LIMB, elbow, wrist, (0.18, 0.18), (0.13, 0.13), swell=1.08)
    S.lathe(fore, ("patch_lt", "patch", "patch"), elbow.lerp(wrist, 0.5), elbow.lerp(wrist, 1.02), [(0.16, 0.0), (0.19, 0.2), (0.175, 0.8), (0.15, 1.0)],
            sides=7)


def hands():
    """Left hand: the big orc fist hanging closed, a palm mass, the four fingers as one slab curled under it (a tone
    down) and the thumb laid along the front. Right fist round the staff: the back of the hand along the shaft, the
    fingers wrapped over its front (a tone down), the thumb across them."""
    x, z = EL_X, 0.1
    palm = [(x + sx * w, y, z + f) for sx in (-1, 1) for w, y, f in
            ((0.13, 1.02, -0.12), (0.13, 1.02, 0.14), (0.2, 0.92, -0.2), (0.21, 0.9, 0.2), (0.22, 0.74, -0.22), (0.23, 0.74, 0.16),
             (0.17, 0.66, -0.14))]
    S.hull("forearm.L", LIMB, palm)
    S.hull("forearm.L", "skin_dk", [(x + sx * w, y, z + f) for sx in (-1, 1) for w, y, f in      # the four fingers, curled under
                                     ((0.22, 0.87, 0.12), (0.22, 0.84, 0.24), (0.21, 0.75, 0.2), (0.18, 0.66, 0.1), (0.18, 0.66, -0.04))])
    # every point of this hand stays within 0.47 m of the wrist: past 0.5 m the grip measure reads it as a weapon
    S.loft("forearm.L", "skin_lt", [((x - 0.2, 0.97, 0.12), 0.08, 0.08), ((x - 0.24, 0.86, 0.2), 0.075, 0.075), ((x - 0.2, 0.76, 0.24), 0.04, 0.04)],
           sides=5)
    d = (Vector(HEAD) - Vector(BUTT)).normalized()
    out = d.cross(Y).normalized()        # across the staff, toward the unit's right
    over = out.cross(d)                  # across the staff, up and to the front
    g0, g1 = lerp(BUTT, HEAD, 0.43), lerp(BUTT, HEAD, 0.57)
    S.hull("forearm.R", LIMB, S.ring_points([(g0, 0.19), (g0.lerp(g1, 0.25), 0.25), (g0.lerp(g1, 0.75), 0.25), (g1, 0.19)], sides=8))
    S.hull("forearm.R", "skin_dk", [g0.lerp(g1, t) + over * o + out * w for t, o, w in
                                     ((0.1, 0.2, -0.2), (0.1, 0.2, 0.2), (0.9, 0.2, -0.2), (0.9, 0.2, 0.2), (0.2, 0.32, -0.14), (0.2, 0.32, 0.14),
                                      (0.8, 0.32, -0.14), (0.8, 0.32, 0.14))])
    S.loft("forearm.R", "skin_lt", [(g1 - out * 0.2 + over * 0.02, 0.085, 0.085), (g1 + d * 0.08 + over * 0.24 - out * 0.08, 0.075, 0.075),
                                     (g1 + d * 0.1 + over * 0.28 + out * 0.12, 0.04, 0.04)], sides=5)


def staff():
    """Funnel staff: a turned shaft (thick at the butt, a swell under the fist, a knob under the funnel) with a
    darker bound grip, the funnel as one flaring bell with a broad gold rim and the orange flame standing in its
    mouth. The butt ferrule's end ring and the flame are the original's pieces (the grip measure reads them)."""
    H.frustum("forearm.R", "funnel", BUTT, lerp(BUTT, HEAD, 0.07), (0.11, 0.11), (0.14, 0.14), sides=6)      # ponteira
    S.lathe("forearm.R", "wood", BUTT, HEAD, [(0.12, 0.05), (0.135, 0.2), (0.115, 0.36), (0.115, 0.62), (0.1, 0.68), (0.17, 0.71),
                                              (0.17, 0.74), (0.11, 0.78)], sides=6)
    S.lathe("forearm.R", "wood_dk", BUTT, HEAD, [(0.115, 0.36), (0.15, 0.38), (0.15, 0.62), (0.115, 0.64)], sides=6)
    S.lathe("forearm.R", ("funnel_lt", "funnel", "funnel"), BUTT, HEAD, [(0.1, 0.75), (0.13, 0.8), (0.19, 0.88), (0.3, 0.95), (0.36, 1.0)], sides=8)
    S.lathe("forearm.R", GOLD, BUTT, HEAD, [(0.34, 0.955), (0.39, 0.975), (0.39, 1.02), (0.34, 1.04)], sides=8)
    H.frustum("forearm.R", "orange", lerp(BUTT, HEAD, 1.0), lerp(BUTT, HEAD, 1.24), (0.29, 0.29), (0.06, 0.06), sides=6)   # chama
    hands()


def make():
    head()
    torso()
    cape()
    amulet()
    pipe()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", (EL_X, EL_Y, 0.04), (EL_X, WR_Y, 0.08))
    arm(-1, "R", EL_R, WR_R)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        if side == "R":
            out["arm.R"], out["forearm.R"] = ((-SH_X, SH_Y, 0), EL_R), (EL_R, WR_R)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("o00F", "biped", PALETTE, make, joints(), dropped="ground", flat=True)
