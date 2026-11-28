"""Banshee (u001): medido em artifacts/model-sheets/refs/u001/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/u001.py -- <out.glb>

Escala da prancha: 0.0026 m por pixel (figura de ~2.6 m com o chapeu); frente = esquerda no perfil.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "teal": 0x68B0A8, "navy": 0x262C4E, "grey": 0x6E6E7A, "grey_dk": 0x4A4258, "hair": 0x232A4A,
    "purple": 0x7B35C0, "eye": 0xBDF4FF,
    "teal_lt": 0x9AD6CA, "teal_dk": 0x427E80, "teal_dp": 0x2E5562,      # topo claro (chapéu), barra que escurece até a gota
}

# braços pousados à frente-fora em pose espectral (não em T rígido): ombro, cotovelo, pulso e garra (+x)
SHOULDER, ELBOW, WRIST, CLAW = (0.34, 1.98, 0.0), (0.62, 1.70, 0.16), (0.82, 1.54, 0.38), (0.98, 1.46, 0.54)


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def dress():
    """Vestido que alarga ate a barra e escorre em degraus ate a gota roxa."""
    H.frustum("base", "teal_dp", (0, 0.2, 0), (0, 0.45, 0), (0.12, 0.12), (0.2, 0.19), sides=8)       # sem pedestal: afina até a ponta
    H.frustum("base", "teal_dp", (0, 0.42, 0), (0, 0.68, 0), (0.2, 0.19), (0.33, 0.28), sides=8)
    H.frustum("base", "teal_dk", (0, 0.66, 0), (0, 0.9, 0), (0.33, 0.28), (0.44, 0.35), sides=8)
    H.frustum("base", "teal", (0, 0.88, 0), (0, 1.25, 0), (0.44, 0.34), (0.3, 0.24), sides=8)
    H.frustum("base", "purple", (0, 0.1, 0), (0, 0.27, 0), (0.06, 0.06), (0.13, 0.13), sides=8)
    H.frustum("base", "purple", (0, 0.0, 0), (0, 0.12, 0), (0.02, 0.02), (0.06, 0.06), sides=4)
    H.frustum("base", "navy", (0, 0.58, 0.3), (0, 1.25, 0.28), (0.26, 0.04), (0.2, 0.04), sides=4)    # avental


def bodice():
    H.frustum("spine", "teal", (0, 1.2, 0), (0, 1.6, 0), (0.28, 0.22), (0.3, 0.22), sides=8)
    H.frustum("spine", "teal", (0, 1.55, 0), (0, 2.0, 0), (0.3, 0.22), (0.4, 0.24), sides=8)
    H.frustum("spine", "navy", (0, 1.25, 0.2), (0, 1.95, 0.2), (0.2, 0.04), (0.18, 0.04), sides=4)
    H.frustum("spine", "navy", (0, 1.5, 0), (0, 1.58, 0), (0.32, 0.25), (0.32, 0.25), sides=8)    # cinto
    H.frustum("spine", "navy", (0, 2.0, -0.12), (0, 1.55, -0.22), (0.2, 0.06), (0.14, 0.05), sides=6)  # cabelo


def head():
    H.frustum("head", "teal", (0, 1.9, 0), (0, 2.05, 0), (0.17, 0.15), (0.13, 0.12), sides=8)
    H.frustum("head", "grey", (0, 2.42, 0.02), (0, 1.97, 0.1), (0.23, 0.14), (0.21, 0.1), sides=8)   # veu de ferro
    H.frustum("head", "grey_dk", (0, 2.1, 0.1), (0, 1.98, 0.1), (0.2, 0.09), (0.2, 0.09), sides=6)
    H.frustum("head", "hair", (0, 2.35, -0.12), (0, 1.9, -0.2), (0.22, 0.07), (0.2, 0.06), sides=6)
    H.frustum("head", "hair", (0, 1.9, -0.2), (0, 1.4, -0.24), (0.2, 0.06), (0.03, 0.04), sides=6)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.11, 2.24, 0.17), (s * 0.14, 2.31, 0.21), (0.09, 0.03), (0.07, 0.025), sides=4)
    H.frustum("head", "teal_lt", (0, 2.42, 0.02), (0, 2.48, 0.02), (0.34, 0.40), (0.29, 0.34), sides=8)      # aba menor e recuada: rosto e olhos aparecem de cima
    H.frustum("head", "teal_lt", (0, 2.44, 0.05), (0, 2.5, 0.05), (0.3, 0.34), (0.22, 0.22), sides=8)
    H.frustum("head", "purple", (0, 2.48, 0.0), (0, 2.56, 0.0), (0.23, 0.23), (0.22, 0.22), sides=8)   # fita roxa: o acento no alto
    H.frustum("head", "teal_lt", (0, 2.54, 0.0), (0, 2.64, 0.0), (0.21, 0.21), (0.16, 0.16), sides=8)


def arms():
    """Manga cheia aberta para o lado, luva cinza grossa que termina em garra."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        sh, el, wr, cl = (mir(p, s) for p in (SHOULDER, ELBOW, WRIST, CLAW))
        H.frustum(arm, "teal", sh, el, (0.13, 0.14), (0.11, 0.115), sides=6)                       # braço fino de fantasma
        H.frustum(fore, "teal", el, lerp(el, wr, 0.55), (0.12, 0.125), (0.18, 0.185), sides=6)     # manga que abre no punho
        H.frustum(fore, "grey", lerp(el, wr, 0.5), wr, (0.15, 0.15), (0.19, 0.19), sides=6)
        H.frustum(fore, "grey_dk", wr, lerp(wr, cl, 0.5), (0.2, 0.2), (0.17, 0.17), sides=6)          # mão grossa: a fina sumia
        for k in (-1, 1):   # dedos em garra
            a = lerp(wr, cl, 0.45)
            H.frustum(fore, "grey", (a[0], a[1], a[2] + 0.07 * k), (cl[0], cl[1], cl[2] + 0.14 * k), (0.1, 0.1), (0.035, 0.035), sides=4)


def make():
    dress()
    bodice()
    head()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mir(SHOULDER, s), mir(ELBOW, s))
        out[f"forearm.{side}"] = (mir(ELBOW, s), mir(WRIST, s))
    return out


H.build("u001", "wraith", PALETTE, make, joints())
