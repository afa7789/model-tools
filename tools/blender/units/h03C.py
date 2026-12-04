"""Paladin (h03C, family mounted), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/h03C.py OUT_ID=h03C-v2 tools/blender/hand_review.sh h03C mounted

Same skeleton, pose constants, rider scale and build call as tools/blender/units/h03C.py. Construction: the horse is
one ribcage skin under a gold barding shell (crupper, saddle cloth and peytral in two skins with a dagged flank
plate), an arched neck under a gold crinet, a wedge skull under a chanfron; each leg is a muscle on the pivot, a
built knee / pointed hock, a cannon in a dark wrap and a sloped hoof. The rider is one greatcoat skin with a flared
skirt, olive pauldrons over steel arms with couters, a brimmed steel helmet, the broad cleaver raised ahead on the
original's line and the violet swallow-tailed banner on a pole behind the neck guard.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "horse": 0x7E5230, "horse_dk": 0x5E3C24, "mane": 0x2E2A2C, "muzzle": 0x5A3A26,
    "eye": 0xE0A040, "hoof": 0x302A28, "coat": 0x3F4529, "coat_dk": 0x30351F, "olive": 0x5E6234, "pad": 0xC9A23C,
    "leather": 0x5E4330, "boot": 0x2B2625, "iron": 0x8A8C92, "skin": 0xD0906E,
    "helmet": 0xB4BAC4, "steel": 0x9CA4B2, "bevel": 0xE4E8EE, "steel_dk": 0x4A4E57, "wood": 0x6B4A33, "wrap": 0x3E2C20,
    "gold": 0xDC9C12, "gold_lt": 0xF0C234, "gold_dk": 0x8E5E12,
    "banner": 0x8B2BD6, "band": 0xF2D262,
    # v2: lighter top tones for the hide, the coat and the pauldrons
    "horse_lt": 0x966638, "coat_lt": 0x535B34, "olive_lt": 0x767A44,
}
HIDE = ("horse_lt", "horse", "horse_dk")
GOLD = ("gold_lt", "gold", "gold_dk")
COAT = ("coat_lt", "coat", "coat_dk")
OLIVE = ("olive_lt", "olive", "coat")
STEEL = ("helmet", "iron", "steel_dk")

BACK = 1.26
HIND_Z, FORE_Z = -0.5, 0.52
SEAT = (0.0, 1.22, 0.06)
TOP = 2.46
# papel rider (idle_rider / walk_rider seguram os braços do cavaleiro no descanso): o braço direito é modelado NA POSE,
# arma erguida à frente; rider.arm.R / rider.forearm.R vão ao cotovelo e ao pulso por joints
ELBOW_R, HAND_R = (-0.75, 1.56, -0.02), (-0.7, 1.84, 0.32)
POLE_Z = -0.46       # a haste do estandarte: atrás do guarda-nuca do cavaleiro crescido (RIDER_K), com folga para o aceno da cabeça
RIDER_K = 1.3

MID = 0.97           # the trunk's centre line
# the horse's trunk along z: (z, half width, up, down) about y = MID
TRUNK = S.body([(-0.86, 0.13, 0.16, 0.1), (-0.72, 0.26, 0.29, 0.24), (-0.42, 0.32, 0.32, 0.3), (-0.05, 0.3, 0.29, 0.31),
                (0.3, 0.32, 0.3, 0.37), (0.6, 0.28, 0.29, 0.36), (0.8, 0.16, 0.2, 0.24)], origin=(0, MID, 0), along=Z, side=X, front=Y)
RIBS = [(1, 0.05), (0.86, 0.6), (0.4, 1), (-0.4, 1), (-0.86, 0.6), (-1, 0.05), (-0.85, -0.6), (-0.42, -1), (0.42, -1), (0.85, -0.6)]
CHEST = S.body([(1.22, 0.27, 0.2), (1.5, 0.255, 0.19), (1.74, 0.31, 0.22), (1.9, 0.36, 0.23, 0.21), (2.0, 0.22, 0.17), (2.08, 0.13, 0.13)],
               origin=(0, 0, 0.06))


def neck_w(p):
    w = min(1.0, max(0.0, (p[2] - 0.5) / 0.42))
    return {"spine.2": 1 - w, "head": w}


def parts(made):
    return made if isinstance(made, list) else [made]


def soft(made, weigh):
    for part in parts(made):
        H.soft(part, weigh)


def grown(p):
    """Where a rider's point lies after build(rider=RIDER_K): for what joins the rider to the mount (the reins)."""
    return tuple(c + RIDER_K * (v - c) for v, c in zip(p, SEAT))


def plate(z, w, top, drop):
    """A barding section at z: a shell over the back and down the flanks, flat underneath (inside the horse)."""
    return ((0, MID, z), [(w, -drop), (w * 1.03, 0.0), (w * 0.86, top * 0.62), (w * 0.4, top), (-w * 0.4, top),
                          (-w * 0.86, top * 0.62), (-w * 1.03, 0.0), (-w, -drop)])


def cloth(bone, tone, grid, thick):
    """Cloth through a grid of points (rows of equal length), thickened evenly both ways across x: pieces that share a
    row meet flush (S.sheet solidifies each piece to its own side)."""
    bm = bmesh.new()
    skins = [[[bm.verts.new(S.K((p[0] + k * thick / 2, p[1], p[2]))) for p in row] for row in grid] for k in (-1, 1)]
    for rows, turn in zip(skins, (1, -1)):
        for a, b in zip(rows, rows[1:]):
            for i in range(len(a) - 1):
                bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])[::turn])
    lo, hi = skins
    n, m = len(grid), len(grid[0])
    rim = [(r, 0) for r in range(n)] + [(n - 1, c) for c in range(1, m)] + [(r, m - 1) for r in range(n - 2, -1, -1)] \
        + [(0, c) for c in range(m - 2, 0, -1)]
    for (r0, c0), (r1, c1) in zip(rim, rim[1:] + rim[:1]):
        bm.faces.new((lo[r0][c0], lo[r1][c1], hi[r1][c1], hi[r0][c0]))
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


# the horse --------------------------------------------------------------------------------------------------------
def trunk():
    for bone, ts in (("spine.1", (-0.86, -0.72, -0.42, -0.05, 0.02)), ("spine.2", (-0.05, 0.3, 0.6, 0.8))):
        S.tritone(S.loft(bone, "horse", [TRUNK(t) for t in ts], outline=RIBS, **TRUNK.frame), HIDE)
    # arched neck, deep at the base; the gold crinet lies over its crest and sides, a dark ridge on top
    neck = [((0, 0.98, 0.48), 0.2, 0.3, 0.24), ((0, 1.26, 0.77), 0.15, 0.2, 0.2), ((0, 1.47, 0.97), 0.11, 0.14, 0.14)]
    soft(S.tritone(S.loft("spine.2", "horse", neck, sides=8), HIDE), neck_w)
    crinet = [((0, 1.12, 0.43), 0.225, 0.2, 0.2), ((0, 1.33, 0.73), 0.175, 0.15, 0.17), ((0, 1.52, 0.93), 0.13, 0.1, 0.12)]
    soft(S.tritone(S.loft("spine.2", "gold", crinet, sides=8), GOLD), neck_w)
    ridge = [((0, 1.27, 0.33), 0.05, 0.03), ((0, 1.36, 0.47), 0.075, 0.1), ((0, 1.51, 0.7), 0.075, 0.1), ((0, 1.65, 0.9), 0.05, 0.07),
             ((0, 1.66, 0.99), 0.0, 0.0)]
    soft(S.loft("spine.2", "gold_dk", ridge, sides=4, shape="point"), neck_w)
    # tail: thick at the dock, a full switch
    S.loft("tail.1", "mane", [((0, 1.18, -0.74), 0.07, 0.07), ((0, 1.1, -0.86), 0.1, 0.1), ((0, 0.9, -0.93), 0.12, 0.11)], sides=6)
    S.loft("tail.2", "mane", [((0, 0.92, -0.93), 0.12, 0.11), ((0, 0.7, -0.98), 0.125, 0.11), ((0, 0.5, -0.99), 0.08, 0.08),
                              ((0, 0.4, -0.97), 0.0, 0.0)], sides=6)


def barding():
    """The gold barding, the unit's colour mass: crupper over the croup, saddle cloth and peytral dropping over the
    breast, a darker dagged plate on each flank."""
    S.tritone(S.loft("spine.1", "gold", [plate(-0.9, 0.15, 0.2, 0.0), plate(-0.76, 0.32, 0.345, 0.05), plate(-0.45, 0.385, 0.375, 0.07),
                                         plate(-0.1, 0.37, 0.355, 0.07)], axis=Z, side=X, front=Y), GOLD)
    S.tritone(S.loft("spine.2", "gold", [plate(-0.14, 0.365, 0.35, 0.07), plate(0.24, 0.385, 0.35, 0.1), plate(0.44, 0.385, 0.36, 0.2),
                                         plate(0.68, 0.33, 0.33, 0.3), plate(0.85, 0.21, 0.25, 0.27), plate(0.94, 0.07, 0.1, 0.14)], axis=Z, side=X, front=Y), GOLD)
    for s in (-1, 1):
        dags = [(-0.8, 0.98), (-0.08, 1.0), (-0.1, 0.84), (-0.24, 0.7), (-0.44, 0.86), (-0.62, 0.72), (-0.78, 0.86)]
        S.profile("spine.1", "gold_dk", dags, 0.07, origin=(s * 0.385, 0, 0), u=Z, v=Y, bevel=0.015)
    # cantle of the saddle behind the rider
    S.hull("spine.2", "leather", [(o * w, y, z) for o in (-1, 1) for w, y, z in
                                  ((0.2, 1.3, -0.16), (0.17, 1.47, -0.3), (0.07, 1.52, -0.31), (0.2, 1.3, -0.34), (0.1, 1.5, -0.24))])


def head():
    """A wedge skull (wide at the eyes, deep at the jaw, a darker muzzle), the gold chanfron down the face."""
    skull = [((0, 1.54, 0.93), 0.115, 0.1, 0.13), ((0, 1.4, 1.05), 0.15, 0.13, 0.2), ((0, 1.26, 1.16), 0.115, 0.1, 0.14),
             ((0, 1.14, 1.25), 0.095, 0.085, 0.1), ((0, 1.08, 1.3), 0.07, 0.06, 0.07)]
    face, nose = S.split(S.loft("head", "horse", skull, sides=8), (0, 1.19, 1.21), (0, -0.45, 0.37), tone="muzzle")
    S.tritone(face, HIDE)
    n = (0, 0.64 * 0.04, 0.77 * 0.04)
    chanfron = [((0, 1.56, 0.92), 0.105, 0.09, 0.02), ((0, 1.54, 0.93), 0.13, 0.1, 0.02), ((0, 1.4, 1.05), 0.165, 0.13, 0.03),
                ((0, 1.27, 1.15), 0.125, 0.1, 0.02), ((0, 1.19, 1.21), 0.085, 0.075, 0.02)]
    S.tritone(S.loft("head", "gold", [(tuple(a + b for a, b in zip(c, n)), *d) for c, *d in chanfron], sides=6), GOLD)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.165, 1.4, 1.05), (0.05, 0.075, 0.09), bevel=0.012)
        S.loft("head", "horse", [((s * 0.08, 1.54, 0.92), 0.055, 0.04), ((s * 0.1, 1.68, 0.9), 0.05, 0.035), ((s * 0.105, 1.8, 0.9), 0.0, 0.0)],
               sides=4, shape="point")


def hoof(bone, x, z):
    S.loft(bone, "hoof", [((x, 0.15, z), 0.075, 0.085, 0.075), ((x, 0.0, z + 0.02), 0.1, 0.14, 0.09)], sides=6, axis=Y)


def cannon(bone, knee, x, z):
    """Knee / hock down: the cannon bone, its lower half in a dark wrap that swells over the fetlock, then the hoof."""
    shin = S.loft(bone, "horse", [(knee, 0.078, 0.085), ((x, 0.33, z), 0.068, 0.075), ((x, 0.31, z), 0.088, 0.095),
                                  ((x, 0.2, z), 0.098, 0.11), ((x, 0.13, z + 0.01), 0.075, 0.085)], sides=6)
    S.split(shin, (x, 0.32, z), (0, -1, 0), tone="wrap")
    hoof(bone, x, z)


def fore_leg(s, n):
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    z, x = FORE_Z, s * 0.15
    knee = (x, 0.55, z)
    # shoulder and forearm: one muscle from inside the peytral over the pivot, narrowing to the knee
    S.tritone(S.loft(up, "horse", [((s * 0.2, 1.14, z - 0.05), 0.09, 0.15), ((s * 0.21, 0.94, z), 0.125, 0.18),
                                   ((s * 0.17, 0.72, z + 0.02), 0.095, 0.125), ((x, 0.56, z), 0.07, 0.08)], sides=8), HIDE)
    # the knee: a flat-fronted block the forearm and the cannon both sink into
    S.hull(lo, "horse_dk", [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                            ((0.075, 0.65, 0.04), (0.095, 0.57, 0.105), (0.085, 0.47, 0.085), (0.08, 0.63, -0.08), (0.075, 0.48, -0.07))])
    cannon(lo, knee, x, z)


def hind_leg(s, n):
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    z, x = HIND_Z, s * 0.15
    hock = (x, 0.55, z)
    # haunch: one faceted muscle from the croup round the hip, forward to the stifle
    haunch = [(0.12, 1.24, 0.04), (0.12, 1.2, -0.3), (0.33, 1.1, -0.08), (0.34, 0.92, 0.06), (0.3, 1.0, -0.3), (0.2, 0.86, -0.34),
              (0.3, 0.8, 0.24), (0.14, 0.8, 0.26), (0.28, 0.72, 0.1), (0.14, 0.72, 0.1), (0.1, 1.0, -0.3)]
    S.hull(up, HIDE, [(s * px, py, z + pz) for px, py, pz in haunch])
    # gaskin: from the stifle back and down to the hock
    S.tritone(S.loft(up, "horse", [((s * 0.21, 0.84, z + 0.1), 0.1, 0.17), ((s * 0.18, 0.7, z + 0.04), 0.085, 0.12), ((x, 0.56, z - 0.01), 0.07, 0.08)],
                     sides=6), HIDE)
    # the hock: its point stands out behind the joint
    S.hull(lo, "horse_dk", [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                            ((0.08, 0.63, 0.07), (0.085, 0.48, 0.08), (0.055, 0.7, -0.14), (0.07, 0.54, -0.13), (0.075, 0.46, -0.07))])
    cannon(lo, hock, x, z + 0.02)


def reins():
    """From the left glove to the bit, one each side of the neck: thick enough to be a line, not a hair."""
    glove = grown((0.26, 1.36, 0.47))
    for s in (-1, 1):
        soft(S.loft("spine.2", "leather", [(glove, 0.03), ((s * 0.19, 1.34, 0.86), 0.028), ((s * 0.1, 1.15, 1.22), 0.025)], sides=4), neck_w)


# the rider --------------------------------------------------------------------------------------------------------
def rider_body():
    b = "rider.spine"
    S.loft(b, COAT, [CHEST(t) for t in (1.22, 1.5, 1.74, 1.9, 2.0, 2.08)], sides=10, **CHEST.frame)
    S.belt(b, "leather", CHEST, 1.42, 1.55, lift=0.03, sides=10)
    p, nrm = S.on(CHEST, 0, 1.485)
    S.box(b, "gold", p + nrm * 0.03, (0.15, 0.13, 0.06), bevel=0.02, axes=(X, Y, nrm))
    # the greatcoat's skirt, flared over the saddle and longer behind
    S.tritone(S.loft("spine.2", "coat", [((0, 1.4, 0.05), 0.27, 0.21, 0.21), ((0, 1.2, 0.04), 0.33, 0.25, 0.28), ((0, 0.98, 0.02), 0.43, 0.32, 0.4),
                                         ((0, 0.93, 0.02), 0.4, 0.29, 0.36)], sides=10, axis=Y), ("coat", "coat", "coat_dk"))
    for s in (-1, 1):
        pauldron = [(0.17, 2.03, 0.06), (0.3, 2.09, 0.22), (0.3, 2.09, -0.1), (0.5, 2.03, 0.27), (0.5, 2.03, -0.15), (0.63, 1.88, 0.24),
                    (0.63, 1.88, -0.12), (0.64, 1.7, 0.06), (0.44, 1.82, 0.28), (0.44, 1.82, -0.16), (0.56, 1.7, 0.2), (0.56, 1.7, -0.08)]
        S.hull(b, OLIVE, [S.mirror(q, s) for q in pauldron])
        S.profile(b, "pad", [(-0.13, 1.96), (0.13, 1.96), (0.13, 1.82), (0.0, 1.7), (-0.13, 1.82)], 0.06, origin=(s * 0.635, 0, 0.06),
                  u=Z, v=Y, bevel=0.015)                                                                      # badge plate


def rider_head():
    b = "rider.head"
    S.hull(b, "skin", S.ball((0, 2.08, 0.09), (0.135, 0.15, 0.145), n=12))
    S.hull(b, "mane", [(-0.11, 2.08, 0.19), (0.11, 2.08, 0.19), (-0.09, 2.0, 0.1), (0.09, 2.0, 0.1), (0, 1.88, 0.27), (-0.07, 1.96, 0.25),
                       (0.07, 1.96, 0.25), (0, 2.06, 0.25)])                                                 # beard in a wedge
    # steel helmet: a flared brim that dips into a neck guard behind, the crown a tone lighter on top
    S.hull(b, "iron", [(o * w, y, z) for o in (-1, 1) for w, y, z in
                       ((0.19, 2.2, 0.0), (0.24, 2.04, -0.2), (0.12, 2.0, -0.27), (0.12, 2.22, -0.17), (0.2, 2.1, 0.02))])
    S.lathe(b, "iron", (0, 2.14, 0.07), (0, 2.26, 0.07), [(0.21, 0.0), (0.275, 0.2), (0.25, 0.8), (0.2, 1.0)], sides=10)
    S.tritone(S.lathe(b, "helmet", (0, 2.2, 0.07), (0, TOP, 0.07), [(0.22, 0.0), (0.225, 0.3), (0.19, 0.65), (0.11, 0.92), (0.0, 1.0)], sides=10),
              ("bevel", "helmet", "helmet"), top=0.75)


def arm(side, shoulder, elbow, wrist, fist):
    up, lo = f"rider.arm.{side}", f"rider.forearm.{side}"
    S.joint(up, "iron", shoulder, 0.15, 0.15, grow=1.0, n=10)
    S.tritone(S.limb(up, "iron", shoulder, elbow, 0.15, 0.11, swell=1.12, sides=6), STEEL)
    S.joint(lo, "steel_dk", elbow, 0.125, 0.125, grow=1.12, n=10)                                              # couter
    S.limb(lo, "coat", elbow, wrist, 0.125, 0.105, sides=6)
    S.hull(lo, "leather", S.ball(fist, (0.115, 0.13, 0.115), n=10, axis=tuple(b - a for a, b in zip(elbow, wrist))))   # gauntlet


def rider_arms():
    arm("R", (-0.44, 1.8, 0.06), ELBOW_R, (-0.712, 1.76, 0.22), (-0.7, 1.83, 0.31))
    arm("L", (0.44, 1.8, 0.06), (0.5, 1.4, 0.08), (0.32, 1.38, 0.34), (0.27, 1.36, 0.44))


def rider_legs():
    b = "spine.2"
    for s in (-1, 1):
        hip, knee, ankle = (s * 0.2, 1.26, 0.0), (s * 0.37, 1.02, 0.24), (s * 0.4, 0.7, 0.1)
        S.limb(b, "leather", hip, knee, (0.15, 0.17), 0.12, swell=1.08, sides=6)
        S.joint(b, "leather", knee, 0.12, 0.11, grow=1.12, n=10)
        S.limb(b, "boot", knee, ankle, 0.115, 0.095, sides=6)
        S.loft(b, "boot", [((s * 0.4, 0.68, -0.02), 0.085, 0.07), ((s * 0.4, 0.67, 0.16), 0.095, 0.075), ((s * 0.4, 0.65, 0.34), 0.07, 0.04)],
               sides=6, side=X, front=Y)
        S.box(b, "iron", (s * 0.4, 0.6, 0.17), (0.2, 0.05, 0.26), bevel=0.015)                                 # stirrup tread


def machete():
    """The broad cleaver on the original's line (grip to tip, same reach and width): steel face, light bevel along
    the edge, dark thick spine, clipped point, gold guard."""
    b = "rider.forearm.R"
    p0, p1, wide = S.Vector((-0.68, 1.9, 0.46)), S.Vector((-0.6, 2.24, 1.86)), S.Vector((-0.5, -0.14, 0.02))
    run = p1 - p0
    length = run.length
    S.limb(b, "wood", (-0.715, 1.76, 0.19), p0, 0.055, 0.06, sides=6)
    S.box(b, "gold", p0, (0.2, 0.3, 0.09), bevel=0.02, axes=(run.cross(wide), wide, run))
    S.profile(b, "steel", [(0.02, 0.0), (length, 0.0), (length, 0.14), (0.86 * length, 0.4), (0.1, 0.4), (0.02, 0.3)], 0.09,
              origin=p0, u=run, v=wide)
    S.profile(b, "bevel", [(0.1, 0.38), (0.86 * length, 0.38), (0.8 * length, 0.52), (0.18, 0.52)], 0.05, origin=p0, u=run, v=wide)
    S.profile(b, "steel_dk", [(0.0, -0.07), (length + 0.02, -0.07), (length, 0.035), (0.0, 0.035)], 0.14, origin=p0, u=run, v=wide,
              bevel=0.012)


def banner():
    """Tall banner on a pole behind the neck guard: vivid violet cloth all above the helmet line, billowing, with a
    swallow tail and a light gold band."""
    b = "rider.spine"
    pz = POLE_Z
    S.lathe(b, "steel_dk", (0, 1.42, pz), (0, 3.16, pz), [(0.065, 0.0), (0.06, 1.0)], sides=6)
    S.hull(b, "leather", [(o * w, y, z) for o in (-1, 1) for w, y, z in                                       # carrier on the back
                          ((0.1, 1.46, -0.1), (0.1, 1.9, -0.1), (0.085, 1.56, pz - 0.07), (0.085, 1.8, pz - 0.07), (0.1, 1.5, pz + 0.1))])
    S.lathe(b, "gold", (0, 3.1, pz), (0, 3.36, pz), [(0.07, 0.0), (0.11, 0.25), (0.06, 0.6), (0.0, 1.0)], sides=4)
    cols = [pz - 0.05 - 0.19 * i for i in range(5)]
    rows = (3.15, 2.99, 2.87, 2.7)
    hem = (2.6, 2.48, 2.68, 2.48, 2.6)

    def grid(ys):
        return [[(0.015 * math.sin(i * 1.5), y, z) for i, z in enumerate(cols)] for y in ys]

    cloth(b, "banner", grid(rows[:2]), 0.16)
    cloth(b, "band", grid(rows[1:3]), 0.16)
    low = grid(rows[2:])
    low.append([(low[-1][i][0], y, z - (0.03 if i in (1, 3) else 0.0)) for i, (y, z) in enumerate(zip(hem, cols))])
    cloth(b, "banner", low, 0.16)


def make():
    trunk()
    barding()
    head()
    for s, f, h in ((1, 1, 3), (-1, 2, 4)):
        fore_leg(s, f)
        hind_leg(s, h)
    reins()
    with H.riding():
        rider_body()
        rider_head()
        rider_arms()
        rider_legs()
        with H.held():
            machete()
        with H.held():
            banner()


def joints():
    out = {"head": ((0, 1.3, 0.7), (0, 1.4, 1.1)),
           "tail.1": ((0, 1.16, -0.68), (0, 0.9, -0.9)), "tail.2": ((0, 0.9, -0.9), (0, 0.45, -0.98)),
           "rider.spine": (SEAT, (0, 1.95, 0.06)), "rider.head": ((0, 1.95, 0.06), (0, TOP, 0.06))}
    for s, side, f, h in ((1, "L", "leg1", "leg3"), (-1, "R", "leg2", "leg4")):
        for tag, z in ((f, FORE_Z), (h, HIND_Z)):
            out[f"{tag}.upper"] = ((s * 0.2, 1.05, z), (s * 0.15, 0.55, z))
            out[f"{tag}.lower"] = ((s * 0.15, 0.55, z), (s * 0.15, 0.06, z))
        out[f"rider.arm.{side}"] = ((s * 0.44, 1.8, 0.06), (s * 0.5, 1.4, 0.06))
        out[f"rider.forearm.{side}"] = ((s * 0.5, 1.4, 0.06), (s * 0.54, 1.1, 0.06))
    out["rider.arm.R"] = ((-0.44, 1.8, 0.06), ELBOW_R)
    out["rider.forearm.R"] = (ELBOW_R, HAND_R)
    return out


# playtest alpha-19 ("humanoide muito pequeno" na montaria): o cavaleiro cresce 1.3x em volta do assento, a montaria não
# a pegada medida (anim_refresh.grips) pega o canto do FIO do facão largo (23 graus fora do dorso): a linha do meio da lâmina
H.build("h03C", "mounted", PALETTE, make, joints(), rider=RIDER_K, hand="R:0.10,1.12,0.24")
