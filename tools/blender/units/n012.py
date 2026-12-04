"""Wandigoo (n012), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n012.py OUT_ID=n012-v2 tools/blender/hand_review.sh n012 biped

A white yeti-ape of shaped masses: the trunk is one skin (narrow waist, wide shoulders) under a brown fur mantle that
is one skin too (shoulder cape, blunt hump, a drape down the back); the head is a white skull hull framing a purple
face with an open mouth; an arm is a mantle cap on the shoulder pivot, a white upper arm, an elbow ball, a brown fur
forearm, a big purple fist and three thick claws; the pack is two logs lashed once, a wrench drawn in outline and the
orange lantern on top. Skeleton, joints, pose constants and build keywords are the original's
(tools/blender/units/n012.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import Y, Z  # noqa: E402

PALETTE = {
    "white": 0xE6E4F0, "white_dk": 0xC4C0D6, "purple": 0x6A5A8A, "mantle": 0x8E4F22, "mantle_dk": 0x6B3A1A,
    "claw": 0xEADCB8, "orange": 0xF28A1E, "steel": 0x7A7A82, "wood": 0x8A7A66, "rope": 0x4A3A30, "mouth": 0x3A1020,
    "lamp": 0x3A2E2A,
    "white_sh": 0xA9A4C0, "mantle_lt": 0xA9632C, "purple_lt": 0x8271A6, "purple_dk": 0x524470, "wood_dk": 0x6A5C4C,
    "orange_dk": 0xC9690F, "steel_lt": 0x9A9AA4,
}
FUR = ("white", "white", "white_dk")
SHADE = ("white", "white_dk", "white_sh")
MANTLE = ("mantle_lt", "mantle", "mantle_dk")
SKIN = ("purple_lt", "purple", "purple_dk")
WOOD = ("wood", "wood", "wood_dk")

HIP, KNEE, ANK = (0.3, 1.0, -0.1), (0.38, 0.5, 0.15), (0.4, 0.1, -0.1)
# pose do papel brute: punhos pendendo à frente dos joelhos (o clipe inclina o tronco 16 graus e traz os punhos para
# trás e para baixo: por isso ficam altos e bem à frente aqui)
SH, EL, WR, FIST = (0.65, 1.58, 0.2), (0.86, 1.12, 0.42), (0.84, 0.78, 0.86), (0.84, 0.52, 1.0)

HIPS = [(1, 0), (0.8, 0.75), (0.25, 1), (-0.25, 1), (-0.8, 0.75), (-1, 0), (-0.7, -0.85), (0, -1), (0.7, -0.85)]


def sym(points):
    """Both sides of points given on +x."""
    return [(s * x, y, z) for x, y, z in points for s in ((1, -1) if x else (1,))]


def head():
    # skull: one white hull from the crown down round the face, a blunt crest on top
    skull = S.ring_points([((0, 1.9, 0.12), 0.22, 0.18), ((0, 1.79, 0.36), 0.33, 0.3), ((0, 1.64, 0.6), 0.3, 0.25)], sides=8)
    S.hull("head", FUR, [*skull, (0, 1.99, 0.3), (0, 1.93, 0.5)])
    # face: brow to upper lip, one purple wedge standing out of the fur
    S.hull("head", SKIN, sym([(0.26, 1.8, 0.62), (0.24, 1.72, 0.8), (0.17, 1.62, 0.9), (0.2, 1.52, 0.88), (0.27, 1.52, 0.6),
                              (0.3, 1.64, 0.56), (0, 1.7, 0.89)]))
    S.hull("head", "mouth", sym([(0.18, 1.54, 0.84), (0.16, 1.34, 0.8), (0.22, 1.54, 0.58), (0.2, 1.34, 0.58)]))
    S.hull("head", ("purple", "purple_dk", "purple_dk"),
           sym([(0.23, 1.38, 0.5), (0.19, 1.37, 0.83), (0.15, 1.24, 0.78), (0.19, 1.26, 0.5), (0, 1.36, 0.9), (0, 1.22, 0.8)]))
    S.hull("head", ("purple", "purple_dk", "purple_dk"),
           sym([(0.3, 1.8, 0.6), (0.29, 1.86, 0.66), (0.27, 1.78, 0.84), (0, 1.9, 0.7), (0, 1.8, 0.9), (0, 1.76, 0.7)]))     # heavy brow
    for s in (-1, 1):
        S.box("head", "orange", (s * 0.13, 1.69, 0.83), (0.12, 0.08, 0.09), bevel=0.015)
        S.loft("head", "claw", [((s * 0.12, 1.53, 0.85), 0.055), ((s * 0.12, 1.39, 0.89), 0.0)], sides=4)     # upper fangs
        S.loft("head", "claw", [((s * 0.13, 1.36, 0.8), 0.05), ((s * 0.13, 1.48, 0.85), 0.0)], sides=4)  # lower tusks


def mantle():
    """Brown fur mantle, one skin: drape down the back, cape over the shoulders, blunt hump."""
    rows = [((0, 1.32, -0.34), 0.38, 0.06, 0.1), ((0, 1.56, -0.3), 0.56, 0.14, 0.17), ((0, 1.7, -0.14), 0.74, 0.3, 0.35),
            ((0, 1.86, -0.12), 0.77, 0.35, 0.38), ((0, 2.04, -0.16), 0.6, 0.31, 0.34), ((0, 2.16, -0.2), 0.38, 0.22, 0.24),
            ((0, 2.21, -0.22), 0.16, 0.1, 0.1)]
    S.loft("spine", MANTLE, rows, sides=10, axis=Y)
    for s in (-1, 1):                                   # two torn tips of the hem
        S.hull("spine", ("mantle", "mantle", "mantle_dk"), [(s * 0.1, 1.4, -0.3), (s * 0.4, 1.42, -0.3), (s * 0.12, 1.4, -0.44),
                                                            (s * 0.36, 1.42, -0.44), (s * 0.3, 1.1, -0.42), (s * 0.24, 1.14, -0.34)])


def pack():
    """Two logs lashed once, a wrench across them, the orange lantern (the accent) on top, in the middle."""
    for seed, (a, b, ra, rb) in enumerate((((-0.36, 1.77, -0.58), (0.3, 1.72, -0.61), 0.17, 0.12),
                                           ((0.38, 1.5, -0.61), (-0.26, 1.55, -0.58), 0.15, 0.11))):      # split logs, unequal ends
        a, b = Vector(a), Vector(b)
        S.hull("spine", WOOD, S.ring_points([(a, ra * 0.6), (a.lerp(b, 0.08), ra), (a.lerp(b, 0.55), ra * 0.95), (b, rb)], sides=5),
               jitter=0.07, seed=seed + 4)
    S.loft("spine", "rope", [((0.03, 1.33, -0.6), 0.06, 0.12), ((0.03, 1.4, -0.6), 0.06, 0.2), ((0.01, 1.64, -0.6), 0.055, 0.16),
                             ((0.0, 1.86, -0.6), 0.06, 0.21), ((0.0, 1.93, -0.6), 0.06, 0.12)], shape="rect", axis=Y)     # one lashing
    a, b = Vector((0.32, 1.42, -0.76)), Vector((-0.42, 2.06, -0.62))
    u = (b - a).normalized()
    v = u.cross(Z).normalized()
    wrench = [(0, -0.055), (0.66, -0.055), (0.74, -0.14), (0.98, -0.14), (0.98, -0.055), (0.84, -0.055), (0.84, 0.055),
              (0.98, 0.055), (0.98, 0.14), (0.74, 0.14), (0.66, 0.055), (0, 0.055)]
    S.profile("spine", ("steel_lt", "steel", "steel"), wrench, 0.1, origin=a, u=u, v=v)
    lo, hi = (0, 1.88, -0.57), (0, 2.34, -0.57)
    S.lathe("spine", "lamp", lo, hi, [(0.12, 0), (0.2, 0.04), (0.2, 0.17)], sides=6)
    S.lathe("spine", ("orange", "orange", "orange_dk"), lo, hi, [(0.17, 0.16), (0.2, 0.5), (0.225, 0.84), (0.15, 0.9)], sides=6)
    S.lathe("spine", "lamp", lo, hi, [(0.11, 0.88), (0.1, 0.94), (0.04, 1.0)], sides=6)


def torso():
    S.loft("pelvis", SHADE, [((0, 0.86, -0.1), 0.3, 0.24), ((0, 0.98, -0.1), 0.42, 0.33), ((0, 1.26, -0.04), 0.4, 0.32),
                             ((0, 1.4, 0.0), 0.34, 0.28)], axis=Y, outline=HIPS)
    S.loft("spine", FUR, [((0, 1.26, -0.02), 0.35, 0.3, 0.28), ((0, 1.5, 0.0), 0.46, 0.37, 0.32), ((0, 1.72, 0.04), 0.66, 0.45, 0.4),
                          ((0, 1.86, 0.08), 0.58, 0.4, 0.4), ((0, 1.98, 0.1), 0.34, 0.28, 0.3)], sides=10, axis=Y)
    S.joint("spine", FUR, (0, 1.78, 0.26), 0.3, 0.28, grow=1.0, n=12)                          # thick neck on the head's pivot
    mantle()
    pack()


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, fi = (Vector(S.mirror(p, s)) for p in (SH, EL, WR, FIST))
    S.hull(a, MANTLE, S.ball((s * 0.66, 1.72, 0.12), (0.37, 0.26, 0.37), n=14))               # mantle cap on the shoulder
    S.limb(a, FUR, sh, el, (0.29, 0.28), (0.22, 0.22), swell=1.12)
    S.joint(f, SHADE, el, 0.22, 0.23, grow=1.1, n=12)
    S.limb(f, FUR, el, el.lerp(wr, 0.6), 0.22, 0.24)
    # fur wrap: flares at its ragged top, thick over the forearm, closes on the wrist
    wrap = S.ring_points([(el.lerp(wr, 0.5), 0.27), (el.lerp(wr, 0.74), 0.31), (wr.lerp(fi, 0.1), 0.24)], sides=8)
    torn = [el.lerp(wr, 0.22) + Vector((s * 0.2, 0.02, -0.12)), el.lerp(wr, 0.3) + Vector((s * 0.05, 0.14, 0.2))]     # torn top edge
    S.hull(f, MANTLE, [*wrap, *torn])
    mid = wr.lerp(fi, 0.5) + Vector((0, 0, 0.02))
    knuckles = S.ring_points([(wr, 0.2, 0.19), (mid, 0.28, 0.25), (fi, 0.23, 0.18)], sides=6)
    S.hull(f, SKIN, [*knuckles, (wr[0] - s * 0.3, 0.64, 0.98), (wr[0] - s * 0.27, 0.72, 0.9)])       # fist, thumb inside
    for dx in (-0.14, 0.0, 0.14):
        root, tip = fi + Vector((dx, 0.04, 0.1)), fi + Vector((dx * 1.3, -0.2, 0.3))
        S.loft(f, "claw", [(root, 0.08, 0.075), (root.lerp(tip, 0.5) + Vector((0, 0.03, 0.04)), 0.06, 0.055), (tip, 0.0)], sides=4)


def leg(s, side):
    hip, knee, an = (Vector(S.mirror(p, s)) for p in (HIP, KNEE, ANK))
    t, sh, ft = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    S.joint(t, SHADE, hip, 0.27, 0.25, grow=1.0, n=12)
    S.limb(t, SHADE, hip, knee, (0.27, 0.26), (0.2, 0.2), swell=1.1)
    S.joint(sh, FUR, knee + Vector((0, 0, 0.02)), 0.2, 0.2, grow=1.0, n=12)
    S.limb(sh, SHADE, knee, an + Vector((0, 0.04, 0)), (0.2, 0.2), (0.15, 0.15), swell=1.2)
    x = an[0]
    S.hull(ft, SKIN, [(x + o * w, y, z) for o in (-1, 1) for w, y, z in
                      ((0.14, 0.0, -0.3), (0.12, 0.2, -0.26), (0.21, 0.0, 0.1), (0.18, 0.25, 0.04), (0.19, 0.0, 0.42), (0.15, 0.11, 0.4))])
    for dx in (-0.1, 0.1):
        S.loft(ft, "claw", [((x + dx, 0.06, 0.38), 0.06, 0.05), ((x + dx * 1.2, 0.02, 0.54), 0.0)], sides=4)


def make():
    head()
    torso()
    for s, side in S.SIDES:
        arm(s, side)
        leg(s, side)


def joints():
    out = {"pelvis": ((0, 1.0, -0.1), (0, 1.35, 0)), "spine": ((0, 1.35, 0), (0, 1.95, 0.2)),
           "head": ((0, 1.8, 0.3), (0, 1.55, 0.85))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANK[0], ANK[1], ANK[2]))
        out[f"foot.{side}"] = ((s * ANK[0], ANK[1], ANK[2]), (s * ANK[0], 0.06, 0.4))
    return out


H.build("n012", "biped", PALETTE, make, joints(), hand="L:-;R:-", flat=True)       # punhos nus (como n00L)
