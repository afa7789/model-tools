"""Light Tank (h06T), pilot 2, BLENDER arm: a designed four-wheel light tank instead of a box on a box.

    UNIT_SCRIPT=tools/pilot2/h06T_blender.py OUT_ID=h06T-p2-blender tools/blender/hand_review.sh h06T vehicle

Armour masses are convex hulls of designed points (sloped plates, chamfered corners) split by facet direction into
three tones (top / side / under), round parts are lathes (stepped profiles along an axis), plates are chamfered
blocks turned onto their slope. Skeleton, joints, wheel positions and the build call are the original's
(tools/blender/units/h06T.py), unchanged.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import hand_unit as H  # noqa: E402

PALETTE = {
    "mustard": 0xC9A019, "deck": 0xE6C23A, "olive": 0x6B5A1E, "under": 0x3E372C, "tyre": 0x4A4540,
    "hub": 0x8C6F1C, "steel": 0x9A968E, "gun": 0x3A3E46, "muzzle": 0x5A5F6A, "lamp": 0xFF6A14, "soot": 0x38322E,
    "mustard_dk": 0x9C7A14, "olive_lt": 0x86722A, "olive_dk": 0x4E4216, "steel_lt": 0xBDB9AE, "steel_dk": 0x6E6B66,
    "tyre_dk": 0x2E2B28, "lamp_dk": 0xC2480C, "gun_lt": 0x4C515C,
}
ARMOUR = ("deck", "mustard", "mustard_dk")
OLIVE = ("olive_lt", "olive", "olive_dk")
STEEL = ("steel_lt", "steel", "steel_dk")
DARK = ("under", "under", "tyre_dk")

WHEEL_X0, WHEEL_X1 = 0.58, 0.92     # face interna / externa do pneu (lado esquerdo)
# (osso esquerdo, osso direito, z do eixo, raio do pneu)
AXLES = (("wheel1", "wheel2", 0.38, 0.36), ("wheel3", "wheel4", -0.4, 0.4))
TURRET_RING = ((0, 1.1, 0.1), (0, 1.1, 0.6))
GUN_Y = 1.3


# ---------------------------------------------------------------- kit (points are Blender-space Vectors)
def K(p):
    return H.to_blender(p)


def hull_bm(pts):
    bm = bmesh.new()
    made = bmesh.ops.convex_hull(bm, input=[bm.verts.new(p) for p in pts])
    dead = {e for k in ("geom_interior", "geom_unused") for e in made[k] if isinstance(e, bmesh.types.BMVert)}
    bmesh.ops.delete(bm, geom=[v for v in dead if v.is_valid], context="VERTS")
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(3), verts=bm.verts[:], edges=bm.edges[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def emit(bone, pts, tones, top=0.6, under=-0.3):
    """The hull of pts as up to three pieces: facets facing up, sideways and down each in their tone."""
    if isinstance(tones, str):
        tones = (tones,) * 3
    bm = hull_bm(pts)
    groups = {}
    for f in bm.faces:
        tone = tones[0] if f.normal.z > top else tones[2] if f.normal.z < under else tones[1]
        groups.setdefault(tone, []).append([v.co.copy() for v in f.verts])
    bm.free()
    for tone, faces in groups.items():
        part = bmesh.new()
        for face in faces:
            part.faces.new([part.verts.new(c) for c in face])
        H._piece(part, bone, tone)


def block(c, half, ch, axes=((1, 0, 0), (0, 1, 0), (0, 0, 1))):
    """A block with every corner chamfered by `ch` (kit): 24 points, three per corner. `axes` turns it."""
    ax = [Vector(a).normalized() for a in axes]
    out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                corner = (sx * half[0], sy * half[1], sz * half[2])
                for i in range(3):
                    q = list(corner)
                    q[i] -= math.copysign(min(ch, half[i] * 0.8), q[i])
                    out.append(K(Vector(c) + ax[0] * q[0] + ax[1] * q[1] + ax[2] * q[2]))
    return out


def tilted(deg):
    """Axes of a plate pitched about x: its own z leans up by `deg` (a plate lying on a glacis)."""
    a = math.radians(deg)
    return ((1, 0, 0), (0, math.cos(a), math.sin(a)), (0, -math.sin(a), math.cos(a)))


def lathe(bone, tone, a, b, profile, sides=10, phase=0.5):
    """A turned part along a -> b (kit): profile = (t along the axis, radius) steps; closed with caps."""
    a, b = K(a), K(b)
    d = (b - a).normalized()
    u = Vector((1, 0, 0)) - d * d.x
    u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
    v = d.cross(u)
    bm = bmesh.new()
    rings = []
    for t, r in profile:
        c = a.lerp(b, t)
        rings.append([bm.verts.new(c + (u * math.cos(2 * math.pi * (i + phase) / sides)
                                        + v * math.sin(2 * math.pi * (i + phase) / sides)) * r) for i in range(sides)])
    for lo, hi in zip(rings, rings[1:]):
        for i in range(sides):
            j = (i + 1) % sides
            bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def plan(y, pts):
    """Points of a level outline at height y, mirrored: pts = (half width, z)."""
    return [K((s * x, y, z)) for x, z in pts for s in (-1, 1)]


# ---------------------------------------------------------------- the unit
def hull():
    # belly tub between the wheels: dark, chamfered up at bow and stern
    emit("hull", plan(0.26, [(0.4, -0.66), (0.4, 0.62)]) + plan(0.4, [(0.5, -0.86), (0.5, 0.84)])
         + plan(0.6, [(0.5, -0.9), (0.5, 0.9)]), DARK)
    # armoured body: narrow sill, wide belt with chamfered corners, deck set in; glacis and stern plate both slope
    emit("hull", plan(0.56, [(0.5, -0.86), (0.5, 0.84), (0.26, 1.02)])
         + plan(0.86, [(0.56, -0.82), (0.56, 0.74), (0.44, -0.96), (0.4, 0.98), (0.2, 1.1)])
         + plan(1.08, [(0.44, -0.62), (0.44, 0.38), (0.3, -0.74), (0.3, 0.52)]), ARMOUR)
    # driver's visor on the glacis: an olive cowl with one dark slit
    emit("hull", block((0, 0.99, 0.74), (0.25, 0.05, 0.1), 0.03, tilted(-31)), OLIVE)
    emit("hull", block((0, 0.995, 0.78), (0.17, 0.035, 0.05), 0.01, tilted(-31)), "tyre_dk")
    # prow beak under the glacis: the plough's mount
    emit("hull", plan(0.44, [(0.16, 0.9), (0.08, 1.2)]) + plan(0.62, [(0.2, 0.9), (0.1, 1.22)]), DARK)
    for s in (-1, 1):
        for _, _, z, r in AXLES:       # axle housing with a spring pack above it
            lathe("hull", "under", (s * 0.36, r, z), (s * 0.59, r, z), [(0, 0.13), (0.6, 0.1), (1, 0.07)], sides=8)
            emit("hull", block((s * 0.52, r + 0.13, z), (0.05, 0.035, 0.26), 0.02), "tyre_dk")


def fenders():
    """Mudguards built as bent plate: an arc over each wheel that leaves the tyre's outer shoulder and flanks in view,
    joined by a step plate between the axles."""
    x0, x1, th = 0.54, 0.8, 0.045
    for s in (-1, 1):
        ends = []
        for (_, _, z, r), spans in zip(AXLES, ((-85, -52, -18, 22), (-22, 18, 52, 85))):
            R = r + 0.05
            for a0, a1 in zip(spans, spans[1:]):
                pts = []
                for a in (a0, a1):
                    for rr in (R, R + th):
                        y, zz = r + rr * math.cos(math.radians(a)), z - rr * math.sin(math.radians(a))
                        pts += [K((s * x0, y, zz)), K((s * x1, y, zz))]
                emit("hull", pts, OLIVE, top=0.45)
            inner = spans[-1] if z > 0 else spans[0]
            ends.append((r + R * math.cos(math.radians(inner)), z - R * math.sin(math.radians(inner))))
        (ya, za), (yb, zb) = ends
        emit("hull", [K((s * x, y + dy, z)) for x in (x0, x1) for y, z in ((ya, za), (yb, zb)) for dy in (0, th)], OLIVE, top=0.45)


def fittings():
    """One headlamp on the left guard and a tool box on the right one: the asymmetry of a used machine."""
    lathe("hull", "olive_dk", (0.67, 0.93, 0.44), (0.67, 0.93, 0.66), [(0, 0.05), (0.5, 0.11), (0.9, 0.11)], sides=8)
    lathe("hull", "steel_lt", (0.67, 0.93, 0.44), (0.67, 0.93, 0.66), [(0.9, 0.085), (1.0, 0.07)], sides=8)
    emit("hull", block((-0.67, 0.9, 0.1), (0.11, 0.07, 0.2), 0.03), OLIVE)
    emit("hull", block((-0.67, 0.975, 0.1), (0.12, 0.012, 0.21), 0.01), "olive_dk")


def plough():
    """Steel V plough: two raked blades meeting in a prow, each a tapered plate with a thick foot."""
    for s in (-1, 1):
        levels = ((0.08, 0.09, 0.11), (0.24, 0.0, 0.08), (0.5, -0.04, 0.06), (0.6, -0.1, 0.08))
        for (lo, hi), tones in (((0, 1), "steel_dk"), ((1, 2), STEEL), ((2, 3), "steel_lt")):      # cutting foot, blade, rolled lip
            pts = []
            for x, z in ((0.66, 0.86), (0.0, 1.34)):
                for y, dz, th in (levels[lo], levels[hi]):
                    pts += [K((s * x, y, z + dz)), K((s * x, y, z + dz - th))]
            emit("hull", pts, tones, top=0.3, under=-0.15)
        emit("hull", block((s * 0.34, 0.42, 0.9), (0.05, 0.06, 0.13), 0.02), DARK)        # strut to the hull
    emit("hull", [K(p) for p in ((0, 0.08, 1.44), (0, 0.6, 1.3), (-0.1, 0.1, 1.3), (0.1, 0.1, 1.3), (-0.07, 0.58, 1.2),
                                  (0.07, 0.58, 1.2), (0, 0.1, 1.22))], STEEL, top=0.3, under=-0.15)                # prow rib


def engine():
    """Rear deck: louvred engine cover, a muffler across the stern, two stacks splayed out of it, orange canisters."""
    emit("hull", block((0, 1.1, -0.5), (0.3, 0.06, 0.2), 0.04), OLIVE)
    for z in (-0.58, -0.44):
        emit("hull", block((0, 1.155, z), (0.22, 0.012, 0.035), 0.008), "tyre_dk")
    lathe("hull", "soot", (-0.42, 0.9, -0.99), (0.42, 0.9, -0.99), [(0, 0.07), (0.06, 0.12), (0.94, 0.12), (1, 0.07)], sides=8)
    for s in (-1, 1):
        emit("hull", block((s * 0.2, 0.9, -0.94), (0.04, 0.14, 0.05), 0.02), "olive_dk")                     # muffler strap
        base, knee, top = (s * 0.36, 0.94, -0.99), (s * 0.43, 1.24, -0.97), (s * 0.6, 1.7, -1.04)
        lathe("hull", "steel_dk", base, knee, [(0, 0.1), (1, 0.1)], sides=6)
        lathe("hull", "soot", knee, top, [(-0.1, 0.13), (0.1, 0.13), (0.12, 0.11), (0.8, 0.19), (1, 0.2)], sides=7)       # flared cone
        lathe("hull", "tyre_dk", knee, top, [(0.99, 0.14), (1.004, 0.14)], sides=7)                                      # its mouth
        # canister lying on the hull shoulder, strapped down
        a, b = (s * 0.53, 1.02, -0.66), (s * 0.53, 1.02, -0.16)
        lathe("hull", "lamp", a, b, [(0, 0.07), (0.08, 0.12), (0.92, 0.12), (1, 0.07)], sides=8)
        lathe("hull", "lamp_dk", a, b, [(-0.05, 0.045), (0.0, 0.045)], sides=6)
        lathe("hull", "olive_dk", a, b, [(0.42, 0.135), (0.58, 0.135)], sides=8)


def turret():
    """Low cast turret: skirt, wide shoulder with a rear bustle, small roof; a mantlet plate carries the gun."""
    def ring(y, rx, rz, cz, n=8):
        return [K((rx * math.cos(2 * math.pi * (i + 0.5) / n), y, cz + rz * math.sin(2 * math.pi * (i + 0.5) / n))) for i in range(n)]
    emit("head", ring(1.07, 0.37, 0.4, 0.04) + ring(1.22, 0.4, 0.44, 0.0) + ring(1.44, 0.26, 0.28, -0.04), ARMOUR)
    emit("hull", ring(1.06, 0.42, 0.45, 0.04, 10) + ring(1.12, 0.42, 0.45, 0.04, 10), OLIVE)                 # turret ring collar
    # hatch off-centre with a hinge lug, a periscope block on the other side
    lathe("head", "olive", (-0.09, 1.43, -0.08), (-0.09, 1.5, -0.08), [(0, 0.16), (0.7, 0.16), (1, 0.11)], sides=8)
    emit("head", block((-0.09, 1.49, -0.25), (0.07, 0.03, 0.04), 0.015), "olive_dk")
    emit("head", block((0.14, 1.46, 0.06), (0.06, 0.04, 0.08), 0.02), "olive_dk")
    # mantlet: a shield plate wider than the gun, chamfered, standing proud of the turret face
    emit("head", block((0, GUN_Y, 0.42), (0.27, 0.2, 0.07), 0.07), OLIVE)
    gun = [(0, GUN_Y, 0.44), (0, GUN_Y, 1.62)]
    lathe("head", "gun_lt", *gun, [(0.0, 0.18), (0.06, 0.18), (0.09, 0.16), (0.3, 0.15), (0.32, 0.12)], sides=8)      # recoil sleeve
    lathe("head", "gun", *gun, [(0.3, 0.13), (0.84, 0.115)], sides=8)                                                   # barrel
    lathe("head", "muzzle", *gun, [(0.8, 0.125), (0.82, 0.17), (0.98, 0.17), (1.0, 0.14)], sides=8)                      # muzzle brake
    lathe("head", "tyre_dk", *gun, [(0.99, 0.08), (1.003, 0.08)], sides=6)                                              # bore


def wheel(bone, s, z, r):
    a, b = (s * WHEEL_X0, r, z), (s * WHEEL_X1, r, z)
    w = WHEEL_X1 - WHEEL_X0
    lathe(bone, "tyre", a, b, [(0, r * 0.8), (0.14, r), (0.86, r), (1, r * 0.8)], sides=12)                 # chamfered shoulders
    out = (s * (WHEEL_X1 + 0.07), r, z)
    lathe(bone, "hub", b, out, [(-0.3, r * 0.68), (0.35, r * 0.68), (0.5, r * 0.56)], sides=12)             # rim
    lathe(bone, "under", b, out, [(0.3, r * 0.54), (0.42, r * 0.54)], sides=10)                             # dished disc
    lathe(bone, "olive", b, out, [(0.3, r * 0.26), (0.9, r * 0.22), (1.0, r * 0.12)], sides=6)              # hub cap
    for i in range(3):                                                                                      # three fat spokes: the turn reads
        t = 2 * math.pi * i / 3 + 0.3
        ax = ((1, 0, 0), (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t)))
        c = (s * (WHEEL_X1 + 0.03), r + r * 0.36 * math.cos(t), z + r * 0.36 * math.sin(t))
        emit(bone, block(c, (0.025, r * 0.24, r * 0.1), 0.015, ax), "hub")
    for i in range(5):                                                                                      # five tread bars
        t = 2 * math.pi * i / 5
        ax = ((1, 0, 0), (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t)))
        c = (s * (WHEEL_X0 + w / 2), r + r * 0.985 * math.cos(t), z + r * 0.985 * math.sin(t))
        emit(bone, block(c, (w * 0.42, 0.035, r * 0.13), 0.015, ax), "tyre_dk")


def make():
    hull()
    fenders()
    fittings()
    plough()
    engine()
    turret()
    for bl, br, z, r in AXLES:
        wheel(bl, 1, z, r)
        wheel(br, -1, z, r)


def joints():
    out = {"head": TURRET_RING}
    for (bl, br, z, r) in AXLES:
        out[bl] = ((WHEEL_X0, r, z), (WHEEL_X1, r, z))
        out[br] = ((-WHEEL_X0, r, z), (-WHEEL_X1, r, z))
    return out


H.build("h06T", "vehicle", PALETTE, make, joints())
