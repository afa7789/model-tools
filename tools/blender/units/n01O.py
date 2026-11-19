"""Troll Trapper (n01O): measured on artifacts/model-sheets/refs/n01O/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01O.py -- <out.glb>

Pose do papel fwd: dois cutelos nivelados à frente, um por punho (forearm.L / forearm.R), lâminas deitadas; crista alta
em faixas creme e carmim; boleadeira de três pesos pendurada no punho esquerdo.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # pele roxa, colete petróleo (o azul-marinho lia azul de time), ombreiras claras, crista creme e carmim
    "skin": 0x8A5A92, "skin_dk": 0x6E4675, "chest": 0xB78FC9, "vest": 0x2B4048, "pauldron": 0x8E84A0, "trim": 0xC8A040,
    "sash": 0xC8561E, "wrap": 0xB5A173, "brace": 0x3A3A44, "brace_lt": 0x9C9EA8, "mohawk": 0xC0203C, "stripe": 0xEFE4C4,
    "eye": 0xFF9A1C, "tusk": 0xE6DCC0, "blade": 0xA4A8B4, "blade_dk": 0xE2DFD2, "grip": 0x3A3034, "rust": 0x8A4A2A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.2, 0.64, 0.22, 0.2, 0.26, 0.3
WAIST, NECK, TOP = 1.45, 2.12, 2.76
SH_X, SH_Y = 0.5, 2.0
# pose do papel (idle_fwd / walk_fwd): os dois cutelos nivelados à frente, um em cada punho, lâminas deitadas (a câmera
# de partida vê a face larga); a boleadeira de três pesos pende do punho esquerdo
ELBOW = {"L": (0.66, 1.56, 0.02), "R": (-0.66, 1.56, 0.02)}
WRIST = {"L": (0.5, 1.5, 0.5), "R": (-0.5, 1.5, 0.5)}
CREST = [(0, 2.44, 0.36), (0, 2.9, 0.3), (0, 3.18, 0.08), (0, 3.14, -0.18), (0, 2.84, -0.4), (0, 2.42, -0.5)]


def head():
    H.frustum("head", "skin", (0, 2.1, 0.12), (0, 2.5, 0.12), (0.19, 0.22), (0.21, 0.22), sides=6)
    H.frustum("head", "skin", (0, 2.2, 0.3), (0, 2.34, 0.42), (0.08, 0.09), (0.05, 0.05), sides=4)       # nose
    H.frustum("head", "skin_dk", (0, 2.0, 0.08), (0, 2.16, 0.1), (0.24, 0.24), (0.2, 0.22), sides=8)    # neck
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.36, 0.34), (0.08, 0.04, 0.03))
        H.box("head", "tusk", (s * 0.08, 2.14, 0.34), (0.05, 0.12, 0.05))
        H.chain("head", "skin", [(s * 0.18, 2.4, 0.08), (s * 0.36, 2.5, 0.0), (s * 0.54, 2.62, -0.04)],
                [(0.08, 0.06), (0.06, 0.04), (0.02, 0.02)], sides=4)                                    # pointed ears
    # crista alta e larga em faixas creme e carmim (a peça de identidade: no centro, lê dos dois lados)
    radii = [(0.16, 0.1), (0.2, 0.19), (0.13, 0.21), (0.13, 0.21), (0.2, 0.18), (0.14, 0.1)]      # leque: larga na base, afina no alto
    for i, tone in enumerate(("stripe", "mohawk", "stripe", "mohawk", "stripe")):
        H.frustum("head", tone, CREST[i], CREST[i + 1], radii[i], radii[i + 1], sides=4)


def torso():
    H.frustum("spine", "vest", (0, WAIST - 0.04, 0), (0, 2.0, 0), (0.3, 0.24), (0.5, 0.31), sides=8)
    H.frustum("spine", "vest", (0, 2.0, 0), (0, 2.2, 0), (0.5, 0.31), (0.28, 0.24), sides=8)
    H.frustum("spine", "chest", (0, 1.6, 0.2), (0, 2.1, 0.18), (0.06, 0.1), (0.2, 0.1), sides=4)        # open V of the chest
    H.frustum("pelvis", "sash", (0, WAIST - 0.14, 0), (0, WAIST + 0.04, 0), (0.34, 0.27), (0.34, 0.27), sides=8)
    H.frustum("pelvis", "skin", (0, 1.0, 0), (0, WAIST - 0.1, 0), (0.3, 0.22), (0.3, 0.24), sides=8)
    H.frustum("pelvis", "vest", (0, 0.92, 0.2), (0, WAIST - 0.1, 0.2), (0.2, 0.05), (0.26, 0.05), sides=4)  # loincloth front
    H.frustum("pelvis", "vest", (0, 0.9, -0.2), (0, WAIST - 0.1, -0.2), (0.24, 0.05), (0.3, 0.05), sides=4)
    H.box("pelvis", "sash", (0.06, 1.3, 0.3), (0.1, 0.24, 0.05))                                          # knot tail


def leg(s, side):
    k = s * KNEE_X
    H.frustum(f"thigh.{side}", "skin", (k, KNEE - 0.04, 0), (s * LEG_X, HIP + 0.04, 0), (0.17, 0.19), (0.23, 0.24), sides=6)
    H.frustum(f"thigh.{side}", "skin_dk", (k, KNEE + 0.1, 0.04), (k, KNEE + 0.4, 0.06), (0.18, 0.19), (0.21, 0.21), sides=6)
    H.frustum(f"shin.{side}", "skin", (s * 0.29, ANKLE, 0), (k, KNEE + 0.02, 0), (0.15, 0.16), (0.17, 0.18), sides=6)
    H.frustum(f"shin.{side}", "wrap", (s * 0.28, ANKLE + 0.08, 0), (s * 0.27, KNEE - 0.04, 0), (0.17, 0.18), (0.2, 0.2), sides=6)
    f = s * FOOT_X
    H.frustum(f"foot.{side}", "skin", (f, 0.03, -0.1), (f, ANKLE + 0.06, -0.04), (0.17, 0.2), (0.15, 0.17), sides=6)
    H.frustum(f"foot.{side}", "skin", (f, 0.08, 0.0), (f, 0.05, 0.5), (0.19, 0.12), (0.2, 0.05), sides=6)


def arm(s, side):
    elbow, wrist = ELBOW[side], WRIST[side]
    H.frustum(f"arm.{side}", "pauldron", (s * 0.2, 2.32, 0), (s * 0.66, 1.96, 0), (0.16, 0.24), (0.27, 0.31), sides=6)        # ombreira em cunha caída
    H.frustum(f"arm.{side}", "trim", (s * 0.66, 1.96, 0), (s * 0.74, 1.84, 0), (0.27, 0.32), (0.2, 0.26), sides=6)
    H.frustum(f"arm.{side}", "skin", (s * SH_X, SH_Y - 0.04, 0), elbow, (0.22, 0.23), (0.2, 0.21), sides=6)
    H.frustum(f"forearm.{side}", "skin", elbow, lerp(elbow, wrist, 0.3), (0.19, 0.2), (0.19, 0.2), sides=6)
    for i, tone in enumerate(("brace", "brace_lt", "brace")):                # braçadeira em três faixas largas
        H.frustum(f"forearm.{side}", tone, lerp(elbow, wrist, 0.25 + i * 0.2), lerp(elbow, wrist, 0.45 + i * 0.2), (0.22, 0.23), (0.22, 0.23), sides=6)
    H.frustum(f"forearm.{side}", "skin", lerp(elbow, wrist, 0.82), lerp(elbow, wrist, 1.25), (0.2, 0.2), (0.18, 0.18), sides=6)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def cleaver(s, side):
    """Cutelo deitado: cabo escuro curto, lâmina retangular larga deslocada para fora do punho, gume claro por fora."""
    x, y, z = WRIST[side]
    H.frustum(f"forearm.{side}", "grip", (x, y + 0.02, z - 0.06), (x, y - 0.02, z + 0.3), (0.09, 0.09), (0.09, 0.09), sides=4)
    H.frustum(f"forearm.{side}", "rust", (x - s * 0.1, y + 0.04, z + 0.2), (x - s * 0.24, y + 0.1, z + 0.22), (0.05, 0.05), (0.05, 0.05), sides=4)
    bx = x + s * 0.12
    H.frustum(f"forearm.{side}", "blade", (bx, y - 0.02, z + 0.28), (bx, y - 0.1, z + 1.0), (0.2, 0.07), (0.26, 0.07), sides=4)
    H.frustum(f"forearm.{side}", "blade_dk", (bx + s * 0.25, y - 0.02, z + 0.3), (bx + s * 0.31, y - 0.1, z + 1.0), (0.07, 0.06), (0.07, 0.06), sides=4)   # gume


def bolas():
    """Boleadeira: três pesos creme grandes pendurados do punho esquerdo, para fora do vulto do corpo."""
    x, y, z = WRIST["L"]
    for dx, dz, drop in ((0.5, -0.1, 0.5), (0.36, -0.42, 0.72), (0.62, -0.5, 0.98)):
        H.frustum("forearm.L", "wrap", (x + 0.1, y - 0.1, z - 0.1), (x + dx, y - drop, z + dz), (0.04, 0.04), (0.04, 0.04), sides=4)
        H.frustum("forearm.L", "stripe", (x + dx, y - drop - 0.26, z + dz), (x + dx, y - drop + 0.06, z + dz), (0.17, 0.17), (0.17, 0.17), sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
        cleaver(s, side)
    bolas()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


H.build("n01O", "biped", PALETTE, make, joints(), hand="L:0.1,1,-0.1;R:0.1,1,-0.1")        # as lâminas apontam à frente; a boleadeira não é a arma
