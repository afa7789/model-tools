"""Skeletal Hero (n00C): measured on artifacts/model-sheets/refs/n00C/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00C.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # casaco cinza-chumbo de oficial (era marrom), gorjal de aço claro, faixa verde no quepe; carvão no lugar do preto
    "coat": 0x4F525B, "coat_dk": 0x3C3F47, "coat_lt": 0x6C707C, "collar": 0xB9BEC8, "bone": 0xD8CDAE, "bone_dk": 0xB5A885,
    "cap": 0x7E838F, "visor": 0x33353B, "eye": 0x35E04A, "black": 0x2A2B30, "haft": 0x6A4A32,
    "blade": 0x9A9EA8, "blade_lt": 0xD6DAE0, "cap_band": 0x35E04A, "cap_lt": 0x989DA8, "belt": 0x5A4636,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.1, 0.5, 0.17, 0.28, 0.43, 0.5
WAIST, NECK, TOP = 1.42, 2.16, 2.72
SH_X, SH_Y = 0.54, 2.12         # ossos como na rodada anterior: o curso do stab_2h depende deles
SLOUCH, HEAD_Z = 0.07, 0.12     # morto-vivo curvado: peito, ombros e cabeça à frente da cintura, corcova atrás
# pose do papel (idle_fwd / walk_fwd): lâmina de duas mãos nivelada FORA do lado esquerdo do casaco (sem atravessar a
# cintura nem sobrar cabo atrás das costas), duas mãos firmes na empunhadura
BUTT, TIP = (0.48, 1.52, -0.24), (0.28, 1.50, 2.04)
ELBOW = {"L": (0.70, 1.62, -0.10), "R": (-0.54, 1.58, 0.38)}
SKIRT_MID = 0.95
HAFT = tuple(TIP[i] - BUTT[i] for i in range(3))


def hem(p):
    """The coat skirt follows the thigh of its side below the middle."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def on_haft(t):
    return tuple(BUTT[i] + (TIP[i] - BUTT[i]) * t for i in range(3))


HAND_L, HAND_R = on_haft(0.18), on_haft(0.42)


def head():
    z = HEAD_Z
    # caveira: mandíbula estreita, maçãs largas, crânio; nunca cilindro
    H.chain("head", "bone", [(0, 2.14, 0.06 + z), (0, 2.28, 0.04 + z), (0, 2.44, 0.03 + z), (0, 2.58, 0.02 + z)],
            [(0.13, 0.14), (0.2, 0.2), (0.25, 0.26), (0.24, 0.25)], sides=8)
    H.frustum("head", "bone_dk", (0, 2.08, 0.12 + z), (0, 2.24, 0.1 + z), (0.11, 0.11), (0.16, 0.15), sides=6)       # mandíbula
    for s in (-1, 1):
        H.box("head", "black", (s * 0.1, 2.44, 0.26 + z), (0.14, 0.13, 0.06))
        H.box("head", "eye", (s * 0.1, 2.44, 0.29 + z), (0.09, 0.08, 0.03))
    H.frustum("head", "black", (0, 2.28, 0.25 + z), (0, 2.37, 0.27 + z), (0.05, 0.03), (0.015, 0.02), sides=4)       # nariz em cunha
    H.frustum("spine", "collar", (0, 1.98, SLOUCH), (0, 2.24, SLOUCH + 0.02), (0.38, 0.32), (0.27, 0.25), sides=8)   # gorjal de aço
    H.frustum("head", "cap_band", (0, 2.52, z), (0, 2.64, z), (0.3, 0.29), (0.31, 0.3), sides=8)       # faixa verde: acento no alto
    H.frustum("head", "cap", (0, 2.64, z), (0, 2.72, z), (0.31, 0.3), (0.37, 0.36), sides=8)    # copa que abre para cima
    H.frustum("head", "cap_lt", (0, 2.72, z), (0, 2.76, z), (0.37, 0.36), (0.27, 0.25), sides=8)       # tampo claro, caído para trás
    H.frustum("head", "visor", (0, 2.58, 0.24 + z), (0, 2.54, 0.5 + z), (0.2, 0.05), (0.15, 0.03), sides=4)
    H.frustum("head", "collar", (0, 2.6, 0.3 + z), (0, 2.7, 0.33 + z), (0.05, 0.02), (0.05, 0.02), sides=4)          # insígnia


def torso():
    s = SLOUCH
    H.chain("spine", "coat", [(0, WAIST - 0.04, 0), (0, 1.78, s * 0.5), (0, 2.06, s)], [(0.38, 0.3), (0.46, 0.34), (0.54, 0.36)], sides=8)   # cintura cintada
    H.frustum("spine", "coat_lt", (0, 2.06, s), (0, 2.24, s + 0.02), (0.54, 0.36), (0.3, 0.26), sides=8)     # ombros um tom acima
    H.frustum("spine", "coat_lt", (0, 1.86, -0.26), (0, 2.2, -0.14), (0.3, 0.1), (0.36, 0.16), sides=6)      # corcova
    H.frustum("spine", "coat_lt", (0.08, WAIST + 0.06, 0.3 + s * 0.3), (0.2, 2.02, 0.34 + s), (0.03, 0.02), (0.12, 0.03), sides=4)     # lapela
    for i in range(3):                                                                                     # botões
        H.box("spine", "collar", (-0.06, WAIST + 0.12 + i * 0.2, 0.31 + s * (0.2 + i * 0.3)), (0.07, 0.07, 0.04))
    for x in (-1, 1):
        H.frustum("spine", "coat_lt", (x * 0.28, 2.2, s), (x * 0.7, 1.92, s), (0.12, 0.25), (0.08, 0.2), sides=6)     # ombro caído em cunha
        H.frustum("spine", "collar", (x * 0.4, 2.14, s), (x * 0.62, 2.0, s), (0.05, 0.14), (0.05, 0.13), sides=4)     # platina
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.05, 0), (0.41, 0.32), (0.39, 0.31), sides=8)
    H.frustum("pelvis", "collar", (0, WAIST - 0.09, 0.31), (0, WAIST + 0.04, 0.31), (0.08, 0.03), (0.08, 0.03), sides=4)        # fivela
    P.pouch("pelvis", "belt", "coat_lt", (-0.3, WAIST - 0.16, 0.22), 0.1)
    skirt = H.frustum("pelvis", "coat_dk", (0, 0.5, 0), (0, WAIST - 0.06, 0), (0.64, 0.47), (0.4, 0.31), sides=8)
    H.soft(skirt, hem)
    for x in (-0.36, 0.36):                                                                                # dobras da saia
        H.soft(H.frustum("pelvis", "coat", (x * 0.6, WAIST - 0.14, 0.27), (x, 0.56, 0.4), (0.04, 0.02), (0.08, 0.03), sides=4), hem)
        H.soft(H.frustum("pelvis", "coat", (x * 0.6, WAIST - 0.14, -0.27), (x, 0.56, -0.4), (0.04, 0.02), (0.08, 0.03), sides=4), hem)
    H.soft(H.frustum("pelvis", "black", (0, 0.52, 0.42), (0, WAIST - 0.2, 0.3), (0.05, 0.02), (0.03, 0.02), sides=4), hem)    # abertura do casaco


def leg(s, side):
    H.frustum(f"thigh.{side}", "bone", (s * KNEE_X, KNEE - 0.04, 0), (s * LEG_X, HIP, 0), (0.11, 0.11), (0.1, 0.1), sides=6)
    P.cap(f"shin.{side}", "bone_dk", (s * KNEE_X, KNEE, 0.0), 0.15)                                         # rótula
    H.chain(f"shin.{side}", "bone", [(s * KNEE_X, KNEE - 0.02, 0), (s * (KNEE_X + 0.03), 0.34, 0), (s * FOOT_X, ANKLE, 0)],
            [(0.12, 0.12), (0.075, 0.075), (0.1, 0.1)])                                                    # tíbia fina
    H.frustum(f"foot.{side}", "bone_dk", (s * FOOT_X, 0.03, -0.08), (s * FOOT_X, 0.2, -0.08), (0.14, 0.15), (0.11, 0.11), sides=6)   # calcanhar
    H.chain(f"foot.{side}", "bone", [(s * FOOT_X, 0.12, 0.0), (s * FOOT_X, 0.1, 0.3), (s * FOOT_X, 0.075, 0.5)],
            [(0.13, 0.09), (0.2, 0.07), (0.16, 0.04)], sides=6)                                            # pé ossudo em cunha
    for t in (-0.11, 0.0, 0.11):                                                                           # dedos
        H.frustum(f"foot.{side}", "bone_dk", (s * FOOT_X + t, 0.075, 0.44), (s * FOOT_X + t * 1.3, 0.055, 0.6), (0.045, 0.04), (0.02, 0.02), sides=4)


def arm(s, side, hand):
    """Manga do casaco até o meio do antebraço; dali sai o osso fino até o punho fechado no cabo."""
    elbow = ELBOW[side]
    P.limb(f"arm.{side}", "coat_lt", (s * SH_X, SH_Y - 0.02, SLOUCH), elbow, (0.14, 0.16), (0.115, 0.125))
    P.cap(f"forearm.{side}", "coat", elbow, 0.12, front=(0, 0, -1))
    cuff = tuple(elbow[i] + (hand[i] - elbow[i]) * 0.5 for i in range(3))
    H.frustum(f"forearm.{side}", "coat_dk", elbow, cuff, (0.115, 0.125), (0.14, 0.15), sides=6)             # punho da manga aberto
    start = tuple(elbow[i] + (hand[i] - elbow[i]) * 0.4 for i in range(3))
    H.frustum(f"forearm.{side}", "bone", start, hand, (0.07, 0.07), (0.06, 0.06), sides=6)                  # rádio fino
    P.fist(f"forearm.{side}", "bone", hand, HAFT, 0.15, knuckles=(0, -0.3, 1) if side == "R" else (0, 1, 0.3))


def axe():
    """Lâmina longa de duas mãos (montante/gládio de haste): empunhadura escura curta com pomo e guarda larga de aço,
    lâmina longa, afilada e clara com fio central (lê como espada/gládio, nunca como pá)."""
    f = "forearm.L"
    H.frustum(f, "haft", BUTT, on_haft(0.48), (0.075, 0.075), (0.08, 0.08), sides=6)
    H.frustum(f, "collar", on_haft(-0.04), on_haft(0.05), (0.12, 0.12), (0.10, 0.10), sides=6)     # pomo metálico
    g = on_haft(0.48)
    H.box(f, "collar", g, (0.14, 0.44, 0.10))                                                     # guarda cruzada
    b0, b1, b2, b3 = on_haft(0.50), on_haft(0.68), on_haft(0.90), on_haft(1.04)
    H.panel(f, "blade", [(b0[0], b0[1] - 0.15, b0[2]), (b1[0], b1[1] - 0.18, b1[2]),
                         (b2[0], b2[1] - 0.12, b2[2]), (b3[0], b3[1], b3[2]),
                         (b2[0], b2[1] + 0.12, b2[2]), (b1[0], b1[1] + 0.18, b1[2]),
                         (b0[0], b0[1] + 0.15, b0[2])], thickness=0.09)
    H.panel(f, "blade_lt", [(b0[0], b0[1] - 0.07, b0[2] + 0.04), (b2[0], b2[1] - 0.06, b2[2]),
                            (b3[0], b3[1], b3[2] - 0.04), (b2[0], b2[1] + 0.06, b2[2]),
                            (b0[0], b0[1] + 0.07, b0[2] + 0.04)], thickness=0.13)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", HAND_L)
    arm(-1, "R", HAND_R)
    axe()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], {"L": HAND_L, "R": HAND_R}[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


def _sweep_2h(f, first, last, hit):
    """Corte horizontal largo de duas maos: arma a lamina aberta a esquerda e varre num arco horizontal externo bem a
    frente do peito (largo e legivel tanto na camera de partida quanto no perfil, zero corte no casaco)."""
    hit = hit or first + 9
    t = f - hit
    tracks = {
        "spine": [(-9, (0, 0, 0)), (-5, (6, 28, 0)), (-3, (6, 30, 0)), (0, (12, -28, 0)), (4, (10, -24, 0)), (11, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-5, (-4, -18, 0)), (0, (-8, 20, 0)), (4, (-6, 16, 0)), (11, (0, 0, 0))],
        "arm.L": [(-9, (0, 0, 0)), (-5, (-26, 34, 22)), (-3, (-28, 36, 24)), (0, (-34, 10, 12)), (4, (-30, 12, 12)), (11, (0, 0, 0))],
        "forearm.L": [(-9, (0, 0, 0)), (-5, (0, 22, 6)), (-3, (0, 24, 6)), (0, (-4, -10, 0)), (4, (-4, -8, 0)), (11, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-5, (-30, 24, -14)), (-3, (-32, 26, -14)), (0, (-32, -18, -10)), (4, (-28, -14, -10)), (11, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-5, (-12, 18, 0)), (-3, (-14, 20, 0)), (0, (-10, -12, 0)), (4, (-8, -10, 0)), (11, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _idle_breath(f, first, last, _hit):
    """Respiracao e peso suaves no repouso: mantem a lamina nivelada e as duas maos firmes na empunhadura."""
    import math

    a = 2.0 * math.pi * (f - first) / max(last - first, 1)
    s, c = math.sin(a), 0.5 * (1.0 - math.cos(a))
    return {
        "spine": (3.2 * c, 3.0 * s, 1.5 * s),
        "head": (-2.4 * c, -2.5 * s, -1.0 * s),
        "arm.L": (-2.5 * c, 2.0 * s, 1.5 * c),
        "forearm.L": (0.8 * c, 0.0, 0.0),
    }, {}


def _spin_2h(f, first, last, _hit):
    """Giro horizontal de 360 graus (attack3): mantem a lamina nivelada na altura do peito/cintura e estendida para
    fora do corpo durante toda a volta continua da raiz (zero lamina erguida para o alto, zero mao solta)."""
    t = (f - first) / max(last - first, 1)
    yaw = K.ease([(0.0, (0.0,)), (0.14, (20.0,)), (0.86, (-368.0,)), (1.0, (-360.0,))], t)[0]
    w = K.ease([(0.0, (0.0,)), (0.16, (1.0,)), (0.82, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "root": (0.0, yaw, 0.0, 0.0, 0.0, 0.12 * w),
        "pelvis": (0.0, 0.0, 0.0),
        "spine": sc(6.0, -14.0, 0.0),
        "head": sc(-4.0, 10.0, 0.0),
        "arm.L": sc(-6.0, 22.0, 12.0),
        "forearm.L": sc(0.0, 8.0, 0.0),
    }, {}


def _lock_right_hand(arm, act_name):
    """Resolve IK analitico de 2 ossos para arm.R/forearm.R em cada quadro de `act_name`, travando a mao direita
    exatamente sobre HAND_R no cabo da espada (distancia 0.00 m em toda a animacao)."""
    import math
    import bpy
    from mathutils import Matrix

    act = bpy.data.actions.get(act_name)
    if act is None:
        return
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
        for fc in [c for c in cb.fcurves if c.data_path.startswith("pose.bones")
                   and c.data_path.split('"')[1] in ("arm.R", "forearm.R")]:
            cb.fcurves.remove(fc)
    first, last = (int(round(v)) for v in act.frame_range)
    tgt_local = rest["forearm.L"].inverted() @ K.to_blender(HAND_R)
    sh_r = rest["arm.R"].translation
    el_r = rest["forearm.R"].translation
    wr_r = K.to_blender(HAND_R)
    l1 = (el_r - sh_r).length
    l2 = (wr_r - el_r).length
    pole_local = rest["spine"].inverted() @ (el_r - 0.5 * (sh_r + wr_r))
    d_arm0 = (el_r - sh_r).normalized()
    d_fore0 = (wr_r - el_r).normalized()
    arm.animation_data.action = act
    frames = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        pb_arm = arm.pose.bones["arm.R"]
        pb_fore = arm.pose.bones["forearm.R"]
        pb_arm.matrix_basis = Matrix.Identity(4)
        pb_fore.matrix_basis = Matrix.Identity(4)
        bpy.context.view_layer.update()
        sh = pb_arm.head.copy()
        tgt = arm.pose.bones["forearm.L"].matrix @ tgt_local
        vec = tgt - sh
        dist = max(1e-4, min(vec.length, l1 + l2 - 1e-4))
        u = vec.normalized()
        pole = (arm.pose.bones["spine"].matrix.to_3x3() @ pole_local)
        perp = pole - u * pole.dot(u)
        if perp.length < 1e-5:
            perp = u.orthogonal()
        perp.normalize()
        cos_a = max(-1.0, min(1.0, (l1 * l1 + dist * dist - l2 * l2) / (2.0 * l1 * dist)))
        sin_a = math.sqrt(max(0.0, 1.0 - cos_a * cos_a))
        elbow = sh + u * (l1 * cos_a) + perp * (l1 * sin_a)
        d1 = (elbow - sh).normalized()
        d2 = (tgt - elbow).normalized()
        q1 = d_arm0.rotation_difference(d1) @ rest["arm.R"].to_quaternion()
        m1 = q1.to_matrix().to_4x4()
        m1.translation = sh
        b1 = K.local(arm, rest, "arm.R", m1)
        pb_arm.matrix_basis = b1
        bpy.context.view_layer.update()
        q2 = d_fore0.rotation_difference(d2) @ rest["forearm.R"].to_quaternion()
        m2 = q2.to_matrix().to_4x4()
        m2.translation = elbow
        b2 = K.local(arm, rest, "forearm.R", m2)
        frames[f] = {"arm.R": b1, "forearm.R": b2}
    K.key(arm, act, frames)
    for name in ("arm.R", "forearm.R"):
        arm.pose.bones[name].matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def animate(arm):
    K.overlay(arm, {
        "idle": (_idle_breath, ("spine", "head", "arm.L", "forearm.L")),
        "attack2": (_sweep_2h, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R")),
        "attack3": (_spin_2h, ("root", "pelvis", "spine", "head", "arm.L", "forearm.L")),
    })
    _lock_right_hand(arm, "idle")
    _lock_right_hand(arm, "attack3")


_GRIP = tuple(TIP[i] - HAND_L[i] for i in range(3))     # a linha do cabo até a ponta
H.build("n00C", "biped", PALETTE, make, joints(), hand=f"L:{_GRIP[0]:.2f},{_GRIP[2]:.2f},{_GRIP[1]:.2f}",
        own_arm=True, faced=True, dropped=(0.25, -0.15, -0.95), keyed=animate)
