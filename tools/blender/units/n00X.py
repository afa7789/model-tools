"""Naga Royal Guard (n00X), naga family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n00X.py OUT_ID=n00X-v2 tools/blender/hand_review.sh n00X naga

Skeleton, joints, pose constants and the H.build line are the original's (tools/blender/units/n00X.py), unchanged.
The upgrade of the Naga Guardian (tools/v2/units/n002.py) in the same construction: the serpent is ONE skin swept
from the waist down the leaning column, round the bend and along the tail, blended between root, spine and the six
tail bones, with the same sculpted reptile skull, layered pauldrons and constructed elbows. What the senior form keeps
of its own: jade scales with a banded gold belly, gold armour (guard helm with a nasal, pauldrons, back plate), the
lime fan crest behind the head, the dorsal fins, the cream tabard with its cross, the wheel on the left shoulder, no
shield, and the broad gold glaive on a dark shaft.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # verde-jade (o petróleo sumia no disco azul); topo = ouro das ombreiras + leque lima
    "scale": 0x2F8A58, "scale_lt": 0x48A86C, "scale_dk": 0x236E48, "gold": 0xE8B83C, "gold_dk": 0xB88A2A,
    "fin": 0xB4F03C, "fin_dk": 0x74B82E, "ring": 0x4E7A52, "shaft": 0x5A3620, "blade": 0xFFDC64, "ochre": 0xA87826, "ochre_dk": 0x8A6020,
    "eye": 0xFFD23C, "gem": 0x3CE0A8, "fang": 0xF1E3B5, "tabard": 0xF4E8C4,
}
SCALE = ("scale_lt", "scale", "scale_dk")
GOLD = ("gold", "gold", "gold_dk")

CX = 0.0                        # z da base da coluna


def cz(y):
    """z do eixo do corpo na altura y: a coluna se inclina para trás até o peito (perfil em S)."""
    return -min(max(y - 0.5, 0.0), 1.2) * 0.33

SH_Y, EL_Y, WR_Y = 1.66, 1.10, 0.62
TAIL_Z = [CX, -0.18, -0.36, -0.54, -0.7, -0.82, -0.9]       # cauda mais curta e mais reta: fica dentro do disco
TAIL_X = [0, 0, 0.0, 0.03, 0.08, 0.16, 0.26]
TAIL_Y = [0.28, 0.25, 0.22, 0.19, 0.16, 0.13, 0.09]
TAIL_R = [0.33, 0.3, 0.27, 0.23, 0.19, 0.15, 0.09]           # p3b r2: afina de verdade, um cone que flui (eram caixas iguais)
SZ, EZ = -0.3, -0.12            # z do ombro e do cotovelo
R_EL, R_WR = (-0.63, 1.08, -0.12), (-0.653, 0.655, 0.165)
GL_BASE, GL_TIP = Vector((-0.803, 1.140, -0.789)), Vector((-0.492, 0.132, 1.193))       # a haste passa pelo punho direito
GL_DIR = (GL_TIP - GL_BASE).normalized()

# the serpent's section: 13 points, three narrow edges for the belly scutes (a 56 degree strip: from the side and
# from above the body is jade, the gold belly shows from the front) and ten for flank and back
RING = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (62, 81, 99, 118, 146, 176, 206, 236, 270, 304, 334, 4, 34)]
VENTRAL = (0, 1, 2)
HEAVY = 1.22                # the senior serpent is thicker than the bones' own radii


# ---------------------------------------------------------------------------------------------------------------------
# the serpent: one swept skin
# ---------------------------------------------------------------------------------------------------------------------
def tail_at(t):
    """(centre, radius) of the tail t bones along it (0 at the bend, 6 at the last joint): a Catmull-Rom curve
    through the joints the clips turn it on, lying on the ground."""
    t = min(max(t, 0.0), 6.0)
    i = min(int(t), 5)
    f = t - i
    xz = [Vector((TAIL_X[k], TAIL_Z[k])) for k in range(7)]
    p0, p1, p2, p3 = xz[max(i - 1, 0)], xz[i], xz[i + 1], xz[min(i + 2, 6)]
    c = 0.5 * ((2 * p1) + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
    r = (TAIL_R[i] + (TAIL_R[i + 1] - TAIL_R[i]) * f) * HEAVY
    return Vector((c.x, r * 0.95, c.y)), r


def tail_weights(t):
    k = min(int(t), 5)
    f = t - k
    if f < 0.25 and k > 0:
        return {f"tail.{k}": 0.5 - 2 * f, f"tail.{k + 1}": 0.5 + 2 * f}
    if f > 0.75 and k < 5:
        return {f"tail.{k + 1}": 1.5 - 2 * f, f"tail.{k + 2}": 2 * f - 0.5}
    return {f"tail.{k + 1}": 1.0}


# y, half width, depth to the belly, depth to the back: broad hips, a drawn-in waist, then the chest takes over
COLUMN = ((1.4, 0.33, 0.28, 0.27), (1.2, 0.31, 0.27, 0.26), (1.0, 0.3, 0.27, 0.25), (0.8, 0.34, 0.3, 0.28),
          (0.6, 0.39, 0.33, 0.31))


def serpent_path():
    """Waist -> tail tip: (sections, belly directions, weights) for S.sweep."""
    front, up = Vector((0, 0, 1)), Vector((0, 1, 0))
    secs, fronts, weights = [], [], []

    def add(c, belly, w, f, b, wt):
        secs.append((Vector(c), w, f, b))
        fronts.append(belly)
        weights.append(wt)

    for y, w, f, b in COLUMN:
        k = min(max((y - 0.55) / 0.4, 0.0), 1.0)
        add((0, y, cz(y)), front, w, f, b, {"spine": 1.0} if k >= 1 else {"root": 1.0} if k <= 0 else {"spine": k, "root": 1 - k})
    # the bend: the column leans into the tail, its belly turning from the front to the ground
    for c, turn, wt in (((0, 0.43, 0.01), 0.3, {"root": 1.0}), ((0, 0.34, -0.05), 0.65, {"root": 0.6, "tail.1": 0.4})):
        add(c, (front * (1 - turn) - up * turn).normalized(), 0.39, 0.34, 0.32, wt)
    for t in (0.8, 1.2, 1.6, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0):
        c, r = tail_at(t)
        add(c, -up, r, r, r, tail_weights(min(t, 5.99)))
    c, _ = tail_at(6.0)
    d = (c - tail_at(5.8)[0]).normalized()
    add(c + d * 0.14, -up, 0.0, 0.0, 0.0, {"tail.6": 1.0})
    return secs, fronts, weights


def tooth(bone, tone, at, along, height, half=0.1, reach=0.17):
    """One fin of the dorsal row: a swept-back wedge standing on the point `at`, its foot sunk in the skin."""
    side = S.Y.cross(along).normalized()
    foot = at - S.Y * 0.06
    S.hull(bone, tone, [foot - along * reach, foot + along * reach, foot - side * half, foot + side * half,
                        at + S.Y * height + along * (reach + height * 0.45)])


def serpent():
    secs, fronts, weights = serpent_path()
    S.sweep("root", SCALE, secs, fronts=fronts, outline=RING, weights=weights,
            paint=lambda k, i: ("ochre", "ochre_dk")[k % 2] if i in VENTRAL else None)     # banded gold belly
    for i, h in ((2, 0.36), (3, 0.32), (4, 0.27), (5, 0.21)):       # dorsal fins, each rigid on the middle of one tail bone
        c, r = tail_at(i - 0.5)
        d = (tail_at(i - 0.4)[0] - tail_at(i - 0.6)[0]).normalized()
        tooth(f"tail.{i}", "fin_dk", Vector((c.x, c.y + r, c.z)), d, h, half=0.05 + r * 0.3)
    # the fluke: a flat two-lobed lime fin lying on the ground past the tail's point (the match camera sees it in plan)
    tip, _ = tail_at(6.0)
    e = tip - tail_at(5.8)[0]
    e = Vector((e.x, 0, e.z)).normalized()
    fluke = [(-0.08, -0.12), (-0.17, 0.12), (-0.34, 0.46), (-0.1, 0.33), (0.0, 0.4), (0.1, 0.33), (0.34, 0.46), (0.17, 0.12),
             (0.08, -0.12)]
    S.profile("tail.6", "fin", fluke, 0.1, origin=(tip.x, 0.1, tip.z), u=Vector((e.z, 0, -e.x)), v=e)


# ---------------------------------------------------------------------------------------------------------------------
# the guard
# ---------------------------------------------------------------------------------------------------------------------
def P(x, y, dz=0.0):
    return (x, y, cz(y) + dz)


def blade(bone, tone, rows, lean, half=0.17):
    """A serrated crest blade (n002's): rows of (y, z of the base on the body's midline, height); each section is a
    wedge `half` wide at its base, its edge `height` along `lean`. One closed piece."""
    lean = Vector(lean).normalized()
    rings = []
    for y, z, h in rows:
        base = Vector((0, y, z))
        k = half * (0.55 + 0.45 * min(h / 0.4, 1.0))
        rings.append([base - S.X * k, base + S.X * k, base + lean * h])
    return S.skin(bone, tone, rings)


def torso():
    rows = ((1.12, 0.3, 0.26, 0.25), (1.34, 0.4, 0.31, 0.29), (1.56, 0.51, 0.35, 0.32), (1.72, 0.57, 0.33, 0.32),
            (1.85, 0.41, 0.27, 0.27), (1.94, 0.23, 0.2, 0.2))
    S.loft("spine", SCALE, [(P(0, y), w, f, b) for y, w, f, b in rows], sides=10, side=S.X, front=S.Z)
    # the cuirass: a dark gold breastplate that ends in a point over the belly, and a bright back plate
    chest = ((1.22, 0.1, 0.2), (1.38, 0.38, 0.3), (1.58, 0.53, 0.34), (1.76, 0.58, 0.3), (1.88, 0.36, 0.21))
    S.loft("spine", "ochre", [(P(0, y, 0.12), w, f, 0.12) for y, w, f in chest], sides=8, side=S.X, front=S.Z)
    back = ((1.56, 0.3, 0.2), (1.66, 0.5, 0.25), (1.78, 0.54, 0.26), (1.89, 0.34, 0.19))
    S.loft("spine", ("ochre", "ochre", "ochre_dk"), [(P(0, y, -0.12), w, 0.12, b) for y, w, b in back], sides=8, side=S.X, front=S.Z)
    # the guard's tabard: a cream shield-shaped plate over breastplate and belly, a jade cross on it
    cloth = [(-0.26, 1.62), (0.26, 1.62), (0.24, 1.2), (0.0, 0.98), (-0.24, 1.2)]
    S.profile("spine", "tabard", cloth, 0.12, origin=(0, 0, 0.05), u=S.X, v=S.Y)
    plus = [(-0.06, 1.16), (0.06, 1.16), (0.06, 1.38), (0.19, 1.38), (0.19, 1.5), (0.06, 1.5), (0.06, 1.58), (-0.06, 1.58),
            (-0.06, 1.5), (-0.19, 1.5), (-0.19, 1.38), (-0.06, 1.38)]
    S.profile("spine", "scale_dk", plus, 0.08, origin=(0, 0, 0.1), u=S.X, v=S.Y)
    # the dorsal fin down the back, three spines swept back
    blade("spine", "fin_dk", [(1.9, -0.44, 0.06), (1.82, -0.52, 0.5), (1.72, -0.6, 0.32), (1.6, -0.62, 0.5),
                              (1.48, -0.6, 0.28), (1.36, -0.54, 0.4), (1.26, -0.48, 0.14), (1.16, -0.42, 0.02)],
          (0, 0.5, -0.86))


def fan():
    """The lime fan crest behind the head: ONE membrane with a smooth arc rim in a plane lying 50 degrees back (a half
    disc in plan: the match camera sees its face), the original's size; five darker spines lie inside it as lines."""
    base, tilt = Vector((0, 2.05, -0.2)), math.radians(50)
    normal = Vector((0, math.sin(tilt), math.cos(tilt)))

    def ray(deg):
        a = math.radians(deg)
        return Vector((math.sin(a), math.cos(a) * math.cos(tilt), -math.cos(a) * math.sin(tilt)))

    def edge(deg):
        return 0.9 - 0.1 * abs(deg) / 78

    rim = [base + ray(deg) * edge(deg) for deg in range(-78, 79, 13)]
    S.membrane("head", "fin", base - normal * 0.02, rim, thick=0.08)
    for deg in (-65, -32.5, 0, 32.5, 65):
        d = ray(deg)
        across = normal.cross(d)
        ln = edge(deg) * 0.9
        S.loft("head", "fin_dk", [(base + d * 0.1, 0.07, 0.07), (base + d * ln * 0.6, 0.055, 0.065), (base + d * ln, 0.0, 0.0)],
               sides=4, side=across, front=normal, shape="point")


def head():
    S.loft("head", "scale", [((0, 1.6, cz(1.6)), 0.27, 0.25), ((0, 1.8, -0.3), 0.22, 0.21), ((0, 1.93, -0.12), 0.2, 0.18)],
           sides=8, side=S.X, front=S.Z)
    S.loft("head", "gold_dk", [((0, 1.66, -0.14), 0.16, 0.1), ((0, 1.76, -0.1), 0.18, 0.11), ((0, 1.86, 0.02), 0.14, 0.08)],
           sides=6, side=S.X, front=S.Z)                                                           # throat
    skull = (((0, 1.9, -0.34), 0.13, 0.08, 0.08), ((0, 1.92, -0.18), 0.29, 0.17, 0.18), ((0, 1.93, 0.1), 0.32, 0.16, 0.18),
             ((0, 1.91, 0.3), 0.28, 0.14, 0.15), ((0, 1.87, 0.5), 0.23, 0.12, 0.11), ((0, 1.84, 0.68), 0.19, 0.11, 0.1),
             ((0, 1.82, 0.76), 0.12, 0.06, 0.07))
    S.loft("head", SCALE, skull, sides=8, side=S.X, front=S.Y, axis=S.Z)
    S.loft("head", "gold_dk", [((0, 1.76, -0.06), 0.2, 0.08), ((0, 1.74, 0.3), 0.23, 0.09), ((0, 1.73, 0.58), 0.18, 0.07),
                               ((0, 1.73, 0.7), 0.1, 0.05)], sides=6, side=S.X, front=S.Y, axis=S.Z)      # jaw
    # the guard helm in gold: a low keeled cap over the skull, narrowing to a brow, and a nasal down the snout
    cap = (((0, 1.98, -0.38), 0.1, 0.08, 0.05), ((0, 2.02, -0.22), 0.23, 0.22, 0.06), ((0, 2.03, 0.02), 0.25, 0.25, 0.06),
           ((0, 2.02, 0.22), 0.2, 0.18, 0.05), ((0, 2.0, 0.34), 0.13, 0.09, 0.04))
    keel = [(1.0, 0.0), (0.72, 0.55), (0.0, 1.0), (-0.72, 0.55), (-1.0, 0.0), (-0.6, -1.0), (0.6, -1.0)]
    S.loft("head", GOLD, cap, side=S.X, front=S.Y, axis=S.Z, outline=keel)
    S.loft("head", "gold_dk", [((0, 2.02, 0.28), 0.1, 0.07), ((0, 1.97, 0.44), 0.09, 0.07), ((0, 1.93, 0.56), 0.05, 0.04)],
           sides=4, side=S.X, front=S.Y)
    for s in (-1, 1):
        # the eye: a slanted wedge set in the skull's flank under the helm's brow, not a block on top of it
        S.hull("head", "eye", [(s * 0.2, 2.0, 0.2), (s * 0.33, 1.97, 0.2), (s * 0.31, 1.88, 0.3), (s * 0.27, 1.95, 0.5),
                               (s * 0.17, 1.97, 0.46), (s * 0.2, 1.88, 0.26)])
        S.hull("head", "fang", [(s * 0.17, 1.8, 0.5), (s * 0.08, 1.8, 0.54), (s * 0.13, 1.8, 0.64), (s * 0.12, 1.52, 0.6)])


def pauldron(side, s):
    """Two layered plates over the shoulder: a big domed gold cop and a darker lame under it down the upper arm."""
    up = f"arm.{side}"
    cop = [((s * 0.24, 1.9, SZ), 0.18, 0.07, 0.1), ((s * 0.46, 1.9, SZ), 0.34, 0.17, 0.2), ((s * 0.74, 1.78, SZ), 0.37, 0.14, 0.24),
           ((s * 0.9, 1.62, SZ), 0.27, 0.04, 0.12)]
    S.hull(up, GOLD, S.ring_points(cop, sides=6, axis=S.X * s))
    lame = [((s * 0.56, 1.6, SZ + 0.02), 0.29, 0.1, 0.12), ((s * 0.76, 1.46, SZ + 0.04), 0.23, 0.07, 0.12)]
    S.hull(up, "gold_dk", S.ring_points(lame, sides=6, axis=S.X * s))


def arm(side, s, shoulder, elbow, wrist, fore):
    up, low = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(shoulder), Vector(elbow), Vector(wrist)
    pauldron(side, s)
    S.joint(up, "scale", sh, 0.19, 0.19, grow=1.05)
    S.limb(up, "scale", sh, el, (0.19, 0.2), (0.155, 0.165), swell=1.14, sides=6)
    S.joint(low, "gold_dk", el, 0.16, 0.18, grow=1.1)                                           # couter
    S.limb(low, fore, el, wr, (0.18, 0.19), (0.15, 0.16), swell=1.16, sides=6)


def glaive(base, tip):
    """The gold glaive: a dark shaft, a wide guard and the blade as ONE flat pale plate (its width opens in x,
    so the match camera sees it in plan) with a darker spine down the middle. Pommel and tip are the original's."""
    d = (tip - base).normalized()
    sx = (Vector((1, 0, 0)) - d * d.x).normalized()
    hilt = base.lerp(tip, 0.56)
    S.lathe("forearm.R", "shaft", base, hilt, [(0.115, 0.0), (0.125, 0.5), (0.11, 1.0)], sides=6)
    H.frustum("forearm.R", "gold_dk", base - d * 0.02, base + d * 0.24, (0.16, 0.16), (0.11, 0.11), sides=6)     # contrapeso
    S.loft("forearm.R", "gold_dk", [(hilt - d * 0.1, 0.13, 0.12), (hilt, 0.33, 0.15), (hilt + d * 0.1, 0.33, 0.15),
                                    (hilt + d * 0.18, 0.16, 0.11)], sides=6, side=sx)                             # guarda
    reach = (tip - hilt).length
    half = [(0.15, 0.1), (0.27, 0.2), (0.5, 0.13), (0.32, 0.44), (0.34, reach - 0.42)]     # one bold leaf, one barb pair
    outline = [(-a, b) for a, b in half] + [(0.0, reach)] + half[::-1]
    S.profile("forearm.R", "blade", outline, 0.13, origin=hilt, u=sx, v=d)
    S.loft("forearm.R", "gold", [(hilt + d * 0.14, 0.09, 0.11), (hilt + d * (reach - 0.4), 0.07, 0.1), (hilt + d * (reach - 0.2), 0.0, 0.0)],
           sides=4, side=sx, shape="point")                                                                      # nervura


def arm_right():
    arm("R", -1, (-0.48, 1.64, SZ), R_EL, R_WR, "gold")
    glaive(GL_BASE, GL_TIP)
    S.hull("forearm.R", "scale", S.ball(R_WR, (0.2, 0.17, 0.2), n=12, axis=GL_DIR))             # fist closed on the shaft


def arm_left():
    s = 1
    wr = (s * 0.6, WR_Y, EZ + 0.1)
    arm("L", s, (s * 0.46, 1.62, SZ), (s * 0.6, EL_Y, EZ), wr, "scale")
    S.limb("forearm.L", "gold", (s * 0.6, EL_Y - 0.1, EZ + 0.03), (s * 0.6, WR_Y + 0.12, EZ + 0.09), (0.21, 0.22), (0.18, 0.19),
           swell=1.06, sides=6)                                                                  # braçal
    S.hull("forearm.L", "scale", S.ball((s * 0.6, WR_Y - 0.06, EZ + 0.12), (0.18, 0.19, 0.19), n=12))
    # the wheel on the shoulder: a turned disc with a raised rim and a hub, on the cop's outer face
    S.lathe("arm.L", "ring", (s * 0.8, 1.66, SZ), (s * 0.98, 1.66, SZ),
            [(0.2, 0.0), (0.27, 0.3), (0.27, 0.8), (0.2, 0.86), (0.12, 0.72), (0.1, 1.08), (0.0, 1.1)], sides=10)


def make():
    serpent()
    torso()
    head()
    fan()
    arm_right()
    arm_left()


def joints():
    out = {"spine": ((0, 0.55, cz(0.55)), (0, 1.62, cz(1.62))), "head": ((0, 1.7, cz(1.7)), (0, 2.1, -0.05)),
           "tail.1": ((0, 0.28, CX), (TAIL_X[1], 0.26, TAIL_Z[1]))}
    for i in range(2, 7):
        out[f"tail.{i}"] = ((TAIL_X[i - 1], TAIL_Y[i - 1], TAIL_Z[i - 1]), (TAIL_X[i], TAIL_Y[i], TAIL_Z[i]))
    out["arm.L"] = ((0.48, 1.66, SZ), (0.6, EL_Y, EZ))
    out["forearm.L"] = ((0.6, EL_Y, EZ), (0.6, WR_Y, EZ + 0.1))
    out["arm.R"] = ((-0.48, 1.66, SZ), R_EL)
    out["forearm.R"] = (R_EL, R_WR)
    return out


# a lâmina é a ponta que golpeia (a medida lia o contrapeso, mais alto que o punho no descanso)
H.build("n00X", "naga", PALETTE, make, joints(), hand="R:-0.16,1.03,-0.52")
