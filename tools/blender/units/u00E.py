"""Lich Ghoul (u00E): medido em artifacts/model-sheets/refs/u00E/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/u00E.py -- <out.glb>

Esqueleto curvado que anda de nocas: manto de pele nas costas, antebracos de pele enormes com garras brancas
longas (1,3x, grossas), orbe verde no peito. Papel brute (idle_brute / walk_brute). Peça de identidade: o reservatório
de vidro verde vivo entre as omoplatas, de pé por cima do manto castanho (o orbe do peito não aparece de cima). Perfil: z = (510 - px) * 0.0072, y = (445 - py) * 0.0072 na prancha.
"""
import math
import pathlib
import sys

import bpy
from mathutils import Quaternion, Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "bone": 0xD6C29E, "bone_dk": 0xB59D78, "fur": 0x7A4A2A, "fur_dk": 0x5A3520, "fur_lt": 0x8E5A34,
    "boot": 0x4A3626, "claw": 0xF4F2EA, "orb": 0x2CFF6E, "orb_dk": 0x12B452, "eye": 0x38FF98, "black": 0x2C1C1E,
    "brass": 0xB08A48,
}

HIP, KNEE, ANKLE = (0.24, 1.1, -0.15), (0.3, 0.82, 0.0), (0.34, 0.2, -0.45)
SH, EL, WR = (0.62, 1.95, 0.3), (0.72, 1.3, 0.35), (0.8, 0.35, 0.58)


def head():
    # (revisor r1: cabeça miúda flutuando à frente da corcunda) crânio 1,3x, recuado até encostar no peito, com pescoço
    k = 1.3

    def g(y, z):
        return (0, 2.0 + (y - 2.0) * k - 0.02, 0.62 + (z - 0.75) * k)

    def r(a, b):
        return (a * k, b * k)
    H.frustum("head", "bone_dk", (0, 1.86, 0.3), g(2.2, 0.76), (0.2, 0.2), (0.15, 0.16), sides=6)           # pescoço: do peito ao crânio
    H.frustum("head", "bone", g(1.86, 0.83), g(2.06, 0.8), r(0.09, 0.1), r(0.14, 0.15), sides=6)             # mandibula
    H.frustum("head", "black", g(1.9, 0.89), g(2.02, 0.89), r(0.07, 0.04), r(0.1, 0.04), sides=4)            # boca
    H.frustum("head", "bone", g(2.04, 0.76), g(2.4, 0.74), r(0.13, 0.17), r(0.18, 0.2), sides=8)             # cranio
    H.frustum("head", "bone_dk", g(2.4, 0.74), g(2.58, 0.7), r(0.18, 0.2), r(0.05, 0.1), sides=8)
    for s in (-1, 1):
        c = g(2.22, 0.9)
        H.box("head", "eye", (s * 0.1 * k, c[1], c[2]), (0.11 * k, 0.1 * k, 0.1 * k))


def reservoir():
    """O reservatório de vidro verde vivo entre as omoplatas: de pé, por cima do manto, com aro e tampa de latão."""
    H.frustum("spine", "brass", (0, 2.04, -0.3), (0, 2.16, -0.27), (0.3, 0.28), (0.3, 0.28), sides=8)
    H.frustum("spine", "orb_dk", (0, 2.16, -0.27), (0, 2.3, -0.24), (0.25, 0.24), (0.27, 0.26), sides=8)
    H.frustum("spine", "orb", (0, 2.3, -0.24), (0, 2.54, -0.19), (0.27, 0.26), (0.24, 0.23), sides=8)
    H.frustum("spine", "brass", (0, 2.54, -0.19), (0, 2.64, -0.17), (0.2, 0.19), (0.12, 0.12), sides=8)


def torso():
    H.frustum("spine", "bone", (0, 1.35, -0.05), (0, 1.95, 0.25), (0.28, 0.22), (0.4, 0.26), sides=8)    # caixa toracica
    H.frustum("spine", "bone_dk", (0, 1.62, 0.1), (0, 1.66, 0.12), (0.34, 0.27), (0.36, 0.28), sides=8)  # costelas
    H.frustum("spine", "bone_dk", (0, 1.8, 0.16), (0, 1.84, 0.18), (0.38, 0.28), (0.4, 0.29), sides=8)
    H.frustum("spine", "fur_dk", (0, 1.8, 0.38), (0, 1.8, 0.44), (0.25, 0.25), (0.23, 0.23), sides=8)    # aro do orbe
    H.frustum("spine", "orb_dk", (0, 1.8, 0.43), (0, 1.8, 0.5), (0.2, 0.2), (0.19, 0.19), sides=8)
    H.frustum("spine", "orb", (0, 1.8, 0.49), (0, 1.8, 0.54), (0.16, 0.16), (0.1, 0.1), sides=8)
    H.frustum("spine", "fur", (0, 1.9, 0.0), (0, 2.22, 0.08), (0.78, 0.42), (0.46, 0.34), sides=8)        # mantle de pele
    H.frustum("spine", "fur_lt", (0, 2.0, -0.02), (0, 2.2, 0.0), (0.8, 0.44), (0.52, 0.34), sides=8)
    cape = [(0, 2.3, -0.1), (0, 1.7, -0.32), (0, 1.2, -0.7), (0, 0.8, -0.95)]
    H.chain("spine", "fur", cape, [(0.5, 0.2), (0.46, 0.2), (0.36, 0.1), (0.06, 0.04)], sides=4)
    H.chain("spine", "bone", [(0, 2.0, -0.36), (0, 1.75, -0.45), (0, 1.3, -0.64)],
            [(0.1, 0.06), (0.1, 0.06), (0.05, 0.04)], sides=4)
    reservoir()
    for s in (-1, 1):       # farrapos da barra do manto, nas laterais
        H.frustum("spine", "fur_dk", (s * 0.42, 1.8, -0.3), (s * 0.5, 1.05, -0.42), (0.1, 0.08), (0.02, 0.03), sides=4)
    H.frustum("pelvis", "bone", (0, 1.0, -0.15), (0, 1.35, -0.08), (0.3, 0.24), (0.26, 0.22), sides=8)
    H.frustum("pelvis", "fur", (0, 1.28, 0.2), (0, 0.82, 0.22), (0.24, 0.04), (0.02, 0.03), sides=4)     # tanga de pele


def leg(s, side):
    x = s
    H.frustum(f"thigh.{side}", "bone", (x * HIP[0], HIP[1] + 0.04, HIP[2]), (x * (KNEE[0] - 0.02), KNEE[1] + 0.05, KNEE[2]),
              (0.15, 0.17), (0.1, 0.12), sides=6)
    H.frustum(f"thigh.{side}", "bone_dk", (x * KNEE[0], KNEE[1] + 0.08, KNEE[2]), (x * KNEE[0], KNEE[1] - 0.06, KNEE[2] + 0.04),
              (0.13, 0.14), (0.15, 0.15), sides=6)
    H.frustum(f"shin.{side}", "fur_dk", (x * KNEE[0], KNEE[1] - 0.02, KNEE[2] + 0.03), (x * ANKLE[0], 0.42, ANKLE[2] + 0.04),
              (0.14, 0.14), (0.1, 0.1), sides=6)                                                            # canela enfaixada escura: base escura
    H.frustum(f"shin.{side}", "boot", (x * ANKLE[0], 0.14, ANKLE[2]), (x * ANKLE[0], 0.52, ANKLE[2] + 0.03),
              (0.14, 0.14), (0.18, 0.17), sides=6)
    H.frustum(f"foot.{side}", "boot", (x * ANKLE[0], 0.1, ANKLE[2] - 0.05), (x * ANKLE[0], 0.07, 0.05),
              (0.14, 0.1), (0.15, 0.07), sides=6)
    H.frustum(f"foot.{side}", "boot", (x * ANKLE[0], 0.07, 0.0), (x * ANKLE[0], 0.05, 0.3), (0.16, 0.07), (0.15, 0.05), sides=6)
    for dx in (-0.09, 0, 0.09):
        H.frustum(f"foot.{side}", "claw", (x * ANKLE[0] + dx, 0.05, 0.28), (x * ANKLE[0] + dx * 1.2, 0.03, 0.5),
                  (0.035, 0.03), (0.005, 0.005), sides=4)


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    H.frustum(a, "fur", (s * 0.5, 1.98, 0.28), (s * 0.7, 1.95, 0.3), (0.16, 0.2), (0.17, 0.2), sides=8)    # ombro de pele
    H.frustum(a, "bone", (s * SH[0], SH[1] - 0.02, SH[2]), (s * EL[0], EL[1] + 0.04, EL[2]), (0.13, 0.13), (0.1, 0.1), sides=6)
    H.frustum(a, "bone_dk", (s * EL[0], EL[1] + 0.08, EL[2]), (s * EL[0], EL[1] - 0.08, EL[2]), (0.12, 0.12), (0.13, 0.13), sides=6)
    H.frustum(f, "fur", (s * EL[0], 1.22, 0.36), (s * 0.77, 0.7, 0.47), (0.19, 0.19), (0.21, 0.2), sides=6)    # luva de pele
    H.frustum(f, "fur_dk", (s * 0.77, 0.7, 0.47), (s * WR[0], 0.34, WR[2]), (0.21, 0.2), (0.19, 0.17), sides=6)
    H.frustum(f, "bone_dk", (s * WR[0], 0.36, WR[2]), (s * WR[0], 0.24, WR[2] + 0.04), (0.17, 0.15), (0.17, 0.1), sides=6)
    for dx in (-0.15, 0.0, 0.15):       # três garras brancas, 1,3x mais longas e grossas
        H.frustum(f, "claw", (s * WR[0] + dx, 0.32, WR[2] + 0.02), (s * WR[0] + dx * 1.5, 0.05, 1.14),
                  (0.085, 0.08), (0.03, 0.03), sides=4)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, 1.1, -0.15), (0, 1.35, -0.08)), "spine": ((0, 1.35, -0.08), (0, 2.0, 0.3)),
           "head": ((0, 2.0, 0.5), (0, 2.3, 1.0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        out[f"foot.{side}"] = ((s * ANKLE[0], ANKLE[1], ANKLE[2]), (s * ANKLE[0], 0.06, 0.5))
    return out


def knuckle_walk(arm):
    """Caminhada de nocas legivel da camera: os dois bracos longos de garra alternam passo amplo (erguem e alcancam a
    frente fora de fase) acompanhados de um leve balanco lateral do tronco."""
    walk = bpy.data.actions.get("walk")
    if not walk:
        return
    first, last = (int(round(f)) for f in walk.frame_range)
    span = max(last - first + 1, 1)
    arm.animation_data.action = walk
    sp = arm.pose.bones["spine"]
    sp_rest = sp.bone.matrix_local.to_3x3()
    rests = {b: arm.pose.bones[b].bone.matrix_local.to_3x3() for b in ("arm.L", "arm.R", "forearm.L", "forearm.R")}
    base_sp = []
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        base_sp.append(sp.rotation_quaternion.copy())
    H._drop_keys(walk, {"arm.L", "arm.R", "forearm.L", "forearm.R"})
    for idx, f in enumerate(range(first, last + 1)):
        a = 2.0 * math.pi * idx / span
        for side, ph in (("L", 0.0), ("R", math.pi)):
            swing = 28.0 * math.sin(a + ph)
            lift = 24.0 * max(0.0, math.cos(a + ph))
            for name, deg in ((f"arm.{side}", -swing), (f"forearm.{side}", -lift)):
                r = rests[name]
                q = (r.inverted() @ Quaternion(Vector((1, 0, 0)), math.radians(deg)).to_matrix() @ r).to_quaternion()
                pb = arm.pose.bones[name]
                pb.rotation_quaternion = q
                pb.keyframe_insert("rotation_quaternion", frame=f)
        roll = Quaternion(Vector((0, -1, 0)), math.radians(5.0 * math.sin(a)))
        yaw = Quaternion(Vector((0, 0, 1)), math.radians(7.0 * math.sin(a)))
        q_sp = (sp_rest.inverted() @ (yaw @ roll).to_matrix() @ sp_rest).to_quaternion()
        sp.rotation_quaternion = base_sp[idx] @ q_sp
        sp.keyframe_insert("rotation_quaternion", frame=f)
    for pb in arm.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0)
    arm.animation_data.action = None


def _dual_slam(f, first, last, hit):
    """Corte duplo simetrico (attack2): ergue AMBOS os bracos de garra compactos para cima e A FRENTE dos ombros
    (sem abrir para tras na projecao da camera de partida) e crava ambos para a frente-baixo."""
    hit = hit or first + 9
    t = f - hit
    tracks = {
        "spine": [(-9, (0, 0, 0)), (-5, (-16, 0, 0)), (-2, (-20, 0, 0)), (0, (24, 0, 0)), (3, (22, 0, 0)), (10, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-5, (-10, 0, 0)), (-2, (-12, 0, 0)), (0, (14, 0, 0)), (3, (12, 0, 0)), (10, (0, 0, 0))],
        "arm.L": [(-9, (0, 0, 0)), (-5, (-106, -12, 12)), (-2, (-118, -14, 14)), (0, (-48, -6, 6)), (3, (-42, -4, 4)), (10, (0, 0, 0))],
        "forearm.L": [(-9, (0, 0, 0)), (-5, (-26, 0, 4)), (-2, (-30, 0, 4)), (0, (-12, 0, 0)), (3, (-10, 0, 0)), (10, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-5, (-106, 12, -12)), (-2, (-118, 14, -14)), (0, (-48, 6, -6)), (3, (-42, 4, -4)), (10, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-5, (-26, 0, -4)), (-2, (-30, 0, -4)), (0, (-12, 0, 0)), (3, (-10, 0, 0)), (10, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _ghoul_cast(f, first, last, _hit):
    """Feitico de invocacao (spell): ergue AMBOS os bracos de garra simetricos bem altos e A FRENTE dos ombros
    (compactos em X para que o braco direito nunca pareca recuado atras do quadril na camera de partida)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-22, 0, 0), "head": sc(-16, 0, 0),
        "arm.L": sc(-118, -16, 14), "forearm.L": sc(-22, 0, 4),
        "arm.R": sc(-118, 16, -14), "forearm.R": sc(-22, 0, -4),
    }, {}


def animate(arm):
    knuckle_walk(arm)
    K.overlay(arm, {
        "attack2": (_dual_slam, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R")),
        "spell": (_ghoul_cast, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R")),
    })


# garras: mãos nuas que golpeiam ao longo do antebraço (a medida as lia como lâminas a 47 graus e o dual_stab virava arco curto)
H.build("u00E", "biped", PALETTE, make, joints(), hand="L:-;R:-", own_arm=True, flat=True, keyed=animate)
