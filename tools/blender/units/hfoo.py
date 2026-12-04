"""Footman (hfoo), pilot 2, arm BLENDER: the same skeleton, pose and palette as tools/blender/units/hfoo.py, remodelled
with lofts (tapered, chamfered, asymmetric sections), plates that follow the body's surface and chamfered blocks.

    UNIT_SCRIPT=tools/pilot2/hfoo_blender.py OUT_ID=hfoo-p2-blender tools/blender/hand_review.sh hfoo biped
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "tunic": 0x565A4C, "tunic_dk": 0x464A3F, "breech": 0x40443A, "helmet": 0x6C6F7A, "helmet_dk": 0x54565F,
    "strap": 0x6E4A32, "pouch": 0x4E3F2E, "gold": 0xE2AA20, "skin": 0xA8826F, "blue": 0x4A70C8,
    "puttee": 0xB8A87E, "puttee_dk": 0x93845E, "boot": 0x4A352E, "sole": 0x1F1D1F, "black": 0x17161A, "eye": 0xFFD23C,
    "wood": 0xB58450, "steel": 0x9AA0AA, "blade": 0xE8E4D4,
    "helmet_lt": 0xB9BEC8, "tunic_lt": 0x6F7560, "scarf": 0x93845E,       # topo claro: a câmera de partida vê capacete e ombros
}

# juntas (metros do biped), medidas na vista de frente/lado da prancha
HIP, KNEE, ANKLE, LEG_X, KNEE_X, KNEE_Z = 1.08, 0.50, 0.17, 0.23, 0.30, 0.06      # joelho um pouco à frente: pose menos dura
WAIST, NECK, TOP = 1.36, 2.10, 2.70
SH_X, SH_Y = 0.56, 2.02
# pose do papel (arma à frente, idle_fwd / walk_fwd): baioneta em guarda baixa, as duas mãos no fuzil, que passa do corpo
BUTT, TIP = Vector((0.30, 1.42, -0.50)), Vector((0.02, 1.12, 1.77))      # fuzil curto (2,3 m): o mais curto dos atiradores da raça (hrif 2,80 m; h05C 3,06 m)
AXIS = (TIP - BUTT).normalized()
# cotovelo esquerdo atrás do quadril, antebraço quase na linha do fuzil (coronha debaixo do braço): a estocada
# (stab_2h) sai com o braço inteiro em vez de dobrar no punho
ELBOW = {"L": (0.50, 1.52, -0.34), "R": (-0.55, 1.50, 0.36)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.31) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.52) + Vector((-0.06, 0.03, 0)))}
SKIRT_MID = (0.98 + WAIST - 0.05) / 2

X, Y, Z = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))      # kit axes: side (L is +x), up, front


def hem(p):
    """A barra da saia do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


# ---------------------------------------------------------------------------------------------------------------------
# own helpers (kit coordinates in, H.to_blender at the vertex)
# ---------------------------------------------------------------------------------------------------------------------
def _frame(d, side, fwd):
    """(u, v) across the direction d: u toward `side`, v toward `fwd` (never flipped along a loft)."""
    u = side - d * d.dot(side)
    if u.length < 1e-4:
        u = fwd.cross(d)
    u.normalize()
    v = d.cross(u)
    return u, (-v if v.dot(fwd) < 0 else v)


def _ring_pts(c, u, v, ru, rf, rb, sides, shape):
    if shape == "rect":
        return [c + u * (ru * a) + v * ((rf if b > 0 else rb) * b) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    turn = 0.0 if shape == "point" else 0.5         # "point": a vertex toward +v and -v (a blade's edge), else a flat face
    out = []
    for i in range(sides):
        t = (i + turn) * 2 * math.pi / sides + (math.pi / 2 if shape == "point" else 0.0)
        s = math.sin(t)
        out.append(c + u * (ru * math.cos(t)) + v * ((rf if s > 0 else rb) * s))
    return out


def loft(bone, tone, secs, sides=8, side=X, fwd=Z, axis=None, shape="poly"):
    """One closed skin through the sections (centre, half width, half depth toward `fwd`[, half depth away from it]):
    every taper, chamfer ring and bulge of a piece is a section, so a limb is one designed solid, not stacked prisms."""
    cs = [Vector(s[0]) for s in secs]
    bm = bmesh.new()
    rings = []
    for i, s in enumerate(secs):
        d = Vector(axis).normalized() if axis is not None else (cs[min(i + 1, len(cs) - 1)] - cs[max(i - 1, 0)]).normalized()
        u, v = _frame(d, side, fwd)
        pts = _ring_pts(cs[i], u, v, s[1], s[2], s[3] if len(s) > 3 else s[2], sides, shape)
        rings.append([bm.verts.new(H.to_blender(p)) for p in pts])
    n = len(rings[0])
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return H._piece(bm, bone, tone)


def block(bone, tone, c, ax, ay, az, size, bev=0.03, taper=1.0):
    """A chamfered block: axes ax/ay/az (unit vectors), size along each, its +az face shrunk by `taper`."""
    c, hx, hy, hz = Vector(c), size[0] / 2, size[1] / 2, size[2] / 2
    bm = bmesh.new()
    low = [bm.verts.new(H.to_blender(c + ax * (a * hx) + ay * (b * hy) - az * hz)) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    top = [bm.verts.new(H.to_blender(c + ax * (a * hx * taper) + ay * (b * hy * taper) + az * hz)) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((low[i], low[j], top[j], top[i]))
    bm.faces.new(low[::-1])
    bm.faces.new(top)
    if bev:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bev, offset_type="OFFSET", segments=1, profile=0.5, affect="EDGES",
                        clamp_overlap=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return H._piece(bm, bone, tone)


def surface(rows):
    """z(x, y, front) of a body whose sections are rows of (y, half width, half depth front, half depth back)."""
    def at(y):
        y = min(max(y, rows[0][0]), rows[-1][0])
        for a, b in zip(rows, rows[1:]):
            if y <= b[0]:
                t = (y - a[0]) / (b[0] - a[0])
                return [a[k] + (b[k] - a[k]) * t for k in (1, 2, 3)]
        return rows[-1][1:]

    def z(x, y, front=1):
        rw, rf, rb = at(y)
        return front * (rf if front > 0 else rb) * math.sqrt(max(0.0, 1.0 - (x / rw) ** 2))
    return z


def normal(surf, x, y, front):
    e = 0.01
    dx = Vector((2 * e, 0, surf(x + e, y, front) - surf(x - e, y, front)))
    dy = Vector((0, 2 * e, surf(x, y + e, front) - surf(x, y - e, front)))
    n = dx.cross(dy).normalized()
    return n if n.z * front > 0 else -n


def band(bone, tone, path, surf, front, width, lift=0.035, sink=0.05, steps=4):
    """A strap or a plate lying ON a body: it follows the body's surface along `path` [(x, y)], `width` across, standing
    `lift` proud of it and sunk `sink` into it (no gap, no flat board cutting through a curved chest)."""
    pts = []
    for a, b in zip(path, path[1:]):
        pts += [Vector(a[:2]).lerp(Vector(b[:2]), k / steps) for k in range(steps)]
    pts.append(Vector(path[-1][:2]))
    bm = bmesh.new()
    rings = []
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        across = Vector((-t.y, t.x)) * width / 2
        ring = []
        for edge, off in ((p + across, -sink), (p - across, -sink), (p - across, lift), (p + across, lift)):
            ring.append(bm.verts.new(H.to_blender((edge.x, edge.y, surf(edge.x, edge.y, front) + front * off))))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for i in range(4):
            j = (i + 1) % 4
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return H._piece(bm, bone, tone)


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    """A section of an upright loft."""
    return ((x, y, z), rw, rf, rf if rb is None else rb)


# the trunk's sections: (y, half width, half depth front, half depth back). Chest forward, flat back, sloped yoke.
TRUNK = [(1.29, 0.355, 0.30, 0.285), (1.36, 0.36, 0.305, 0.285), (1.56, 0.42, 0.345, 0.30), (1.82, 0.525, 0.40, 0.345),
         (1.98, 0.545, 0.375, 0.355), (2.07, 0.47, 0.32, 0.32), (2.16, 0.27, 0.235, 0.235)]
SKIRT = [(0.95, 0.56, 0.45, 0.43), (1.02, 0.555, 0.445, 0.42), (1.20, 0.455, 0.37, 0.35), (1.32, 0.385, 0.32, 0.30)]
CHEST, COAT = surface(TRUNK), surface(SKIRT)


def head():
    """Rosto em cunha (queixo estreito), faixa escura dos olhos, capacete Brodie de aço: aba larga escura, copa de aço
    com um aro dourado fino, calota clara pequena no alto."""
    loft("head", "skin", [up(2.06, 0.10, 0.11, z=0.02), up(2.12, 0.15, 0.17, 0.16, z=0.02), up(2.24, 0.19, 0.215, 0.20, z=0.02),
                          up(2.44, 0.20, 0.21, 0.21, z=0.02)], sides=8, axis=Y)
    loft("head", "black", [up(2.235, 0.19, 0.20, 0.10, z=0.05), up(2.26, 0.207, 0.222, 0.10, z=0.05),
                           up(2.35, 0.21, 0.225, 0.10, z=0.05), up(2.375, 0.20, 0.21, 0.10, z=0.05)], sides=8, axis=Y)
    for s in (-1, 1):
        block("head", "eye", (s * 0.088, 2.305, 0.262), X, Y, Z, (0.078, 0.052, 0.03), bev=0.012)
    k, kz = 0.47, 0.455                     # brim half width / half depth
    loft("head", "helmet_dk", [up(2.385, 0.60 * k, 0.60 * kz, z=0.01), up(2.355, 0.97 * k, 0.97 * kz, z=0.01),
                               up(2.372, 1.0 * k, 1.0 * kz, z=0.01), up(2.45, 0.70 * k, 0.70 * kz, z=0.01)], sides=10, axis=Y)
    loft("head", "helmet", [up(2.42, 0.69 * k, 0.69 * kz, z=0.01), up(2.52, 0.665 * k, 0.665 * kz, z=0.01),
                            up(2.615, 0.56 * k, 0.56 * kz, z=0.01), up(2.675, 0.40 * k, 0.40 * kz, z=0.01)], sides=10, axis=Y)
    loft("head", "helmet_lt", [up(2.675, 0.40 * k, 0.40 * kz, z=0.01), up(2.705, 0.21 * k, 0.21 * kz, z=0.01)], sides=10, axis=Y)
    loft("head", "gold", [up(2.44, 0.70 * k, 0.70 * kz, z=0.01), up(2.455, 0.725 * k, 0.725 * kz, z=0.01),
                          up(2.485, 0.715 * k, 0.715 * kz, z=0.01), up(2.50, 0.67 * k, 0.67 * kz, z=0.01)], sides=10, axis=Y)


def torso():
    """Tronco numa pele só (peito à frente, costas chatas, ombros em rampa), gola alta que abre, correias em X que
    seguem a curva do peito e das costas, cartucheiras chanfradas com tampa dourada, manta enrolada em ferradura."""
    loft("spine", "tunic", [up(*r) for r in TRUNK[:5]], sides=12, axis=Y)
    loft("spine", "tunic_lt", [up(*r) for r in TRUNK[4:]] + [up(2.19, 0.20, 0.18)], sides=12, axis=Y)
    loft("spine", "scarf", [up(2.06, 0.20, 0.19, 0.21), up(2.14, 0.235, 0.225, 0.24), up(2.235, 0.275, 0.25, 0.275),
                            up(2.215, 0.20, 0.18, 0.21)], sides=8, axis=Y)
    for s in (-1, 1):
        low, top = Vector((-s * 0.345, 1.40)), Vector((s * 0.40, 2.085))
        path = [low.lerp(top, t) for t in (0.0, 0.25, 0.5, 0.75, 1.0)]
        band("spine", "strap", path, CHEST, 1, 0.15)
        band("spine", "strap", path, CHEST, -1, 0.15)
        along = (top - low).normalized()
        for t, size in ((0.27, 0.21), (0.76, 0.19)):         # duas cartucheiras por correia, a de baixo maior
            p = low.lerp(top, t)
            n = normal(CHEST, p.x, p.y, 1)
            ax = Vector((along.x, along.y, 0.0))
            ax = (ax - n * ax.dot(n)).normalized()
            ay = n.cross(ax)
            c = Vector((p.x, p.y, CHEST(p.x, p.y, 1))) + n * 0.065
            block("spine", "pouch", c, ax, ay, n, (size, 0.20, 0.11), bev=0.03, taper=0.86)
            block("spine", "gold", c + ax * (size * 0.30) + n * 0.05, ax, ay, n, (size * 0.42, 0.215, 0.045), bev=0.015)
    # manta enrolada em ferradura no alto das costas, pontas caídas atrás dos ombros, duas cintas de couro
    roll = [(-0.43, 1.74, -0.31, 0.07), (-0.41, 1.86, -0.37, 0.105), (-0.27, 1.99, -0.44, 0.12), (0.0, 2.02, -0.455, 0.125),
            (0.27, 1.99, -0.44, 0.12), (0.41, 1.86, -0.37, 0.105), (0.43, 1.74, -0.31, 0.07)]
    loft("spine", "puttee", [((x, y, z), r, r) for x, y, z, r in roll], sides=6, side=Z, fwd=Y)
    for s in (-1, 1):
        loft("spine", "strap", [((s * 0.15, 2.005, -0.45), 0.14, 0.14), ((s * 0.21, 2.0, -0.447), 0.14, 0.14)], sides=6, side=Z, fwd=Y)


def coat():
    """Cinto que segue a cintura, fivela em moldura, saia do casaco que abre (barra macia), pano da frente sobreposto
    de um lado só, bornal de lona no quadril direito."""
    loft("pelvis", "strap", [up(WAIST - 0.10, 0.37, 0.31, 0.295), up(WAIST - 0.075, 0.395, 0.335, 0.315),
                             up(WAIST + 0.055, 0.40, 0.34, 0.32), up(WAIST + 0.08, 0.375, 0.315, 0.30)], sides=12, axis=Y)
    block("pelvis", "gold", (0, WAIST - 0.01, 0.335), X, Y, Z, (0.20, 0.17, 0.06), bev=0.025)
    block("pelvis", "pouch", (0, WAIST - 0.01, 0.36), X, Y, Z, (0.10, 0.075, 0.03), bev=0.01)
    H.soft(loft("pelvis", "tunic", [up(0.99, 0.52, 0.41, 0.39)] + [up(*r) for r in SKIRT], sides=12, axis=Y), hem)
    # o pano da frente fecha por cima do outro (assimetria do casaco abotoado), e a prega das costas
    H.soft(band("pelvis", "tunic_lt", [(0.13, 0.945), (0.115, 1.12), (0.10, 1.30)], COAT, 1, 0.31, lift=0.03), hem)
    H.soft(band("pelvis", "tunic_dk", [(0.0, 0.935), (0.0, 1.30)], COAT, -1, 0.15, lift=0.025), hem)
    loft("pelvis", "breech", [up(0.80, 0.30, 0.24), up(0.88, 0.42, 0.33), up(1.12, 0.44, 0.35), up(1.16, 0.40, 0.31)], sides=8, axis=Y)
    # bornal no quadril direito, com a tampa mais clara
    n = Vector((-0.86, 0.12, -0.5)).normalized()
    ax = Y.cross(n).normalized()
    ay = n.cross(ax)
    c = Vector((-0.455, 1.10, -0.20))
    block("pelvis", "puttee_dk", c, ax, ay, n, (0.27, 0.30, 0.15), bev=0.04, taper=0.85)
    block("pelvis", "puttee", c + ay * 0.085 + n * 0.02, ax, ay, n, (0.285, 0.14, 0.15), bev=0.035, taper=0.85)


def leg(s, side):
    """Culote que abre na coxa e fecha no joelho, perneira que afina com o joelho arredondado no eixo da junta e duas
    faixas em diagonal, bota de cano com biqueira em cunha, salto e sola."""
    hip, knee = Vector((s * LEG_X, HIP, 0)), Vector((s * KNEE_X, KNEE, KNEE_Z))
    loft(f"thigh.{side}", "breech", [(hip.lerp(knee, -0.12), 0.17, 0.21), (hip.lerp(knee, 0.02), 0.225, 0.265),
                                     (hip.lerp(knee, 0.5) + Vector((s * 0.035, 0, 0)), 0.265, 0.30, 0.28),
                                     (hip.lerp(knee, 0.86) + Vector((s * 0.01, 0, 0)), 0.235, 0.265, 0.245),
                                     (hip.lerp(knee, 1.04), 0.185, 0.20)], sides=8)
    ankle = Vector((s * KNEE_X, ANKLE, 0))
    loft(f"shin.{side}", "puttee", [(knee.lerp(ankle, -0.20), 0.13, 0.14), (knee.lerp(ankle, -0.04), 0.205, 0.225, 0.20),
                                    (knee.lerp(ankle, 0.30), 0.20, 0.20, 0.225), (knee.lerp(ankle, 1.0), 0.15, 0.16)], sides=8)
    for t, r in ((0.34, 0.208), (0.66, 0.184)):          # faixas enroladas: anéis inclinados, o de cima mais largo
        c = knee.lerp(ankle, t)
        tilt = Vector((s * 0.34, 1.0, 0.12)).normalized()
        loft(f"shin.{side}", "puttee_dk", [(c - tilt * 0.065, r - 0.012, r), (c - tilt * 0.04, r + 0.018, r + 0.028),
                                           (c + tilt * 0.04, r + 0.02, r + 0.03), (c + tilt * 0.065, r - 0.008, r + 0.002)],
             sides=8, axis=tilt)
    x = s * KNEE_X
    loft(f"foot.{side}", "boot", [up(0.10, 0.19, 0.20, x=x, z=-0.02), up(0.25, 0.175, 0.185, x=x, z=-0.02),
                                  up(0.285, 0.19, 0.20, x=x, z=-0.02), up(0.31, 0.165, 0.175, x=x, z=-0.02)], sides=8, axis=Y)
    # o pé: uma pele do salto à biqueira (largo no peito do pé, biqueira chanfrada), eixo para a frente
    loft(f"foot.{side}", "boot", [((x, 0.115, -0.235), 0.12, 0.05, 0.06), ((x, 0.125, -0.20), 0.175, 0.085, 0.085),
                                  ((x, 0.13, 0.06), 0.20, 0.10, 0.09), ((x, 0.115, 0.22), 0.20, 0.075, 0.075),
                                  ((x + s * 0.01, 0.10, 0.39), 0.175, 0.065, 0.06), ((x + s * 0.01, 0.085, 0.455), 0.115, 0.035, 0.045)],
         sides=8, side=X, fwd=Y, axis=Z)
    loft(f"foot.{side}", "sole", [((x, 0.03, -0.25), 0.15, 0.03), ((x, 0.03, -0.21), 0.185, 0.03), ((x, 0.03, 0.22), 0.215, 0.03),
                                  ((x + s * 0.01, 0.03, 0.41), 0.185, 0.03), ((x + s * 0.01, 0.03, 0.475), 0.12, 0.03)],
         sides=4, side=X, fwd=Y, axis=Z, shape="rect")


def arm(s, side):
    """Ombro em calota no eixo da junta, braço que afina, cotovelo arredondado no eixo da junta (o braço entra nele),
    antebraço com punho de couro, mão fechada em volta do fuzil."""
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    loft(f"arm.{side}", "tunic_lt", [(sh.lerp(elbow, -0.10) - Vector((s * 0.14, 0.06, 0)), 0.06, 0.08), (sh.lerp(elbow, 0.0) - Vector((s * 0.05, 0.07, 0)), 0.14, 0.165),
                                     (sh.lerp(elbow, 0.20) - Vector((0, 0.02, 0)), 0.185, 0.20), (sh.lerp(elbow, 0.50), 0.165, 0.18),
                                     (sh.lerp(elbow, 1.0), 0.13, 0.14)], sides=8)
    loft(f"forearm.{side}", "tunic_dk", [(elbow.lerp(wrist, -0.27), 0.09, 0.09), (elbow.lerp(wrist, -0.12), 0.165, 0.175),
                                         (elbow.lerp(wrist, 0.22), 0.175, 0.185), (elbow.lerp(wrist, 0.78), 0.125, 0.135)], sides=8)
    loft(f"forearm.{side}", "strap", [(elbow.lerp(wrist, 0.68), 0.125, 0.135), (elbow.lerp(wrist, 0.72), 0.15, 0.16),
                                      (elbow.lerp(wrist, 0.84), 0.145, 0.155), (elbow.lerp(wrist, 0.88), 0.11, 0.12)], sides=8)
    on = BUTT + AXIS * (wrist - BUTT).dot(AXIS) + Vector((s * 0.025, -0.015, 0))        # o punho fechado, o fuzil passa por dentro
    loft(f"forearm.{side}", "skin", [(on - AXIS * 0.125, 0.09, 0.10), (on - AXIS * 0.085, 0.14, 0.15, 0.155),
                                     (on + AXIS * 0.02, 0.15, 0.16, 0.155), (on + AXIS * 0.085, 0.135, 0.145, 0.14),
                                     (on + AXIS * 0.12, 0.085, 0.095)], sides=8, fwd=Y, axis=AXIS)


LENGTH = (TIP - BUTT).length
RUP = (Y - AXIS * AXIS.dot(Y)).normalized()
RSIDE = RUP.cross(AXIS)
RSIDE = RSIDE if RSIDE.x > 0 else -RSIDE


def rp(a, lift=0.0, out=0.0):
    """A point of the rifle: `a` metres from the butt along it, `lift` above its line, `out` to the bearer's left."""
    return BUTT + AXIS * a + RUP * lift + RSIDE * out


def rifle():
    """Fuzil de ferrolho numa linha só: coronha que desce e afina até o punho, telha de madeira até a boca, culatra e
    cano de aço por cima, alavanca do ferrolho, guarda e baioneta em losango que afina até a ponta."""
    kw = {"side": X, "fwd": Y, "axis": AXIS}
    loft("forearm.L", "wood", [(rp(0.0, -0.075), 0.06, 0.12, 0.13), (rp(0.045, -0.075), 0.085, 0.155, 0.165),
                               (rp(0.42, -0.03), 0.08, 0.11, 0.12), (rp(0.62, -0.01), 0.075, 0.08, 0.095),
                               (rp(0.88, -0.02), 0.095, 0.07, 0.11), (rp(1.64, -0.02), 0.085, 0.06, 0.095),
                               (rp(1.70, -0.02), 0.055, 0.035, 0.06)], sides=6, **kw)
    loft("forearm.L", "steel", [(rp(0.66, 0.07), 0.04, 0.03), (rp(0.72, 0.085), 0.08, 0.08, 0.07), (rp(1.04, 0.085), 0.08, 0.08, 0.07),
                                (rp(1.10, 0.08), 0.06, 0.06), (rp(1.76, 0.065), 0.052, 0.052), (rp(1.79, 0.065), 0.035, 0.035)],
         sides=6, **kw)
    # alavanca do ferrolho: sai para a direita e desce, com a bola na ponta
    loft("forearm.L", "steel", [(rp(0.94, 0.10, -0.03), 0.035, 0.035), (rp(0.95, 0.08, -0.16), 0.035, 0.035),
                                (rp(0.955, 0.04, -0.205), 0.06, 0.06), (rp(0.96, -0.01, -0.235), 0.03, 0.03)], sides=5, side=Z, fwd=Y)
    loft("forearm.L", "steel", [(rp(1.44, -0.02), 0.085, 0.06, 0.095), (rp(1.46, -0.02), 0.11, 0.09, 0.12),
                                (rp(1.54, -0.02), 0.11, 0.09, 0.12), (rp(1.56, -0.02), 0.085, 0.06, 0.095)], sides=6, **kw)   # braçadeira
    # guarda da baioneta (aço escuro), depois a lâmina clara: larga logo depois da guarda, afina reta até a ponta
    loft("forearm.L", "helmet_dk", [(rp(1.715, 0.0), 0.045, 0.15, 0.17), (rp(1.73, 0.0), 0.06, 0.18, 0.20),
                                    (rp(1.765, 0.0), 0.06, 0.18, 0.20), (rp(1.78, 0.0), 0.045, 0.15, 0.17)], sides=4, shape="rect", **kw)
    loft("forearm.L", "blade", [(rp(1.77, 0.0), 0.075, 0.13), (rp(2.10, 0.0), 0.045, 0.075),
                                (rp(LENGTH - 0.01, 0.0), 0.008, 0.012)], sides=4, shape="point", **kw)


def make():
    head()
    torso()
    coat()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("hfoo", "biped", PALETTE, make, joints())
