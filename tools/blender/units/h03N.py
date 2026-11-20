"""Greater Elemental Of Earth (h03N): medido em artifacts/model-sheets/refs/h03N/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h03N.py -- <out.glb>

Papel brute (idle_brute / walk_brute): bruto de arenito ocre com ombros enormes, punhos nus à frente dos joelhos com
argolas de cobre claro, crista de três lajes claras em leque ao longo da cabeça (frente-trás), veio de lava no peito e
tora de madeira em diagonal amarrada nas costas. Par: h034 (laje clara atravessada nos ombros, sem tora).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # o ocre do h034; crista em pedra clara = cor de topo; lava = acento; tora castanho-avermelhada
    "sand": 0xC8963E, "sand_lt": 0xDDB45A, "sand_dk": 0x96702F, "deep": 0x5E4526, "crest": 0xE6D096, "crest_dk": 0xC2A66A,
    "rust": 0x8A4A30, "beam": 0x7A3A26, "beam_lt": 0xA2583A, "ring": 0xF0A66A, "lava": 0xFF7A1E,
}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.54, 0.2, 0.3
WAIST, NECK = 1.3, 2.05
# pose do papel: cotovelo à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco 16 graus)
SHOULDER, ELBOW, WRIST, FIST = (0.92, 2.1, 0.0), (1.08, 1.5, 0.3), (1.02, 1.0, 0.74), (1.02, 0.66, 0.92)
ZC = -0.05
BEAM_A, BEAM_B = (0.72, 1.0, -0.6), (-0.66, 2.3, -0.56)     # tora: mais curta (as pontas compridas viravam uma barra reta no perfil)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    """Cabeça erguida acima dos ombros; a crista fica no COCURUTO, estreita e tombada para trás (não atravessa o rosto)."""
    H.frustum("head", "sand", (0, 1.95, 0.0), (0, 2.4, 0.1), (0.4, 0.34), (0.32, 0.3), sides=6)        # pescoço grosso
    H.frustum("head", "sand_dk", (0, 2.12, 0.3), (0, 2.42, 0.32), (0.22, 0.22), (0.3, 0.27), sides=6)
    H.frustum("head", "sand_lt", (0, 2.42, 0.32), (0, 2.62, 0.2), (0.3, 0.27), (0.22, 0.22), sides=6)
    H.box("head", "lava", (0, 2.36, 0.58), (0.4, 0.11, 0.06))                                            # fenda dos olhos
    # crista: três lajes em leque no cocuruto e na nuca, a do meio mais alta; brasa na raiz, atrás da testa
    H.frustum("head", "lava", (0, 2.46, -0.14), (0, 2.62, -0.16), (0.26, 0.26), (0.32, 0.24), sides=4)
    # leva seq: de perfil a laje creme do meio lia um QUADRADO branco na cabeca. Agora tres barbatanas que afinam
    # ate a ponta (de perfil: serra de tres dentes, a do meio mais alta) em arenito claro, nao creme
    # rodada 2: mais altas e grossas, varridas para tras ao longo da cabeca (quebram o perfil)
    for z, top, tone in ((0.08, 3.0, "crest_dk"), (-0.2, 3.34, "crest"), (-0.5, 3.0, "crest_dk")):
        H.frustum("head", tone, (0, 2.4, z), (0, top, z - 0.3), (0.17, 0.17), (0.09, 0.05), sides=4)
    for s in (-1, 1):
        H.frustum("head", "crest_dk", (s * 0.22, 2.4, -0.12), (s * 0.46, 2.7, -0.28), (0.11, 0.2), (0.07, 0.05), sides=4)


def torso():
    rings = [(0.95, 0.42, 0.32), (1.3, 0.66, 0.42), (1.8, 0.84, 0.48), (2.25, 0.88, 0.44), (2.48, 0.5, 0.32)]
    tones = ("sand_dk", "sand_dk", "sand", "sand_lt")
    for tone, (y0, w0, d0), (y1, w1, d1) in zip(tones, rings, rings[1:]):
        H.frustum("spine", tone, (0, y0, ZC), (0, y1, ZC), (w0, d0), (w1, d1), sides=8)
    H.frustum("spine", "lava", (0, 1.3, 0.4), (0, 2.1, 0.42), (0.08, 0.05), (0.18, 0.05), sides=4)     # veio do peito
    H.frustum("spine", "rust", (0, 1.42, 0.38), (0, 1.4, 0.74), (0.2, 0.2), (0.06, 0.06), sides=6)     # broca do peito
    H.frustum("pelvis", "deep", (0, 0.78, 0), (0, 1.12, 0), (0.4, 0.3), (0.46, 0.34), sides=8)
    # tora em diagonal nas costas, com as duas pontas para fora do vulto e duas cintas
    H.frustum("spine", "beam", BEAM_A, BEAM_B, (0.17, 0.17), (0.17, 0.17), sides=6)
    for t in (-0.01, 0.97):
        H.frustum("spine", "beam_lt", lerp(BEAM_A, BEAM_B, t), lerp(BEAM_A, BEAM_B, t + 0.04), (0.15, 0.15), (0.15, 0.15), sides=6)
    for t in (0.34, 0.66):
        H.frustum("spine", "rust", lerp(BEAM_A, BEAM_B, t - 0.04), lerp(BEAM_A, BEAM_B, t + 0.04), (0.2, 0.2), (0.2, 0.2), sides=6)


def arm(s, side):
    sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
    a, b = f"arm.{side}", f"forearm.{side}"
    # ombro enorme em pedregulho: mais largo no meio, cai para fora e fecha em cunha no alto (sem canto reto de frente)
    H.frustum(a, "sand", (s * 0.86, 1.6, ZC), (s * 0.98, 2.02, ZC), (0.3, 0.32), (0.43, 0.41), sides=8)
    H.frustum(a, "sand", (s * 0.98, 2.02, ZC), (s * 0.9, 2.26, ZC), (0.43, 0.41), (0.34, 0.34), sides=8)
    H.frustum(a, "sand_lt", (s * 0.9, 2.26, ZC), (s * 0.7, 2.5, ZC), (0.34, 0.34), (0.14, 0.18), sides=8)
    H.frustum(a, "sand_dk", sh, el, (0.3, 0.32), (0.24, 0.26), sides=8)
    H.frustum(a, "sand", (el[0], el[1] + 0.1, el[2] - 0.08), (el[0], el[1] - 0.08, el[2] - 0.02), (0.27, 0.28), (0.25, 0.26), sides=6)   # cotovelo
    H.frustum(b, "sand_dk", el, wr, (0.24, 0.26), (0.31, 0.32), sides=8)
    H.frustum(b, "ring", (wr[0], wr[1] + 0.08, wr[2] - 0.04), (wr[0], wr[1] - 0.06, wr[2] + 0.03), (0.38, 0.38), (0.38, 0.38), sides=8)
    H.frustum(b, "deep", (wr[0], wr[1] - 0.04, wr[2] + 0.02), fi, (0.31, 0.32), (0.35, 0.36), sides=8)       # punho
    H.frustum(b, "deep", fi, (fi[0], fi[1] - 0.16, fi[2] + 0.05), (0.35, 0.36), (0.24, 0.26), sides=8)
    H.frustum(b, "deep", (fi[0] - s * 0.34, fi[1] + 0.16, fi[2] + 0.12), (fi[0] - s * 0.36, fi[1] - 0.12, fi[2] + 0.2), (0.1, 0.12), (0.08, 0.1), sides=4)  # polegar


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "sand_dk", (x, KNEE, 0), (x, HIP + 0.06, 0), (0.24, 0.26), (0.32, 0.32), sides=6)
        H.frustum(f"shin.{side}", "sand_dk", (x, ANKLE, 0), (x, KNEE + 0.04, 0), (0.25, 0.27), (0.28, 0.3), sides=6)
        H.frustum(f"foot.{side}", "deep", (x, 0.1, -0.12), (x, 0.09, 0.5), (0.3, 0.2), (0.25, 0.1), sides=6)
        H.frustum(f"foot.{side}", "deep", (x, 0.02, -0.16), (x, 0.03, 0.52), (0.31, 0.05), (0.26, 0.05), sides=6)


def make():
    head()
    torso()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0.1), (0, 2.5, 0.1))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("h03N", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus
