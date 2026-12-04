"""Goblin Shredder (n01T), padrão de geometria v2: o mesmo mecha madeireiro do original (cabine-carranca marrom, piloto
goblin no topo, uma serra de aço claro em cada antebraço, manômetro creme atrás, buzina de latão), mesmo esqueleto,
pose, paleta e chaves (tools/blender/units/n01T.py).

    UNIT_SCRIPT=tools/v2/units/n01T.py OUT_ID=n01T-v2 tools/blender/hand_review.sh n01T biped

Cabine em casco de chapas inclinadas (três tons), carranca construída (sobrancelha em V, olhos fundos, mandíbula
saliente com grelha larga), ombreiras em casco inclinado sobre junta escura, pernas em pele única com joelheira e pé
em cunha, serra = um disco torneado + coroa de dentes em perfil (as pontas dos dentes ficam onde o original as tem:
a pega é medida nelas), garfo e proteção desenhados do punho ao cubo.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import Z  # noqa: E402

PALETTE = {
    "brown": 0x9A5A3A, "brown_dk": 0x6E3E2A, "brown_lt": 0xB8704A, "tan": 0xC49A6C, "tan_dk": 0x9A7650, "tan_lt": 0xD9B383,
    "black": 0x3A3230, "orange": 0xE87A2A, "eye": 0x55E040, "gold": 0xD6A62C, "gold_dk": 0xA87C1E, "saw": 0xAAB3BA,
    "saw_dk": 0x848E96, "tooth": 0xD2D7D6, "cream": 0xEFE3BC, "needle": 0xC8361E, "white": 0xE8E8E0,
    "green": 0x4FBF3A, "green_dk": 0x3A962C, "panel": 0x3E5545, "goggle": 0x6B4A2A, "yellow": 0xF0D020,
}
BROWN = ("brown_lt", "brown", "brown_dk")
TAN = ("tan_lt", "tan", "tan_dk")
DARK = ("brown", "brown_dk", "brown_dk")
GOLD = ("gold", "gold", "gold_dk")
GOBLIN = ("green", "green", "green_dk")

LEG_X = 0.46
SHOULDER = (0.8, 1.85, 0.0)
# as duas serras erguidas a frente do peito, quase deitadas e abertas (livres das coxas no idle_brute)
HUBS = {1: (1.18, 1.70, 0.96), -1: (1.18, 1.70, 0.96)}
SAW_R = 0.75
SAW_TILT = math.radians(65)      # o eixo da serra sobe 40 graus: o disco deita para fora e aparece de cima
ELBOWS = {1: (1.00, 1.66, 0.34), -1: (1.00, 1.66, 0.34)}
WRISTS = {1: (1.10, 1.66, 0.66), -1: (1.10, 1.66, 0.66)}
TEETH = 10


def M(s, p):
    """Espelha um ponto (x, y, z) para o lado s (+1 esquerda, -1 direita)."""
    return (s * p[0], p[1], p[2])


def ring(y, hw, zf, zb, ch=0.16, cx=0.0):
    """Oito pontos de uma seção retangular de cantos chanfrados na altura y (para S.hull)."""
    cw, cf, cb = hw * (1 - ch), zf * (1 - ch), zb * (1 - ch)
    return [(cx + sx * a, y, z) for sx in (-1, 1) for a, z in ((hw, cf), (cw, zf), (hw, cb), (cw, zb))]


def cone(bone, tone, a, b, r, sides=5):
    return S.loft(bone, tone, [(a, r), (Vector(a).lerp(Vector(b), 0.45), r * 0.6), (b, 0.0)], sides)


# ------------------------------------------------------------------------------------------------ pernas
def leg(side, s):
    x = s * LEG_X
    thigh, shin, foot = "thigh." + side, "shin." + side, "foot." + side
    S.joint(thigh, "black", (x, 1.46, 0.0), 0.2, 0.2, grow=1.0, n=12)                                          # junta do quadril
    S.limb(thigh, TAN, (x, 1.5, 0.0), (x, 0.96, 0.0), (0.25, 0.27, 0.25), (0.19, 0.2, 0.2), swell=1.08, sides=8)
    S.joint(shin, "black", (x, 0.98, 0.0), 0.2, 0.2, grow=0.98, n=12)                                           # joelho, no pivô
    S.loft(shin, BROWN, [((x, 1.04, 0.02), 0.22, 0.2, 0.2), ((x, 0.86, 0.02), 0.28, 0.3, 0.24), ((x, 0.5, 0.0), 0.22, 0.24, 0.21),
                         ((x, 0.2, 0.0), 0.28, 0.3, 0.27), ((x, 0.1, 0.0), 0.26, 0.28, 0.25)], sides=8, axis=(0, -1, 0))
    S.hull(shin, ("brown_lt", "brown_lt", "brown"), [(x + sx * w, y, z) for sx in (-1, 1) for w, y, z in (     # joelheira em cunha
        (0.2, 1.2, 0.16), (0.24, 0.98, 0.36), (0.18, 0.74, 0.3), (0.22, 1.1, 0.1), (0.2, 0.78, 0.14))])
    S.hull(foot, DARK, [(x + sx * w, y, z) for sx in (-1, 1) for w, y, z in (                                  # pé em cunha
        (0.27, 0.0, -0.4), (0.24, 0.2, -0.34), (0.3, 0.0, 0.3), (0.27, 0.26, 0.14), (0.24, 0.0, 0.58), (0.2, 0.12, 0.58))])
    S.hull(foot, ("brown_lt", "brown", "brown_dk"), [(x + sx * w, y, z) for sx in (-1, 1) for w, y, z in (     # biqueira
        (0.2, 0.2, 0.1), (0.2, 0.32, 0.16), (0.17, 0.16, 0.56), (0.17, 0.08, 0.6), (0.2, 0.08, 0.1))])


# ------------------------------------------------------------------------------------------------ cabine e carranca
def torso():
    S.hull("pelvis", TAN, ring(1.16, 0.26, 0.2, -0.2) + ring(1.34, 0.4, 0.3, -0.28) + ring(1.5, 0.36, 0.28, -0.26))    # quadril em trapézio
    S.loft("spine", "black", [((0, 1.26, 0.0), 0.4, 0.3), ((0, 1.38, 0.0), 0.47, 0.36), ((0, 1.5, 0.0), 0.44, 0.34)], sides=8)
    S.hull("spine", BROWN, ring(1.42, 0.4, 0.3, -0.36) + ring(1.62, 0.54, 0.46, -0.5) + ring(2.24, 0.58, 0.5, -0.54)
           + ring(2.5, 0.44, 0.3, -0.42))
    S.box("spine", "panel", (0, 1.9, -0.53), (0.74, 0.5, 0.1), bevel=0.04)                                              # placa verde atrás
    S.lathe("spine", "black", (0, 2.44, -0.05), (0, 2.56, -0.05), [(0.36, 0), (0.36, 0.6), (0.3, 1.0)], sides=8)        # aro da escotilha


def face():
    brow = [(sx * 0.46, 2.06, 0.3) for sx in (-1, 1)] + [(sx * 0.46, 2.34, 0.3) for sx in (-1, 1)]
    brow += [(sx * 0.46, 2.14, 0.74) for sx in (-1, 1)] + [(sx * 0.44, 2.26, 0.68) for sx in (-1, 1)]
    brow += [(0, 2.02, 0.8), (0, 2.2, 0.76), (0, 2.38, 0.3)]
    S.hull("spine", TAN, brow)                                                                                 # sobrancelha em V
    S.hull("spine", "tan_dk", [(sx * w, y, z) for sx in (-1, 1) for w, y, z in (                               # rosto recuado
        (0.42, 2.14, 0.3), (0.4, 2.12, 0.62), (0.38, 1.8, 0.66), (0.42, 1.76, 0.3), (0.08, 1.76, 0.78), (0.06, 2.04, 0.72))])
    for s in (-1, 1):       # olhos inclinados para o centro (carranca), à frente do rosto e abaixo da sobrancelha
        S.hull("spine", "eye", [(s * x, y, z) for z in (0.6, 0.72) for x, y in ((0.1, 1.86), (0.36, 1.9), (0.37, 2.08), (0.12, 1.98))])
    S.hull("spine", DARK, [(sx * w, y, z) for sx in (-1, 1) for w, y, z in (                                   # mandíbula saliente
        (0.46, 1.84, 0.3), (0.46, 1.44, 0.3), (0.44, 1.84, 0.84), (0.4, 1.5, 0.9), (0.3, 1.4, 0.7))])
    S.box("spine", "orange", (0, 1.67, 0.875), (0.74, 0.3, 0.08), bevel=0.02)                                  # grelha
    for x in (-0.15, 0.15):
        S.box("spine", "black", (x, 1.67, 0.9), (0.1, 0.3, 0.06), bevel=0.0)


def pauldrons():
    for s in (-1, 1):
        S.joint("spine", "black", M(s, SHOULDER), 0.24, 0.24, grow=1.1, n=12)                                  # junta do ombro, no pivô
        S.hull("spine", BROWN, [(s * x, y, z) for sz in (-1, 1) for x, y, z in (                               # ombreira inclinada
            (0.5, 2.3, sz * 0.3), (0.52, 1.98, sz * 0.4), (0.98, 2.2, sz * 0.34), (1.2, 1.98, sz * 0.38 - 0.06), (1.14, 1.82, sz * 0.3 - 0.06),
            (0.56, 1.9, sz * 0.2))])
        for x, y0, x1, y1 in ((0.66, 2.2, 0.66, 2.64), (0.98, 2.1, 1.06, 2.5)):
            cone("spine", "white", (s * x, y0, 0.0), (s * x1, y1, 0.0), 0.12)


def klaxon():
    pts = [(-0.4, 2.0, -0.54), (-0.45, 2.4, -0.64), (-0.55, 2.72, -0.7), (-0.6, 2.9, -0.62), (-0.6, 3.0, -0.56)]
    S.loft("spine", GOLD, [(p, r) for p, r in zip(pts, (0.08, 0.08, 0.1, 0.17, 0.25))], sides=8)


def gauge():
    """Manômetro creme grande no topo traseiro do casco (Engine Overheat), virado para cima e para trás."""
    a, b = Vector((0.12, 2.3, -0.42)), Vector((0.12, 2.5, -0.62))
    S.lathe("spine", GOLD, a, b, [(0.3, 0.0), (0.38, 0.3), (0.38, 0.95), (0.34, 1.08)], sides=10)
    S.lathe("spine", "cream", a, b, [(0.3, 1.0), (0.3, 1.16), (0.24, 1.22)], sides=10)
    S.loft("spine", "needle", [((0.12, 2.56, -0.675), 0.07), ((0.3, 2.68, -0.6), 0.03)], sides=4)


def pilot():
    S.hull("head", GOBLIN, [(sx * w, y, z - 0.05) for sx in (-1, 1) for w, y, z in (                           # ombros no aro
        (0.3, 2.42, 0.16), (0.3, 2.42, -0.18), (0.22, 2.64, 0.1), (0.22, 2.64, -0.14))])
    S.hull("head", GOBLIN, [(sx * w, y, z - 0.05) for sx in (-1, 1) for w, y, z in (                           # cabeça: queixo fino, testa larga
        (0.1, 2.58, 0.24), (0.28, 2.76, 0.2), (0.3, 2.96, 0.14), (0.18, 3.08, 0.0), (0.26, 2.92, -0.24), (0.16, 2.66, -0.16),
        (0.04, 2.7, 0.4))])                                                                                    # nariz
    S.hull("head", "goggle", [(sx * w, y, z) for sx in (-1, 1) for w, y, z in (                                # tira dos óculos: só a testa,
        (0.31, 2.86, 0.02), (0.31, 2.98, 0.0), (0.2, 2.86, 0.2), (0.2, 3.0, 0.16))])                           # o topo da cabeça fica verde
    for s in (-1, 1):
        S.lathe("head", "yellow", (s * 0.14, 2.9, 0.1), (s * 0.15, 2.92, 0.24), [(0.1, 0), (0.12, 0.6), (0.1, 1)], sides=6)     # lentes
        S.loft("head", GOBLIN, [((s * 0.22, 2.8, -0.08), 0.07, 0.17), ((s * 0.54, 2.9, -0.14), 0.06, 0.13),
                                ((s * 0.84, 3.02, -0.22), 0.0, 0.0)], sides=4, side=(0, 1, 0), front=Z)


# ------------------------------------------------------------------------------------------------ braços e serras
# as pontas que a pega mede (anim_refresh.grips: a mais longe do punho e a oposta a ela) ficam exatamente onde o
# original as tem: dente k -> (ângulo em graus, raio / SAW_R, deslocamento no eixo do disco)
GRIP_TEETH = {0: (-1.03, 1.0802, 0.0399), 6: (-146.9, 1.0814, 0.011)}


def crown(bone, tone, hub, ax, u, half=0.05):
    """Coroa de dentes em rampa com gume: o contorno no plano médio, afinando para o plano médio a partir de duas faces
    recuadas (kit gap: S.profile tem espessura uniforme e não aceita deslocamento por vértice)."""
    step = 2 * math.pi / TEETH
    flat = []
    for k in range(TEETH):
        deg, rr, off = GRIP_TEETH.get(k, (math.degrees(k * step), 1.08, 0.0))
        flat += [(math.radians(deg), rr * SAW_R, off), ((k + 0.3) * step, 0.78 * SAW_R, 0.0)]
    bm = bmesh.new()
    rings = [[bm.verts.new(S.K(hub + (Z * math.cos(a) + u * math.sin(a)) * (r * shrink) + ax * (off * (1 - abs(lift)) + lift * half)))
              for a, r, off in flat] for lift, shrink in ((-1, 0.86), (0, 1.0), (1, 0.86))]
    n = len(flat)
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.triangulate(bm, faces=bm.faces[:], ngon_method="EAR_CLIP")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def saw(bone, s):
    hub = Vector(M(s, HUBS[s]))
    ax = Vector((s * math.cos(SAW_TILT), math.sin(SAW_TILT), 0))        # eixo do disco
    u = Vector((-s * math.sin(SAW_TILT), math.cos(SAW_TILT), 0))        # raio do disco no plano xy
    crown(bone, "tooth", hub, ax, u)
    r = SAW_R
    S.lathe(bone, ("saw", "saw", "saw_dk"), hub - ax * 0.09, hub + ax * 0.09, [(r * 0.66, 0), (r * 0.84, 0.3), (r * 0.84, 0.7), (r * 0.66, 1)],
            sides=10)
    S.lathe(bone, "brown_dk", hub - ax * 0.13, hub + ax * 0.24, [(0.14, 0), (0.24, 0.2), (0.24, 0.8), (0.14, 1)], sides=8)      # cubo
    return hub, ax, u


def arm(side, s):
    bone, fore = "arm." + side, "forearm." + side
    sh, el, wr = (Vector(M(s, p)) for p in (SHOULDER, ELBOWS[s], WRISTS[s]))
    S.limb(bone, TAN, sh + Vector((0, 0.06, 0)), el, 0.19, 0.14, swell=1.15, sides=8)                          # braço incha e afina
    S.joint(bone, "black", el, 0.16, 0.16, grow=1.15, n=12)                                                    # cotovelo, no pivô
    hub, ax, u = saw(fore, s)
    d = (wr - el).normalized()
    S.loft(fore, BROWN, [(el - d * 0.06, 0.17, 0.2), (el + d * 0.1, 0.26, 0.27), (wr, 0.25, 0.25), (wr + d * 0.14, 0.2, 0.18)],
           sides=6)                                                                                            # carcaça da serra
    across = Z.cross(ax)            # braço da serra: uma viga só, por cima do disco, do punho ao cubo
    S.loft(fore, DARK, [(wr + ax * 0.12, 0.2, 0.1), (hub + ax * 0.15, 0.15, 0.07), (hub + ax * 0.15 + Z * 0.16, 0.08, 0.05)],
           shape="rect", side=across, front=ax)
    guard = [(math.cos(a) * rr, math.sin(a) * rr) for rr, angles in ((SAW_R * 0.94, (2.65, 2.95, 3.25, 3.55, 3.8)), (SAW_R * 0.56, (3.8, 3.25, 2.65)))
             for a in angles]
    S.profile(fore, BROWN, guard, 0.2, origin=hub, u=Z, v=u)                                                   # proteção sobre o arco de trás


def make():
    torso()
    face()
    pauldrons()
    klaxon()
    gauge()
    pilot()
    for side, s in (("L", 1), ("R", -1)):
        leg(side, s)
        arm(side, s)


def joints():
    out = {"pelvis": ((0, 1.22, 0.0), (0, 1.52, 0.0)), "spine": ((0, 1.52, 0.0), (0, 2.3, 0.0)),
           "head": ((0, 2.3, -0.05), (0, 2.85, -0.05))}
    for side, s in (("L", 1), ("R", -1)):
        x = s * LEG_X
        out["thigh." + side] = ((x, 1.46, 0.0), (x, 0.98, 0.0))
        out["shin." + side] = ((x, 0.98, 0.0), (x, 0.14, 0.0))
        out["foot." + side] = ((x, 0.14, 0.0), (x, 0.1, 0.46))
        out["arm." + side] = (M(s, SHOULDER), M(s, ELBOWS[s]))
        out["forearm." + side] = (M(s, ELBOWS[s]), M(s, HUBS[s]))
    return out


def shredder_clips(arm):
    """Warcry opens both saw arms wide and up (clear of the cabin/face, unlike raw forearm bend);
    swing calms spine yaw so the boxy cabin stays aimed at the target instead of turning sideways."""
    def spell_pose(f, first, last, _contact):
        t = (f - first) / max(last - first, 1)
        arm_l = K.ease([(0.0, (0, 0, 0)), (0.22, (14, -8, 6)), (0.50, (-38, 28, -22)), (0.76, (-38, 28, -22)), (1.0, (0, 0, 0))], t)
        arm_r = (arm_l[0], -arm_l[1], -arm_l[2])
        return {"arm.L": arm_l, "arm.R": arm_r, "forearm.L": (0, 0, 0), "forearm.R": (0, 0, 0)}, {}

    def swing_spine(f, first, last, _contact):
        t = (f - first) / max(last - first, 1)
        sp = K.ease([(0.0, (16, 0, 0)), (0.20, (14, -14, 0)), (0.48, (18, 16, 0)), (0.72, (18, 18, 0)), (1.0, (16, 0, 0))], t)
        return {"spine": sp}, {}

    K.overlay(arm, {"spell": (spell_pose, ("arm.L", "arm.R", "forearm.L", "forearm.R")),
                    "swing": (swing_spine, ("spine",))})


H.build("n01T", "biped", PALETTE, make, joints(), keyed=shredder_clips)
