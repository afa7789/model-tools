"""Wandigoo (n012): iéti-gorila branco, corcunda, braços compridos com garras, mochila de toras e lanterna.

Papel brute (idle_brute / walk_brute): punhos pendendo à frente dos joelhos. Manto de pelo marrom sobre os ombros e o
alto das costas (separa dos outros brancos da raça), antebraços no mesmo marrom, lanterna laranja em cima da mochila.

    blender -b --factory-startup -P tools/blender/units/n012.py -- <out.glb>

Medido em artifacts/model-sheets/refs/n012/sheet.jpg (~335 px por metro). A prancha não desenha arma:
o golpe é de punho e garra (antebraço com punho roxo grande + 4 garras por mão).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "white": 0xE6E4F0, "white_dk": 0xC4C0D6, "purple": 0x6A5A8A, "mantle": 0x8E4F22, "mantle_dk": 0x6B3A1A,
    "claw": 0xEADCB8, "orange": 0xF28A1E, "steel": 0x7A7A82, "wood": 0x8A7A66, "rope": 0x4A3A30, "mouth": 0x3A1020,
    "lamp": 0x3A2E2A,
}

HIP, KNEE, ANK = (0.3, 1.0, -0.1), (0.38, 0.5, 0.15), (0.4, 0.1, -0.1)
# pose do papel brute: punhos pendendo à frente dos joelhos (o clipe inclina o tronco 16 graus e traz os punhos para
# trás e para baixo: por isso ficam altos e bem à frente aqui)
SH, EL, WR, FIST = (0.65, 1.58, 0.2), (0.86, 1.12, 0.42), (0.84, 0.78, 0.86), (0.84, 0.52, 1.0)


def head():
    H.frustum("head", "white", (0, 1.88, 0.15), (0, 1.55, 0.6), (0.3, 0.28), (0.27, 0.25), sides=8)       # crânio
    H.frustum("head", "purple", (0, 1.62, 0.5), (0, 1.46, 0.95), (0.2, 0.17), (0.17, 0.14), sides=8)      # focinho
    H.frustum("head", "mouth", (0, 1.52, 0.78), (0, 1.36, 0.82), (0.14, 0.04), (0.14, 0.04), sides=4)     # boca aberta
    H.frustum("head", "purple", (0, 1.4, 0.55), (0, 1.3, 0.85), (0.14, 0.12), (0.12, 0.1), sides=6)       # queixo
    H.frustum("head", "white_dk", (-0.26, 1.8, 0.66), (0.26, 1.8, 0.66), (0.06, 0.08), (0.06, 0.08), sides=4)   # arcada da testa
    for s in (-1, 1):
        H.box("head", "orange", (s * 0.12, 1.72, 0.76), (0.09, 0.06, 0.06))
        H.frustum("head", "claw", (s * 0.07, 1.5, 0.92), (s * 0.07, 1.36, 0.95), (0.04, 0.04), (0.01, 0.01), sides=4)


def mantle():
    """Manto de pelo marrom: cobre os ombros e o alto das costas (a maior superfície vista de cima), sem espinhos."""
    H.frustum("spine", "mantle", (0, 1.74, -0.12), (0, 2.08, -0.16), (0.76, 0.42), (0.56, 0.34), sides=8)     # ombros
    H.frustum("spine", "mantle_dk", (0, 2.06, -0.16), (0, 2.2, -0.18), (0.54, 0.32), (0.3, 0.2), sides=8)   # corcunda rombuda
    H.frustum("spine", "mantle_dk", (0, 1.8, -0.3), (0, 1.36, -0.36), (0.6, 0.2), (0.46, 0.14), sides=6)   # caimento das costas
    for s in (-1, 1):                                                                                      # pontas da barra
        H.frustum("spine", "mantle", (s * 0.3, 1.42, -0.36), (s * 0.34, 1.16, -0.4), (0.18, 0.1), (0.04, 0.04), sides=4)


def pack():
    """Mochila de toras com a chave inglesa; a lanterna laranja (o acento) fica em cima dela, no centro."""
    H.frustum("spine", "wood", (-0.3, 1.75, -0.56), (0.3, 1.75, -0.56), (0.11, 0.14), (0.09, 0.12), sides=6)    # toras deitadas
    H.frustum("spine", "wood", (0.32, 1.52, -0.59), (-0.24, 1.52, -0.59), (0.11, 0.13), (0.09, 0.11), sides=6)
    H.frustum("spine", "rope", (-0.28, 1.65, -0.59), (0.28, 1.65, -0.59), (0.14, 0.15), (0.14, 0.15), sides=4)
    H.frustum("spine", "steel", (-0.36, 2.0, -0.5), (0.3, 1.45, -0.7), (0.08, 0.07), (0.08, 0.07), sides=4)
    H.frustum("spine", "lamp", (0, 1.88, -0.56), (0, 1.96, -0.56), (0.19, 0.19), (0.19, 0.19), sides=6)
    H.frustum("spine", "orange", (0, 1.96, -0.56), (0, 2.27, -0.56), (0.17, 0.17), (0.21, 0.21), sides=6)
    H.frustum("spine", "lamp", (0, 2.27, -0.56), (0, 2.34, -0.56), (0.12, 0.12), (0.05, 0.05), sides=6)


def torso():
    H.frustum("pelvis", "white_dk", (0, 0.92, -0.1), (0, 1.38, 0.0), (0.4, 0.32), (0.34, 0.3), sides=8)
    H.frustum("spine", "white", (0, 1.3, 0.0), (0, 1.76, 0.05), (0.36, 0.3), (0.66, 0.44), sides=8)     # tronco em V
    H.frustum("spine", "white", (0, 1.9, 0.15), (0, 1.7, 0.4), (0.3, 0.22), (0.3, 0.22), sides=8)         # pescoço grosso
    mantle()
    pack()


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, fi = ((s * p[0], p[1], p[2]) for p in (SH, EL, WR, FIST))
    H.frustum(a, "mantle", (s * 0.5, 1.82, 0.04), (s * 0.72, 1.56, 0.1), (0.33, 0.3), (0.36, 0.32), sides=8)   # ombreira do manto
    P.limb(a, "white", sh, el, (0.3, 0.28), (0.22, 0.21), sides=8)
    P.cap(f, "white_dk", el, 0.2, front=(s * 0.5, 0, -0.85))                                                   # cotovelo
    P.limb(f, "white", (el[0], el[1] + 0.05, el[2]), (s * 0.85, 0.98, 0.6), (0.22, 0.21), (0.24, 0.23), sides=8)
    P.limb(f, "mantle", (s * 0.85, 1.02, 0.56), (wr[0], wr[1] - 0.04, wr[2]), (0.27, 0.26), (0.24, 0.23), swell=1.12)   # antebraço de pelo
    H.chain(f, "purple", [wr, (wr[0], (wr[1] + fi[1]) / 2, (wr[2] + fi[2]) / 2 + 0.02), fi],
            [(0.2, 0.19), (0.27, 0.24), (0.22, 0.17)], sides=6)                                             # punho: nós largos
    H.frustum(f, "purple", (wr[0] - s * 0.22, wr[1] - 0.08, wr[2] + 0.04), (fi[0] - s * 0.26, fi[1] + 0.02, fi[2] + 0.12),
              (0.09, 0.09), (0.05, 0.05), sides=4)                                                           # polegar
    for dx in (-0.13, 0.0, 0.13):
        H.frustum(f, "claw", (fi[0] + dx, fi[1] + 0.04, fi[2] + 0.1), (fi[0] + dx * 1.3, fi[1] - 0.2, fi[2] + 0.3),
                  (0.07, 0.07), (0.02, 0.02), sides=4)


def leg(s, side):
    h, k, an = (s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]), (s * ANK[0], ANK[1], ANK[2])
    P.limb(f"thigh.{side}", "white_dk", (h[0], h[1] + 0.08, h[2]), k, (0.27, 0.25), (0.2, 0.19))
    P.cap(f"shin.{side}", "white", (k[0], k[1], k[2] + 0.06), 0.18)                                           # joelho
    P.limb(f"shin.{side}", "white_dk", (k[0], k[1] + 0.06, k[2]), (an[0], an[1] + 0.06, an[2]), (0.21, 0.2), (0.15, 0.14), swell=1.2, at=0.3)
    H.chain(f"foot.{side}", "purple", [(an[0], 0.13, -0.24), (an[0], 0.14, 0.08), (an[0], 0.07, 0.42)],
            [(0.16, 0.12), (0.21, 0.14), (0.18, 0.06)], sides=6)                                            # pé de macaco em cunha
    for dx in (-0.1, 0.1):
        H.frustum(f"foot.{side}", "claw", (an[0] + dx, 0.07, 0.38), (an[0] + dx * 1.2, 0.03, 0.52), (0.05, 0.04), (0.015, 0.015), sides=4)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
        leg(s, side)


def joints():
    out = {"pelvis": ((0, 1.0, -0.1), (0, 1.35, 0)), "spine": ((0, 1.35, 0), (0, 1.95, 0.2)),
           "head": ((0, 1.8, 0.3), (0, 1.55, 0.85))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANK[0], ANK[1], ANK[2]))
        out[f"foot.{side}"] = ((s * ANK[0], ANK[1], ANK[2]), (s * ANK[0], 0.06, 0.4))
    return out


H.build("n012", "biped", PALETTE, make, joints(), hand="L:-;R:-", flat=True)       # punhos nus (como n00L)
