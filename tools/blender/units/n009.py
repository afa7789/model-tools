"""Chaos Warrior (n009), v5: the Furnace Company's hired brute, from the sheet approved on 2026-12-10
(artifacts/model-sheets/refs/n009/sheet.jpg; tools/v2/CHAOS-CORP.md, Round 3).

    UNIT_SCRIPT=tools/v2/units/n009.py OUT_ID=n009-v5b tools/blender/hand_review.sh n009 biped

An upright brute: the round iron helm with the red T visor stacked on a standing collar over the shoulders, two short
ram horns curling back, a barrel chest in the charcoal work tunic with the lighter yoke across the shoulders (the top
tone the match camera sees), sleeves rolled above the elbow over bare orange-red forearms and fists, one plain grey
belt, a straight tunic hem, charcoal trousers in tall dark boots and one small iron plate on the left shoulder. The
right fist hangs relaxed at the thigh with a big hooked crescent sword: the hilt up and back through the fist, the
broad blade forward and down past the knee, its point hooking up. Skeleton, pose and hand word are new (Round 3 waives
the original's joints and grip).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # read from the sheet: cool charcoal uniform with a lighter yoke, iron grey helm, orange-red skin
    "suit": 0x3E4348, "suit_dk": 0x30343A, "suit_lt": 0x4C5258, "cuff": 0x565C62,
    "yoke": 0x6A6E73, "yoke_lt": 0x7E8288, "yoke_dk": 0x55595E,
    "trouser": 0x41444B, "trouser_dk": 0x33363C, "trouser_lt": 0x4C5057,
    "helm": 0x62666C, "helm_lt": 0x868A90, "helm_dk": 0x4A4E54, "visor": 0xDA261E,
    "horn": 0x55575B, "horn_lt": 0x6E7074, "horn_dk": 0x404246,
    "skin": 0xCC5230, "skin_lt": 0xDE6842, "skin_dk": 0xA43F26,
    "belt": 0x7A7974, "belt_dk": 0x605F5A, "buckle": 0xA2A29E,
    "plate": 0x74787E, "plate_lt": 0x8A8E94, "plate_dk": 0x5A5E64,
    "boot": 0x3A3932, "boot_dk": 0x2E2D28, "boot_lt": 0x48473F,
    "blade": 0x767A84, "blade_dk": 0x5A5E68, "edge": 0xE2E6EC, "steel": 0xA6AAB0, "wrap": 0x6E4A36,
}
SUIT = ("suit_lt", "suit", "suit_dk")
YOKE = ("yoke_lt", "yoke", "yoke_dk")
TROUSER = ("trouser_lt", "trouser", "trouser_dk")
SKIN = ("skin_lt", "skin", "skin_dk")
HELM = ("helm_lt", "helm", "helm_dk")
BOOT = ("boot_lt", "boot", "boot_dk")
PLATE = ("plate_lt", "plate", "plate_dk")

# joints (metres of the biped), measured on the sheet's front and side views (2.72 m to the helm's crown)
HIP, KNEE, ANKLE, LEG_X = 1.12, 0.62, 0.17, 0.3
WAIST, NECK, TOP = 1.46, 2.2, 2.72
SH_X, SH_Y = 0.64, 2.02
# rest pose = idle_fwd / walk_fwd: arms hang relaxed beside the barrel chest, fists at mid-thigh
ELBOW = {"L": (0.76, 1.62, -0.04), "R": (-0.76, 1.62, -0.04)}
WRIST = {"L": (0.8, 1.23, 0.05), "R": (-0.8, 1.23, 0.06)}
HEM = 1.08      # the tunic's straight hem

# the barrel chest: (t, half width, front, back); chest well forward, flat back
CHEST = S.body([(1.36, 0.38, 0.29, 0.24), (1.58, 0.44, 0.34, 0.26), (1.8, 0.55, 0.41, 0.29), (1.96, 0.58, 0.42, 0.3),
                (2.08, 0.57, 0.38, 0.29), (2.16, 0.5, 0.32, 0.26), (2.24, 0.34, 0.24, 0.22)])
HELM_Z = 0.02       # the helm sits on the spine's line: no forward jut
HELM_ROWS = [(2.22, 0.2, 0.22, 0.21), (2.26, 0.215, 0.235, 0.22), (2.47, 0.215, 0.235, 0.225), (2.57, 0.2, 0.22, 0.21),
             (2.64, 0.16, 0.175, 0.17), (2.7, 0.09, 0.1, 0.1)]

# the sword: drawn in its own plane, a along the blade's run (forward, turned a little inward), b up
SWORD_YAW, SWORD_ROLL = math.radians(20), math.radians(-22)     # inward across the legs; the flat turned up to the camera
POMMEL, GUARD = (-0.31, 0.23), (0.1, -0.075)
# blade stations: (spine (a, b), edge (a, b), half thickness); a broad belly low ahead of the knee, the point hooks up
BLADE = [((0.16, -0.05), (0.1, -0.13), 0.03), ((0.39, -0.18), (0.29, -0.37), 0.036), ((0.65, -0.27), (0.57, -0.54), 0.04),
         ((0.9, -0.29), (0.88, -0.57), 0.04), ((1.06, -0.23), (1.11, -0.47), 0.035), ((1.17, -0.11), (1.22, -0.29), 0.026)]
TIP = (1.22, 0.02)
BLADE_GROW = (1.18, 1.4)     # the stations above grown about the guard: longer, and much deeper in the belly


def grown(ab):
    """A blade point (a, b) grown about the guard by BLADE_GROW."""
    return Vector([g + (c - g) * k for c, g, k in zip(ab, GUARD, BLADE_GROW)])


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def hem(p):
    """The tunic skirt's lower half follows the thigh of its side; the top stays on the pelvis."""
    if p[1] > 1.3:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def helm_front(x, y, lift):
    """The point of the helm's front surface at (x, y), `lift` proud of it."""
    hw, f = 0.215, 0.235
    return (x, y, HELM_Z + (f + lift) * math.sqrt(max(0.0, 1.0 - (x / hw) ** 2)))


def head():
    """Round iron helm (straight sides, a low dome), the red T visor on its face, two ram horns curling back."""
    S.loft("head", HELM, [((0, y, HELM_Z), w, f, b) for y, w, f, b in HELM_ROWS] + [((0, 2.72, HELM_Z), 0.0)],
           sides=12, axis=Y)
    S.hull("head", "visor", [helm_front(x, y, d) for x in (-0.135, -0.07, 0.0, 0.07, 0.135) for y in (2.42, 2.51)
                             for d in (0.018, -0.05)])
    S.hull("head", "visor", [helm_front(x, y, d) for x in (-0.05, 0.0, 0.05) for y in (2.25, 2.43) for d in (0.018, -0.05)])
    for s in (-1, 1):
        S.hull("head", HELM, S.ball((s * 0.205, 2.47, HELM_Z - 0.02), (0.06, 0.085, 0.085), n=10, axis=X))     # horn boss
        horn = [((s * 0.2, 2.48, 0.0), 0.075), ((s * 0.27, 2.49, -0.07), 0.066), ((s * 0.29, 2.5, -0.17), 0.052),
                ((s * 0.26, 2.52, -0.26), 0.036), ((s * 0.2, 2.54, -0.32), 0.0)]
        S.sweep("head", ("horn_lt", "horn", "horn_dk"), horn, side=Y, sides=6)


def torso():
    """The tunic over the barrel chest, the lighter yoke across shoulders and back (a shallow V in front), the
    standing collar the helm sits on."""
    S.loft("spine", SUIT, [CHEST(t) for t in (1.36, 1.58, 1.8, 1.96, 2.02)], sides=12, **CHEST.frame)
    S.loft("spine", YOKE, [CHEST(t) for t in (2.0, 2.08, 2.16, 2.24)], sides=12, **CHEST.frame)
    S.plate("spine", YOKE, CHEST, [(-0.5, 2.04), (0.5, 2.04), (0.0, 1.9)], lift=0.02)
    S.loft("spine", SUIT, [((0, 2.14, 0.0), 0.27, 0.26, 0.24), ((0, 2.24, 0.01), 0.27, 0.26, 0.24),
                           ((0, 2.32, 0.01), 0.24, 0.24, 0.22)], sides=10, axis=Y)


def pelvis():
    """Plain grey belt with a square buckle, the tunic skirt to a straight hem, the trousers' seat."""
    S.loft("pelvis", ("belt", "belt", "belt_dk"), [((0, 1.44, 0), 0.38, 0.29, 0.24), ((0, 1.46, 0), 0.42, 0.33, 0.27),
                                                   ((0, 1.56, 0), 0.43, 0.34, 0.27), ((0, 1.58, 0), 0.41, 0.32, 0.25)],
           sides=12, axis=Y)
    S.box("pelvis", "buckle", (0, 1.51, 0.335), (0.22, 0.14, 0.05), bevel=0.015)
    skirt = S.loft("pelvis", SUIT, [((0, 1.46, 0), 0.4, 0.3, 0.25), ((0, 1.3, 0), 0.44, 0.32, 0.27),
                                    ((0, 1.1, 0), 0.48, 0.34, 0.29), ((0, HEM, 0), 0.48, 0.34, 0.29)], sides=12, axis=Y)
    for part in skirt:
        H.soft(part, hem)
    S.loft("pelvis", TROUSER, [((0, 0.9, 0), 0.33, 0.22), ((0, 0.98, 0), 0.44, 0.28), ((0, 1.2, 0), 0.44, 0.28)],
           sides=8, axis=Y)


def leg(s, side):
    """Baggy trouser leg bloused over a tall dark boot, a broad boot foot."""
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "trouser", hip, 0.23, 0.23, grow=1.0)
    S.limb(f"thigh.{side}", TROUSER, hip, knee, (0.23, 0.24), (0.2, 0.21), swell=1.07)
    S.joint(f"shin.{side}", "trouser", knee, 0.19, 0.19, grow=1.0)
    S.loft(f"shin.{side}", TROUSER, [((x, 0.7, 0.0), 0.19, 0.2), ((x, 0.62, 0.01), 0.2, 0.21), ((x, 0.54, 0.01), 0.205, 0.21)],
           sides=8, axis=Y)
    S.loft(f"shin.{side}", BOOT, [((x, 0.58, 0.01), 0.18, 0.185), ((x, 0.52, 0.01), 0.185, 0.19), ((x, 0.2, 0.0), 0.165, 0.17)],
           sides=8, axis=Y)
    S.joint(f"foot.{side}", "boot", ankle, 0.165, 0.165, grow=1.0)
    shoe = [((x, 0.1, -0.21), 0.145, 0.08, 0.08), ((x, 0.12, -0.08), 0.18, 0.12, 0.1), ((x, 0.12, 0.12), 0.19, 0.12, 0.1),
            ((x, 0.1, 0.3), 0.18, 0.07, 0.07), ((x, 0.08, 0.41), 0.12, 0.03, 0.05)]
    S.loft(f"foot.{side}", BOOT, shoe, sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "boot_dk", [((x, 0.025, z), w, 0.025) for z, w in ((-0.21, 0.13), (-0.12, 0.175), (0.3, 0.175), (0.41, 0.11))],
           shape="rect", side=X, front=Y, axis=Z)


def hand_at(side):
    """The fist's centre: a little past the wrist along the forearm."""
    el, wr = Vector(ELBOW[side]), Vector(WRIST[side])
    return wr + (wr - el).normalized() * 0.12


def arm(s, side):
    """Shoulder under the yoke, charcoal sleeve rolled above the elbow, bare orange-red forearm and fist."""
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    a, f = f"arm.{side}", f"forearm.{side}"
    S.joint(a, YOKE, sh, 0.24, 0.24, grow=1.0, squash=0.85)
    S.limb(a, SUIT, sh, lerp(sh, el, 0.86), (0.23, 0.23), (0.21, 0.21), swell=1.06)
    S.loft(a, ("cuff", "cuff", "suit_dk"), [(lerp(sh, el, 0.74), 0.22, 0.22), (lerp(sh, el, 0.78), 0.245, 0.245),
                                             (lerp(sh, el, 0.94), 0.24, 0.24), (lerp(sh, el, 0.98), 0.205, 0.205)], sides=8)
    S.joint(f, "skin", el, 0.175, 0.175, grow=1.0)
    S.loft(f, SKIN, [(lerp(el, wr, -0.05), 0.165, 0.165), (lerp(el, wr, 0.3), 0.215, 0.205), (lerp(el, wr, 0.85), 0.165, 0.16),
                     (lerp(el, wr, 1.0), 0.145, 0.14)], sides=8)
    S.hull(f, SKIN, S.ball(hand_at(side), (0.18, 0.2, 0.19), n=14, axis=(wr - el)))


def left_plate():
    """One small iron plate over the left shoulder: a chamfered slab laid on the deltoid's slope, in its own grey,
    with a lighter top for the match camera."""
    slope = math.radians(48)
    n = Vector((math.sin(slope), math.cos(slope), 0.0))        # its face: up and out
    down = Vector((math.cos(slope), -math.sin(slope), 0.0))    # down the shoulder's slope
    c = Vector((SH_X, SH_Y, 0)) + n * 0.245 + down * 0.02
    S.tritone(S.box("arm.L", "plate", c, (0.36, 0.3, 0.07), bevel=0.02, axes=(Z, down, n), taper=0.88), PLATE)


def sword_frame():
    """(origin, along, up, across) of the sword's plane at the right fist."""
    along = Vector((math.sin(SWORD_YAW), 0.0, math.cos(SWORD_YAW)))       # R hand: inward is +x
    out = Vector((-1.0, 0.0, 0.0))
    up = (Y * math.cos(SWORD_ROLL) + out * math.sin(SWORD_ROLL)).normalized()
    up = (up - along * up.dot(along)).normalized()
    return hand_at("R"), along, up, along.cross(up).normalized()


def sword():
    """Hooked crescent sword: steel pommel, wrapped hilt through the fist, a curled cross-guard, then ONE skin from the
    guard to the hooked point: pale edge along the belly, steel flats, a darker spine."""
    o, along, up, across = sword_frame()

    def pt(ab, t=0.0):
        return o + along * ab[0] + up * ab[1] + across * t

    f = "forearm.R"
    S.hull(f, "steel", S.ball(pt(POMMEL), (0.08, 0.08, 0.08), n=10))
    S.loft(f, "wrap", [(pt(POMMEL), 0.05, 0.05), (pt(GUARD), 0.055, 0.055)], sides=6)
    d = (Vector(GUARD) - Vector(POMMEL)).normalized()
    p = Vector((-d.y, d.x)) if d.y < 0 else Vector((d.y, -d.x))
    g = Vector(GUARD)
    curl = [g + p * 0.21 + d * 0.09, g + p * 0.19, g, g - p * 0.19, g - p * 0.21 + d * 0.09]
    S.sweep(f, "steel", [(pt(q), r) for q, r in zip(curl, (0.0, 0.04, 0.05, 0.04, 0.0))], side=across, sides=6)
    rings = []
    for spine, edge, th in BLADE:
        e, s, th = grown(edge), grown(spine), th * 1.2
        rings.append([pt(e), pt(e.lerp(s, 0.42), th * 0.8), pt(e.lerp(s, 0.72), th), pt(s, th * 0.6), pt(s, -th * 0.6),
                      pt(e.lerp(s, 0.72), -th), pt(e.lerp(s, 0.42), -th * 0.8)])
    rings.append([pt(grown(TIP))] * 7)
    tones = ("edge", "blade", "blade", "blade_dk", "blade", "blade", "edge")
    S.skin(f, "blade", rings, paint=lambda k, i: tones[i])


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    left_plate()
    sword()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def hand_word():
    """The right hand's word for the strikes (data/hand_grip.tsv's form, "R:out,forward,up" in metres): the wrist to
    the sword's point, so it follows the blade (ahead, turned in, a little up)."""
    o, along, up, _ = sword_frame()
    tip = grown(TIP)
    d = o + along * tip[0] + up * tip[1] - Vector(WRIST["R"])
    return f"R:{-d.x:.2f},{d.z:.2f},{d.y:.2f}"


H.build("n009", "biped", PALETTE, make, joints(), hand=hand_word())
