"""Catapult (o001): refeita no playtest alpha-19 ("muito feia"). Máquina de cerco orc a diesel que ainda lê catapulta:
chassi de vigas sobre quatro rodas grandes de aro de ferro, motor a diesel na proa (grade com brasa, duas chaminés),
guincho com corrente, cavalete em A no meio com o eixo do braço, braço de arremesso deitado para trás com o cesto de
ferro e a pedra em chamas na popa; presas de orc no para-choque.

    blender -b --factory-startup -P tools/blender/units/o001.py -- <out.glb>

Família vehicle: o braço vai no osso próprio `arm` (no eixo; o clipe keyed_lob o joga por cima, até a trava), `hull`
o resto, wheel1-4.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # madeira e ferro de guerra, pintura vermelho-orc nas placas, brasa e pedra em chamas = acento
    "wood": 0x7A4A2C, "wood_dk": 0x4E3020, "iron": 0x4A464C, "iron_lt": 0x76727A, "rust": 0x9A4A2A, "red": 0xA8322A,
    "rim": 0x34302F, "spoke": 0x5E3C26, "orange": 0xFF7A1E, "yellow": 0xFFC845, "soot": 0x2C2829, "hide": 0xC8AE7E,
    "tusk": 0xEFE4C4, "stone": 0x7C6E64, "chain": 0x8A8690,
}

R = 0.42                                    # raio das rodas
WX0, WX1 = 0.66, 0.9                        # face interna e externa das rodas
AXLES = (("wheel1", "wheel2", 0.78), ("wheel3", "wheel4", -0.8))
RAIL_X, RAIL_Y = 0.52, (0.5, 0.7)           # vigas laterais do chassi
PIVOT = (0.0, 1.58, -0.08)                  # eixo do braço, no alto do cavalete
CUP = (0.0, 1.0, -1.42)                     # cesto, deitado atrás e embaixo (carregado)


def wheel(bone, s, z):
    a, b = s * WX0, s * WX1
    H.frustum(bone, "rim", (a, R, z), (b, R, z), (R, R), (R, R), sides=12)                                 # aro de ferro
    H.frustum(bone, "spoke", (b - s * 0.02, R, z), (b + s * 0.02, R, z), (R * 0.8, R * 0.8), (R * 0.8, R * 0.8), sides=12)
    H.frustum(bone, "iron_lt", (b, R, z), (b + s * 0.1, R, z), (0.13, 0.13), (0.09, 0.09), sides=6)         # cubo
    for k in range(6):
        ang = k * math.pi / 3
        tip = (b + s * 0.03, R + R * 0.82 * math.sin(ang), z + R * 0.82 * math.cos(ang))
        H.frustum(bone, "wood_dk", (b + s * 0.03, R, z), tip, (0.04, 0.05), (0.035, 0.045), sides=4)          # raios
    for k in range(8):                                                                                       # cravos do aro
        ang = k * math.pi / 4 + math.pi / 8
        c = (b - s * 0.02, R + R * math.sin(ang), z + R * math.cos(ang))
        H.frustum(bone, "iron_lt", c, (c[0] + s * 0.05, c[1] + 0.05 * math.sin(ang), c[2] + 0.05 * math.cos(ang)),
                  (0.04, 0.04), (0.01, 0.01), sides=4)


def chassis():
    y0, y1 = RAIL_Y
    for s in (-1, 1):
        H.frustum("hull", "wood_dk", (s * RAIL_X, y0, -1.25), (s * RAIL_X, y0, 1.2), (0.1, (y1 - y0) / 2), (0.1, (y1 - y0) / 2), sides=4)
        H.frustum("hull", "red", (s * (RAIL_X + 0.11), 0.52, -0.55), (s * (RAIL_X + 0.11), 0.52, 0.45), (0.03, 0.17), (0.03, 0.17), sides=4)   # placa vermelha
        for z in (-0.4, 0.0, 0.35):
            H.frustum("hull", "iron_lt", (s * (RAIL_X + 0.13), 0.6, z), (s * (RAIL_X + 0.17), 0.6, z), (0.03, 0.03), (0.02, 0.02), sides=4)
    H.box("hull", "wood", (0, 0.55, -0.1), (2 * RAIL_X, 0.08, 2.2))                                          # assoalho
    for z in (-1.2, 1.15):
        H.box("hull", "wood_dk", (0, 0.62, z), (2 * RAIL_X + 0.2, 0.18, 0.16))                              # travessas
    for _, _, z in AXLES:
        H.frustum("hull", "iron", (-0.75, R, z), (0.75, R, z), (0.07, 0.07), (0.07, 0.07), sides=6)          # eixos


def engine():
    """Motor a diesel na proa: bloco de ferro, grade com brasa à frente, duas chaminés de fuligem, guincho com corrente."""
    H.box("hull", "iron", (0, 0.88, 0.82), (0.82, 0.52, 0.62))
    H.box("hull", "iron_lt", (0, 1.16, 0.82), (0.7, 0.06, 0.5))                                             # tampa
    H.box("hull", "rust", (0, 0.86, 1.14), (0.74, 0.44, 0.04))                                               # grade
    for x in (-0.22, 0.0, 0.22):
        H.box("hull", "orange", (x, 0.86, 1.17), (0.12, 0.3, 0.03))                                         # brasa entre as barras
    for s in (-1, 1):
        H.frustum("hull", "iron", (s * 0.28, 1.1, 0.62), (s * 0.34, 1.78, 0.5), (0.09, 0.09), (0.1, 0.1), sides=8)       # chaminé
        H.frustum("hull", "soot", (s * 0.34, 1.76, 0.5), (s * 0.35, 1.86, 0.48), (0.12, 0.12), (0.12, 0.12), sides=8)
    H.frustum("hull", "rust", (-0.42, 0.98, 0.36), (0.42, 0.98, 0.36), (0.16, 0.16), (0.16, 0.16), sides=10)     # tambor do guincho
    H.frustum("hull", "chain", (-0.36, 0.98, 0.36), (0.36, 0.98, 0.36), (0.18, 0.18), (0.18, 0.18), sides=10)
    for s in (-1, 1):                                                                                        # presas no para-choque
        H.frustum("hull", "tusk", (s * 0.4, 0.62, 1.2), (s * 0.5, 0.92, 1.62), (0.12, 0.12), (0.03, 0.03), sides=5)
    H.box("hull", "iron", (0, 0.6, 1.24), (1.0, 0.16, 0.12))                                                 # para-choque


def frame():
    """Cavalete em A dos dois lados, eixo no alto, trava acolchoada à frente do eixo."""
    px, py, pz = PIVOT
    for s in (-1, 1):
        for z in (0.32, -0.5):
            H.frustum("hull", "wood", (s * 0.42, 0.6, z), (s * 0.4, py, pz), (0.08, 0.08), (0.07, 0.07), sides=4)
        H.frustum("hull", "wood_dk", (s * 0.42, 1.0, 0.16), (s * 0.42, 1.0, -0.34), (0.06, 0.06), (0.06, 0.06), sides=4)   # travessa
    H.frustum("hull", "iron", (-0.5, py, pz), (0.5, py, pz), (0.09, 0.09), (0.09, 0.09), sides=8)            # eixo
    H.frustum("hull", "wood_dk", (-0.46, py + 0.22, pz + 0.24), (0.46, py + 0.22, pz + 0.24), (0.08, 0.08), (0.08, 0.08), sides=6)   # trava
    H.frustum("hull", "hide", (-0.18, py + 0.22, pz + 0.18), (0.18, py + 0.22, pz + 0.18), (0.1, 0.1), (0.1, 0.1), sides=6)       # almofada


def arm():
    """Braço de arremesso no osso próprio arm: do eixo, deitado para trás até o cesto de ferro com a pedra em chamas; um coto
    à frente do eixo leva a corrente do guincho."""
    px, py, pz = PIVOT
    cx, cy, cz = CUP
    H.frustum("arm", "rust", (-0.2, py, pz), (0.2, py, pz), (0.16, 0.16), (0.16, 0.16), sides=8)            # cubo
    H.frustum("arm", "wood", (0, py + 0.08, pz + 0.3), (cx, cy + 0.1, cz + 0.15), (0.1, 0.12), (0.08, 0.1), sides=6)
    for t in (0.35, 0.7):                                                                                    # cintas de ferro
        p = (0, py + (cy - py) * t, pz + (cz - pz) * t)
        H.frustum("arm", "iron", (0, p[1] + 0.06, p[2] + 0.04), (0, p[1] - 0.04, p[2] - 0.06), (0.13, 0.14), (0.13, 0.14), sides=6)
    H.frustum("arm", "chain", (0, py + 0.08, pz + 0.3), (0, 1.0, 0.36), (0.035, 0.035), (0.035, 0.035), sides=4)   # corrente
    H.frustum("arm", "iron", (cx, cy - 0.16, cz), (cx, cy + 0.1, cz), (0.18, 0.18), (0.38, 0.38), sides=10)       # cesto
    H.frustum("arm", "rust", (cx, cy + 0.06, cz), (cx, cy + 0.14, cz), (0.4, 0.4), (0.39, 0.39), sides=10)       # borda
    H.frustum("arm", "stone", (cx, cy + 0.06, cz), (cx, cy + 0.44, cz), (0.3, 0.3), (0.16, 0.16), sides=7)       # pedra
    H.frustum("arm", "orange", (cx, cy + 0.3, cz), (cx, cy + 0.7, cz), (0.24, 0.24), (0.04, 0.04), sides=6)       # chama
    for dx, dz, h in ((-0.18, 0.08, 0.36), (0.16, -0.1, 0.3)):
        H.frustum("arm", "orange", (cx + dx, cy + 0.26, cz + dz), (cx + dx * 1.3, cy + 0.26 + h, cz + dz), (0.13, 0.13), (0.03, 0.03), sides=5)
    H.frustum("arm", "yellow", (cx, cy + 0.34, cz), (cx, cy + 0.6, cz), (0.13, 0.13), (0.03, 0.03), sides=5)


def make():
    chassis()
    engine()
    frame()
    arm()
    for bl, br, z in AXLES:
        wheel(bl, 1, z)
        wheel(br, -1, z)


def joints():
    out = {"hull": ((0, 0.55, -1.0), (0, 0.6, 1.0))}
    for bl, br, z in AXLES:
        out[bl] = ((WX0, R, z), (WX1, R, z))
        out[br] = ((-WX0, R, z), (-WX1, R, z))
    return out


ARM = [("arm", "hull", PIVOT, (PIVOT[0], PIVOT[1], PIVOT[2] + 0.5))]        # o braço de arremesso (rig_motions "lob")
H.build("o001", "vehicle", PALETTE, make, joints(), extras=ARM)
