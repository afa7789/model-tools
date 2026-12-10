"""Mine Layer (h06U), geometry standard v2: the skeleton, pose, palette and build call of tools/blender/units/h06U.py.

    UNIT_SCRIPT=tools/v2/units/h06U.py OUT_ID=h06U-v2 tools/blender/hand_review.sh h06U biped

A goblin sapper on foot: the big spanner in the right fist, the left hand free, a mustard mine rack on his back with
two flared stacks, and ONE thick crane arm that comes off the rack over his head and holds a contact mine in its
pincer, in front and on the axis (it reads from both sides). The mine is one turned pale body with a dark belt, an
orange cap and six fat orange horns.

Kin to the Light Tank (h06T), which it upgrades: the rack and the crane are the tank's armour (convex mustard hulls
in three tones by facet, chamfered), the stacks are the tank's flared soot stacks, the joints are turned drums and
the orange of the tank's canisters is the mine's accent. The goblin is built as the approved Mech goblins are
(n01V): flesh in three greens, a hull head with a blade nose and blade ears, a dark ball on every pivot.

Grip: the measure reads the spanner's head on forearm.R (the two jaw blocks and the disc of the original, kept
exactly); everything else on the forearms stays within 0.5 m of the bone.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0x7F8C3A, "skin_dk": 0x5F6B2A, "skin_lt": 0x97A548, "apron": 0x8D8E99, "apron_lt": 0xA4A5AF,
    "apron_dk": 0x70717C, "red": 0xB02525, "trouser": 0x56582D, "boot": 0x4C4852, "boot_lt": 0x625E69,
    "belt": 0x6B4226, "gold": 0xDDAE38, "gold_lt": 0xEEC653, "gold_dk": 0xAE8420, "black": 0x35333B,
    "mine": 0xD8DADC, "mine_md": 0xB2B5BB, "mine_dk": 0x4A4854, "spike": 0xE8481E, "wrench": 0xC4C7CC,
    "hair": 0x4A2E22, "eye": 0xDDF2F2, "nose": 0xB99A55, "pipe": 0x70706E, "tooth": 0xF0E6C8,
}
SKIN = ("skin_lt", "skin", "skin_dk")
HAND = ("skin", "skin_dk", "skin_dk")
ARMOUR = ("gold_lt", "gold", "gold_dk")
APRON = ("apron_lt", "apron", "apron_dk")
BOOT = ("boot_lt", "boot", "boot")
MINE_T = ("mine", "mine", "mine_md")

LEG_X = 0.235
SHOULDER_Y = 1.0
PACK_Z = -0.34
MINE = (0.0, 1.58, 0.78)        # a mina, na pinça do braço-garra: à frente e acima da cabeça

# the trunk: (height, half width, half depth front, half depth back)
CHEST = S.body([(0.52, 0.25, 0.2, 0.19), (0.7, 0.3, 0.22, 0.2), (0.82, 0.31, 0.23, 0.2), (0.98, 0.42, 0.25, 0.22),
                (1.06, 0.4, 0.24, 0.22), (1.13, 0.2, 0.16, 0.16)])
SKIRT = [(-1, -0.3), (-0.8, 0.55), (-0.35, 0.95), (0.35, 0.95), (0.8, 0.55), (1, -0.3)]      # the apron's D section


def sym(points):
    return [(s * x, y, z) for s in (-1, 1) for x, y, z in points]


def head():
    """One hull skull, wide at the cheeks, narrow at the chin; the long nose a drooping blade, a dark angry brow
    with the pale eyes set under it, the grin a cream crescent, blade ears, a mohawk drawn as one crest."""
    S.loft("spine", "skin_dk", [((0, 1.0, 0.02), 0.15, 0.13), ((0, 1.2, 0.05), 0.13, 0.12)], sides=8, axis=Y)      # neck
    S.hull("head", SKIN, sym([
        (0.07, 1.15, 0.3), (0.19, 1.24, 0.1), (0.14, 1.2, 0.3), (0.25, 1.36, 0.14), (0.2, 1.38, 0.29),
        (0.23, 1.5, 0.1), (0.17, 1.5, 0.28), (0.12, 1.6, 0.06), (0.17, 1.24, -0.1), (0.23, 1.42, -0.14),
        (0.14, 1.57, -0.1)]))
    S.hull("head", "skin_dk", sym([(0.25, 1.45, 0.24), (0.23, 1.52, 0.29), (0.03, 1.4, 0.33), (0.04, 1.5, 0.34),
                                   (0.2, 1.5, 0.18)]))                                                              # brow
    for s in (-1, 1):
        S.hull("head", "eye", [(s * x, y, z) for x, y, z in (
            (0.06, 1.375, 0.33), (0.21, 1.435, 0.295), (0.2, 1.365, 0.305), (0.08, 1.35, 0.325),
            (0.07, 1.4, 0.22), (0.19, 1.42, 0.2))])
        S.loft("head", SKIN, [((s * 0.2, 1.4, 0.03), 0.08, 0.13), ((s * 0.42, 1.46, -0.02), 0.07, 0.12),
                              ((s * 0.7, 1.54, -0.08), 0.0, 0.0)], sides=4, shape="point", side=Z, front=Y)        # ear
    S.loft("head", "nose", [((0, 1.4, 0.3), 0.085, 0.07), ((0, 1.33, 0.46), 0.08, 0.08), ((0, 1.23, 0.56), 0.05, 0.05),
                            ((0, 1.15, 0.58), 0.0, 0.0)], sides=4, shape="point", side=X, front=Y)
    S.hull("head", "tooth", sym([(0.18, 1.28, 0.22), (0.16, 1.21, 0.25), (0.0, 1.185, 0.345), (0.0, 1.25, 0.35),
                                 (0.1, 1.22, 0.16)]))                                                               # grin
    crest = [(0.26, 1.5), (0.22, 1.65), (0.11, 1.6), (0.04, 1.73), (-0.07, 1.64), (-0.15, 1.69), (-0.21, 1.54),
             (-0.14, 1.46), (0.0, 1.52)]
    S.profile("head", "hair", crest, 0.12, u=Z, v=Y)


def torso():
    S.loft("spine", SKIN, [CHEST(y) for y in (0.74, 0.82, 0.98, 1.06, 1.13)], sides=10, **CHEST.frame)
    S.loft("pelvis", "trouser", [((0, 0.48, 0), 0.24, 0.19), ((0, 0.56, 0), 0.3, 0.21), ((0, 0.78, 0), 0.31, 0.22)],
           sides=8, axis=Y)
    # the apron: a bib lying on the chest and one D-section skirt to the knees, its hem red
    S.plate("spine", APRON, CHEST, [(-0.21, 0.76), (0.21, 0.76), (0.24, 1.05), (-0.24, 1.05)], lift=0.05)
    skirt = S.loft("spine", "apron", [((0, y, 0.09), w, f, 0.2) for y, w, f in (
        (0.82, 0.29, 0.2), (0.7, 0.31, 0.21), (0.4, 0.34, 0.24), (0.3, 0.33, 0.23))], outline=SKIRT, axis=Y)
    S.split(skirt, (0, 0.41, 0), (0, -1, 0), tone="red")
    S.loft("spine", "belt", [((0, y, 0.05), w, f, 0.27) for y, w, f in (
        (0.62, 0.3, 0.24), (0.64, 0.335, 0.275), (0.74, 0.335, 0.275), (0.76, 0.3, 0.24))], sides=10, axis=Y)
    S.box("spine", "gold", (0, 0.69, 0.32), (0.17, 0.15, 0.06), bevel=0.025)                                        # buckle


def backpack():
    """The mine rack: one chamfered mustard slab, a dark recessed back with the four spare mines, two flared stacks."""
    S.mass("spine", ARMOUR, sym([
        (0.27, 0.4, -0.24), (0.27, 0.4, -0.44), (0.33, 0.5, -0.2), (0.33, 0.5, -0.48), (0.42, 1.1, -0.2),
        (0.42, 1.1, -0.5), (0.34, 1.22, -0.24), (0.34, 1.22, -0.46)]))
    S.box("spine", "black", (0, 0.8, PACK_Z - 0.15), (0.66, 0.66, 0.06), bevel=0.03)
    for x in (-0.165, 0.165):
        for y in (0.635, 0.965):
            a = Vector((x, y, PACK_Z - 0.16))
            S.lathe("spine", "mine", a, a - Z * 0.1, [(0.11, 0.0), (0.15, 0.3), (0.15, 0.75), (0.1, 1.0)], sides=8)
            S.lathe("spine", "spike", a - Z * 0.09, a - Z * 0.19, [(0.075, 0.0), (0.0, 1.0)], sides=5)
    for s in (-1, 1):
        a, b = Vector((s * 0.15, 1.12, PACK_Z + 0.04)), Vector((s * 0.29, 1.7, PACK_Z + 0.02))
        S.lathe("spine", "pipe", a, b, [(0.08, 0.0), (0.075, 0.7)], sides=7)
        S.lathe("spine", "black", a, b, [(0.085, 0.64), (0.12, 0.95), (0.115, 1.0), (0.07, 1.0)], sides=7)


def boom(a, b, deep, end, width):
    """A crane boom in the unit's middle plane from pivot a to pivot b: slim at the pivots, deep in its middle,
    its back straight and its belly bowed (a plate girder), chamfered."""
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    n = Vector((0, -d.z, d.y))      # across the boom, in the plane
    if n.y < 0:
        n = -n
    pts = [a + n * end, a.lerp(b, 0.5) + n * (end + 0.02), b + n * end, b - n * end, a.lerp(b, 0.45) - n * deep,
           a - n * end]
    return S.profile("spine", ARMOUR, [(p.z, p.y) for p in pts], width, u=Z, v=Y, bevel=0.03)


def drum(c, r, half):
    """A turned pivot drum across the arm."""
    c = Vector(c)
    S.lathe("spine", "pipe", c - X * half, c + X * half, [(r * 0.7, 0.0), (r, 0.12), (r, 0.88), (r * 0.7, 1.0)], sides=8)


def claws():
    """The one thick crane arm: mast, boom over the head, forearm, and a two-finger pincer round the mine."""
    hub, elbow, wrist = (0, 1.5, PACK_Z), (0, 1.98, -0.04), (0, 1.96, 0.4)
    S.loft("spine", ARMOUR, [((0, 1.12, PACK_Z), 0.15, 0.13), ((0, 1.3, PACK_Z), 0.12, 0.11), ((0, 1.5, PACK_Z), 0.11, 0.1)],
           sides=6, axis=Y)
    boom(hub, elbow, 0.17, 0.1, 0.24)
    boom(elbow, wrist, 0.16, 0.09, 0.22)
    drum(hub, 0.17, 0.16)
    drum(elbow, 0.17, 0.16)
    drum(wrist, 0.13, 0.14)
    for s in (-1, 1):       # pinça: dois dedos grossos que abraçam a mina pelos lados
        S.loft("spine", ARMOUR, [((s * 0.04, 1.96, 0.4), 0.1, 0.1), ((s * 0.32, 1.95, 0.52), 0.1, 0.1),
                                 ((s * 0.45, 1.82, 0.68), 0.075, 0.08), ((s * 0.42, MINE[1] + 0.02, MINE[2]), 0.055, 0.07)],
               sides=6)


def mine():
    """The contact mine: one turned pale body, a dark belt, an orange cap and six fat orange horns."""
    c = Vector(MINE)
    a, b = c - Y * 0.3, c + Y * 0.3
    S.lathe("spine", MINE_T, a, b, [(0.13, -0.04), (0.29, 0.12), (0.36, 0.36), (0.36, 0.64), (0.29, 0.88), (0.13, 1.04)], sides=10)
    S.lathe("spine", "mine_dk", a, b, [(0.33, 0.4), (0.385, 0.43), (0.385, 0.57), (0.33, 0.6)], sides=10)
    S.lathe("spine", "spike", a, b, [(0.14, 1.0), (0.13, 1.08), (0.06, 1.15)], sides=8)                            # cap
    for d in ((0, 0, 1), (0.87, 0, 0.5), (-0.87, 0, 0.5), (0.6, 0.45, -0.66), (-0.6, 0.45, -0.66), (0, -0.7, 0.72)):
        d = Vector(d).normalized()
        S.lathe("spine", "spike", c + d * 0.26, c + d * 0.58, [(0.14, 0.0), (0.115, 0.35), (0.02, 1.0)], sides=5)


def leg(side, s):
    x = s * LEG_X
    hip, knee = Vector((x, 0.66, 0.0)), Vector((x, 0.4, 0.02))
    S.limb("thigh." + side, "trouser", hip, knee, (0.17, 0.18), (0.14, 0.14), swell=1.08)
    shin = "shin." + side
    S.joint(shin, "trouser", knee, 0.14, 0.14, grow=1.08, n=12)
    S.loft(shin, BOOT, [((x, 0.37, 0.01), 0.13, 0.13), ((x, 0.34, 0.01), 0.17, 0.17), ((x, 0.3, 0.01), 0.15, 0.15),
                        ((x, 0.1, 0.0), 0.15, 0.15)], sides=8, axis=Y)                                   # boot shaft, flared collar
    S.loft("foot." + side, BOOT, [((x, 0.09, -0.18), 0.11, 0.07), ((x, 0.1, -0.1), 0.16, 0.1), ((x, 0.11, 0.1), 0.17, 0.12, 0.1),
                                  ((x, 0.1, 0.26), 0.16, 0.1, 0.09), ((x, 0.07, 0.34), 0.11, 0.05)],
           sides=8, side=X, front=Y, axis=Z)


def arm_pose(s):
    """Ombro, cotovelo, mão do braço do lado s."""
    return S.mirror((0.4, SHOULDER_Y, 0.0), s), S.mirror((0.52, 0.76, 0.08), s), S.mirror((0.5, 0.5, 0.2), s)


def slab(f, a, b, w, t, wa, wb, ta, tb):
    """A hand slab from a to b: half width wa -> wb along w, half thickness ta -> tb along t."""
    return S.hull(f, HAND, [p + w * (i * hw) + t * (j * ht) for p, hw, ht in ((a, wa, ta), (b, wb, tb))
                            for i in (-1, 1) for j in (-1, 1)] + [a.lerp(b, 0.5) + t * (max(ta, tb) * 1.25)])


def arm(side, s):
    sh, el, hand = (Vector(p) for p in arm_pose(s))
    a, f = "arm." + side, "forearm." + side
    wrist = hand + Y * 0.06
    S.joint(a, SKIN, sh + Y * 0.03, 0.18, 0.18, grow=1.1, n=12)
    S.limb(a, SKIN, sh + Y * 0.03, el, (0.17, 0.18), (0.14, 0.14), swell=1.12)
    S.joint(f, "skin_dk", el, 0.14, 0.14, grow=1.15, n=12)
    S.limb(f, SKIN, el, wrist, 0.14, 0.15, swell=1.12)
    d = (hand - el).normalized()
    out = X * s
    if s < 0:       # the fist round the spanner's handle: a knuckle block across it, the thumb over the front
        grip = Vector((-0.28, 0.64, 0.32)).normalized()
        c = Vector((-0.5, 0.48, 0.27))
        w = grip.cross(out).normalized()
        S.hull(f, HAND, [c + grip * g + out * o + w * v for g, k in ((-0.12, 0.9), (0.0, 1.1), (0.12, 1.0))
                         for o, v in ((0.15, 0.04), (0.11, -0.12), (-0.05, -0.15), (-0.13, -0.02), (-0.08, 0.13), (0.08, 0.14))
                         for o, v in ((o * k, v * k),)])
        S.loft(f, "skin_dk", [(c + grip * 0.13 + out * 0.1 - w * 0.02, 0.055), (c + grip * 0.15 - out * 0.02 - w * 0.14, 0.05),
                              (c + grip * 0.1 - out * 0.12 - w * 0.1, 0.03)], sides=5)
    else:           # the free hand, open: palm, four fingers curling in as one bent slab, the thumb forward
        w = Vector((0, 0.42, 0.9)).normalized()
        palm, tip = wrist + d * 0.2, wrist + d * 0.2 + Vector((-0.1, -0.12, 0.03))
        slab(f, wrist + d * 0.02, palm, w, out, 0.11, 0.13, 0.08, 0.06)
        slab(f, palm - d * 0.02, tip, w, out, 0.13, 0.1, 0.055, 0.04)
        S.loft(f, "skin_dk", [(wrist + d * 0.06 + w * 0.08, 0.055), (wrist + d * 0.14 + w * 0.2 - out * 0.03, 0.05),
                              (wrist + d * 0.22 + w * 0.24 - out * 0.08, 0.025)], sides=5)


def wrench():
    """The spanner: a flat handle that swells into the head; the head (disc and two jaw blocks) is the original's,
    vertex for vertex: the grip is measured on it."""
    x0, y0, z0 = -0.38, 0.22, 0.14
    x1, y1, z1 = -0.66, 0.86, 0.46
    a, b = Vector((x0, y0, z0)), Vector((x1, y1, z1))
    S.loft("forearm.R", "wrench", [(a, 0.07, 0.05), (a.lerp(b, 0.08), 0.1, 0.065), (a.lerp(b, 0.6), 0.085, 0.06),
                                   (a.lerp(b, 0.82), 0.13, 0.07), (b, 0.13, 0.07)], sides=6)
    H.frustum("forearm.R", "wrench", (x1, y1, z1 - 0.08), (x1, y1, z1 + 0.08), (0.24, 0.24), (0.24, 0.24), sides=8)
    for dx in (-0.09, 0.09):
        H.box("forearm.R", "wrench", (x1 + dx * 1.7, y1 + 0.26, z1), (0.15, 0.3, 0.16))


def make():
    torso()
    backpack()
    claws()
    head()
    for side, s in (("L", 1), ("R", -1)):
        leg(side, s)
        arm(side, s)
    mine()
    wrench()


def joints():
    out = {"pelvis": ((0, 0.55, 0.0), (0, 0.78, 0.0)), "spine": ((0, 0.78, 0.0), (0, 1.14, 0.0)),
           "head": ((0, 1.14, 0.0), (0, 1.6, 0.0))}
    for side, s in (("L", 1), ("R", -1)):
        x = s * LEG_X
        out["thigh." + side] = ((x, 0.66, 0.0), (x, 0.4, 0.01))
        out["shin." + side] = ((x, 0.4, 0.01), (x, 0.1, 0.0))
        out["foot." + side] = ((x, 0.1, 0.0), (x, 0.07, 0.3))
        sh, el, hand = arm_pose(s)
        out["arm." + side] = (sh, el)
        out["forearm." + side] = (el, hand)
    return out


H.build("h06U", "biped", PALETTE, make, joints())
