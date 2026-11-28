"""Gryphon Rider (h016, familia mounted_flyer): grifo de cabeca de aguia e corpo de leao, piloto de aviador com martelo de tempestade (arremessado).

    blender -b --factory-startup -P tools/blender/units/h016.py -- <out.glb>

Montaria na escala da prancha (x1.5); piloto ~36 % da altura (assento -> capacete); martelo de cabeça exagerada no punho
direito, à frente do piloto e longe das asas
(asas abertas para os lados e varridas para tras, cada uma uma superficie continua presa ao ombro).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "tan": 0xC99A5B, "tan_dk": 0x9A6E3C, "cream": 0xF2E6D0, "ivory": 0xF4E7BE, "ivory_dk": 0xE3CB8C, "beak": 0xE0A920, "eye": 0xFFD020,
    "red": 0x84321E, "russet": 0xA84B2A, "umber": 0x56261E, "dark": 0x2E2C38, "jacket": 0x30303C, "pants": 0x6A7690, "boot": 0x2A2526,
    "helmet": 0x6B4430, "gold": 0xD9A82E, "steel": 0x8795AD, "copper": 0xB8703F, "skin": 0xD9A890, "strap": 0x7A4B2D,
    "cyan": 0x2FE3F2,        # faces carregadas do martelo: o acento saturado no alto
}


# Montaria na escala da prancha (x S); piloto menor (x R) sentado no dorso, arma exagerada (coordenadas locais do piloto).
S, R = 1.5, 1.17      # playtest alpha-19: piloto 1,3x maior (era 0,9: "humanoide muito pequeno")
MOUNT = {"k": S, "piv": (0.0, 0.0, 0.0), "org": (0.0, 0.0, 0.0)}
RIDER = {"k": R, "piv": (0.0, 1.25, 0.0), "org": (0.0, 1.25 * S, 0.0)}
XF = dict(MOUNT)


def use(xf):
    XF.update(xf)


def T(p, xf=None):
    xf = xf or XF
    return tuple(o + xf["k"] * (c - v) for c, v, o in zip(p, xf["piv"], xf["org"]))


def rad(r):
    return tuple(v * XF["k"] for v in r)


def fr(bone, tone, a, b, ra, rb, sides=8):
    ra, rb = (ra, ra) if isinstance(ra, float) else ra, (rb, rb) if isinstance(rb, float) else rb
    H.frustum(bone, tone, T(a), T(b), rad(ra), rad(rb), sides)


def chain(bones, tone, pts, radii):
    H.chain(bones, tone, [T(p) for p in pts], [rad(r) for r in radii])


def panel(bone, tone, pts, thickness):
    return H.panel(bone, tone, [T(p) for p in pts], thickness=thickness * XF["k"])


def torso():
    fr("spine.1", "tan", (0, 0.95, -0.9), (0, 0.95, -0.1), (0.4, 0.4), (0.52, 0.5))
    fr("spine.2", "tan", (0, 0.95, -0.15), (0, 1.0, 0.62), (0.52, 0.5), (0.5, 0.54))
    fr("spine.2", "cream", (0, 0.88, 0.4), (0, 1.1, 0.88), (0.34, 0.38), (0.3, 0.3))
    fr("spine.1", "tan_dk", (0, 1.3, -0.7), (0, 1.36, -0.1), (0.2, 0.06), (0.22, 0.06), sides=4)


def neck_head():
    fr("neck.1", "ivory_dk", (0, 1.05, 0.6), (0, 1.4, 0.85), (0.38, 0.36), (0.32, 0.32))
    fr("neck.1", "cream", (0, 0.85, 0.82), (0, 1.4, 1.0), (0.3, 0.2), (0.22, 0.14))
    fr("neck.2", "ivory_dk", (0, 1.35, 0.8), (0, 1.74, 0.98), (0.32, 0.32), (0.28, 0.28))
    fr("head", "ivory", (0, 1.72, 0.9), (0, 1.74, 1.3), (0.29, 0.29), (0.23, 0.25))
    fr("head", "tan_dk", (0, 1.88, 0.95), (0, 1.9, 1.35), (0.2, 0.06), (0.16, 0.06), sides=4)
    chain("head", "beak", [(0, 1.74, 1.22), (0, 1.7, 1.5), (0, 1.54, 1.68), (0, 1.38, 1.65)],
            [(0.15, 0.16), (0.12, 0.14), (0.07, 0.08), (0.02, 0.02)])
    for s in (-1, 1):
        fr("head", "eye", (s * 0.2, 1.8, 1.2), (s * 0.27, 1.8, 1.3), (0.06, 0.05), (0.04, 0.04), sides=6)
        fr("head", "ivory", (s * 0.16, 1.95, 0.95), (s * 0.24, 2.18, 0.85), (0.06, 0.05), (0.01, 0.01), sides=4)


def legs():
    for s, f, h in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z, thigh in ((f, 0.47, 0.22), (h, -0.47, 0.27)):
            x = s * 0.34
            fr(f"{tag}.upper", "tan", (x, 1.08, z), (x + s * 0.02, 0.55, z + 0.03), (thigh, thigh + 0.02), (0.13, 0.14))
            fr(f"{tag}.lower", "tan_dk", (x + s * 0.02, 0.58, z + 0.03), (x + s * 0.02, 0.16, z + 0.03), (0.14, 0.14), (0.09, 0.1))
            fr(f"{tag}.lower", "tan_dk", (x + s * 0.02, 0.18, z + 0.03), (x + s * 0.02, 0.04, z + 0.2), (0.1, 0.1), (0.15, 0.07))
            fr(f"{tag}.lower", "beak", (x + s * 0.02, 0.06, z + 0.2), (x + s * 0.02, 0.0, z + 0.4), (0.12, 0.03), (0.07, 0.01), sides=6)


TAIL = [(0, 0.98, -0.75), (0, 0.95, -1.15), (0, 0.92, -1.55), (0, 0.9, -1.95)]


def tail():
    chain(("tail.1", "tail.2", "tail.3"), "tan", TAIL, [(0.2, 0.2), (0.14, 0.14), (0.1, 0.1), (0.07, 0.07)])
    fr("tail.3", "beak", (0, 0.9, -1.9), (0, 0.9, -2.35), (0.12, 0.05), (0.01, 0.01), sides=4)


# asa (lado +x): borda de ataque arqueada SH -> WR -> TIP, penas em camadas esculpidas de águia
SH, WR, TIP = (0.5, 1.5, 0.1), (1.3, 2.6, -0.1), (2.5, 3.3, -0.9)
LEAD_ARC = [
    (0.48, 1.48, 0.08), (0.86, 2.10, 0.06), (1.30, 2.64, -0.05),
    (1.74, 3.02, -0.28), (2.18, 3.24, -0.58), (2.56, 3.26, -0.94),
]
LEAD_RAD = [(0.18, 0.16), (0.15, 0.14), (0.13, 0.11), (0.10, 0.09), (0.07, 0.06), (0.03, 0.025)]


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def _sample_poly(pts, t):
    u = min(max(t, 0.0), 1.0) * (len(pts) - 1)
    i = min(int(u), len(pts) - 2)
    return lerp(pts[i], pts[i + 1], u - i)


def _wing_weight(p, up, low):
    w = min(max((abs(p[0]) / S - 0.92) / 0.42, 0.0), 1.0)
    return {low: w, up: 1.0 - w}


def _feather_blade(up, low, tone, pts, widths, thicks, s):
    """Pena esculpida em seção losangular/aerofólio (nervura central marcada, bordas afiadas) orientada no plano da asa."""
    import bmesh
    from mathutils import Vector

    bpts = [H.to_blender(T(flip(p, s))) for p in pts]
    wing_up = H.to_blender(flip((-0.38, 0.84, 0.38), s)).normalized()
    bm = bmesh.new()
    rings = []
    for i, c in enumerate(bpts):
        d = (bpts[min(i + 1, len(bpts) - 1)] - bpts[max(i - 1, 0)]).normalized()
        side = d.cross(wing_up)
        side = side.normalized() if side.length > 1e-4 else Vector((0, 1, 0))
        norm = side.cross(d).normalized()
        w, th = widths[i] * XF["k"], thicks[i] * XF["k"]
        rings.append([bm.verts.new(c + side * w), bm.verts.new(c + norm * th),
                      bm.verts.new(c - side * w), bm.verts.new(c - norm * th * 0.65)])
    for r0, r1 in zip(rings, rings[1:]):
        for k in range(4):
            nk = (k + 1) % 4
            bm.faces.new((r0[k], r0[nk], r1[nk], r1[k]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = H._piece(bm, up, tone)
    H.soft(obj, lambda p, up=up, low=low: _wing_weight(p, up, low))
    return obj


def _wing_coverts(s, up, low):
    """Camadas de penas coberteiras (ombro, médias e faixa creme) acompanhando o arco da borda de ataque."""
    # núcleo fino interno para vedar a base entre as raízes das penas
    core = [flip(p, s) for p in ((0.50, 1.48, 0.02), (1.30, 2.58, -0.10), (2.25, 3.16, -0.68),
                                 (1.90, 2.52, -1.20), (1.15, 2.02, -0.78), (0.48, 1.32, -0.48))]
    H.soft(panel(up, "umber", core, 0.045), lambda p, up=up, low=low: _wing_weight(p, up, low))
    # 9 coberteiras de ombro (russet/red) bem cheias ao longo da borda de ataque
    for i in range(9):
        t = 0.03 + 0.68 * i / 8
        r = _sample_poly(LEAD_ARC, t)
        chord = 0.34 + 0.22 * math.sin(math.pi * (t / 0.72))
        sweep = (-0.06 + 0.14 * t, -0.20 - 0.10 * t, -chord)
        m = (r[0] + sweep[0] * 0.55, r[1] + sweep[1] * 0.5 + 0.07, r[2] + sweep[2] * 0.5)
        e = (r[0] + sweep[0], r[1] + sweep[1] + 0.02, r[2] + sweep[2])
        _feather_blade(up, low, "russet" if i % 2 == 0 else "red", [r, m, e],
                       (0.11, 0.13, 0.05), (0.045, 0.036, 0.012), s)
    # 11 coberteiras médias (red/umber) sobrepostas
    for i in range(11):
        t = 0.05 + 0.78 * i / 10
        r = _sample_poly(LEAD_ARC, t)
        chord = 0.52 + 0.34 * math.sin(math.pi * (t / 0.86))
        sweep = (-0.02 + 0.22 * t, -0.34 - 0.14 * t, -chord)
        b = (r[0] + sweep[0] * 0.18, r[1] + sweep[1] * 0.15 + 0.02, r[2] + sweep[2] * 0.18)
        m = (r[0] + sweep[0] * 0.62, r[1] + sweep[1] * 0.58 + 0.06, r[2] + sweep[2] * 0.62)
        e = (r[0] + sweep[0], r[1] + sweep[1], r[2] + sweep[2])
        _feather_blade(up, low, "red" if i % 2 == 0 else "umber", [b, m, e],
                       (0.11, 0.125, 0.045), (0.038, 0.030, 0.010), s)
    # 11 grandes coberteiras em faixa creme arqueada (assinatura visual do grifo)
    for i in range(11):
        t = 0.06 + 0.80 * i / 10
        r = _sample_poly(LEAD_ARC, t)
        chord = 0.68 + 0.42 * math.sin(math.pi * (t / 0.88))
        sweep = (0.02 + 0.28 * t, -0.44 - 0.18 * t, -chord)
        b = (r[0] + sweep[0] * 0.34, r[1] + sweep[1] * 0.32 + 0.02, r[2] + sweep[2] * 0.34)
        m = (r[0] + sweep[0] * 0.72, r[1] + sweep[1] * 0.68 + 0.04, r[2] + sweep[2] * 0.72)
        e = (r[0] + sweep[0], r[1] + sweep[1], r[2] + sweep[2])
        _feather_blade(up, low, "cream" if i % 2 == 0 else "ivory", [b, m, e],
                       (0.10, 0.115, 0.04), (0.030, 0.024, 0.009), s)


def _wing_flight_feathers(s, up, low):
    """Rêmiges secundárias (asa interna) e primárias longas abertas em leque (pontas de águia)."""
    # 9 rêmiges secundárias (asa interna: bem sobrepostas e cheias, borda de fuga recortada em arco)
    for i in range(9):
        u = i / 8
        t = 0.04 + 0.44 * u
        r = _sample_poly(LEAD_ARC, t)
        length = 0.92 + 0.44 * math.sin(math.pi * (0.25 + 0.75 * u))
        dx, dy, dz = -0.06 + 0.22 * u, -0.52 - 0.30 * u, -length
        b = (r[0] + dx * 0.22, r[1] + dy * 0.20 - 0.015, r[2] + dz * 0.22)
        m = (r[0] + dx * 0.66, r[1] + dy * 0.62 + 0.02, r[2] + dz * 0.66)
        e = (r[0] + dx, r[1] + dy, r[2] + dz)
        _feather_blade(up, low, "dark" if i % 2 == 0 else "umber", [b, m, e],
                       (0.145, 0.155, 0.075), (0.032, 0.026, 0.008), s)
    # 9 rêmiges primárias longas: internas fechadas e sobrepostas, 5 pontas externas abertas em dedos de águia
    for i in range(9):
        u = i / 8
        t = 0.48 + 0.52 * u
        r = _sample_poly(LEAD_ARC, t)
        length = 1.48 - 0.22 * (u ** 1.4) + 0.16 * math.sin(math.pi * u)
        ang = 0.18 + 0.90 * (u ** 1.15)
        dx = length * math.sin(ang) * 0.78
        dz = -length * math.cos(ang) * 0.96
        dy = (-0.82 * (1.0 - u) + 0.22 * u) * (length / 1.35)
        b = (r[0] + dx * 0.12, r[1] + dy * 0.10 - 0.01, r[2] + dz * 0.12)
        m = (r[0] + dx * 0.58, r[1] + dy * 0.52 + 0.04, r[2] + dz * 0.58)
        e = (r[0] + dx, r[1] + dy + 0.10 * u, r[2] + dz)
        w_base = 0.145 - 0.035 * u
        w_mid = 0.145 - 0.055 * u
        w_tip = 0.055 if u < 0.42 else 0.018
        _feather_blade(up, low, "dark" if i >= 2 else "umber", [b, m, e],
                       (w_base, w_mid, w_tip), (0.030, 0.022, 0.008), s)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    arc = [flip(p, s) for p in LEAD_ARC]
    for i in range(len(arc) - 1):
        bone = up if i < 2 else low
        fr(bone, "umber" if i < 3 else "dark", arc[i], arc[i + 1], LEAD_RAD[i], LEAD_RAD[i + 1], sides=8)
    # álula (pena do polegar na curva do punho)
    wr = LEAD_ARC[2]
    _feather_blade(up, low, "dark", [wr, (wr[0] + 0.18, wr[1] + 0.16, wr[2] + 0.06),
                                     (wr[0] + 0.36, wr[1] + 0.20, wr[2] - 0.16)],
                   (0.06, 0.07, 0.02), (0.025, 0.02, 0.008), s)
    _wing_coverts(s, up, low)
    _wing_flight_feathers(s, up, low)


def rider_body():
    fr("rider.spine", "pants", (0, 1.25, 0.0), (0, 1.7, 0.0), (0.4, 0.34), (0.38, 0.3))
    fr("rider.spine", "jacket", (0, 1.65, 0.0), (0, 2.52, 0.0), (0.38, 0.3), (0.52, 0.34))
    fr("rider.spine", "strap", (0.28, 2.4, -0.3), (-0.28, 1.8, -0.32), (0.06, 0.04), (0.06, 0.04), sides=4)
    fr("rider.spine", "strap", (-0.28, 2.4, -0.3), (0.28, 1.8, -0.32), (0.06, 0.04), (0.06, 0.04), sides=4)
    fr("rider.spine", "cream", (0, 2.46, 0.0), (0, 2.66, 0.02), (0.4, 0.34), (0.3, 0.28))
    fr("rider.head", "skin", (0, 2.62, 0.02), (0, 2.95, 0.04), (0.28, 0.28), (0.3, 0.3))
    fr("rider.head", "cream", (0, 2.66, 0.2), (0, 2.9, 0.3), (0.2, 0.08), (0.12, 0.06), sides=6)
    fr("rider.head", "helmet", (0, 2.86, 0.02), (0, 3.22, 0.02), (0.34, 0.33), (0.22, 0.22))
    fr("rider.head", "gold", (0, 2.9, 0.04), (0, 3.0, 0.04), (0.36, 0.35), (0.36, 0.35))
    for s in (-1, 1):
        fr("rider.head", "steel", (s * 0.12, 2.95, 0.3), (s * 0.12, 2.95, 0.4), (0.1, 0.1), (0.1, 0.1), sides=6)


def rider_legs():
    for s in (-1, 1):
        fr("spine.2", "pants", (s * 0.26, 1.5, 0.0), (s * 0.62, 1.3, 0.38), (0.2, 0.22), (0.16, 0.16), sides=6)
        fr("spine.2", "pants", (s * 0.62, 1.32, 0.38), (s * 0.7, 0.9, 0.3), (0.17, 0.17), (0.13, 0.13), sides=6)
        fr("spine.2", "boot", (s * 0.7, 0.95, 0.3), (s * 0.72, 0.65, 0.4), (0.12, 0.13), (0.17, 0.12), sides=6)


# braço direito (x-): cotovelo junto ao corpo, antebraço à frente, martelo de tempestade em pé no punho, ao lado do
# pescoço do grifo e longe das asas; os OSSOS seguem as peças (ombro -> cotovelo -> punho): declarados pendurados com o
# braço modelado erguido, todo clipe levava a arma para trás
SH_R, EL_R, WR_R = (-0.55, 2.4, 0.0), (-0.8, 1.95, 0.06), (-0.84, 2.02, 0.56)
SH_L, EL_L, WR_L = (0.55, 2.4, 0.0), (0.72, 1.95, 0.22), (0.47, 1.54, 0.58)
HEAD_Y = 1.3            # do punho ao centro da cabeça do martelo (coordenadas do piloto)
HAMMER = "hammer"       # osso próprio: o martelo é arremessado (hand_unit._thrown) e é o projétil (projectiles.py, own)


def arms():
    fr("rider.arm.R", "jacket", SH_R, EL_R, (0.27, 0.26), (0.21, 0.21), sides=6)
    fr("rider.forearm.R", "jacket", EL_R, lerp(EL_R, WR_R, 0.7), (0.22, 0.22), (0.2, 0.2), sides=6)
    fr("rider.forearm.R", "boot", lerp(EL_R, WR_R, 0.6), lerp(EL_R, WR_R, 1.25), (0.2, 0.2), (0.17, 0.17), sides=6)
    fr("rider.arm.L", "jacket", SH_L, EL_L, (0.27, 0.26), (0.21, 0.21), sides=6)
    fr("rider.forearm.L", "jacket", EL_L, lerp(EL_L, WR_L, 0.75), (0.22, 0.22), (0.2, 0.2), sides=6)
    fr("rider.forearm.L", "boot", lerp(EL_L, WR_L, 0.7), WR_L, (0.18, 0.18), (0.15, 0.15), sides=6)


def hammer():
    """Martelo de tempestade (Charged Hammer / Blunt Force Trauma): cabo curto, cabeça de marreta exagerada (é ela que
    voa: tem de ler a 20 pixels), faces ciano carregadas, cintas douradas."""
    x, y, z = WR_R
    top = y + HEAD_Y
    fr(HAMMER, "strap", (x, y - 0.3, z), (x, top - 0.2, z), (0.1, 0.1), (0.1, 0.1), sides=6)          # cabo
    fr(HAMMER, "gold", (x, y - 0.38, z), (x, y - 0.26, z), (0.13, 0.13), (0.13, 0.13), sides=6)           # pomo
    fr(HAMMER, "steel", (x, top, z - 0.5), (x, top, z + 0.5), (0.36, 0.36), (0.36, 0.36), sides=4)          # cabeça: bloco ao longo do tiro
    for s in (-1, 1):
        fr(HAMMER, "gold", (x, top, z + s * 0.24), (x, top, z + s * 0.36), (0.4, 0.4), (0.4, 0.4), sides=4)      # cintas
        fr(HAMMER, "cyan", (x, top, z + s * 0.48), (x, top, z + s * 0.62), (0.32, 0.32), (0.22, 0.22), sides=4)     # faces carregadas
    fr(HAMMER, "cyan", (x, top + 0.32, z), (x, top + 0.56, z), (0.12, 0.12), (0.02, 0.02), sides=4)          # centelha no topo


def make():
    use(MOUNT)
    torso()
    neck_head()
    legs()
    tail()
    wing(1, 1)
    wing(-1, 2)
    use(RIDER)
    rider_body()
    rider_legs()
    arms()
    hammer()


def joints():
    m = {"spine.1": ((0, 0.95, -0.7), (0, 1.0, 0.0)), "spine.2": ((0, 1.0, 0.0), (0, 1.0, 0.6)),
         "neck.1": ((0, 1.05, 0.6), (0, 1.4, 0.85)), "neck.2": ((0, 1.4, 0.85), (0, 1.74, 0.98)),
         "head": ((0, 1.74, 0.98), (0, 1.74, 1.6))}
    r = {"rider.spine": ((0, 1.25, 0.0), (0, 2.5, 0.0)), "rider.head": ((0, 2.5, 0.0), (0, 3.2, 0.0)),
         "rider.arm.R": (SH_R, EL_R), "rider.forearm.R": (EL_R, WR_R),
         "rider.arm.L": (SH_L, EL_L), "rider.forearm.L": (EL_L, WR_L)}
    for i in range(3):
        m[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 1), (-1, 2)):
        m[f"wing{n}.upper"] = (flip(SH, s), flip((SH[0] + 0.9, SH[1] + 0.35, SH[2] - 0.14), s))
        m[f"wing{n}.lower"] = (flip(WR, s), flip((WR[0] + 0.9, WR[1] - 0.22, WR[2] - 0.35), s))
    out = {k: tuple(T(p, MOUNT) for p in v) for k, v in m.items()}
    out.update({k: tuple(T(p, RIDER) for p in v) for k, v in r.items()})
    return out


# o martelo é arremessado: osso próprio no punho direito, some no contato e volta no fim do clipe (hand_unit._thrown)
GRIP = (T(WR_R, RIDER), T((WR_R[0], WR_R[1] + 0.5, WR_R[2]), RIDER))
THROW = [(HAMMER, "rider.forearm.R", *GRIP)]
H.build("h016", "mounted_flyer", PALETTE, make, joints(), extras=THROW, thrown=HAMMER, hand=f"R:0.00,0.00,{HEAD_Y * R:.2f};L:still")
