"""Gêmeo chorão (n02K), padrão de geometria v2: a mesma figura do original (a criança gorda de capuz e máscara
chorosa com o volante de válvula em latão erguido nas duas mãos), mesmo esqueleto, pose, paleta e chaves. Par da
e00E (tools/v2/units/e00E.py): mesma linguagem de construção (capuz em pele única, máscara em casca, mantelete de
bico, juntas sobre os pivôs, sapato em cunha).

    SHEET_ID=e00E-b UNIT_SCRIPT=tools/v2/units/n02K.py OUT_ID=n02K-v2 tools/blender/hand_review.sh n02K biped

Tronco gordo em pele única (barriga à frente), capuz alto recuado atrás da máscara comprida, olhos caídos e lágrimas
em perfil, boca em arco para baixo, moldura ferrugem, volante em toro facetado de três tons com dois raios largos.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # terno PRETO (carvão, nunca 0x000000) com topo de capuz e mantelete mais claro; volante em latão = acento
    "suit": 0x1F1B1D, "suit_dk": 0x151214, "suit_md": 0x2C2629, "suit_lt": 0x3E373C, "suit_hi": 0x5A5056, "mask": 0xEDE3CF, "rim": 0xB06A55, "brow": 0x2A2020, "brass_lt": 0xF6C445, "brass": 0xE6A823,
    "brass_dk": 0xA26E1C, "sole": 0x100E0F,
}
SUIT = ("suit_md", "suit", "suit_dk")
CAPE = ("suit_hi", "suit_lt", "suit_md")
BRASS = ("brass_lt", "brass", "brass_dk")

HIP, KNEE, ANKLE = 0.7, 0.4, 0.1
WAIST, NECK, TOP = 1.1, 1.95, 2.7
SH_X, SH_Y = 0.66, 1.95
# pose do papel (stealth: os dois braços parados): o volante de válvula 1,5x erguido à frente nas duas mãos, inclinado
# como um volante de direção (eixo para cima e para a frente): lê de cima e dos dois perfis
WHEEL_C, WHEEL_R = (0.0, 1.42, 0.95), 0.45
WHEEL_U, WHEEL_V = (1.0, 0.0, 0.0), (0.0, 0.7071, -0.7071)
WHEEL_N = (0.0, 0.7071, 0.7071)
ELBOW = {"L": (0.84, 1.45, 0.28), "R": (-0.84, 1.45, 0.28)}
WRIST = {"L": (0.47, 1.42, 0.93), "R": (-0.47, 1.42, 0.93)}
LEG_TOP, LEG_BOT = 0.26, 0.4          # as pernas abrem para baixo, como na folha

# tronco gordo: barriga à frente na altura do umbigo, ombro recolhido sob o mantelete
TRUNK = S.body([(0.56, 0.3, 0.24, 0.24), (0.7, 0.48, 0.37, 0.36), (0.95, 0.6, 0.47, 0.42), (1.22, 0.66, 0.5, 0.44),
                (1.5, 0.63, 0.44, 0.42), (1.78, 0.52, 0.36, 0.36), (1.95, 0.3, 0.25, 0.25)])
# contorno unitário do mantelete (o mesmo da e00E): bico na frente (v = 1), costas largas
BIB = [(1, 0), (0.86, 0.5), (0.5, 0.8), (0, 1.12), (-0.5, 0.8), (-0.86, 0.5), (-1, 0), (-0.8, -0.62), (-0.3, -0.98), (0.3, -0.98),
       (0.8, -0.62)]
# máscara comprida (metros, em volta do centro): queixo estreito e caído, testa larga
MASK = [(0, -0.42), (0.13, -0.39), (0.25, -0.25), (0.33, -0.02), (0.34, 0.2), (0.27, 0.35), (0.13, 0.42), (0, 0.43),
        (-0.13, 0.42), (-0.27, 0.35), (-0.34, 0.2), (-0.33, -0.02), (-0.25, -0.25), (-0.13, -0.39)]
FACE_Y = 2.26
# olho caído (o canto de fora desce) com a lágrima larga que escorre dele: uma peça por lado
WEEP = [(0.03, 0.22), (0.11, 0.22), (0.28, 0.05), (0.275, -0.04), (0.21, 0.0), (0.2, -0.2), (0.12, -0.24), (0.12, 0.07), (0.03, 0.13)]
FROWN = [(-0.15, -0.37), (-0.09, -0.275), (0, -0.25), (0.09, -0.275), (0.15, -0.37), (0.07, -0.335), (0, -0.325), (-0.07, -0.335)]


def ring(bone, tone, centre, u, v, radius, tube, segments=12, sides=6, squash=1.0, phase=0.0):
    """Toro facetado no plano (u, v): `tube` é o raio da seção, `squash` achata a seção ao longo da normal."""
    c, u, v = Vector(centre), Vector(u), Vector(v)
    n = u.cross(v).normalized()
    bm = bmesh.new()
    rings = []
    for i in range(segments):
        a = (i + phase) * 2 * math.pi / segments
        out = u * math.cos(a) + v * math.sin(a)
        rings.append([bm.verts.new(S.K(c + out * (radius + tube * math.cos(t)) + n * (tube * squash * math.sin(t))))
                      for t in (k * 2 * math.pi / sides for k in range(sides))])
    for i in range(segments):
        a, b = rings[i], rings[(i + 1) % segments]
        for k in range(sides):
            j = (k + 1) % sides
            bm.faces.new((a[k], a[j], b[j], b[k]))
    return S._done(bm, bone, tone)


def head():
    # capuz alto: recua na altura do rosto (a máscara é a frente da cabeça), bico caído atrás
    hood = [((0, 1.86, 0.0), 0.2, 0.2, 0.2), ((0, 1.98, -0.02), 0.33, 0.25, 0.3), ((0, 2.14, -0.04), 0.41, 0.27, 0.37),
            ((0, 2.4, -0.06), 0.44, 0.28, 0.41), ((0, 2.56, -0.09), 0.4, 0.27, 0.38), ((0, 2.67, -0.14), 0.28, 0.22, 0.28),
            ((0, 2.73, -0.22), 0.09, 0.07, 0.1)]
    S.loft("head", CAPE, hood, sides=10, axis=Y)
    # moldura ferrugem atrás da máscara (a costura da folha)
    S.loft("head", "rim", [((0, FACE_Y + 0.005, z), [(a * k, b * k) for a, b in MASK]) for z, k in ((0.08, 1.0), (0.2, 1.06), (0.25, 1.02))],
           axis=Z)
    S.loft("head", "mask", [((0, FACE_Y, z), [(a * k, b * k) for a, b in MASK]) for z, k in ((0.2, 0.96), (0.33, 1.0), (0.4, 0.9), (0.43, 0.66))],
           axis=Z)
    for s in (-1, 1):
        S.profile("head", "brow", [(s * a, b) for a, b in WEEP], 0.1, origin=(0, FACE_Y, 0.405), u=X, v=Y)
    S.profile("head", "brow", FROWN, 0.1, origin=(0, FACE_Y, 0.395), u=X, v=Y)


def torso():
    S.loft("pelvis", "suit", [TRUNK(t) for t in (0.56, 0.7, 0.95, 1.14)], sides=10, **TRUNK.frame)
    S.loft("spine", SUIT, [TRUNK(t) for t in (1.06, 1.22, 1.5, 1.78, 1.95)], sides=10, **TRUNK.frame)
    # mantelete curto: ombro caído, bico na frente, topo claro
    cape = [((0, 1.5, -0.02), 0.7, 0.42, 0.44), ((0, 1.56, -0.02), 0.79, 0.5, 0.5), ((0, 1.76, -0.02), 0.73, 0.45, 0.46),
            ((0, 1.92, -0.02), 0.57, 0.35, 0.38), ((0, 2.04, -0.02), 0.37, 0.26, 0.28), ((0, 2.1, -0.02), 0.22, 0.2, 0.2)]
    S.loft("spine", CAPE, cape, axis=Y, outline=BIB)


def leg(s, side):
    hip, knee, ankle = Vector((s * LEG_TOP, HIP, 0)), Vector((s * 0.33, KNEE, 0)), Vector((s * LEG_BOT, ANKLE, 0))
    x0 = ankle.x
    S.joint(f"thigh.{side}", "suit", hip + Vector((0, 0.06, 0)), 0.23, 0.24, grow=1.0)
    S.limb(f"thigh.{side}", "suit", hip + Vector((0, 0.06, 0)), knee, (0.23, 0.24), (0.175, 0.185), swell=1.05)
    S.joint(f"shin.{side}", "suit", knee + Vector((0, 0, 0.02)), 0.175, 0.185, grow=1.08)
    S.limb(f"shin.{side}", "suit", knee, ankle, (0.17, 0.18), (0.13, 0.14), swell=1.1, bend=(0, 0, -0.02))
    S.joint(f"foot.{side}", "suit_md", ankle + Vector((0, 0.05, 0)), 0.16, 0.16, axis=Y, squash=0.55)      # boca do sapato
    shoe = [((x0, 0.12, -0.19), 0.1, 0.06, 0.07), ((x0, 0.12, -0.1), 0.16, 0.12, 0.09), ((x0, 0.12, 0.1), 0.175, 0.105, 0.09),
            ((x0, 0.11, 0.3), 0.165, 0.05, 0.08), ((x0, 0.085, 0.44), 0.1, 0.012, 0.055)]
    S.loft(f"foot.{side}", "suit_dk", shoe, sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "sole", [((x0, 0.02, z), w, 0.02) for z, w in ((-0.21, 0.1), (-0.12, 0.17), (0.3, 0.18), (0.46, 0.11))],
           shape="rect", side=X, front=Y, axis=Z)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * 0.6, SH_Y - 0.1, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up, "suit_lt", sh, 0.19, 0.19, grow=1.0)
    S.limb(up, "suit_lt", sh, elbow, 0.19, 0.145, swell=1.05, bend=(s * 0.05, 0.02, 0))
    S.joint(fore, "suit", elbow, 0.145, 0.15, grow=1.12)
    S.limb(fore, "suit", elbow, wrist, 0.15, 0.125, swell=1.08)
    run = (wrist - elbow).normalized()
    S.joint(fore, "suit_md", wrist - run * 0.07, 0.135, 0.135, grow=1.12, axis=run, squash=0.45)        # punho
    S.hull(fore, "suit_dk", S.ball(wrist + run * 0.02, (0.15, 0.15, 0.15), n=12, axis=Vector(WHEEL_N)))   # luva fechada no aro


def valve_wheel():
    """Volante de válvula em latão: aro grosso (0,2 m) em toro facetado de três tons, dois raios largos cruzados e
    cubo torneado; preso ao antebraço direito, como no original."""
    c, u, v, n = Vector(WHEEL_C), Vector(WHEEL_U), Vector(WHEEL_V), Vector(WHEEL_N)
    ring("forearm.R", BRASS, c, u, v, WHEEL_R, 0.1, segments=10, sides=6, phase=0.5)     # 10 gomos defasados: a pega medida fica a do original
    for k in (-1, 1):
        d = (u + v * k).normalized()
        S.box("forearm.R", "brass_dk", c + n * 0.02, (2 * WHEEL_R - 0.06, 0.15, 0.1), bevel=0.02, axes=(d, n.cross(d), n))
    S.lathe("forearm.R", BRASS, c - n * 0.06, c + n * 0.16, [(0.0, 0.0), (0.15, 0.05), (0.17, 0.5), (0.12, 0.85), (0.0, 1.0)], sides=8)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    valve_wheel()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_TOP, HIP, 0), (s * 0.33, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.33, KNEE, 0), (s * LEG_BOT, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_BOT, ANKLE, 0), (s * LEG_BOT, 0.05, 0.4))
    return out


H.build("n02K", "biped", PALETTE, make, joints())
