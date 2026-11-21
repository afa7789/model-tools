"""Adamant Golem (n024): medido em artifacts/model-sheets/refs/n024/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n024.py -- <out.glb>

Papel brute (idle_brute / walk_brute): barril de aço claro azulado com aros dourados, punhos enormes pendendo à frente
dos joelhos, elmo com chifres brancos largos e aro-coroa dourado, gema laranja no topo das costas (lendária). O par
n01X é ferro escuro com fornalha e chaminé.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "steel": 0x8193A3, "steel_dk": 0x5C6C7C, "steel_lt": 0xA6B5C1, "gold": 0xE6AE3C, "gold_dk": 0xB07F26, "horn": 0xF1EBDA,
    "visor": 0x3A3644, "eye": 0xFF6A1A, "gem": 0xFF4E12, "gem_lt": 0xFF8A2A, "sole": 0x424B58,
}

LEG_X, HIP, KNEE, ANKLE = 0.32, 1.08, 0.6, 0.17
# pose do papel: cotovelo à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco 16 graus)
SHOULDER, ELBOW, WRIST, FIST = (0.62, 2.0, 0.0), (0.82, 1.5, 0.28), (0.84, 1.06, 0.76), (0.84, 0.76, 0.98)
GEM_Z = -0.4


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def band(bone, y, r, h=0.07, x=0.0):
    H.frustum(bone, "gold", (x, y, 0), (x, y + h, 0), (r, r), (r, r), sides=8)


def head():
    H.frustum("head", "steel_lt", (0, 2.26, 0.02), (0, 2.5, 0.02), (0.24, 0.24), (0.2, 0.2), sides=8)         # elmo afina
    H.frustum("head", "gold", (0, 2.5, 0.02), (0, 2.72, 0.02), (0.24, 0.24), (0.34, 0.34), sides=8)            # aro-coroa
    H.frustum("head", "steel_lt", (0, 2.66, 0.02), (0, 2.76, 0.02), (0.22, 0.22), (0.08, 0.08), sides=8)
    H.frustum("head", "visor", (0, 2.4, 0.2), (0, 2.34, 0.34), (0.19, 0.1), (0.13, 0.06), sides=4)            # viseira em cunha
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.07, 2.42, 0.27), (0.075, 0.04, 0.04))
        H.chain("head", "horn", [(s * 0.18, 2.4, 0.0), (s * 0.56, 2.48, 0.04), (s * 0.74, 2.6, 0.3), (s * 0.7, 2.74, 0.7)],
                [(0.17, 0.17), (0.16, 0.16), (0.13, 0.13), (0.03, 0.03)], sides=6)


def gem():
    """Gema laranja engastada em ouro no topo das costas: o acento de lendária visto de cima."""
    H.frustum("spine", "gold_dk", (0, 2.16, GEM_Z + 0.06), (0, 2.34, GEM_Z), (0.3, 0.28), (0.3, 0.28), sides=8)
    H.frustum("spine", "gem", (0, 2.34, GEM_Z), (0, 2.5, GEM_Z), (0.25, 0.23), (0.2, 0.18), sides=6)
    H.frustum("spine", "gem_lt", (0, 2.5, GEM_Z), (0, 2.62, GEM_Z), (0.2, 0.18), (0.05, 0.05), sides=6)


def barrel():
    rings = [(1.15, 0.37), (1.45, 0.44), (1.75, 0.48), (2.05, 0.5), (2.28, 0.4)]
    for (y0, r0), (y1, r1) in zip(rings, rings[1:]):
        H.frustum("spine", "steel", (0, y0, 0), (0, y1, 0), (r0, r0), (r1, r1), sides=8)
    for y, r in ((1.15, 0.41), (1.5, 0.48), (1.96, 0.53)):
        band("spine", y, r, 0.1)
    H.frustum("spine", "steel_lt", (0, 2.26, 0), (0, 2.32, 0), (0.42, 0.42), (0.3, 0.3), sides=8)        # tampa clara
    gem()
    H.frustum("pelvis", "steel_dk", (0, 0.88, 0), (0, 1.2, 0), (0.28, 0.24), (0.36, 0.3), sides=8)


def shoulder_arm(s, side):
    el = mirror(ELBOW, s)
    H.frustum(f"arm.{side}", "steel", (s * 0.56, 1.76, 0), (s * 0.62, 1.94, 0), (0.24, 0.22), (0.35, 0.28), sides=8)    # domo
    H.frustum(f"arm.{side}", "gold", (s * 0.62, 1.94, 0), (s * 0.62, 2.06, 0), (0.36, 0.29), (0.33, 0.27), sides=8)     # faixa do ombro
    H.frustum(f"arm.{side}", "steel_lt", (s * 0.62, 2.06, 0), (s * 0.56, 2.24, 0), (0.32, 0.26), (0.15, 0.13), sides=8)
    PP.limb(f"arm.{side}", "steel_dk", (s * 0.66, 1.96, 0), el, (0.2, 0.2), (0.16, 0.17))                 # braço incha e afina
    PP.cap(f"arm.{side}", "gold_dk", (el[0], el[1] + 0.04, el[2] - 0.1), 0.19, front=(0, 0, -1))          # cotoveleira


def forearm_fist(s, side):
    b = f"forearm.{side}"
    el, wr, fi = (mirror(p, s) for p in (ELBOW, WRIST, FIST))
    H.frustum(b, "steel", el, wr, (0.22, 0.23), (0.27, 0.27), sides=8)                                     # manopla
    H.frustum(b, "gold", (el[0], el[1] - 0.14, el[2] + 0.15), (el[0], el[1] - 0.28, el[2] + 0.3), (0.28, 0.28), (0.29, 0.29), sides=8)
    H.frustum(b, "gold", wr, (wr[0], wr[1] - 0.1, wr[2] + 0.06), (0.3, 0.3), (0.3, 0.3), sides=8)
    H.frustum(b, "steel_lt", (wr[0], wr[1] - 0.08, wr[2] + 0.05), fi, (0.27, 0.27), (0.33, 0.33), sides=6)   # punho
    H.frustum(b, "steel", fi, (fi[0], fi[1] - 0.16, fi[2] + 0.06), (0.33, 0.33), (0.22, 0.23), sides=6)
    H.frustum(b, "steel_dk", (fi[0] - s * 0.3, wr[1] - 0.14, wr[2] + 0.12), (fi[0] - s * 0.33, fi[1] - 0.06, fi[2] + 0.02),
              (0.13, 0.14), (0.08, 0.09), sides=4)                                                       # polegar por dentro


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "steel", (x, KNEE, 0), (x, HIP + 0.05, 0), (0.18, 0.19), (0.23, 0.24), sides=6)
        H.frustum(f"shin.{side}", "steel_dk", (x, ANKLE, 0), (x, KNEE + 0.02, 0), (0.2, 0.2), (0.17, 0.17), sides=6)
        H.frustum(f"shin.{side}", "gold_dk", (x, 0.46, 0), (x, 0.68, 0), (0.2, 0.2), (0.2, 0.2), sides=6)
        H.chain(f"foot.{side}", "steel_dk", [(x, 0.13, -0.14), (x, 0.15, 0.08), (x, 0.08, 0.4)],
                [(0.2, 0.13), (0.25, 0.16), (0.2, 0.06)], sides=6)                                       # calcanhar, peito do pé, biqueira em cunha
        H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.14), (x, 0.03, 0.36), (0.25, 0.04), (0.23, 0.04), sides=8)


def make():
    head()
    barrel()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        shoulder_arm(s, side)
        forearm_fist(s, side)


def joints():
    out = {"pelvis": ((0, 1.0, 0), (0, 1.2, 0)), "spine": ((0, 1.2, 0), (0, 2.25, 0)), "head": ((0, 2.25, 0), (0, 2.75, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.08, 0.5))
    return out


H.build("n024", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus: a medida leria o punho como lâmina
