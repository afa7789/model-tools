"""Light Tank (h06T): tanque leve de quatro rodas, refeito para a câmera de partida (docs/MODEL-IMPROVE-METHOD.md).

    blender -b --factory-startup -P tools/blender/units/h06T.py -- <out.glb>

Baixo e mostarda: casco em cunha sem cúpula, canhão de convés nivelado passando do para-choque em V, uma chaminé
central atrás (a altura da caixa continua a da versão antiga). Só este carro da família é amarelo no corpo.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "mustard": 0xC9A019, "deck": 0xE6C23A, "olive": 0x6B5A1E, "under": 0x3E372C, "tyre": 0x4A4540,
    "hub": 0x8C6F1C, "steel": 0x9A968E, "gun": 0x3A3E46, "muzzle": 0x5A5F6A, "lamp": 0xFF6A14, "soot": 0x38322E,
}

WHEEL_X0, WHEEL_X1 = 0.58, 0.92     # face interna / externa do pneu (lado esquerdo)
# (osso esquerdo, osso direito, z do eixo, raio do pneu)
AXLES = (("wheel1", "wheel2", 0.38, 0.36), ("wheel3", "wheel4", -0.4, 0.4))
TURRET_RING = ((0, 1.1, 0.1), (0, 1.1, 0.6))
GUN_Y = 1.3


def wheel(bone, s, z, r):
    a, b = s * WHEEL_X0, s * WHEEL_X1
    H.frustum(bone, "tyre", (a, r, z), (b, r, z), (r, r), (r, r), sides=10)
    H.frustum(bone, "hub", (b, r, z), (b + s * 0.05, r, z), (r * 0.62, r * 0.62), (r * 0.5, r * 0.5), sides=8)
    H.frustum(bone, "olive", (b + s * 0.04, r, z), (b + s * 0.1, r, z), (r * 0.26, r * 0.26), (r * 0.2, r * 0.2), sides=6)
    H.wheel_marks(bone, "olive", "mustard", (b + s * 0.06, r, z), r, s)         # raios e garras: o giro se ve


def hull():
    H.box("hull", "under", (0, 0.42, -0.02), (0.96, 0.2, 1.3))                                         # chassi
    H.frustum("hull", "mustard", (0, 0.5, -0.04), (0, 0.98, -0.04), (0.6, 0.74), (0.52, 0.62), sides=4)  # casco em cunha
    H.frustum("hull", "deck", (0, 0.96, -0.06), (0, 1.1, -0.08), (0.52, 0.62), (0.4, 0.46), sides=4)     # convés claro
    H.frustum("hull", "mustard", (0, 0.74, 0.6), (0, 0.6, 1.0), (0.5, 0.25), (0.3, 0.1), sides=4)        # proa
    for s in (-1, 1):       # para-lamas em cunha sobre as rodas
        H.frustum("hull", "olive", (s * 0.74, 0.86, -0.7), (s * 0.74, 0.8, 0.66), (0.2, 0.05), (0.2, 0.05), sides=4)
    for _, _, z, r in AXLES:
        H.frustum("hull", "under", (-0.6, r, z), (0.6, r, z), (0.06, 0.06), (0.06, 0.06), sides=6)   # eixo


def bumper():
    """Para-choque estreito em V (na planta), aço claro: no lugar da lâmina larga."""
    for s in (-1, 1):
        H.frustum("hull", "steel", (s * 0.52, 0.42, 0.78), (0, 0.4, 1.22), (0.09, 0.15), (0.07, 0.13), sides=4)
    H.frustum("hull", "steel", (0, 0.4, 1.14), (0, 0.36, 1.3), (0.1, 0.14), (0.03, 0.08), sides=4)


def engine():
    """Motor aparente atrás, com a lanterna laranja em cima e uma chaminé só, no meio."""
    H.frustum("hull", "olive", (0, 1.06, -0.46), (0, 1.3, -0.46), (0.34, 0.24), (0.26, 0.18), sides=6)
    H.frustum("hull", "lamp", (0, 1.3, -0.44), (0, 1.38, -0.44), (0.16, 0.12), (0.12, 0.09), sides=6)
    H.chain("hull", "soot", [(0, 1.0, -0.66), (0, 1.4, -0.74), (0, 1.74, -0.8)],
            [(0.1, 0.1), (0.11, 0.11), (0.14, 0.14)], sides=6)


def deck_gun():
    """Sem cúpula: berço baixo em cunha e o cano nivelado, escuro sobre o mostarda, passando do para-choque."""
    H.frustum("head", "olive", (0, 1.08, 0.12), (0, 1.26, 0.1), (0.3, 0.3), (0.2, 0.22), sides=6)
    H.frustum("head", "gun", (0, GUN_Y, -0.16), (0, GUN_Y, 0.3), (0.17, 0.17), (0.15, 0.15), sides=6)      # culatra
    H.frustum("head", "gun", (0, GUN_Y, 0.3), (0, GUN_Y, 1.2), (0.13, 0.13), (0.12, 0.12), sides=6)        # cano
    H.frustum("head", "muzzle", (0, GUN_Y, 1.16), (0, GUN_Y, 1.38), (0.17, 0.17), (0.16, 0.16), sides=6)   # freio de boca


def make():
    hull()
    bumper()
    engine()
    deck_gun()
    for bl, br, z, r in AXLES:
        wheel(bl, 1, z, r)
        wheel(br, -1, z, r)


def joints():
    out = {"head": TURRET_RING}
    for (bl, br, z, r) in AXLES:
        out[bl] = ((WHEEL_X0, r, z), (WHEEL_X1, r, z))
        out[br] = ((-WHEEL_X0, r, z), (-WHEEL_X1, r, z))
    return out


H.build("h06T", "vehicle", PALETTE, make, joints())
