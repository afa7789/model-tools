"""Elf Hooded Ranger Builder (builder_elf): medido em artifacts/model-sheets/refs/builder_elf/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/builder_elf.py -- <out.glb>

Agrimensor esguio: casaco longo acinturado, oculos de latao na testa, cajado de agrimensor com tripe na mao esquerda,
prancheta na direita, tubo de plantas nas costas. Golpeia com a ponta de baixo do cajado (o tripe).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    # cor de topo: casaco azul-petroleo da raca (puxado para o verde, fora do azul de time), marrom so nas correias
    "coat": 0x49A898, "coat_dk": 0x23625F, "teal": 0x7A5226, "sash": 0xE2D3AC, "skin": 0xE4BC94,
    "boot": 0x7A5626, "boot_dk": 0x5E4318, "wood": 0xB08A44, "brass": 0xD0A630, "paper": 0xE2D3AC,
    "book": 0x6A4A28, "lens": 0xD8FFF4, "eye": 0xBFF5E8, "strap": 0x5A3E1C, "lamp": 0xFF9A1E, "thigh": 0x2C6A68, "ear": 0xF6E2C4,
}

HIP, KNEE, ANKLE, LEG_X = 1.12, 0.62, 0.14, 0.16
WAIST, NECK, TOP = 1.66, 2.26, 2.72
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.36, 2.14, 0.50, 1.62, 1.25
STAFF_X, STAFF_Z = 0.72, 0.32


def hem(p):
    if p[1] > 1.2:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def head():
    H.frustum("head", "skin", (0, 2.3, 0.02), (0, 2.66, 0.02), (0.1, 0.13), (0.17, 0.19), sides=6)
    H.frustum("head", "skin", (0, 2.4, 0.02), (0, 2.5, 0.2), (0.07, 0.04), (0.03, 0.03), sides=4)     # nariz
    H.frustum("head", "brass", (0, 2.52, 0.01), (0, 2.66, 0.01), (0.2, 0.215), (0.21, 0.225), sides=8)   # aro de latão dos óculos, em volta da testa
    H.frustum("head", "skin", (0, 2.66, 0.02), (0, 2.72, 0.02), (0.17, 0.19), (0.09, 0.1), sides=6)       # topo facetado
    for s in (-1, 1):
        H.frustum("head", "ear", (s * 0.14, 2.5, 0.02), (s * 0.62, 2.64, -0.5), (0.1, 0.15), (0.04, 0.06), sides=4)  # orelha longa, para tras
        H.frustum("head", "brass", (s * 0.11, 2.59, 0.04), (s * 0.11, 2.6, 0.28), (0.115, 0.115), (0.125, 0.125), sides=6)
        H.frustum("head", "lens", (s * 0.11, 2.6, 0.28), (s * 0.11, 2.6, 0.3), (0.105, 0.105), (0.105, 0.105), sides=6)
        H.box("head", "eye", (s * 0.075, 2.5, 0.17), (0.07, 0.03, 0.03))
    H.frustum("head", "coat", (0, 2.2, 0), (0, 2.34, 0), (0.2, 0.18), (0.27, 0.22), sides=8)           # gola alta
    H.frustum("head", "coat", (0, 2.34, -0.02), (0, 2.44, -0.1), (0.27, 0.1), (0.22, 0.08), sides=4)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, SH_Y + 0.02, 0), (0.25, 0.2), (0.36, 0.24), sides=8)
    H.frustum("spine", "coat", (0, SH_Y - 0.06, 0), (0, NECK + 0.04, 0), (0.36, 0.24), (0.15, 0.14), sides=8)
    H.frustum("spine", "sash", (0, 1.72, 0.2), (0, 2.12, 0.22), (0.19, 0.05), (0.25, 0.05), sides=4)       # peitilho creme
    H.frustum("spine", "teal", (0, 2.1, 0.22), (0, 2.26, 0.2), (0.07, 0.03), (0.05, 0.03), sides=4)
    for s in (-1, 1):
        H.frustum("spine", "teal", (s * 0.11, 1.64, 0.23), (s * 0.16, 2.26, 0.24), (0.04, 0.03), (0.045, 0.03), sides=4)   # correias
    H.frustum("pelvis", "sash", (0, WAIST - 0.12, 0), (0, WAIST + 0.1, 0), (0.3, 0.25), (0.28, 0.23), sides=8)
    H.frustum("pelvis", "brass", (0, WAIST - 0.08, 0.24), (0, WAIST + 0.06, 0.24), (0.07, 0.03), (0.07, 0.03), sides=4)   # fivela
    skirt = H.frustum("pelvis", "coat", (0, 0.68, 0), (0, WAIST - 0.1, 0), (0.46, 0.36), (0.3, 0.24), sides=8)
    H.soft(skirt, hem)
    H.soft(H.frustum("pelvis", "teal", (0, 0.68, 0.0), (0, 0.8, 0.0), (0.47, 0.37), (0.45, 0.35), sides=8), hem)
    H.soft(H.frustum("pelvis", "coat_dk", (0, 0.7, 0.33), (0, 1.5, 0.22), (0.1, 0.05), (0.05, 0.04), sides=4), hem)   # abertura do casaco
    H.frustum("pelvis", "teal", (0, 0.9, 0), (0, 1.2, 0), (0.26, 0.2), (0.28, 0.21), sides=8)


def leg(s, side):
    kx = s * LEG_X
    P.limb(f"thigh.{side}", "thigh", (kx, HIP + 0.04, 0), (kx, KNEE, 0.02), (0.14, 0.15), (0.11, 0.12))
    P.limb(f"shin.{side}", "boot", (kx, KNEE + 0.06, 0.02), (kx, ANKLE, 0), (0.15, 0.16), (0.115, 0.125), at=0.3)   # cano alto
    P.cap(f"shin.{side}", "boot_dk", (kx, KNEE + 0.02, 0.05), 0.12)
    H.frustum(f"shin.{side}", "boot_dk", (kx, 0.32, 0.005), (kx, 0.4, 0.008), (0.14, 0.15), (0.145, 0.155), sides=6)    # fivela do cano
    P.boot(f"foot.{side}", "boot", "boot_dk", kx, ANKLE, w=0.14, length=0.42)


def arm(s, side):
    """Braco fino de agrimensor: o esquerdo dobra a frente ate o cajado (punho fechado nele), o direito pende com a
    prancheta."""
    elbow = (s * EL_X, EL_Y, 0.04)
    wrist = (STAFF_X - 0.02, WR_Y + 0.1, STAFF_Z - 0.1) if s > 0 else (s * EL_X, WR_Y + 0.06, 0.1)
    P.limb(f"arm.{side}", "coat", (s * (SH_X + 0.02), SH_Y + 0.02, 0), elbow, (0.125, 0.135), (0.1, 0.105))
    cuff = tuple(elbow[i] + (wrist[i] - elbow[i]) * 0.55 for i in range(3))
    P.limb(f"forearm.{side}", "coat", elbow, cuff, (0.105, 0.11), (0.095, 0.1))
    H.frustum(f"forearm.{side}", "teal", cuff, wrist, (0.11, 0.115), (0.1, 0.105), sides=6)                # punho de couro
    if s > 0:
        P.fist(f"forearm.{side}", "skin", (STAFF_X, WR_Y + 0.02, STAFF_Z), (0, 1, 0), 0.105, knuckles=(0, 0, 1))
    else:
        P.mitten(f"forearm.{side}", "skin", wrist, (wrist[0], WR_Y - 0.2, wrist[2] + 0.03), 0.095, thumb=(0, 0, 1))


def staff():
    x, z = STAFF_X, STAFF_Z
    H.chain("forearm.L", "wood", [(x, 0.5, z), (x, 1.5, z), (x, 2.4, z)], [(0.08, 0.08), (0.085, 0.085), (0.08, 0.08)], sides=6)
    H.frustum("forearm.L", "brass", (x, 0.9, z), (x, 1.0, z), (0.11, 0.11), (0.11, 0.11), sides=6)
    H.frustum("forearm.L", "brass", (x, 2.36, z), (x, 2.5, z), (0.1, 0.1), (0.13, 0.12), sides=6)
    H.frustum("forearm.L", "brass", (x, 2.5, z - 0.02), (x, 2.7, z - 0.02), (0.13, 0.08), (0.12, 0.08), sides=4)
    H.frustum("forearm.L", "brass", (x, 2.58, z - 0.12), (x, 2.58, z + 0.4), (0.09, 0.09), (0.11, 0.11), sides=6)    # luneta
    H.frustum("forearm.L", "lamp", (x, 2.58, z + 0.4), (x, 2.58, z + 0.45), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "lamp", (x, 2.4, z), (x, 2.5, z), (0.14, 0.14), (0.14, 0.14), sides=6)                # anel ambar
    H.frustum("forearm.L", "brass", (x, 0.5, z), (x, 0.62, z), (0.11, 0.11), (0.1, 0.1), sides=6)                # cubo do tripe
    for dx, dz in ((0, 0.26), (0.24, -0.18), (-0.22, -0.18)):       # tripé compacto fora da saia
        H.frustum("forearm.L", "wood", (x, 0.58, z), (x + dx, 0.0, z + dz), (0.075, 0.075), (0.065, 0.065), sides=4)


def carry():
    H.frustum("forearm.R", "book", (-0.59, 0.93, 0.14), (-0.59, 1.47, 0.14), (0.06, 0.23), (0.06, 0.21), sides=4)       # prancheta
    H.frustum("forearm.R", "paper", (-0.63, 0.97, 0.14), (-0.63, 1.43, 0.14), (0.04, 0.2), (0.04, 0.18), sides=4)
    H.frustum("forearm.R", "paper", (-0.4, 1.55, -0.12), (-0.4, 1.55, 0.34), (0.08, 0.08), (0.07, 0.07), sides=8)   # pergaminhos
    # tubo de plantas grande nas costas, na diagonal, passando do ombro: diz onde sao as costas (a frente e o peitilho)
    H.frustum("spine", "book", (0.3, 1.36, -0.31), (-0.22, 2.3, -0.37), (0.12, 0.12), (0.11, 0.11), sides=6)
    H.frustum("spine", "strap", (-0.2, 2.26, -0.37), (-0.25, 2.36, -0.38), (0.125, 0.125), (0.12, 0.12), sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    staff()
    carry()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * SH_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _survey_work(f, first, last, _hit):
    """Trabalho de agrimensor (substitui tool_hammer que atravessava o tronco): mantém o cajado com tripé SEMPRE em pé
    por fora do flanco esquerdo, fincando/ajustando a luneta à frente em dois compassos enquanto a direita anota."""
    t = (f - first) / max(last - first, 1)
    # dois toques firmes de medição começando e terminando exatamente no repouso em pé (t=0 e t=1 -> 0)
    tap = math.sin(2.0 * math.pi * t) ** 2
    lift = math.sin(4.0 * math.pi * t)
    arm_p = -22.0 * tap - 8.0 * max(0.0, lift)
    # contragiro no antebraço mantém o cajado vertical (~90 deg) sem cruzar tronco nem capuz
    return {
        "spine": (10.0 * tap, -8.0 * tap, 0.0),
        "head": (-6.0 * tap, 8.0 * tap, 0.0),
        "arm.L": (arm_p, 0.0, 10.0 * tap),
        "forearm.L": (-0.92 * arm_p, 0.0, -6.0 * tap),
        "arm.R": (-16.0 * tap, 0.0, -8.0 * tap),
        "forearm.R": (-28.0 * tap - 6.0 * lift, 10.0 * tap, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {"attack": (_survey_work, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


# o cajado fica sempre com a luneta para CIMA (e o tripe embaixo), igual no repouso, idle, walk, spell e attack
H.build("builder_elf", "biped", PALETTE, make, joints(), hand="L:0,0,1.45;R:still", dropped="ground", flat=True,
        faced=True, keyed=animate)
