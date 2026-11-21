"""Elemental Of Earth (h034): medido em artifacts/model-sheets/refs/h034/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h034.py -- <out.glb>

Papel brute (idle_brute / walk_brute): golem de arenito ocre, tronco em cunha largo no alto, pernas curtas, punhos
pendendo à frente dos joelhos; crista de lascas de arenito sobre os ombros e as costas com três cristais laranja (era
uma laje clara com um cristal no meio, que lia ovo frito). Par: h03N (tora nas costas e crista ao longo do corpo).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # arenito ocre (ícones de Earthquake/Aftershock); laje creme = cor de topo; cristal laranja = acento
    "sand": 0xC8963E, "sand_lt": 0xDDB45A, "sand_dk": 0x8A5F22, "deep": 0x5E4526, "slab": 0xEAD9A4, "slab_dk": 0xC2AD78,
    "gem": 0xFF7A1A, "slit": 0x4A3320,
}

HIP, KNEE, ANKLE, LEG_X = 1.0, 0.56, 0.17, 0.33
WAIST, NECK = 1.2, 2.0
# pose do papel: cotovelo à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco 16 graus)
SHOULDER, ELBOW, WRIST, FIST = (0.84, 1.98, 0.0), (1.0, 1.46, 0.3), (0.96, 0.98, 0.78), (0.96, 0.64, 1.0)
ZC = -0.08      # o tronco é jogado para trás: a cabeça sai à frente do peito


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def head():
    # cabeça de pedregulho maior e mais alta, à frente da laje: queixo ocre, testa em cunha, tampo claro
    # a cabeça sobe ACIMA da laje (de frente aparece um calombo de cabeça, não um tampo): queixo, testa em cunha, tampo claro
    H.frustum("head", "sand", (0, 1.86, 0.46), (0, 2.24, 0.54), (0.25, 0.24), (0.33, 0.3), sides=6)
    H.frustum("head", "sand", (0, 2.24, 0.54), (0, 2.62, 0.44), (0.33, 0.3), (0.25, 0.24), sides=6)
    H.frustum("head", "sand_lt", (0, 2.62, 0.44), (0, 2.82, 0.38), (0.25, 0.24), (0.12, 0.14), sides=6)
    H.box("head", "gem", (0, 2.34, 0.84), (0.4, 0.12, 0.06))                                         # fenda dos olhos
    H.frustum("head", "sand_dk", (0, 1.7, 0.1), (0, 2.3, 0.3), (0.3, 0.2), (0.28, 0.24), sides=6)  # pescoço
    H.box("head", "slit", (0, 2.06, 0.78), (0.28, 0.1, 0.06))                                      # queixo


# playtest alpha-19: a laje creme com o cristal no meio lia "ovo frito" de cima. No lugar, uma crista de lascas de
# arenito em pé sobre os ombros e as costas, com três cristais laranja brotando entre elas, inclinados para trás
# (x, base y, z, topo (dx, y, dz), meia largura, meia espessura, tom)
CREST = ((-0.62, 2.12, -0.42, (-0.12, 2.5, -0.1), 0.2, 0.12, "sand_dk"), (-0.32, 2.2, -0.46, (-0.04, 2.72, -0.16), 0.22, 0.13, "sand_lt"),
         (0.0, 2.24, -0.5, (0.0, 2.8, -0.2), 0.24, 0.14, "sand"), (0.32, 2.2, -0.46, (0.04, 2.7, -0.16), 0.22, 0.13, "sand_lt"),
         (0.62, 2.12, -0.42, (0.12, 2.48, -0.1), 0.2, 0.12, "sand_dk"))
SHARDS = ((-0.46, 2.22, -0.56, (-0.2, 2.98, -0.5)), (0.16, 2.3, -0.62, (0.06, 3.08, -0.56)), (0.5, 2.2, -0.52, (0.22, 2.9, -0.44)))


def crest():
    """Lascas de pedra em pé (cunhas de 5 lados que afinam até uma ponta quebrada) e cristais laranja entre elas."""
    for x, y, z, (dx, top, dz), w, d, tone in CREST:
        H.frustum("spine", tone, (x, y, z + ZC), (x + dx, top, z + ZC + dz), (w, d), (w * 0.3, d * 0.4), sides=5)
    for x, y, z, (dx, top, dz) in SHARDS:
        H.frustum("spine", "gem", (x, y, z + ZC), (x + dx, top, z + ZC + dz), (0.15, 0.12), (0.02, 0.02), sides=5)


def torso():
    rings = [(WAIST - 0.1, 0.32, 0.26), (1.55, 0.62, 0.38), (1.98, 0.84, 0.44), (2.3, 0.56, 0.36)]
    tones = ("sand_dk", "sand_dk", "sand")
    for tone, (y0, w0, d0), (y1, w1, d1) in zip(tones, rings, rings[1:]):
        H.frustum("spine", tone, (0, y0, ZC), (0, y1, ZC), (w0, d0), (w1, d1), sides=8)
    H.frustum("spine", "gem", (0, 1.34, 0.3), (0, 1.74, 0.36), (0.1, 0.05), (0.16, 0.05), sides=4)   # veio do peito
    H.frustum("pelvis", "sand_dk", (0, 0.76, 0), (0, WAIST, 0), (0.34, 0.26), (0.4, 0.3), sides=8)


def arm(s, side):
    sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
    a, b = f"arm.{side}", f"forearm.{side}"
    # pedregulho do ombro: mais largo embaixo e fora, sobe em rampa para o pescoço (ombro caído, sem canto reto)
    H.frustum(a, "sand_lt", (s * 0.78, 1.62, 0), (s * 0.96, 1.98, 0), (0.3, 0.32), (0.36, 0.35), sides=6)
    H.frustum(a, "sand_lt", (s * 0.96, 1.98, 0), (s * 0.6, 2.3, 0), (0.36, 0.35), (0.16, 0.2), sides=6)
    H.frustum(a, "sand_dk", sh, el, (0.27, 0.29), (0.22, 0.24), sides=6)
    H.frustum(a, "sand", (el[0], el[1] + 0.1, el[2] - 0.08), (el[0], el[1] - 0.08, el[2] - 0.02), (0.25, 0.26), (0.23, 0.24), sides=6)   # cotovelo
    H.frustum(b, "sand_dk", el, wr, (0.23, 0.25), (0.3, 0.32), sides=6)
    # punho grande e escuro, com a placa dos nós em pedra clara por cima e à frente (lê de perfil e de cima) e polegar
    H.frustum(b, "deep", (wr[0], wr[1] + 0.06, wr[2] - 0.03), fi, (0.33, 0.35), (0.38, 0.42), sides=6)
    H.frustum(b, "deep", fi, (fi[0], fi[1] - 0.16, fi[2] + 0.06), (0.38, 0.42), (0.26, 0.3), sides=6)
    H.frustum(b, "slab_dk", (fi[0], fi[1] + 0.22, fi[2] + 0.3), (fi[0], fi[1] - 0.1, fi[2] + 0.44), (0.34, 0.12), (0.3, 0.12), sides=4)
    H.frustum(b, "deep", (fi[0] - s * 0.38, fi[1] + 0.16, fi[2] + 0.12), (fi[0] - s * 0.4, fi[1] - 0.12, fi[2] + 0.2), (0.1, 0.12), (0.08, 0.1), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "sand_dk", (x, KNEE, 0), (x, HIP + 0.06, 0), (0.21, 0.23), (0.28, 0.27), sides=6)
        H.frustum(f"shin.{side}", "sand_dk", (x, ANKLE, 0), (x, KNEE + 0.04, 0), (0.24, 0.25), (0.21, 0.23), sides=6)
        H.box(f"shin.{side}", "sand", (x, KNEE, 0.2), (0.22, 0.18, 0.12))
        H.frustum(f"foot.{side}", "deep", (x, 0.1, -0.1), (x, 0.09, 0.44), (0.27, 0.17), (0.23, 0.1), sides=6)
        H.frustum(f"foot.{side}", "deep", (x, 0.02, -0.14), (x, 0.03, 0.46), (0.28, 0.04), (0.24, 0.04), sides=6)


def make():
    head()
    torso()
    crest()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0.1), (0, 2.3, 0.1))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("h034", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus
