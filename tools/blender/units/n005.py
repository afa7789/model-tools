"""Warlock (n005): medido em artifacts/model-sheets/refs/n005/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n005.py -- <out.glb>

Feiticeiro de sobretudo carvão (cintura marcada, barra aberta) com lapelas e forro vinho e máscara de gás; pose do papel
fwd: revólver comprido de cano claro apontado à frente na mão direita, ESTENDIDO para fora do tronco; frasco de líquido
laranja erguido à frente na esquerda.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "coat": 0x45454F, "coat_lt": 0x8C8C99, "lapel": 0x8A2740, "lining": 0x641E32, "under": 0x2F2F37, "boot": 0x2B2B32,
    "sole": 0x222228, "mask": 0x4A4A55, "mask_lt": 0xA8A8B6, "lens": 0xFF3344, "filter": 0xB4B4C0, "metal": 0xA4A4B0,
    "metal_dk": 0x5A5A64, "glass": 0xD8E0DC, "liquid": 0xFF7A10, "glove": 0x585862,
    "coat_dk": 0x30303A, "metal_lt": 0xCDD1DA, "liquid_lt": 0xFFAE2E, "brass": 0xB9954F, "grip": 0x5A3A2A,
}

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.58, 0.17, 0.22
KNEE_Z = 0.05
WAIST, NECK, TOP = 1.42, 2.12, 2.72
SH_X, SH_Y = 0.5, 2.08
# pose do papel (idle_fwd / walk_fwd): braço direito estendido à frente e para fora com o revólver nivelado; esquerdo
# erguido com o frasco. A barra aberta do sobretudo equilibra o revólver atrás (o jogo centra a caixa no disco)
ELBOW = {"R": (-0.72, 1.66, 0.12), "L": (0.72, 1.62, 0.16)}
WRIST = {"R": (-0.7, 1.7, 0.6), "L": (0.6, 1.9, 0.56)}
GUN = 0.88                      # do pulso à boca do revólver
SKIRT_MID = 1.1


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    """Máscara de gás em planos: pescoço, crânio facetado, calota CLARA, pala da testa, focinho comprido em cunha com o
    filtro claro na ponta (lê dos dois lados), lentes hexagonais vermelhas viradas para fora."""
    H.frustum("head", "mask", (0, 2.04, 0.04), (0, 2.24, 0.08), (0.18, 0.18), (0.24, 0.24), sides=6)
    H.frustum("head", "mask", (0, 2.24, 0.08), (0, 2.48, 0.06), (0.24, 0.24), (0.24, 0.24), sides=6)
    H.frustum("head", "mask_lt", (0, 2.46, 0.06), (0, 2.63, 0.03), (0.25, 0.25), (0.19, 0.2), sides=6)      # calota clara
    H.frustum("head", "mask_lt", (0, 2.63, 0.03), (0, 2.72, 0.0), (0.19, 0.2), (0.09, 0.1), sides=6)
    H.frustum("head", "mask_lt", (0, 2.52, 0.16), (0, 2.48, 0.38), (0.24, 0.05), (0.19, 0.03), sides=4)     # pala da testa
    H.frustum("head", "mask", (0, 2.28, 0.2), (0, 2.14, 0.54), (0.17, 0.15), (0.12, 0.11), sides=6)        # focinho
    H.frustum("head", "filter", (0, 2.15, 0.5), (0, 2.07, 0.74), (0.13, 0.13), (0.17, 0.17), sides=8)      # filtro
    H.frustum("head", "metal_dk", (0, 2.07, 0.74), (0, 2.06, 0.77), (0.12, 0.12), (0.1, 0.1), sides=8)
    for s in (-1, 1):
        H.frustum("head", "lens", (s * 0.13, 2.39, 0.24), (s * 0.18, 2.4, 0.4), (0.14, 0.14), (0.13, 0.13), sides=6)


def torso():
    """Tronco que afina dos ombros caídos à cintura marcada; peito aberto com forro e lapelas vinho, gola alta atrás."""
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 1.98, 0.02), (0.34, 0.28), (0.5, 0.36), sides=8)
    H.frustum("spine", "coat_lt", (0, 1.98, 0.02), (0, 2.2, 0.03), (0.5, 0.36), (0.24, 0.22), sides=8)       # ombros claros em rampa
    H.frustum("spine", "lining", (0, 1.5, 0.24), (0, 2.08, 0.28), (0.14, 0.1), (0.18, 0.1), sides=4)
    for s in (-1, 1):
        H.frustum("spine", "lapel", (s * 0.15, 1.5, 0.33), (s * 0.33, 2.12, 0.36), (0.1, 0.05), (0.2, 0.08), sides=4)
    H.frustum("spine", "lapel", (0, 2.08, -0.12), (0, 2.36, -0.15), (0.36, 0.25), (0.4, 0.29), sides=8)      # gola alta, atrás do pescoço
    H.frustum("pelvis", "under", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.355, 0.29), (0.355, 0.29), sides=8)    # cinto
    H.frustum("pelvis", "brass", (0, WAIST - 0.1, 0.29), (0, WAIST + 0.06, 0.29), (0.1, 0.03), (0.1, 0.03), sides=4)


def skirt():
    """Saia do sobretudo: cintura fina, barra bem aberta (mais para trás), faixa escura na barra, abertura da frente
    com forro vinho, duas abas e a racha de trás um tom abaixo."""
    H.soft(H.frustum("pelvis", "coat", (0, 0.5, -0.06), (0, WAIST - 0.04, 0), (0.62, 0.52), (0.35, 0.29), sides=8), hem)
    H.soft(H.frustum("pelvis", "coat_dk", (0, 0.42, -0.07), (0, 0.6, -0.055), (0.66, 0.555), (0.6, 0.5), sides=8), hem)   # barra escura
    H.soft(H.frustum("pelvis", "lining", (0, 0.44, 0.47), (0, WAIST - 0.08, 0.27), (0.2, 0.04), (0.07, 0.04), sides=4), hem)
    for x, z, w in ((-0.3, 0.36, 0.1), (0.3, 0.36, 0.1), (0.0, -0.5, 0.09)):
        fold = H.frustum("pelvis", "coat_dk", (x * 1.4, 0.44, z * 1.12), (x * 0.7, WAIST - 0.14, z * 0.6), (w, 0.04), (w * 0.5, 0.03), sides=4)
        H.soft(fold, hem)
    H.frustum("pelvis", "under", (0, 0.86, 0), (0, 1.14, 0), (0.32, 0.26), (0.34, 0.28), sides=8)
    # frasco reserva pendurado atrás do quadril esquerdo: laranja também visto de trás
    H.frustum("pelvis", "liquid", (0.42, 1.02, -0.3), (0.42, 1.2, -0.3), (0.14, 0.14), (0.19, 0.19), sides=6)
    H.frustum("pelvis", "liquid", (0.42, 1.2, -0.3), (0.42, 1.32, -0.3), (0.19, 0.19), (0.07, 0.07), sides=6)
    H.frustum("pelvis", "glass", (0.42, 1.32, -0.3), (0.42, 1.4, -0.3), (0.07, 0.07), (0.06, 0.06), sides=6)


def arm(s, side):
    """Braço fino (um terço do tronco), igual dos dois lados: ombro pequeno em cunha colado ao tronco, braço que afina,
    cotovelo, antebraço, punho da manga, mão fechada."""
    shoulder, elbow, wrist = Vector((s * SH_X, SH_Y - 0.04, 0.02)), Vector(ELBOW[side]), Vector(WRIST[side])
    fwd = (wrist - elbow).normalized()
    H.frustum(f"arm.{side}", "coat_lt", (s * (SH_X - 0.14), SH_Y + 0.08, 0.02), (s * (SH_X + 0.06), SH_Y - 0.14, 0.02), (0.14, 0.2), (0.17, 0.2), sides=6)
    H.frustum(f"arm.{side}", "coat", shoulder, elbow, (0.17, 0.18), (0.14, 0.145), sides=6)
    H.frustum(f"forearm.{side}", "coat", elbow - fwd * 0.07, elbow.lerp(wrist, 0.3), (0.145, 0.15), (0.15, 0.15), sides=6)
    H.frustum(f"forearm.{side}", "coat", elbow.lerp(wrist, 0.25), elbow.lerp(wrist, 0.8), (0.145, 0.145), (0.12, 0.12), sides=6)
    H.frustum(f"forearm.{side}", "coat_dk", elbow.lerp(wrist, 0.68), elbow.lerp(wrist, 0.84), (0.135, 0.135), (0.135, 0.135), sides=6)
    H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.8), wrist + fwd * 0.12, (0.12, 0.125), (0.15, 0.16), sides=6)
    H.frustum(f"forearm.{side}", "glove", wrist + fwd * 0.1, wrist + fwd * 0.22, (0.15, 0.16), (0.11, 0.12), sides=6)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "under", (x, KNEE - 0.02, KNEE_Z), (x, HIP + 0.04, 0), (0.18, 0.2), (0.22, 0.23), sides=6)
    H.frustum(f"shin.{side}", "under", (x, KNEE - 0.09, KNEE_Z + 0.03), (x, KNEE + 0.09, KNEE_Z + 0.04), (0.19, 0.2), (0.17, 0.18), sides=6)
    H.frustum(f"shin.{side}", "under", (x, 0.36, 0), (x, KNEE, KNEE_Z), (0.15, 0.16), (0.18, 0.19), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.06, 0), (x, 0.46, 0), (0.19, 0.21), (0.16, 0.18), sides=6)
    H.frustum(f"shin.{side}", "metal_dk", (x, 0.42, 0), (x, 0.5, 0), (0.175, 0.195), (0.185, 0.2), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.14, 0.0), (x, 0.11, 0.46), (0.2, 0.13), (0.15, 0.07), sides=5)
    H.frustum(f"foot.{side}", "sole", (x, 0.03, -0.18), (x, 0.03, 0.5), (0.2, 0.045), (0.16, 0.045), sides=6)


def revolver():
    """Na mão direita, nivelado e apontado à frente, longe do tronco: cabo de madeira sob o punho, armação escura,
    tambor gordo facetado e cano COMPRIDO e grosso em aço claro (4 pixels de jogo) com massa de mira."""
    x, y, z = WRIST["R"]
    H.frustum("forearm.R", "grip", (x, y - 0.34, z - 0.04), (x, y - 0.02, z + 0.1), (0.09, 0.1), (0.1, 0.12), sides=4)
    H.frustum("forearm.R", "metal_dk", (x, y + 0.02, z + 0.02), (x, y + 0.05, z + 0.4), (0.12, 0.2), (0.11, 0.2), sides=4)
    H.frustum("forearm.R", "metal", (x, y + 0.06, z + 0.08), (x, y + 0.06, z + 0.36), (0.25, 0.25), (0.25, 0.25), sides=6)       # tambor
    H.frustum("forearm.R", "metal_lt", (x, y + 0.08, z + 0.36), (x, y + 0.08, z + GUN), (0.19, 0.19), (0.17, 0.17), sides=6)    # cano comprido
    H.frustum("forearm.R", "metal_dk", (x, y + 0.08, z + GUN - 0.03), (x, y + 0.08, z + GUN), (0.11, 0.11), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "metal_lt", (x, y + 0.24, z + GUN - 0.16), (x, y + 0.33, z + GUN - 0.04), (0.04, 0.05), (0.04, 0.03), sides=4)
    H.frustum("forearm.R", "metal_dk", (x, y + 0.2, z - 0.06), (x, y + 0.34, z - 0.14), (0.05, 0.06), (0.04, 0.03), sides=4)    # cão


def flask():
    """Na palma da mão esquerda, erguido à frente: líquido laranja vivo em dois tons (o acento no alto), gargalo e rolha."""
    x, y, z = WRIST["L"]
    y += 0.14
    z += 0.1
    H.frustum("forearm.L", "liquid", (x, y - 0.04, z), (x, y + 0.14, z), (0.22, 0.22), (0.35, 0.35), sides=8)
    H.frustum("forearm.L", "liquid", (x, y + 0.14, z), (x, y + 0.3, z), (0.35, 0.35), (0.33, 0.33), sides=8)
    H.frustum("forearm.L", "liquid_lt", (x, y + 0.3, z), (x, y + 0.46, z), (0.33, 0.33), (0.13, 0.13), sides=8)
    H.frustum("forearm.L", "glass", (x, y + 0.46, z), (x, y + 0.56, z), (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "metal_dk", (x, y + 0.56, z), (x, y + 0.62, z), (0.12, 0.12), (0.1, 0.1), sides=6)


def make():
    head()
    torso()
    skirt()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    revolver()
    flask()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0.02), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


# só a direita atira (do pulso à boca do revólver); o frasco da esquerda não é arma
H.build("n005", "biped", PALETTE, make, joints(), hand=f"R:0,{GUN},0.08")
