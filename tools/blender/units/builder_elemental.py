"""Elemental Golem Builder (builder_elemental): medido em artifacts/model-sheets/refs/builder_elemental/sheet.jpg (familia biped).

    blender -b --factory-startup -P tools/blender/units/builder_elemental.py -- <out.glb>

Golem atarracado de barro com cabeça de pedregulho; fenda de brasa do peito sobe por cima da cabeça e dos ombros.
Mão direita (x -) leva a picareta à frente (cabo grosso, cabeça de aço claro em arco deitado); no ombro esquerdo (x +)
vai uma laje de pedra deitada, sobrando para trás, que o braço esquerdo segura por baixo (laje e braço presos à coluna).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # barro terracota, cabeça e laje em pedra clara (topo claro), pés escuros, brasa laranja, aço claro
    "clay": 0xB07A5E, "clay_dk": 0x8A5A44, "clay_leg": 0x74493A, "stone": 0xCFC4AC, "stone_dk": 0x8A8070,
    "foot": 0x45342C, "slab": 0xBDB198, "glow": 0xFF8A14, "wood": 0x6B4A32, "pick": 0xA4B0BC, "pick_dk": 0x7C8894,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.58, 0.36, 0.14, 0.3, 0.4
WAIST, NECK, TOP = 0.8, 1.5, 2.02
EL_R, WR_R = (-0.76, 1.02, 0.08), (-0.68, 0.86, 0.44)
GRIP, PICK = (-0.68, 0.8, 0.3), (-0.46, 1.42, 0.9)      # cabo: do punho direito para a frente e para cima


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    """Pedregulho redondo sobre o corpo, com a fenda de brasa passando por cima, da testa à nuca."""
    H.frustum("head", "stone_dk", (0, 1.44, 0.08), (0, 1.7, 0.1), (0.22, 0.2), (0.31, 0.3), sides=8)
    H.frustum("head", "stone", (0, 1.7, 0.1), (0, 1.84, 0.1), (0.31, 0.3), (0.31, 0.3), sides=8)
    H.frustum("head", "stone", (0, 1.84, 0.1), (0, 1.97, 0.1), (0.31, 0.3), (0.15, 0.15), sides=8)
    H.chain("head", "glow", [(0, 1.66, 0.4), (0, 1.9, 0.33), (0, 1.99, 0.1), (0, 1.9, -0.13), (0, 1.66, -0.2)],
            [(0.09, 0.05)] * 5, sides=4)


def torso():
    """Barriga de barro em esfera, com a rachadura de brasa em cruz na frente e brasa nos ombros."""
    H.frustum("spine", "clay_dk", (0, 0.48, 0.0), (0, 0.7, 0.0), (0.26, 0.24), (0.42, 0.38), sides=8)
    # cintura mais fina que o peito, peito que fecha em cunha para o pescoço (de frente: trapézio, não bloco)
    H.frustum("spine", "clay_dk", (0, 0.68, 0.0), (0, 1.0, 0.0), (0.4, 0.37), (0.52, 0.46), sides=8)
    H.frustum("spine", "clay", (0, 0.98, 0.0), (0, 1.26, 0.0), (0.52, 0.46), (0.57, 0.45), sides=8)
    H.frustum("spine", "clay", (0, 1.24, 0.0), (0, 1.56, 0.0), (0.57, 0.45), (0.24, 0.23), sides=8)
    H.chain("spine", "glow", [(0, 0.62, 0.4), (0, 1.0, 0.46), (0, 1.34, 0.43), (0, 1.52, 0.26)], [(0.08, 0.04)] * 4, sides=4)
    H.chain("spine", "glow", [(-0.46, 0.97, 0.08), (-0.3, 0.97, 0.36), (0, 0.97, 0.47), (0.3, 0.97, 0.36), (0.46, 0.97, 0.08)],
            [(0.06, 0.06)] * 5, sides=4)
    for s in (-1, 1):       # ombros de pedra presos ao tronco, com a brasa por cima
        # pedregulho do ombro inclinado: abre para fora embaixo e fecha para o pescoço em cima (sem canto de 90 graus)
        H.frustum("spine", "stone_dk", (s * 0.56, 1.14, 0.0), (s * 0.68, 1.36, 0.0), (0.17, 0.18), (0.28, 0.26), sides=8)
        H.frustum("spine", "stone", (s * 0.68, 1.36, 0.0), (s * 0.5, 1.6, 0.0), (0.28, 0.26), (0.13, 0.15), sides=8)
        H.frustum("spine", "glow", (s * 0.5, 1.58, 0.0), (s * 0.46, 1.68, 0.0), (0.15, 0.16), (0.08, 0.09), sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        kx = s * KNEE_X
        H.frustum(f"thigh.{side}", "clay_leg", (kx, KNEE - 0.02, 0), (s * LEG_X, HIP + 0.06, 0), (0.23, 0.22), (0.3, 0.27), sides=6)
        H.frustum(f"shin.{side}", "clay_leg", (kx, 0.1, 0), (kx, KNEE + 0.02, 0), (0.18, 0.18), (0.21, 0.2), sides=6)
        H.frustum(f"foot.{side}", "foot", (kx, 0.07, -0.18), (kx, 0.1, 0.26), (0.27, 0.15), (0.25, 0.1), sides=6)
        H.frustum(f"foot.{side}", "foot", (kx, 0.0, -0.2), (kx, 0.03, 0.27), (0.29, 0.16), (0.27, 0.12), sides=6)


def pick_arm():
    """Direito (x -): braço grosso, punho no cabo; a cabeça de aço claro vai deitada à frente do peito."""
    H.frustum("arm.R", "clay", (-0.56, 1.4, 0.0), EL_R, (0.22, 0.22), (0.18, 0.18), sides=8)
    H.frustum("arm.R", "stone_dk", (EL_R[0] - 0.02, EL_R[1] + 0.08, EL_R[2] - 0.06), (EL_R[0], EL_R[1] - 0.08, EL_R[2]), (0.2, 0.2), (0.19, 0.19), sides=6)   # cotovelo
    H.frustum("forearm.R", "clay", EL_R, WR_R, (0.18, 0.18), (0.2, 0.19), sides=8)
    H.frustum("forearm.R", "stone", lerp(EL_R, WR_R, 0.8), lerp(EL_R, WR_R, 1.4), (0.21, 0.21), (0.21, 0.2), sides=8)      # punho claro no cabo
    H.frustum("forearm.R", "stone", (WR_R[0] + 0.2, WR_R[1] + 0.04, WR_R[2] + 0.04), (WR_R[0] + 0.18, WR_R[1] - 0.02, WR_R[2] + 0.24),
              (0.07, 0.08), (0.06, 0.07), sides=4)                                                    # polegar
    H.frustum("forearm.R", "wood", lerp(GRIP, PICK, -0.25), PICK, (0.12, 0.12), (0.12, 0.12), sides=6)      # cabo grosso (lê a 22 px)
    x, y, z = PICK
    # cabeça de picareta: olho grosso no cabo, um bico longo e curvo para um lado, martelo curto para o outro
    H.frustum("forearm.R", "pick_dk", (x, y - 0.06, z - 0.04), (x, y + 0.14, z + 0.06), (0.18, 0.18), (0.16, 0.16), sides=6)
    H.chain("forearm.R", "pick", [(x - 0.1, y + 0.06, z + 0.02), (x + 0.3, y + 0.06, z + 0.02), (x + 0.58, y - 0.08, z), (x + 0.76, y - 0.34, z - 0.04)],
            [(0.13, 0.15), (0.12, 0.14), (0.09, 0.11), (0.03, 0.04)], sides=4)
    H.frustum("forearm.R", "pick", (x - 0.1, y + 0.06, z + 0.02), (x - 0.34, y + 0.02, z + 0.02), (0.13, 0.15), (0.11, 0.13), sides=4)


def slab_arm():
    """Esquerdo (x +): laje deitada no ombro, sobrando para trás; o braço dobrado a segura por baixo (tudo na coluna)."""
    H.frustum("spine", "clay", (0.56, 1.4, 0.0), (0.86, 1.16, 0.14), (0.19, 0.19), (0.2, 0.2), sides=8)
    H.frustum("spine", "clay", (0.86, 1.16, 0.14), (0.84, 1.42, 0.2), (0.2, 0.2), (0.17, 0.17), sides=8)
    H.frustum("spine", "clay_dk", (0.84, 1.38, 0.2), (0.82, 1.56, 0.2), (0.2, 0.19), (0.2, 0.19), sides=8)
    # laje mais curta, larga e chata, apoiada no ombro esquerdo (fora da linha do rosto) e tombada 30 graus para trás
    H.chain("spine", "slab", [(0.74, 1.6, 0.34), (0.74, 1.68, 0.16), (0.76, 2.0, -0.44), (0.76, 2.1, -0.62)],
            [(0.16, 0.08), (0.3, 0.1), (0.28, 0.1), (0.14, 0.07)], sides=6)


def make():
    head()
    torso()
    legs()
    pick_arm()
    slab_arm()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.08), (0, TOP, 0.08)),
           "arm.L": ((0.55, 1.4, 0), (0.55, 1.05, 0)), "forearm.L": ((0.72, 1.06, 0.06), (0.72, 0.6, 0.06)),
           "arm.R": ((-0.55, 1.4, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.4))
    return out


H.build("builder_elemental", "biped", PALETTE, make, joints(), hand="R:-0.22,0.62,0.6")     # o cabo aponta (a medida pegava a cabeça de lado)
