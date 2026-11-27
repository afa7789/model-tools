"""Mortar (hmtm): o morteiro da folha (artifacts/model-sheets/refs/hmtm/sheet.jpg, perfil: 0.0038 m por pixel)
sobre um carrinho de quatro rodas de ferro (a folha o desenha em patins; a familia vehicle precisa de rodas).
A equipe tem ossos próprios (`extras`, filhos do root: quadril, peito, cabeça, braço e antebraço, coxa e canela por
anão), que nenhum clipe da família move: o municiador (ld.*) fica ao lado do tubo, atrás da boca, com o projétil
atravessado no peito (osso ld.shell, as mãos presas nele por IK assada em chaves); o chefe de peça (gn.*) atrás, na
barra de empurrar, com o martelo. Os clipes são chaveados aqui (animate, pelo gancho `keyed` do hand_unit.build): andar
com passos, rodas que giram e o chefe empurrando; o tiro (o municiador vai à frente, alinha o projétil com o tubo, solta-o
na boca e recua para trás dela; no contato, quadro 29, o tubo recua no próprio eixo com clarão e fumaça e os dois se
encolhem); a morte (o tubo tomba para a frente, uma roda solta, cada anão cai para um lado) e a espera.

    blender -b --factory-startup -P tools/blender/units/hmtm.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import math  # noqa: E402

import bpy  # noqa: E402
from mathutils import Matrix, Quaternion, Vector  # noqa: E402

import hand_unit as H  # noqa: E402

PALETTE = {
    "iron": 0x73777D, "iron_dk": 0x565A60, "barrel": 0x959BA2, "barrel_dk": 0x6C7077, "gold": 0xB9954F,
    "bore": 0x55585E, "sole": 0x2A2B2F, "jerkin": 0x8A4E30, "jerkin_dk": 0x6A3A24, "red": 0xE23A1C, "wood": 0x6E4A2E,
    "skin": 0xC9937A, "beard": 0x7A4E2C, "apron": 0xC4A06A, "brown": 0x5C3D28, "boot": 0x40281A, "steel": 0x8A8E93,
    "plate": 0x757A80, "white": 0xDEDCD2,
    "flash": 0xFFC43A, "smoke": 0xD8D6CC, "rust": 0xB0602F, "rust_dk": 0x8A4526, "brass": 0xD2A84E,
    "khaki": 0x6F7560, "khaki_dk": 0x565A4C, "helmet_lt": 0xB9BEC8,      # o cáqui e o aço claro da raça (hfoo)
}
BREECH, MUZZLE = (0.0, 0.34, -0.42), (0.0, 1.36, 0.52)     # eixo do tubo (y, z), inclinado 47 graus
PIVOT_Y = 0.78
AXLES = (("wheel1", "wheel2", 0.42), ("wheel3", "wheel4", -0.42))
WHEEL_R, WHEEL_X = 0.25, 0.66
RAIL_Y, RAIL_X = 0.28, 0.5


AXIS_T = tuple((m - b) / math.dist(BREECH, MUZZLE) for b, m in zip(BREECH, MUZZLE))


def along(t):
    return tuple(b + t * (m - b) for b, m in zip(BREECH, MUZZLE))


def ring(tone, t0, t1, r0, r1, sides=8):
    H.frustum("head", tone, along(t0), along(t1), (r0 * 1.2, r0 * 1.2), (r1 * 1.2, r1 * 1.2), sides)


def barrel():
    ring("barrel_dk", -0.02, 0.1, 0.2, 0.3)             # culatra arredondada
    ring("barrel", 0.08, 0.3, 0.3, 0.36)
    ring("gold", 0.28, 0.36, 0.38, 0.38)
    ring("barrel", 0.34, 0.62, 0.36, 0.34)
    ring("gold", 0.6, 0.68, 0.36, 0.36)
    ring("barrel", 0.66, 0.9, 0.34, 0.37)
    ring("gold", 0.88, 0.97, 0.4, 0.4)                  # boca com aro
    ring("barrel_dk", 0.95, 1.02, 0.38, 0.36)
    ring("bore", 1.0, 1.03, 0.29, 0.29)                # o furo
    H.frustum("bore", "bore", along(1.03), along(1.04), (0.05, 0.05), (0.05, 0.05), sides=4)   # o centro da boca: de onde sai o tiro (unit_muzzle.tsv)
    p = along(0.3)
    for s in (-1, 1):                                    # munhoes
        H.frustum("head", "gold", (s * 0.36, p[1], p[2]), (s * 0.5, p[1], p[2]), (0.1, 0.1), (0.12, 0.12), sides=6)
    H.frustum("head", "gold", (0.0, along(0.2)[1] - 0.05, along(0.2)[2]), (0.0, 0.05 + PIVOT_Y - 0.5, 0.0), (0.12, 0.12), (0.1, 0.1), sides=6)


PUFF = along(0.8)        # o clarão e a fumaça do tiro, miúdos e escondidos DENTRO do tubo maciço; o tiro os tira e amplia


def puff():
    a, b = (tuple(c + k * d for c, d in zip(PUFF, AXIS_T)) for k in (-0.05, 0.07))
    H.frustum("fx.flash", "flash", a, PUFF, (0.012, 0.012), (0.04, 0.04), sides=6)
    H.frustum("fx.flash", "flash", PUFF, b, (0.04, 0.04), (0.004, 0.004), sides=6)
    for dx, dy, dz, r in ((0.0, 0.0, 0.0, 0.034), (0.03, 0.012, 0.01, 0.026), (-0.026, 0.016, -0.012, 0.028), (0.004, 0.03, 0.02, 0.024)):
        c = (PUFF[0] + dx, PUFF[1] + dy, PUFF[2] + dz)
        H.frustum("fx.smoke", "smoke", (c[0], c[1] - r, c[2]), c, (r * 0.5, r * 0.5), (r, r), sides=6)
        H.frustum("fx.smoke", "smoke", c, (c[0], c[1] + r, c[2]), (r, r), (r * 0.5, r * 0.5), sides=6)


BAR_Y, BAR_Z = 0.9, -0.85       # a barra de empurrar, atrás: a mão do chefe de peça vai nela no andar


def frame():
    for s in (-1, 1):
        H.frustum("hull", "iron", (s * RAIL_X, RAIL_Y, -0.6), (s * RAIL_X, BAR_Y, BAR_Z), (0.05, 0.05), (0.04, 0.04), sides=4)
    H.box("hull", "iron_dk", (0, BAR_Y, BAR_Z), (2 * RAIL_X + 0.2, 0.07, 0.07))
    H.box("hull", "wood", (0, BAR_Y, BAR_Z), (0.5, 0.09, 0.09))
    for s in (-1, 1):
        x = s * RAIL_X
        H.box("hull", "iron_dk", (x, RAIL_Y, 0.0), (0.12, 0.1, 1.3))                                  # longarina
        H.frustum("hull", "iron", (x, RAIL_Y, 0.52), (x, PIVOT_Y, 0.04), (0.08, 0.09), (0.09, 0.07), sides=4)    # perna da frente
        H.frustum("hull", "iron", (x, RAIL_Y, -0.55), (x, PIVOT_Y, -0.02), (0.08, 0.09), (0.09, 0.07), sides=4)  # perna de tras
        H.frustum("hull", "gold", (x - s * 0.02, PIVOT_Y, 0.0), (x + s * 0.07, PIVOT_Y, 0.0), (0.12, 0.12), (0.12, 0.12), sides=6)   # mancal
    for z in (0.5, -0.5):
        H.box("hull", "iron_dk", (0, RAIL_Y, z), (2 * RAIL_X, 0.1, 0.1))                              # travessas
    H.box("hull", "iron", (0, RAIL_Y + 0.07, -0.05), (0.8, 0.06, 0.5))                               # chapa de apoio
    H.box("hull", "wood", (0, RAIL_Y + 0.14, -0.55), (0.34, 0.12, 0.2))                              # caixa de projeteis
    H.frustum("hull", "red", (0, RAIL_Y + 0.2, -0.55), (0, RAIL_Y + 0.3, -0.55), (0.12, 0.1), (0.07, 0.07), sides=6)  # ponta de projetil
    for z in (0.5, -0.5):                                                                              # eixos
        H.frustum("hull", "iron_dk", (-WHEEL_X, WHEEL_R, z * 0.84), (WHEEL_X, WHEEL_R, z * 0.84), (0.04, 0.04), (0.04, 0.04), sides=6)


def wheel(bone, s, z):
    """Roda de ferro com raios em cruz, um rebite fora do centro e cinco garras claras no aro: sem eles o giro de um
    disco de dez lados não se vê."""
    x = s * WHEEL_X
    H.wheel(bone, "iron_dk", (x, WHEEL_R, z), WHEEL_R, 0.14, sides=10)
    for size in ((0.05, 2 * WHEEL_R * 0.86, 0.08), (0.05, 0.08, 2 * WHEEL_R * 0.86)):
        H.box(bone, "barrel", (x + s * 0.07, WHEEL_R, z), size)
    H.wheel(bone, "gold", (x + s * 0.1, WHEEL_R, z), 0.07, 0.06, sides=6)
    H.box(bone, "gold", (x + s * 0.09, WHEEL_R + 0.13, z + 0.13), (0.04, 0.06, 0.06))
    for i in range(5):
        a = 2 * math.pi * i / 5
        H.box(bone, "barrel", (x, WHEEL_R + (WHEEL_R + 0.005) * math.cos(a), z + (WHEEL_R + 0.005) * math.sin(a)), (0.16, 0.06, 0.06))


def tower(bone, tone, x, z, pts, sides=5):
    """Pilha de troncos de cone: pts = [(y, rx, rz), ...] centrada em (x, z)."""
    for a, b in zip(pts, pts[1:]):
        H.frustum(bone, tone, (x, a[0], z), (x, b[0], z), a[1:], b[1:], sides=sides)


HIP_Y, KNEE_Y = 0.66, 0.42


def boots_legs(who, cx, cz, leg, gap):
    """Pernas curtas de anão: bota com sola, biqueira em cunha e cano e a canela no osso da canela; joelho marcado e
    coxa mais grossa no da coxa."""
    for side, s in (("L", 1), ("R", -1)):
        x, calf, femur = cx + s * gap, f"{who}.calf.{side}", f"{who}.femur.{side}"
        H.frustum(calf, "sole", (x, 0.045, cz - 0.14), (x, 0.045, cz + 0.36), (0.17, 0.03), (0.14, 0.03), sides=4)      # sola
        H.frustum(calf, "boot", (x, 0.12, cz - 0.1), (x, 0.09, cz + 0.34), (0.16, 0.09), (0.12, 0.05), sides=5)      # biqueira
        tower(calf, "boot", x, cz, [(0.05, 0.16, 0.17), (0.2, 0.145, 0.15), (0.3, 0.165, 0.17)])
        tower(calf, leg, x, cz + 0.01, [(0.27, 0.14, 0.14), (0.4, 0.15, 0.155)])
        tower(femur, leg, x, cz + 0.04, [(0.38, 0.165, 0.17), (0.48, 0.155, 0.16)])                                         # joelho
        tower(femur, leg, x, cz, [(0.46, 0.16, 0.16), (0.7, 0.2, 0.19)])


def leg_bones(who, cx, cz, gap):
    out = []
    for side, s in (("L", 1), ("R", -1)):
        x = cx + s * gap
        out += [(f"{who}.femur.{side}", f"{who}.hips", (x, HIP_Y, cz), (x, KNEE_Y, cz + 0.02)),
                (f"{who}.calf.{side}", f"{who}.femur.{side}", (x, KNEE_Y, cz + 0.02), (x, 0.04, cz))]
    return out


def brodie(bone, cx, cz, y, r):
    """Capacete de aço claro em planos: aba larga caída com a borda um tom abaixo, copa em dois degraus."""
    tower(bone, "steel", cx, cz, [(y - 0.025, r * 1.36, r * 1.36), (y, r * 1.3, r * 1.3)], 8)
    tower(bone, "helmet_lt", cx, cz, [(y, r * 1.3, r * 1.3), (y + 0.035, r, r)], 8)
    tower(bone, "helmet_lt", cx, cz, [(y + 0.035, r, r), (y + 0.13, r * 0.82, r * 0.82), (y + 0.19, r * 0.4, r * 0.4)], 8)


# ---------------------------------------------------------------- o municiador (ld): ao lado da boca do tubo
LX, LZ = 1.2, 0.2
SHELL_Y, SHELL_Z = 1.0, LZ + 0.36                    # o projétil atravessado no peito, a ogiva para a esquerda dele
SHELL_TAIL, SHELL_NOSE = (LX - 0.48, SHELL_Y, SHELL_Z), (LX + 0.5, SHELL_Y, SHELL_Z)
SHELL_HEAD = (LX - 0.2, SHELL_Y, SHELL_Z)            # a cabeça do osso: 0,28 à frente do culote, 0,70 atrás da ponta
GRIP = {s: (LX + s * 0.27, SHELL_Y - 0.18, SHELL_Z) for s in (1, -1)}
L_SHOULDER, L_ELBOW = (0.4, 1.18, 0.0), (0.48, 0.86, -0.04)


def shell():
    """Projétil: estojo de latão, corpo de ferro, colar claro e ogiva vermelho-alaranjada (o colar claro solta a ogiva
    do disco vermelho de time). É também a cabeça 3D do tiro (projectiles.py, visual human-mortar-shell)."""
    def at(d):
        return (SHELL_TAIL[0] + d, SHELL_Y, SHELL_Z)
    H.frustum("ld.shell", "gold", at(0.0), at(0.08), (0.11, 0.11), (0.155, 0.155), sides=6)
    H.frustum("ld.shell", "gold", at(0.08), at(0.3), (0.155, 0.155), (0.15, 0.15), sides=6)      # estojo
    H.frustum("ld.shell", "iron_dk", at(0.3), at(0.56), (0.15, 0.15), (0.145, 0.145), sides=6)
    H.frustum("ld.shell", "white", at(0.54), at(0.64), (0.17, 0.17), (0.17, 0.17), sides=6)      # colar claro
    H.frustum("ld.shell", "red", at(0.62), at(0.98), (0.17, 0.17), (0.03, 0.03), sides=6)        # ogiva


def loader():
    """O tripulante grande, no cáqui da raça e de capacete claro: tronco em barril que afina na cintura, avental,
    mochila de munição, braços com cotovelo e as palmas por baixo do projétil."""
    cx, cz = LX, LZ
    boots_legs("ld", cx, cz, "brown", 0.15)
    tower("ld.hips", "apron", cx, cz, [(0.5, 0.3, 0.22), (0.8, 0.37, 0.27)])
    tower("ld.hips", "brown", cx, cz, [(0.78, 0.375, 0.275), (0.86, 0.36, 0.265)])                    # cinto
    H.frustum("ld.hips", "gold", (cx, 0.78, cz + 0.27), (cx, 0.86, cz + 0.265), (0.07, 0.02), (0.07, 0.02), sides=4)
    tower("ld.chest", "apron", cx, cz, [(0.84, 0.36, 0.26), (1.0, 0.32, 0.24)])
    tower("ld.chest", "khaki", cx, cz, [(0.95, 0.33, 0.24), (1.18, 0.48, 0.28), (1.3, 0.3, 0.22)])
    for s in (-1, 1):       # alças do avental cruzadas nas costas
        H.frustum("ld.chest", "apron", (cx + s * 0.26, 1.26, cz - 0.22), (cx - s * 0.2, 0.92, cz - 0.27), (0.05, 0.02), (0.05, 0.02), sides=4)
    H.box("ld.chest", "wood", (cx, 1.06, cz - 0.36), (0.42, 0.34, 0.2))                               # mochila de munição
    for s in (-1, 1):
        H.frustum("ld.chest", "red", (cx + s * 0.11, 1.23, cz - 0.36), (cx + s * 0.11, 1.36, cz - 0.36), (0.08, 0.08), (0.02, 0.02), sides=6)
    for side, s in (("L", 1), ("R", -1)):
        sh, el = ((cx + s * p[0], p[1], cz + p[2]) for p in (L_SHOULDER, L_ELBOW))
        H.frustum(f"ld.bicep.{side}", "khaki", sh, el, (0.18, 0.18), (0.14, 0.14), sides=5)
        H.frustum(f"ld.bicep.{side}", "khaki_dk", (el[0], el[1] - 0.02, el[2]), (el[0], el[1] + 0.07, el[2]), (0.15, 0.15), (0.145, 0.145), sides=5)   # dobra da manga
        g = GRIP[s]
        H.frustum(f"ld.wrist.{side}", "skin", el, (g[0] + s * 0.02, g[1] - 0.02, g[2] - 0.04), (0.13, 0.13), (0.09, 0.09), sides=5)
        H.frustum(f"ld.wrist.{side}", "skin", (g[0], g[1] - 0.03, g[2] - 0.12), (g[0], g[1] - 0.03, g[2] + 0.14), (0.08, 0.05), (0.07, 0.04), sides=4)   # palma por baixo
    shell()
    tower("ld.nog", "skin", cx, cz + 0.02, [(1.28, 0.13, 0.13), (1.36, 0.22, 0.2), (1.5, 0.2, 0.2)])
    tower("ld.nog", "beard", cx, cz + 0.12, [(1.46, 0.12, 0.08), (1.3, 0.2, 0.1), (1.14, 0.1, 0.04)])
    brodie("ld.nog", cx, cz, 1.44, 0.21)


def loader_bones():
    cx, cz = LX, LZ
    out = [("ld.hips", "root", (cx, 0.62, cz), (cx, 0.82, cz)), ("ld.chest", "ld.hips", (cx, 0.82, cz), (cx, 1.28, cz)),
           ("ld.nog", "ld.chest", (cx, 1.28, cz + 0.02), (cx, 1.55, cz + 0.02)),
           ("ld.shell", "ld.chest", SHELL_HEAD, (SHELL_HEAD[0] + 0.4, SHELL_Y, SHELL_Z))]
    for side, s in (("L", 1), ("R", -1)):
        sh, el = ((cx + s * p[0], p[1], cz + p[2]) for p in (L_SHOULDER, L_ELBOW))
        g = GRIP[s]
        out += [(f"ld.bicep.{side}", "ld.chest", sh, el), (f"ld.wrist.{side}", f"ld.bicep.{side}", el, g),
                (f"ld.grip.{side}", "ld.shell", g, (g[0], g[1] + 0.1, g[2]))]
    return out + leg_bones("ld", cx, cz, 0.15)


# ---------------------------------------------------------------- o chefe de peça (gn): atrás, do outro lado
GX, GZ = -0.45, -1.3


def kettle(bone, cx, cz, y, r):
    """Chapéu de latão claro de copa chata com faixa escura (de ferro escuro ele se fundia com o carrinho da câmera de partida): outro capacete, para o segundo tripulante não se
    confundir com o primeiro."""
    tower(bone, "brass", cx, cz, [(y - 0.02, r * 1.45, r * 1.45), (y + 0.02, r * 1.2, r * 1.2)], 8)
    tower(bone, "iron_dk", cx, cz, [(y + 0.02, r * 1.04, r * 1.04), (y + 0.08, r, r)], 8)
    tower(bone, "brass", cx, cz, [(y + 0.08, r, r), (y + 0.2, r * 0.8, r * 0.8), (y + 0.23, r * 0.5, r * 0.5)], 8)


def gunner():
    """O segundo tripulante, diferente do primeiro: gibão de couro ferrugem, barba branca, chapéu de ferro escuro com
    faixa dourada, martelo em pé na mão direita."""
    cx, cz = GX, GZ
    boots_legs("gn", cx, cz, "khaki_dk", 0.13)
    tower("gn.hips", "rust", cx, cz, [(0.56, 0.26, 0.2), (0.76, 0.31, 0.23)])
    tower("gn.hips", "brown", cx, cz, [(0.62, 0.285, 0.225), (0.7, 0.31, 0.235)])                     # cinto
    H.frustum("gn.hips", "gold", (cx, 0.62, cz + 0.23), (cx, 0.7, cz + 0.235), (0.06, 0.02), (0.06, 0.02), sides=4)
    tower("gn.chest", "rust", cx, cz, [(0.72, 0.3, 0.22), (0.9, 0.36, 0.25), (1.06, 0.3, 0.21)])     # ombro > cintura
    tower("gn.chest", "rust_dk", cx, cz, [(1.04, 0.31, 0.215), (1.12, 0.17, 0.15)])                  # ombros em rampa
    for side, s in (("L", 1), ("R", -1)):
        x = cx + s * 0.38
        tower(f"gn.bicep.{side}", "rust_dk", x, cz, [(1.06, 0.1, 0.11), (0.98, 0.135, 0.135), (0.84, 0.115, 0.115)])     # manga
        tower(f"gn.wrist.{side}", "khaki_dk", x, cz + 0.03, [(0.87, 0.125, 0.125), (0.8, 0.115, 0.115)])   # cotovelo
        tower(f"gn.wrist.{side}", "skin", x, cz + 0.05, [(0.82, 0.105, 0.105), (0.7, 0.095, 0.095)])
        tower(f"gn.wrist.{side}", "skin", x, cz + 0.07, [(0.72, 0.1, 0.11), (0.64, 0.125, 0.125), (0.58, 0.1, 0.11)])      # punho fechado
    hx = cx - 0.38
    H.frustum("gn.wrist.R", "wood", (hx, 0.2, cz + 0.08), (hx, 1.5, cz + 0.08), (0.045, 0.045), (0.04, 0.04), sides=4)
    H.frustum("gn.wrist.R", "gold", (hx, 1.5, cz - 0.1), (hx, 1.5, cz + 0.26), (0.13, 0.1), (0.14, 0.1), sides=6)    # cabeça do martelo, facetada
    H.frustum("gn.wrist.R", "steel", (hx, 1.5, cz - 0.03), (hx, 1.5, cz + 0.19), (0.15, 0.115), (0.15, 0.115), sides=6)
    tower("gn.nog", "white", cx, cz + 0.1, [(1.05, 0.16, 0.08), (0.9, 0.22, 0.12), (0.76, 0.1, 0.05)])  # barba
    tower("gn.nog", "skin", cx, cz + 0.02, [(1.04, 0.12, 0.12), (1.2, 0.17, 0.16)])
    kettle("gn.nog", cx, cz, 1.19, 0.19)


def gunner_bones():
    cx, cz = GX, GZ
    out = [("gn.hips", "root", (cx, 0.6, cz), (cx, 0.76, cz)), ("gn.chest", "gn.hips", (cx, 0.76, cz), (cx, 1.06, cz)),
           ("gn.nog", "gn.chest", (cx, 1.06, cz + 0.02), (cx, 1.3, cz + 0.02))]
    for side, s in (("L", 1), ("R", -1)):
        x = cx + s * 0.38
        out += [(f"gn.bicep.{side}", "gn.chest", (x, 1.04, cz), (x, 0.84, cz + 0.02)),
                (f"gn.wrist.{side}", f"gn.bicep.{side}", (x, 0.84, cz + 0.02), (x, 0.6, cz + 0.07))]
    return out + leg_bones("gn", cx, cz, 0.13)


def make():
    frame()
    barrel()
    puff()
    loader()
    gunner()
    for bl, br, z in AXLES:
        wheel(bl, 1, z * 0.84)
        wheel(br, -1, z * 0.84)


def joints():
    out = {"head": ((0, PIVOT_Y, -0.1), (0, PIVOT_Y, 0.4))}
    for bl, br, z in AXLES:
        out[bl] = ((WHEEL_X - 0.07, WHEEL_R, z * 0.84), (WHEEL_X + 0.07, WHEEL_R, z * 0.84))
        out[br] = ((-WHEEL_X + 0.07, WHEEL_R, z * 0.84), (-WHEEL_X - 0.07, WHEEL_R, z * 0.84))
    return out


EXTRAS = [("bore", "head", along(1.0), along(1.1)), ("fx.flash", "head", PUFF, along(0.9)), ("fx.smoke", "head", PUFF, along(0.9)),
          *loader_bones(), *gunner_bones()]


# ---------------------------------------------------------------- os clipes da equipe (chaveados aqui: animate)
# Uma pose é {osso: (arfagem, guinada, rolagem[, dx, dy, dz])}: graus em torno de x (o alto tomba para a frente), de y
# (a frente vira para a esquerda) e de z (o lado esquerdo sobe), e metros, tudo nos eixos da família e no quadro do
# pai; uma trilha é [(quadro, valores)], suavizada entre as chaves. Os controles do projétil: "ik" (as mãos presas nele),
# "w" (0 = no peito, 1 = no alvo do clipe: a boca do tubo ou o chão), "slide" (0 = sobre a boca, 1 = no fundo do tubo),
# "size" (GONE = no ar).
AXIS = Vector(MUZZLE) - Vector(BREECH)
TUBE = AXIS.length
AXIS.normalize()
CONTACT, ATTACK_END, DEATH_END = 29, 64, 44
OVER, DEEP = 0.42, -0.85        # a cabeça do osso do projétil ao longo do eixo, a partir da boca: apresentado, engolido
SIDES = (("L", 1), ("R", -1))
STAND = {"ld.hips": (0, -55, 0), "gn.hips": (0, 0, 0)}      # a espera: o municiador meio virado para o tubo


def ease(track, f):
    if f <= track[0][0]:
        return track[0][1]
    for (a, va), (b, vb) in zip(track, track[1:]):
        if f <= b:
            t = (f - a) / (b - a)
            t = t * t * (3 - 2 * t)
            return tuple(x + (y - x) * t for x, y in zip(va, vb))
    return track[-1][1]


def pad(v):
    return (*v, *(0.0,) * (6 - len(v)))


def tracks(table, f):
    return {name: ease([(k, pad(v) if "." in name or name in ("head", "hull", "root") else v) for k, v in tr], f)
            for name, tr in table.items()}


def crouch(who, k):
    """As pernas dobradas para o quadril descer 0,15 k com as botas no lugar."""
    return {**{f"{who}.femur.{side}": (-50 * k, 0, 0) for side, _ in SIDES}, **{f"{who}.calf.{side}": (85 * k, 0, 0) for side, _ in SIDES}}


def recoil(d):
    return (0, 0, 0, *(AXIS * d))


LOADER = {
    # o municiador sai do lado do tubo, vai à frente da roda e entra (1-9), apresenta o projétil (até 13), solta-o (15-19) e
    # recua para TRÁS da boca, ao lado da culatra, abaixado, antes do contato: a câmera de partida sobe a tela com a
    # altura, e quem fica ao lado da boca fica debaixo do tiro que sai; atrás dela, não, olhe a unidade para onde olhar
    "ld.hips": [(1, (0, -55, 0)), (5, (0, -70, 0, -0.08, 0, 0.45)), (9, (0, -90, 0, -0.46, 0, 0.7)), (16, (3, -90, 0, -0.46, 0, 0.7)),
                (22, (0, -30, 0, -0.1, -0.04, 0.0)), (28, (0, 10, 0, -0.05, -0.13, -0.75)), (42, (0, 10, 0, -0.05, -0.13, -0.75)),
                (54, (0, -55, 0, 0, -0.05, 0)), (64, (0, -55, 0))],
    "ld.femur.L": [(1, (0, 0, 0)), (3, (-28, 0, 0)), (5, (10, 0, 0)), (7, (-24, 0, 0)), (9, (0, 0, 0)), (16, (0, 0, 0)), (18, (20, 0, 0)),
                   (21, (-18, 0, 0)), (24, (18, 0, 0)), (28, (-43, 0, 0)), (42, (-43, 0, 0)), (46, (-10, 0, 0)), (50, (-30, 0, 0)),
                   (54, (-17, 0, 0)), (64, (0, 0, 0))],
    "ld.femur.R": [(1, (0, 0, 0)), (3, (14, 0, 0)), (5, (-24, 0, 0)), (7, (12, 0, 0)), (9, (0, 0, 0)), (16, (0, 0, 0)), (18, (-15, 0, 0)),
                   (21, (20, 0, 0)), (24, (-15, 0, 0)), (28, (-43, 0, 0)), (42, (-43, 0, 0)), (46, (-30, 0, 0)), (50, (-8, 0, 0)),
                   (54, (-17, 0, 0)), (64, (0, 0, 0))],
    "ld.calf.L": [(1, (0, 0, 0)), (3, (30, 0, 0)), (5, (0, 0, 0)), (7, (25, 0, 0)), (9, (0, 0, 0)), (16, (0, 0, 0)), (19, (30, 0, 0)),
                  (22, (5, 0, 0)), (25, (30, 0, 0)), (28, (74, 0, 0)), (42, (74, 0, 0)), (54, (28, 0, 0)), (64, (0, 0, 0))],
    "ld.calf.R": [(3, (0, 0, 0)), (5, (30, 0, 0)), (7, (0, 0, 0)), (16, (0, 0, 0)), (21, (30, 0, 0)), (24, (5, 0, 0)), (28, (74, 0, 0)),
                  (42, (74, 0, 0)), (54, (28, 0, 0)), (64, (0, 0, 0))],
    "ld.chest": [(1, (0, 0, 0)), (6, (-8, 0, 0)), (13, (27, 0, 0)), (16, (28, 0, 0)), (22, (15, 10, 0)), (28, (32, 30, 0)), (42, (34, 30, 0)),
                 (48, (10, 15, 0)), (54, (8, 0, 0)), (64, (0, 0, 0))],
    "ld.nog": [(1, (0, 0, 0)), (6, (-8, 0, 0)), (13, (-16, 0, 0)), (16, (-16, 0, 0)), (22, (5, 0, 0)), (28, (28, 0, 0)), (42, (24, 0, 0)),
               (54, (4, 0, 0)), (64, (0, 0, 0))],
    "ld.bicep.L": [(1, (0, 0, 0)), (16, (-60, 0, 10)), (22, (-80, 0, 0)), (28, (-105, 0, -8)), (42, (-105, 0, -8)), (51, (0, 0, 0))],
    "ld.wrist.L": [(16, (0, 0, 0)), (28, (-35, 0, 0)), (42, (-35, 0, 0)), (51, (0, 0, 0))],
    # a mão direita vai por cima do ombro à mochila de munição antes de o projétil novo aparecer no peito
    "ld.bicep.R": [(1, (0, 0, 0)), (16, (-60, 0, -10)), (22, (-80, 0, 0)), (28, (-105, 0, 8)), (42, (-105, 0, 8)), (47, (-165, 0, 8)),
                   (51, (-165, 0, 8)), (56, (0, 0, 0))],
    "ld.wrist.R": [(16, (0, 0, 0)), (28, (-35, 0, 0)), (42, (-35, 0, 0)), (47, (-85, 0, 0)), (51, (-85, 0, 0)), (56, (0, 0, 0))],
    "ik": [(1, (1.0,)), (15, (1.0,)), (17, (0.0,)), (53, (0.0,)), (57, (1.0,))],
    "w": [(5, (0.0,)), (13, (1.0,))],
    "slide": [(15, (0.0,)), (19, (1.0,))],
}
# o resto do tiro, escrito com o contato no quadro 25 e levado ao 29 (late): o chefe de peça e o morteiro
REST = {
    "gn.hips": [(1, (0, 0, 0)), (24, (0, 0, 0)), (27, (0, 0, 0, 0, -0.13, -0.08)), (38, (0, 0, 0, 0, -0.13, -0.08)), (50, (0, 0, 0))],
    **{f"gn.femur.{side}": [(24, (0, 0, 0)), (27, (-43, 0, 0)), (38, (-43, 0, 0)), (50, (0, 0, 0))] for side, _ in SIDES},
    **{f"gn.calf.{side}": [(24, (0, 0, 0)), (27, (74, 0, 0)), (38, (74, 0, 0)), (50, (0, 0, 0))] for side, _ in SIDES},
    "gn.chest": [(1, (0, 0, 0)), (12, (-6, 0, 0)), (22, (-6, 0, 0)), (27, (28, 0, 0)), (38, (28, 0, 0)), (50, (0, 0, 0))],
    "gn.nog": [(1, (0, 0, 0)), (12, (-6, 25, 0)), (22, (-6, 25, 0)), (27, (26, 0, 0)), (38, (26, 0, 0)), (50, (0, 0, 0))],
    "gn.bicep.L": [(6, (0, 0, 0)), (13, (-165, 0, 0)), (21, (-165, 0, 0)), (25, (-50, 0, 0)), (28, (-125, 0, 10)), (38, (-125, 0, 10)), (50, (0, 0, 0))],
    "gn.wrist.L": [(21, (0, 0, 0)), (28, (-110, 0, 0)), (38, (-110, 0, 0)), (50, (0, 0, 0))],
    "gn.bicep.R": [(24, (0, 0, 0)), (27, (-25, 0, -12)), (38, (-25, 0, -12)), (50, (0, 0, 0))],
    # o tubo recua no próprio eixo e o carrinho é jogado para trás sobre as rodas, que rolam e voltam
    "head": [(24, recoil(0.0)), (25, recoil(-0.36)), (27, recoil(-0.4)), (33, recoil(0.04)), (38, recoil(0.0))],
    "hull": [(24, (0, 0, 0)), (25, (-4, 0, 0, 0, -0.07, -0.1)), (28, (1.5, 0, 0, 0, 0.02, -0.14)), (38, (0, 0, 0))],
    **{f"wheel{i}": [(24, (0, 0, 0)), (27, (-30, 0, 0)), (38, (0, 0, 0))] for i in (1, 2, 3, 4)},
    # clarão (3 quadros) e fumaça (até o 38) saem de dentro do tubo para a frente da boca, ampliados
    "fx.flash": [(24, recoil(0.0)), (25, recoil(1.0)), (27, recoil(1.15)), (28, recoil(1.15)), (29, recoil(0.0))],
    "fx.smoke": [(24, recoil(0.0)), (25, recoil(0.95)), (28, recoil(1.35)), (33, (0, 0, 0, *(AXIS * 1.6 + Vector((0, 0.25, 0))))),
                 (38, (0, 0, 0, *(AXIS * 1.8 + Vector((0, 0.5, 0))))), (39, recoil(0.0))],
}
LATE = 4


def late(table):
    return {name: [(k + LATE if k >= 21 else k, v) for k, v in track] for name, track in table.items()}


ATTACK = {**LOADER, **late(REST)}
SIZES = late({"fx.flash": [(24, (1.0,)), (25, (7.0,)), (27, (5.0,)), (28, (0.3,)), (29, (1.0,))],
              "fx.smoke": [(24, (1.0,)), (25, (5.0,)), (28, (8.0,)), (33, (9.0,)), (37, (5.0,)), (38, (0.3,)), (39, (1.0,))]})
DEATH = {
    "head": [(1, (0, 0, 0)), (8, (6, 0, 0)), (20, (64, 0, 0)), (24, (56, 0, 0)), (28, (64, 0, 0))],
    "hull": [(8, (0, 0, 0)), (20, (0, 0, 8, 0, 0.04, 0)), (23, (0, 0, 6, 0, 0.04, 0)), (26, (0, 0, 8, 0, 0.04, 0))],
    "wheel2": [(8, (0, 0, 0)), (16, (0, 20, 30, -0.3, -0.05, 0.15)), (24, (0, 30, 85, -0.6, -0.09, 0.3)), (27, (0, 30, 76, -0.62, -0.07, 0.3)),
               (30, (0, 30, 85, -0.63, -0.09, 0.3))],
    "ld.hips": [(1, (0, -55, 0)), (8, (-12, -45, 0, 0.08, 0, 0)), (22, (-88, -30, 0, 0.4, -0.33, 0.1)), (25, (-83, -30, 0, 0.4, -0.31, 0.1)),
                (29, (-88, -30, 0, 0.4, -0.33, 0.1))],
    "ld.chest": [(1, (0, 0, 0)), (8, (-10, 0, 0)), (22, (0, 0, 0))],
    "ld.nog": [(1, (0, 0, 0)), (8, (-15, 0, 0)), (22, (-4, 0, 0))],
    "ld.femur.L": [(1, (0, 0, 0)), (10, (-25, 0, 0)), (22, (6, 0, 8))],
    "ld.femur.R": [(1, (0, 0, 0)), (10, (10, 0, 0)), (22, (-12, 0, -8))],
    "ld.calf.R": [(10, (0, 0, 0)), (22, (30, 0, 0))],
    **{f"ld.bicep.{side}": [(1, (0, 0, 0)), (9, (-80, 0, s * 20)), (22, (-15, 0, s * 60))] for side, s in SIDES},
    **{f"ld.wrist.{side}": [(9, (0, 0, 0)), (22, (25, 0, 0))] for side, s in SIDES},
    "ik": [(4, (1.0,)), (8, (0.0,))],
    "w": [(4, (0.0,)), (18, (1.0,))],
    # o chefe de peça cai de costas para trás e para fora: longe da culatra, que sobe e recua quando o tubo tomba
    "gn.hips": [(1, (0, 0, 0)), (9, (-10, 10, 0, -0.05, -0.05, -0.12)), (24, (-88, 25, 0, -0.25, -0.35, -0.45)),
                (27, (-83, 25, 0, -0.25, -0.33, -0.45)), (30, (-88, 25, 0, -0.25, -0.35, -0.45))],
    **{f"gn.femur.{side}": [(1, (0, 0, 0)), (9, (-22, 0, 0)), (24, (8, 0, s * 8))] for side, s in SIDES},
    **{f"gn.calf.{side}": [(1, (0, 0, 0)), (9, (30, 0, 0)), (24, (12, 0, 0))] for side, _ in SIDES},
    "gn.nog": [(9, (0, 0, 0)), (24, (-6, 20, 0))],
    "gn.bicep.L": [(1, (0, 0, 0)), (9, (-60, 0, 20)), (24, (-20, 0, 60))],
    "gn.bicep.R": [(1, (0, 0, 0)), (9, (-40, 0, -20)), (24, (-25, 0, -75))],
}
GROUND = ((LX + 0.5, 0.17, LZ + 0.95), (-1.0, 0.0, 0.3))      # onde o projétil largado na morte fica: cabeça do osso, direção


def attack(f, _first, _last):
    pose = tracks(ATTACK, f)
    ctl = {k: pose.pop(k)[0] for k in ("ik", "w", "slide")}
    if f >= CONTACT:        # no ar; outro sai da mochila com o municiador abaixado
        ctl.update(w=0.0, size=ease([(51, (H.GONE,)), (55, (1.0,))], f)[0])
    return pose, {**ctl, "goal": "tube", "sizes": {name: ease(track, f)[0] for name, track in SIZES.items()}}


def death(f, _first, _last):
    pose = tracks(DEATH, f)
    return pose, {"ik": pose.pop("ik")[0], "w": pose.pop("w")[0], "goal": "ground"}


def steps(who, a, stride=26.0):
    """Um passo por meia volta: a coxa vai e volta, o joelho dobra na perna que avança, o quadril sobe e desce."""
    out = {f"{who}.femur.L": (-stride * math.sin(a), 0, 0), f"{who}.femur.R": (stride * math.sin(a), 0, 0),
           f"{who}.calf.L": (38 * max(0.0, math.cos(a)), 0, 0), f"{who}.calf.R": (38 * max(0.0, -math.cos(a)), 0, 0)}
    return out, 0.025 * math.cos(2 * a) - 0.02


def walk(f, first, last):
    a = 2 * math.pi * (f - first) / (last - first + 1)
    pose, bob = steps("ld", a)
    pose.update({"ld.hips": (0, 0, 0, 0, bob, 0), "ld.chest": (6, 4 * math.sin(a), 0), "ld.nog": (-4, -4 * math.sin(a), 0)})
    b = a + 2.2
    legs, bob = steps("gn", b, 24.0)
    pose.update(legs)
    # o chefe de peça empurra: inclinado para a frente, a mão esquerda na barra de trás, o martelo ao lado
    pose.update({"gn.hips": (0, 0, 0, 0, bob, 0), "gn.chest": (14, 3 * math.sin(b), 0), "gn.nog": (-10, 0, 0),
                 "gn.bicep.L": (-85 - 60 * bob, 0, 0), "gn.bicep.R": (-6 * math.sin(b), 0, 0)})
    pose.update({f"wheel{i}": (math.degrees(a), 0, 0) for i in (1, 2, 3, 4)})
    return pose, {"ik": 1.0}


def idle(f, first, last):
    """A espera, com movimento no chão (a câmera de partida não vê o que sobe e desce): o municiador gira entre o tubo
    e a frente e troca o peso de perna com o projétil, o chefe de peça vira para os lados e balança o martelo para fora."""
    a = 2 * math.pi * (f - first) / (last - first + 1)
    look, sway = math.sin(a), math.sin(2 * a)
    pose = {"ld.hips": (0, -55 + 30 * look, 0, 0.05 * sway, 0, 0.04 * look), "ld.chest": (3 * sway, 12 * look, 0),
            "ld.nog": (0, 20 * look, 0), "ld.femur.L": (0, 0, -4 * sway), "ld.femur.R": (0, 0, -4 * sway),
            "gn.hips": (0, -25 * look, 0, -0.04 * sway, 0, 0), "gn.chest": (2 * sway, -10 * look, 0),
            "gn.nog": (0, -22 * math.sin(a + 0.6), 0), "gn.femur.L": (0, 0, 3 * sway), "gn.femur.R": (0, 0, 3 * sway),
            "gn.bicep.R": (-10 * max(0.0, look), 0, -22 * max(0.0, look)), "gn.bicep.L": (14 * sway, 0, 4)}
    return pose, {"ik": 1.0}


def spell(f, first, last):
    """A folga da espera (o Mortar não lança nada): o chefe de peça bate duas vezes o martelo, o municiador ajeita o
    projétil no peito."""
    t = (f - first) / (last - first)
    k = math.sin(math.pi * t) ** 0.5
    tap = max(0.0, math.sin(4 * math.pi * t)) * k
    pose = {"ld.hips": STAND["ld.hips"], "ld.chest": (-7 * k, 10 * k, 0), "ld.nog": (0, 30 * k, 0),
            "gn.hips": STAND["gn.hips"], "gn.chest": (6 * k, 0, 0), "gn.nog": (10 * k, 20 * k, 0),
            "gn.bicep.R": (-35 * k - 30 * tap, 0, 0), "gn.wrist.R": (-20 * k + 45 * tap, 0, 0)}
    return pose, {"ik": 1.0}


# clipe -> (a pose do quadro, os ossos da família que ele toma, o último quadro quando o clipe é todo daqui)
CLIPS = {"idle": (idle, (), None), "spell": (spell, (), None), "walk": (walk, ("wheel1", "wheel2", "wheel3", "wheel4"), None),
         "attack": (attack, None, ATTACK_END), "death": (death, None, DEATH_END)}
BX, BY, BZ = Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, -1, 0))      # os eixos da família no Blender


def turn(p, y, r):
    return Quaternion(BY, math.radians(y)) @ Quaternion(BX, math.radians(p)) @ Quaternion(BZ, math.radians(r))


def basis(rest, values):
    """A matriz de pose do osso para os valores dados nos eixos da família."""
    p, y, r, *move = pad(values)
    q = rest.to_quaternion()
    out = (q.inverted() @ turn(p, y, r) @ q).to_matrix().to_4x4()
    out.translation = q.inverted() @ H.to_blender(move)
    return out


def shell_goal(ctl):
    """(cabeça do osso, direção da ogiva) do projétil no alvo do clipe, no espaço do esqueleto."""
    if ctl.get("goal") == "ground":
        return H.to_blender(GROUND[0]), H.to_blender(GROUND[1]).normalized()
    d = OVER + (DEEP - OVER) * ctl.get("slide", 0.0)
    return H.to_blender(Vector(MUZZLE) + AXIS * d), H.to_blender(AXIS)


def local(arm, rest, name, world):
    """A matriz de pose que põe o osso em `world` (espaço do esqueleto) sob o pai como ele está."""
    parent = arm.pose.bones[name].parent
    return (parent.matrix @ rest[parent.name].inverted() @ rest[name]).inverted() @ world


def bake(arm, act, rest, mine, cons):
    """As poses do clipe quadro a quadro: {quadro: {osso: matriz de pose}} com as mãos já resolvidas (IK lida e
    guardada como giro), e o maior erro de mão do clipe."""
    pose_at, taken, end = CLIPS[act.name]
    first, last = (int(round(v)) for v in act.frame_range)
    own = set(mine) | (set(rest) if taken is None else set(taken))
    H._drop_keys(act, own)
    last = end or last
    arm.animation_data.action = act
    bones, out, miss = arm.pose.bones, {}, 0.0
    hands = [f"ld.{part}.{side}" for side, _ in SIDES for part in ("bicep", "wrist")]
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        pose, ctl = pose_at(f, first, last)
        for name in own:
            bones[name].matrix_basis = basis(rest[name], pose.get(name, STAND.get(name, ())))
        for c in cons:
            c.influence = ctl.get("ik", 0.0)
        bpy.context.view_layer.update()
        if ctl.get("w", 0.0) > 0.0:
            at, nose = shell_goal(ctl)
            carried = bones["ld.shell"].matrix.copy()
            q0 = carried.to_quaternion()
            q1 = (rest["ld.shell"].to_quaternion() @ Vector((0, 1, 0))).rotation_difference(nose) @ rest["ld.shell"].to_quaternion()
            world = q0.slerp(q1, ctl["w"]).to_matrix().to_4x4()
            world.translation = carried.translation.lerp(at, ctl["w"])
            bones["ld.shell"].matrix_basis = local(arm, rest, "ld.shell", world)
            bpy.context.view_layer.update()
        for name, size in {"ld.shell": ctl.get("size", 1.0), **ctl.get("sizes", {})}.items():
            bones[name].scale = (size, size, size)
        bpy.context.view_layer.update()
        frame = {name: bones[name].matrix_basis.copy() for name in own if name not in hands}
        for name in hands:        # pai antes do filho: o antebraço lê o braço já resolvido
            frame[name] = local(arm, rest, name, bones[name].matrix.copy())
        if ctl.get("ik", 0.0) >= 1.0:
            miss = max([miss] + [(bones[f"ld.wrist.{s}"].tail - bones[f"ld.grip.{s}"].head).length for s, _ in SIDES])
        out[f] = frame
    return out, miss


def key(arm, act, frames):
    """Grava as poses assadas como chaves do clipe, um quadro por chave, o quatérnio sempre do lado do anterior."""
    arm.animation_data.action = act
    before = {}
    for f, frame in frames.items():
        for name, m in frame.items():
            pb = arm.pose.bones[name]
            pb.matrix_basis = m
            q = pb.rotation_quaternion.copy()
            if name in before and before[name].dot(q) < 0:
                q.negate()
            before[name] = pb.rotation_quaternion = q
            for path in ("rotation_quaternion", "location", "scale"):
                pb.keyframe_insert(path, frame=f)
    if act.name == "attack":
        act["contact"] = CONTACT


def animate(arm):
    """Chaveia a equipe (e, no tiro e na morte, o morteiro todo) sobre os clipes da família."""
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    mine = [name for name in rest if name.startswith(("ld.", "gn.", "fx."))]
    cons = []
    for side, _ in SIDES:
        c = arm.pose.bones[f"ld.wrist.{side}"].constraints.new("IK")
        c.target, c.subtarget, c.chain_count = arm, f"ld.grip.{side}", 2
        cons.append(c)
    acts = [act for act in bpy.data.actions if act.name in CLIPS]
    baked = {act.name: bake(arm, act, rest, mine, cons) for act in acts}
    for (side, _), c in zip(SIDES, cons):
        arm.pose.bones[f"ld.wrist.{side}"].constraints.remove(c)
    for act in acts:
        frames, miss = baked[act.name]
        key(arm, act, frames)
        print(f"HMTM {act.name}: frames={tuple(int(v) for v in act.frame_range)} hand_miss={miss:.3f}", flush=True)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


H.build("hmtm", "vehicle", PALETTE, make, joints(), extras=EXTRAS, keyed=animate)
