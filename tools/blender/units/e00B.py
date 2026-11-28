"""Avenging Spirit (e00B): medido em artifacts/model-sheets/refs/e00B/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/e00B.py -- <out.glb>

Escala da prancha: 0.00212 m por pixel (elmo a 2.42 m, botas no chao a 0); frente = direita no perfil.
Duas laminas em crescente, uma por mao: a da esquerda (x +) curva pra frente, a da direita (x -) pra tras.
As pernas sao pecas do corpo (wraith nao tem pernas); chamas roxas nas costas.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bpy  # noqa: E402
from mathutils import Quaternion  # noqa: E402

import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # cores lidas da prancha
    # cor de topo: corpo espectral ciano-palido (com croma: nao e o branco/prata das irmas), elmo o mais claro
    "armor": 0x3FA8B0, "skin": 0x62D2C8, "trim": 0xD6FFF4, "hair": 0x2C6F78, "eye": 0xFFFFFF,
    # lâminas em aço lilás (a prata da prancha puxada para o violeta das chamas): em menta clara como o corpo, corpo e
    # lâminas viravam um borrão só na câmera de partida
    "gold": 0xB58A3C, "helm": 0xD4FFF2, "blade": 0xA898D8, "cloth": 0x5FC4C4, "paul": 0x58BCC0,
    "cuff": 0x358C9C, "flame": 0xB45CF2, "gem": 0xB45CF2, "boot": 0x49A8B4, "wisp": 0x2F7F92,
}


def flames():
    """Chamas roxas atras dos ombros e dos bracos: tres linguas finas e curvas de cada lado."""
    for s, x, y0, h in ((1, 0.4, 1.6, 0.7), (-1, 0.4, 1.6, 0.7), (1, 0.55, 1.0, 0.4), (-1, 0.55, 1.0, 0.4)):
        pts = [(s * x, y0, -0.12), (s * (x + 0.05), y0 + h * 0.5, -0.14), (s * (x - 0.02), y0 + h, -0.12)]
        H.chain("spine", "flame", pts, [(0.11, 0.09), (0.09, 0.08), (0.01, 0.01)], sides=4)       # acento violeta, grosso


def legs():
    """Sem base: as coxas desfazem em pontas espectrais (tres linguas que afinam ate o chao, a do meio para tras)."""
    for s in (-1, 1):
        H.frustum("base", "skin", (s * 0.12, 1.26, 0.0), (s * 0.13, 0.98, 0.02), (0.17, 0.17), (0.16, 0.16), sides=6)
        H.chain("base", "boot", [(s * 0.13, 1.0, 0.02), (s * 0.16, 0.62, 0.0), (s * 0.12, 0.3, -0.08)],
                [(0.16, 0.16), (0.11, 0.12), (0.05, 0.06)], sides=6)
        H.frustum("base", "wisp", (s * 0.12, 0.32, -0.08), (s * 0.06, 0.0, -0.2), (0.05, 0.06), (0.008, 0.008), sides=6)
    # rastro espectral para tras em osso proprio (tail): deita no chao na morte em vez de apontar para o ceu
    H.chain("tail", "wisp", [(0, 1.05, -0.1), (0, 0.7, -0.5), (0, 0.5, -0.95), (0, 0.42, -1.35)],
            [(0.2, 0.14), (0.17, 0.12), (0.11, 0.09), (0.01, 0.01)], sides=6)


def hips():
    H.frustum("base", "cloth", (0, 1.34, 0.0), (0, 1.24, 0.0), (0.2, 0.14), (0.24, 0.16), sides=6)
    H.frustum("base", "cloth", (0, 1.28, 0.14), (0, 0.9, 0.17), (0.16, 0.03), (0.03, 0.03), sides=4)


def torso():
    """Cintura fina, peito em V com bustiê, cinto com losango dourado."""
    H.frustum("spine", "armor", (0, 1.22, 0.0), (0, 1.5, 0.0), (0.21, 0.17), (0.17, 0.15), sides=6)
    H.frustum("spine", "armor", (0, 1.46, 0.0), (0, 1.74, 0.0), (0.17, 0.15), (0.28, 0.2), sides=8)
    H.frustum("spine", "armor", (0, 1.7, 0.0), (0, 1.92, 0.0), (0.28, 0.2), (0.22, 0.16), sides=8)
    H.frustum("spine", "trim", (0, 1.42, 0.0), (0, 1.5, 0.0), (0.2, 0.17), (0.19, 0.17), sides=6)
    H.frustum("spine", "gold", (0, 1.4, 0.15), (0, 1.47, 0.15), (0.2, 0.05), (0.2, 0.05), sides=4)
    H.frustum("spine", "trim", (0, 1.6, 0.1), (0, 1.78, 0.13), (0.1, 0.03), (0.15, 0.03), sides=4)


def hair():
    """Cabelo verde comprido, desce pelas costas ate a coxa."""
    H.frustum("spine", "hair", (0, 2.05, -0.12), (0, 1.5, -0.17), (0.2, 0.06), (0.24, 0.07), sides=6)
    H.frustum("spine", "hair", (0, 1.55, -0.17), (0, 1.05, -0.16), (0.24, 0.07), (0.22, 0.06), sides=6)
    H.frustum("spine", "hair", (0, 1.1, -0.16), (0, 0.9, -0.62), (0.18, 0.07), (0.04, 0.03), sides=6)


def head():
    H.frustum("head", "skin", (0, 1.88, 0.0), (0, 2.02, 0.0), (0.07, 0.07), (0.1, 0.1), sides=6)
    H.chain("head", "helm", [(0, 2.0, 0.0), (0, 2.14, 0.0), (0, 2.28, 0.0), (0, 2.42, -0.02)],
            [(0.11, 0.13), (0.165, 0.18), (0.16, 0.18), (0.07, 0.1)], sides=8)                               # elmo em gota, nunca cilindro
    H.frustum("head", "trim", (0, 2.28, -0.06), (0, 2.42, -0.17), (0.03, 0.1), (0.01, 0.02), sides=4)        # crista baixa do elmo
    H.frustum("head", "skin", (0, 2.02, 0.12), (0, 2.22, 0.12), (0.09, 0.05), (0.1, 0.05), sides=6)
    H.frustum("head", "trim", (0, 2.2, 0.15), (0, 2.34, 0.15), (0.1, 0.03), (0.08, 0.03), sides=4)
    H.frustum("head", "gem", (0, 2.27, 0.17), (0, 2.34, 0.17), (0.02, 0.02), (0.035, 0.02), sides=4)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.06, 2.15, 0.16), (s * 0.06, 2.18, 0.16), (0.04, 0.02), (0.04, 0.02), sides=4)
        H.frustum("head", "skin", (s * 0.12, 2.15, 0.0), (s * 0.3, 2.22, -0.02), (0.03, 0.05), (0.005, 0.01), sides=4)


def pauldron(s, arm):
    H.frustum(arm, "paul", (s * 0.18, 1.8, 0.0), (s * 0.27, 2.0, 0.0), (0.2, 0.18), (0.14, 0.14), sides=6)
    H.frustum(arm, "trim", (s * 0.2, 1.8, 0.0), (s * 0.26, 1.84, 0.0), (0.22, 0.2), (0.22, 0.2), sides=6)
    H.frustum(arm, "trim", (s * 0.28, 1.96, 0.0), (s * 0.52, 2.1, 0.0), (0.07, 0.06), (0.005, 0.005), sides=6)


def arms():
    """Bracos abertos ao lado dos quadris, bracadeira escura, punho fechado no cabo da lamina."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        pauldron(s, arm)
        P.limb(arm, "skin", (s * 0.24, 1.84, 0.0), (s * 0.42, 1.42, 0.02), (0.11, 0.115), (0.085, 0.09), swell=1.2)
        P.cap(fore, "cuff", (s * 0.42, 1.43, 0.02), 0.09, front=(0, 0, -1))
        P.limb(fore, "cuff", (s * 0.42, 1.42, 0.02), (s * 0.50, 1.18, 0.12), (0.09, 0.095), (0.075, 0.08), swell=1.3, at=0.35)
        H.frustum(fore, "trim", (s * 0.47, 1.28, 0.08), (s * 0.50, 1.20, 0.12), (0.095, 0.1), (0.085, 0.09), sides=6)
        P.fist(fore, "skin", (s * 0.52, 1.14, 0.14), (0, 1, 0.12), 0.085, knuckles=(0, 0, 1))


LIFT = 0.06     # laminas na altura dos quadris, separadas do tronco (uma por mao, fora do peito)


def crescent(bone, s, x, scale=1.0):
    """Lamina em crescente no plano y-z ao lado do quadril: sai da mao, desce e curva para a frente."""
    cz, cy, az, by = 0.50 * scale, 1.12 + LIFT, 0.36 * scale, 0.40 * scale
    angles = [math.pi + i * math.pi / 7 for i in range(8)]
    pts = [(x, cy + by * math.sin(t), s * (cz + az * math.cos(t))) for t in angles]
    pts[0], pts[-1] = (x, 1.14, s * 0.14), (x, 1.24 + LIFT, s * 0.88 * scale)
    widths = [0.03, 0.085, 0.12, 0.14, 0.14, 0.12, 0.075, 0.02]
    H.chain(bone, "blade", pts, [(0.085, w) for w in widths], sides=4)
    H.frustum(bone, "armor", (x, 1.22, s * 0.14), (x, 1.06, s * 0.14), (0.04, 0.04), (0.04, 0.04), sides=6)


def make():
    flames()
    legs()
    hips()
    torso()
    hair()
    head()
    arms()
    crescent("forearm.L", 1, 0.54, 1.05)
    crescent("forearm.R", 1, -0.54, 1.05)       # as duas separadas nos quadris, curvando para a frente


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * 0.24, 1.84, 0.0), (s * 0.42, 1.42, 0.02))
        out[f"forearm.{side}"] = ((s * 0.42, 1.42, 0.02), (s * 0.52, 1.14, 0.14))
    return out


EXTRAS = [("tail", "base", (0, 1.05, -0.1), (0, 0.42, -1.35))]

# morte (keyed_topple): cada antebraco gira ROLL graus PARA FORA (s * +90) para as duas laminas deitarem abertas
# sem se cruzar a frente da cabeca, e o rastro espectral (tail) dobra para tras rente ao chao em vez de apontar pro ceu.
ROLL, ROLLED = 90.0, (3.0, 5.0)


_W_BONES = ("base", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", "tail")


def hover_walk(f, first, last, hit):
    """Voo predatorio legivel da camera de partida: inclinacao a frente, flutuacao vertical, zig-zag lateral,
    laminas abertas nos flancos balancando alternadas e rastro espectral ondulando atras."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, s2 = math.sin(a), math.sin(2 * a)
    bob = 0.20 * (1 - math.cos(2 * a)) / 2
    return {
        "base": (18 + 5 * s2, 14 * s, 12 * s, 0.16 * s, bob, 0.10 * s2),
        "spine": (4 * math.sin(2 * a - 0.5), -12 * math.sin(a - 0.4), -10 * math.sin(a - 0.5)),
        "head": (-14 - 4 * math.sin(2 * a - 0.5), 4 * s, -2 * s),
        "arm.L": (-4 + 16 * s, -8 + 8 * s, 18 + 8 * s),
        "arm.R": (-4 - 16 * s, 8 + 8 * s, -18 + 8 * s),
        "forearm.L": (-8 + 14 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
        "forearm.R": (-8 - 14 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
        "tail": (12 * math.sin(2 * a - 0.6), 28 * math.sin(a - 0.7), 10 * math.sin(a - 0.7)),
    }, {}


def _dual_chop_pose(f, first, last, _hit):
    """Golpe duplo descendente (attack2, 1..24, contact=9): ergue as duas crescentes acima e a frente dos ombros
    (nunca atras do corpo), desce num talho estendido bem a frente do tronco e da cauda (f3-4) e recolhe suave."""
    tracks = {
        "root": [(1, (0, 0, 0, 0, 0, 0)), (24, (0, 0, 0, 0, 0, 0))],
        "base": [(1, (0, 0, 0, 0, 0, 0)), (4, (-3, 0, 0, 0, 0.05, -0.02)), (7, (-4, 0, 0, 0, 0.09, -0.03)),
                 (8, (-4, 0, 0, 0, 0.09, -0.03)), (9, (20, 0, 0, 0, 0.01, 0.34)), (11, (22, 0, 0, 0, -0.01, 0.36)),
                 (14, (24, 0, 0, 0, -0.04, 0.36)), (17, (12, 0, 0, 0, -0.01, 0.18)), (21, (4, 0, 0, 0, 0.0, 0.05)),
                 (24, (0, 0, 0, 0, 0, 0))],
        "spine": [(1, (0, 0, 0)), (4, (-3, 0, 0)), (7, (-4, 0, 0)), (8, (-4, 0, 0)),
                  (9, (14, 0, 0)), (11, (16, 0, 0)), (14, (18, 0, 0)),
                  (17, (8, 0, 0)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "head": [(1, (0, 0, 0)), (4, (4, 0, 0)), (7, (6, 0, 0)), (8, (6, 0, 0)),
                 (9, (-24, 0, 0)), (11, (-26, 0, 0)), (14, (-28, 0, 0)),
                 (17, (-12, 0, 0)), (21, (-4, 0, 0)), (24, (0, 0, 0))],
        "arm.L": [(1, (0, 0, 0)), (4, (-54, -8, 16)), (7, (-94, -10, 22)), (8, (-98, -10, 22)),
                  (9, (-86, -14, 8)), (11, (-82, -14, 8)), (14, (-72, -14, 10)),
                  (17, (-42, -8, 12)), (21, (-14, -3, 5)), (24, (0, 0, 0))],
        "arm.R": [(1, (0, 0, 0)), (4, (-54, 8, -16)), (7, (-94, 10, -22)), (8, (-98, 10, -22)),
                  (9, (-86, 14, -8)), (11, (-82, 14, -8)), (14, (-72, 14, -10)),
                  (17, (-42, 8, -12)), (21, (-14, 3, -5)), (24, (0, 0, 0))],
        "forearm.L": [(1, (0, 0, 0)), (4, (-10, -2, 4)), (7, (-14, -4, 4)), (8, (-16, -4, 4)),
                      (9, (18, -6, 0)), (11, (20, -6, 0)), (14, (24, -6, 2)),
                      (17, (10, -2, 2)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "forearm.R": [(1, (0, 0, 0)), (4, (-10, 2, -4)), (7, (-14, 4, -4)), (8, (-16, 4, -4)),
                      (9, (18, 6, 0)), (11, (20, 6, 0)), (14, (24, 6, -2)),
                      (17, (10, 2, -2)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "tail": [(1, (0, 0, 0)), (4, (6, 0, 0)), (7, (8, 0, 0)), (8, (8, 0, 0)),
                 (9, (-18, 0, 0)), (11, (-20, 0, 0)), (14, (-22, 0, 0)),
                 (17, (-10, 0, 0)), (21, (-3, 0, 0)), (24, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}, {}


def _dual_stab_pose(f, first, last, hit):
    """Estocada dupla simetrica (attack3, 1..21, contact=9): tronco alinhado reto a frente (zero torcao),
    prepara as duas crescentes paralelas a frente dos ombros (f1-2), crava ambas retas a frente no alvo (f3-4)
    e recolhe de forma continua e fluida ate o ultimo quadro (zero congelamento)."""
    tracks = {
        "root": [(1, (0, 0, 0, 0, 0, 0)), (21, (0, 0, 0, 0, 0, 0))],
        "base": [(1, (0, 0, 0, 0, 0, 0)), (4, (-8, 0, 0, 0, 0.03, -0.14)), (6, (-10, 0, 0, 0, 0.04, -0.16)),
                 (9, (18, 0, 0, 0, 0.04, 0.36)), (12, (16, 0, 0, 0, 0.04, 0.32)),
                 (16, (6, 0, 0, 0, 0.02, 0.12)), (19, (2, 0, 0, 0, 0.01, 0.03)), (21, (0, 0, 0, 0, 0, 0))],
        "spine": [(1, (0, 0, 0)), (5, (-6, 0, 0)), (9, (12, 0, 0)), (12, (10, 0, 0)),
                  (16, (4, 0, 0)), (21, (0, 0, 0))],
        "head": [(1, (0, 0, 0)), (5, (8, 0, 0)), (9, (-20, 0, 0)), (12, (-18, 0, 0)),
                 (16, (-6, 0, 0)), (21, (0, 0, 0))],
        "arm.L": [(1, (0, 0, 0)), (4, (-26, -6, 22)), (6, (-32, -8, 20)),
                  (9, (-86, -12, 4)), (12, (-82, -12, 4)),
                  (16, (-38, -6, 8)), (19, (-12, -2, 4)), (21, (0, 0, 0))],
        "arm.R": [(1, (0, 0, 0)), (4, (-26, 6, -22)), (6, (-32, 8, -20)),
                  (9, (-86, 12, -4)), (12, (-82, 12, -4)),
                  (16, (-38, 6, -8)), (19, (-12, 2, -4)), (21, (0, 0, 0))],
        "forearm.L": [(1, (0, 0, 0)), (4, (-16, 4, 0)), (6, (-20, 2, 0)),
                      (9, (-12, -4, 0)), (12, (-10, -4, 0)),
                      (16, (-8, 0, 0)), (21, (0, 0, 0))],
        "forearm.R": [(1, (0, 0, 0)), (4, (-16, -4, 0)), (6, (-20, -2, 0)),
                      (9, (-12, 4, 0)), (12, (-10, 4, 0)),
                      (16, (-8, 0, 0)), (21, (0, 0, 0))],
        "tail": [(1, (0, 0, 0)), (5, (12, 0, 0)), (9, (-18, 0, 0)), (12, (-16, 0, 0)),
                 (16, (-6, 0, 0)), (21, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}


def _build_attack3(arm):
    """Substitui attack3 (dual_stab, originalmente 1..37 congelado na metade final) por uma estocada dupla
    simetrica e continua em 1..21 mantendo contact=9."""
    from mathutils import Matrix

    act = bpy.data.actions.get("attack3")
    if act is None:
        return
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
        for fc in list(cb.fcurves):
            cb.fcurves.remove(fc)
    bones = ("root",) + _W_BONES
    frames = {f: {b: K.basis(rest[b], pose.get(b, ())) for b in bones}
              for f, pose in ((f, _dual_stab_pose(f, 1, 21, 9)) for f in range(1, 22))}
    K.key(arm, act, frames, contact=9)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def _spectral_cast(f, first, last, _hit):
    """Feitico espectral aberto: flutua para cima e abre os dois bracos e laminas em crescente largos para cima-fora,
    emoldurando o elmo sem nunca cruzar as laminas sobre o peito ou a cabeca."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "base": (-10.0 * w, 0.0, 0.0, 0.0, 0.24 * w, -0.06 * w),
        "spine": sc(-14.0, 0.0, 0.0),
        "head": sc(-10.0, 0.0, 0.0),
        "arm.L": sc(-112.0, -26.0, 56.0),
        "arm.R": sc(-112.0, 26.0, -56.0),
        "forearm.L": sc(-18.0, -22.0, 16.0),
        "forearm.R": sc(-18.0, 22.0, -16.0),
        "tail": sc(-18.0, 0.0, 0.0),
    }, {}


def _best_blade_roll(arm, meshes):
    """Encontra o giro simetrico (graus) nos antebracos que deita as duas crescentes horizontais na altura do tronco
    (sem pontas pendendo abaixo do corpo que fariam _grounded flutuar a espirito no ar)."""
    graph_fn = bpy.context.evaluated_depsgraph_get
    fore_groups = ("forearm.L", "forearm.R")
    body_groups = ("base", "spine", "head", "tail")
    q_l0 = arm.pose.bones["forearm.L"].rotation_quaternion.copy()
    q_r0 = arm.pose.bones["forearm.R"].rotation_quaternion.copy()
    best = (float("inf"), 0.0)
    for deg in range(-180, 180, 10):
        arm.pose.bones["forearm.L"].rotation_quaternion = q_l0 @ Quaternion((0, 1, 0), math.radians(deg))
        arm.pose.bones["forearm.R"].rotation_quaternion = q_r0 @ Quaternion((0, 1, 0), math.radians(-deg))
        bpy.context.view_layer.update()
        f_lo, f_hi, b_lo = float("inf"), float("-inf"), float("inf")
        graph = graph_fn()
        for o in meshes:
            fg = {o.vertex_groups[n].index for n in fore_groups if n in o.vertex_groups}
            bg = {o.vertex_groups[n].index for n in body_groups if n in o.vertex_groups}
            ev = o.evaluated_get(graph)
            mesh = ev.to_mesh()
            for v in mesh.vertices:
                z = (ev.matrix_world @ v.co).z
                top_g = max(v.groups, key=lambda g: g.weight).group
                if top_g in fg:
                    f_lo, f_hi = min(f_lo, z), max(f_hi, z)
                elif top_g in bg:
                    b_lo = min(b_lo, z)
            ev.to_mesh_clear()
        under = max(0.0, b_lo - f_lo)
        cost = under * 12.0 + (f_hi - f_lo)
        if cost < best[0]:
            best = (cost, float(deg))
    arm.pose.bones["forearm.L"].rotation_quaternion = q_l0
    arm.pose.bones["forearm.R"].rotation_quaternion = q_r0
    return best[1]


def blades_flat(arm):
    K.overlay(arm, {
        "walk": (hover_walk, _W_BONES),
        "attack2": (_dual_chop_pose, ("root",) + _W_BONES),
        "spell": (_spectral_cast, _W_BONES),
    })
    _build_attack3(arm)
    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["wraith"][H.BU.ANIM["death"][len("keyed_"):]]
    H._aimed_death(arm, act, {"keys": motion["keys"], "aims": {d: {"tail": (0.0, 1.0, -0.05)} for d in (5, 6, 7, 10)}})
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    bpy.context.scene.frame_set(last)
    roll = _best_blade_roll(arm, meshes)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        t = min(max((1 + (f - first) * 9 / max(last - first, 1) - ROLLED[0]) / (ROLLED[1] - ROLLED[0]), 0.0), 1.0)
        w = t * t * (3 - 2 * t)
        for side, s in (("L", 1), ("R", -1)):
            pb = arm.pose.bones[f"forearm.{side}"]
            pb.rotation_quaternion = pb.rotation_quaternion @ Quaternion((0, 1, 0), math.radians(s * roll * w))
            pb.keyframe_insert("rotation_quaternion", frame=f)
    arm.animation_data.action = None
    H._grounded(arm, act, motion["floor"], motion.get("grounds", "root"))


H.build("e00B", "wraith", PALETTE, make, joints(), extras=EXTRAS, own_arm=True, faced=True, keyed=blades_flat)
