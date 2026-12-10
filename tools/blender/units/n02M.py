"""Goblin Rocketeer (n02M), geometry standard v2: the skeleton, pose, palette, extras, keys and build call of
tools/blender/units/n02M.py.

    UNIT_SCRIPT=tools/v2/units/n02M.py OUT_ID=n02M-v2 tools/blender/hand_review.sh n02M biped

The senior form of the Lunatic Goblin (n01V), in the same construction: flesh in three greens by facet, one hull
skull with diamond blade ears, a dark ball on every pivot, mittens as slanted hulls, turned gear with one broad band.
His own gear: the pale steel brodie helmet cocked back off the launcher, the gas mask with the brass filter and two
pale lenses, petrol-teal pauldrons and bib, and the mint rocket tube level on the right shoulder (bones tube /
warhead): one turned barrel with two dark hoops, a brass venturi behind, a brass bell in front with a dark open
bore, and the orange warhead standing out of it (the one saturated accent).

Grip: the original measures no weapon on either forearm (grip L/R None): the tube is on its own bone, and everything
on the forearms stays inside the original glove's reach (0.5 m from the bone).
"""
import math
import pathlib
import sys

import bpy
from mathutils import Quaternion, Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0x7E8A3E, "skin_dk": 0x5F6A2E, "skin_lt": 0x97A550, "helmet": 0xC2C6C8, "helmet_md": 0xA4A9AE,
    "helmet_dk": 0x858B92, "crown_lt": 0x979DA4, "teal": 0x2F7F78, "teal_dk": 0x235F5A, "teal_lt": 0x3C958C,
    "gold": 0xD9AE40, "gold_dk": 0xB0872A, "mask": 0x6A4630, "mask_dk": 0x523524, "glass": 0xC8CCD4,
    "glove": 0x85603C, "glove_dk": 0x6A4A2E, "glove_lt": 0x9C7448, "suit": 0x4F525C, "suit_lt": 0x61646F,
    "apron": 0x4A3030, "wrap": 0xC8B58A, "wrap_dk": 0xA8966E, "boot": 0x3A3840, "boot_lt": 0x4C4A54,
    "tube": 0x78BFAE, "tube_lt": 0x8ED2C1, "tube_md": 0x5CA493, "tube_dk": 0x2C5C58, "bore": 0x2A2C33,
    "strap": 0x6E4A32, "warhead": 0xF0501E, "warhead_dk": 0xC93C14, "warhead_lt": 0xFFB030,
}
SKIN = ("skin_lt", "skin", "skin_dk")
TEAL = ("teal_lt", "teal", "teal_dk")
GLOVE = ("glove_lt", "glove", "glove_dk")
SUIT = ("suit_lt", "suit", "suit")
TUBE = ("tube_lt", "tube", "tube_md")
BRASS = ("gold", "gold", "gold_dk")

HIP, KNEE, ANKLE, LEG_X = 0.62, 0.35, 0.13, 0.28
WAIST, NECK, TOP = 0.85, 1.4, 2.16
SH_X, SH_Y = 0.5, 1.28
TUBE_X, TUBE_Y, TUBE_R = -0.6, 1.62, 0.25         # o tubo no ombro direito, nivelado: de z = -1.05 (escape) a 1.1 (boca)
ELBOW = {"L": (0.34, 1.0, 0.5), "R": (-0.78, 0.98, 0.16)}
WRIST = {"L": (-0.4, 1.34, 0.76), "R": (-0.6, 1.3, 0.4)}      # a esquerda chega por baixo do tubo

# the trunk: (height, half width, half depth front, half depth back)
CHEST = S.body([(0.7, 0.31, 0.25, 0.24), (1.0, 0.36, 0.28, 0.26), (1.26, 0.42, 0.3, 0.27), (1.38, 0.33, 0.24, 0.24),
                (1.46, 0.2, 0.17, 0.18)])


def sym(points):
    return [(s * x, y, z) for s in (-1, 1) for x, y, z in points]


def head():
    """One hull skull, wide at the cheeks; the gas mask a snout with the brass filter, two pale lenses in dark rims;
    the left ear a blade out to the side, the right one laid back along the tube; the brodie helmet cocked back and
    off the launcher."""
    S.loft("head", "skin_dk", [((0, 1.36, 0.02), 0.17, 0.15), ((0, 1.54, 0.04), 0.2, 0.17)], sides=8, axis=Y)       # neck
    S.hull("head", SKIN, sym([
        (0.08, 1.46, 0.27), (0.22, 1.52, 0.1), (0.18, 1.54, 0.29), (0.33, 1.68, 0.14), (0.28, 1.7, 0.31),
        (0.31, 1.86, 0.1), (0.22, 1.86, 0.31), (0.22, 1.52, -0.14), (0.31, 1.7, -0.2), (0.27, 1.88, -0.16)]))
    S.hull("head", ("mask", "mask", "mask_dk"), sym([                                                              # snout
        (0.2, 1.72, 0.26), (0.2, 1.52, 0.26), (0.13, 1.64, 0.5), (0.12, 1.46, 0.5), (0.06, 1.62, 0.6), (0.06, 1.47, 0.6)]))
    S.lathe("head", BRASS, (0, 1.53, 0.56), (0, 1.5, 0.76), [(0.11, 0.0), (0.14, 0.2), (0.14, 0.85), (0.1, 1.0)], sides=8)
    for s in (-1, 1):                                                                                              # goggles
        c = Vector((s * 0.15, 1.78, 0.26))
        S.lathe("head", "mask_dk", c, c + Z * 0.1, [(0.15, 0.0), (0.155, 0.6), (0.13, 1.0)], sides=8)
        S.lathe("head", "glass", c + Z * 0.08, c + Z * 0.125, [(0.11, 0.0), (0.1, 1.0)], sides=8)
    S.loft("head", SKIN, [((0.27, 1.68, -0.02), 0.09, 0.2), ((0.58, 1.7, -0.06), 0.08, 0.17),
                          ((0.94, 1.8, -0.14), 0.0, 0.0)], sides=4, shape="point", side=Z, front=Y)                # left ear
    S.loft("head", SKIN, [((-0.27, 1.7, -0.08), 0.09, 0.19), ((-0.31, 1.77, -0.4), 0.07, 0.15),
                          ((-0.33, 1.86, -0.72), 0.0, 0.0)], sides=4, shape="point", side=Y, front=X)               # right ear
    a = Vector((0, 1.86, -0.02))
    b = a + Vector((0.12, 1.0, -0.32)).normalized() * 0.36
    S.lathe("head", ("helmet", "helmet", "helmet_md"), a, b, [(0.3, 0.0), (0.45, -0.04), (0.47, 0.05), (0.36, 0.26)], sides=10)
    S.lathe("head", ("crown_lt", "helmet_dk", "helmet_dk"), a, b, [(0.35, 0.16), (0.34, 0.3), (0.29, 0.56), (0.2, 0.78),
                                                                   (0.1, 0.9)], sides=10)
    S.lathe("head", "gold", a, b, [(0.1, 0.86), (0.09, 0.98), (0.04, 1.06)], sides=6)                                # button


def torso():
    S.loft("spine", SUIT, [CHEST(y) for y in (0.7, 1.0, 1.26, 1.38, 1.46)], sides=10, **CHEST.frame)
    S.hull("spine", TEAL, sym([                                                                                    # bib
        (0.33, 0.84, 0.22), (0.3, 0.84, 0.31), (0.42, 1.28, 0.2), (0.34, 1.3, 0.35), (0.18, 1.38, 0.3), (0.0, 0.84, 0.36),
        (0.0, 1.2, 0.4), (0.36, 0.86, 0.06), (0.44, 1.26, 0.04)]))
    S.loft("spine", TEAL, [CHEST(1.12, 0.02), CHEST(1.18, 0.045), CHEST(1.28, 0.045), CHEST(1.38, 0.04), CHEST(1.46, 0.03)],
           sides=10, **CHEST.frame)                                                                                # jacket yoke
    S.loft("spine", "gold", [CHEST(0.75, 0.03), CHEST(0.77, 0.055), CHEST(0.82, 0.055), CHEST(0.84, 0.03)], sides=10, **CHEST.frame)
    S.loft("pelvis", "suit", [((0, 0.5, 0), 0.28, 0.22), ((0, 0.62, 0), 0.33, 0.25), ((0, 0.9, 0), 0.31, 0.24)], sides=8, axis=Y)
    S.hull("pelvis", "apron", sym([(0.37, 0.3, 0.1), (0.36, 0.3, 0.26), (0.0, 0.28, 0.32), (0.31, 0.84, 0.08),
                                   (0.3, 0.84, 0.27), (0.0, 0.84, 0.32)]))
    S.hull("spine", "strap", [(x, y, z) for z in (-0.24, 0.24) for x, y in (                                        # cradle
        (-0.28, 1.36), (-0.34, 1.5), (-0.8, 1.44), (-0.84, 1.3), (-0.4, 1.3))])


def tube():
    """Rocket tube on the right shoulder, level and forward (its own bone under spine): it kicks on the shot and
    falls flat in the death."""
    a, b = Vector((TUBE_X, TUBE_Y, -1.05)), Vector((TUBE_X, TUBE_Y, 1.1))

    def turned(bone, tone, rows, sides=10):
        return S.lathe(bone, tone, a, b, [(r, (z + 1.05) / 2.15) for z, r in rows], sides=sides)

    turned("tube", BRASS, [(-0.97, 0.27), (-1.05, 0.27), (-1.05, 0.33), (-1.0, 0.33), (-0.8, 0.2), (-0.74, 0.2)])      # venturi
    turned("tube", "bore", [(-0.99, 0.265), (-0.96, 0.265)])
    turned("tube", TUBE, [(-0.82, 0.2), (-0.74, 0.26), (-0.3, 0.265), (0.3, 0.25), (0.98, 0.25)])
    for z in (-0.62, 0.52):                                                                                        # hoops
        turned("tube", "tube_dk", [(z - 0.04, 0.25), (z, 0.3), (z + 0.18, 0.3), (z + 0.22, 0.25)])
    turned("tube", BRASS, [(0.97, 0.25), (1.0, 0.29), (1.07, 0.345), (1.1, 0.345), (1.1, 0.3), (1.02, 0.29)])           # bell
    turned("tube", "bore", [(1.0, 0.285), (1.035, 0.285)])
    turned("warhead", ("warhead", "warhead", "warhead_dk"), [(1.0, 0.2), (1.1, 0.22), (1.24, 0.25), (1.42, 0.1)], sides=8)
    turned("warhead", "warhead_lt", [(1.38, 0.13), (1.44, 0.09), (1.52, 0.0)], sides=8)
    S.hull("tube", "tube_dk", [(TUBE_X + sx * w, TUBE_Y + y, z) for sx in (-1, 1) for w, y, z in (                  # grip
        (0.08, -0.22, 0.28), (0.07, -0.44, 0.34), (0.07, -0.44, 0.5), (0.08, -0.22, 0.66), (0.06, -0.34, 0.62))])


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, 1.26, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    top = 1.39 if s < 0 else 1.56         # a ombreira direita e baixa: o tubo assenta nela
    low, high = Vector((s * 0.52, 1.06, 0)), Vector((s * 0.52, top, 0))
    S.lathe(a, TEAL, low, high, [(0.29, 0.0), (0.35, 0.2), (0.34, 0.52), (0.24, 0.84), (0.0, 1.0)], sides=8)         # ombreira
    S.lathe(a, "gold", low, low + Y * 0.1, [(0.3, -0.2), (0.355, 0.1), (0.355, 0.45), (0.33, 0.6)], sides=8)
    S.limb(a, SKIN, sh, elbow, 0.17, 0.15, swell=1.12)
    S.joint(f, "skin_dk", elbow, 0.14, 0.14, grow=1.12, n=12)
    S.limb(f, SKIN, elbow, elbow.lerp(wrist, 0.5), 0.15, 0.13)

    def at(k):
        return elbow.lerp(wrist, k)

    S.loft(f, GLOVE, [(at(0.4), 0.125), (at(0.48), 0.17), (at(0.7), 0.23), (at(0.76), 0.2)], sides=8)               # gauntlet cuff
    # o punho: uma luva-cunha dentro do alcance da luva do original (ate 1.1 do antebraco, raio 0.24); nada alem disso
    # neste osso, para a pega continuar None
    pts = S.ring_points([(at(0.72), 0.19, 0.2), (at(0.9), 0.24, 0.23), (at(1.02), 0.22, 0.2), (at(1.09), 0.14, 0.12)], sides=8)
    cap = TUBE_Y - TUBE_R + 0.04      # a palma fecha debaixo do tubo
    S.hull(f, GLOVE, [(p.x, min(p.y, cap), p.z) for p in pts])


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        hip, knee = Vector((x, HIP + 0.05, 0)), Vector((x, KNEE, 0))
        S.limb(f"thigh.{side}", "suit", hip, knee, (0.2, 0.21), (0.17, 0.17), swell=1.06)
        S.joint(f"shin.{side}", "suit", knee, 0.17, 0.17, grow=1.05, n=12)
        S.limb(f"shin.{side}", ("wrap", "wrap", "wrap_dk"), knee, (x, ANKLE, 0), (0.17, 0.17), (0.15, 0.16), swell=1.08)
        S.loft(f"foot.{side}", "boot", [((x, 0.05, -0.02), 0.18, 0.19), ((x, 0.14, -0.02), 0.18, 0.19),
                                        ((x, 0.19, -0.02), 0.21, 0.22), ((x, 0.22, -0.02), 0.17, 0.18)], sides=8, axis=Y)
        S.loft(f"foot.{side}", ("boot_lt", "boot", "boot"), [
            ((x, 0.09, -0.22), 0.12, 0.05), ((x, 0.11, -0.16), 0.18, 0.09), ((x, 0.12, 0.1), 0.2, 0.12, 0.08),
            ((x, 0.11, 0.32), 0.19, 0.09, 0.07), ((x, 0.08, 0.46), 0.12, 0.05)], sides=8, side=X, front=Y, axis=Z)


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
