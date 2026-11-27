"""Ironpaw Militia (n03G): medido em artifacts/model-sheets/refs/n03G/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n03G.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "fur": 0xDDDFE8, "fur_dk": 0xC4C7D2, "patch": 0x50566A, "ear": 0x4A4F5E, "nose": 0x34343E, "eye": 0x5CD25C,
    "hat": 0x2C6A5A, "hat_lt": 0x3F8872, "hat_rim": 0xE6DDB8, "brass": 0xF0B428, "vest": 0x6A3328, "cream": 0xE8D8B0, "belly": 0xA85A40,
    "arm": 0x434858, "arm_dk": 0x383D4B, "leg": 0x4F5565, "paw": 0x3F4452, "wood": 0xB0733E, "wood_dk": 0x4F3222,
    "steel": 0x6A6866, "blade": 0xCFD8D6, "barrel": 0x7B6A55, "band": 0x4A3E34, "flask": 0xB0A08A, "cap": 0x5A4A38,
}

HIP, WAIST, NECK, TOP = 0.8, 1.15, 1.9, 2.6
KNEE, ANKLE, LEG_X = 0.42, 0.14, 0.35
SH_X, SH_Y = 0.55, 1.88
# papel fwd (idle_fwd / walk_fwd): fuzil-pique em guarda, atravessado à frente da barriga. O corpo é um barril de raio
# ~0,62: a linha antiga (coronha no quadril esquerdo, ponta à frente) passava POR DENTRO do tronco, e a madeira só
# aparecia quando um golpe tirava o fuzil dali. Agora a mão de trás (E) segura ao lado do quadril, a da frente (D) adiante
# da barriga, e a linha inteira passa por fora do colete (CLEAR); a ponta sobe até a altura do rosto.
GRIP_L, GRIP_R = Vector((0.84, 1.36, 0.10)), Vector((0.28, 1.50, 0.88))
AXIS = (GRIP_R - GRIP_L).normalized()
BUTT, TIP = GRIP_L - AXIS * 0.55, GRIP_L + AXIS * 2.60        # 3,15 m: madeira e aço passam da aba do chapéu (raio 0,76)
ELBOW = {"L": (0.96, 1.52, -0.38), "R": (-0.34, 1.60, 0.44)}
WRIST = {"L": tuple(GRIP_L + Vector((0.04, 0.05, 0))), "R": tuple(GRIP_R + Vector((-0.05, 0.05, 0)))}
CLEAR = min((BUTT.lerp(TIP, t / 40).x ** 2 + BUTT.lerp(TIP, t / 40).z ** 2) ** 0.5 for t in range(41))
assert CLEAR > 0.70, CLEAR     # colete 0,60 + meia coronha


def head():
    H.frustum("head", "fur", (0, 1.82, 0.0), (0, 2.1, 0.02), (0.34, 0.34), (0.42, 0.4), sides=8)
    H.frustum("head", "fur", (0, 2.1, 0.02), (0, 2.32, 0.0), (0.42, 0.4), (0.34, 0.32), sides=8)
    H.frustum("head", "fur_dk", (0, 1.98, 0.18), (0, 1.96, 0.42), (0.17, 0.12), (0.11, 0.08), sides=6)      # focinho
    H.box("head", "nose", (0, 2.02, 0.43), (0.1, 0.07, 0.05))
    for s in (-1, 1):
        H.box("head", "patch", (s * 0.14, 2.1, 0.3), (0.15, 0.12, 0.07))
        H.box("head", "eye", (s * 0.14, 2.1, 0.345), (0.06, 0.05, 0.02))
        H.frustum("head", "ear", (s * 0.3, 2.4, -0.04), (s * 0.34, 2.62, -0.04), (0.16, 0.12), (0.13, 0.1), sides=6)
    H.frustum("head", "hat_rim", (0, 2.17, 0.0), (0, 2.23, 0.0), (0.76, 0.76), (0.74, 0.74), sides=8)         # chapéu cônico
    H.frustum("head", "hat", (0, 2.22, 0.0), (0, 2.46, 0.0), (0.74, 0.74), (0.3, 0.3), sides=8)             # jade escuro
    H.frustum("head", "hat_lt", (0, 2.46, 0.0), (0, 2.56, 0.0), (0.3, 0.3), (0.12, 0.12), sides=8)
    H.frustum("head", "brass", (0, 2.54, 0.0), (0, 2.7, 0.0), (0.14, 0.14), (0.05, 0.05), sides=6)           # ponteira de latão: o acento no alto


def torso():
    H.frustum("pelvis", "belly", (0, 0.46, 0), (0, 0.66, 0), (0.36, 0.38), (0.56, 0.58), sides=8)          # barriga redonda
    H.frustum("pelvis", "belly", (0, 0.66, 0), (0, 0.86, 0), (0.56, 0.58), (0.64, 0.64), sides=8)
    H.frustum("pelvis", "cream", (0, 0.84, 0), (0, 1.14, 0), (0.65, 0.65), (0.62, 0.62), sides=8)         # faixa creme
    H.frustum("spine", "vest", (0, WAIST - 0.03, 0), (0, 1.6, 0), (0.62, 0.62), (0.58, 0.54), sides=8)
    H.frustum("spine", "vest", (0, 1.6, 0), (0, 1.84, 0), (0.58, 0.54), (0.5, 0.42), sides=8)
    H.frustum("spine", "vest", (0, 1.84, 0), (0, 1.98, 0), (0.5, 0.42), (0.3, 0.28), sides=8)             # ombros caídos
    H.frustum("spine", "cream", (0, 1.58, 0), (0, 1.66, 0), (0.59, 0.55), (0.58, 0.54), sides=8)
    # leva seq: coronha e barril liam como um bloco solto atras. Barril menor e encostado nas costas, preso por duas
    # alcas creme que passam por cima dos ombros; a coronha do fuzil agora acaba logo atras da mao (BUTT)
    H.frustum("spine", "barrel", (0, 1.16, -0.5), (0, 1.5, -0.5), (0.24, 0.15), (0.29, 0.18), sides=8)     # barril
    H.frustum("spine", "barrel", (0, 1.5, -0.5), (0, 1.82, -0.5), (0.29, 0.18), (0.24, 0.15), sides=8)
    for y in (1.3, 1.66):
        H.frustum("spine", "band", (0, y, -0.5), (0, y + 0.06, -0.5), (0.29, 0.19), (0.29, 0.19), sides=8)
    for s in (-1, 1):
        H.chain("spine", "cream", [(s * 0.3, 1.62, 0.5), (s * 0.3, 1.97, 0.1), (s * 0.24, 1.86, -0.44)],
                [(0.06, 0.03), (0.06, 0.03), (0.06, 0.03)], sides=4)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "leg", (x, KNEE - 0.04, 0), (x, HIP + 0.06, 0), (0.25, 0.26), (0.32, 0.32), sides=6)
    H.frustum(f"shin.{side}", "leg", (x, ANKLE - 0.02, 0), (x, KNEE + 0.04, 0), (0.24, 0.24), (0.27, 0.27), sides=6)
    H.frustum(f"foot.{side}", "paw", (x, 0.04, -0.04), (x, ANKLE + 0.04, -0.04), (0.26, 0.26), (0.24, 0.24), sides=6)
    H.frustum(f"foot.{side}", "paw", (x, 0.12, 0.04), (x, 0.09, 0.46), (0.26, 0.15), (0.22, 0.1), sides=4)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum(f"arm.{side}", "arm", (s * 0.48, SH_Y + 0.02, 0), elbow, (0.211, 0.234), (0.211, 0.218), sides=6)
        H.frustum(f"forearm.{side}", "arm_dk", elbow, elbow.lerp(wrist, 0.8), (0.211, 0.218), (0.195, 0.203), sides=6)
        H.frustum(f"forearm.{side}", "arm_dk", elbow.lerp(wrist, 0.75), elbow.lerp(wrist, 1.12), (0.211, 0.218), (0.172, 0.179), sides=6)   # punho
    H.frustum("pelvis", "flask", (0.66, 0.5, -0.3), (0.66, 0.74, -0.3), (0.12, 0.1), (0.22, 0.18), sides=8)    # cantil, agora no cinto
    H.frustum("pelvis", "flask", (0.66, 0.74, -0.3), (0.66, 0.9, -0.3), (0.22, 0.18), (0.08, 0.08), sides=8)


def rifle():
    b = "forearm.L"

    def at(d, up=0.0):
        return GRIP_L + AXIS * d + Vector((0, up, 0))
    H.frustum(b, "wood_dk", at(-0.55), at(-0.12), (0.13, 0.25), (0.12, 0.15), sides=4)       # coronha em cunha atrás da mão de trás
    H.frustum(b, "wood", at(-0.12), at(1.86), (0.14, 0.16), (0.13, 0.14), sides=6)           # telha de madeira clara até a boca
    H.frustum(b, "steel", at(0.18, 0.11), at(0.52, 0.11), (0.11, 0.08), (0.10, 0.07), sides=6)     # culatra
    H.frustum(b, "steel", at(0.52, 0.12), at(1.94, 0.10), (0.09, 0.07), (0.08, 0.06), sides=6)     # cano
    H.frustum(b, "brass", at(1.80), at(1.94), (0.18, 0.18), (0.17, 0.17), sides=6)           # braçadeira de latão na boca
    H.frustum(b, "blade", at(1.92), at(2.02), (0.09, 0.07), (0.16, 0.08), sides=6)           # baioneta longa em folha
    H.frustum(b, "blade", at(2.02), at(2.42), (0.16, 0.08), (0.14, 0.07), sides=6)
    H.frustum(b, "blade", at(2.42), at(2.60), (0.14, 0.07), (0.04, 0.03), sides=4)


def make():
    head()
    torso()
    arms()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.04), (s * LEG_X, 0.06, 0.46))
    return out


COIL = (-14.0, 22.0)       # graus: tronco para trás e ombro da coronha recuado na preparação da estocada


def keyed(arm):
    """A preparação da estocada é a própria guarda recolhida. stab_2h arma com a mão ao lado do peito: nesta figura sem
    pescoço e de chapéu largo o fuzil subia à altura do rosto, por baixo da aba, e o braço da frente cruzava o chapéu.
    Aqui os braços ficam como na guarda (as duas mãos no fuzil) e o tronco recua e torce; o golpe sai dali."""
    import bpy
    from mathutils import Quaternion
    act = bpy.data.actions["attack"]
    hit = int(act["contact"])
    arm.animation_data.action = act
    spine = arm.pose.bones["spine"]
    frame = arm.data.bones["spine"].matrix_local.to_3x3().inverted()
    lean = Quaternion(frame @ Vector((0, 0, 1)), math.radians(COIL[1])) @ Quaternion(frame @ Vector((1, 0, 0)), math.radians(COIL[0]))
    first = int(act.frame_range[0])
    for f in range(first + 1, first + hit):
        bpy.context.scene.frame_set(f)
        k = min(1.0, (f - first) / max(1, hit - 3))
        for name in ("arm.L", "forearm.L", "arm.R", "forearm.R"):
            pb = arm.pose.bones[name]
            pb.rotation_quaternion = (1, 0, 0, 0)
            pb.keyframe_insert("rotation_quaternion", frame=f)
        spine.rotation_quaternion = spine.rotation_quaternion @ Quaternion().slerp(lean, k)
        spine.keyframe_insert("rotation_quaternion", frame=f)
    _death(arm, bpy.data.actions["death"])
    arm.animation_data.action = None


# morte: o braço do fuzil cai para fora e o fuzil deita ao lado do corpo, a ponta para o lado da cabeça (no tronco: y para
# cima, z à frente = o céu de quem caiu de costas). A morte da família começava com os braços pendentes (o fuzil saltava
# para a altura do chapéu no primeiro quadro) e acabava com o fuzil apontado para o céu.
LAID_HAND, LAID_AXIS, LAID_BY = Vector((0.8, -0.35, -0.5)), Vector((0.5, 0.85, -0.1)), 0.45


def _triad(a, b):
    from mathutils import Matrix
    a = a.normalized()
    b = (b - a * b.dot(a)).normalized()
    return Matrix((a, b, a.cross(b))).transposed()


def _death(arm, act):
    import bpy
    from mathutils import Quaternion
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    bone = arm.data.bones["arm.L"]

    def blender(v):         # (x, cima, frente) do script -> eixos da armadura
        return Vector((v.x, -v.z, v.y))
    hand = Vector(WRIST["L"]) - Vector((SH_X, SH_Y, 0))
    turn = _triad(blender(LAID_AXIS), blender(LAID_HAND)) @ _triad(blender(AXIS), blender(hand)).inverted()
    rest = bone.matrix_local.to_3x3()
    laid = (rest.inverted() @ turn @ rest).to_quaternion()
    pbs = arm.pose.bones
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        k = min(1.0, (f - first) / max(1.0, (last - first) * LAID_BY))
        k = k * k * (3 - 2 * k)
        pbs["arm.L"].rotation_quaternion = Quaternion().slerp(laid, k)
        pbs["forearm.L"].rotation_quaternion = (1, 0, 0, 0)
        for name in ("arm.R", "forearm.R"):     # o outro braço solta o fuzil aos poucos, em vez de saltar no primeiro quadro
            pbs[name].rotation_quaternion = Quaternion().slerp(pbs[name].rotation_quaternion, k)
        for name in ("arm.L", "forearm.L", "arm.R", "forearm.R"):
            pbs[name].keyframe_insert("rotation_quaternion", frame=f)


_W = Vector(WRIST["L"])
H.build("n03G", "biped", PALETTE, make, joints(), keyed=keyed, hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
