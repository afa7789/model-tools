"""Desert Cactoro Builder (builder_desert): medido em artifacts/model-sheets/refs/builder_desert/sheet.jpg (familia biped).

    blender -b --factory-startup -P tools/blender/units/builder_desert.py -- <out.glb>

Escala da prancha: 0.00272 m por pixel (ponta da chama a 2.3 m, pes a 0); frente = esquerda no perfil.
Toupeira corcunda de focinho comprido: picareta de duas pontas nas duas maos, outra picareta nas costas.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # capuz-turbante ocre saturado sobre cabeça e ombros (fora do areia), pelo cinza-toupeira, focinho claro
    "skin": 0x9C8674, "skin_dk": 0x7C6858, "cloak": 0x5E3428, "cloak_dk": 0x48261E, "pants": 0x4A4543,
    "bracer": 0x4A4442, "rope": 0x7A5C3A, "barrel": 0x8A6238, "wood": 0x5A3A22, "iron": 0xBCC0C8,
    "turban": 0xE8A410, "turban_dk": 0xBE7E0A, "cap": 0x4A4644, "flame": 0xFF8A14, "flame_hi": 0xFFC94A, "wax": 0xF0E6C4,
    "lens": 0xD8F0E8, "nose": 0x5A3A34, "brass": 0xD8A030, "snout": 0xEACCAA,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.76, 0.4, 0.15, 0.2, 0.24
WAIST, NECK, TOP = 0.96, 1.45, 2.0
# picareta na mao direita, do lado de fora do capuz/corpo (x <= -0.62) e apontando para frente/cima sem cabo sobrando atras
SHAFT_A, SHAFT_B = Vector((-0.66, 1.56, 1.24)), Vector((-0.68, 0.94, 0.56))
BACK_A, BACK_B = Vector((0.62, 1.38, -0.48)), Vector((-0.82, 0.72, -0.52))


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
    """Braco direito (x -) afastado do capuz segurando a picareta limpa a frente; esquerdo (x +) de equilibrio."""
    H.frustum("arm.R", "skin", (-0.42, 1.38, 0.04), (-0.56, 1.16, 0.12), (0.16, 0.16), (0.20, 0.19), sides=8)
    H.frustum("arm.R", "skin", (-0.56, 1.18, 0.12), (-0.64, 0.96, 0.22), (0.20, 0.19), (0.16, 0.15), sides=8)
    H.frustum("forearm.R", "bracer", (-0.64, 0.96, 0.22), (-0.66, 0.98, 0.42), (0.17, 0.16), (0.16, 0.15), sides=8)
    H.frustum("forearm.R", "skin", (-0.66, 0.98, 0.40), (-0.68, 1.02, 0.62), (0.16, 0.15), (0.15, 0.14), sides=6)
    H.frustum("arm.L", "skin", (0.40, 1.38, 0.04), (0.54, 1.16, 0.10), (0.16, 0.16), (0.20, 0.19), sides=8)
    H.frustum("arm.L", "skin", (0.54, 1.18, 0.10), (0.58, 0.98, 0.18), (0.20, 0.19), (0.16, 0.15), sides=8)
    H.frustum("forearm.L", "bracer", (0.58, 0.98, 0.18), (0.54, 0.98, 0.40), (0.17, 0.16), (0.16, 0.15), sides=8)
    H.frustum("forearm.L", "skin", (0.54, 0.98, 0.38), (0.46, 1.00, 0.60), (0.16, 0.15), (0.14, 0.14), sides=6)


def pick(bone, a, b, reach, vertical=False):
    """Picareta: cabo grosso e cabeca de aco claro em `a`; `vertical=True` coloca o arco no plano YZ (perfil limpo,
    fora do corpo)."""
    d = (b - a).normalized()
    if vertical:
        n = Vector((0, -d.z, d.y)).normalized()     # no plano YZ (frente/tras), nao cruza o tronco
        curve = -d * 0.12                           # pontas curvam levemente para tras ao longo do cabo
    else:
        n = Vector((-d.z, 0, d.x)).normalized()
        curve = Vector((0, -0.14, 0))
    H.chain(bone, "wood", [a - d * 0.04, a.lerp(b, 0.5), b + d * 0.04], [(0.10, 0.10)] * 3, sides=6)
    pts = [a + n * reach + curve, a + n * reach * 0.5, a, a - n * reach * 0.5, a - n * reach + curve]
    H.chain(bone, "iron", pts, [(0.055, 0.055), (0.13, 0.13), (0.17, 0.16), (0.13, 0.13), (0.055, 0.055)], sides=4)
    H.frustum(bone, "iron", a - d * 0.10, a + d * 0.12, (0.16, 0.16), (0.16, 0.16), sides=6)


def make():
    head()
    torso()
    pelvis()
    legs()
    arms()
    pick("forearm.R", SHAFT_A, SHAFT_B, 0.48, vertical=True)
    pick("spine", BACK_A, BACK_B, 0.34, vertical=False)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.3), (0, TOP, 0.3)),
           "arm.L": ((0.40, 1.38, 0.04), (0.58, 0.98, 0.18)), "forearm.L": ((0.58, 0.98, 0.18), (0.46, 1.00, 0.60)),
           "arm.R": ((-0.42, 1.38, 0.04), (-0.64, 0.96, 0.22)), "forearm.R": ((-0.64, 0.96, 0.22), (-0.68, 1.02, 0.62))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


def _idle_arm(f, first, last, _hit):
    """Braco direito seguro ao lado do corpo, leve respiracao sem jamais cruzar o tronco."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    return {"arm.R": (4 * math.sin(a), 0, -10), "forearm.R": (4 * math.sin(a + 0.5), 0, 0)}, {}


def _walk_arm(f, first, last, _hit):
    """Balanco limpo da picareta fora do flanco direito ao andar."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    return {"arm.R": (16 * math.sin(a) - 6, 0, -14), "forearm.R": (8 * math.sin(a - 0.4), 0, 0)}, {}


def _pick_swing(f, first, last, _hit):
    """Tres golpes ritmicos de picareta para frente/baixo, sempre no plano lateral direito (zero intersecao no corpo)."""
    t = (f - first) / max(last - first, 1)
    # (arm_pitch, arm_roll, fore_pitch): negativo no pitch ergue o braco/picareta; roll negativo afasta do capuz
    track = [
        (0.00, (-12, -16, 4)),
        (0.05, (-68, -22, -12)),    # ergue 1
        (0.14, (8, -14, 34)),       # golpe 1
        (0.20, (4, -14, 24)),
        (0.32, (-72, -22, -14)),    # ergue 2
        (0.42, (10, -14, 36)),      # golpe 2
        (0.49, (4, -14, 24)),
        (0.62, (-74, -22, -14)),    # ergue 3
        (0.73, (10, -14, 36)),      # golpe 3
        (0.84, (-16, -16, 12)),
        (1.00, (-12, -16, 4)),
    ]
    ap, ar, fp = K.ease(track, t)
    return {"arm.R": (ap, 0, ar), "forearm.R": (fp, 0, 0)}, {}


def _spell_arm(f, first, last, _hit):
    """Ergue a picareta ao alto pelo lado direito, bem afastada do turbante/vela."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.28, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    return {"arm.R": (-64 * w, 0, -18 - 10 * w), "forearm.R": (12 * w, 0, 0)}, {}


def _death_arm(f, first, last, _hit):
    """Na queda de costas, abre o braco direito para fora (-x) para a picareta repousar ao lado do corpo, sem entrar nele."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.45, (1.0,)), (1.0, (1.0,))], t)[0]
    return {"arm.R": (10 * w, -22 * w, -42 * w), "forearm.R": (18 * w, 0, -12 * w)}, {}


def animate(arm):
    bones = ("arm.R", "forearm.R")
    K.overlay(arm, {
        "idle": (_idle_arm, bones),
        "walk": (_walk_arm, bones),
        "attack": (_pick_swing, bones),
        "attack2": (_pick_swing, bones),
        "spell": (_spell_arm, bones),
        "death": (_death_arm, bones),
    })


H.build("builder_desert", "biped", PALETTE, make, joints(), hand="R:0.02,0.68,0.68", flat=True, keyed=animate)
