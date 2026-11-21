"""Iron Golem (n01X): medido em artifacts/model-sheets/refs/n01X/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01X.py -- <out.glb>

Papel brute (idle_brute / walk_brute): barril de ferro escuro quente com 3 aros de latão claro, punhos pendendo à
frente dos joelhos, porta de fornalha em arco acesa no ventre e chaminé com brasa no topo do barril (o par n024 é
aço claro azulado com chifres brancos e coroa).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "iron": 0x514B4C, "iron_dk": 0x3B3536, "iron_lt": 0x6E6766, "brass": 0xD0A650, "brass_dk": 0x94713A,
    "fire": 0xFFB61A, "fire_hot": 0xFFE65A, "ember": 0xFF7416, "door": 0x4A2A22, "soot": 0x342E30, "copper": 0xA85E34,
}

HIP, KNEE, ANKLE = 1.14, 0.64, 0.2
WAIST, NECK, TOP = 1.3, 2.4, 2.72
LEG_X, KNEE_X, ANK_X = 0.25, 0.28, 0.3
# pose do papel: cotovelo um pouco à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco 16 graus)
SHOULDER, ELBOW, WRIST, FIST = (0.66, 2.05, 0.04), (0.84, 1.52, 0.3), (0.84, 1.06, 0.78), (0.84, 0.76, 1.0)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def head():
    H.frustum("head", "iron_lt", (0, 2.38, 0.1), (0, 2.6, 0.08), (0.25, 0.23), (0.19, 0.17), sides=6)       # elmo em cunha
    H.frustum("head", "iron_lt", (0, 2.58, 0.08), (0, 2.72, 0.06), (0.21, 0.19), (0.1, 0.09), sides=6)         # topo do elmo
    H.frustum("head", "iron_dk", (0, 2.44, 0.26), (0, 2.4, 0.46), (0.2, 0.09), (0.13, 0.05), sides=4)        # queixo-grelha


def furnace():
    """Porta de fornalha em arco no ventre, chama viva dentro."""
    for tone, w, z in (("brass", 0.38, 0.47), ("door", 0.31, 0.5), ("fire", 0.25, 0.53)):
        H.frustum("spine", tone, (0, 1.2 + (0.38 - w), z), (0, 1.62, z + 0.02), (w, 0.06), (w, 0.06), sides=4)
        H.frustum("spine", tone, (0, 1.62, z + 0.02), (0, 1.62 + w * 0.8, z + 0.02), (w, 0.06), (w * 0.45, 0.06), sides=4)
    H.frustum("spine", "fire_hot", (0, 1.34, 0.57), (0, 1.7, 0.58), (0.16, 0.04), (0.06, 0.04), sides=4)


def stack():
    """Chaminé no topo do barril, atrás da cabeça e inclinada para trás, com a brasa laranja na boca (acento visto de cima)."""
    H.frustum("spine", "copper", (0, 2.08, -0.3), (0, 2.5, -0.45), (0.36, 0.36), (0.26, 0.26), sides=8)      # p3c: base larga que afunila
    H.frustum("spine", "copper", (0, 2.5, -0.45), (0, 2.8, -0.55), (0.26, 0.26), (0.22, 0.22), sides=8)      # p3c: mais grossa e quase em pe (deitada para tras lia como canhao no ombro)
    H.frustum("spine", "soot", (0, 2.76, -0.54), (0, 2.88, -0.58), (0.26, 0.26), (0.32, 0.32), sides=8)
    H.frustum("spine", "ember", (0, 2.88, -0.58), (0, 2.95, -0.6), (0.27, 0.27), (0.16, 0.16), sides=8)
    for s in (-1, 1):       # p3c: respiros acesos nos flancos: a fornalha le tambem de perfil
        H.frustum("spine", "fire", (s * 0.46, 1.5, 0.02), (s * 0.5, 1.95, 0.02), (0.05, 0.14), (0.05, 0.2), sides=4)


def torso():
    pts = [(1.0, 0.22, 0.22), (1.3, 0.4, 0.4), (1.75, 0.48, 0.46), (2.2, 0.52, 0.47), (2.4, 0.42, 0.4)]
    for (y0, a0, d0), (y1, a1, d1) in zip(pts, pts[1:]):
        H.frustum("spine", "iron", (0, y0, 0), (0, y1, 0), (a0, d0), (a1, d1), sides=8)
    H.frustum("spine", "iron_lt", (0, 2.38, 0), (0, 2.46, 0), (0.44, 0.42), (0.36, 0.36), sides=8)        # tampa
    for y, r in ((1.16, 0.4), (1.9, 0.54), (2.2, 0.55)):                                             # 3 aros de latão
        H.frustum("spine", "brass", (0, y, 0), (0, y + 0.15, 0), (r, r - 0.04), (r, r - 0.04), sides=8)
    furnace()
    stack()
    H.frustum("pelvis", "iron_dk", (0, 1.0, 0), (0, 1.3, 0), (0.27, 0.27), (0.4, 0.4), sides=8)


def leg(s, side):
    H.frustum(f"thigh.{side}", "iron", (s * KNEE_X, KNEE + 0.02, 0), (s * LEG_X, HIP + 0.06, 0), (0.15, 0.17), (0.18, 0.2), sides=8)
    H.frustum(f"thigh.{side}", "brass_dk", (s * KNEE_X, KNEE - 0.06, 0), (s * KNEE_X, KNEE + 0.07, 0), (0.18, 0.2), (0.18, 0.2), sides=8)
    H.frustum(f"shin.{side}", "iron_dk", (s * ANK_X, ANKLE, 0), (s * KNEE_X, KNEE - 0.04, 0), (0.18, 0.19), (0.15, 0.17), sides=8)
    H.frustum(f"foot.{side}", "soot", (s * ANK_X, 0.16, -0.12), (s * ANK_X, 0.1, 0.0), (0.18, 0.2), (0.2, 0.22), sides=6)
    H.frustum(f"foot.{side}", "soot", (s * ANK_X, 0.11, -0.05), (s * ANK_X, 0.05, 0.52), (0.21, 0.26), (0.18, 0.1), sides=4)


def arm(s, side):
    sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
    px = sh[0]
    H.frustum(f"arm.{side}", "iron", (px, 1.9, 0.02), (px + s * 0.04, 2.12, 0.02), (0.26, 0.28), (0.3, 0.3), sides=8)   # ombreira
    H.frustum(f"arm.{side}", "iron_lt", (px + s * 0.04, 2.12, 0.02), (px, 2.36, 0.02), (0.3, 0.3), (0.15, 0.17), sides=8)
    PP.limb(f"arm.{side}", "iron_dk", (s * 0.68, 2.0, 0.04), el, (0.2, 0.2), (0.15, 0.16))                  # braço incha e afina
    PP.cap(f"arm.{side}", "brass_dk", (el[0], el[1] + 0.04, el[2] - 0.1), 0.18, front=(0, 0, -1))           # cotoveleira
    H.frustum(f"arm.{side}", "brass", (el[0], el[1] + 0.1, el[2] - 0.04), (el[0], el[1] - 0.04, el[2] + 0.02), (0.19, 0.2), (0.19, 0.2), sides=6)
    H.frustum(f"forearm.{side}", "iron", el, wr, (0.2, 0.21), (0.25, 0.26), sides=6)                         # manopla
    H.frustum(f"forearm.{side}", "brass", wr, (wr[0], wr[1] - 0.1, wr[2] + 0.05), (0.28, 0.29), (0.28, 0.29), sides=6)
    H.frustum(f"forearm.{side}", "iron_lt", (wr[0], wr[1] - 0.08, wr[2] + 0.04), fi, (0.26, 0.27), (0.33, 0.33), sides=6)   # punho
    H.frustum(f"forearm.{side}", "iron", fi, (fi[0], fi[1] - 0.16, fi[2] + 0.06), (0.33, 0.33), (0.22, 0.23), sides=6)
    H.frustum(f"forearm.{side}", "iron_dk", (fi[0] - s * 0.3, wr[1] - 0.14, wr[2] + 0.12), (fi[0] - s * 0.33, fi[1] - 0.06, fi[2] + 0.02),
              (0.13, 0.14), (0.08, 0.09), sides=4)                                                         # polegar por dentro


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, 1.0, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.5))
    return out


H.build("n01X", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus: a medida leria o punho como lâmina
