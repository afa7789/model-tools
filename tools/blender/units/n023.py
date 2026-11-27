"""Master Archer (n023): medido em artifacts/model-sheets/refs/n023/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n023.py -- <out.glb>

Arco de 2,5 m na mao ESQUERDA (osso forearm.L), deitado ao longo de z e atravessado no punho, como e003/e004: com
pecas rigidas por osso um arco de pe ao longo do antebraco so fica de pe com o antebraco pendurado, nunca com o braco
estendido para o alvo; atravessado no punho ele fica de pe quando o braco aponta. Luneta dourada presa ao arco,
tablet no antebraco direito, aljava inclinada e garrafa nas costas. Elfo esguio: tronco estreito, bracos finos,
pernas longas.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    # cor de topo: capuz, lenco e arco DOURADOS (o separador do n022, que e teal claro sobre marinho); sem preto chapado
    "teal": 0x358F92, "scarf": 0xE0AE2C, "skirt": 0x2B4245, "pants": 0x5A6B66, "boot": 0x47575A,
    "sash": 0xB5BDB5, "wrap": 0xDDE3D8, "bow": 0xE8B830, "bow_dk": 0x8A5A22, "gold": 0xC49A3A,
    "skin": 0xB79088, "mask": 0xE6E8DA, "hood": 0xF0C23A, "neck": 0x2E4447, "lens": 0x35E0F0, "black": 0x2A3D40,
    "quiver": 0x33484A, "arrow": 0xC9A04A, "bottle": 0xDDE5D6, "cork": 0x8A6040, "tablet": 0xD0DBCB,
    "frame": 0x707B78, "string": 0xE6E8E2, "sleeve": 0x6CC4BE,
}

SH_X, SH_Y, EL_X, EL_Y, WR_X, WR_Y = 0.4, 2.08, 0.53, 1.70, 0.56, 1.40     # cotovelo para fora: o braço colado sumia no tronco
GRIP_X, GRIP_Y, GRIP_Z = 0.56, 1.26, 0.06
WR_R = (-0.5, 1.5, 0.3)      # antebraço direito dobrado à frente com o tablet: pendurado ficava atrás do arco e do tronco      # a mao esquerda fecha no cabo do arco, debaixo do cotovelo
LEG_X, HIP, KNEE, ANKLE = 0.18, 1.18, 0.56, 0.1


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "hood", (0, 2.16, -0.03), (0, 2.62, -0.03), (0.16, 0.16), (0.17, 0.18), sides=8)
    H.frustum("head", "hood", (0, 2.62, -0.03), (0, 2.76, -0.03), (0.17, 0.18), (0.09, 0.1), sides=8)
    H.frustum("head", "mask", (0, 2.27, 0.17), (0, 2.5, 0.18), (0.12, 0.1), (0.14, 0.1), sides=6)      # mascara oval
    H.frustum("head", "mask", (0, 2.5, 0.18), (0, 2.72, 0.14), (0.14, 0.1), (0.1, 0.08), sides=6)
    H.frustum("head", "gold", (0.08, 2.5, 0.27), (0.08, 2.5, 0.33), (0.08, 0.08), (0.08, 0.08), sides=8)    # monoculo
    H.frustum("head", "lens", (0.08, 2.5, 0.33), (0.08, 2.5, 0.355), (0.055, 0.055), (0.055, 0.055), sides=8)
    H.box("head", "black", (-0.07, 2.5, 0.285), (0.1, 0.05, 0.03))
    for s in (-1, 1):       # orelhas longas de elfo
        H.chain("head", "skin", [(s * 0.12, 2.46, 0.0), (s * 0.27, 2.58, -0.02), (s * 0.4, 2.67, -0.04)],
                [(0.07, 0.03), (0.05, 0.02), (0.008, 0.008)], sides=4)


def torso():
    H.frustum("spine", "teal", (0, 1.5, 0), (0, 2.0, 0), (0.24, 0.19), (0.35, 0.23), sides=8)
    H.frustum("spine", "teal", (0, 2.0, 0), (0, 2.18, 0), (0.35, 0.23), (0.24, 0.19), sides=8)
    H.frustum("spine", "scarf", (0, 2.06, -0.02), (0, 2.4, -0.02), (0.34, 0.27), (0.27, 0.23), sides=6)      # lenco dourado
    H.frustum("spine", "scarf", (0, 2.3, -0.24), (0, 1.75, -0.36), (0.15, 0.07), (0.09, 0.05), sides=4)        # ponta do lenco
    H.frustum("spine", "neck", (0, 2.08, 0.02), (0, 2.34, 0.02), (0.18, 0.18), (0.16, 0.16), sides=6)          # pescoco
    H.frustum("spine", "black", (0, 1.68, 0.19), (0, 2.1, 0.22), (0.06, 0.04), (0.11, 0.04), sides=4)          # peito escuro no V da jaqueta
    H.frustum("pelvis", "sash", (0, 1.42, 0), (0, 1.64, 0), (0.27, 0.22), (0.25, 0.2), sides=8)          # faixa
    H.frustum("pelvis", "pants", (0, 1.0, 0), (0, 1.3, 0), (0.3, 0.24), (0.28, 0.22), sides=8)


def hem(p):
    return {"pelvis": 1.0} if p[1] > 1.0 else {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def skirt():
    H.frustum("pelvis", "skirt", (0, 1.1, -0.03), (0, 1.58, 0), (0.34, 0.27), (0.27, 0.21), sides=8)
    mid = H.frustum("pelvis", "skirt", (0, 0.8, -0.05), (0, 1.1, -0.03), (0.41, 0.33), (0.34, 0.27), sides=8)
    low = H.frustum("pelvis", "skirt", (0, 0.58, -0.08), (0, 0.84, -0.05), (0.46, 0.38), (0.41, 0.33), sides=8)
    tail = H.frustum("pelvis", "skirt", (0, 0.92, -0.24), (0, 0.38, -0.32), (0.36, 0.26), (0.12, 0.09), sides=4)   # ponta longa atras
    tip = H.frustum("pelvis", "skirt", (0, 0.9, 0.2), (0, 0.5, 0.24), (0.28, 0.17), (0.09, 0.07), sides=4)        # ponta curta na frente
    for piece in (mid, low, tail, tip):
        H.soft(piece, hem)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        P.limb(f"thigh.{side}", "pants", (x, HIP + 0.02, 0), (x, KNEE, 0.02), (0.15, 0.16), (0.12, 0.13))
        P.cap(f"shin.{side}", "pants", (x, KNEE, 0.04), 0.115)
        P.limb(f"shin.{side}", "wrap", (x, KNEE + 0.02, 0.02), (x, ANKLE, 0), (0.135, 0.145), (0.105, 0.115), at=0.3)   # faixas claras
        H.frustum(f"shin.{side}", "boot", (x, 0.3, 0.008), (x, 0.4, 0.012), (0.125, 0.135), (0.135, 0.145), sides=6)
        boot(f"foot.{side}", x)


def boot(f, x):
    """Bota com sola, salto e bico em cunha, a sola no chao (y 0): a altura do modelo nao muda."""
    H.frustum(f, "skirt", (x, 0.045, -0.14), (x, 0.045, 0.44), (0.15, 0.045), (0.115, 0.035), sides=4)       # sola
    H.frustum(f, "boot", (x, 0.07, -0.03), (x, 0.22, -0.02), (0.14, 0.16), (0.12, 0.13), sides=6)            # salto e tornozelo
    H.chain(f, "boot", [(x, 0.18, 0.08), (x, 0.14, 0.27), (x, 0.13, 0.43)], [(0.13, 0.12), (0.128, 0.09), (0.085, 0.055)], sides=6)


def arm(s, side):
    """Braco pendurado: manga em teal claro (a teal do tronco fundia o braço no corpo), bracadeira dourada longa."""
    f, el = f"forearm.{side}", (s * EL_X, EL_Y, 0)
    wr = (s * WR_X, WR_Y, 0) if side == "L" else WR_R
    P.limb(f"arm.{side}", "sleeve", (s * SH_X, SH_Y + 0.05, 0), el, (0.15, 0.16), (0.125, 0.13))
    H.frustum(f, "sleeve", lerp(el, wr, 0.06), lerp(el, wr, 0.33), (0.13, 0.135), (0.13, 0.135), sides=6)
    H.frustum(f, "gold", lerp(el, wr, 0.33), wr, (0.12, 0.125), (0.1, 0.105), sides=6)
    H.frustum(f, "frame", lerp(el, wr, 0.6), lerp(el, wr, 0.8), (0.13, 0.135), (0.125, 0.13), sides=6)


def hands():
    x, y, z = WR_R
    P.mitten("forearm.R", "skin", WR_R, (x + 0.02, y - 0.05, z + 0.22), 0.095, thumb=(0, 1, 0), curl=0.03)
    H.frustum("forearm.R", "frame", (x - 0.02, y + 0.1, z - 0.3), (x - 0.02, y + 0.16, z + 0.14), (0.2, 0.035), (0.18, 0.035), sides=4)   # tablet no antebraço
    H.frustum("forearm.R", "tablet", (x - 0.02, y + 0.13, z - 0.27), (x - 0.02, y + 0.19, z + 0.11), (0.16, 0.02), (0.14, 0.02), sides=4)
    H.frustum("forearm.L", "skin", (WR_X, WR_Y, 0.02), (GRIP_X, GRIP_Y + 0.06, GRIP_Z - 0.01), (0.08, 0.085), (0.09, 0.09), sides=6)
    P.fist("forearm.L", "skin", (GRIP_X, GRIP_Y + 0.02, GRIP_Z), (0, 0, 1), 0.11, knuckles=(0, -1, 0))


# o arco deitado e nivelado ao lado do quadril cruzava a silhueta do tronco no perfil (lia como atravessado no corpo):
# a ponta da frente sobe PITCH graus em torno do cabo. Abaixo de 30: acima disso rig_strike (UPRIGHT) le o arco como
# levado em pe ao longo do antebraco e troca o disparo pelo de antebraco pendurado.
PITCH = 22.0


def tilt(p):
    return H.lifted(p, (GRIP_Y, GRIP_Z), PITCH)


def bow():
    """Arco de 2,5 m atravessado no punho, levado ao lado do corpo com a ponta da frente erguida (PITCH; medido deitado
    ao longo de z e girado no cabo por `tilt`): as pontas curvam para o lado da corda (vira para o arqueiro quando o
    braco aponta para o alvo); a luneta por fora, junto do cabo."""
    x, y = GRIP_X, GRIP_Y

    def chain(bone, tone, points, radii, sides):
        H.chain(bone, tone, [tilt(p) for p in points], radii, sides=sides)

    def frustum(bone, tone, a, b, ra, rb, sides):
        H.frustum(bone, tone, tilt(a), tilt(b), ra, rb, sides=sides)

    pts = [(x, y + 0.12, 1.3), (x, y + 0.24, 1.12), (x, y + 0.1, 0.8), (x, y + 0.02, 0.4), (x, y, GRIP_Z + 0.14),
           (x, y, GRIP_Z - 0.14), (x, y + 0.02, -0.3), (x, y + 0.1, -0.7), (x, y + 0.24, -1.02), (x, y + 0.12, -1.2)]
    rad = [(0.07, 0.06), (0.09, 0.08), (0.11, 0.1), (0.13, 0.12), (0.13, 0.12),
           (0.13, 0.12), (0.13, 0.12), (0.11, 0.1), (0.09, 0.08), (0.07, 0.06)]       # 2x mais grosso, pontas recurvadas
    chain("forearm.L", "bow", pts, rad, sides=4)
    frustum("forearm.L", "bow_dk", (x, y, GRIP_Z + 0.16), (x, y, GRIP_Z - 0.16), (0.135, 0.125), (0.135, 0.125), sides=6)     # cabo
    frustum("forearm.L", "string", (x, y + 0.26, 1.12), (x, y + 0.26, -1.02), (0.02, 0.02), (0.02, 0.02), sides=4)
    # luneta de tres tubos presa ao arco, por fora
    sx, z0 = x + 0.2, GRIP_Z - 0.38
    chain("forearm.L", "gold", [(sx, y, z0), (sx, y, z0 + 0.3), (sx, y, z0 + 0.6), (sx, y, z0 + 0.88)],
            [(0.07, 0.07), (0.05, 0.05), (0.07, 0.07), (0.05, 0.05)], sides=6)
    for z in (z0 + 0.28, z0 + 0.62):
        frustum("forearm.L", "gold", (sx, y, z - 0.05), (sx, y, z + 0.05), (0.09, 0.09), (0.09, 0.09), sides=6)
    frustum("forearm.L", "frame", (x + 0.02, y, GRIP_Z + 0.2), (sx, y, GRIP_Z + 0.2), (0.03, 0.03), (0.03, 0.03), sides=4)


def back_gear():
    z = -0.28
    H.frustum("spine", "quiver", (0.2, 1.35, z), (-0.27, 2.2, z), (0.12, 0.11), (0.13, 0.12), sides=4)       # aljava
    for i, x in enumerate((-0.18, -0.29, -0.4)):
        H.frustum("spine", "arrow", (x, 2.2, z), (x - 0.04, 2.55 + 0.04 * i, z), (0.02, 0.02), (0.075, 0.075), sides=6)
    H.frustum("spine", "bottle", (0.22, 1.62, z - 0.02), (0.22, 1.9, z - 0.02), (0.1, 0.1), (0.075, 0.075), sides=6)
    H.frustum("spine", "bottle", (0.22, 1.9, z - 0.02), (0.22, 2.04, z - 0.02), (0.05, 0.05), (0.04, 0.04), sides=6)
    H.frustum("spine", "cork", (0.22, 2.04, z - 0.02), (0.22, 2.12, z - 0.02), (0.045, 0.045), (0.05, 0.05), sides=6)


# a flecha na mao da corda (osso proprio): pende com o antebraco direito, deita no alvo quando ele puxa a corda, sai
# no disparo (hand_unit._thrown: o jogo larga o projetil nesse quadro) e so ha outra na mao quando o braco volta a pender (H.NEXT_ARROW)
ARROW = H.arrow_bone("forearm.R", WR_R, (WR_R[0] + EL_X, WR_R[1] - EL_Y, WR_R[2]))


def make():
    H.arrow(ARROW, "frame", "gold", "arrow")
    head()
    torso()
    skirt()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
    hands()
    bow()
    back_gear()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * WR_X, WR_Y, 0) if side == "L" else WR_R)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.55))
    return out


# a haste aponta para a ponta da FRENTE (fora, frente, cima): a medida da malha pode tomar a ponta de tras
H.build("n023", "biped", PALETTE, make, joints(), extras=[ARROW], thrown="arrow", again=H.NEXT_ARROW,
        hand=f"L:0,{1.24 * math.cos(math.radians(PITCH)):.2f},{1.24 * math.sin(math.radians(PITCH)):.2f}")
