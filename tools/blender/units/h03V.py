"""Master Of Elements (h03V): medido em artifacts/model-sheets/refs/h03V/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h03V.py -- <out.glb>

Lendária, papel caster (idle_caster / walk_caster): golem de rocha sobre duas botas, obelisco com chama no lugar da
cabeça, halo largo em volta dele com quatro gemas grandes (laranja à frente, ciano atrás, ocre e branca nos lados: os
quatro elementos), ombros de rocha largos com brasa, cajado grosso inclinado à frente na mão direita.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # rocha cinza-quente, obelisco e ombros um tom acima (topo claro), botas castanhas; halo aço-claro
    "stone": 0x5E5654, "stone_dk": 0x453F3D, "stone_lt": 0x8A8078, "obelisk": 0xA59A8E, "boot": 0x6B4332, "boot_dk": 0x4E3024,
    "lava": 0xFF9A2E, "flame": 0xFF7A1A, "flame_hi": 0xFFD23C, "ring": 0x9FB6C4, "wood": 0x7A5A40, "glass": 0xF2B84A,
    "gem_fire": 0xFF6A14, "gem_water": 0x2CE4FF, "gem_earth": 0xE0A020, "gem_air": 0xFFFFFF,
}

HIP, KNEE, ANKLE, LEG_X = 1.05, 0.62, 0.30, 0.22
WAIST, NECK, TOP = 1.32, 1.90, 2.75
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.56, 1.74, 0.66, 1.34, 1.08
RING_Y, RING_R = 2.26, 0.7
# pose do papel: cajado inclinado à frente na mão direita (pé atrás do corpo, cabeça acesa à frente e acima do halo)
BUTT, HEAD = (-0.62, 0.25, -0.3), (-0.34, 2.56, 1.16)
EL_R, WR_R = (-0.72, 1.42, 0.08), (-0.5, 1.38, 0.4)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    """Obelisco no lugar da cabeça, chama larga no topo, halo com as quatro gemas."""
    H.frustum("head", "obelisk", (0, 1.88, 0), (0, 2.4, 0), (0.24, 0.22), (0.2, 0.18), sides=4)
    H.frustum("head", "obelisk", (0, 2.4, 0), (0, 2.58, 0), (0.2, 0.18), (0.13, 0.12), sides=4)
    H.frustum("head", "flame", (0, 2.56, 0), (0, 2.8, 0), (0.22, 0.2), (0.12, 0.11), sides=6)
    H.frustum("head", "flame_hi", (0, 2.66, 0), (0, 2.98, 0), (0.12, 0.11), (0.02, 0.02), sides=4)
    pts = [(RING_R * math.sin(a), RING_Y, RING_R * math.cos(a)) for a in (i * math.pi / 6 for i in range(13))]
    for i in range(12):
        H.frustum("head", "ring", pts[i], pts[i + 1], (0.1, 0.1), (0.1, 0.1), sides=4)
    gems = (("gem_fire", 0, 1), ("gem_water", 0, -1), ("gem_earth", 1, 0), ("gem_air", -1, 0))
    for tone, gx, gz in gems:
        x, z = gx * RING_R, gz * RING_R
        H.frustum("head", tone, (x, RING_Y - 0.16, z), (x, RING_Y + 0.06, z), (0.2, 0.2), (0.24, 0.24), sides=6)
        H.frustum("head", tone, (x, RING_Y + 0.06, z), (x, RING_Y + 0.24, z), (0.24, 0.24), (0.08, 0.08), sides=6)


def torso():
    H.frustum("spine", "stone", (0, 1.30, 0), (0, 1.62, 0), (0.34, 0.27), (0.46, 0.32), sides=8)     # peito em V
    H.frustum("spine", "stone", (0, 1.62, 0), (0, 1.94, 0), (0.46, 0.32), (0.34, 0.26), sides=8)
    H.frustum("spine", "glass", (0, 1.4, 0.26), (0, 1.74, 0.34), (0.16, 0.06), (0.26, 0.06), sides=4)   # fornalha do peito
    for s in (-1, 1):       # ombros de rocha largos, com brasa por cima
        H.frustum("spine", "stone_lt", (s * 0.5, 1.62, 0), (s * 0.78, 1.86, 0), (0.24, 0.3), (0.32, 0.34), sides=6)
        H.frustum("spine", "stone_lt", (s * 0.78, 1.86, 0), (s * 0.74, 2.04, 0), (0.32, 0.34), (0.2, 0.22), sides=6)
        H.frustum("spine", "lava", (s * 0.75, 2.02, 0), (s * 0.75, 2.12, 0), (0.2, 0.22), (0.12, 0.13), sides=6)


def hips():
    H.frustum("pelvis", "stone_dk", (0, 0.92, 0), (0, WAIST + 0.02, 0), (0.42, 0.28), (0.36, 0.26), sides=8)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "stone_dk", (x, KNEE - 0.04, 0), (x, HIP + 0.05, 0), (0.17, 0.19), (0.23, 0.24), sides=6)
        H.frustum(f"shin.{side}", "stone_dk", (x, ANKLE + 0.05, 0), (x, KNEE + 0.04, 0), (0.17, 0.17), (0.17, 0.18), sides=6)
        # bota de rocha: sobe larga, cunha do pé
        H.frustum(f"shin.{side}", "boot", (x, 0.28, 0), (x, 0.66, 0), (0.27, 0.27), (0.22, 0.24), sides=6)
        H.frustum(f"foot.{side}", "boot_dk", (x, 0.04, -0.12), (x, 0.38, -0.08), (0.30, 0.3), (0.24, 0.26), sides=6)
        H.frustum(f"foot.{side}", "boot_dk", (x, 0.10, 0.1), (x, 0.08, 0.64), (0.3, 0.17), (0.28, 0.07), sides=6)


def arms():
    # esquerdo: pende ao lado, punho de rocha com aro de brasa
    H.frustum("arm.L", "stone", (SH_X, SH_Y + 0.08, 0), (EL_X, EL_Y - 0.02, 0.04), (0.2, 0.21), (0.16, 0.17), sides=6)
    H.frustum("forearm.L", "stone", (EL_X, EL_Y + 0.02, 0.04), (EL_X, WR_Y + 0.1, 0.14), (0.17, 0.18), (0.2, 0.21), sides=6)
    H.frustum("forearm.L", "lava", (EL_X, WR_Y + 0.14, 0.14), (EL_X, WR_Y + 0.04, 0.15), (0.23, 0.23), (0.23, 0.23), sides=6)
    H.frustum("forearm.L", "stone_dk", (EL_X, WR_Y + 0.06, 0.15), (EL_X, WR_Y - 0.18, 0.17), (0.21, 0.21), (0.18, 0.18), sides=6)
    # direito: cotovelo para fora, punho no cajado
    H.frustum("arm.R", "stone", (-SH_X, SH_Y + 0.08, 0), EL_R, (0.2, 0.21), (0.17, 0.18), sides=6)
    H.frustum("forearm.R", "stone", EL_R, lerp(EL_R, WR_R, 0.8), (0.18, 0.18), (0.18, 0.18), sides=6)
    H.frustum("forearm.R", "stone_dk", lerp(EL_R, WR_R, 0.7), lerp(EL_R, WR_R, 1.3), (0.2, 0.2), (0.19, 0.19), sides=6)


def staff():
    """Cajado grosso na mão direita, inclinado à frente; cabeça de rocha com brasa e chama."""
    H.frustum("forearm.R", "wood", BUTT, lerp(BUTT, HEAD, 0.8), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "stone_lt", lerp(BUTT, HEAD, 0.76), lerp(BUTT, HEAD, 0.86), (0.16, 0.16), (0.26, 0.26), sides=6)
    H.frustum("forearm.R", "lava", lerp(BUTT, HEAD, 0.86), lerp(BUTT, HEAD, 0.96), (0.27, 0.27), (0.24, 0.24), sides=6)
    H.frustum("forearm.R", "flame_hi", lerp(BUTT, HEAD, 0.96), lerp(BUTT, HEAD, 1.08), (0.2, 0.2), (0.04, 0.04), sides=6)


def make():
    head()
    torso()
    hips()
    legs()
    arms()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0)), "forearm.L": ((EL_X, EL_Y, 0), (EL_X, WR_Y, 0)),
           "arm.R": ((-SH_X, SH_Y, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.08, 0.5))
    return out


H.build("h03V", "biped", PALETTE, make, joints())
