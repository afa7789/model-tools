"""Zelador Ancestral / Ancient Keeper (e00C), geometry standard v2: a bark giant of shaped masses, not stacked prisms.

    UNIT_SCRIPT=tools/v2/units/e00C.py OUT_ID=e00C-v2 tools/blender/hand_review.sh e00C biped

Role fwd (idle_fwd / walk_fwd): both arms bent forward, a gem of green sap on the open right hand (what it throws),
the left a closed wooden fist. One lofted trunk with the chest ahead and the waist drawn in, toned by facet (lighter
deck on the shoulders); slab pauldrons of moss over a shoulder joint; a deer skull mask that is one hull with a long
muzzle; antlers lofted as one curved, flattened beam per side with three thick tines, a hexagonal lantern hanging
under each tip (the legendary's top piece). Legs are trunks that flare into three arched roots. Skeleton, joints and
pose constants are the original's (tools/blender/units/e00C.py), unchanged; the fist's leading knuckle and the gem's
front vertex stand where the original's did, because the grip is measured from them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # the original's tones
    "bark": 0x5A4234, "bark_lt": 0x77594A, "bark_dk": 0x3E2C24, "moss": 0x6E7E3E, "moss_dk": 0x4C5830,
    "glow": 0x5CF03C, "glow_lt": 0xC8FFA0, "bone": 0xEADFC2, "bone_dk": 0xB8A988, "socket": 0x3A2A22,
    "antler": 0xD8C8A0, "antler_dk": 0xB09C74, "wood": 0x4A3628,
    # facet steps of the same masses
    "bark_md": 0x4C382C, "moss_lt": 0x86964E, "bone_md": 0xD3C6A4,
}
BARK = ("bark_lt", "bark", "bark_md")           # trunk, arms, thighs
DARK = ("bark", "bark_dk", "bark_dk")           # shins and roots: dark feet
KNOT = ("bark_lt", "bark_lt", "bark")           # elbow knots, hands
MOSS = ("moss_lt", "moss", "moss_dk")
BONE = ("bone", "bone_md", "bone_dk")
HORN = ("bone", "antler", "antler_dk")

HIP, KNEE, ANKLE, LEG_X = 0.9, 0.5, 0.14, 0.25
WAIST, NECK = 1.3, 2.15
# pose do papel (fwd): os dois braços dobrados à frente, punhos adiante do peito
SH, EL, WR = (0.8, 2.0, 0.0), (0.94, 1.5, 0.06), (0.78, 1.52, 0.74)      # cotovelo junto ao corpo, punho à frente
TIPX, TIPY, TIPZ = 1.28, 2.98, -0.34     # ponta da galhada: a lanterna pende dela (o topo da caixa não sobe)

# the trunk: (height, half width, half depth front, half depth back) about the line x = 0, z = -0.04
CHEST = S.body([(1.2, 0.45, 0.33, 0.32), (1.5, 0.56, 0.4, 0.35), (1.86, 0.8, 0.47, 0.42), (2.04, 0.74, 0.43, 0.4),
                (2.2, 0.46, 0.3, 0.3)], origin=(0, 0, -0.04))
HIPS = S.body([(0.74, 0.28, 0.24), (0.96, 0.46, 0.33), (1.34, 0.47, 0.35)])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def both(points):
    return [(s * x, y, z) for s in (-1, 1) for x, y, z in points]


def mass(bone, tones, points, cuts=(), top=S.TOP, **kw):
    """A hull of designed points, sliced by the planes in cuts = [(point, normal)], toned by facet."""
    piece = S.hull(bone, tones[1], points, **kw)
    for point, normal in cuts:
        S.cut(piece, point, normal)
    return S.tritone(piece, tones, top=top)


def torso():
    S.loft("pelvis", BARK, [HIPS(t) for t in (0.74, 0.96, 1.34)], sides=10, **HIPS.frame)
    S.belt("pelvis", "moss_dk", HIPS, 1.12, 1.36, lift=0.05, sides=10)                                       # moss girdle
    S.loft("spine", BARK, [CHEST(t) for t in (1.2, 1.5, 1.86, 2.04, 2.2)], sides=12, **CHEST.frame)
    S.limb("spine", "bark", (0, 2.08, 0.0), (0, 2.34, 0.2), 0.25, 0.18, sides=7)                             # neck
    # the sap wound of the concept: a jagged blade of light, wide under the collar, dripping to the belly
    S.profile("spine", "glow", [(0, -0.04), (0.07, 0.14), (0.05, 0.3), (0.14, 0.42), (0.17, 0.62), (0.08, 0.72), (0.01, 0.64),
                                (-0.09, 0.74), (-0.17, 0.58), (-0.12, 0.4), (-0.06, 0.26), (-0.08, 0.1)],
              0.14, origin=(0, 1.24, 0.255), u=X, v=(0, 0.63, 0.14))
    # moss mantle on the back: the hull of the trunk's own back, grown: a shield over the shoulder blades
    back = S.ring_points([CHEST(t, 0.07) for t in (1.62, 1.86, 2.04, 2.16)], sides=12, **CHEST.frame)
    shield = [p for p in back if p.z < -0.2 and p.y > 1.5 + 0.5 * abs(p.x)]
    mass("spine", MOSS, [*shield, S.on(CHEST, 0.0, 1.42, face=-1)[0] + Vector((0, 0, -0.06)), (0.3, 1.9, -0.1), (-0.3, 1.9, -0.1)])


def head():
    """Deer skull mask: one hull, wide flat brow, cheeks, a long muzzle that drops forward."""
    skull = both([(0.18, 2.52, 0.0), (0.24, 2.3, -0.02), (0.16, 2.06, 0.1), (0.31, 2.58, 0.3), (0.29, 2.3, 0.38),
                  (0.17, 2.32, 0.64), (0.18, 2.1, 0.52), (0.13, 2.1, 0.82), (0.11, 1.92, 0.8), (0.12, 1.94, 0.52)])
    mass("head", BONE, [*skull, (0, 2.64, 0.2), (0, 2.4, 0.66)])
    for s in (-1, 1):                                                                                         # sockets, under the brow
        S.box("head", "socket", (s * 0.19, 2.43, 0.47), (0.2, 0.18, 0.16), bevel=0.04, axes=((1, 0, -s * 0.5), (0, 1, -0.3), Z), taper=0.7)
        S.joint("head", "antler_dk", (s * 0.15, 2.5, 0.12), 0.17, 0.15, grow=1.0)                             # burr the antler grows from


def antlers():
    """One curved, flattened beam per side, three thick tines, the lantern under the tip."""
    for s in (-1, 1):
        beam = [((0.12, 2.46, 0.14), 0.13, 0.15), ((0.34, 2.62, 0.1), 0.12, 0.15), ((0.62, 2.74, 0.04), 0.13, 0.16),
                ((0.92, 2.9, -0.04), 0.12, 0.14), ((1.14, 3.04, -0.2), 0.1, 0.11), ((TIPX + 0.04, TIPY + 0.12, TIPZ - 0.04), 0.07, 0.07)]
        S.loft("head", HORN, [(mirror(c, s), w, d) for c, w, d in beam], sides=6)
        for a, b, bend in (((0.5, 2.68, 0.06), (0.46, 3.14, 0.34), (0.06, 0.0, -0.06)),                      # brow tine, forward
                           ((0.88, 2.86, -0.02), (0.8, 3.16, -0.42), (0.07, 0.03, 0.05)),                    # back tine
                           ((1.1, 3.0, -0.16), (1.02, 3.16, 0.1), (0.04, 0.0, -0.03))):                      # crown tine
            S.limb("head", "antler_dk", mirror(a, s), mirror(b, s), 0.14, 0.06, bend=mirror(bend, s), sides=5)
        x = s * TIPX
        S.lathe("head", "wood", (x, 2.24, TIPZ), (x, 2.4, TIPZ), [(0.1, 0), (0.2, 0.35), (0.22, 1)], sides=6)                    # foot
        S.lathe("head", "glow", (x, 2.36, TIPZ), (x, 2.88, TIPZ), [(0.19, 0), (0.26, 0.2), (0.27, 0.62), (0.21, 1)], sides=6)    # glass
        S.lathe("head", "glow_lt", (x, 2.52, TIPZ), (x, 2.72, TIPZ), [(0.268, 0), (0.285, 0.5), (0.275, 1)], sides=6)            # lit band
        S.lathe("head", "wood", (x, 2.84, TIPZ), (x, 3.06, TIPZ), [(0.27, 0), (0.3, 0.2), (0.14, 0.7), (0.07, 1)], sides=6)      # roof


def pauldron(s, side):
    """A thick slab of moss lying on the shoulder: a ridge by the neck, falling outward to a vertical skirt."""
    slab = [(0.46, 2.22, -0.3), (0.46, 2.24, 0.3), (0.62, 2.38, -0.34), (0.64, 2.4, 0.34), (0.9, 2.34, -0.38), (0.92, 2.36, 0.4),
            (1.14, 2.08, -0.36), (1.16, 2.06, 0.38), (1.16, 1.88, -0.26), (1.18, 1.86, 0.3), (0.96, 1.86, -0.3), (0.98, 1.84, 0.34),
            (0.6, 2.06, -0.32), (0.6, 2.06, 0.34)]
    mass(f"arm.{side}", MOSS, [mirror(p, s) for p in slab])


def bracer(bone, s, el, wr):
    """Moss on the outside of the forearm: the hull of the outer upper half of the forearm's own rings, grown."""
    ring = S.ring_points([(el.lerp(wr, 0.25), 0.28), (el.lerp(wr, 0.45), 0.32), (el.lerp(wr, 0.7), 0.28)], sides=8)
    mid, out = el.lerp(wr, 0.45), Vector((s, 0.33, 0)).normalized()
    mass(bone, MOSS, [p for p in ring if (p - mid).dot(out) > -0.06])


def fist(bone, wr):
    """Left: a closed wooden fist, knuckles forward, the index knuckle leading (the measured tip of the hand)."""
    block = [(0.54, 1.68, 0.72), (0.54, 1.36, 0.72), (0.98, 1.7, 0.7), (0.98, 1.34, 0.7), (0.5, 1.72, 0.98), (0.5, 1.33, 0.98),
             (1.0, 1.72, 0.92), (1.0, 1.33, 0.92), (0.594, 1.616, 1.164), (0.594, 1.432, 1.164), (0.92, 1.6, 1.08), (0.946, 1.467, 1.133),
             (0.62, 1.76, 0.86), (0.92, 1.76, 0.84), (0.62, 1.3, 0.86), (0.92, 1.3, 0.84)]
    mass(bone, KNOT, block)
    S.limb(bone, "bark", (0.52, 1.62, 0.8), (0.51, 1.46, 1.0), 0.11, 0.07, sides=5)                             # thumb across the fingers
    S.joint(bone, "bark", wr, 0.21, 0.2, grow=1.1)


def open_hand(bone, wr):
    """Right: a cupped palm under the sap, fingers curled up at the front, thumb on the inside."""
    palm = [(-0.94, 1.5, 0.7), (-0.62, 1.5, 0.7), (-0.96, 1.62, 0.72), (-0.6, 1.62, 0.72), (-0.96, 1.46, 0.98), (-0.54, 1.47, 0.98),
            (-0.88, 1.5, 1.24), (-0.5, 1.5, 1.24), (-0.9, 1.7, 1.33), (-0.52, 1.7, 1.33), (-0.96, 1.64, 1.0), (-0.55, 1.62, 0.97)]
    mass(bone, KNOT, palm)
    S.limb(bone, "bark", (-0.54, 1.56, 0.82), (-0.48, 1.74, 1.08), 0.11, 0.06, sides=5)                          # thumb
    S.joint(bone, "bark", wr, 0.21, 0.2, grow=1.1)
    # the sap: a faceted drop, its widest ring low; the front vertex of that ring is the original's measured tip
    c = Vector((-0.684, 1.832, 1.108))
    ring = [c + Vector((r * math.sin(i * math.pi / 3), 0, r * math.cos(i * math.pi / 3))) for i, r in enumerate((0.26, 0.24, 0.26, 0.26, 0.24, 0.24))]
    low = [c + Vector((0.15 * math.sin(a), -0.2, 0.15 * math.cos(a))) for a in (0.6, 2.7, 4.8)]
    high = [c + Vector((0.14 * math.sin(a), 0.13, 0.15 * math.cos(a))) for a in (1.5, 3.6, 5.7)]
    mass(bone, ("glow_lt", "glow", "glow"), [*ring, *low, *high, c + Vector((0.03, 0.22, -0.02))], top=0.35)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = (Vector(mirror(p, s)) for p in (SH, EL, WR))
    S.joint(up, "bark", sh, 0.28, 0.28, grow=1.1)
    S.limb(up, BARK, sh + Vector((0, 0.05, 0)), el, (0.28, 0.27), (0.22, 0.22), swell=1.12, sides=8)
    mass(fore, KNOT, [*S.ball(el, 0.25, n=14), el + Vector((s * 0.16, -0.12, -0.34))])                         # elbow knot, a spur to the back
    S.limb(fore, BARK, el, el.lerp(wr, 0.98), 0.22, (0.22, 0.2), swell=1.25, sides=8)
    bracer(fore, s, el, wr)
    pauldron(s, side)
    if side == "L":
        fist(fore, wr)
    else:
        open_hand(fore, wr)


def leg(s, side):
    x = s * LEG_X
    S.limb(f"thigh.{side}", BARK, (x, HIP + 0.1, -0.02), (x, KNEE, -0.03), (0.26, 0.28), (0.19, 0.2), swell=1.18, sides=8, axis=Y)
    S.loft(f"shin.{side}", DARK, [((x, KNEE + 0.02, -0.03), 0.21), ((x, 0.3, -0.03), 0.19), ((x, 0.12, -0.02), 0.25),
                                  ((x, 0.0, -0.02), 0.31)], sides=8, axis=Y)                                 # trunk flaring into the stump
    mass(f"shin.{side}", ("moss", "moss_dk", "moss_dk"), S.ball((x, KNEE + 0.02, 0.05), (0.24, 0.2, 0.25), n=14),
         jitter=0.06, seed=5 + s)                                                                             # moss knot on the knee pivot
    foot = f"foot.{side}"
    for tip, lift in (((x + s * 0.34, 0.0, 0.34), 0.12), ((x - s * 0.12, 0.0, 0.52), 0.12), ((x + s * 0.2, 0.0, -0.4), 0.1)):     # three arched roots
        rise = Vector((x, 0.16, 0.0)).lerp(Vector(tip), 0.45) + Vector((0, lift, 0))
        mass(foot, DARK, S.ring_points([((x, 0.16, 0.0), 0.18), (rise, 0.13), (tip, 0.08)], sides=5))


def make():
    torso()
    head()
    antlers()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, -0.04), (0, NECK, 0)),
           "head": ((0, NECK, 0.05), (0, 2.55, 0.25))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, -0.03))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, -0.03), (s * LEG_X, ANKLE, -0.03))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.03), (s * LEG_X, 0.06, 0.5))
    return out


H.build("e00C", "biped", PALETTE, make, joints())
