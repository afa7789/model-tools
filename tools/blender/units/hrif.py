"""Sniper (hrif): medido em artifacts/model-sheets/refs/hrif/sheet.jpg; pose do papel fwd (fuzil longo nivelado).

    blender -b --factory-startup -P tools/blender/units/hrif.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "coat": 0x565F4F, "coat_dk": 0x464E41, "pants": 0x4D5646, "boot": 0x34343B, "glove": 0x3A3A42, "sole": 0x2A2A31,
    "cape": 0x8A6440, "cape_lt": 0xB89868, "cape_dk": 0x5E4530, "sleeve": 0x6A4E36,       # capa de camuflagem marrom, topo claro
    "helmet": 0x5A5C66, "skin": 0xD1A084, "belt": 0x5A4030, "pack": 0x9A8460, "buckle": 0xC9A23C,
    "lantern": 0x4F8CFF, "lantern_fr": 0x3A3A42, "wood": 0x6A4028, "wood_lt": 0x8A5A34, "steel": 0xA2A8B2, "bipod": 0x5C6068,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.10, 0.52, 0.17, 0.23, 0.28
KNEE_Z = 0.06                   # joelho um pouco à frente: pose menos dura
WAIST, NECK, TOP = 1.42, 2.16, 2.70
SH_X, SH_Y = 0.50, 2.04
SH_Z = {"L": -0.06, "R": 0.08}  # ombro direito à frente: o atirador fica meio de lado para o alvo
# pose do papel (idle_fwd / walk_fwd): fuzil longo (2,8 m) NIVELADO nas duas mãos e EQUILIBRADO em volta do corpo: a
# coronha sai 0,4 m para trás da capa; o fuzil corre encostado no flanco esquerdo (não atravessa o tronco), a mão esquerda
# no punho da coronha e a direita cruza à frente do peito até a telha
BUTT, TIP = Vector((0.62, 1.56, -1.05)), Vector((0.12, 1.52, 1.75))
GRIP_T = {"L": 0.36, "R": 0.58}
ELBOW = {"L": (0.84, 1.55, -0.40), "R": (-0.30, 1.47, 0.44)}
WRIST = {side: tuple(BUTT.lerp(TIP, t)) for side, t in GRIP_T.items()}
SKIRT_MID = 1.05
UP = Vector((0, 1, 0))


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def at(t):
    return BUTT.lerp(TIP, t)


def head():
    """Capuz-capa por cima do capacete: planos claros (testa em pala, laterais, bico caído para a esquerda), topo claro."""
    H.frustum("head", "skin", (0, 2.12, 0.05), (0, 2.40, 0.05), (0.17, 0.19), (0.19, 0.2), sides=6)
    H.frustum("head", "coat_dk", (0, 2.06, 0.04), (0, 2.2, 0.06), (0.24, 0.25), (0.2, 0.23), sides=6)         # cachecol sobe ao queixo
    H.frustum("head", "helmet", (0, 2.36, 0.08), (0, 2.46, 0.04), (0.26, 0.28), (0.22, 0.22), sides=6)        # borda do capacete sob o capuz
    H.frustum("head", "cape", (0, 2.06, -0.08), (0, 2.46, -0.06), (0.4, 0.34), (0.33, 0.3), sides=7)
    H.frustum("head", "cape_lt", (0, 2.46, -0.06), (0.03, 2.62, -0.12), (0.33, 0.3), (0.22, 0.2), sides=7)
    H.frustum("head", "cape_lt", (0.03, 2.62, -0.12), (0.05, 2.70, -0.2), (0.22, 0.2), (0.08, 0.07), sides=7)
    H.frustum("head", "cape_lt", (0, 2.5, 0.12), (0, 2.42, 0.4), (0.27, 0.09), (0.15, 0.04), sides=4)          # pala do capuz sobre o rosto
    H.frustum("head", "cape", (0.12, 2.5, -0.26), (0.26, 2.3, -0.56), (0.2, 0.12), (0.06, 0.04), sides=4)      # bico do capuz, caído para a esquerda


def cape():
    """Capa larga, irregular e ASSIMÉTRICA (vista de cima é a maior superfície: marrom): cai comprida do ombro esquerdo,
    curta e rasgada no direito."""
    H.frustum("spine", "cape", (0.12, 1.56, -0.06), (0.1, 1.74, -0.05), (0.72, 0.5), (0.8, 0.56), sides=7)        # barra virada para dentro
    H.frustum("spine", "cape", (0.1, 1.74, -0.05), (0, 2.02, -0.02), (0.8, 0.56), (0.58, 0.42), sides=7)
    H.frustum("spine", "cape_lt", (0, 2.02, -0.02), (0, 2.28, -0.04), (0.58, 0.42), (0.36, 0.3), sides=7)             # ombros em rampa até o capuz (sem degrau)
    H.frustum("spine", "cape_dk", (0.26, 1.7, -0.42), (0.2, 0.92, -0.62), (0.5, 0.1), (0.26, 0.05), sides=4)    # aba rasgada nas costas, mais comprida à esquerda
    H.frustum("spine", "cape", (0.66, 1.7, -0.1), (0.9, 1.12, -0.2), (0.16, 0.36), (0.05, 0.14), sides=4)       # pano comprido do ombro esquerdo
    H.frustum("spine", "cape_dk", (0.6, 1.68, 0.26), (0.82, 1.3, 0.34), (0.14, 0.2), (0.04, 0.08), sides=4)     # tira da frente, lado esquerdo
    H.frustum("spine", "cape_dk", (-0.5, 1.7, -0.24), (-0.62, 1.42, -0.32), (0.14, 0.22), (0.04, 0.08), sides=4)  # dente curto do lado direito


def lantern():
    """Lanterna azul acesa no alto das costas (o acento), maior e quase no centro: os dois lados a veem; tampa pequena
    para a câmera de partida ver o vidro por cima."""
    x, z = -0.14, -0.58
    H.frustum("spine", "pack", (-0.1, 1.5, -0.42), (-0.1, 1.98, -0.5), (0.32, 0.14), (0.3, 0.15), sides=4)
    H.frustum("spine", "lantern_fr", (x, 1.98, z), (x, 2.05, z), (0.25, 0.25), (0.24, 0.24), sides=6)
    H.frustum("spine", "lantern", (x, 2.05, z), (x, 2.42, z), (0.25, 0.25), (0.2, 0.2), sides=6)
    H.frustum("spine", "buckle", (x, 2.42, z), (x, 2.5, z), (0.1, 0.1), (0.03, 0.03), sides=6)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 2.05, 0), (0.37, 0.31), (0.5, 0.36), sides=8)        # ombro > cintura
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.39, 0.33), (0.4, 0.33), sides=8)
    H.frustum("pelvis", "buckle", (0, WAIST - 0.1, 0.33), (0, WAIST + 0.06, 0.33), (0.1, 0.03), (0.1, 0.03), sides=4)
    for s in (-1, 1):       # cartucheiras no cinto
        H.frustum("pelvis", "pack", (s * 0.3, WAIST - 0.2, 0.26), (s * 0.3, WAIST + 0.04, 0.24), (0.11, 0.08), (0.12, 0.09), sides=4)
    skirt = H.frustum("pelvis", "coat", (0, 0.66, 0), (0, WAIST - 0.05, 0), (0.6, 0.42), (0.41, 0.34), sides=8)
    H.soft(skirt, hem)
    # dobras da saia do casaco: abertura da frente e duas pregas atrás, um tom abaixo, acompanhando as coxas
    for x, z, w in ((0.0, 0.4, 0.1), (-0.3, -0.34, 0.12), (0.3, -0.34, 0.12)):
        fold = H.frustum("pelvis", "coat_dk", (x * 1.25, 0.64, z * 1.08), (x * 0.8, WAIST - 0.12, z * 0.84), (w, 0.05), (w * 0.5, 0.04), sides=4)
        H.soft(fold, hem)
    H.frustum("pelvis", "pants", (0, 0.84, 0), (0, 1.12, 0), (0.38, 0.3), (0.42, 0.34), sides=8)


def leg(s, side):
    """Coxa e canela em cunhas de raios diferentes, joelho à vista (um pouco à frente), bota com biqueira e sola."""
    kx = s * KNEE_X
    H.frustum(f"thigh.{side}", "pants", (kx, KNEE - 0.02, KNEE_Z), (s * LEG_X, HIP + 0.04, 0), (0.2, 0.22), (0.24, 0.27), sides=6)
    H.frustum(f"shin.{side}", "pants", (kx, KNEE - 0.08, KNEE_Z + 0.02), (kx, KNEE + 0.1, KNEE_Z + 0.04), (0.21, 0.22), (0.17, 0.18), sides=6)   # joelho
    H.frustum(f"shin.{side}", "pants", (kx, 0.3, 0), (kx, KNEE, KNEE_Z), (0.16, 0.17), (0.2, 0.2), sides=6)
    H.frustum(f"shin.{side}", "boot", (kx, 0.08, -0.02), (kx, 0.4, 0), (0.2, 0.23), (0.17, 0.19), sides=6)      # cano da bota
    H.frustum(f"shin.{side}", "glove", (kx, 0.36, 0), (kx, 0.43, 0), (0.19, 0.21), (0.2, 0.22), sides=6)        # dobra do cano
    H.frustum(f"foot.{side}", "boot", (kx, 0.13, 0.02), (kx, 0.1, 0.44), (0.2, 0.12), (0.15, 0.06), sides=5)    # biqueira em cunha
    H.frustum(f"foot.{side}", "sole", (kx, 0.03, -0.18), (kx, 0.03, 0.47), (0.2, 0.035), (0.16, 0.035), sides=4)


def arm(s, side):
    """Braço fino de atirador (metade da largura do tronco ou menos): ombro, cotovelo marcado, antebraço que afina,
    mão em luva fechada em volta do fuzil com o polegar por cima."""
    axis = (TIP - BUTT).normalized()
    shoulder, elbow, wrist = Vector((s * SH_X, SH_Y, SH_Z[side])), Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(f"arm.{side}", "sleeve", shoulder, elbow, (0.19, 0.21), (0.15, 0.16), sides=6)
    H.frustum(f"forearm.{side}", "sleeve", elbow + (elbow - shoulder).normalized() * 0.05, elbow.lerp(wrist, 0.3), (0.17, 0.18), (0.16, 0.16), sides=6)   # cotovelo
    H.frustum(f"forearm.{side}", "sleeve", elbow.lerp(wrist, 0.25), elbow.lerp(wrist, 0.82), (0.15, 0.16), (0.12, 0.13), sides=6)
    H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.74), elbow.lerp(wrist, 0.9), (0.14, 0.15), (0.13, 0.14), sides=6)     # punho da luva
    H.frustum(f"forearm.{side}", "glove", wrist - axis * 0.13, wrist + axis * 0.13, (0.21, 0.2), (0.2, 0.19), sides=6)              # mão fechada no fuzil
    thumb = wrist + UP * 0.17
    H.frustum(f"forearm.{side}", "glove", thumb - axis * 0.1, thumb + axis * 0.12, (0.08, 0.05), (0.05, 0.04), sides=4)             # polegar


def rifle():
    """Fuzil de precisão nivelado, sem lâmina: coronha funda em cunha, punho fino, caixa do ferrolho, telha de madeira
    clara, cano de aço que AFINA até um freio de boca pequeno (cano em tubo uniforme com freio gordo lia como bazuca),
    bipé aberto pendurado sob o cano (aço médio)."""
    axis = (TIP - BUTT).normalized()
    H.frustum("forearm.L", "wood", BUTT - UP * 0.14, at(0.2), (0.13, 0.3), (0.12, 0.17), sides=4)       # coronha em cunha, soleira caída
    H.frustum("forearm.L", "glove", BUTT - UP * 0.14 - axis * 0.04, BUTT - UP * 0.14 + axis * 0.05, (0.14, 0.31), (0.14, 0.31), sides=4)   # soleira
    H.frustum("forearm.L", "wood", at(0.2), at(0.4), (0.12, 0.15), (0.14, 0.13), sides=6)               # punho
    H.frustum("forearm.L", "bipod", at(0.4), at(0.52), (0.16, 0.16), (0.16, 0.15), sides=6)             # caixa do ferrolho
    H.frustum("forearm.L", "wood_lt", at(0.52), at(0.7), (0.17, 0.15), (0.15, 0.13), sides=6)           # telha
    H.frustum("forearm.L", "steel", at(0.7), TIP - axis * 0.18, (0.15, 0.135), (0.13, 0.12), sides=6)   # cano que afina
    H.frustum("forearm.L", "glove", TIP - axis * 0.16, TIP, (0.16, 0.145), (0.15, 0.14), sides=6)         # freio de boca curto
    hinge = at(0.84) - UP * 0.1
    for s in (-1, 1):           # bipé aberto: duas pernas para baixo e para os lados, um pouco para trás
        H.frustum("forearm.L", "bipod", hinge, hinge + Vector((s * 0.26, -0.42, -0.14)), (0.07, 0.07), (0.05, 0.05), sides=4)


def scope():
    """Luneta grossa sobre a caixa do ferrolho e a telha: tubo escuro, sinos nas pontas, lente azul à frente (segundo ponto do
    acento, à vista dos dois lados), dois anéis."""
    axis = (TIP - BUTT).normalized()
    low, high = at(0.46) + UP * 0.3, at(0.74) + UP * 0.3      # à frente da capa: de cima e de perfil o tubo aparece sobre a telha
    H.frustum("forearm.L", "lantern_fr", low, high, (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "lantern_fr", low - axis * 0.02, low + axis * 0.14, (0.13, 0.13), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "lantern_fr", high - axis * 0.16, high, (0.1, 0.1), (0.15, 0.15), sides=6)
    H.frustum("forearm.L", "lantern", high, high + axis * 0.05, (0.13, 0.13), (0.11, 0.11), sides=6)
    for t in (0.5, 0.68):       # anéis da luneta
        H.frustum("forearm.L", "bipod", at(t) + UP * 0.12, at(t) + UP * 0.22, (0.06, 0.05), (0.06, 0.05), sides=4)


def make():
    head()
    torso()
    cape()
    lantern()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    rifle()
    scope()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, SH_Z[side]), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# o fuzil mudou de carregamento (era 50 graus para cima, linha antiga de data/hand_grip.tsv): do pulso esquerdo à boca
_W = Vector(WRIST["L"])
H.build("hrif", "biped", PALETTE, make, joints(), hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
