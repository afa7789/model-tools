"""Mortar (hmtm): o morteiro da folha (artifacts/model-sheets/refs/hmtm/sheet.jpg, perfil: 0.0038 m por pixel)
sobre um carrinho de quatro rodas de ferro (a folha o desenha em patins; a familia vehicle precisa de rodas).
Os dois anoes da equipe (o ruivo com o projetil e o de capacete com o martelo) ficam parados atras do morteiro, no hull
(o perfil da folha os poe atras do tubo); o tubo, no head, e a peca que ataca.

    blender -b --factory-startup -P tools/blender/units/hmtm.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "iron": 0x73777D, "iron_dk": 0x565A60, "barrel": 0x959BA2, "barrel_dk": 0x6C7077, "gold": 0xB9954F,
    "bore": 0x55585E, "sole": 0x2A2B2F, "jerkin": 0x8A4E30, "jerkin_dk": 0x6A3A24, "red": 0xE23A1C, "wood": 0x6E4A2E,
    "skin": 0xC9937A, "beard": 0x7A4E2C, "apron": 0xC4A06A, "brown": 0x5C3D28, "boot": 0x40281A, "steel": 0x8A8E93,
    "plate": 0x757A80, "white": 0xDEDCD2,
    "khaki": 0x6F7560, "khaki_dk": 0x565A4C, "helmet_lt": 0xB9BEC8,      # o cáqui e o aço claro da raça (hfoo)
}
BREECH, MUZZLE = (0.0, 0.34, -0.42), (0.0, 1.36, 0.52)     # eixo do tubo (y, z), inclinado 47 graus
PIVOT_Y = 0.78
AXLES = (("wheel1", "wheel2", 0.42), ("wheel3", "wheel4", -0.42))
WHEEL_R, WHEEL_X = 0.25, 0.66
RAIL_Y, RAIL_X = 0.28, 0.5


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
    p = along(0.3)
    for s in (-1, 1):                                    # munhoes
        H.frustum("head", "gold", (s * 0.36, p[1], p[2]), (s * 0.5, p[1], p[2]), (0.1, 0.1), (0.12, 0.12), sides=6)
    H.frustum("head", "gold", (0.0, along(0.2)[1] - 0.05, along(0.2)[2]), (0.0, 0.05 + PIVOT_Y - 0.5, 0.0), (0.12, 0.12), (0.1, 0.1), sides=6)


def frame():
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
    x = s * WHEEL_X
    H.wheel(bone, "iron_dk", (x, WHEEL_R, z), WHEEL_R, 0.14, sides=10)
    H.wheel(bone, "iron", (x + s * 0.05, WHEEL_R, z), WHEEL_R * 0.78, 0.06, sides=10)
    H.wheel(bone, "gold", (x + s * 0.09, WHEEL_R, z), 0.07, 0.06, sides=6)


def tower(tone, x, z, pts, sides=5):
    """Pilha de troncos de cone no hull: pts = [(y, rx, rz), ...] centrada em (x, z)."""
    for a, b in zip(pts, pts[1:]):
        H.frustum("hull", tone, (x, a[0], z), (x, b[0], z), a[1:], b[1:], sides=sides)


def boots_legs(cx, cz, leg, gap):
    """Pernas curtas de anão: bota com sola, biqueira em cunha e cano, canela, joelho marcado, coxa mais grossa."""
    for s in (-1, 1):
        x = cx + s * gap
        H.frustum("hull", "sole", (x, 0.045, cz - 0.14), (x, 0.045, cz + 0.36), (0.17, 0.03), (0.14, 0.03), sides=4)      # sola
        H.frustum("hull", "boot", (x, 0.12, cz - 0.1), (x, 0.09, cz + 0.34), (0.16, 0.09), (0.12, 0.05), sides=5)      # biqueira
        tower("boot", x, cz, [(0.05, 0.16, 0.17), (0.2, 0.145, 0.15), (0.3, 0.165, 0.17)])
        tower(leg, x, cz + 0.01, [(0.27, 0.14, 0.14), (0.4, 0.15, 0.155)])
        tower(leg, x, cz + 0.04, [(0.38, 0.165, 0.17), (0.48, 0.155, 0.16)])                                           # joelho
        tower(leg, x, cz, [(0.46, 0.16, 0.16), (0.66, 0.2, 0.19)])


def brodie(cx, cz, y, r):
    """Capacete de aço claro em planos: aba larga caída com a borda um tom abaixo, copa em dois degraus."""
    tower("steel", cx, cz, [(y - 0.025, r * 1.36, r * 1.36), (y, r * 1.3, r * 1.3)], 8)
    tower("helmet_lt", cx, cz, [(y, r * 1.3, r * 1.3), (y + 0.035, r, r)], 8)
    tower("helmet_lt", cx, cz, [(y + 0.035, r, r), (y + 0.13, r * 0.82, r * 0.82), (y + 0.19, r * 0.4, r * 0.4)], 8)


SHELL_Y = 1.98      # o projétil deitado, erguido acima da boca do morteiro (topo do aro em 1,69): o perfil da câmera de partida tem de mostrá-lo solto do tubo


def shell(sx, sz):
    """Projétil deitado: estojo de latão, corpo de ferro, colar claro e ogiva vermelho-alaranjada (o colar claro solta a
    ogiva do disco vermelho de time)."""
    H.frustum("hull", "gold", (sx, SHELL_Y, sz - 0.06), (sx, SHELL_Y, sz + 0.02), (0.11, 0.11), (0.155, 0.155), sides=6)
    H.frustum("hull", "gold", (sx, SHELL_Y, sz + 0.02), (sx, SHELL_Y, sz + 0.24), (0.155, 0.155), (0.15, 0.15), sides=6)   # estojo
    H.frustum("hull", "iron_dk", (sx, SHELL_Y, sz + 0.24), (sx, SHELL_Y, sz + 0.5), (0.15, 0.15), (0.145, 0.145), sides=6)
    H.frustum("hull", "white", (sx, SHELL_Y, sz + 0.48), (sx, SHELL_Y, sz + 0.58), (0.17, 0.17), (0.17, 0.17), sides=6)    # colar claro
    H.frustum("hull", "red", (sx, SHELL_Y, sz + 0.56), (sx, SHELL_Y, sz + 0.92), (0.17, 0.17), (0.03, 0.03), sides=6)    # ogiva 1,3x


def big_dwarf(cx, cz):
    """O tripulante grande, no cáqui da raça e de capacete claro, ergue o projétil deitado acima da boca do morteiro:
    tronco em barril que afina na cintura, braços com cotovelo, as duas mãos fechadas por baixo e pelos lados do projétil."""
    boots_legs(cx, cz, "brown", 0.15)
    tower("apron", cx, cz, [(0.5, 0.3, 0.22), (0.78, 0.37, 0.27), (1.0, 0.32, 0.24)])
    tower("brown", cx, cz, [(0.8, 0.375, 0.275), (0.88, 0.36, 0.265)])                                # cinto
    H.frustum("hull", "gold", (cx, 0.8, cz + 0.27), (cx, 0.88, cz + 0.265), (0.07, 0.02), (0.07, 0.02), sides=4)
    tower("khaki", cx, cz, [(0.95, 0.33, 0.24), (1.18, 0.48, 0.28), (1.3, 0.3, 0.22)])
    for s in (-1, 1):       # alças do avental cruzadas nas costas
        H.frustum("hull", "apron", (cx + s * 0.26, 1.26, cz - 0.22), (cx - s * 0.2, 0.92, cz - 0.27), (0.05, 0.02), (0.05, 0.02), sides=4)
    sx, sz = cx * 0.2, cz + 0.25         # o projétil vai sobre o eixo do tubo, à frente do tripulante
    hz = sz + 0.2
    for s in (-1, 1):       # braços erguidos: ombro, manga cáqui, cotovelo, antebraço nu que afina, mão em volta do projétil
        elbow = (cx + s * 0.3 - 0.12, 1.58, cz + 0.2)
        H.frustum("hull", "khaki", (cx + s * 0.4, 1.18, cz), elbow, (0.18, 0.18), (0.14, 0.14), sides=5)
        H.frustum("hull", "khaki_dk", (elbow[0], elbow[1] - 0.06, elbow[2] - 0.02), (elbow[0], elbow[1] + 0.06, elbow[2] + 0.02), (0.15, 0.15), (0.14, 0.14), sides=5)   # dobra da manga
        H.frustum("hull", "skin", (elbow[0], elbow[1] + 0.02, elbow[2]), (sx + s * 0.14, SHELL_Y - 0.17, hz), (0.13, 0.13), (0.1, 0.1), sides=5)
        H.frustum("hull", "skin", (sx + s * 0.13, SHELL_Y - 0.2, hz), (sx + s * 0.19, SHELL_Y - 0.02, hz), (0.09, 0.14), (0.05, 0.12), sides=4)    # palma e dedos pelo lado
        H.frustum("hull", "skin", (sx + s * 0.17, SHELL_Y - 0.02, hz - 0.1), (sx + s * 0.11, SHELL_Y + 0.13, hz - 0.1), (0.04, 0.045), (0.03, 0.035), sides=4)   # polegar por cima
    shell(sx, sz)
    tower("skin", cx, cz + 0.02, [(1.28, 0.13, 0.13), (1.36, 0.22, 0.2), (1.5, 0.2, 0.2)])
    tower("beard", cx, cz + 0.12, [(1.46, 0.12, 0.08), (1.28, 0.2, 0.1), (1.0, 0.1, 0.04)])
    brodie(cx, cz, 1.44, 0.21)


def kettle(cx, cz, y, r):
    """Chapéu de ferro escuro de copa chata com faixa dourada: outro capacete, para o segundo tripulante não se
    confundir com o primeiro."""
    tower("iron_dk", cx, cz, [(y - 0.02, r * 1.45, r * 1.45), (y + 0.02, r * 1.2, r * 1.2)], 8)
    tower("gold", cx, cz, [(y + 0.02, r * 1.04, r * 1.04), (y + 0.08, r, r)], 8)
    tower("iron", cx, cz, [(y + 0.08, r, r), (y + 0.2, r * 0.8, r * 0.8), (y + 0.23, r * 0.5, r * 0.5)], 8)


def small_dwarf(cx, cz):
    """O segundo tripulante, afastado do primeiro e diferente dele: gibão de couro ferrugem (sem as ombreiras gordas),
    barba branca, chapéu de ferro escuro com faixa dourada, martelo em pé na mão direita."""
    boots_legs(cx, cz, "khaki_dk", 0.13)
    tower("jerkin", cx, cz, [(0.6, 0.27, 0.21), (0.9, 0.36, 0.25), (1.06, 0.3, 0.21)])                # ombro > cintura
    tower("jerkin_dk", cx, cz, [(1.04, 0.31, 0.215), (1.12, 0.17, 0.15)])                             # ombros em rampa
    tower("brown", cx, cz, [(0.62, 0.28, 0.22), (0.7, 0.305, 0.23)])                                   # cinto
    H.frustum("hull", "gold", (cx, 0.62, cz + 0.225), (cx, 0.7, cz + 0.23), (0.06, 0.02), (0.06, 0.02), sides=4)
    for s in (-1, 1):
        x = cx + s * 0.38
        tower("jerkin_dk", x, cz, [(1.06, 0.1, 0.11), (0.98, 0.135, 0.135), (0.84, 0.115, 0.115)])     # manga
        tower("khaki_dk", x, cz + 0.03, [(0.87, 0.125, 0.125), (0.8, 0.115, 0.115)])                   # cotovelo
        tower("skin", x, cz + 0.05, [(0.82, 0.105, 0.105), (0.7, 0.095, 0.095)])
        tower("skin", x, cz + 0.07, [(0.72, 0.1, 0.11), (0.64, 0.125, 0.125), (0.58, 0.1, 0.11)])      # punho fechado
    hx = cx - 0.38
    H.frustum("hull", "wood", (hx, 0.2, cz + 0.08), (hx, 1.5, cz + 0.08), (0.045, 0.045), (0.04, 0.04), sides=4)
    H.frustum("hull", "gold", (hx, 1.5, cz - 0.1), (hx, 1.5, cz + 0.26), (0.13, 0.1), (0.14, 0.1), sides=6)    # cabeça do martelo, facetada
    H.frustum("hull", "steel", (hx, 1.5, cz - 0.03), (hx, 1.5, cz + 0.19), (0.15, 0.115), (0.15, 0.115), sides=6)
    tower("white", cx, cz + 0.1, [(1.05, 0.16, 0.08), (0.9, 0.22, 0.12), (0.7, 0.1, 0.05)])        # barba
    tower("skin", cx, cz + 0.02, [(1.04, 0.12, 0.12), (1.2, 0.17, 0.16)])
    kettle(cx, cz, 1.19, 0.19)


def crew():
    big_dwarf(0.5, -1.1)
    small_dwarf(-0.62, -0.98)


def make():
    frame()
    barrel()
    crew()
    for bl, br, z in AXLES:
        wheel(bl, 1, z * 0.84)
        wheel(br, -1, z * 0.84)


def joints():
    out = {"head": ((0, PIVOT_Y, -0.1), (0, PIVOT_Y, 0.4))}
    for bl, br, z in AXLES:
        out[bl] = ((WHEEL_X - 0.07, WHEEL_R, z * 0.84), (WHEEL_X + 0.07, WHEEL_R, z * 0.84))
        out[br] = ((-WHEEL_X + 0.07, WHEEL_R, z * 0.84), (-WHEEL_X - 0.07, WHEEL_R, z * 0.84))
    return out


H.build("hmtm", "vehicle", PALETTE, make, joints())
