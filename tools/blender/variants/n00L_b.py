"""Blood Fiend (n00L), variante B do experimento A/B: modelar mais rico primeiro (frusta de 12 lados, membros em 2-3
segmentos, músculos e placas extras, chanfros) e decimar cada peça para o orçamento de triângulos da variante A.
Mesma pose, mesma paleta e mesmas peças de identidade de tools/blender/units/n00L.py; só o método de malha muda.

    UNIT_SCRIPT=tools/blender/variants/n00L_b.py OUT_ID=n00L_b tools/blender/hand_review.sh n00L biped
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "maroon": 0x7A1A30, "maroon_lt": 0x8C2B40, "maroon_dk": 0x5A1224, "dark": 0x3A2B2F, "dark_dk": 0x33262A,
    "gray": 0x7B7673, "gray_lt": 0xA9A39C, "gray_dk": 0x57524F, "red": 0xE01822, "hoof": 0x3A1519, "eye": 0xFF3030,
    "bone": 0xE6DCC0, "ember": 0xFF8A1E, "ember_dk": 0xC2501A,
}

HIP, KNEE_Y, ANKLE, WAIST, NECK, TOP = 1.1, 0.64, 0.17, 1.36, 2.0, 2.5
SHOULDER, ELBOW, WRIST, FIST = (0.8, 1.98, 0.05), (0.95, 1.46, 0.3), (0.92, 1.0, 0.72), (0.92, 0.68, 0.9)
BALL_Z = -0.62
N = 12              # lados das peças ricas: só peças com mais de 12 faces são decimadas (N + 2 tampas = 14)
DECIMATE = 0.4


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def head():
    H.chain("head", "maroon_lt", [(0, 2.0, 0.3), (0, 1.97, 0.6), (0, 1.93, 0.88)],
            [(0.24, 0.22), (0.24, 0.2), (0.12, 0.09)], sides=N)                                             # focinho
    H.frustum("head", "maroon_dk", (0, 1.85, 0.36), (0, 1.8, 0.8), (0.17, 0.1), (0.09, 0.05), sides=N)      # mandíbula
    H.frustum("head", "gray_dk", (0, 2.18, 0.2), (0, 2.34, 0.18), (0.28, 0.26), (0.19, 0.18), sides=N)      # base do espigão
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.06, 0.66), (0.09, 0.06, 0.06))
        H.frustum("head", "gray_lt", (s * 0.14, 2.14, 0.34), (s * 0.52, 2.25, 0.36), (0.08, 0.08), (0.12, 0.12), sides=N)  # chifre-cano
    H.chain("head", "bone", [(0, 2.3, 0.18), (0, 2.6, 0.15), (0, 2.92, 0.12)],
            [(0.23, 0.23), (0.15, 0.15), (0.05, 0.05)], sides=N)                                            # espigão de osso


def fangs():
    H.frustum("spine", "bone", (0, 1.5, 0.36), (0, 1.7, 0.44), (0.5, 0.05), (0.58, 0.05), sides=4)
    for x in (-0.45, -0.17, 0.17, 0.45):
        H.frustum("spine", "bone", (x, 1.68, 0.44), (x, 1.98, 0.53), (0.13, 0.06), (0.03, 0.03), sides=4)


def torso():
    H.chain("spine", "dark", [(0, WAIST - 0.04, 0), (0, 1.55, 0.0), (0, 1.74, 0.02)],
            [(0.33, 0.26), (0.37, 0.3), (0.46, 0.32)], sides=N)                                             # abdômen em gomos
    H.chain("spine", "maroon", [(0, 1.66, 0.02), (0, 1.86, 0.06), (0, 2.1, 0.1)],
            [(0.48, 0.34), (0.64, 0.43), (0.72, 0.45)], sides=N)                                            # peitoral 1,2x
    H.frustum("spine", "maroon_lt", (0, 2.1, 0.1), (0, 2.3, 0.1), (0.72, 0.45), (0.4, 0.3), sides=N)        # topo chanfrado
    for s in (-1, 1):       # placas do peito
        H.frustum("spine", "maroon_lt", (s * 0.34, 2.0, 0.42), (s * 0.34, 2.06, 0.58), (0.26, 0.15), (0.2, 0.1), sides=N)
    fangs()
    H.frustum("spine", "gray", (0.55, 2.3, -0.2), (-0.45, 1.6, -0.36), (0.08, 0.08), (0.08, 0.08), sides=4)   # corrente
    for s in (-1, 1):       # tambor do ombro com tampa chanfrada
        H.wheel("spine", "gray_lt", (s * 0.84, 2.04, 0.08), 0.34, 0.2, sides=N)
        H.frustum("spine", "gray_dk", (s * 0.93, 2.04, 0.08), (s * 1.0, 2.04, 0.08), (0.27, 0.27), (0.16, 0.16), sides=N)
    H.chain("pelvis", "dark_dk", [(0, 0.9, 0), (0, 1.1, 0), (0, WAIST, 0)],
            [(0.24, 0.2), (0.32, 0.26), (0.33, 0.26)], sides=N)
    H.frustum("pelvis", "maroon_dk", (0, 1.06, 0.18), (0, 1.3, 0.2), (0.12, 0.05), (0.2, 0.06), sides=4)


def boiler():
    ys, rs = (1.58, 1.76, 2.0, 2.22, 2.36), (0.2, 0.38, 0.43, 0.36, 0.24)
    H.chain("spine", "gray_dk", [(0, y, BALL_Z) for y in ys[:3]], [(r, r) for r in rs[:3]], sides=N)
    H.chain("spine", "gray", [(0, y, BALL_Z) for y in ys[2:]], [(r, r) for r in rs[2:]], sides=N)
    H.frustum("spine", "ember_dk", (0, 2.34, BALL_Z), (0, 2.4, BALL_Z), (0.28, 0.28), (0.26, 0.26), sides=8)
    H.frustum("spine", "ember", (0, 2.4, BALL_Z), (0, 2.5, BALL_Z), (0.24, 0.24), (0.15, 0.15), sides=N)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        hip, knee = (s * 0.27, HIP + 0.06, 0), (s * 0.42, KNEE_Y, 0)
        H.chain(f"thigh.{side}", "dark", [knee, lerp(knee, hip, 0.6), hip],
                [(0.22, 0.22), (0.31, 0.29), (0.28, 0.26)], sides=N)
        H.frustum(f"thigh.{side}", "red", (s * 0.42, KNEE_Y - 0.01, 0), (s * 0.42, KNEE_Y + 0.1, 0), (0.16, 0.16), (0.16, 0.16), sides=8)
        H.chain(f"shin.{side}", "gray", [(s * 0.4, ANKLE, 0), (s * 0.42, 0.5, 0), (s * 0.42, KNEE_Y + 0.03, 0)],
                [(0.13, 0.13), (0.2, 0.21), (0.19, 0.19)], sides=N)
        H.frustum(f"foot.{side}", "hoof", (s * 0.4, 0.03, -0.04), (s * 0.4, ANKLE + 0.04, -0.04), (0.19, 0.21), (0.14, 0.15), sides=N)
        H.frustum(f"foot.{side}", "hoof", (s * 0.4, 0.1, 0.0), (s * 0.4, 0.06, 0.5), (0.19, 0.14), (0.13, 0.05), sides=N)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
        H.chain(f"arm.{side}", "dark", [sh, lerp(sh, el, 0.45), el],
                [(0.24, 0.26), (0.28, 0.3), (0.2, 0.22)], sides=N)                                            # bíceps
        H.frustum(f"arm.{side}", "red", (el[0], el[1] + 0.12, el[2] - 0.03), el, (0.23, 0.24), (0.23, 0.24), sides=8)
        H.chain(f"forearm.{side}", "dark", [el, lerp(el, wr, 0.5), wr],
                [(0.21, 0.22), (0.26, 0.27), (0.22, 0.23)], sides=N)
        H.frustum(f"forearm.{side}", "gray_lt", wr, (wr[0], wr[1] - 0.1, wr[2] + 0.04), (0.25, 0.26), (0.25, 0.26), sides=N)  # manilha
        base, low = (wr[0], wr[1] - 0.08, wr[2] + 0.03), (fi[0], fi[1] - 0.12, fi[2] + 0.04)
        H.chain(f"forearm.{side}", "dark_dk", [base, fi, low],
                [(0.24, 0.25), (0.3, 0.32), (0.2, 0.22)], sides=N)                                            # punho
        H.frustum(f"forearm.{side}", "dark", (fi[0], fi[1] + 0.02, fi[2] + 0.24), (fi[0], fi[1] - 0.12, fi[2] + 0.3), (0.26, 0.08), (0.22, 0.06), sides=N)  # nós dos dedos


def make():
    head()
    torso()
    boiler()
    legs()
    arms()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * 0.27, HIP, 0), (s * 0.42, KNEE_Y, 0))
        out[f"shin.{side}"] = ((s * 0.42, KNEE_Y, 0), (s * 0.4, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.4, ANKLE, 0), (s * 0.4, 0.06, 0.5))
    return out


H.build("n00L", "biped", PALETTE, make, joints(), hand="L:-;R:-", decimate=DECIMATE)
