"""Troll Berserker (n00V, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n00V.py OUT_ID=n00V-v2 tools/blender/hand_review.sh n00V biped

Same troll as tools/blender/units/n00V.py (skeleton, pose constants, thrown cleaver bone, grip word and build keywords
unchanged): tall, lean and stooped, purple hide with lighter shoulders and chest, a crimson mohawk, olive X harness,
rust sash, gold loincloth, cream shin wraps, charcoal bracers; one cleaver low and flat by the left thigh, the other
raised over the right shoulder for the throw. What changed is the construction: one lofted skin per mass, a joint on
every pivot, a sculpted head (jaw ahead of the brow, drooping nose, tusks up from the jaw), the mohawk and both
cleavers as drawn outlines. This is the base of the chain n00V -> n01O -> n02G: the troll language is the stooped
wedge trunk, the long ears and tusked jaw, the two-toed foot, the bracer on the forearm and the X harness.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0x84568A, "skin_lt": 0xB994CC, "skin_dk": 0x5E3C66, "gaunt": 0x4A4048, "strap": 0x7A7440,
    "sash": 0x8B3A32, "loin": 0xB8862E, "wrap": 0xB8A06C, "mohawk": 0xE0243A, "steel": 0xC2C6CE,
    "edge": 0xE4E8F0, "block": 0x4A4650, "tusk": 0xF0E8C8, "eye": 0x3A2A3A, "wood": 0x6E4A30,
    # v2: a light and a dark step of the masses
    "skin_md": 0x9A6CA2, "skin_sh": 0x4C3054, "loin_dk": 0x94681F, "wrap_dk": 0x8E7A4E, "sash_dk": 0x6C2C28,
    "gaunt_lt": 0x5E545C, "steel_dk": 0x9498A4, "mohawk_dk": 0xB01A30, "strap_dk": 0x5C5830,
}
SKIN = ("skin_md", "skin", "skin_dk")
LOW = ("skin", "skin_dk", "skin_sh")
PALE = ("skin_lt", "skin_lt", "skin_md")
WRAP = ("wrap", "wrap", "wrap_dk")
GAUNT = ("gaunt_lt", "gaunt", "gaunt")

HIP, KNEE, ANKLE = 1.2, 0.66, 0.2
HIP_X, KNEE_X, FOOT_X, KNEE_Z = 0.19, 0.23, 0.27, 0.07
WAIST, NECK, TOP = 1.52, 2.1, 2.75
SH_X, SH_Y, SH_Z = 0.5, 2.0, 0.08
# pose do papel (caster: mão direita erguida para o arremesso fica pronta, esquerda relaxada ao lado do quadril balança):
# cutelo esquerdo baixo ao lado da coxa, livre do arco do arremesso; cutelo direito erguido acima do ombro para arremessar
ELBOW = {"L": (0.64, 1.50, -0.02), "R": (-0.86, 2.13, 0.12)}
WRIST = {"L": (0.58, 1.12, 0.22), "R": (-0.72, 2.52, 0.28)}
SKIRT_MID = 1.15

# the stooped trunk: its sections stay level, their centres walk forward with the height (t = height)
CHEST = S.body([(1.44, 0.235, 0.19, 0.19), (1.6, 0.27, 0.22, 0.21), (1.82, 0.43, 0.3, 0.29), (1.98, 0.5, 0.31, 0.36),
                (2.1, 0.4, 0.27, 0.35), (2.2, 0.2, 0.18, 0.24)], origin=(0, 0, -0.41), along=(0, 1, 0.27))
LEVEL = {"axis": Y, "side": X, "front": Z}
HIPS = S.body([(1.0, 0.19, 0.17, 0.17), (1.1, 0.27, 0.22, 0.22), (1.36, 0.265, 0.215, 0.21), (1.56, 0.25, 0.2, 0.2)])
LOW_D = Vector((0, -0.3, 0.46)).normalized()      # the low cleaver's line: down and forward out of the left fist


def hem(p):
    """A barra da tanga acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    # neck, jaw and skull in one skin: the jaw pushed ahead, the crown narrow
    S.loft("head", SKIN, [((0, 2.0, 0.1), 0.15, 0.15, 0.16), ((0, 2.13, 0.16), 0.19, 0.27, 0.17), ((0, 2.28, 0.16), 0.235, 0.26, 0.2),
                          ((0, 2.43, 0.13), 0.21, 0.21, 0.2), ((0, 2.56, 0.1), 0.13, 0.14, 0.15)], sides=8, axis=Y)
    # brow: a dark overhanging wedge, the eyes sit in its shadow
    S.hull("head", "skin_dk", [Vector(p) for p in ((0.24, 2.47, 0.27), (-0.24, 2.47, 0.27), (0.21, 2.4, 0.4), (-0.21, 2.4, 0.4),
                                                   (0, 2.52, 0.34), (0, 2.42, 0.45), (0.2, 2.53, 0.16), (-0.2, 2.53, 0.16),
                                                   (0.23, 2.42, 0.2), (-0.23, 2.42, 0.2))])
    # the long drooping troll nose
    S.loft("head", SKIN, [((0, 2.42, 0.34), 0.08, 0.06), ((0, 2.32, 0.52), 0.09, 0.085),
                                                    ((0, 2.17, 0.63), 0.065, 0.07), ((0, 2.08, 0.6), 0.0, 0.0)],
           sides=5)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.12, 2.365, 0.345), (0.14, 0.065, 0.08), bevel=0.012, axes=(X + Y * (0.3 * s), Y, Z))
        S.loft("head", "tusk", [((s * 0.135, 2.12, 0.37), 0.065, 0.065), ((s * 0.18, 2.26, 0.47), 0.055, 0.055),
                                ((s * 0.19, 2.39, 0.5), 0.0, 0.0)], sides=4)
        S.loft("head", SKIN, [((s * 0.19, 2.36, 0.1), 0.07, 0.12), ((s * 0.38, 2.46, 0.04), 0.055, 0.1),
                              ((s * 0.62, 2.62, -0.06), 0.0, 0.0)], sides=4, shape="point", side=Z, front=Y)
    # mohawk: a dark root ridge from brow to nape and five thick crimson locks fanned along it, each tapering to a point
    S.profile("head", "mohawk_dk", [(0.36, 2.44), (0.34, 2.6), (0.04, 2.68), (-0.28, 2.54), (-0.4, 2.22), (-0.22, 2.2), (-0.1, 2.42),
                                    (0.04, 2.5)], 0.24, origin=(0, 0, 0), u=Z, v=Y)
    for (z, y), (dz, dy), reach in (((0.28, 2.54), (0.55, 1.0), 0.36), ((0.1, 2.6), (0.12, 1.0), 0.5), ((-0.1, 2.58), (-0.42, 1.0), 0.52),
                                    ((-0.26, 2.44), (-1.0, 0.55), 0.46), ((-0.3, 2.26), (-1.0, -0.45), 0.42)):
        root, d = Vector((0, y, z)), Vector((0, dy, dz)).normalized()
        S.loft("head", ("mohawk", "mohawk", "mohawk_dk"), [(root, 0.12, 0.17), (root + d * (reach * 0.5), 0.11, 0.15), (root + d * reach, 0.0, 0.0)],
               sides=4, shape="rect", side=X, front=d.cross(X))


def torso():
    S.loft("spine", SKIN, [CHEST(y) for y in (1.44, 1.6, 1.82, 1.98, 2.1, 2.2)], sides=12, **LEVEL)
    # the pale chest: one drawn plate
    S.plate("spine", "skin_lt", CHEST, [(0.34, 2.06), (-0.34, 2.06), (-0.3, 1.82), (-0.14, 1.62), (0.14, 1.62), (0.3, 1.82)], lift=0.03)
    # the X harness, front and back
    for face in (1, -1):
        for s in (-1, 1):
            S.band("spine", "strap", CHEST, [(s * 0.3, 2.1), (0.0, 1.86), (-s * 0.2, 1.6)], 0.14, face=face, lift=0.05)
    # the spare hatchet slung across the back
    a, b = Vector((0.32, 1.5, -0.27)), Vector((-0.26, 2.16, -0.31))
    S.lathe("spine", "wood", a, b, [(0.05, 0.0), (0.065, 0.1), (0.055, 0.6), (0.065, 1.0)], sides=5)
    d = (b - a).normalized()
    out = d.cross(Z).normalized()
    S.profile("spine", "steel_dk", [(-0.14, 0.0), (0.12, 0.0), (0.2, 0.3), (0.0, 0.38), (-0.22, 0.3)], 0.08, origin=a.lerp(b, 0.8), u=d, v=out)


def hips():
    S.loft("pelvis", LOW, [HIPS(y) for y in (1.0, 1.1, 1.36, 1.56)], sides=12, **HIPS.frame)
    S.belt("pelvis", "sash", HIPS, 1.36, 1.6, lift=0.055)
    p, n = S.on(HIPS, 0.0, 1.48)
    S.box("pelvis", "steel", p + n * 0.06, (0.2, 0.18, 0.08), bevel=0.03)                       # buckle
    # the sash's knot and its end hanging at the left hip
    S.profile("pelvis", "sash_dk", [(0.09, 0.02), (-0.09, 0.02), (-0.12, -0.3), (0.0, -0.5), (0.1, -0.36)], 0.09,
              origin=(0.31, 1.44, 0.1), u=Z, v=(0.12, 1, 0))
    # loincloth: a ragged gold apron in front, a shorter darker one behind; the hems follow the thighs
    H.soft(S.profile("pelvis", "loin", [(0.23, 0.0), (-0.23, 0.0), (-0.2, -0.36), (-0.1, -0.3), (-0.02, -0.64), (0.09, -0.4), (0.19, -0.48)],
                     0.08, origin=(0, 1.42, 0.235), u=X, v=(0, 1, -0.05)), hem)
    H.soft(S.profile("pelvis", "loin_dk", [(0.24, 0.0), (-0.24, 0.0), (-0.2, -0.38), (0.02, -0.56), (0.2, -0.4)], 0.08,
                     origin=(0, 1.42, -0.225), u=X, v=(0, 1, 0.05)), hem)
    # pouch on the right hip
    S.hull("pelvis", ("strap", "strap", "strap_dk"), S.ball((-0.33, 1.26, 0.03), (0.13, 0.18, 0.16), n=10), jitter=0.06, seed=3)


def leg(s, side):
    """Long thin leg: thigh, a knee ball, the shin in its cream wrap, a big two-toed foot."""
    hip, knee, ankle = Vector((s * HIP_X, HIP + 0.04, 0)), Vector((s * KNEE_X, KNEE, KNEE_Z)), Vector((s * FOOT_X, ANKLE, 0))
    x = s * FOOT_X
    S.joint(f"thigh.{side}", "skin", hip, 0.19, 0.19, grow=1.0)
    S.limb(f"thigh.{side}", ("skin", "skin", "skin_dk"), hip, knee, (0.18, 0.19), (0.125, 0.135), bend=(s * 0.02, 0, 0.02), swell=1.1)
    S.joint(f"shin.{side}", "skin_dk", knee, 0.135, 0.135, grow=1.15)
    S.limb(f"shin.{side}", WRAP, knee.lerp(ankle, 0.1), ankle.lerp(knee, 0.12), (0.145, 0.15, 0.17), (0.125, 0.13), swell=1.12)
    S.joint(f"foot.{side}", "skin_dk", ankle, 0.125, 0.125, grow=1.1)
    S.loft(f"foot.{side}", LOW, [((x, 0.1, -0.17), 0.1, 0.09), ((x, 0.13, -0.04), 0.14, 0.13), ((x, 0.1, 0.2), 0.18, 0.1),
                                 ((x, 0.075, 0.34), 0.19, 0.075)], sides=6, side=X, front=Y, axis=Z)
    for dx, w, reach in ((-s * 0.095, 0.1, 0.58), (s * 0.095, 0.09, 0.53)):
        S.loft(f"foot.{side}", LOW, [((x + dx, 0.075, 0.28), w, 0.075), ((x + dx, 0.07, reach - 0.08), w * 0.9, 0.065),
                                     ((x + dx, 0.045, reach), w * 0.5, 0.035)], sides=5, side=X, front=Y, axis=Z)


def fist(side, centre, axis, r=0.165):
    S.hull(f"forearm.{side}", "skin", S.ball(centre, (r, r * 0.82, r * 1.05), n=12, axis=axis), jitter=0.06, seed=5)


def arm(s, side):
    """Thin arm: the pale shoulder mass stays on the trunk, the arm's cap turns in it; an elbow ball, a flared
    charcoal bracer on the forearm."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y + 0.02, SH_Z)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.hull("spine", PALE, S.ring_points([((s * 0.24, 2.14, 0.1), 0.14, 0.2), ((s * 0.46, 2.1, 0.09), 0.2, 0.24),
                                         ((s * 0.66, 1.98, 0.08), 0.15, 0.2)], sides=7, side=Y, front=Z, axis=X))
    S.joint(up, "skin_md", sh, 0.17, 0.17, grow=1.08)
    S.limb(up, SKIN, sh, elbow, (0.16, 0.17), (0.115, 0.12), swell=1.12)
    S.joint(fore, "skin_dk", elbow, 0.12, 0.125, grow=1.15)
    S.limb(fore, ("skin", "skin", "skin_dk"), elbow, wrist, 0.12, 0.11)
    S.lathe(fore, GAUNT, elbow.lerp(wrist, 0.22), elbow.lerp(wrist, 0.86), [(0.125, 0.0), (0.185, 0.14), (0.165, 0.86), (0.125, 1.0)], sides=7)


def blade(bone, origin, along, across, grows):
    """A butcher's cleaver blade drawn in outline: a broad steel slab with a clipped corner at its back, a paler
    bevelled edge strip on its cutting side. `grows` = (length, back, edge) in metres."""
    length, back, edge = grows
    slab = [(0.0, -back * 0.8), (0.0, edge * 0.82), (length, edge * 0.9), (length, -back * 0.5), (length - 0.14, -back)]
    bit = [(-0.02, edge * 0.78), (-0.02, edge), (length * 0.5, edge * 1.12), (length + 0.03, edge * 1.05), (length + 0.03, edge * 0.86)]
    S.profile(bone, "steel", slab, 0.08, origin=origin, u=along, v=across)
    S.profile(bone, "edge", bit, 0.055, origin=origin, u=along, v=across)


def cleavers():
    # left: low beside the thigh, the blade lying flat and forward (the match camera sees its face)
    butt, neck = Vector((0.58, 1.22, 0.07)), Vector((0.58, 0.94, 0.5))
    S.lathe("forearm.L", "wood", butt, neck, [(0.0, -0.04), (0.085, 0.0), (0.07, 0.2), (0.07, 1.0)], sides=5)
    fist("L", (0.58, 1.1, 0.26), LOW_D)
    S.box("forearm.L", "block", neck - LOW_D * 0.02, (0.3, 0.13, 0.14), bevel=0.03, axes=(X, LOW_D.cross(X), LOW_D))
    blade("forearm.L", neck + LOW_D * 0.03, LOW_D, X, (0.49, 0.17, 0.27))
    # right: raised over the shoulder on its own bone (thrown), the blade standing upright and pointing forward
    S.lathe("cleaver", "wood", (-0.72, 2.3, 0.2), (-0.68, 2.98, 0.36), [(0.0, -0.04), (0.085, 0.0), (0.07, 0.2), (0.07, 1.0)], sides=5)
    fist("R", (-0.708, 2.57, 0.268), Vector((0.04, 0.68, 0.16)))
    S.box("cleaver", "block", (-0.68, 2.86, 0.36), (0.14, 0.34, 0.2), bevel=0.03)
    blade("cleaver", (-0.68, 2.88, 0.44), Z, -Y, (0.53, 0.2, 0.26))


def make():
    head()
    torso()
    hips()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    cleavers()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, SH_Z), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


# o cutelo erguido (direito) é o arremessado: osso próprio na mão, some depois do golpe e volta no fim do clipe
THROWN = [("cleaver", "forearm.R", WRIST["R"], (-0.68, 2.9, 0.5))]
H.build("n00V", "biped", PALETTE, make, joints(), extras=THROWN, thrown="cleaver", hand="L:-;R:-0.06,0.70,0.28")
