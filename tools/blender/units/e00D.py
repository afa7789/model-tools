"""Treant (e00D): medido em artifacts/model-sheets/refs/e00D/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e00D.py -- <out.glb>

Papel brute (idle_brute / walk_brute): punhos de garras claras pendendo à frente dos joelhos. Cabeça em toco cortado
(face de corte clara com um anel, vista de cima), espinhos claros nos montes de musgo dos ombros, broto lima no toco.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "bark": 0x5A3D2B, "bark_dk": 0x47301F, "bark_lt": 0x7A553A, "moss": 0x6B7A2E, "moss_dk": 0x56632A,
    "glow": 0xB8E22A, "eye": 0xC8F02A, "wood": 0xE2C48C, "ring": 0xA87A48, "thorn": 0xE8D49C,
}

HIP, KNEE, ANKLE = 1.0, 0.52, 0.16
WAIST, NECK, TOP = 1.45, 2.16, 2.72
LEG_X, KNEE_X = 0.34, 0.38
# pose do papel brute: o clipe inclina o tronco 16 graus, por isso os punhos ficam altos e bem à frente no descanso
SHOULDER, ELBOW, WRIST, FIST = (0.78, 2.0, 0.04), (1.0, 1.48, 0.3), (0.98, 1.02, 0.72), (0.98, 0.76, 0.92)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def stack(bone, color, pts, sides=8):
    """Pilha de troncos de cone sobrepostos: pts = [(x, y, z, rx, rz), ...]."""
    for a, b in zip(pts, pts[1:]):
        H.frustum(bone, color, a[:3], b[:3], a[3:], b[3:], sides=sides)


def head():
    """Toco cortado: afina no pescoço, abre no topo chato; a face de corte em madeira clara com um anel (visto de cima)."""
    stack("head", "bark", [(0, 2.1, 0.02, 0.27, 0.25), (0, 2.38, 0.04, 0.31, 0.29), (0, 2.6, 0.04, 0.4, 0.38)], 8)
    H.frustum("head", "bark_dk", (0, 2.58, 0.04), (0, 2.66, 0.04), (0.43, 0.41), (0.43, 0.41), sides=8)        # borda de casca
    H.frustum("head", "wood", (0, 2.66, 0.04), (0, 2.69, 0.04), (0.39, 0.37), (0.39, 0.37), sides=8)           # face de corte
    H.frustum("head", "ring", (0, 2.69, 0.04), (0, 2.705, 0.04), (0.25, 0.24), (0.25, 0.24), sides=8)          # anel
    H.frustum("head", "wood", (0, 2.705, 0.04), (0, 2.72, 0.04), (0.14, 0.13), (0.14, 0.13), sides=8)          # cerne
    H.frustum("head", "bark_dk", (0, 2.36, 0.26), (0, 2.26, 0.5), (0.14, 0.12), (0.07, 0.06), sides=4)         # nó do nariz
    # broto lima na borda de trás do toco: o acento, no alto
    H.frustum("head", "glow", (0.16, 2.62, -0.34), (0.3, 2.72, -0.62), (0.16, 0.07), (0.05, 0.03), sides=4)
    H.frustum("head", "glow", (-0.14, 2.62, -0.34), (-0.34, 2.72, -0.52), (0.15, 0.07), (0.05, 0.03), sides=4)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.13, 2.42, 0.29), (0.1, 0.08, 0.05))


def torso():
    stack("pelvis", "bark", [(0, 0.82, 0, 0.5, 0.38), (0, 1.1, 0, 0.56, 0.42), (0, 1.5, 0, 0.6, 0.44)])
    stack("spine", "bark", [(0, 1.5, 0, 0.6, 0.44), (0, 1.85, 0, 0.68, 0.46), (0, 2.18, 0, 0.5, 0.36)])
    H.frustum("spine", "bark_lt", (0, 1.2, 0.34), (0, 1.8, 0.4), (0.3, 0.1), (0.26, 0.1), sides=6)      # barriga
    H.frustum("spine", "glow", (0, 1.6, 0.42), (0, 2.02, 0.45), (0.18, 0.1), (0.15, 0.1), sides=6)      # gema no peito
    H.frustum("pelvis", "bark_dk", (0, 0.98, 0), (0, 1.1, 0), (0.58, 0.42), (0.58, 0.42), sides=8)


def leg(s, side):
    x0, x1 = s * LEG_X, s * KNEE_X
    stack(f"thigh.{side}", "bark", [(x1, KNEE - 0.04, 0, 0.27, 0.27), (x1, 0.78, 0, 0.25, 0.27), (x0, HIP + 0.05, 0, 0.36, 0.33)], 6)
    stack(f"shin.{side}", "bark_dk", [(x1 + s * 0.04, ANKLE, 0, 0.34, 0.3), (x1, 0.32, 0, 0.24, 0.24), (x1, KNEE + 0.02, 0, 0.27, 0.27)], 6)
    # raízes no lugar do pé: base larga e dedos de raiz abertos
    stack(f"foot.{side}", "bark", [(x1, 0.18, -0.05, 0.3, 0.28), (x1, 0.08, 0.04, 0.42, 0.38), (x1, 0.04, 0.2, 0.42, 0.38)], 6)
    for dx, dz in ((0.3, 0.42), (0, 0.55), (-0.3, 0.42)):
        H.frustum(f"foot.{side}", "bark_dk", (x1, 0.07, 0.1), (x1 + dx, 0.03, dz), (0.13, 0.07), (0.06, 0.03), sides=4)


def claws(side, fi):
    for dx in (-0.2, 0.0, 0.2):                                                                             # garras em cunha
        H.frustum(f"forearm.{side}", "thorn", (fi[0] + dx, fi[1] - 0.06, fi[2] + 0.14), (fi[0] + dx * 1.35, fi[1] - 0.5, fi[2] + 0.44),
                  (0.15, 0.16), (0.06, 0.06), sides=4)     # garras 1,35x mais grossas e mais longas: a mão lia toco


def thorns(s):
    """Três espinhos claros em cunha no monte de musgo do ombro (skill Thorns): para cima, para fora e para trás."""
    c = s * 0.8
    for dx, dy, dz in ((0.0, 0.5, 0.06), (0.4, 0.34, 0.0), (0.06, 0.38, -0.36)):
        H.frustum("spine", "thorn", (c + s * dx * 0.3, 2.22, dz * 0.3), (c + s * dx, 2.22 + dy, dz), (0.15, 0.15), (0.03, 0.03), sides=4)


def shoulder_pad(s):
    """Monte de musgo do ombro, preso ao tronco (os braços do papel ficam parados à frente)."""
    c = s * 0.8
    stack("spine", "moss", [(c + s * 0.02, 1.88, 0, 0.32, 0.32), (c, 2.14, 0, 0.38, 0.36), (c - s * 0.04, 2.36, 0, 0.22, 0.22)], 6)
    H.frustum("spine", "moss_dk", (c + s * 0.05, 1.7, 0), (c + s * 0.05, 1.9, 0), (0.1, 0.16), (0.22, 0.28), sides=4)
    thorns(s)


def arm(s, side):
    sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
    stack(f"arm.{side}", "bark", [(*sh, 0.27, 0.27), (*el, 0.22, 0.22)], 6)
    stack(f"forearm.{side}", "bark_dk", [(*el, 0.22, 0.22), (*wr, 0.28, 0.27)], 6)
    # mão larga de madeira mais clara: o que a câmera de partida vê à frente dos joelhos
    stack(f"forearm.{side}", "bark_lt", [(wr[0], wr[1] + 0.04, wr[2], 0.28, 0.28), (*fi, 0.34, 0.3),
                                         (fi[0], fi[1] - 0.2, fi[2] + 0.1, 0.26, 0.2)], 6)
    claws(side, fi)
    shoulder_pad(s)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("e00D", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus
