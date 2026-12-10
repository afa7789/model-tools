"""Tanque Infernal (n01E, familia vehicle), padrao de geometria v2.

    UNIT_SCRIPT=tools/v2/units/n01E.py OUT_ID=n01E-v2 tools/blender/hand_review.sh n01E vehicle

Mesma identidade do original (tools/blender/units/n01E.py): canhao do inferno de casca carvao-vinho com mascara de
olhos verdes, cano de ferro no osso head com a boca numa caveira de demonio laranja-brasa de chifres, segundo cano
curto ao lado, duas rodas grandes douradas, placa alta escura de borda vermelha atras, chifres e presas de osso.
Juntas, constantes e a chamada H.build sao as do original.

Evolucao da Maquina Infernal (n01F, tools/v2/units/n01F.py): a mesma maquina na mesma construcao (casco ovoide numa
pele unica com duas cintas, mascara em casco de pontos com os mesmos olhos rasgados e a joia, rodas torneadas com cruz
de ferro, cubo e espigao, chifres e garras de osso em peles curvas com no, placa de popa em perfil chanfrado, cano
torneado em trechos largos). O que a faz a forma senior: casco mais longo e mais alto ja queimado em carvao, a boca do
cano virou caveira de brasa com chifres, um segundo cano, quatro presas e a placa de popa alta.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "char_lt": 0x5C434E, "char": 0x43303A, "char_dk": 0x2C2028, "iron_lt": 0x988489, "iron": 0x6E5A62, "iron_dk": 0x4C3C44,
    "gold_lt": 0xF0B83A, "gold": 0xD49A2A, "gold_dk": 0xA06E1C, "bone": 0xEADFC8, "bone_dk": 0xBFB296, "green": 0x39F03A,
    "spoke": 0x8A827C, "ember_hi": 0xFF9628, "ember": 0xFF7A18, "ember_lt": 0xFFB23A, "ember_dk": 0xC2501A, "red": 0xC62A22,
    "bore": 0x2A1A1E,
}
CHAR = ("char_lt", "char", "char_dk")
IRON = ("iron_lt", "iron", "iron_dk")
BONE = ("bone", "bone", "bone_dk")
EMBER = ("ember_hi", "ember", "ember_dk")
HORN = ("ember_lt", "ember_lt", "ember")

WHEEL_R, WHEEL_X, WHEEL_Y = 0.56, 0.76, 0.56
BREECH, MUZZLE = (0, 1.16, -0.34), (0, 1.68, 1.02)
AIM = (0.0, 0.357, 0.934)       # direcao do cano
LENGTH = 1.456                  # BREECH -> MUZZLE

BODY_Y = 0.66
# casco: t = z, "front" = dorso (para cima), "back" = barriga
SHELL = S.body([(-0.64, 0.26, 0.28, 0.26), (-0.56, 0.46, 0.46, 0.42), (-0.12, 0.62, 0.58, 0.54), (0.36, 0.63, 0.6, 0.54),
                (0.8, 0.54, 0.5, 0.46), (0.98, 0.3, 0.28, 0.26), (1.04, 0.12, 0.1, 0.1)],
               origin=(0, BODY_Y, 0), along=Z, side=X, front=(0, 1, 0))


def along(p, t, dx=0.0, dy=0.0):
    return (p[0] + dx, p[1] + AIM[1] * t + dy, p[2] + AIM[2] * t)


def at(m):
    """Metros a partir da boca -> posicao de torno no eixo BREECH -> MUZZLE."""
    return 1 + m / LENGTH


def body():
    S.loft("hull", CHAR, [SHELL(t) for t in (-0.64, -0.56, -0.12, 0.36, 0.8, 0.98, 1.04)], sides=12, **SHELL.frame)
    S.belt("hull", "iron_dk", SHELL, -0.42, -0.2, lift=0.045)
    S.belt("hull", "iron_dk", SHELL, 0.36, 0.58, lift=0.045)
    # berco do cano no dorso
    S.hull("hull", "iron_dk", [(s * x, y, z) for s in (-1, 1) for x, y, z in
                               ((0.4, 1.1, -0.5), (0.4, 1.12, 0.1), (0.3, 1.36, -0.44), (0.3, 1.4, 0.0))])


def mask():
    """Mascara da proa, a da n01F levada a frente do casco mais longo: casco de pontos com testa, macas e queixo em
    ponta, dois olhos verdes rasgados e a joia no queixo."""
    def fwd(p, d=0.0):
        return (p[0], p[1] - 0.04, p[2] + 0.3 - d)
    pts = [fwd((s * x, y, z)) for s in (-1, 1) for x, y, z in
           ((0.2, 1.2, 0.3), (0.54, 0.92, 0.3), (0.52, 0.5, 0.3), (0.26, 0.26, 0.32), (0.32, 0.92, 0.62), (0.3, 0.5, 0.64),
            (0.12, 1.02, 0.66), (0.1, 0.36, 0.7))] + [fwd((0, 0.56, 0.86)), fwd((0, 0.84, 0.8))]
    S.hull("hull", ("char", "char_dk", "char_dk"), pts)
    eye = ((0.07, 0.71, 0.88), (0.07, 0.88, 0.84), (0.4, 1.03, 0.65), (0.46, 0.9, 0.6), (0.26, 0.75, 0.75))
    for s in (-1, 1):
        S.hull("hull", "green", [fwd((s * x, y, z), d) for x, y, z in eye for d in (0, 0.25)])
    S.hull("hull", "green", [fwd(p) for p in ((0.1, 0.62, 0.84), (-0.1, 0.62, 0.84), (0.13, 0.52, 0.82), (-0.13, 0.52, 0.82),
                                              (0.06, 0.36, 0.74), (-0.06, 0.36, 0.74), (0, 0.52, 0.9), (0, 0.5, 0.6))])


def plate():
    """Placa alta de popa: perfil de cantos cortados, borda vermelha fina e painel escuro a frente e atras."""
    edge = [(-0.42, 0.3), (0.42, 0.3), (0.42, 1.74), (0.28, 1.92), (-0.28, 1.92), (-0.42, 1.74)]
    inner = [(-0.36, 0.36), (0.36, 0.36), (0.36, 1.71), (0.25, 1.86), (-0.25, 1.86), (-0.36, 1.71)]
    S.profile("hull", "red", edge, 0.09, origin=(0, 0, -0.64), u=X, v=(0, 1, 0), bevel=0.02)
    S.profile("hull", "char_dk", inner, 0.16, origin=(0, 0, -0.64), u=X, v=(0, 1, 0), bevel=0.02)


def wheels():
    S.lathe("hull", "char_dk", (-WHEEL_X, WHEEL_Y, 0), (WHEEL_X, WHEEL_Y, 0), [(0.09, 0), (0.09, 1)], sides=6)
    for s in (-1, 1):
        bone = "wheel1" if s > 0 else "wheel2"
        a, b = (s * (WHEEL_X - 0.1), WHEEL_Y, 0), (s * (WHEEL_X + 0.1), WHEEL_Y, 0)
        r = WHEEL_R
        S.lathe(bone, "gold", a, b, [(r * 0.8, 0), (r, 0.2), (r, 0.8), (r * 0.82, 1)], sides=12)            # aro
        S.lathe(bone, "char_dk", a, b, [(r * 0.7, 0.9), (r * 0.7, 1.06), (r * 0.5, 1.1)], sides=12)        # face
        out = s * (WHEEL_X + 0.13)
        for k in range(2):                                                                                  # cruz de ferro
            t = k * math.pi / 2 + 0.5
            run, across = (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t))
            S.box(bone, "spoke", (out, WHEEL_Y, 0), (0.06, r * 1.5, 0.13), bevel=0, axes=(X, run, across))
        S.lathe(bone, "gold_dk", (out, WHEEL_Y, 0), (out + s * 0.08, WHEEL_Y, 0), [(0.2, 0), (0.17, 1)], sides=6)    # cubo
        S.loft(bone, "bone", [((out + s * 0.06, WHEEL_Y, 0), 0.11), ((out + s * 0.1, WHEEL_Y, 0), 0.08),
                              ((s * 1.04, WHEEL_Y, 0), 0.0)], sides=6)                                       # espigao
        S.box(bone, "ember", (out, WHEEL_Y + 0.4, 0.0), (0.09, 0.15, 0.15), bevel=0.02)                      # pino: mostra o giro


def cannon():
    """Cano no osso head: culatra arredondada, cinta grossa escura, dois trechos de ferro; a boca e a caveira."""
    a, b = BREECH, MUZZLE
    S.lathe("head", "char_dk", a, b, [(0.0, 0.0), (0.2, 0.015), (0.31, 0.05), (0.31, 0.1), (0.27, 0.12)], sides=10)
    S.lathe("head", IRON, a, b, [(0.275, 0.1), (0.265, 0.22)], sides=10)
    S.lathe("head", "iron_dk", a, b, [(0.26, 0.2), (0.32, 0.225), (0.32, 0.37), (0.26, 0.395)], sides=10)      # cinta grossa
    S.lathe("head", IRON, a, b, [(0.26, 0.38), (0.235, at(-0.3))], sides=10)
    # segundo cano curto ao lado (x +), um pouco acima para aparecer dos dois lados
    p, q = along(BREECH, 0.42, 0.37, 0.14), along(BREECH, 1.12, 0.37, 0.14)
    S.lathe("head", IRON, p, q, [(0.0, -0.04), (0.17, 0.0), (0.17, 0.16), (0.14, 0.2), (0.13, 0.86)], sides=8)
    S.lathe("head", "ember", p, q, [(0.13, 0.82), (0.19, 0.88), (0.2, 1.0), (0.17, 1.04)], sides=8)
    S.lathe("head", "bore", p, q, [(0.125, 1.0), (0.125, 1.046)], sides=8)
    up = (0, AIM[2], -AIM[1])
    S.box("head", "char_dk", along(p, 0.24, -0.16, -0.06), (0.3, 0.24, 0.26), bevel=0.04, axes=(X, up, AIM))   # bracadeira


def skull():
    """Proa: caveira de demonio em laranja-brasa em volta da boca do canhao; a boca da caveira e a boca do cano, um
    aro aberto em volta da alma escura recuada."""
    S.lathe("head", EMBER, BREECH, MUZZLE, [(0.25, at(-0.38)), (0.38, at(-0.28)), (0.43, at(-0.06))], sides=8)   # cranio
    S.ring("head", EMBER, along(MUZZLE, 0.02), AIM, 0.22, 0.1, segments=8, phase=0.5,
           outline=[(0, -0.1), (0.21, -0.1), (0.2, 0.02), (0.13, 0.13), (0.03, 0.13), (0, 0.09)])            # aro da boca
    S.lathe("head", "bore", along(MUZZLE, -0.1), along(MUZZLE, -0.03), [(0.24, 0), (0.24, 1)], sides=8)       # alma
    S.hull("head", "ember_dk", [along(MUZZLE, t, s * x, dy) for s in (-1, 1) for t, x, dy in
                                ((-0.2, 0.3, -0.24), (-0.2, 0.22, -0.4), (0.12, 0.28, -0.3), (0.44, 0.15, -0.36),
                                 (0.44, 0.11, -0.5), (0.04, 0.22, -0.48))])                                  # mandibula
    for s in (-1, 1):
        S.hull("head", "char_dk", [along(MUZZLE, t, s * x, dy) for t, x, dy in
                                   ((-0.26, 0.08, 0.3), (-0.26, 0.26, 0.24), (-0.04, 0.06, 0.38), (-0.04, 0.3, 0.3),
                                    (-0.24, 0.1, 0.42), (-0.06, 0.22, 0.47), (-0.02, 0.1, 0.2), (-0.02, 0.3, 0.14))])   # orbita
        S.loft("head", HORN, [(along(MUZZLE, -0.14, s * 0.3, 0.18), 0.17), (along(MUZZLE, -0.26, s * 0.62, 0.34), 0.14),
                              (along(MUZZLE, -0.25, s * 0.8, 0.46), 0.09), (along(MUZZLE, -0.2, s * 0.86, 0.58), 0.0)],
               sides=6)                                                                                    # chifre
        S.loft("head", "bone", [(along(MUZZLE, 0.06, s * 0.22, -0.2), 0.09), (along(MUZZLE, 0.14, s * 0.24, -0.36), 0.07),
                                (along(MUZZLE, 0.22, s * 0.25, -0.56), 0.0)], sides=5)                      # dente


def horns():
    """Chifres de osso do casco, com no escuro na base, e um espigao grande de cada lado atras deles."""
    for s in (-1, 1):
        S.loft("hull", BONE, [((s * 0.46, 1.0, 0.3), 0.17), ((s * 0.7, 1.22, 0.29), 0.15), ((s * 0.82, 1.5, 0.26), 0.1),
                              ((s * 0.74, 1.84, 0.2), 0.0)], sides=6)
        S.hull("hull", "iron_dk", S.ball((s * 0.48, 1.02, 0.3), (0.22, 0.12, 0.22), n=12, axis=(s * 0.7, 0.7, 0)))
        S.loft("hull", BONE, [((s * 0.4, 1.0, -0.14), 0.14), ((s * 0.5, 1.22, -0.18), 0.11), ((s * 0.54, 1.5, -0.26), 0.0)],
               sides=6)


def tusks():
    """Quatro presas de osso na proa (1,3x), cada uma numa pele curva que fecha em ponta, com no de ferro."""
    for x, r in ((-0.55, 0.14), (-0.2, 0.12), (0.2, 0.12), (0.55, 0.14)):
        S.loft("hull", BONE, [((x, 0.45, 0.74), r), ((x * 1.2, 0.3, 1.14), r * 0.92), ((x * 1.5, 0.13, 1.34), r * 0.62),
                              ((x * 1.85, 0.06, 1.42), 0.0)], sides=6)
        d = Vector((x * 0.2, -0.15, 0.4)).normalized()
        S.hull("hull", "iron_dk", S.ball(Vector((x, 0.45, 0.74)) + d * 0.08, (r * 1.45, 0.09, r * 1.45), n=12, axis=d))


def make():
    body()
    mask()
    plate()
    wheels()
    cannon()
    skull()
    horns()
    tusks()


def joints():
    return {"hull": ((0, 0.65, -0.55), (0, 0.7, 0.8)), "head": (BREECH, (0, 1.3, 0.3)),
            "wheel1": ((WHEEL_X, WHEEL_Y, 0), (WHEEL_X + 0.1, WHEEL_Y, 0)),
            "wheel2": ((-WHEEL_X, WHEEL_Y, 0), (-WHEEL_X - 0.1, WHEEL_Y, 0))}


H.build("n01E", "vehicle", PALETTE, make, joints())
