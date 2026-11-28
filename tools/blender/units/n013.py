"""Ancient Wandigoo (n013): medido em artifacts/model-sheets/refs/n013/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n013.py -- <out.glb>

Gorila branco curvado, bracos enormes com punhos roxos e garras, rabo-cabo. Papel brute (idle_brute / walk_brute).
Sela de pelo cinza-azulado no dorso, fileira de espinhos de gelo ciano da nuca a cintura e dois chifres curtos de gelo.
A prancha nao desenha arma: o golpe e de punho (antebraco + mao grande + garras).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "fur": 0xDCD8F0, "fur_dk": 0xB9B1DA, "purple": 0x6B5B9A, "purple_dk": 0x4E4177, "saddle": 0x4E6078,
    "saddle_dk": 0x3E4E64, "ice": 0x2CE6C0, "ice_lt": 0xB6FFEA, "claw": 0xE6D0A0, "tusk": 0xEBDDB0, "eye": 0xFFA21C,
    "mouth": 0x2A1030, "cable": 0x6A6A74,
}

# pose do papel brute: punhos pendendo à frente dos joelhos (o clipe inclina o tronco 16 graus: ficam altos e à frente)
SH, EL, WR = (0.86, 2.0, 0.3), (0.98, 1.25, 0.52), (0.93, 0.52, 0.92)
HIP = (0.3, 1.2, -0.15)
KNEE, ANKLE = (0.34, 0.6, 0.05), (0.34, 0.16, -0.12)


def head():
    H.frustum("head", "fur", (0, 1.9, 0.5), (0, 2.12, 0.8), (0.3, 0.3), (0.26, 0.26), sides=8)               # cranio
    H.frustum("head", "purple", (0, 1.9, 0.72), (0, 1.9, 1.08), (0.24, 0.22), (0.2, 0.16), sides=8)          # face
    H.frustum("head", "purple_dk", (0, 1.62, 0.7), (0, 1.74, 1.08), (0.2, 0.16), (0.2, 0.15), sides=6)       # mandibula
    H.box("head", "mouth", (0, 1.78, 1.1), (0.26, 0.1, 0.05))
    H.frustum("head", "fur", (0, 2.05, 0.55), (0, 2.28, 0.8), (0.16, 0.3), (0.06, 0.1), sides=6)             # testa alta
    H.frustum("head", "fur_dk", (-0.26, 2.1, 0.96), (0.26, 2.1, 0.96), (0.06, 0.08), (0.06, 0.08), sides=4)    # arcada da testa
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.12, 2.04, 1.0), (0.1, 0.05, 0.05))
        H.frustum("head", "tusk", (s * 0.15, 1.74, 1.04), (s * 0.15, 1.58, 1.2), (0.05, 0.05), (0.01, 0.01), sides=4)
        H.frustum("head", "purple", (s * 0.3, 1.95, 0.45), (s * 0.36, 2.0, 0.45), (0.07, 0.07), (0.05, 0.05), sides=6)
        H.frustum("head", "ice", (s * 0.2, 2.16, 0.74), (s * 0.4, 2.5, 0.66), (0.12, 0.12), (0.04, 0.04), sides=4)     # chifre curto de gelo


def crest():
    """Fileira de espinhos de gelo ciano da nuca à cintura (1,5x mais grossos, ponta rombuda) sobre a sela."""
    spikes = [((0, 2.2, 0.3), (0, 2.82, 0.1), 0.38), ((0, 2.2, 0.1), (0, 2.75, -0.35), 0.36), ((0, 2.0, -0.05), (0, 2.45, -0.62), 0.33),
              ((0, 1.8, -0.15), (0, 2.1, -0.74), 0.3), ((0, 1.6, -0.2), (0, 1.75, -0.74), 0.26)]
    for i, (a, b, r) in enumerate(spikes):
        H.frustum("spine", "ice" if i % 2 == 0 else "ice_lt", a, b, (r * 0.8, r), (0.05, 0.06), sides=4)


def saddle():
    """Sela de pelo cinza-azulado: a corcova dos ombros e o dorso até a cintura (a maior superfície vista de cima)."""
    H.frustum("spine", "saddle", (0, 1.95, 0.14), (0, 2.32, 0.3), (0.82, 0.5), (0.47, 0.34), sides=8)
    H.frustum("spine", "saddle_dk", (0, 1.4, -0.24), (0, 1.98, 0.0), (0.5, 0.34), (0.8, 0.46), sides=8)


def torso():
    H.frustum("pelvis", "fur", (0, 1.0, -0.12), (0, 1.5, -0.1), (0.46, 0.4), (0.52, 0.42), sides=8)           # quadril
    H.frustum("spine", "fur", (0, 1.35, -0.1), (0, 1.95, 0.25), (0.5, 0.42), (0.78, 0.55), sides=8)           # peito em V
    H.frustum("spine", "fur_dk", (0, 1.45, 0.05), (0, 1.8, 0.3), (0.34, 0.3), (0.5, 0.2), sides=6)            # barriga
    saddle()
    H.chain("pelvis", "cable", [(0.1, 1.2, -0.4), (0.0, 0.9, -0.6), (0.3, 0.5, -0.55), (0.6, 0.4, -0.5)],
            [(0.07, 0.07)] * 4, sides=4)


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    el, wr = (s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2])
    H.frustum(a, "fur", (s * 0.7, 2.05, 0.3), (s * 0.97, 1.8, 0.35), (0.34, 0.34), (0.3, 0.3), sides=8)       # ombro/deltoide
    P.limb(a, "fur", (s * SH[0], 1.95, SH[2]), (el[0], el[1] + 0.05, el[2]), (0.32, 0.3), (0.25, 0.24), sides=8)
    P.cap(f, "fur_dk", el, 0.22, front=(s * 0.5, 0, -0.85))                                                  # cotovelo
    P.limb(f, "fur", (el[0], el[1] + 0.05, el[2]), (s * 0.95, 0.92, 0.72), (0.26, 0.25), (0.31, 0.29), sides=8, swell=1.08, at=0.5)
    H.chain(f, "purple", [(s * 0.95, 0.96, 0.7), (s * 0.94, 0.72, 0.82), wr],
            [(0.3, 0.27), (0.4, 0.33), (0.33, 0.25)], sides=6)                                              # punho roxo: nós largos
    H.frustum(f, "purple", (wr[0] - s * 0.3, wr[1] + 0.34, wr[2] - 0.12), (wr[0] - s * 0.4, wr[1] + 0.04, wr[2] + 0.08),
              (0.12, 0.12), (0.07, 0.07), sides=4)                                                           # polegar
    H.frustum(f, "purple_dk", (wr[0], wr[1] + 0.04, wr[2]), (wr[0], wr[1] - 0.14, wr[2] + 0.06), (0.32, 0.24), (0.28, 0.16), sides=6)
    for dx in (-0.2, 0.0, 0.2):
        H.frustum(f, "claw", (wr[0] + dx, wr[1] - 0.08, wr[2] + 0.12), (wr[0] + dx * 1.2, wr[1] - 0.36, wr[2] + 0.34),
                  (0.1, 0.1), (0.025, 0.025), sides=4)


def leg(s, side):
    x = s * ANKLE[0]
    P.limb(f"thigh.{side}", "fur", (s * HIP[0], HIP[1] + 0.05, HIP[2]), (s * KNEE[0], KNEE[1] - 0.03, KNEE[2]), (0.34, 0.36), (0.25, 0.26))
    P.cap(f"shin.{side}", "fur_dk", (s * KNEE[0], KNEE[1], KNEE[2] + 0.1), 0.22)                             # joelho
    P.limb(f"shin.{side}", "fur", (s * KNEE[0], KNEE[1] + 0.03, KNEE[2]), (x, 0.34, ANKLE[2]), (0.27, 0.27), (0.22, 0.22), swell=1.15, at=0.3)
    H.frustum(f"shin.{side}", "purple", (x, 0.1, ANKLE[2]), (x, 0.4, ANKLE[2]), (0.23, 0.24), (0.27, 0.27), sides=6)     # tornozelo roxo em cunha
    H.chain(f"foot.{side}", "purple", [(x, 0.13, -0.26), (x, 0.15, 0.06), (x, 0.08, 0.4)],
            [(0.2, 0.13), (0.28, 0.16), (0.24, 0.07)], sides=6)                                             # pé de macaco em cunha
    H.frustum(f"foot.{side}", "purple_dk", (x, 0.02, -0.25), (x, 0.02, 0.42), (0.26, 0.02), (0.24, 0.02), sides=4)
    for dx in (-0.14, 0.0, 0.14):
        H.frustum(f"foot.{side}", "claw", (x + dx, 0.08, 0.36), (x + dx * 1.2, 0.03, 0.52), (0.06, 0.05), (0.02, 0.02), sides=4)


def make():
    head()
    torso()
    crest()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
        leg(s, side)


def joints():
    out = {"pelvis": ((0, 1.2, -0.12), (0, 1.4, -0.1)), "spine": ((0, 1.4, -0.1), (0, 2.1, 0.3)),
           "head": ((0, 2.0, 0.45), (0, 2.2, 0.9))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        out[f"foot.{side}"] = ((s * ANKLE[0], ANKLE[1], ANKLE[2]), (s * ANKLE[0], 0.06, 0.4))
    return out


H.build("n013", "biped", PALETTE, make, joints(), flat=True)
