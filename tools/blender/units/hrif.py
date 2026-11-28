"""Sniper (hrif): medido em artifacts/model-sheets/refs/hrif/sheet.jpg; pose do papel fwd (fuzil longo nivelado).

    blender -b --factory-startup -P tools/blender/units/hrif.py -- <out.glb>

Atirador ALTO e FINO (tronco estreito, pernas compridas) de casaco verde comprido, capa curta marrom só nos ombros e
capuz claro em ponta; fuzil longo e fino nivelado na altura do peito, fora da capa.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "coat": 0x56634C, "coat_dk": 0x424C3B, "pants": 0x454D3F, "boot": 0x2F2F36, "glove": 0x3A3A42, "sole": 0x25252B,
    "cape": 0x8A6440, "cape_lt": 0xC9AA78, "cape_dk": 0x5E4530, "sleeve": 0x4C5743,       # capa curta marrom, capuz claro
    "helmet": 0x5A5C66, "skin": 0xD1A084, "belt": 0x5A4030, "pack": 0x9A8460, "buckle": 0xC9A23C,
    "lantern": 0x4F8CFF, "lantern_fr": 0x3A3A42, "wood": 0x6A4028, "wood_lt": 0x8A5A34, "steel": 0x8C929C, "bipod": 0x5C6068,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.30, 0.68, 0.17, 0.17, 0.2      # pernas compridas (quadril a 47% da altura)
KNEE_Z = 0.05
WAIST, NECK, TOP = 1.58, 2.18, 2.72
SH_X, SH_Y = 0.36, 2.02                                              # tronco estreito
SH_Z = {"L": -0.04, "R": 0.06}
# pose do papel (idle_fwd / walk_fwd): fuzil longo (2,6 m) NIVELADO na altura do peito, abaixo da barra da capa curta:
# o comprimento todo lê de perfil. Coronha debaixo do braço esquerdo, tão para trás quanto o cano vai para a frente
# permite (o jogo centra a caixa no disco); mão esquerda no punho, direita na telha, antebraços apontando para a frente
BUTT, TIP = Vector((0.5, 1.72, -0.8)), Vector((0.1, 1.72, 1.74))
GRIP_T = {"L": 0.3, "R": 0.56}
ELBOW = {"L": (0.62, 1.6, -0.5), "R": (-0.3, 1.56, 0.36)}
WRIST = {side: tuple(BUTT.lerp(TIP, t)) for side, t in GRIP_T.items()}
SKIRT_MID = 1.2
UP = Vector((0, 1, 0))


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def at(t):
    return BUTT.lerp(TIP, t)


def head():
    """Capuz CLARO em ponta (a ponta cai para trás), pala sobre o rosto, cachecol escuro; a base do capuz é a gola da capa."""
    H.frustum("head", "skin", (0, 2.14, 0.04), (0, 2.42, 0.04), (0.14, 0.16), (0.16, 0.17), sides=6)
    H.frustum("head", "coat_dk", (0, 2.1, 0.03), (0, 2.24, 0.06), (0.2, 0.21), (0.17, 0.2), sides=6)           # cachecol
    H.frustum("head", "cape", (0, 2.12, -0.06), (0, 2.46, -0.05), (0.33, 0.31), (0.29, 0.28), sides=7)
    H.frustum("head", "cape_lt", (0, 2.46, -0.05), (0, 2.62, -0.12), (0.29, 0.28), (0.17, 0.18), sides=7)
    H.frustum("head", "cape_lt", (0, 2.62, -0.12), (0, 2.72, -0.26), (0.15, 0.16), (0.03, 0.03), sides=7)       # ponta
    H.frustum("head", "cape_lt", (0, 2.5, 0.1), (0, 2.42, 0.34), (0.22, 0.08), (0.12, 0.03), sides=4)           # pala


def cape():
    """Capa CURTA só nos ombros (não engole o corpo): rampa dos ombros até o capuz, barra rasgada e assimétrica (um
    dente comprido atrás à esquerda, dois curtos)."""
    H.frustum("spine", "cape", (0.03, 1.86, -0.05), (0, 2.1, -0.02), (0.64, 0.46), (0.36, 0.3), sides=7)       # manto largo nos ombros
    H.frustum("spine", "cape", (0, 2.0, -0.26), (0, 1.3, -0.5), (0.5, 0.1), (0.64, 0.09), sides=4)              # pano de camuflagem caindo pelas costas
    for i, (x, tone, low) in enumerate(((-0.52, "cape_dk", 0.98), (-0.26, "cape_lt", 1.1), (0.0, "cape_dk", 0.9), (0.26, "cape_lt", 1.08), (0.52, "cape_dk", 1.0))):
        H.frustum("spine", tone, (x, 1.42, -0.5), (x * 1.1, low, -0.58 - 0.02 * (i % 2)), (0.15, 0.07), (0.05, 0.03), sides=4)   # barra em tiras rasgadas
    for x, y in ((-0.34, 1.84), (0.3, 1.66), (-0.1, 1.52)):
        H.frustum("spine", "cape_lt", (x, y, -0.36 - (2.0 - y) * 0.34), (x + 0.04, y - 0.16, -0.4 - (2.0 - y) * 0.34), (0.14, 0.05), (0.1, 0.04), sides=4)   # remendos claros
    H.frustum("spine", "cape_lt", (0, 2.1, -0.02), (0, 2.2, -0.04), (0.34, 0.28), (0.24, 0.22), sides=7)
    H.frustum("spine", "cape_dk", (0.2, 1.94, -0.3), (0.26, 1.5, -0.38), (0.3, 0.06), (0.12, 0.03), sides=4)     # dente comprido atrás
    H.frustum("spine", "cape_dk", (-0.36, 1.94, -0.12), (-0.46, 1.72, -0.16), (0.08, 0.2), (0.03, 0.08), sides=4)
    H.frustum("spine", "cape_dk", (0.38, 1.94, 0.14), (0.5, 1.74, 0.18), (0.08, 0.16), (0.03, 0.06), sides=4)


def lantern():
    """Lanterna azul acesa (o acento, no ALTO: atrás do ombro), sobre uma mochila pequena."""
    x, z = -0.16, -0.42
    H.frustum("spine", "pack", (-0.12, 1.62, -0.28), (-0.12, 1.92, -0.32), (0.2, 0.09), (0.18, 0.1), sides=4)
    H.frustum("spine", "lantern_fr", (x, 1.96, z), (x, 2.02, z), (0.2, 0.2), (0.2, 0.2), sides=6)
    H.frustum("spine", "lantern", (x, 2.02, z), (x, 2.36, z), (0.21, 0.21), (0.17, 0.17), sides=6)
    H.frustum("spine", "buckle", (x, 2.36, z), (x, 2.43, z), (0.09, 0.09), (0.03, 0.03), sides=6)


def torso():
    """Casaco verde comprido: peito estreito que afina até a cintura, cinto, saia que abre até o joelho com dobras."""
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 2.02, 0), (0.27, 0.22), (0.39, 0.27), sides=8)
    H.frustum("spine", "coat", (0, 2.02, 0), (0, 2.14, 0), (0.39, 0.27), (0.2, 0.18), sides=8)                  # ombros em rampa
    H.frustum("pelvis", "belt", (0, WAIST - 0.09, 0), (0, WAIST + 0.05, 0), (0.29, 0.24), (0.29, 0.235), sides=8)
    H.frustum("pelvis", "buckle", (0, WAIST - 0.09, 0.24), (0, WAIST + 0.05, 0.235), (0.08, 0.025), (0.08, 0.025), sides=4)
    H.frustum("pelvis", "pack", (-0.24, WAIST - 0.26, 0.18), (-0.24, WAIST - 0.04, 0.17), (0.09, 0.07), (0.1, 0.08), sides=4)   # cartucheira
    skirt = H.frustum("pelvis", "coat", (0, 0.8, 0), (0, WAIST - 0.05, 0), (0.44, 0.36), (0.29, 0.24), sides=8)
    H.soft(skirt, hem)
    for x, z, w in ((0.0, 0.34, 0.07), (-0.24, -0.28, 0.09), (0.24, -0.28, 0.09)):      # abertura da frente e pregas de trás
        fold = H.frustum("pelvis", "coat_dk", (x * 1.25, 0.78, z * 1.08), (x * 0.8, WAIST - 0.12, z * 0.7), (w, 0.04), (w * 0.5, 0.03), sides=4)
        H.soft(fold, hem)
    H.frustum("pelvis", "pants", (0, 1.0, 0), (0, 1.32, 0), (0.28, 0.22), (0.3, 0.24), sides=8)


def leg(s, side):
    """Perna comprida e fina: coxa, joelho marcado um pouco à frente, canela que afina, bota escura com biqueira e sola."""
    kx = s * KNEE_X
    H.frustum(f"thigh.{side}", "pants", (kx, KNEE - 0.02, KNEE_Z), (s * LEG_X, HIP + 0.04, 0), (0.15, 0.16), (0.18, 0.2), sides=6)
    H.frustum(f"shin.{side}", "pants", (kx, KNEE - 0.09, KNEE_Z + 0.02), (kx, KNEE + 0.09, KNEE_Z + 0.03), (0.16, 0.17), (0.14, 0.15), sides=6)   # joelho
    H.frustum(f"shin.{side}", "pants", (kx, 0.4, 0), (kx, KNEE, KNEE_Z), (0.12, 0.13), (0.15, 0.15), sides=6)
    H.frustum(f"shin.{side}", "boot", (kx, 0.08, -0.02), (kx, 0.5, 0), (0.15, 0.18), (0.135, 0.15), sides=6)      # cano alto da bota
    H.frustum(f"shin.{side}", "glove", (kx, 0.46, 0), (kx, 0.53, 0), (0.15, 0.165), (0.16, 0.175), sides=6)       # dobra do cano
    H.frustum(f"foot.{side}", "boot", (kx, 0.13, 0.02), (kx, 0.1, 0.4), (0.16, 0.11), (0.12, 0.06), sides=5)      # biqueira
    H.frustum(f"foot.{side}", "sole", (kx, 0.03, -0.16), (kx, 0.03, 0.43), (0.16, 0.035), (0.13, 0.035), sides=4)


def arm(s, side):
    """Braço FINO de atirador (um terço da largura do tronco): manga verde, cotovelo, antebraço que afina e aponta para
    a frente, luva fechada em volta do fuzil com o polegar por cima."""
    axis = (TIP - BUTT).normalized()
    shoulder, elbow, wrist = Vector((s * SH_X, SH_Y, SH_Z[side])), Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(f"arm.{side}", "sleeve", shoulder, elbow, (0.135, 0.145), (0.11, 0.115), sides=6)
    H.frustum(f"forearm.{side}", "sleeve", elbow + (elbow - shoulder).normalized() * 0.04, elbow.lerp(wrist, 0.3), (0.12, 0.125), (0.115, 0.115), sides=6)
    H.frustum(f"forearm.{side}", "sleeve", elbow.lerp(wrist, 0.25), elbow.lerp(wrist, 0.84), (0.11, 0.115), (0.09, 0.095), sides=6)
    H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.78), elbow.lerp(wrist, 0.92), (0.1, 0.105), (0.1, 0.1), sides=6)
    H.frustum(f"forearm.{side}", "glove", wrist - axis * 0.1, wrist + axis * 0.1, (0.17, 0.165), (0.165, 0.16), sides=6)       # mão fechada no fuzil
    thumb = wrist + UP * 0.14
    H.frustum(f"forearm.{side}", "glove", thumb - axis * 0.08, thumb + axis * 0.1, (0.07, 0.04), (0.05, 0.03), sides=4)


def rifle():
    """Fuzil de precisão longo e fino (mas com 3 pixels de jogo no cano): coronha em cunha com soleira, punho, caixa do
    ferrolho escura, telha clara, cano de aço claro comprido que afina, freio de boca curto, bipé aberto pendurado."""
    axis = (TIP - BUTT).normalized()
    H.frustum("forearm.L", "wood", BUTT - UP * 0.1, at(0.16), (0.1, 0.25), (0.1, 0.14), sides=4)
    H.frustum("forearm.L", "glove", BUTT - UP * 0.1 - axis * 0.04, BUTT - UP * 0.1 + axis * 0.04, (0.11, 0.26), (0.11, 0.26), sides=4)   # soleira
    H.frustum("forearm.L", "wood", at(0.16), at(0.32), (0.1, 0.13), (0.12, 0.12), sides=6)              # punho
    H.frustum("forearm.L", "bipod", at(0.32), at(0.44), (0.14, 0.14), (0.14, 0.13), sides=6)            # caixa do ferrolho
    H.frustum("forearm.L", "wood_lt", at(0.44), at(0.7), (0.145, 0.13), (0.125, 0.115), sides=6)        # telha
    H.frustum("forearm.L", "steel", at(0.7), TIP - axis * 0.14, (0.11, 0.105), (0.1, 0.095), sides=6)   # cano comprido
    H.frustum("forearm.L", "glove", TIP - axis * 0.15, TIP, (0.155, 0.14), (0.145, 0.135), sides=6)     # freio de boca
    hinge = at(0.84) - UP * 0.09
    for s in (-1, 1):
        H.frustum("forearm.L", "bipod", hinge, hinge + Vector((s * 0.24, -0.4, -0.12)), (0.06, 0.06), (0.045, 0.045), sides=4)


def scope():
    """Luneta sobre a caixa e a telha, à frente da capa: tubo escuro, sinos, lente azul à frente."""
    axis = (TIP - BUTT).normalized()
    low, high = at(0.38) + UP * 0.26, at(0.62) + UP * 0.26
    H.frustum("forearm.L", "lantern_fr", low, high, (0.09, 0.09), (0.09, 0.09), sides=6)
    H.frustum("forearm.L", "lantern_fr", low - axis * 0.02, low + axis * 0.12, (0.12, 0.12), (0.09, 0.09), sides=6)
    H.frustum("forearm.L", "lantern_fr", high - axis * 0.14, high, (0.09, 0.09), (0.135, 0.135), sides=6)
    H.frustum("forearm.L", "lantern", high, high + axis * 0.05, (0.12, 0.12), (0.1, 0.1), sides=6)
    for t in (0.42, 0.58):
        H.frustum("forearm.L", "bipod", at(t) + UP * 0.1, at(t) + UP * 0.19, (0.05, 0.05), (0.05, 0.05), sides=4)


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


def _snipe(f, first, last, hit):
    """Tiro apoiado no ombro: as duas maos permanecem no fuzil nivelado com a coronha firme no ombro; o tronco
    inclina para mirar e o disparo empurra tronco, raiz e fuzil retos para tras com leve subida de boca."""
    hit = hit or first + 6
    t = f - hit
    tracks = {
        "root": [(-6, (0, 0, 0, 0, 0, 0)), (-2, (0, 0, 0, 0, 0, 0.06)), (-1, (0, 0, 0, 0, 0, 0.06)),
                 (0, (0, 0, 0, 0, 0, -0.22)), (2, (0, 0, 0, 0, 0, -0.16)), (6, (0, 0, 0, 0, 0, 0.02)), (12, (0, 0, 0, 0, 0, 0))],
        "spine": [(-6, (0, 0, 0)), (-2, (6, 4, 0)), (-1, (6, 4, 0)),
                  (0, (-12, 6, 0)), (2, (-8, 5, 0)), (6, (4, 3, 0)), (12, (0, 0, 0))],
        "head": [(-6, (0, 0, 0)), (-2, (-4, -4, 0)), (-1, (-4, -4, 0)),
                 (0, (8, -6, 0)), (2, (5, -4, 0)), (6, (-2, -2, 0)), (12, (0, 0, 0))],
        "arm.L": [(-6, (0, 0, 0)), (-2, (2, 0, 0)), (-1, (2, 0, 0)),
                  (0, (-7, 0, 2)), (2, (-4, 0, 1)), (6, (1, 0, 0)), (12, (0, 0, 0))],
        "forearm.L": [(-6, (0, 0, 0)), (0, (-2, 0, 0)), (6, (0, 0, 0))],
        "arm.R": [(-6, (0, 0, 0)), (-2, (2, 0, 0)), (-1, (2, 0, 0)),
                  (0, (-6, 0, -2)), (2, (-4, 0, -1)), (6, (1, 0, 0)), (12, (0, 0, 0))],
        "forearm.R": [(-6, (0, 0, 0)), (0, (-2, 0, 0)), (6, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def animate(arm):
    K.overlay(arm, {"attack": (_snipe, ("root", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


# o fuzil mudou de carregamento (era 50 graus para cima, linha antiga de data/hand_grip.tsv): do pulso esquerdo à boca
_W = Vector(WRIST["L"])
H.build("hrif", "biped", PALETTE, make, joints(), hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}",
        keyed=animate)
