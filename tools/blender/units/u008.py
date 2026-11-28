"""Greater Ghoul (u008): medido em artifacts/model-sheets/refs/u008/sheet.jpg. Gorila de osso curvado, manoplas com garras
enormes nas duas mãos (o ataque: o golpe de manopla).

    blender -b --factory-startup -P tools/blender/units/u008.py -- <out.glb>

Papel brute (idle_brute / walk_brute). Peça de identidade: o colar de aço grosso em volta da caveira pequena (um anel
visto de cima) e as duas correntes de aço cruzadas em X por cima da corcunda, sobre o corpo creme-rosado.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "bone": 0xE0C4A6, "bone_dk": 0xB89878, "brown": 0x6A4630, "brown_dk": 0x4A2F20, "claw": 0xB48C5A,
    "eye": 0x2FF08A, "skull": 0xF0E8D2, "steel": 0x8E97A2, "steel_lt": 0xCCD4DC, "steel_dk": 0x4E5662, "pit": 0x3C3038,
}

PEL, SPN = (0, 0.95, -0.5), (0, 1.38, -0.45)
NECK, TOP = (0, 1.95, -0.05), (0, 2.25, -0.2)
SH, EL, WR = (0.5, 1.95, -0.1), (0.76, 1.15, 0.1), (0.74, 0.72, 0.4)
HIP, KNEE, ANK, TOE = (0.26, 1.05, -0.5), (0.3, 0.58, -0.25), (0.3, 0.15, -0.5), (0.3, 0.06, 0.0)
# uma corrente: do ombro, por cima da corcunda, até o flanco oposto (x do lado esquerdo; a outra é o espelho)
CHAIN_BACK = ((0.5, 2.16, 0.06), (0.24, 2.36, -0.36), (-0.2, 2.06, -0.76), (-0.46, 1.5, -0.86))
CHAIN_FRONT = ((0.5, 2.16, 0.06), (0.3, 1.86, 0.36), (-0.34, 1.44, 0.1))


def head():
    """Colar de aço grosso (um disco com o miolo escuro: anel em planta) e a caveira pequena saindo do meio dele."""
    H.frustum("head", "steel", (0, 1.94, 0.1), (0, 2.1, 0.2), (0.62, 0.58), (0.64, 0.6), sides=8)
    H.frustum("head", "steel_lt", (0, 2.1, 0.2), (0, 2.17, 0.24), (0.64, 0.6), (0.56, 0.52), sides=8)
    H.frustum("head", "pit", (0, 2.16, 0.24), (0, 2.2, 0.26), (0.42, 0.4), (0.4, 0.38), sides=8)
    H.chain("head", "skull", [(0, 2.1, 0.22), (0, 2.26, 0.3), (0, 2.42, 0.34)], [(0.2, 0.22), (0.24, 0.26), (0.13, 0.15)], sides=8)
    H.frustum("head", "bone_dk", (0, 2.2, 0.44), (0, 2.06, 0.68), (0.15, 0.13), (0.1, 0.09), sides=6)         # mandíbula
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.13, 2.3, 0.5), (0.13, 0.11, 0.12))


def chains():
    """Duas correntes de aço em X: por cima da corcunda (o que a câmera vê) e, mais curtas, no peito."""
    for s in (-1, 1):
        back = [(s * x, y, z) for x, y, z in CHAIN_BACK]
        H.chain("spine", "steel_dk", back, [(0.18, 0.09)] * len(back), sides=4)
        for a, b in zip(back, back[1:], strict=False):          # um elo claro no meio de cada trecho
            mid = tuple((p + q) / 2 for p, q in zip(a, b, strict=True))
            end = tuple(m + (q - m) * 0.3 for m, q in zip(mid, b, strict=True))
            H.frustum("spine", "steel_lt", mid, end, (0.2, 0.12), (0.2, 0.12), sides=4)
        front = [(s * x, y, z) for x, y, z in CHAIN_FRONT]
        H.chain("spine", "steel_dk", front, [(0.11, 0.06)] * len(front), sides=4)


def torso():
    H.frustum("pelvis", "bone", (0, 0.82, -0.5), (0, 1.3, -0.45), (0.34, 0.34), (0.4, 0.36), sides=8)
    H.frustum("spine", "bone", (0, 1.3, -0.45), (0, 1.7, -0.3), (0.4, 0.36), (0.48, 0.42), sides=8)
    H.frustum("spine", "bone", (0, 1.7, -0.3), (0, 2.05, -0.12), (0.48, 0.42), (0.48, 0.4), sides=8)
    H.frustum("spine", "bone_dk", (0, 2.0, -0.2), (0, 2.26, -0.3), (0.44, 0.38), (0.26, 0.24), sides=8)      # corcunda
    H.frustum("pelvis", "brown", (0, 1.18, -0.47), (0, 1.38, -0.44), (0.48, 0.44), (0.5, 0.45), sides=8)    # cinto
    chains()


def leg(s, side):
    h, k, a, t = (tuple([s * p[0], *p[1:]]) for p in (HIP, KNEE, ANK, TOE))
    H.frustum(f"thigh.{side}", "bone", (h[0], h[1] + 0.05, h[2]), k, (0.27, 0.27), (0.19, 0.19), sides=6)
    H.frustum(f"shin.{side}", "bone_dk", k, a, (0.2, 0.2), (0.12, 0.12), sides=6)
    H.frustum(f"foot.{side}", "bone_dk", (a[0], 0.12, a[2] - 0.05), (a[0], 0.07, 0.0), (0.14, 0.1), (0.15, 0.04), sides=6)
    for dx in (-0.1, 0.1):
        H.frustum(f"foot.{side}", "brown_dk", (a[0] + dx, 0.08, -0.04), (a[0] + dx * 1.2, 0.05, 0.2), (0.07, 0.05), (0.02, 0.02), sides=4)


def arm(s, side):
    sh, el, wr = (tuple([s * p[0], *p[1:]]) for p in (SH, EL, WR))
    f = f"forearm.{side}"
    H.frustum(f"arm.{side}", "bone", (s * 0.36, 2.1, -0.15), (s * 0.56, 1.78, -0.1), (0.22, 0.24), (0.27, 0.26), sides=8)      # ombro
    H.frustum(f"arm.{side}", "bone", (s * 0.54, 1.85, -0.1), el, (0.27, 0.26), (0.22, 0.22), sides=8)
    H.frustum(f"arm.{side}", "bone_dk", (s * 0.68, 1.5, -0.02), el, (0.24, 0.23), (0.22, 0.22), sides=8)
    H.frustum(f, "bone", (el[0], el[1] + 0.05, el[2]), (wr[0], wr[1] + 0.1, wr[2] - 0.03), (0.2, 0.2), (0.24, 0.24), sides=8)
    # manopla: bloco grande de couro na ponta do antebraço, três garras grossas para a frente e para baixo
    H.frustum(f, "brown_dk", (wr[0], 0.8, 0.36), (wr[0], 0.3, 0.52), (0.31, 0.31), (0.35, 0.33), sides=6)
    H.frustum(f, "brown", (wr[0], 0.34, 0.5), (wr[0], 0.22, 0.54), (0.35, 0.33), (0.3, 0.28), sides=6)
    for dx in (-0.19, 0.0, 0.19):
        H.frustum(f, "claw", (wr[0] + dx * 1.2, 0.44, 0.7), (wr[0] + dx * 1.2, 0.1, 1.04), (0.11, 0.11), (0.04, 0.04), sides=4)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": (PEL, SPN), "spine": (SPN, NECK), "head": ((0, 1.95, 0.1), (0, 2.3, 0.5))}
    for s, side in ((1, "L"), (-1, "R")):
        m = lambda p: (s * p[0], p[1], p[2])  # noqa: E731
        out[f"arm.{side}"] = (m(SH), m(EL))
        out[f"forearm.{side}"] = (m(EL), m(WR))
        out[f"thigh.{side}"] = (m(HIP), m(KNEE))
        out[f"shin.{side}"] = (m(KNEE), m(ANK))
        out[f"foot.{side}"] = (m(ANK), m(TOE))
    return out


H.build("u008", "biped", PALETTE, make, joints(), flat=True)
