"""Northern Builder (builder_northern, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_northern.py OUT_ID=builder_northern-v2 tools/blender/hand_review.sh builder_northern biped

Same dwarf as tools/blender/units/builder_northern.py (skeleton, pose constants, pick line and build keywords
unchanged): slate parka with a cream fur hem, collar and cuffs, a dark hood with the cream fur horseshoe round the
face, ice-grey beard and goggles, amber lantern on the right hip, the pickaxe held upright outside the right
shoulder, an empty gloved left fist. What changed is the construction, in the language of the Northern parka units
(n011 hood, fur rim, pleated skirt and cuffs; n015 hand closed on a shaft): one skin per mass with a lighter top plane,
a joint on every pivot, a face built forward of the rim (goggles with a dark frame and teal lenses, nose, a broad
beard with a moustache), legs with a knee shield, a tapered boot with a flared collar, toe cap and sole, a
skirt skin with the fur hem as its lower bands, and a pick head drawn as a pick (long curved point ahead, a short
chisel behind, a socket on the haft) between the original's end points.

The right grip is the `hand` word of H.build (not the mesh); the left forearm carries nothing farther than 0.5 m from
its bone (bare fist).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus one step down (or up) each for the facets
    "coat": 0x3A4152, "coat_lt": 0x606B84, "hood": 0x2F3542, "fur": 0xE6D5A6, "beard": 0xC3D2DC,
    "skin": 0xC9B79A, "belt": 0x242932, "gold": 0xE8A030, "boot": 0x363C4A,
    "boot_lt": 0x4F596C, "steel": 0x7483A0, "iron": 0x4A3C36, "glove": 0x333A49,
    "coat_dk": 0x2E3443, "hood_lt": 0x4A5266, "fur_dk": 0xC6B487, "beard_dk": 0xB3C2CC, "steel_dk": 0x56637E,
    "gold_dk": 0xBC7A1C, "skin_dk": 0xA8957A, "glove_lt": 0x444C5E, "iron_lt": 0x5E4E46,
    "lens": 0x42B8D0, "pad": 0x6C7891, "pad_lt": 0x8290A8,
}
COAT = ("coat_lt", "coat", "coat_dk")
HOOD = ("hood_lt", "hood", "hood")
FUR = ("fur", "fur", "fur_dk")
BEARD = ("beard", "beard", "beard_dk")
STEEL = ("steel", "steel", "steel_dk")
LEGS = ("boot_lt", "boot", "boot")
BOOT = ("boot_lt", "boot", "coat_dk")
PAD = ("pad_lt", "pad", "boot_lt")
GLOVE = ("glove_lt", "glove", "glove")

HIP, KNEE, ANKLE, LEG_X = 0.95, 0.56, 0.2, 0.27
WAIST, NECK, TOP = 1.24, 1.92, 2.72
SH_X, SH_Y = 0.56, 1.8
SKIRT_MID = 0.98
RING_X, RING_Y, RING_R = 0.44, 0.3, 0.2

# picareta erguida em guarda limpa POR FORA do ombro direito e do capuz: cabo quase vertical inclinado à frente, cabeça
# curva de aço bem visível de cima e de perfil
PICK_BUTT, PICK_END = (-1.02, 1.18, 0.34), (-1.02, 2.58, 0.68)

# the trunk: (height, half width, front, back)
CHEST = S.body([(1.12, 0.47, 0.41, 0.4), (1.3, 0.48, 0.42, 0.4), (1.6, 0.53, 0.44, 0.42), (1.82, 0.55, 0.42, 0.42),
                (1.94, 0.44, 0.34, 0.35), (2.0, 0.34, 0.28, 0.29)])
#        height, half width, front, back, pleat depth     (bottom up: the first three bands are the fur hem)
SKIRT = ((0.74, 0.55, 0.45, 0.45, 0.0), (0.79, 0.645, 0.545, 0.535, 0.05), (0.93, 0.65, 0.55, 0.54, 0.05),
         (0.99, 0.6, 0.5, 0.49, 0.07), (1.08, 0.55, 0.46, 0.45, 0.04), (1.21, 0.49, 0.42, 0.41, 0.0))


def hem(p):
    """Parka skirt and fur hem follow the thigh of their side."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def sym(points):
    """Both sides of points given on +x."""
    return [(s * x, y, z) for x, y, z in points for s in ((1, -1) if x else (1,))]


def head():
    """Dark hood (one teardrop, tip fallen back), the cream fur horseshoe round the face, and the face forward of it:
    skin, goggles (dark frame, teal lenses) apart from the beard by value and hue, a nose, the broad ice beard with its
    moustache down onto the chest."""
    b = "head"
    S.loft(b, HOOD, [((0, 1.95, -0.12), 0.35, 0.33), ((0, 2.12, -0.14), 0.43, 0.4), ((0, 2.32, -0.14), 0.44, 0.41),
                     ((0, 2.5, -0.16), 0.39, 0.37), ((0, 2.62, -0.2), 0.25, 0.25), ((0, 2.69, -0.29), 0.1, 0.11),
                     ((0, 2.71, -0.34), 0.0)], sides=8, axis=Y)
    # fur rim: the original's horseshoe, tilted back at the crown, one skin thicker over the brow
    ring = []
    for i in range(9):
        t = math.radians(-35 + i * 250 / 8)
        r = RING_R * (0.8 + 0.2 * math.sin(math.radians(i * 180 / 8)))
        ring.append(((RING_X * math.cos(t), 2.22 + RING_Y * math.sin(t), 0.14 - 0.36 * math.sin(t)), r, r * 1.05))
    ring = [(ring[0][0], 0.09, 0.09), *ring[1:-1], (ring[-1][0], 0.09, 0.09)]
    ring[0] = (lerp(ring[0][0], ring[1][0], -0.25), 0.09, 0.09)
    ring[-1] = (lerp(ring[-1][0], ring[-2][0], -0.25), 0.09, 0.09)
    S.sweep(b, FUR, ring, side=Vector((0, 0.36, 0.3)).normalized(), sides=6)
    # face
    S.loft(b, ("skin", "skin", "skin_dk"), [((0, 2.06, 0.12), 0.2, 0.2), ((0, 2.2, 0.13), 0.25, 0.25), ((0, 2.36, 0.11), 0.25, 0.24),
                                            ((0, 2.42, 0.04), 0.16, 0.16)], sides=8, axis=Y)
    # goggles: a dark frame band (strap running back into the fur rim, a thick lower rim) and two lenses proud of it
    S.hull(b, "belt", sym([(0.32, 2.21, 0.12), (0.32, 2.42, 0.12), (0.29, 2.2, 0.33), (0.29, 2.43, 0.29), (0.2, 2.19, 0.49),
                           (0.2, 2.44, 0.44), (0, 2.19, 0.51), (0, 2.44, 0.47)]))
    for s in (1, -1):
        S.hull(b, "lens", [(s * x, y, z) for x, y, z in ((0.05, 2.27, 0.56), (0.05, 2.41, 0.53), (0.25, 2.27, 0.5),
                                                         (0.25, 2.41, 0.47), (0.28, 2.29, 0.38), (0.28, 2.4, 0.36),
                                                         (0.05, 2.28, 0.44), (0.05, 2.41, 0.43))])
    S.hull(b, "skin_dk", sym([(0.07, 2.22, 0.44), (0.06, 2.12, 0.53), (0, 2.23, 0.47), (0, 2.1, 0.58), (0.05, 2.09, 0.42)]))    # nose
    # beard: one ice mass from the cheeks to a blunt point on the chest, a moustache bar over it, both dropped below the
    # goggles' lower rim so the cheeks and nose show between
    S.loft(b, BEARD, [((0, 2.17, 0.26), 0.28, 0.14, 0.12), ((0, 2.05, 0.32), 0.36, 0.19, 0.14), ((0, 1.88, 0.38), 0.32, 0.19, 0.12),
                      ((0, 1.7, 0.42), 0.22, 0.15, 0.08), ((0, 1.54, 0.44), 0.1, 0.08, 0.05), ((0, 1.47, 0.44), 0.0)], sides=8, axis=Y)
    S.hull(b, "beard", sym([(0.31, 2.02, 0.36), (0.27, 2.12, 0.36), (0.14, 2.14, 0.5), (0.2, 1.99, 0.5), (0, 2.13, 0.54),
                            (0, 2.02, 0.56)]))


def torso():
    """One parka skin with the lighter front panel, the cream fur collar as a mantle, the bandolier on the chest."""
    b = "spine"
    S.loft(b, COAT, [CHEST(t) for t in (1.16, 1.3, 1.6, 1.82, 1.94, 2.0)], sides=12, **CHEST.frame)
    S.plate(b, ("pad_lt", "pad", "pad"), CHEST, [(-0.32, 1.3), (0.32, 1.3), (0.5, 1.84), (-0.5, 1.84)])
    S.loft(b, FUR, [((0, 1.82, -0.02), 0.5, 0.42), ((0, 1.87, -0.02), 0.565, 0.47), ((0, 1.95, -0.02), 0.53, 0.44),
                    ((0, 2.04, -0.02), 0.4, 0.34), ((0, 2.07, -0.02), 0.3, 0.26)], sides=10, axis=Y)
    S.band(b, "belt", CHEST, [(0.36, 1.84), (0.02, 1.56), (-0.3, 1.3)], 0.13)                       # bandoleira


def coat():
    """Belt and wedge buckle, the skirt (one pleated skin whose lower bands are the fur hem, soft on the thighs), the
    pouch with its fur flap on the left hip, the amber lantern on the right."""
    b = "pelvis"
    S.belt(b, "belt", CHEST, WAIST - 0.1, WAIST + 0.07, lift=0.035)
    p, n = S.on(CHEST, 0.0, WAIST - 0.02)
    S.box(b, "steel", p + n * 0.04, (0.24, 0.2, 0.08), bevel=0.03, axes=(X, Y, n), taper=0.7)
    rings = [[(u, y, v) for u, v in S.pleated(w, f, k, folds=6, deep=deep)] for y, w, f, k, deep in SKIRT]
    for part in S.skin(b, ("coat", "coat", "coat_dk"), rings, paint=lambda k, _i: ("fur_dk", "fur", "fur")[k] if k < 3 else None):
        H.soft(part, hem)
    S.loft(b, "boot", [((0, 0.8, 0), 0.38, 0.32), ((0, 0.9, 0), 0.44, 0.36), ((0, 1.12, 0), 0.44, 0.36)], sides=8, axis=Y)
    # the fur lining showing where the skirt opens at the front, from the belt to the hem (the sheet's front opening)
    placket = S.hull(b, FUR, [(sx * w, y, z) for sx in (1, -1) for w, y, z in
                              ((0.06, 1.14, 0.48), (0.1, 0.96, 0.6), (0.13, 0.76, 0.61), (0.06, 1.14, 0.36), (0.13, 0.76, 0.48))])
    for part in placket:
        H.soft(part, hem)
    n = Vector((0.55, 0.0, 0.83)).normalized()
    at = Vector((0.37, WAIST - 0.14, 0.34))
    S.box(b, ("boot_lt", "boot_lt", "boot"), at, (0.28, 0.27, 0.18), bevel=0.04, axes=(Y.cross(n), Y, n), taper=0.85)
    S.box(b, "fur", at + Y * 0.08 + n * 0.025, (0.3, 0.13, 0.18), bevel=0.03, axes=(Y.cross(n), Y, n), taper=0.85)
    lo, hi = Vector((-0.36, 0.78, 0.5)), Vector((-0.36, 1.3, 0.5))
    S.lathe(b, "iron", lo, hi, [(0.1, 0.0), (0.15, 0.04), (0.15, 0.1)], sides=6)
    S.lathe(b, ("gold", "gold", "gold_dk"), lo, hi, [(0.14, 0.08), (0.23, 0.16), (0.23, 0.58), (0.17, 0.7), (0.08, 0.78)], sides=6)
    S.lathe(b, "iron", lo, hi, [(0.14, 0.7), (0.1, 0.82), (0.07, 1.0), (0.0, 1.02)], sides=6)


def rings(sections, sides=8, **frame):
    """loft's rings as point lists, for S.skin (a tone per band)."""
    pts = S.ring_points(sections, sides, **frame)
    return [pts[i:i + sides] for i in range(0, len(pts), sides)]


def leg(s, side):
    """Short thick leg in three built masses: a padded trouser thigh that swells and closes into the knee, a knee
    shield on the pivot, and a tall boot drawn as one skin from the ankle up the tapered shin to a flared, lighter collar
    under the pad; the foot one skin from heel to a lighter toe cap, on a crampon-steel sole with a heel step and a
    toe spring."""
    x = s * 0.28
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.04, 0)), Vector((x, KNEE, 0.01)), Vector((x, ANKLE, 0))
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    S.loft(t, LEGS, [(hip.lerp(knee, -0.08), 0.21, 0.22), (hip.lerp(knee, 0.12), 0.27, 0.29, 0.27),
                     (hip.lerp(knee, 0.5) + Vector((s * 0.02, 0, 0.01)), 0.28, 0.3, 0.27),
                     (hip.lerp(knee, 0.86), 0.23, 0.24, 0.22), (hip.lerp(knee, 1.06), 0.18, 0.19)], sides=8)
    S.joint(sh, "boot", knee, 0.2, 0.2, grow=1.02, n=12)
    # knee pad: a shield on the pivot, bulging at the kneecap, chamfered at the top, wrapping the knee's sides
    S.hull(sh, PAD, [(x + o * w, y, z) for o in (-1, 1) for w, y, z in
                     ((0.15, 0.73, 0.12), (0.18, 0.69, 0.22), (0.21, 0.59, 0.26), (0.19, 0.5, 0.25), (0.11, 0.45, 0.22),
                      (0.22, 0.61, 0.04), (0.19, 0.48, 0.06))] + [(x, 0.58, 0.32), (x, 0.67, 0.29), (x, 0.5, 0.29)])
    # boot: ankle, shin narrowing to the calf's swell behind, then the collar flaring out and turned over at the top
    boot = rings([((x, 0.1, 0.0), 0.17, 0.17, 0.19), ((x, 0.19, 0.0), 0.145, 0.15, 0.155), ((x, 0.28, 0.0), 0.18, 0.175, 0.215),
                  ((x, 0.35, 0.0), 0.2, 0.19, 0.225), ((x, 0.37, 0.0), 0.24, 0.235, 0.26), ((x, 0.44, 0.0), 0.25, 0.24, 0.265),
                  ((x, 0.46, 0.0), 0.2, 0.2, 0.21)], sides=8, axis=Y)
    for part in S.skin(sh, BOOT, boot, paint=lambda k, _i: ("boot_lt", "pad")[k - 4] if k >= 4 else None):
        H.soft(part, lambda p, sh=sh, f=f: {sh: 1.0} if p[1] > 0.2 else {sh: 0.5, f: 0.5})
    S.loft(sh, "boot", [(knee.lerp(ankle, -0.05), 0.17, 0.18), (knee.lerp(ankle, 0.2), 0.19, 0.19, 0.21),
                        (knee.lerp(ankle, 0.45), 0.18, 0.18, 0.2)], sides=8)                       # trouser into the collar
    S.joint(f, "boot", ankle, 0.14, 0.14, grow=1.0, n=12)
    # foot: heel, high instep, then the toe cap in the lighter tone
    foot = rings([((x, 0.11, -0.26), 0.14, 0.07, 0.07), ((x, 0.14, -0.2), 0.19, 0.12, 0.1), ((x, 0.16, 0.02), 0.21, 0.14, 0.11),
                  ((x, 0.13, 0.2), 0.215, 0.1, 0.09), ((x, 0.125, 0.33), 0.215, 0.095, 0.085), ((x, 0.115, 0.44), 0.18, 0.08, 0.075),
                  ((x, 0.11, 0.5), 0.11, 0.05, 0.05)], sides=8, side=X, front=Y, axis=Z)
    S.skin(f, BOOT, foot, paint=lambda k, _i: "boot_lt" if k >= 3 else None)
    S.loft(f, "steel_dk", [((x, 0.045, -0.28), 0.15, 0.045), ((x, 0.045, -0.12), 0.2, 0.045), ((x, 0.03, -0.06), 0.2, 0.03),
                           ((x, 0.03, 0.26), 0.235, 0.03), ((x, 0.04, 0.44), 0.205, 0.035), ((x, 0.06, 0.53), 0.12, 0.03)],
           sides=4, side=X, front=Y, axis=Z, shape="rect")


def sleeve(side, shoulder, elbow, wrist):
    """A parka arm: lighter shoulder cap on the pivot, upper sleeve, elbow ball, forearm, a thick fur cuff."""
    a, f = f"arm.{side}", f"forearm.{side}"
    S.hull(a, ("coat_lt", "coat_lt", "coat"), S.ball(shoulder + Vector((0, 0.02, 0)), (0.26, 0.21, 0.26), n=14))
    S.limb(a, COAT, shoulder, elbow, (0.21, 0.22), (0.19, 0.19), swell=1.08)
    S.joint(f, "coat_lt", elbow, 0.19, 0.19, grow=1.08, n=12)
    S.limb(f, COAT, elbow, elbow.lerp(wrist, 0.75), 0.19, 0.18, swell=1.12)
    S.loft(f, FUR, [(elbow.lerp(wrist, 0.5), 0.17), (elbow.lerp(wrist, 0.58), 0.225), (elbow.lerp(wrist, 0.96), 0.24),
                    (elbow.lerp(wrist, 1.06), 0.17)], sides=6)


def grip_hand(bone, tone, at, axis, knuckles, r=0.11, dark=None):
    """A hand closed on a shaft at `at` (the Northern trolls' grip_hand, tools/v2/units/n015.py): the back of the hand
    as one mass, three fingers stacked along the shaft on the `knuckles` side, the thumb crossing over them."""
    c, d = Vector(at), Vector(axis).normalized()
    k = Vector(knuckles)
    k = (k - d * k.dot(d)).normalized()
    t = d.cross(k)
    S.hull(bone, tone, S.ball(c - k * (r * 0.25), (r * 1.2, r * 1.25, r * 1.1), n=12, axis=d))
    for i in (-1, 0, 1):
        S.box(bone, dark or tone, c + d * (i * r * 0.72) + k * (r * 0.72), (r * 2.2, r * 0.62, r * 1.0), bevel=r * 0.18, axes=(t, d, k))
    S.loft(bone, dark or tone, [(c - d * (r * 0.9) + t * (r * 0.9), r * 0.4), (c + d * (r * 0.3) + k * (r * 1.25) + t * (r * 0.4), r * 0.36),
                                (c + d * (r * 0.9) + k * (r * 1.2) - t * (r * 0.3), r * 0.2)], sides=5)


def left_arm():
    """The free arm, hanging: a closed mitten fist (knuckle block out, thumb forward)."""
    wr = Vector((0.76, 1.0, 0.04))
    sleeve("L", Vector((SH_X + 0.02, SH_Y + 0.05, 0)), Vector((0.76, 1.24, -0.04)), wr)
    c = Vector((0.76, 0.88, 0.07))
    S.hull("forearm.L", GLOVE, S.ball(c, (0.17, 0.19, 0.2), n=14))
    S.box("forearm.L", "glove", c + Vector((0.07, -0.07, 0.05)), (0.24, 0.2, 0.3), bevel=0.05)
    S.loft("forearm.L", "glove_lt", [(c + Vector((-0.1, 0.06, 0.12)), 0.07), (c + Vector((-0.12, -0.06, 0.2)), 0.07),
                                     (c + Vector((-0.1, -0.15, 0.2)), 0.04)], sides=5)


def right_arm():
    """The arm raised on the pick's haft, the glove closed round it."""
    wr = Vector((-0.98, 1.54, 0.42))
    sleeve("R", Vector((-SH_X - 0.02, SH_Y + 0.05, 0)), Vector((-0.84, 1.27, 0.07)), wr)
    grip = lerp(PICK_BUTT, PICK_END, 0.28)
    aim = tuple(e - b for b, e in zip(PICK_BUTT, PICK_END))
    grip_hand("forearm.R", "glove", grip, aim, (0, -0.3, 1), r=0.15, dark="glove_lt")


def pick():
    """The pickaxe on the original's line, its end pieces where they were (pommel, eye cap, the point's tip and the
    chisel's edge): a turned haft that swells in the hand, a socket collar, and a head drawn as a pick: a long point
    curving down ahead, a short flaring chisel behind."""
    f = "forearm.R"
    H.frustum(f, "steel", lerp(PICK_BUTT, PICK_END, -0.06), lerp(PICK_BUTT, PICK_END, 0.04), (0.11, 0.11), (0.16, 0.16), sides=6)   # pomo
    S.lathe(f, ("iron_lt", "iron", "iron"), PICK_BUTT, PICK_END, [(0.11, 0.0), (0.125, 0.2), (0.125, 0.4), (0.105, 0.7), (0.11, 0.9)], sides=6)
    S.lathe(f, "steel_dk", PICK_BUTT, PICK_END, [(0.12, 0.8), (0.165, 0.84), (0.175, 0.92)], sides=6)
    H.frustum(f, "steel", lerp(PICK_BUTT, PICK_END, 0.9), lerp(PICK_BUTT, PICK_END, 1.06), (0.17, 0.17), (0.13, 0.13), sides=6)    # olho da picareta
    x = PICK_END[0]
    head = [((x, 2.38, 1.22), 0.05, 0.05), ((x, 2.5, 1.03), 0.11, 0.115), ((x, 2.585, 0.84), 0.15, 0.16), ((x, 2.6, 0.7), 0.165, 0.165),
            ((x, 2.585, 0.56), 0.15, 0.16), ((x, 2.5, 0.36), 0.16, 0.115), ((x, 2.36, 0.18), 0.16, 0.06)]
    S.sweep(f, STEEL, head, side=X, sides=6)


def make():
    head()
    torso()
    coat()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    left_arm()
    right_arm()
    pick()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * 0.76, 1.2, 0))
        out[f"forearm.{side}"] = ((s * 0.76, 1.2, 0), (s * 0.76, 0.8, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * 0.28, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.28, KNEE, 0), (s * 0.28, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.28, ANKLE, 0), (s * 0.28, 0.06, 0.5))
    out["arm.R"] = ((-SH_X, SH_Y, 0), (-0.84, 1.28, 0.06))
    out["forearm.R"] = ((-0.84, 1.28, 0.06), (-1.00, 1.60, 0.44))
    return out


H.build("builder_northern", "biped", PALETTE, make, joints(), hand="R:0.00,0.34,1.40", own_arm=True, faced=True,
        dropped="ground", flat=True)
