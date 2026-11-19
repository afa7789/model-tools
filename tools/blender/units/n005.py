"""Warlock (n005): medido em artifacts/model-sheets/refs/n005/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n005.py -- <out.glb>

Brutamontes de sobretudo carvão com lapelas e forro vinho e máscara de gás; pose do papel fwd: revólver apontado à
frente na mão direita (antebraço R), frasco de líquido laranja erguido à frente na esquerda.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "coat": 0x45454F, "coat_lt": 0x64646F, "lapel": 0x8A2740, "lining": 0x641E32, "under": 0x2F2F37, "boot": 0x3A3A42,
    "sole": 0x26262C, "mask": 0x4A4A55, "mask_lt": 0x7A7A88, "lens": 0xFF3344, "filter": 0x9A9AA6, "metal": 0xA4A4B0,
    "metal_dk": 0x5A5A64, "glass": 0xD8E0DC, "liquid": 0xFF7A10, "glove": 0x585862,
}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.52, 0.17, 0.3
WAIST, NECK, TOP = 1.3, 2.1, 2.72
SH_X, SH_Y = 0.72, 2.2
# pose do papel (idle_fwd / walk_fwd): antebraço direito nivelado à frente com o revólver; esquerdo erguido com o frasco
# (revólver curto e mãos perto do corpo: o jogo centra a caixa do modelo no disco de time)
ELBOW = {"R": (-0.84, 1.62, -0.06), "L": (0.88, 1.66, 0.1)}
WRIST = {"R": (-0.66, 1.56, 0.6), "L": (0.72, 1.85, 0.64)}
SKIRT_MID = 0.95


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "mask", (0, 2.0, 0.06), (0, 2.4, 0.1), (0.22, 0.22), (0.25, 0.24), sides=8)
    H.frustum("head", "mask_lt", (0, 2.4, 0.1), (0, 2.72, 0.08), (0.25, 0.24), (0.16, 0.15), sides=8)      # topo claro
    H.frustum("head", "filter", (0, 2.14, 0.24), (0, 2.14, 0.46), (0.11, 0.11), (0.13, 0.13), sides=8)
    H.frustum("head", "mask", (0, 2.14, 0.2), (0, 2.14, 0.26), (0.18, 0.15), (0.12, 0.12), sides=8)
    for s in (-1, 1):       # lentes hexagonais vermelhas, o dobro das antigas
        H.frustum("head", "lens", (s * 0.14, 2.42, 0.26), (s * 0.14, 2.44, 0.4), (0.14, 0.14), (0.13, 0.13), sides=6)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 2.0, 0), (0.5, 0.4), (0.62, 0.44), sides=8)
    H.frustum("spine", "coat_lt", (0, 2.0, 0), (0, 2.28, 0), (0.62, 0.44), (0.36, 0.3), sides=8)        # ombros um tom acima
    H.frustum("spine", "lining", (0, 1.4, 0.3), (0, 2.1, 0.3), (0.2, 0.12), (0.22, 0.12), sides=4)      # peito aberto: forro vinho
    for s in (-1, 1):   # lapelas largas em vinho
        H.frustum("spine", "lapel", (s * 0.2, 1.42, 0.43), (s * 0.44, 2.2, 0.4), (0.13, 0.06), (0.26, 0.09), sides=4)
    H.frustum("spine", "lapel", (0, 2.08, -0.1), (0, 2.36, -0.12), (0.46, 0.36), (0.5, 0.42), sides=8)    # gola alta vinho, aberta para cima
    H.frustum("pelvis", "under", (0, WAIST - 0.1, 0), (0, WAIST + 0.04, 0), (0.46, 0.38), (0.46, 0.38), sides=8)
    skirt = H.frustum("pelvis", "coat", (0, 0.4, 0), (0, WAIST - 0.04, 0), (0.66, 0.46), (0.5, 0.4), sides=8)
    H.soft(skirt, hem)
    H.frustum("pelvis", "lining", (0, 0.42, 0.42), (0, WAIST - 0.06, 0.36), (0.2, 0.05), (0.1, 0.05), sides=4)   # forro na abertura da saia
    H.frustum("pelvis", "under", (0, 0.8, 0), (0, 1.1, 0), (0.4, 0.34), (0.44, 0.36), sides=8)


def arm(s, side):
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(f"arm.{side}", "coat_lt", (s * (SH_X - 0.08), SH_Y + 0.12, 0), (s * SH_X, SH_Y - 0.12, 0), (0.28, 0.3), (0.3, 0.32), sides=8)   # ombro
    H.frustum(f"arm.{side}", "coat", (s * SH_X, SH_Y - 0.05, 0), elbow, (0.3, 0.3), (0.25, 0.25), sides=8)
    H.frustum(f"forearm.{side}", "coat", elbow, elbow.lerp(wrist, 0.78), (0.26, 0.26), (0.23, 0.23), sides=8)
    H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.74), elbow.lerp(wrist, 1.16), (0.23, 0.23), (0.24, 0.24), sides=8)    # mão


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "under", (x, KNEE - 0.04, 0), (x, HIP + 0.04, 0), (0.26, 0.28), (0.3, 0.3), sides=6)
        H.frustum(f"shin.{side}", "under", (x, 0.3, 0), (x, KNEE + 0.02, 0), (0.22, 0.24), (0.26, 0.26), sides=6)
        H.frustum(f"shin.{side}", "boot", (x, 0.04, 0), (x, 0.4, 0), (0.24, 0.26), (0.2, 0.22), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.12, 0.0), (x, 0.1, 0.46), (0.25, 0.13), (0.22, 0.09), sides=6)
        H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.1), (x, 0.02, 0.5), (0.26, 0.04), (0.22, 0.04), sides=6)


def revolver():
    """Na mão direita (antebraço R), nivelado e apontado à frente: tambor gordo, cano grosso e claro."""
    x, y, z = WRIST["R"]
    H.frustum("forearm.R", "metal_dk", (x, y - 0.28, z + 0.02), (x, y - 0.02, z + 0.1), (0.1, 0.1), (0.11, 0.12), sides=4)     # cabo
    H.frustum("forearm.R", "metal_dk", (x, y + 0.04, z + 0.05), (x, y + 0.04, z + 0.36), (0.22, 0.23), (0.22, 0.22), sides=6)      # tambor
    H.frustum("forearm.R", "metal", (x, y + 0.08, z + 0.36), (x, y + 0.08, z + 0.66), (0.16, 0.16), (0.15, 0.15), sides=6)       # cano curto e grosso


def flask():
    """Na mão esquerda, erguido à frente: 1,5x o antigo, líquido laranja vivo (o acento no alto)."""
    x, y, z = WRIST["L"]
    y += 0.2
    z += 0.1
    H.frustum("forearm.L", "liquid", (x, y - 0.04, z), (x, y + 0.32, z), (0.24, 0.24), (0.31, 0.31), sides=8)
    H.frustum("forearm.L", "liquid", (x, y + 0.32, z), (x, y + 0.5, z), (0.31, 0.31), (0.13, 0.13), sides=8)
    H.frustum("forearm.L", "glass", (x, y + 0.5, z), (x, y + 0.6, z), (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "metal_dk", (x, y + 0.6, z), (x, y + 0.66, z), (0.12, 0.12), (0.1, 0.1), sides=6)


def make():
    head()
    torso()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
    revolver()
    flask()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


# só a direita atira (do pulso à boca do revólver); o frasco da esquerda não é arma
H.build("n005", "biped", PALETTE, make, joints(), hand="R:0,0.66,0.08")
