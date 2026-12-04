"""Maquina Infernal (n01F, familia vehicle), padrao de geometria v2.

    UNIT_SCRIPT=tools/v2/units/n01F.py OUT_ID=n01F-v2 tools/blender/hand_review.sh n01F vehicle

Mesma identidade do original (tools/blender/units/n01F.py): canhao infernal de casco AMARELO ovoide com cintas carvao
sobre duas rodas douradas grandes, cano listrado carvao/amarelo no osso head, mascara escura de olhos verdes na proa,
garras e chifres de osso, escudo dourado na popa e a gema verde em caixao deitada sobre o topo do escudo. Juntas, constantes e a
chamada H.build sao as do original.

Construcao: casco numa pele unica (tres tons por faceta) com duas cintas largas, mascara em casco de pontos, cano
torneado em quatro trechos largos com culatra e boca alargada, rodas torneadas de aro grosso com cruz de ferro e
espigao de osso, chifres e garras em peles curvas que fecham em ponta, escudo e caixao em perfis chanfrados.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "char_lt": 0x57505E, "char": 0x3C3640, "char_dk": 0x2A2630, "gold_lt": 0xFFD648, "gold": 0xF0C02C, "gold_dk": 0xB8821E,
    "brass": 0x94681C, "bone": 0xECE4D0, "bone_dk": 0xC2B79C, "green": 0x3CF03C, "grey": 0x8A8884,
}
GOLD = ("gold_lt", "gold", "gold_dk")
CHAR = ("char_lt", "char", "char_dk")
BONE = ("bone", "bone", "bone_dk")

BODY_Y = 0.7
BODY_Z = [-0.75, -0.42, -0.04, 0.34, 0.68]
BODY_RX = [0.4, 0.6, 0.65, 0.55, 0.25]
BODY_RY = [0.4, 0.52, 0.52, 0.45, 0.2]
WHEEL_X, WHEEL_R, WHEEL_Y = 0.86, 0.57, 0.58

# casco: t = z, "front" = dorso (para cima), "back" = barriga
SHELL = S.body([(-0.8, 0.2, 0.22, 0.2), (-0.75, 0.38, 0.38, 0.36), (-0.45, 0.6, 0.52, 0.5), (-0.04, 0.66, 0.54, 0.52),
                (0.34, 0.56, 0.46, 0.46), (0.68, 0.27, 0.22, 0.22), (0.74, 0.12, 0.1, 0.1)],
               origin=(0, BODY_Y, 0), along=Z, side=X, front=Y)
BREECH, MUZZLE = (0, 1.09, -0.6), (0, 1.69, 0.96)      # eixo do cano


def body():
    S.loft("hull", GOLD, [SHELL(t) for t in (-0.8, -0.75, -0.45, -0.04, 0.34, 0.68, 0.74)], sides=12, **SHELL.frame)
    S.belt("hull", "char", SHELL, -0.66, -0.46, lift=0.045)
    S.belt("hull", "char", SHELL, -0.2, 0.0, lift=0.045)
    # berco do cano no dorso
    S.hull("hull", "gold_dk", [(s * x, y, z) for s in (-1, 1) for x, y, z in
                             ((0.4, 1.05, -0.42), (0.4, 1.05, 0.2), (0.3, 1.3, -0.36), (0.3, 1.28, 0.12))])


def mask():
    """Mascara escura da proa: um casco de pontos com testa, macas e queixo em ponta; dois olhos verdes rasgados e a
    joia em caixao no queixo."""
    pts = [(s * x, y, z) for s in (-1, 1) for x, y, z in
           ((0.2, 1.2, 0.3), (0.54, 0.92, 0.3), (0.52, 0.5, 0.3), (0.26, 0.26, 0.32), (0.32, 0.92, 0.62), (0.3, 0.5, 0.64),
            (0.12, 1.02, 0.66), (0.1, 0.36, 0.7))] + [(0, 0.56, 0.86), (0, 0.84, 0.8)]
    S.hull("hull", CHAR, pts)
    eye = ((0.07, 0.73, 0.87), (0.07, 0.87, 0.84), (0.37, 1.0, 0.66), (0.42, 0.9, 0.61), (0.25, 0.77, 0.75))
    for s in (-1, 1):
        S.hull("hull", "green", [(s * x, y, z - d) for x, y, z in eye for d in (0, 0.25)])
    S.hull("hull", "green", [(0.1, 0.62, 0.84), (-0.1, 0.62, 0.84), (0.13, 0.52, 0.82), (-0.13, 0.52, 0.82), (0.06, 0.36, 0.74),
                             (-0.06, 0.36, 0.74), (0, 0.52, 0.9), (0, 0.5, 0.6)])


def wheels():
    S.lathe("hull", "char_dk", (-WHEEL_X, WHEEL_Y, 0), (WHEEL_X, WHEEL_Y, 0), [(0.09, 0), (0.09, 1)], sides=6)
    for s in (-1, 1):
        bone = "wheel1" if s > 0 else "wheel2"
        a, b = (s * (WHEEL_X - 0.11), WHEEL_Y, 0), (s * (WHEEL_X + 0.11), WHEEL_Y, 0)
        r = WHEEL_R
        S.lathe(bone, "gold", a, b, [(r * 0.8, 0), (r, 0.2), (r, 0.8), (r * 0.82, 1)], sides=12)            # aro
        S.lathe(bone, "char", a, b, [(r * 0.74, 0.9), (r * 0.74, 1.06), (r * 0.5, 1.1)], sides=12)           # face
        out = s * (WHEEL_X + 0.14)
        for k in range(2):                                                                                  # cruz de ferro
            t = k * math.pi / 2 + 0.5
            along, across = (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t))
            S.box(bone, "grey", (out, WHEEL_Y, 0), (0.06, r * 1.5, 0.13), bevel=0, axes=(X, along, across))
        S.lathe(bone, "gold_dk", (out, WHEEL_Y, 0), (out + s * 0.08, WHEEL_Y, 0), [(0.19, 0), (0.16, 1)], sides=8)   # cubo
        S.loft(bone, "bone", [((out + s * 0.06, WHEEL_Y, 0), 0.12), ((out + s * 0.16, WHEEL_Y, 0), 0.08),
                              ((s * 1.24, WHEEL_Y, 0), 0.0)], sides=6)                                       # espigao
        S.box(bone, "green", (out, WHEEL_Y + 0.4, 0.0), (0.09, 0.15, 0.15), bevel=0.02)                      # pino: mostra o giro


def horns():
    for s in (-1, 1):
        S.loft("hull", BONE, [((s * 0.48, 1.0, 0.12), 0.17), ((s * 0.68, 1.3, 0.1), 0.145), ((s * 0.75, 1.58, 0.06), 0.1),
                              ((s * 0.62, 1.86, 0.0), 0.0)], sides=6)
        S.hull("hull", "brass", S.ball((s * 0.5, 1.02, 0.12), (0.22, 0.12, 0.22), n=12, axis=(s * 0.55, 0.83, 0)))


def claws():
    for s in (-1, 1):
        for x, drop, k in ((0.2, 0.0, 0.85), (0.54, 0.08, 1.0)):
            S.loft("hull", BONE, [((s * x, 0.5, 0.52), 0.14 * k), ((s * (x + 0.08), 0.3 - drop, 0.9), 0.125 * k),
                                  ((s * (x + 0.12), 0.1, 1.12), 0.085 * k), ((s * (x + 0.1), 0.2, 1.3), 0.0)], sides=6)
            S.hull("hull", "gold_dk", S.ball((s * (x + 0.02), 0.46, 0.58), (0.2 * k, 0.11, 0.2 * k), n=12, axis=(s * 0.1, -0.45, 0.85)))   # no da garra


def shield():
    """Escudo de popa: placa dourada de cantos cortados, com o painel rebaixado mais escuro."""
    plate = [(-0.44, 0.78), (0.44, 0.78), (0.44, 1.46), (0.3, 1.64), (-0.3, 1.64), (-0.44, 1.46)]
    inner = [(-0.3, 0.9), (0.3, 0.9), (0.3, 1.4), (0.2, 1.52), (-0.2, 1.52), (-0.3, 1.4)]
    S.profile("hull", "gold", plate, 0.12, origin=(0, 0, -0.66), u=X, v=Y, bevel=0.025)
    S.profile("hull", "brass", inner, 0.1, origin=(0, 0, -0.71), u=X, v=Y, bevel=0.02)


def coffin():
    """Gema verde em caixao: um esquife carvao grosso deitado sobre o topo do escudo de popa (sem poste), com a gema
    lapidada em mesa no tampo. Recuado 0.34 m e com o fundo da cabeceira chanfrado: o cano erguido do `spell` (21 graus a mais
    em torno da junta head) passa por baixo sem tocar."""
    outline = [(0.2, 0.0), (0.36, 0.62), (0.22, 1.0), (-0.22, 1.0), (-0.36, 0.62), (-0.2, 0.0)]

    def ring(k, lift, floor=None):          # contorno encolhido por k em torno do meio; lift acima do tampo
        return [(x * k, (1.86 - 0.04 * t if floor is None else floor[i % 3 if i < 3 else 5 - i]) + lift,
                 -1.18 + 0.8 * (0.5 + (t - 0.5) * k)) for i, (x, t) in enumerate(outline)]

    S.hull("hull", CHAR, ring(1, 0, floor=(1.58, 1.58, 1.74)) + ring(1, -0.05) + ring(0.88, 0))
    S.hull("hull", "green", ring(0.74, -0.02) + ring(0.74, 0.03) + ring(0.5, 0.08))


def cannon():
    """Cano no osso head: culatra arredondada, quatro trechos largos carvao/amarelo, boca alargada."""
    a, b = BREECH, MUZZLE
    S.lathe("head", "char_dk", a, b, [(0.0, 0.0), (0.2, 0.02), (0.31, 0.06), (0.31, 0.11), (0.27, 0.13)], sides=10)
    S.lathe("head", CHAR, a, b, [(0.275, 0.1), (0.27, 0.25)], sides=10)
    S.lathe("head", GOLD, a, b, [(0.27, 0.24), (0.3, 0.26), (0.295, 0.5), (0.26, 0.52)], sides=10)
    S.lathe("head", CHAR, a, b, [(0.265, 0.51), (0.255, 0.7)], sides=10)
    S.lathe("head", GOLD, a, b, [(0.26, 0.69), (0.29, 0.71), (0.29, 0.84), (0.34, 0.88), (0.36, 0.97), (0.33, 1.0)], sides=10)
    S.lathe("head", "char_dk", a, b, [(0.25, 0.96), (0.25, 1.008)], sides=10)                               # alma


def make():
    body()
    mask()
    wheels()
    horns()
    claws()
    shield()
    coffin()
    cannon()


def joints():
    return {"head": ((0, 1.15, -0.5), (0, 1.2, -0.15)),
            "hull": ((0, BODY_Y, BODY_Z[0]), (0, BODY_Y, BODY_Z[-1])),
            "wheel1": ((WHEEL_X, WHEEL_Y, 0), (WHEEL_X + 0.1, WHEEL_Y, 0)),
            "wheel2": ((-WHEEL_X, WHEEL_Y, 0), (-WHEEL_X - 0.1, WHEEL_Y, 0))}


H.build("n01F", "vehicle", PALETTE, make, joints())
