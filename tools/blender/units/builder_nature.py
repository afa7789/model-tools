"""Nature Mushroom Builder (builder_nature, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_nature.py OUT_ID=builder_nature-v2 tools/blender/hand_review.sh builder_nature biped

The same walking stump as tools/blender/units/builder_nature.py: bark body, the golden mushroom cap with a pale rim
and four cream spots tilted back off the knot face (dark eyes, a twig nose pointing where it looks), moss on both
shoulders, a vine belt with the seed pouch, the wooden bucket hanging from the right fist by its iron bail, the left
arm wound in vine with the brass tap on the forearm and twig fingers, legs that flare into root stumps.
Construction: trunk, hips and head are lofted skins toned by facet, the cap is ONE skin with an uneven rim (gills,
rim and dome painted per band) and its spots are flat plates on the dome, the moss is two cut boulders, every pivot
carries a joint mass, the vine is a real coil swept round the arm, bucket and tap are turned parts.
Skeleton, pose constants and the build call are the original's. The grip comes from data/hand_grip.tsv (L bare,
R still), not from the mesh; the bucket, the tap and the twig fingers still end where the original's did.
"""
import itertools
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    # the original's tones
    "bark": 0x6B4426, "bark_dk": 0x553520, "bark_lt": 0x805434, "moss": 0x6A8A3E, "moss_dk": 0x557030,
    "cap": 0xD2A22A, "cap_dk": 0xA87C22, "rim": 0xF0E2A0, "spot": 0xFAF0CC, "glow": 0xEEF59A, "eye": 0x3A2414,
    "vine": 0xB09A50, "brass": 0xF2C83C, "bucket": 0xD2B06A, "bucket_dk": 0x9A7A40, "iron": 0x4E4A46,
    # facet steps of the same masses
    "moss_lt": 0x7A9C44, "brass_dk": 0xC79A28, "vine_dk": 0x8E7A3C, "heart": 0xBC8E5E,
}
BARK = ("bark_lt", "bark", "bark_dk")           # trunk, arms, thighs
DARK = ("bark", "bark_dk", "bark_dk")           # root stumps: dark feet
KNOT = ("bark_lt", "bark_lt", "bark")           # knots, fists
FACE = ("heart", "heart", "bark_lt")            # the face: pale heartwood under the cap, the dark eyes read on it
MOSS = ("moss_lt", "moss", "moss_dk")
CAP = ("cap", "cap", "cap_dk")
BRASS = ("brass", "brass", "brass_dk")

HIP, KNEE, ANKLE, NECK, TOP = 1.0, 0.5, 0.15, 1.95, 2.75
LEG_X, SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.33, 0.62, 1.92, 0.8, 1.3, 0.85
FZ = 0.34       # antebraços e balde à frente do tronco: o perfil ganha frente e costas

# the trunk, (height, half width, front, back): a stump, widest under the shoulders
HIPS = S.body([(0.8, 0.46, 0.36, 0.36), (0.98, 0.58, 0.43, 0.42), (1.36, 0.5, 0.4, 0.37)])
CHEST = S.body([(1.28, 0.48, 0.39, 0.36), (1.55, 0.56, 0.44, 0.39), (1.82, 0.66, 0.45, 0.42), (1.98, 0.56, 0.4, 0.38),
                (2.08, 0.38, 0.32, 0.3)])

# the cap: 0.85x, tilted 26 degrees back and set back, so the knot face and the shoulder moss stay uncovered
TILT = math.radians(26)
CAP_BASE = Vector((0, 2.2, -0.28))
CAP_AXIS = Vector((0, math.cos(TILT), -math.sin(TILT)))
CAP_FRONT = Vector((0, math.sin(TILT), math.cos(TILT)))
CAP_RINGS = ((0.3, -0.12), (0.63, -0.03), (0.69, 0.02), (0.715, 0.1), (0.695, 0.215), (0.62, 0.29), (0.46, 0.39), (0.24, 0.46),
             (0.0, 0.5))                                                                     # (radius, height on the axis)
CAP_WAVE = (1.0, 1.05, 0.97, 1.03, 1.0, 0.95, 1.04, 0.96, 0.97, 1.03)                        # the rim is not a circle
CAP_PAINT = ("glow", "glow", "rim", "rim")                                                  # gills, lip; the dome is CAP


def radial(angle):
    return X * math.cos(angle) + CAP_FRONT * math.sin(angle)


def dome(angle, h):
    """(point, outward normal) of the cap's dome at `angle` round the axis and height h on it."""
    (r0, h0), (r1, h1) = next((a, b) for a, b in itertools.pairwise(CAP_RINGS[4:]) if h <= b[1])
    r = r0 + (r1 - r0) * (h - h0) / (h1 - h0)
    out = radial(angle)
    return CAP_BASE + CAP_AXIS * h + out * r, (out * (h1 - h0) + CAP_AXIS * (r0 - r1)).normalized()


def spot(centre, normal, size, sag):
    """A cream spot painted on the cap: a flat, uneven plate lying in the dome's surface."""
    u = normal.cross(X if abs(normal.x) < 0.9 else Y).normalized()
    v = normal.cross(u)
    pts = [centre + normal * 0.035, centre - normal * 0.1]
    for j, k in enumerate((1.0, 0.86, 1.08, 0.92, 1.0, 0.84, 1.06)):
        a = j * 2 * math.pi / 7
        p = centre + (u * math.cos(a) + v * math.sin(a)) * size * k
        pts += [p + normal * (0.03 - sag), p - normal * 0.1]
    S.hull("head", "spot", pts)


def cap():
    rings = []
    for r, h in CAP_RINGS:
        wave = [1 + (w - 1) * min(1.0, r / 0.6) for w in CAP_WAVE]
        rings.append([CAP_BASE + CAP_AXIS * h + radial(i * 2 * math.pi / 10) * r * wave[i] for i in range(10)])
    S.skin("head", CAP, rings, paint=lambda k, i: CAP_PAINT[k] if k < len(CAP_PAINT) else None)
    for degrees, h, size in ((90, 0.36, 0.22), (210, 0.37, 0.22), (330, 0.36, 0.23)):          # three on the dome, one on top
        spot(*dome(math.radians(degrees), h), size, 0.035)
    spot(CAP_BASE + CAP_AXIS * 0.455 - CAP_FRONT * 0.05, CAP_AXIS, 0.2, 0.06)


def head():
    """The head is the top of the stump; the face is a lighter knot with a brow, two large dark eyes and the twig
    nose that says where it looks."""
    S.loft("head", BARK, [((0, 1.88, 0.08), 0.33, 0.31), ((0, 2.05, 0.07), 0.35, 0.33), ((0, 2.27, 0.04), 0.3, 0.27)], sides=8, axis=Y)
    # the knot face stands forward of the cap's rim and leans back 15 degrees toward the match camera; its corners are
    # chamfered so each eye shows on the front and, turned 35 degrees out, in profile
    face = [(0.28, 2.26, 0.24), (0.3, 2.1, 0.28), (0.2, 1.92, 0.3), (0.2, 2.28, 0.44), (0.21, 2.1, 0.5), (0.15, 1.92, 0.55)]
    S.mass("head", FACE, [(s * x, y, z) for s in (-1, 1) for x, y, z in face] + [(0, 2.31, 0.46), (0, 1.89, 0.57)])
    S.box("head", "bark_dk", (0, 2.315, 0.445), (0.48, 0.06, 0.1), bevel=0.02)                                      # brow band
    for s in (-1, 1):
        n = Vector((s * 0.57, 0.25, 0.82)).normalized()
        u = Y.cross(n).normalized()
        S.box("head", "eye", Vector((s * 0.175, 2.12, 0.495)), (0.15, 0.2, 0.12), bevel=0.04, axes=(u, n.cross(u), n))
    S.limb("head", "bark_lt", (0, 1.99, 0.5), (0, 2.1, 0.88), (0.11, 0.1), 0.055, sides=6)                     # twig nose
    cap()


def torso():
    S.loft("pelvis", BARK, [HIPS(t) for t in (0.8, 0.98, 1.36)], sides=10, **HIPS.frame)
    S.loft("spine", BARK, [CHEST(t) for t in (1.28, 1.55, 1.82, 1.98, 2.08)], sides=10, **CHEST.frame)
    S.plate("spine", "bark_lt", CHEST, [(-0.2, 1.46), (0.2, 1.44), (0.3, 1.7), (0.06, 1.8), (-0.26, 1.72)])       # pale heartwood
    S.plate("spine", "bark_dk", CHEST, [(-0.12, 1.42), (0.16, 1.5), (0.22, 1.88), (-0.16, 1.82)], face=-1)       # old scar, back
    S.belt("pelvis", "vine", HIPS, 1.22, 1.38, lift=0.05, sides=10)                                              # vine girdle
    p, n = S.on(HIPS, 0.33, 1.1)                                                                                 # seed pouch
    across = Y.cross(n).normalized()
    S.box("pelvis", "bucket_dk", p + n * 0.07, (0.3, 0.3, 0.2), bevel=0.05, axes=(across, Y, n), taper=0.85)
    S.box("pelvis", "bucket", p + n * 0.09 + Y * 0.1, (0.33, 0.15, 0.22), bevel=0.04, axes=(across, Y, n))
    for s in (-1, 1):                                                                                            # shoulder moss
        S.mass("spine", MOSS, S.ball((s * 0.66, 2.01, 0.13), (0.43, 0.3, 0.42), n=16), cuts=[((0, 1.76, 0), (0, -1, 0))],
               jitter=0.07, seed=4 + s)


def leg(s, side):
    """A trunk of a leg: thigh, a knot on the knee, a shin that flares into the root stump and three arched roots."""
    x, k = s * LEG_X, s * LEG_X * 1.1
    S.limb(f"thigh.{side}", BARK, (x, HIP + 0.08, 0), (k, KNEE, 0), (0.36, 0.37), (0.31, 0.32), swell=1.06, sides=8)
    sh, ft = f"shin.{side}", f"foot.{side}"
    S.mass(sh, KNOT, S.ball((k, KNEE, 0.2), (0.2, 0.2, 0.17), n=12))
    S.loft(sh, BARK, [((k, KNEE + 0.06, 0), 0.31), ((k, 0.34, 0), 0.29), ((k, ANKLE + 0.02, 0), 0.35)], sides=8, axis=Y)
    S.loft(ft, DARK, [((k, 0.27, 0), 0.34), ((k, 0.12, 0.02), 0.41, 0.43, 0.4), ((k, 0.0, 0.02), 0.46, 0.48, 0.44)], sides=8, axis=Y)
    for dx, dz in ((s * 0.44, 0.3), (-s * 0.04, 0.62), (s * 0.3, -0.46)):
        tip = Vector((k + dx, 0.09, dz))
        rise = Vector((k, 0.2, 0)).lerp(tip, 0.5) + Y * 0.1
        S.mass(ft, DARK, S.ring_points([((k, 0.2, 0), 0.18), (rise, 0.16), (tip, 0.09)], sides=5))


def branch(side, s):
    """An arm that is a branch: shoulder on the pivot, an elbow knot with a spur, a forearm that swells. Returns the
    elbow and the wrist."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y + 0.05, 0)), Vector((s * EL_X, EL_Y, -0.04)), Vector((s * EL_X, 1.0, FZ))
    S.joint(up, "bark", sh, 0.26, 0.26, grow=1.05)
    S.limb(up, BARK, sh, el, 0.26, 0.2, swell=1.1, sides=8)
    S.mass(fore, KNOT, [*S.ball(el, 0.22, n=14), el + Vector((s * 0.1, 0.02, -0.34))])
    S.limb(fore, BARK, el, wr, 0.2, 0.17, swell=1.2, sides=8)
    return el, wr


def coil(bone, a, b, r0, r1, turns, phase=0.0, tube=0.07):
    """The vine wound round a limb from a to b: one skin swept along a helix."""
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    u = d.cross(Z).normalized()
    v = d.cross(u)
    n = round(turns * 8)
    sections, fronts = [], []
    for i in range(n + 1):
        t = i / n
        ang = phase + turns * 2 * math.pi * t
        out = u * math.cos(ang) + v * math.sin(ang)
        size = tube * (0.45 if i in (0, n) else 1.0)
        sections.append((a.lerp(b, t) + out * (r0 + (r1 - r0) * t), size))
        fronts.append(out)
    S.sweep(bone, ("vine", "vine", "vine_dk"), sections, fronts=fronts, sides=5)


def arm_bucket():
    """The right arm carries the bucket: the fist closed on the top of the iron bail, the bucket hanging under it."""
    f = "forearm.R"
    branch("R", -1)
    c = Vector((-EL_X, 0.99, FZ + 0.01))
    S.mass(f, KNOT, [*S.ball(c, (0.21, 0.16, 0.19), n=14), c + Vector((0.12, -0.03, 0.23)), c + Vector((-0.12, -0.03, 0.23))])
    S.limb(f, "bark", c + Vector((0.17, 0.05, 0.04)), c + Vector((0.1, -0.1, 0.2)), 0.07, 0.05, sides=5)            # thumb
    a, b = Vector((-EL_X, 0.26, FZ)), Vector((-EL_X, 0.72, FZ))
    S.lathe(f, ("bucket_dk", "bucket", "bucket_dk"), a, b, [(0.25, 0.0), (0.285, 0.07), (0.37, 0.93)], sides=10)     # staves, dark inside
    S.lathe(f, "bucket_dk", a, b, [(0.3, 0.1), (0.32, 0.13), (0.335, 0.27), (0.315, 0.3)], sides=10)                 # hoop
    S.ring(f, "bucket", a.lerp(b, 0.95), Y, 0.31, 0.07, segments=10, sides=4, squash=0.8)                          # thick rim
    bail = [(-0.32, 0.7), (-0.31, 0.84), (-0.17, 0.98), (0.17, 0.98), (0.31, 0.84), (0.32, 0.7)]
    H.chain(f, "iron", [(-EL_X + dx, y, FZ) for dx, y in bail], [(0.065, 0.065)] * len(bail), sides=5)
    for s in (-1, 1):
        S.box(f, "iron", (-EL_X + s * 0.345, 0.69, FZ), (0.07, 0.16, 0.16), bevel=0.03)                              # the bail's ears


TAP_OUT = Vector((math.cos(math.radians(30)), 0, math.sin(math.radians(30))))    # out of the arm and a little forward


def tap(z):
    """The brass tap standing out of the left forearm, the concept's garden faucet: a dark collar on the vine, a valve
    body, a spout that bends down at the end and a cross handle on top (a + from the match camera). It points out and
    30 degrees forward, so the bend reads from the front and in profile, and stays inside the original's reach."""
    f, o, d = "forearm.L", Vector((EL_X, 1.14, z)), TAP_OUT
    side = Vector((-d.z, 0, d.x))
    S.lathe(f, "brass_dk", o + d * 0.18, o + d * 0.3, [(0.15, 0.0), (0.17, 0.4), (0.17, 0.75), (0.13, 1.0)], sides=8)  # collar
    S.lathe(f, BRASS, o + d * 0.28, o + d * 0.58, [(0.11, 0.0), (0.14, 0.3), (0.15, 0.55), (0.12, 0.85), (0.11, 1.0)], sides=8)
    S.sweep(f, BRASS, [(o + d * 0.52, 0.11), (o + d * 0.63, 0.11), (o + d * 0.7 - Y * 0.07, 0.1), (o + d * 0.72 - Y * 0.19, 0.095),
                       (o + d * 0.72 - Y * 0.25, 0.11)], side=side, sides=6)                                  # the spout bends down
    h = o + d * 0.42 + Y * 0.24
    S.lathe(f, "brass_dk", o + d * 0.42 + Y * 0.1, h, [(0.065, 0.0), (0.055, 1.0)], sides=6)                    # stem
    for bar in ((d + side).normalized(), (d - side).normalized()):                                              # cross handle
        S.loft(f, BRASS, [(h + bar * t, r) for t, r in ((-0.2, 0.05), (-0.16, 0.08), (-0.08, 0.055), (0.08, 0.055), (0.16, 0.08),
                                                        (0.2, 0.05))], sides=6, axis=bar)


def arm_vine():
    """The left arm, wound in vine from the shoulder to the wrist: an open hand with three twig fingers."""
    f = "forearm.L"
    el, wr = branch("L", 1)
    S.loft(f, KNOT, [(wr + Vector((0, 0.03, 0)), 0.13, 0.11), (wr + Vector((0, -0.12, 0.03)), 0.19, 0.12),
                     (wr + Vector((0, -0.26, 0.07)), 0.18, 0.11), (wr + Vector((0, -0.33, 0.09)), 0.1, 0.07)], sides=6)
    S.limb(f, "bark_lt", wr + Vector((0, -0.06, 0.09)), wr + Vector((-0.04, -0.2, 0.25)), 0.065, 0.04, sides=5)   # thumb
    for dx in (-0.11, 0.01, 0.13):                                                                              # twig fingers
        S.limb(f, "bark_dk", (EL_X + dx, 0.74, FZ + 0.08), (EL_X + dx * 1.5, WR_Y - 0.42, FZ + 0.2), 0.07, 0.025, sides=5)
    coil(f, el.lerp(wr, 0.2), el.lerp(wr, 0.95), 0.25, 0.22, 1.9, phase=0.6, tube=0.08)
    coil("arm.L", Vector((SH_X + 0.03, 1.8, 0)), el.lerp(Vector((SH_X, SH_Y, 0)), 0.12), 0.27, 0.25, 1.6, phase=2.0, tube=0.08)
    tap(el.lerp(wr, 0.5).z)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_bucket()
    arm_vine()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.35, 0)), "spine": ((0, 1.35, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, -0.04))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, -0.04), (s * EL_X, WR_Y, FZ))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X * 1.1, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X * 1.1, KNEE, 0), (s * LEG_X * 1.1, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X * 1.1, ANKLE, 0), (s * LEG_X * 1.1, 0.06, 0.5))
    return out


H.build("builder_nature", "biped", PALETTE, make, joints())
