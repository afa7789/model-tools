"""Troll Trapper (n01O, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01O.py OUT_ID=n01O-v2 tools/blender/hand_review.sh n01O biped

Same troll as tools/blender/units/n01O.py (skeleton, pose constants, thrown cleaver bone, grip word and build keywords
unchanged): tall, lean and stooped, purple hide, petrol vest open in a pale V, pale pauldrons with a gold rim, orange
sash, cream shin wraps, charcoal bracers; two cleavers level ahead, one per fist, blades lying flat; a tall crest in
cream and crimson bands; a three-weight bolas hanging from the left wrist; the rolled net across the back.
The middle of the chain n00V -> n01O -> n02G: the construction is n00V's (stooped wedge trunk in one skin, jaw ahead
of the brow, drooping nose, tusks up from the jaw, two-toed foot, flared bracer, cleaver drawn in outline); the vest
and the rolled net are what become n02G's cape and thrown net.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones
    "skin": 0x8A5A92, "skin_dk": 0x5E3C66, "chest": 0xB78FC9, "vest": 0x2B4048, "pauldron": 0x8E84A0, "trim": 0xC8A040,
    "sash": 0xC8561E, "wrap": 0xB5A173, "brace": 0x3A3A44, "mohawk": 0xC0203C, "stripe": 0xEFE4C4,
    "eye": 0xFF9A1C, "tusk": 0xE6DCC0, "blade": 0xA4A8B4, "edge": 0xE2DFD2, "grip": 0x3A3034,
    "rust": 0x8A4A2A,
    # v2: a light and a dark step of the masses
    "skin_sh": 0x4C3054, "vest_lt": 0x37525C, "vest_dk": 0x223238, "pauldron_lt": 0xA59CB6,
    "pauldron_dk": 0x736A86, "sash_dk": 0x9C4216, "wrap_lt": 0xC8B688, "wrap_dk": 0x8E7C54, "brace_lt": 0x50505C,
    "stripe_dk": 0xCFC29C, "blade_dk": 0x7E8290,
}
SKIN = ("skin", "skin", "skin_dk")
LOW = ("skin", "skin_dk", "skin_sh")
FOOT = ("skin_dk", "skin_dk", "skin_sh")
VEST = ("vest_lt", "vest", "vest_dk")
PAULD = ("pauldron_lt", "pauldron", "pauldron_dk")
WRAP = ("wrap", "wrap", "wrap_dk")
NET = ("wrap_lt", "wrap", "wrap_dk")
GAUNT = ("brace_lt", "brace", "brace")
CREAM = ("stripe", "stripe", "stripe_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X, KNEE_Z = 1.2, 0.66, 0.22, 0.19, 0.24, 0.29, 0.07
WAIST, NECK, TOP = 1.46, 2.12, 2.76
SH_X, SH_Y = 0.5, 2.0
# pose do papel (idle_fwd / walk_fwd): os dois cutelos nivelados à frente, um em cada punho, lâminas deitadas (a câmera
# de partida vê a face larga); a boleadeira de três pesos pende do punho esquerdo
ELBOW = {"L": (0.66, 1.56, 0.02), "R": (-0.66, 1.56, 0.02)}
WRIST = {"L": (0.5, 1.5, 0.5), "R": (-0.5, 1.5, 0.5)}
SKIRT_MID = 1.15

# the stooped trunk: its sections stay level, their centres walk forward with the height (t = height)
CHEST = S.body([(1.4, 0.25, 0.2, 0.19), (1.6, 0.28, 0.22, 0.21), (1.82, 0.42, 0.29, 0.28), (1.98, 0.48, 0.3, 0.33),
                (2.1, 0.38, 0.26, 0.32), (2.2, 0.2, 0.18, 0.22)], origin=(0, 0, -0.5), along=(0, 1, 0.34))
LEVEL = {"axis": Y, "side": X, "front": Z}
HIPS = S.body([(1.0, 0.19, 0.17, 0.17), (1.1, 0.27, 0.22, 0.22), (1.36, 0.265, 0.215, 0.21), (1.56, 0.25, 0.2, 0.2)])
# the crest, one blade: (outer y, z), (inner y, z), half width at the root, tone of the band that starts here
CREST = [((2.44, 0.46), (2.42, 0.3), 0.15, "stripe"), ((2.84, 0.52), (2.52, 0.24), 0.16, "mohawk"),
         ((3.3, 0.3), (2.6, 0.1), 0.16, "stripe"), ((3.4, 0.0), (2.6, 0.0), 0.16, "mohawk"),
         ((3.0, -0.52), (2.52, -0.16), 0.15, "stripe"), ((2.46, -0.64), (2.34, -0.24), 0.14, None)]
STOOP = (0, -0.05, 0.14)        # the head hangs forward of the neck joint


def hem(p):
    """A barra da tanga acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    first = len(H.PIECES)
    skull()
    shift = S.K(STOOP) - S.K((0, 0, 0))
    for obj, _ in H.PIECES[first:]:
        for v in obj.data.vertices:
            v.co += shift


def skull():
    # neck, jaw and skull in one skin: the jaw pushed ahead, the crown narrow
    S.loft("head", SKIN, [((0, 2.0, 0.1), 0.16, 0.16, 0.17), ((0, 2.13, 0.16), 0.21, 0.29, 0.18), ((0, 2.28, 0.16), 0.255, 0.28, 0.21),
                          ((0, 2.43, 0.13), 0.23, 0.22, 0.21), ((0, 2.57, 0.1), 0.14, 0.15, 0.16)], sides=8, axis=Y)
    # brow: a dark overhanging wedge, the orange eyes sit in its shadow
    S.hull("head", "skin_dk", [Vector(p) for p in ((0.24, 2.47, 0.27), (-0.24, 2.47, 0.27), (0.21, 2.4, 0.4), (-0.21, 2.4, 0.4),
                                                   (0, 2.52, 0.34), (0, 2.42, 0.45), (0.2, 2.53, 0.16), (-0.2, 2.53, 0.16),
                                                   (0.23, 2.42, 0.2), (-0.23, 2.42, 0.2))])
    # the long drooping troll nose
    S.loft("head", SKIN, [((0, 2.42, 0.34), 0.08, 0.06), ((0, 2.32, 0.52), 0.095, 0.09),
                          ((0, 2.16, 0.64), 0.07, 0.075), ((0, 2.06, 0.6), 0.0, 0.0)], sides=5)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.12, 2.365, 0.345), (0.14, 0.065, 0.08), bevel=0.012, axes=(X + Y * (0.3 * s), Y, Z))
        S.loft("head", "tusk", [((s * 0.15, 2.1, 0.37), 0.1, 0.1), ((s * 0.23, 2.3, 0.5), 0.08, 0.08),
                                ((s * 0.29, 2.54, 0.56), 0.0, 0.0)], sides=4)
        # big ears laid back along the skull
        S.loft("head", SKIN, [((s * 0.19, 2.34, 0.08), 0.07, 0.13), ((s * 0.31, 2.36, -0.1), 0.055, 0.12),
                              ((s * 0.4, 2.36, -0.36), 0.0, 0.0)], sides=4, shape="point", side=Z, front=Y)
    # the crest: one blade from brow to nape, cream and crimson bands painted flat on it
    rings = []
    for (oy, oz), (iy, iz), w, _ in CREST:
        outer, inner = Vector((0, oy, oz)), Vector((0, iy, iz))
        rings.append([inner + X * w, outer + X * (w * 0.6), outer - X * (w * 0.6), inner - X * w])
    S.skin("head", "stripe", rings, paint=lambda k, i: CREST[k][3])


def torso():
    S.loft("spine", VEST, [CHEST(y) for y in (1.4, 1.6, 1.82, 1.98, 2.1, 2.2)], sides=12, **LEVEL)
    # the vest open in a V: the pale chest as one drawn plate
    S.plate("spine", "chest", CHEST, [(0.25, 2.12), (-0.25, 2.12), (-0.07, 1.6), (0.07, 1.6)], lift=0.03)
    # the rolled net across the back, two broad ties
    a, b = Vector((-0.48, 1.65, -0.27)), Vector((0.48, 1.99, -0.2))
    S.lathe("spine", NET, a, b, [(0.0, -0.03), (0.15, 0.0), (0.2, 0.1), (0.2, 0.9), (0.15, 1.0), (0.0, 1.03)], sides=7)
    for t in (0.26, 0.72):
        S.lathe("spine", "rust", a.lerp(b, t - 0.075), a.lerp(b, t + 0.075), [(0.19, 0.0), (0.23, 0.2), (0.23, 0.8), (0.19, 1.0)], sides=7)


def hips():
    S.loft("pelvis", LOW, [HIPS(y) for y in (1.0, 1.1, 1.36, 1.56)], sides=12, **HIPS.frame)
    S.belt("pelvis", "sash", HIPS, 1.3, 1.55, lift=0.055)
    # the sash's knot and its two ends
    S.hull("pelvis", "sash", S.ball((0, 1.42, 0.27), (0.14, 0.11, 0.09), n=10), jitter=0.06, seed=2)
    S.profile("pelvis", "sash", [(0.13, 0.0), (-0.11, 0.0), (-0.15, -0.26), (-0.04, -0.2), (0.07, -0.4), (0.16, -0.3)], 0.07,
              origin=(0.01, 1.4, 0.3), u=X, v=(0, 1, -0.04))
    # loincloth: a ragged petrol apron in front, a shorter one behind; the hems follow the thighs
    H.soft(S.profile("pelvis", "vest", [(0.23, 0.0), (-0.23, 0.0), (-0.2, -0.36), (-0.1, -0.3), (-0.02, -0.62), (0.09, -0.4), (0.19, -0.48)],
                     0.08, origin=(0, 1.42, 0.235), u=X, v=(0, 1, -0.05)), hem)
    H.soft(S.profile("pelvis", "vest_dk", [(0.24, 0.0), (-0.24, 0.0), (-0.2, -0.4), (0.02, -0.6), (0.2, -0.42)], 0.08,
                     origin=(0, 1.42, -0.225), u=X, v=(0, 1, 0.05)), hem)


def leg(s, side):
    """Long thin leg: thigh, a knee ball, the shin in its cream wrap, a big dark two-toed foot."""
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.04, 0)), Vector((s * KNEE_X, KNEE, KNEE_Z)), Vector((s * FOOT_X, ANKLE, 0))
    x = s * FOOT_X
    S.joint(f"thigh.{side}", "skin", hip, 0.2, 0.2, grow=1.0)
    S.limb(f"thigh.{side}", ("skin", "skin", "skin_dk"), hip, knee, (0.2, 0.21), (0.14, 0.15), bend=(s * 0.02, 0, 0.02), swell=1.1)
    S.joint(f"shin.{side}", "skin_dk", knee, 0.15, 0.15, grow=1.15)
    S.limb(f"shin.{side}", WRAP, knee.lerp(ankle, 0.1), ankle.lerp(knee, 0.12), (0.16, 0.165, 0.185), (0.135, 0.14), swell=1.12)
    S.joint(f"foot.{side}", "skin_dk", ankle, 0.125, 0.125, grow=1.1)
    S.loft(f"foot.{side}", FOOT, [((x, 0.1, -0.17), 0.1, 0.09), ((x, 0.13, -0.04), 0.14, 0.13), ((x, 0.1, 0.2), 0.18, 0.1),
                                 ((x, 0.075, 0.34), 0.19, 0.075)], sides=6, side=X, front=Y, axis=Z)
    for dx, w, reach in ((-s * 0.095, 0.1, 0.58), (s * 0.095, 0.09, 0.53)):
        S.loft(f"foot.{side}", FOOT, [((x + dx, 0.075, 0.28), w, 0.075), ((x + dx, 0.07, reach - 0.08), w * 0.9, 0.065),
                                     ((x + dx, 0.045, reach), w * 0.5, 0.035)], sides=5, side=X, front=Y, axis=Z)


def arm(s, side):
    """Thin arm: the pale pauldron with its gold rim stays on the trunk, the arm's cap turns under it; an elbow ball,
    one flared charcoal bracer, a fist closed on the cleaver's grip."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, 0.0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.hull("spine", "trim", S.ring_points([((s * 0.46, 2.06, 0.04), 0.22, 0.3), ((s * 0.76, 1.92, 0.03), 0.19, 0.28)],
                                          sides=7, side=Y, front=Z, axis=X))
    S.mass("spine", PAULD, S.ring_points([((s * 0.2, 2.2, 0.08), 0.13, 0.2), ((s * 0.47, 2.18, 0.05), 0.24, 0.31),
                                          ((s * 0.78, 2.03, 0.03), 0.2, 0.29)], sides=7, side=Y, front=Z, axis=X))
    S.joint(up, "skin", sh, 0.17, 0.17, grow=1.05)
    S.limb(up, SKIN, sh, elbow, (0.18, 0.19), (0.135, 0.14), swell=1.18)
    S.joint(fore, "skin_dk", elbow, 0.135, 0.14, grow=1.15)
    S.limb(fore, ("skin", "skin", "skin_dk"), elbow, wrist, 0.135, 0.12)
    S.lathe(fore, GAUNT, elbow.lerp(wrist, 0.36), elbow.lerp(wrist, 0.82), [(0.13, 0.0), (0.195, 0.16), (0.175, 0.84), (0.13, 1.0)], sides=7)
    S.hull(fore, "skin", S.ball(wrist + Z * 0.07, (0.19, 0.2, 0.16), n=12, axis=Z), jitter=0.06, seed=5)


def cleaver(s, side):
    """A butcher's cleaver lying flat and level ahead of the fist: a dark grip and bolster, then one drawn blade: a
    dark thick back, the steel cheek dropping from a heel behind the grip, a pale bevelled edge, the corner clipped."""
    x, y, z = WRIST[side]
    bone = "cleaver" if side == "R" else f"forearm.{side}"      # o direito é o arremessado (osso próprio)
    S.lathe(bone, "grip", (x, y + 0.02, z - 0.16), (x, y - 0.02, z + 0.3), [(0.0, -0.04), (0.08, 0.0), (0.07, 0.2), (0.07, 1.0)], sides=5)
    S.box(bone, "grip", (x + s * 0.02, y - 0.02, z + 0.29), (0.26, 0.13, 0.12), bevel=0.03)
    along, across = Vector((0, -0.1, 1)).normalized(), X * s
    o = Vector((x + s * 0.12, y - 0.025, z + 0.3))
    S.profile(bone, "blade_dk", [(0.0, -0.24), (0.0, -0.1), (0.77, -0.08), (0.77, -0.2), (0.68, -0.27)], 0.08, origin=o, u=along, v=across)
    S.profile(bone, "blade", [(0.0, -0.11), (0.0, 0.02), (0.1, 0.2), (0.66, 0.25), (0.77, 0.06), (0.77, -0.09)], 0.05,
              origin=o, u=along, v=across)
    S.profile(bone, "edge", [(0.07, 0.15), (0.13, 0.27), (0.66, 0.34), (0.78, 0.1), (0.78, 0.04), (0.66, 0.23)], 0.035,
              origin=o, u=along, v=across)


def bolas():
    """Bolas: one thick cord bundle from the left wrist to a knot, three big cream weights in drops fanned below it,
    outside the body's outline."""
    x, y, z = WRIST["L"]
    knot = Vector((x + 0.36, y - 0.36, z - 0.16))
    S.sweep("forearm.L", WRAP, [(Vector((x + 0.08, y - 0.08, z - 0.06)), 0.085), (Vector((x + 0.26, y - 0.2, z - 0.12)), 0.09),
                                (knot, 0.095)], side=Z, sides=5)
    S.hull("forearm.L", "wrap", S.ball(knot, 0.13, n=8))
    for end in ((x + 0.46, y - 0.92, z + 0.02), (x + 0.3, y - 1.0, z - 0.42), (x + 0.72, y - 1.14, z - 0.4)):
        S.lathe("forearm.L", CREAM, knot, end, [(0.055, 0.0), (0.06, 0.4), (0.2, 0.68), (0.19, 0.86), (0.0, 1.0)], sides=6)


def make():
    head()
    torso()
    hips()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
        cleaver(s, side)
    bolas()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


THROWN = [("cleaver", "forearm.R", WRIST["R"], (WRIST["R"][0], WRIST["R"][1], WRIST["R"][2] + 0.6))]
H.build("n01O", "biped", PALETTE, make, joints(), extras=THROWN, thrown="cleaver", hand="L:still;R:0.1,1,-0.1")        # as lâminas apontam à frente; a boleadeira não é a arma
