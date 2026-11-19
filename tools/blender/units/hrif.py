"""Sniper (hrif): medido em artifacts/model-sheets/refs/hrif/sheet.jpg; pose do papel fwd (fuzil longo nivelado).

    blender -b --factory-startup -P tools/blender/units/hrif.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "coat": 0x565F4F, "coat_dk": 0x464E41, "pants": 0x4D5646, "boot": 0x34343B, "glove": 0x3A3A42,
    "cape": 0x8A6440, "cape_lt": 0xB89868, "cape_dk": 0x5E4530, "sleeve": 0x6A4E36,       # capa de camuflagem marrom, topo claro
    "helmet": 0x5A5C66, "skin": 0xD1A084, "belt": 0x5A4030, "pack": 0x9A8460,
    "lantern": 0x4F8CFF, "lantern_fr": 0x3A3A42, "wood": 0x6A4028, "steel": 0xA2A8B2, "bipod": 0x5C6068,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.08, 0.50, 0.17, 0.23, 0.27
WAIST, NECK, TOP = 1.42, 2.16, 2.70
SH_X, SH_Y = 0.52, 2.04
# pose do papel (idle_fwd / walk_fwd): fuzil longo (2,8 m) NIVELADO nas duas mãos e EQUILIBRADO em volta do corpo: a
# coronha sai 0,4 m para trás da capa e as mãos empunham do meio para a frente (o jogo centra a caixa do modelo no disco)
BUTT, TIP = Vector((0.32, 1.56, -1.05)), Vector((0.0, 1.52, 1.75))
ELBOW = {"L": (0.68, 1.50, -0.30), "R": (-0.56, 1.48, 0.34)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.38) + Vector((0.04, 0.02, 0))), "R": tuple(BUTT.lerp(TIP, 0.66) + Vector((-0.06, 0.0, 0)))}
SKIRT_MID = 1.05


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    """Capuz-capa por cima do capacete: sem aba em disco, bico caído para trás, topo claro."""
    H.frustum("head", "skin", (0, 2.12, 0.05), (0, 2.40, 0.05), (0.17, 0.19), (0.19, 0.2), sides=6)
    H.frustum("head", "helmet", (0, 2.36, 0.08), (0, 2.46, 0.04), (0.25, 0.27), (0.22, 0.22), sides=6)        # borda do capacete sob o capuz
    H.frustum("head", "cape", (0, 2.06, -0.08), (0, 2.46, -0.06), (0.4, 0.34), (0.33, 0.3), sides=7)
    H.frustum("head", "cape_lt", (0, 2.46, -0.06), (0.03, 2.70, -0.16), (0.33, 0.3), (0.13, 0.12), sides=7)
    H.frustum("head", "cape_lt", (0.03, 2.56, -0.2), (0.08, 2.42, -0.5), (0.2, 0.12), (0.06, 0.04), sides=4)   # bico do capuz


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 2.05, 0), (0.42, 0.34), (0.5, 0.36), sides=8)
    # capa larga e irregular sobre os ombros (vista de cima é a maior superfície: marrom)
    H.frustum("spine", "cape", (0.04, 1.62, -0.06), (0, 2.02, -0.02), (0.84, 0.56), (0.6, 0.42), sides=7)
    H.frustum("spine", "cape_lt", (0, 2.02, -0.02), (0, 2.2, -0.04), (0.6, 0.42), (0.34, 0.3), sides=7)
    H.frustum("spine", "cape_dk", (0.2, 1.7, -0.42), (0.12, 1.0, -0.6), (0.5, 0.1), (0.3, 0.05), sides=4)     # aba rasgada nas costas
    H.frustum("spine", "cape_dk", (-0.5, 1.72, -0.2), (-0.72, 1.22, -0.3), (0.16, 0.3), (0.05, 0.14), sides=4)  # tira do lado direito
    H.frustum("spine", "cape_dk", (0.55, 1.7, 0.2), (0.8, 1.3, 0.28), (0.14, 0.24), (0.04, 0.1), sides=4)       # tira do lado esquerdo
    # lanterna azul acesa no alto das costas (acento), sobre a mochila
    H.frustum("spine", "pack", (-0.2, 1.5, -0.42), (-0.2, 1.95, -0.5), (0.3, 0.14), (0.28, 0.14), sides=4)
    H.frustum("spine", "lantern_fr", (-0.3, 2.0, -0.5), (-0.3, 2.06, -0.5), (0.2, 0.2), (0.19, 0.19), sides=4)
    H.frustum("spine", "lantern", (-0.3, 2.06, -0.5), (-0.3, 2.32, -0.5), (0.19, 0.19), (0.16, 0.16), sides=4)
    H.frustum("spine", "lantern_fr", (-0.3, 2.32, -0.5), (-0.3, 2.4, -0.5), (0.17, 0.17), (0.05, 0.05), sides=4)
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.44, 0.36), (0.44, 0.36), sides=8)
    skirt = H.frustum("pelvis", "coat", (0, 0.66, 0), (0, WAIST - 0.05, 0), (0.6, 0.42), (0.45, 0.36), sides=8)
    H.soft(skirt, hem)
    H.frustum("pelvis", "pants", (0, 0.84, 0), (0, 1.12, 0), (0.38, 0.3), (0.42, 0.34), sides=8)


def limbs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "pants", (s * KNEE_X, KNEE - 0.04, 0), (s * LEG_X, HIP + 0.04, 0), (0.25, 0.26), (0.22, 0.26), sides=6)
        H.frustum(f"shin.{side}", "pants", (s * KNEE_X, 0.3, 0), (s * KNEE_X, KNEE + 0.02, 0), (0.18, 0.18), (0.21, 0.2), sides=6)
        H.frustum(f"shin.{side}", "boot", (s * KNEE_X, 0.04, 0), (s * KNEE_X, 0.36, 0), (0.2, 0.22), (0.18, 0.2), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * KNEE_X, 0.1, 0.05), (s * KNEE_X, 0.08, 0.42), (0.2, 0.11), (0.17, 0.07), sides=4)
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum(f"arm.{side}", "sleeve", (s * (SH_X + 0.03), SH_Y, 0), elbow, (0.22, 0.25), (0.19, 0.2), sides=6)
        H.frustum(f"forearm.{side}", "sleeve", elbow, elbow.lerp(wrist, 0.78), (0.19, 0.2), (0.16, 0.17), sides=6)
        H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.74), elbow.lerp(wrist, 1.14), (0.17, 0.18), (0.16, 0.17), sides=6)


def rifle():
    """Fuzil de precisão nivelado: 1,6x o fuzil do Footman (sem a baioneta dele), sem lâmina. Cano e telha grossos
    (3 pixels de jogo na câmera de partida), aço um tom acima da pedra; bipé dobrado colado sob o cano, junto da
    telha, em aço médio (pendurado em ângulo e claro ele lia como baioneta)."""
    axis = (TIP - BUTT).normalized()
    grip, fore = BUTT.lerp(TIP, 0.3), BUTT.lerp(TIP, 0.72)
    H.frustum("forearm.L", "wood", BUTT + Vector((0, -0.1, 0)), grip, (0.15, 0.27), (0.14, 0.17), sides=4)    # coronha em cunha, soleira caída
    H.frustum("forearm.L", "wood", grip, fore, (0.19, 0.18), (0.18, 0.17), sides=6)              # telha
    H.frustum("forearm.L", "steel", fore, TIP - axis * 0.24, (0.17, 0.16), (0.16, 0.15), sides=6)   # cano
    H.frustum("forearm.L", "glove", TIP - axis * 0.24, TIP, (0.21, 0.2), (0.21, 0.2), sides=6)   # freio de boca
    hinge = BUTT.lerp(TIP, 0.9) + Vector((0, -0.17, 0))
    for s in (-1, 1):       # pernas do bipé dobradas para trás, paralelas ao cano: de cima alargam o cano
        side = Vector((s * 0.2, 0, 0))
        H.frustum("forearm.L", "bipod", hinge + side, hinge + side - axis * 0.34, (0.07, 0.07), (0.07, 0.07), sides=4)


def make():
    head()
    torso()
    limbs()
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


# o fuzil mudou de carregamento (era 50 graus para cima, linha antiga de data/hand_grip.tsv): do pulso esquerdo à boca
_W = Vector(WRIST["L"])
H.build("hrif", "biped", PALETTE, make, joints(), hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
