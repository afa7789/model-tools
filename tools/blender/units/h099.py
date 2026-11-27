"""Assault Tank (h099): tanque de assalto de quatro rodas com lâmina, refeito para a câmera de partida
(docs/MODEL-IMPROVE-METHOD.md).

    blender -b --factory-startup -P tools/blender/units/h099.py -- <out.glb>

Ferrugem escuro (o par `n02J` é cinza com visor amarelo): um cano só, longo e nivelado, passando da lâmina; lâmina
com vinco central e borda amarela; uma chaminé só, no meio (duas liam como segundo canhão); fornalha laranja no topo.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "rust": 0x7C3A1A, "rust_lt": 0xA9562A, "rust_dk": 0x52291A, "under": 0x3E342E, "tyre": 0x473F3A, "hub": 0x7A5A44,
    "steel": 0x8C8A86, "yellow": 0xE8B822, "gun": 0x6E727A, "muzzle": 0x484C54, "furnace": 0xFF7A14, "soot": 0x38302C,
}

WHEEL_X0, WHEEL_X1 = 0.60, 0.94     # face interna / externa do pneu (lado esquerdo)
# (osso esquerdo, osso direito, z do eixo, raio do pneu)
AXLES = (("wheel1", "wheel2", 0.36, 0.38), ("wheel3", "wheel4", -0.5, 0.42))
HULL_FRONT, HULL_REAR = 0.72, -0.86
HC = (HULL_FRONT + HULL_REAR) / 2
TURRET_Z = -0.2
TURRET_RING = ((0, 1.1, TURRET_Z), (0, 1.1, 0.3))
GUN_Y = 1.36


def wheel(bone, s, z, r):
    a, b = s * WHEEL_X0, s * WHEEL_X1
    H.frustum(bone, "tyre", (a, r, z), (b, r, z), (r, r), (r, r), sides=10)
    H.frustum(bone, "hub", (b, r, z), (b + s * 0.05, r, z), (r * 0.62, r * 0.62), (r * 0.5, r * 0.5), sides=8)
    H.frustum(bone, "rust_dk", (b + s * 0.04, r, z), (b + s * 0.1, r, z), (r * 0.26, r * 0.26), (r * 0.2, r * 0.2), sides=6)
    H.wheel_marks(bone, "rust_dk", "yellow", (b + s * 0.06, r, z), r, s)        # raios e garras: o giro se ve


def hull():
    H.box("hull", "under", (0, 0.44, HC), (0.96, 0.2, HULL_FRONT - HULL_REAR - 0.1))                      # chassi
    H.frustum("hull", "rust", (0, 0.52, HC), (0, 1.0, HC), (0.6, 0.8), (0.54, 0.72), sides=4)             # casco
    H.frustum("hull", "rust_lt", (0, 0.98, HC), (0, 1.12, HC - 0.02), (0.54, 0.72), (0.44, 0.6), sides=4)  # convés
    for s in (-1, 1):
        H.frustum("hull", "rust_dk", (s * 0.76, 0.96, HULL_REAR + 0.06), (s * 0.76, 0.9, HULL_FRONT - 0.06),
                  (0.2, 0.05), (0.2, 0.05), sides=4)                                                       # para-lamas
    H.frustum("hull", "rust_dk", (0, 0.66, HULL_REAR + 0.06), (0, 0.72, -1.04), (0.44, 0.3), (0.34, 0.2), sides=6)   # motor
    H.chain("hull", "soot", [(0, 1.08, -0.72), (0, 1.5, -0.84), (0, 1.9, -0.94)],
            [(0.12, 0.12), (0.13, 0.13), (0.17, 0.17)], sides=6)                                           # chaminé única
    for _, _, z, r in AXLES:
        H.frustum("hull", "under", (-0.62, r, z), (0.62, r, z), (0.06, 0.06), (0.06, 0.06), sides=6)   # eixo


def plow():
    """Lâmina em V na planta (o vinco central à frente), aço, com a borda de cima amarela."""
    for s in (-1, 1):
        a, b = (s * 0.86, 0.56, 0.9), (0, 0.56, 1.28)
        H.frustum("hull", "steel", a, b, (0.07, 0.5), (0.07, 0.52), sides=4)
        H.frustum("hull", "yellow", (a[0], 1.1, a[2]), (0, 1.12, b[2]), (0.12, 0.08), (0.12, 0.08), sides=4)
        H.frustum("hull", "rust_dk", (s * 0.4, 0.7, HULL_FRONT - 0.04), (s * 0.4, 0.7, 1.06), (0.07, 0.1), (0.07, 0.1), sides=4)  # braço
    H.frustum("hull", "yellow", (0, 0.06, 1.26), (0, 1.16, 1.3), (0.07, 0.07), (0.07, 0.07), sides=4)      # vinco


def turret():
    z = TURRET_Z
    H.frustum("head", "rust_dk", (0, 1.08, z), (0, 1.18, z), (0.5, 0.5), (0.5, 0.5), sides=8)       # anel
    H.frustum("head", "rust_lt", (0, 1.18, z), (0, 1.46, z), (0.48, 0.5), (0.4, 0.42), sides=8)     # cúpula
    H.frustum("head", "rust_lt", (0, 1.44, z), (0, 1.6, z - 0.02), (0.4, 0.42), (0.24, 0.26), sides=8)
    H.frustum("head", "furnace", (0, 1.58, z - 0.02), (0, 1.68, z - 0.02), (0.19, 0.19), (0.14, 0.14), sides=6)   # fornalha
    H.frustum("head", "rust_dk", (0, GUN_Y, 0.1), (0, GUN_Y, 0.48), (0.25, 0.24), (0.21, 0.21), sides=6)   # mantelete
    H.frustum("head", "gun", (0, GUN_Y, 0.46), (0, GUN_Y, 1.5), (0.17, 0.17), (0.15, 0.15), sides=8)       # cano único
    H.frustum("head", "muzzle", (0, GUN_Y, 1.46), (0, GUN_Y, 1.72), (0.21, 0.21), (0.2, 0.2), sides=8)     # boca


def make():
    hull()
    plow()
    turret()
    for bl, br, z, r in AXLES:
        wheel(bl, 1, z, r)
        wheel(br, -1, z, r)


def joints():
    out = {"head": TURRET_RING}
    for (bl, br, z, r) in AXLES:
        out[bl] = ((WHEEL_X0, r, z), (WHEEL_X1, r, z))
        out[br] = ((-WHEEL_X0, r, z), (-WHEEL_X1, r, z))
    return out


H.build("h099", "vehicle", PALETTE, make, joints())
