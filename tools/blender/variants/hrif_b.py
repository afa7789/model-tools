"""Sniper (hrif), variante B do experimento: a mesma pose, paleta e peças de identidade de units/hrif.py, modelada
MAIS RICA (frusta de 11-12 lados, membros em 2-3 segmentos, capa em mais painéis, chanfros) e depois decimada peça
a peça (H.build(decimate=...)) para o mesmo orçamento de triângulos da variante A.

    UNIT_SCRIPT=tools/blender/variants/hrif_b.py OUT_ID=hrif_b tools/blender/hand_review.sh hrif biped
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "coat": 0x565F4F, "coat_dk": 0x464E41, "pants": 0x4D5646, "boot": 0x34343B, "glove": 0x3A3A42,
    "cape": 0x8A6440, "cape_lt": 0xB89868, "cape_dk": 0x5E4530, "sleeve": 0x6A4E36,
    "helmet": 0x5A5C66, "skin": 0xD1A084, "belt": 0x5A4030, "pack": 0x9A8460,
    "lantern": 0x4F8CFF, "lantern_fr": 0x3A3A42, "wood": 0x6A4028, "steel": 0xA2A8B2, "bipod": 0x5C6068,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.08, 0.50, 0.17, 0.23, 0.27
WAIST, NECK, TOP = 1.42, 2.16, 2.70
SH_X, SH_Y = 0.52, 2.04
BUTT, TIP = Vector((0.32, 1.56, -0.78)), Vector((0.0, 1.52, 2.56))
ELBOW = {"L": (0.68, 1.50, -0.30), "R": (-0.56, 1.48, 0.34)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.24) + Vector((0.04, 0.02, 0))), "R": tuple(BUTT.lerp(TIP, 0.47) + Vector((-0.06, 0.0, 0)))}
SKIRT_MID = 1.05
RICH = 12       # lados das peças redondas antes da decimação


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "skin", (0, 2.12, 0.05), (0, 2.40, 0.05), (0.17, 0.19), (0.19, 0.2), sides=RICH)
    H.frustum("head", "helmet", (0, 2.36, 0.08), (0, 2.46, 0.04), (0.25, 0.27), (0.22, 0.22), sides=RICH)
    H.chain("head", "cape", [(0, 2.06, -0.08), (0, 2.26, -0.08), (0, 2.46, -0.06)], [(0.4, 0.34), (0.39, 0.34), (0.33, 0.3)], sides=RICH)
    H.chain("head", "cape_lt", [(0, 2.46, -0.06), (0.01, 2.6, -0.1), (0.03, 2.70, -0.16)], [(0.33, 0.3), (0.25, 0.23), (0.13, 0.12)], sides=RICH)
    H.chain("head", "cape_lt", [(0.03, 2.56, -0.2), (0.06, 2.52, -0.36), (0.08, 2.42, -0.5)], [(0.2, 0.12), (0.14, 0.09), (0.06, 0.04)], sides=4)


def cape():
    """A capa em mais painéis: manto em três anéis irregulares e cinco tiras rasgadas em dois segmentos."""
    H.chain("spine", "cape", [(0.04, 1.62, -0.06), (0.03, 1.8, -0.05), (0, 2.02, -0.02)],
            [(0.84, 0.56), (0.76, 0.52), (0.6, 0.42)], sides=11)
    H.chain("spine", "cape_lt", [(0, 2.02, -0.02), (0, 2.12, -0.03), (0, 2.2, -0.04)], [(0.6, 0.42), (0.5, 0.38), (0.34, 0.3)], sides=11)
    H.chain("spine", "cape_dk", [(0.2, 1.7, -0.42), (0.17, 1.35, -0.52), (0.12, 1.0, -0.6)], [(0.5, 0.1), (0.42, 0.08), (0.3, 0.05)], sides=4)
    H.chain("spine", "cape_dk", [(-0.5, 1.72, -0.2), (-0.62, 1.46, -0.25), (-0.72, 1.22, -0.3)], [(0.16, 0.3), (0.11, 0.23), (0.05, 0.14)], sides=4)
    H.chain("spine", "cape_dk", [(0.55, 1.7, 0.2), (0.68, 1.5, 0.24), (0.8, 1.3, 0.28)], [(0.14, 0.24), (0.09, 0.18), (0.04, 0.1)], sides=4)
    H.frustum("spine", "cape", (-0.3, 1.66, 0.36), (-0.36, 1.42, 0.44), (0.2, 0.07), (0.08, 0.03), sides=4)       # tiras extras
    H.frustum("spine", "cape", (0.3, 1.66, -0.5), (0.42, 1.36, -0.56), (0.18, 0.07), (0.07, 0.03), sides=4)


def torso():
    H.chain("spine", "coat", [(0, WAIST - 0.04, 0), (0, 1.75, 0), (0, 2.05, 0)], [(0.42, 0.34), (0.47, 0.36), (0.5, 0.36)], sides=RICH)
    cape()
    H.frustum("spine", "pack", (-0.2, 1.5, -0.42), (-0.2, 1.95, -0.5), (0.3, 0.14), (0.28, 0.14), sides=RICH)
    H.frustum("spine", "lantern_fr", (-0.3, 2.0, -0.5), (-0.3, 2.06, -0.5), (0.2, 0.2), (0.19, 0.19), sides=4)
    H.frustum("spine", "lantern", (-0.3, 2.06, -0.5), (-0.3, 2.32, -0.5), (0.19, 0.19), (0.16, 0.16), sides=RICH)
    H.frustum("spine", "lantern_fr", (-0.3, 2.32, -0.5), (-0.3, 2.4, -0.5), (0.17, 0.17), (0.05, 0.05), sides=4)
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.44, 0.36), (0.44, 0.36), sides=RICH)
    skirt = H.frustum("pelvis", "coat", (0, 0.66, 0), (0, WAIST - 0.05, 0), (0.6, 0.42), (0.45, 0.36), sides=10)   # macia: fica fora da decimação
    H.soft(skirt, hem)
    H.frustum("pelvis", "pants", (0, 0.84, 0), (0, 1.12, 0), (0.38, 0.3), (0.42, 0.34), sides=RICH)


def leg(s, side):
    knee, hip = Vector((s * KNEE_X, KNEE - 0.04, 0)), Vector((s * LEG_X, HIP + 0.04, 0))
    H.chain(f"thigh.{side}", "pants", [knee, knee.lerp(hip, 0.5), hip], [(0.25, 0.26), (0.26, 0.28), (0.22, 0.26)], sides=RICH)
    H.frustum(f"shin.{side}", "pants", (s * KNEE_X, 0.3, 0), (s * KNEE_X, KNEE + 0.02, 0), (0.18, 0.18), (0.21, 0.2), sides=RICH)
    H.frustum(f"shin.{side}", "boot", (s * KNEE_X, 0.04, 0), (s * KNEE_X, 0.36, 0), (0.2, 0.22), (0.18, 0.2), sides=RICH)
    H.frustum(f"foot.{side}", "boot", (s * KNEE_X, 0.1, 0.05), (s * KNEE_X, 0.08, 0.42), (0.2, 0.11), (0.17, 0.07), sides=RICH)


def arm(s, side):
    shoulder, elbow, wrist = Vector((s * (SH_X + 0.03), SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    H.chain(f"arm.{side}", "sleeve", [shoulder, shoulder.lerp(elbow, 0.5), elbow], [(0.22, 0.25), (0.22, 0.24), (0.19, 0.2)], sides=RICH)
    H.chain(f"forearm.{side}", "sleeve", [elbow, elbow.lerp(wrist, 0.4), elbow.lerp(wrist, 0.78)], [(0.19, 0.2), (0.19, 0.2), (0.16, 0.17)], sides=RICH)
    H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.74), elbow.lerp(wrist, 1.14), (0.17, 0.18), (0.16, 0.17), sides=RICH)


def rifle():
    axis = (TIP - BUTT).normalized()
    grip, fore = BUTT.lerp(TIP, 0.2), BUTT.lerp(TIP, 0.56)
    H.chain("forearm.L", "wood", [BUTT, BUTT.lerp(grip, 0.2), grip], [(0.12, 0.19), (0.14, 0.22), (0.13, 0.16)], sides=4)   # coronha chanfrada
    H.frustum("forearm.L", "wood", grip, fore, (0.19, 0.18), (0.18, 0.17), sides=RICH)
    H.frustum("forearm.L", "steel", fore, TIP - axis * 0.24, (0.17, 0.16), (0.16, 0.15), sides=RICH)
    H.chain("forearm.L", "glove", [TIP - axis * 0.24, TIP - axis * 0.04, TIP], [(0.21, 0.2), (0.21, 0.2), (0.17, 0.16)], sides=RICH)   # freio chanfrado
    hinge = BUTT.lerp(TIP, 0.74) + Vector((0, -0.17, 0))
    for s in (-1, 1):
        side = Vector((s * 0.2, 0, 0))
        H.frustum("forearm.L", "bipod", hinge + side, hinge + side - axis * 0.5, (0.07, 0.07), (0.07, 0.07), sides=4)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# 1972 triângulos antes do corte; 0,3 deixa 708 (variante A: 704)
H.build("hrif", "biped", PALETTE, make, joints(), hand="L:-0.28,2.54,-0.03", decimate=0.3)
