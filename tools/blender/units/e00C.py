"""Ancient Keeper (e00C): medido em artifacts/model-sheets/refs/e00C/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e00C.py -- <out.glb>

Gigante de casca com ombreiras de musgo, máscara de crânio de cervo creme, galhada aberta com uma lanterna verde grande
em cada ponta (peça de topo da lendária). Papel fwd: os dois braços à frente, seiva verde na mão direita (arremesso).
Pernas-raiz: thigh/shin/foot do biped.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # casca castanha, musgo nos ombros, máscara e galhada em osso-creme (topo claro), lanternas verde vivo
    "bark": 0x5A4234, "bark_lt": 0x77594A, "bark_dk": 0x3E2C24, "moss": 0x6E7E3E, "moss_dk": 0x4C5830,
    "glow": 0x5CF03C, "glow_lt": 0xC8FFA0, "bone": 0xEADFC2, "bone_dk": 0xB8A988, "socket": 0x3A2A22,
    "antler": 0xD8C8A0, "antler_dk": 0xB09C74, "wood": 0x4A3628,
}

HIP, KNEE, ANKLE, LEG_X = 0.9, 0.5, 0.14, 0.25
WAIST, NECK = 1.3, 2.15
# pose do papel (fwd): os dois braços dobrados à frente, punhos adiante do peito
SH, EL, WR = (0.8, 2.0, 0.0), (0.94, 1.5, 0.06), (0.78, 1.52, 0.74)      # cotovelo junto ao corpo, punho à frente
TIPX, TIPY, TIPZ = 1.28, 2.98, -0.34     # ponta da galhada: a lanterna pende dela (o topo da caixa não sobe)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "bone", (0, 2.04, 0.2), (0, 2.52, 0.2), (0.23, 0.29), (0.2, 0.24), sides=6)             # máscara de crânio
    H.chain("head", "bone", [(0, 2.32, 0.3), (0, 2.22, 0.46), (0, 2.1, 0.66)], [(0.2, 0.19), (0.16, 0.15), (0.09, 0.08)], sides=6)
    H.frustum("head", "bone_dk", (0, 2.04, 0.34), (0, 1.98, 0.6), (0.12, 0.05), (0.07, 0.04), sides=4)        # mandíbula
    for s in (-1, 1):
        H.frustum("head", "socket", (s * 0.11, 2.36, 0.4), (s * 0.12, 2.32, 0.5), (0.06, 0.06), (0.045, 0.04), sides=4)   # órbita em cunha
        H.frustum("head", "bone_dk", (s * 0.2, 2.46, 0.3), (s * 0.06, 2.4, 0.46), (0.08, 0.04), (0.05, 0.03), sides=4)    # arco da órbita


def antlers():
    """Galhada 1,3x mais aberta, viga grossa, dois esgalhos por lado e uma lanterna verde 2,5x em cada ponta de fora."""
    for s in (-1, 1):
        beam = [(0.1, 2.44, 0.15), (0.5, 2.68, 0.06), (0.9, 2.9, -0.02), (TIPX, TIPY + 0.1, TIPZ)]
        H.chain("head", "antler", [(s * x, y, z) for x, y, z in beam], [(0.14, 0.14), (0.13, 0.13), (0.11, 0.11), (0.08, 0.08)], sides=4)
        H.chain("head", "antler_dk", [(s * 0.5, 2.68, 0.06), (s * 0.5, 3.12, 0.3)], [(0.1, 0.1), (0.05, 0.05)], sides=4)
        H.chain("head", "antler_dk", [(s * 0.9, 2.9, -0.02), (s * 0.82, 3.16, -0.4)], [(0.1, 0.1), (0.05, 0.05)], sides=4)
        x = s * TIPX
        H.frustum("head", "wood", (x, 2.86, TIPZ), (x, 2.98, TIPZ), (0.26, 0.26), (0.1, 0.1), sides=6)           # tampa
        H.frustum("head", "glow", (x, 2.36, TIPZ), (x, 2.88, TIPZ), (0.2, 0.2), (0.25, 0.25), sides=6)          # lanterna
        H.frustum("head", "glow_lt", (x, 2.5, TIPZ), (x, 2.74, TIPZ), (0.255, 0.255), (0.265, 0.265), sides=6)  # faixa clara
        H.frustum("head", "wood", (x, 2.26, TIPZ), (x, 2.38, TIPZ), (0.12, 0.12), (0.22, 0.22), sides=6)        # fundo


def torso():
    H.frustum("pelvis", "bark", (0, 0.8, 0), (0, WAIST + 0.05, 0), (0.42, 0.3), (0.46, 0.33), sides=8)
    H.frustum("spine", "bark", (0, WAIST, -0.04), (0, 1.85, -0.04), (0.5, 0.35), (0.8, 0.42), sides=8)
    H.frustum("spine", "bark_lt", (0, 1.85, -0.04), (0, 2.18, -0.02), (0.8, 0.42), (0.5, 0.32), sides=8)
    H.frustum("spine", "bark", (0, 2.1, 0.0), (0, 2.32, 0.2), (0.22, 0.22), (0.17, 0.17), sides=6)                   # pescoço
    H.frustum("spine", "glow", (0, 1.25, 0.3), (0, 1.9, 0.38), (0.1, 0.05), (0.16, 0.05), sides=4)                   # seiva no peito
    H.frustum("spine", "moss", (0, 1.5, -0.42), (0, 2.02, -0.44), (0.24, 0.07), (0.44, 0.09), sides=6)              # manto de musgo em leque
    H.frustum("spine", "moss_dk", (0, 1.16, -0.36), (0, 1.52, -0.42), (0.1, 0.05), (0.26, 0.07), sides=6)
    for x, z in ((-0.36, 0.34), (0.38, 0.33)):                                                                   # sulcos da casca no peito
        H.frustum("spine", "bark_dk", (x * 0.8, 1.36, z * 0.86), (x * 1.3, 1.84, z), (0.06, 0.05), (0.04, 0.04), sides=4)
    H.frustum("pelvis", "moss_dk", (0, WAIST - 0.1, 0), (0, WAIST + 0.04, 0), (0.48, 0.35), (0.5, 0.36), sides=8)    # cinta de musgo


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = ((s * x, y, z) for x, y, z in (SH, EL, WR))
    H.frustum(a, "moss", (s * 0.6, 2.26, 0), (s * 0.94, 1.94, 0), (0.24, 0.38), (0.3, 0.4), sides=6)                   # ombreira
    P.limb(a, "bark", (sh[0], sh[1] + 0.05, 0), el, (0.28, 0.27), (0.22, 0.22), sides=8)                             # galho grosso que afina (era 0,33: largo como o tronco)
    P.cap(f, "bark_lt", el, 0.19, front=(s * 0.7, 0, -0.7))                                                         # nó do cotovelo
    P.limb(f, "bark", el, lerp(el, wr, 0.9), (0.22, 0.22), (0.21, 0.2), swell=1.22, at=0.35, sides=8)
    H.frustum(f, "moss", lerp(el, wr, 0.32), lerp(el, wr, 0.62), (0.28, 0.27), (0.27, 0.26), sides=8)                  # braçadeira
    hand = lerp(el, wr, 1.2)
    if side == "L":
        P.fist(f, "bark_lt", hand, (1, 0, 0), 0.22, knuckles=(0, 0, 1))                                             # punho de madeira fechado
    else:
        P.mitten(f, "bark_lt", lerp(el, wr, 0.95), lerp(el, wr, 1.62), 0.22, thumb=(0, 1, 0), curl=0.14)              # mão aberta sob a seiva


def sap():
    """Bola de seiva verde na mão direita: o que ela arremessa."""
    c = lerp(tuple(-x if i == 0 else x for i, x in enumerate(EL)), (-WR[0], WR[1], WR[2]), 1.6)
    H.frustum("forearm.R", "glow", (c[0], c[1] + 0.06, c[2] - 0.04), (c[0], c[1] + 0.3, c[2] - 0.04), (0.16, 0.16), (0.26, 0.26), sides=6)
    H.frustum("forearm.R", "glow_lt", (c[0], c[1] + 0.3, c[2] - 0.04), (c[0], c[1] + 0.48, c[2] - 0.04), (0.26, 0.26), (0.1, 0.1), sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        P.limb(f"thigh.{side}", "bark", (x, HIP + 0.08, -0.02), (x, KNEE + 0.06, -0.03), (0.26, 0.27), (0.2, 0.2))
        H.chain(f"shin.{side}", "bark_dk", [(x, KNEE + 0.14, -0.03), (x, 0.26, -0.03), (x, 0.03, -0.03)],
                [(0.19, 0.19), (0.18, 0.18), (0.28, 0.27)], sides=6)                                                 # canela que abre em raiz
        P.cap(f"shin.{side}", "moss_dk", (x, KNEE + 0.06, 0.1), 0.17)                                               # nó de musgo no joelho
        for dx, dz in ((s * 0.3, 0.12), (-s * 0.12, 0.44), (s * 0.14, 0.4), (s * 0.2, -0.3)):                          # raízes abertas
            H.chain(f"foot.{side}", "bark_dk", [(x, 0.16, 0), (x + dx * 0.6, 0.1, dz * 0.6), (x + dx, 0.04, dz)],
                    [(0.12, 0.1), (0.09, 0.07), (0.03, 0.025)], sides=4)
    H.panel("pelvis", "bark_lt", [(0.28, 0.95, -0.3), (-0.28, 0.95, -0.3), (-0.2, 0.7, -0.34), (0.2, 0.7, -0.34)], thickness=0.06)


def make():
    head()
    antlers()
    torso()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
    sap()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, -0.04), (0, NECK, 0)),
           "head": ((0, NECK, 0.05), (0, 2.55, 0.25))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, -0.03))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, -0.03), (s * LEG_X, ANKLE, -0.03))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.03), (s * LEG_X, 0.06, 0.5))
    return out


H.build("e00C", "biped", PALETTE, make, joints())
