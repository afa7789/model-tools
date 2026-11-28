"""Desert Cactoro Builder (builder_desert): medido em artifacts/model-sheets/refs/builder_desert/sheet.jpg (familia biped).

    blender -b --factory-startup -P tools/blender/units/builder_desert.py -- <out.glb>

Escala da prancha: 0.00272 m por pixel (ponta da chama a 2.3 m, pes a 0); frente = esquerda no perfil.
Toupeira corcunda de focinho comprido: picareta de duas pontas nas duas maos, outra picareta nas costas.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # capuz-turbante ocre saturado sobre cabeça e ombros (fora do areia), pelo cinza-toupeira, focinho claro
    "skin": 0x9C8674, "skin_dk": 0x7C6858, "cloak": 0x5E3428, "cloak_dk": 0x48261E, "pants": 0x4A4543,
    "bracer": 0x4A4442, "rope": 0x7A5C3A, "barrel": 0x8A6238, "wood": 0x5A3A22, "iron": 0xBCC0C8,
    "turban": 0xE8A410, "turban_dk": 0xBE7E0A, "cap": 0x4A4644, "flame": 0xFF8A14, "flame_hi": 0xFFC94A, "wax": 0xF0E6C4,
    "lens": 0xD8F0E8, "nose": 0x5A3A34, "brass": 0xD8A030, "snout": 0xEACCAA,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.76, 0.4, 0.15, 0.2, 0.24
WAIST, NECK, TOP = 0.96, 1.45, 2.0
# picareta em diagonal: a cabeça de aço à frente e ao centro (lê dos dois lados), o cabo sobe para a mão direita, que o segura perto da ponta de trás
SHAFT_A, SHAFT_B = Vector((0.35, 0.8, 0.95)), Vector((-0.75, 1.2, 0.3))
BACK_A, BACK_B = Vector((0.62, 1.38, -0.46)), Vector((-0.82, 0.72, -0.5))


def head():
    """Turbante com tampa escura, vela acesa, oculos e focinho comprido pra frente."""
    H.frustum("head", "turban", (0, 1.5, 0.42), (0, 1.68, 0.42), (0.2, 0.2), (0.3, 0.27), sides=8)
    H.frustum("head", "turban", (0, 1.66, 0.42), (0, 1.85, 0.4), (0.3, 0.27), (0.25, 0.23), sides=8)
    H.frustum("head", "cap", (0, 1.83, 0.4), (0, 1.97, 0.4), (0.22, 0.2), (0.14, 0.13), sides=8)
    H.frustum("head", "brass", (0, 1.96, 0.4), (0, 2.06, 0.4), (0.11, 0.11), (0.13, 0.13), sides=6)
    H.frustum("head", "wax", (0, 2.06, 0.4), (0, 2.16, 0.4), (0.08, 0.08), (0.07, 0.07), sides=6)
    H.chain("head", "flame", [(0, 2.14, 0.4), (0, 2.28, 0.4), (0.02, 2.5, 0.4)], [(0.12, 0.12), (0.1, 0.1), (0.01, 0.01)], sides=6)     # chama 1,5x
    H.frustum("head", "turban_dk", (0, 1.62, 0.4), (0, 1.72, 0.4), (0.32, 0.29), (0.32, 0.29), sides=8)                       # faixa do turbante
    H.chain("head", "snout", [(0, 1.62, 0.44), (0, 1.56, 0.74), (0, 1.44, 1.12)], [(0.22, 0.2), (0.18, 0.16), (0.09, 0.09)], sides=6)
    H.frustum("head", "nose", (0, 1.44, 1.1), (0, 1.42, 1.2), (0.09, 0.09), (0.06, 0.06), sides=6)
    H.chain("head", "skin_dk", [(0, 1.3, 0.4), (0, 1.42, 0.3), (0, 1.52, 0.4)], [(0.17, 0.17), (0.2, 0.2), (0.2, 0.2)], sides=6)
    for s in (-1, 1):
        H.frustum("head", "brass", (s * 0.15, 1.68, 0.6), (s * 0.15, 1.68, 0.74), (0.14, 0.14), (0.14, 0.14), sides=8)     # aro de latão
        H.frustum("head", "lens", (s * 0.15, 1.68, 0.72), (s * 0.15, 1.68, 0.77), (0.09, 0.09), (0.09, 0.09), sides=8)


def torso():
    """Corpo curvado pra frente: barriga, peito de colete, capa rasgada nas costas, corda na cintura."""
    H.frustum("spine", "skin_dk", (0, WAIST - 0.1, 0.06), (0, 1.22, 0.1), (0.36, 0.3), (0.4, 0.34), sides=8)
    H.frustum("spine", "cloak_dk", (0, 1.2, 0.1), (0, 1.5, 0.12), (0.4, 0.34), (0.34, 0.28), sides=8)
    H.frustum("spine", "turban", (0, 1.56, 0.06), (0, 1.26, 0.0), (0.34, 0.3), (0.6, 0.46), sides=8)       # capuz sobre os ombros
    H.frustum("spine", "turban_dk", (0, 1.5, -0.2), (0, 1.14, -0.42), (0.36, 0.1), (0.3, 0.08), sides=4)     # ponta do capuz nas costas
    H.frustum("spine", "cloak", (0, 1.4, -0.12), (0, 0.9, -0.46), (0.44, 0.08), (0.5, 0.08), sides=4)
    H.frustum("spine", "rope", (0, 0.9, 0.06), (0, 1.02, 0.06), (0.4, 0.34), (0.4, 0.34), sides=8)
    H.frustum("spine", "rope", (-0.3, 1.4, 0.34), (0.3, 1.08, 0.38), (0.06, 0.04), (0.06, 0.04), sides=4)


def pelvis():
    H.frustum("pelvis", "pants", (0, 0.62, 0.0), (0, HIP + 0.24, 0.02), (0.42, 0.34), (0.44, 0.36), sides=8)
    H.frustum("pelvis", "cloak", (0, 0.46, 0.36), (0, 0.95, 0.36), (0.02, 0.03), (0.22, 0.03), sides=4)
    for x, ln in ((-0.3, 0.55), (-0.1, 0.42), (0.1, 0.5), (0.3, 0.58)):
        H.frustum("pelvis", "cloak_dk", (x, 0.95, -0.36), (x * 1.05, ln, -0.5), (0.1, 0.04), (0.01, 0.02), sides=4)
    H.frustum("pelvis", "barrel", (0.42, 0.8, -0.15), (0.42, 0.8, 0.3), (0.18, 0.18), (0.2, 0.2), sides=8)
    H.frustum("pelvis", "wood", (0.42, 0.8, 0.29), (0.42, 0.8, 0.33), (0.12, 0.12), (0.1, 0.1), sides=8)
    H.frustum("pelvis", "barrel", (0.36, 0.74, -0.2), (0.34, 0.7, -0.55), (0.2, 0.2), (0.24, 0.24), sides=8)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x, kx = s * LEG_X, s * KNEE_X
        H.frustum(f"thigh.{side}", "pants", (kx, KNEE - 0.02, 0.02), (x, HIP + 0.08, 0), (0.22, 0.24), (0.27, 0.28), sides=6)
        H.frustum(f"shin.{side}", "skin", (kx, 0.17, 0.0), (kx, KNEE + 0.02, 0.02), (0.1, 0.1), (0.15, 0.15), sides=6)
        H.frustum(f"shin.{side}", "skin_dk", (kx, 0.14, 0.0), (kx, 0.22, 0.0), (0.1, 0.1), (0.13, 0.13), sides=6)
        H.frustum(f"foot.{side}", "skin", (kx, 0.1, -0.1), (kx, 0.05, 0.42), (0.15, 0.12), (0.17, 0.06), sides=6)
        for dx in (-0.1, -0.035, 0.035, 0.1):
            H.frustum(f"foot.{side}", "skin_dk", (kx + dx, 0.04, 0.4), (kx + dx * 1.5, 0.02, 0.62), (0.03, 0.03), (0.008, 0.008), sides=4)


def arms():
    """Direito (x -): ombro, braco e antebraco com munhequeira escura, mao na haste. Esquerdo (x +) idem, mais alto."""
    H.frustum("arm.R", "skin", (-0.28, 1.4, 0.0), (-0.48, 1.14, 0.1), (0.16, 0.16), (0.22, 0.2), sides=8)
    H.frustum("arm.R", "skin", (-0.48, 1.16, 0.1), (-0.5, 0.95, 0.2), (0.22, 0.2), (0.17, 0.16), sides=8)
    H.frustum("forearm.R", "bracer", (-0.5, 0.97, 0.2), (-0.49, 1.03, 0.36), (0.18, 0.17), (0.17, 0.16), sides=8)
    H.frustum("forearm.R", "skin", (-0.49, 1.03, 0.34), (-0.47, 1.1, 0.52), (0.17, 0.16), (0.15, 0.14), sides=6)
    H.frustum("arm.L", "skin", (0.28, 1.4, 0.0), (0.5, 1.16, 0.08), (0.16, 0.16), (0.22, 0.2), sides=8)
    H.frustum("arm.L", "skin", (0.5, 1.18, 0.08), (0.52, 1.0, 0.15), (0.22, 0.2), (0.17, 0.16), sides=8)
    H.frustum("forearm.L", "bracer", (0.52, 1.02, 0.15), (0.34, 0.98, 0.44), (0.18, 0.17), (0.17, 0.16), sides=8)
    H.frustum("forearm.L", "skin", (0.34, 0.98, 0.42), (0.08, 0.93, 0.74), (0.17, 0.16), (0.15, 0.14), sides=6)


def pick(bone, a, b, reach):
    """Picareta: cabo grosso e uma cabeca de aco claro em `a`, arco de duas pontas deitado (a camera de partida ve o arco inteiro)."""
    d = (b - a).normalized()
    n = Vector((-d.z, 0, d.x)).normalized()       # horizontal, atravessado ao cabo
    H.chain(bone, "wood", [a - d * 0.08, a.lerp(b, 0.5), b + d * 0.08], [(0.12, 0.12)] * 3, sides=6)      # cabo 1,4x
    drop = Vector((0, -0.14, 0))
    pts = [a + n * reach + drop, a + n * reach * 0.5, a, a - n * reach * 0.5, a - n * reach + drop]
    H.chain(bone, "iron", pts, [(0.06, 0.06), (0.14, 0.14), (0.18, 0.17), (0.14, 0.14), (0.06, 0.06)], sides=4)     # cabeça 1,4x: lia lasca cinza
    H.frustum(bone, "iron", a - d * 0.12, a + d * 0.14, (0.18, 0.18), (0.18, 0.18), sides=6)


def make():
    head()
    torso()
    pelvis()
    legs()
    arms()
    pick("forearm.R", SHAFT_A, SHAFT_B, 0.62)
    pick("spine", BACK_A, BACK_B, 0.34)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.3), (0, TOP, 0.3)),
           "arm.L": ((0.3, 1.4, 0), (0.3, 1.0, 0)), "forearm.L": ((0.52, 1.02, 0.15), (0.52, 0.55, 0.15)),
           "arm.R": ((-0.3, 1.4, 0), (-0.3, 0.95, 0)), "forearm.R": ((-0.5, 0.97, 0.2), (-0.5, 0.5, 0.2))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# a cabeça da picareta fica à frente e para dentro da mão direita: a medida lia uma ponta do arco e o golpe saía de lado
H.build("builder_desert", "biped", PALETTE, make, joints(), hand="R:-0.82,0.43,-0.30", flat=True)
