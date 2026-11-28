"""Goblin Rocketeer (n02M): medido em artifacts/model-sheets/refs/n02M/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02M.py -- <out.glb>

Goblin de capacete-domo de aba larga em aco claro, mascara de gas, jaqueta e ombreiras petroleo-verde (o matiz da
unidade), luvas enormes. Pose do papel fwd (idle_fwd / walk_fwd): o tubo de foguete 1,5x vai NO OMBRO direito,
nivelado a frente (preso na coluna, bone spine), com a ogiva laranja-vermelha saindo da boca; a mao direita segura o
punho debaixo do tubo, a esquerda cruza o peito e apoia a frente dele.
"""
import math
import pathlib
import sys

import bpy
from mathutils import Quaternion, Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "skin": 0x7E8A3E, "skin_dk": 0x5F6A2E, "helmet": 0xC2C6C8, "helmet_dk": 0x858B92, "teal": 0x2F7F78, "teal_dk": 0x235F5A,
    "gold": 0xD9AE40, "mask": 0x6A4630, "glass": 0xC8CCD4, "glove": 0x85603C, "glove_dk": 0x6A4A2E, "suit": 0x4F525C,
    "apron": 0x4A3030, "wrap": 0xC8B58A, "boot": 0x3A3840, "tube": 0x78BFAE, "tube_dk": 0x2C5C58, "fire": 0xFFA020,
    "strap": 0x6E4A32, "warhead": 0xF0501E, "warhead_lt": 0xFFB030,
}

HIP, KNEE, ANKLE, LEG_X = 0.62, 0.35, 0.13, 0.28
WAIST, NECK, TOP = 0.85, 1.4, 2.16
SH_X, SH_Y = 0.5, 1.28
TUBE_X, TUBE_Y, TUBE_R = -0.6, 1.62, 0.25         # o tubo no ombro direito, nivelado: de z = -0.95 (escape) a 1.1 (boca)
ELBOW = {"L": (0.34, 1.0, 0.5), "R": (-0.78, 0.98, 0.16)}
WRIST = {"L": (-0.4, 1.34, 0.76), "R": (-0.6, 1.3, 0.4)}      # a esquerda chega por baixo do tubo


def head():
    H.frustum("head", "skin", (0, 1.45, 0.05), (0, 1.66, 0.05), (0.22, 0.2), (0.26, 0.24), sides=8)
    H.frustum("head", "skin", (0, 1.66, 0.05), (0, 1.86, 0.05), (0.26, 0.24), (0.24, 0.22), sides=8)
    H.frustum("head", "mask", (0, 1.62, 0.2), (0, 1.52, 0.55), (0.11, 0.11), (0.08, 0.08), sides=6)
    H.frustum("head", "gold", (0, 1.52, 0.52), (0, 1.5, 0.68), (0.1, 0.1), (0.1, 0.1), sides=6)
    for s in (-1, 1):
        H.frustum("head", "mask", (s * 0.11, 1.72, 0.25), (s * 0.11, 1.72, 0.33), (0.115, 0.115), (0.115, 0.115), sides=8)
        H.frustum("head", "glass", (s * 0.11, 1.72, 0.32), (s * 0.11, 1.72, 0.36), (0.085, 0.085), (0.085, 0.085), sides=8)
        H.frustum("head", "skin", (s * 0.2, 1.8, 0.0), (s * 0.74, 1.9, -0.04), (0.1, 0.16), (0.01, 0.02), sides=4)      # orelha
        H.frustum("head", "skin_dk", (s * 0.2, 1.76, 0.0), (s * 0.5, 1.8, -0.02), (0.06, 0.08), (0.03, 0.04), sides=4)
    H.frustum("head", "helmet", (0, 1.82, 0.12), (0, 1.9, 0.1), (0.62, 0.68), (0.46, 0.5), sides=8)           # aba clara, caida
    H.frustum("head", "helmet_dk", (0, 1.9, 0.06), (0, 2.04, 0.05), (0.4, 0.39), (0.3, 0.3), sides=8)         # copa cinza medio, afunilada
    H.frustum("head", "helmet_dk", (0, 2.04, 0.05), (0, 2.14, 0.04), (0.3, 0.3), (0.12, 0.12), sides=8)
    H.frustum("head", "gold", (0, 2.12, 0.04), (0, 2.2, 0.04), (0.07, 0.07), (0.03, 0.03), sides=6)           # botao do topo


def torso():
    H.frustum("spine", "suit", (0, 0.7, 0), (0, 1.0, 0), (0.3, 0.24), (0.34, 0.26), sides=8)
    H.frustum("spine", "suit", (0, 1.0, 0), (0, 1.4, 0), (0.34, 0.26), (0.38, 0.27), sides=8)
    H.frustum("spine", "teal", (0, 0.82, 0.2), (0, 1.3, 0.22), (0.34, 0.12), (0.4, 0.13), sides=8)         # peitoral
    H.frustum("spine", "gold", (0, 0.78, 0.2), (0, 0.84, 0.22), (0.33, 0.11), (0.33, 0.11), sides=4)
    H.frustum("pelvis", "apron", (0, 0.3, 0.14), (0, 0.84, 0.1), (0.36, 0.1), (0.31, 0.1), sides=4)       # avental
    H.frustum("pelvis", "suit", (0, 0.55, 0), (0, 0.88, 0), (0.3, 0.24), (0.3, 0.24), sides=8)


def tube():
    """Tubo de foguete no ombro direito, nivelado a frente (osso proprio sob spine): recua no tiro e cai deitado na morte."""
    def at(z):
        return (TUBE_X, TUBE_Y, z)
    r = (TUBE_R, TUBE_R)
    H.frustum("tube", "gold", at(-1.05), at(-0.8), (0.33, 0.33), (0.2, 0.2), sides=8)           # funil do escape
    H.frustum("tube", "tube", at(-0.8), at(1.0), r, r, sides=8)
    for z in (-0.62, 0.52):
        H.frustum("tube", "tube_dk", at(z), at(z + 0.16), (0.28, 0.28), (0.28, 0.28), sides=8)  # cintas
    H.frustum("tube", "gold", at(0.96), at(1.1), (0.27, 0.27), (0.32, 0.32), sides=8)               # boca em sino
    H.frustum("warhead", "warhead", at(1.1), at(1.22), (0.22, 0.22), (0.24, 0.24), sides=8)      # ogiva saindo da boca
    H.frustum("warhead", "warhead", at(1.22), at(1.5), (0.24, 0.24), (0.03, 0.03), sides=8)
    H.frustum("warhead", "warhead_lt", at(1.4), at(1.52), (0.09, 0.09), (0.02, 0.02), sides=4)
    H.box("tube", "tube_dk", (TUBE_X, TUBE_Y - 0.3, 0.42), (0.14, 0.2, 0.16))                   # punho debaixo do tubo
    H.frustum("spine", "strap", (-0.3, 1.46, 0.0), (-0.72, 1.4, 0.0), (0.12, 0.2), (0.12, 0.2), sides=4)      # berco no ombro


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    top = 1.4 if s < 0 else 1.5         # a ombreira direita e baixa: o tubo assenta nela
    H.frustum(a, "teal", (s * 0.52, 1.12, 0), (s * 0.52, 1.38, 0), (0.25, 0.24), (0.27, 0.26), sides=8)       # ombreira
    H.frustum(a, "gold", (s * 0.52, 1.1, 0), (s * 0.52, 1.16, 0), (0.27, 0.26), (0.27, 0.26), sides=8)
    H.frustum(a, "teal", (s * 0.52, 1.38, 0), (s * 0.52, top, 0), (0.27, 0.26), (0.1, 0.1), sides=8)
    H.frustum(a, "skin", (s * SH_X, 1.26, 0), elbow, (0.15, 0.15), (0.13, 0.13), sides=6)
    H.frustum(f, "skin", elbow, elbow.lerp(wrist, 0.45), (0.13, 0.13), (0.12, 0.12), sides=6)
    H.frustum(f, "glove", elbow.lerp(wrist, 0.35), elbow.lerp(wrist, 0.7), (0.13, 0.14), (0.21, 0.2), sides=6)      # punho da luva
    H.frustum(f, "glove_dk", elbow.lerp(wrist, 0.66), elbow.lerp(wrist, 0.76), (0.22, 0.21), (0.22, 0.21), sides=6)
    H.frustum(f, "glove", elbow.lerp(wrist, 0.74), elbow.lerp(wrist, 1.1), (0.21, 0.2), (0.24, 0.22), sides=6)       # luva enorme


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "suit", (x, KNEE - 0.03, 0), (x, HIP + 0.05, 0), (0.14, 0.15), (0.19, 0.19), sides=6)
        H.frustum(f"shin.{side}", "wrap", (x, ANKLE, 0), (x, KNEE + 0.02, 0), (0.15, 0.15), (0.13, 0.13), sides=6)
        for y in (0.2, 0.28):
            H.frustum(f"shin.{side}", "glove_dk", (x, y, 0), (x, y + 0.03, 0), (0.155, 0.155), (0.155, 0.155), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.04), (x, 0.17, -0.02), (0.18, 0.17), (0.15, 0.15), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.1, 0.0), (x, 0.08, 0.4), (0.18, 0.1), (0.15, 0.06), sides=4)


def make():
    head()
    torso()
    tube()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.05), (0, TOP, 0.05))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.4))
    return out


EXTRAS = [
    ("tube", "spine", (TUBE_X, TUBE_Y - 0.14, 0.0), (TUBE_X, TUBE_Y - 0.14, 0.8)),
    ("warhead", "tube", (TUBE_X, TUBE_Y, 1.1), (TUBE_X, TUBE_Y, 1.5)),
]


def _rocket_attack(arm, tb, wh, local_turn):
    for act in (a for a in bpy.data.actions if a.name.startswith("attack")):
        first, last = (int(round(f)) for f in act.frame_range)
        hit = int(act.get("contact", 0)) or first + 6
        back = min(last - 3, hit + 10)
        arm.animation_data.action = act
        H._drop_keys(act, {"tube", "warhead"})
        for f, kick, pitch in ((first, 0.0, 0.0), (hit - 1, 0.0, 0.0), (hit, 1.0, 12.0), (hit + 1, 0.85, 10.0),
                               (hit + 3, 0.35, 4.0), (hit + 6, 0.0, 0.0), (last, 0.0, 0.0)):
            if first <= f <= last:
                tb.location = (0.0, -0.32 * kick, 0.0)
                tb.rotation_quaternion = local_turn(Quaternion(Vector((1, 0, 0)), math.radians(-pitch)))
                tb.keyframe_insert("location", frame=f)
                tb.keyframe_insert("rotation_quaternion", frame=f)
        for f, sc, slide in ((first, 1.0, 0.0), (hit - 1, 1.0, 0.0), (hit, H.GONE, 0.0), (back, H.GONE, -0.3),
                             (back + 1, 1.0, -0.3), (last - 1, 1.0, 0.0), (last, 1.0, 0.0)):
            if first <= f <= last:
                wh.scale = (sc, sc, sc)
                wh.location = (0.0, slide, 0.0)
                wh.keyframe_insert("scale", frame=f)
                wh.keyframe_insert("location", frame=f)


def _rocket_death(arm, tb, tb_rest):
    death = bpy.data.actions.get("death")
    if not death:
        return
    first, last = (int(round(f)) for f in death.frame_range)
    by = first + max(2, round((last - first) * 0.38))
    arm.animation_data.action = death
    H._drop_keys(death, {"tube"})
    bpy.context.scene.frame_set(last)
    # eixo do tubo no ultimo quadro (apontava para cima) -> deitado horizontalmente no chao ao lado do corpo
    cur = (tb.matrix.to_3x3() @ Vector((0, 1, 0))).normalized()
    want = Vector((-0.38, 0.92, -0.02)).normalized()
    parent_m = tb.parent.matrix.to_3x3()
    rest_rel = tb.parent.bone.matrix_local.to_3x3().inverted() @ tb_rest
    turn_arm = cur.rotation_difference(want).to_matrix()
    down = (rest_rel.inverted() @ parent_m.inverted() @ turn_arm @ parent_m @ rest_rel).to_quaternion()
    # desliza o tubo um pouco para fora/lado do ombro para apoiar no chao sem atravessar o peito
    shift = (parent_m @ rest_rel).inverted() @ Vector((-0.24, 0.08, -0.18))
    for f in range(first, last + 1):
        t = min(max((f - first) / max(by - first, 1), 0.0), 1.0)
        s = t * t * (3 - 2 * t)
        tb.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(down, s)
        tb.location = shift * s
        tb.keyframe_insert("rotation_quaternion", frame=f)
        tb.keyframe_insert("location", frame=f)
    # re-assenta o corpo no chao agora que o tubo nao finca em pe sob o tronco
    root = arm.pose.bones["root"]
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    to_root = (arm.matrix_world.to_3x3() @ root.bone.matrix_local.to_3x3()).inverted()
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        low, _ = H._low_middle(meshes, {})
        if abs(low) > 1e-4:
            root.location = root.location + to_root @ Vector((0.0, 0.0, -low))
            root.keyframe_insert("location", frame=f)


def rocket_keys(arm):
    """Recuo do tubo + disparo/recarga da ogiva no attack; na morte o tubo cai deitado no chao ao lado do corpo."""
    tb, wh = arm.pose.bones["tube"], arm.pose.bones["warhead"]
    tb_rest = tb.bone.matrix_local.to_3x3()

    def local_turn(q_arm):
        return (tb_rest.inverted() @ q_arm.to_matrix() @ tb_rest).to_quaternion()

    _rocket_attack(arm, tb, wh, local_turn)
    _rocket_death(arm, tb, tb_rest)
    for pb in (tb, wh):
        pb.location, pb.rotation_quaternion, pb.scale = (0, 0, 0), (1, 0, 0, 0), (1, 1, 1)
    arm.animation_data.action = None


H.build("n02M", "biped", PALETTE, make, joints(), extras=EXTRAS, keyed=rocket_keys, flat=True)
