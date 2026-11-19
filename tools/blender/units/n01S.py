"""Mutation (n01S): medido em artifacts/model-sheets/refs/n01S/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01S.py -- <out.glb>

Papel brute (idle_brute / walk_brute): tronco largo, punhos de piche pendendo à frente dos joelhos, cabeça afundada.
Peça de identidade: a caixa torácica de ferro creme-aço, no peito (três costelas largas sobre a brasa vermelha) e nas
costas (espinha com vértebras e três pares de costelas por cima da corcunda e dos ombros: o que a câmera de partida vê).
Corpo em piche-avermelhado (nada de preto chapado); a fenda vermelha no alto da cabeça é o acento.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "tar": 0x4E2C2E, "tar_dk": 0x3A2022, "tar_lt": 0x683C3A, "rib": 0xD2CBB6, "rib_dk": 0x9E998C,
    "red": 0xF22C1E, "ember": 0xB01C1C,
}

HIP, KNEE, ANKLE = 1.10, 0.52, 0.14
WAIST, NECK, TOP = 1.37, 2.2, 2.72
# pose do papel: ombro largo, cotovelo um pouco à frente, pulso e punho à frente dos joelhos
SHOULDER, ELBOW, WRIST, FIST = (0.86, 2.2, 0.14), (1.0, 1.62, 0.34), (0.95, 1.14, 0.8), (0.95, 0.86, 1.0)
LEG_X, KNEE_X, ANK_X = 0.30, 0.34, 0.42
# espinha de ferro: da nuca, por cima da corcunda, até o cós (y, z)
SPINE = ((2.62, -0.06), (2.5, -0.34), (2.16, -0.54), (1.78, -0.44), (1.46, -0.38))
# costelas das costas: (y, z) onde saem da espinha e (x, y, z) onde acabam, por cima do ombro e do flanco
BACK_RIBS = (((2.6, -0.14), (0.84, 2.52, 0.02)), ((2.34, -0.46), (0.7, 2.22, -0.28)), ((1.98, -0.5), (0.66, 1.86, -0.26)))


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def head():
    H.frustum("head", "tar", (0, 2.04, 0.64), (0, 2.39, 0.66), (0.26, 0.26), (0.28, 0.27), sides=8)
    H.frustum("head", "tar_lt", (0, 2.34, 0.64), (0, 2.66, 0.6), (0.28, 0.27), (0.18, 0.2), sides=8)
    H.frustum("head", "tar", (0, 2.16, 0.36), (0, 2.56, 0.42), (0.3, 0.22), (0.24, 0.22), sides=8)    # nuca
    # a fenda vermelha: da testa, por cima do crânio, até a nuca
    H.chain("head", "red", [(0, 2.14, 0.9), (0, 2.5, 0.88), (0, 2.69, 0.64), (0, 2.62, 0.42)],
            [(0.08, 0.05), (0.1, 0.06), (0.1, 0.06), (0.07, 0.05)], sides=4)
    H.frustum("head", "tar_dk", (0, 2.06, 0.76), (0, 1.8, 0.8), (0.1, 0.09), (0.05, 0.05), sides=4)    # pingo do queixo


def chest_cage():
    """Três costelas largas no peito, a brasa entre elas, o esterno por cima."""
    H.box("spine", "ember", (0, 1.95, 0.44), (1.0, 0.68, 0.08))
    for i, y in enumerate((2.2, 1.95, 1.7)):
        w = 0.56 - 0.05 * i
        H.frustum("spine", "rib", (-w, y, 0.54), (w, y, 0.54), (0.09, 0.08), (0.09, 0.08), sides=4)
        for s in (-1, 1):
            H.frustum("spine", "rib_dk", (s * w, y, 0.54), (s * (w + 0.12), y + 0.03, 0.14), (0.09, 0.08), (0.09, 0.08), sides=4)
    for y in (2.075, 1.825):
        H.box("spine", "red", (0, y, 0.5), (0.9, 0.07, 0.06))
    H.frustum("spine", "rib_dk", (0, 2.3, 0.6), (0, 1.56, 0.58), (0.1, 0.06), (0.13, 0.06), sides=4)       # esterno


def back_cage():
    """A espinha de ferro com vértebras e três pares de costelas, por cima da corcunda e dos ombros."""
    H.chain("spine", "rib", [(0, y, z) for y, z in SPINE], [(0.13, 0.1)] * len(SPINE), sides=4)
    for i, (y, z) in enumerate(SPINE[1:4]):
        H.frustum("spine", "rib_dk" if i % 2 else "rib", (0, y - 0.1, z + 0.02), (0, y + 0.1, z - 0.2), (0.17, 0.12), (0.08, 0.05), sides=4)
    for (y, z), end in BACK_RIBS:
        for s in (-1, 1):
            H.frustum("spine", "rib", (s * 0.08, y, z), mirror(end, s), (0.11, 0.1), (0.09, 0.09), sides=4)


def torso():
    H.frustum("spine", "tar", (0, WAIST - 0.05, 0.02), (0, 1.8, 0.1), (0.42, 0.34), (0.62, 0.38))
    H.frustum("spine", "tar", (0, 1.8, 0.1), (0, 2.28, 0.14), (0.62, 0.38), (0.5, 0.34))
    H.frustum("spine", "tar_lt", (0, 2.1, -0.1), (0, 2.5, 0.05), (0.52, 0.3), (0.3, 0.28))        # corcunda
    for s in (-1, 1):       # ombros em declive: trapezio largo ate o braco
        H.frustum("spine", "tar", (s * 0.2, 2.3, 0.08), (s * 0.84, 2.14, 0.16), (0.36, 0.32), (0.3, 0.28), sides=6)
    chest_cage()
    back_cage()


def pelvis():
    H.frustum("pelvis", "tar", (0, 0.95, 0), (0, WAIST, 0.02), (0.52, 0.38), (0.42, 0.34))


def leg(s, side):
    H.frustum(f"thigh.{side}", "tar", (s * KNEE_X, KNEE - 0.04, 0.02), (s * LEG_X, HIP + 0.04, 0), (0.24, 0.27), (0.3, 0.34))
    H.frustum(f"thigh.{side}", "tar_lt", (s * 0.32, 0.75, 0.02), (s * 0.3, 1.1, 0.0), (0.22, 0.26), (0.28, 0.32))
    H.frustum(f"shin.{side}", "tar", (s * ANK_X, ANKLE, 0), (s * KNEE_X, KNEE + 0.04, 0.02), (0.28, 0.3), (0.22, 0.25))
    H.frustum(f"shin.{side}", "tar_dk", (s * 0.38, 0.2, 0.02), (s * 0.36, 0.4, 0.02), (0.3, 0.32), (0.3, 0.33))
    fx = s * 0.46
    H.frustum(f"foot.{side}", "tar_dk", (fx, 0.1, -0.2), (fx, 0.34, 0.0), (0.3, 0.34), (0.24, 0.26))
    H.frustum(f"foot.{side}", "tar_dk", (fx, 0.1, -0.35), (fx, 0.1, 0.3), (0.33, 0.1), (0.35, 0.1), sides=6)
    for t in (-1, 0, 1):        # dedos de piche
        H.frustum(f"foot.{side}", "tar_dk", (fx + t * 0.2, 0.1, 0.2), (fx + t * 0.23, 0.07, 0.6), (0.1, 0.08), (0.09, 0.05), sides=6)


def arm(s, side):
    sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
    mid = tuple(a + (b - a) * 0.45 for a, b in zip(sh, el, strict=True))
    H.frustum(f"arm.{side}", "tar", (sh[0], sh[1] + 0.14, sh[2]), mid, (0.3, 0.34), (0.36, 0.38))            # ombro
    H.frustum(f"arm.{side}", "tar_lt", mid, el, (0.36, 0.38), (0.25, 0.26))
    H.frustum(f"arm.{side}", "red", (sh[0] + s * 0.3, 2.26, 0.14), (el[0] + s * 0.25, 1.96, 0.24), (0.06, 0.07), (0.06, 0.07), sides=4)
    H.frustum(f"forearm.{side}", "tar", (el[0], el[1] + 0.06, el[2] - 0.02), wr, (0.26, 0.27), (0.32, 0.33))
    H.frustum(f"forearm.{side}", "tar_lt", wr, fi, (0.3, 0.32), (0.37, 0.38))                                # punho
    H.frustum(f"forearm.{side}", "tar", fi, (fi[0], fi[1] - 0.2, fi[2] + 0.06), (0.37, 0.38), (0.24, 0.24))
    for dx in (-0.16, 0.16):                                                                                # pingos
        H.frustum(f"forearm.{side}", "tar_dk", (fi[0] + dx, fi[1] - 0.14, fi[2] + 0.08), (fi[0] + dx, fi[1] - 0.5, fi[2] + 0.1),
                  (0.1, 0.1), (0.04, 0.04), sides=4)


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.3), (0, TOP, 0.3))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.5))
    return out


H.build("n01S", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus (como o n00L)
