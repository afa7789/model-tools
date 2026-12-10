"""Chaos Warrior (n009), geometry standard v2: the junior form of the Chaos Champion (n00Z).

    UNIT_SCRIPT=tools/v2/units/n009.py OUT_ID=n009-v2 tools/blender/hand_review.sh n009 biped

Same chassis and construction as tools/v2/units/n00Z.py (bare orange trunk, plated back, tassets, gold knee, keeled
pointed helm, pauldrons with a gold lip), junior: no horns, a plain iron helm with the red T visor, one small lame per
pauldron, less gold, and its own weapon and pose: the hooked sickle held level in front of the chest (role `fwd`).
Skeleton, joints, pose constants, the hand word and the weapon's pommel, ferrule and arc are the original's
(tools/blender/units/n009.py).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # armour in the original's wine (it tells n009 from n00Z's petrol), plus a lighter top tone
    "plate": 0x742A4A, "plate_dk": 0x562238, "plate_lt": 0x8E3A5E,
    "helm": 0x66646E, "helm_dk": 0x4C4A54, "helm_lt": 0x8C8A96,
    "skin": 0xE07A30, "skin_dk": 0xBC5C22, "skin_lt": 0xEE9146, "gold": 0xD8AE50, "gold_dk": 0xA98436, "visor": 0xF0241A,
    "belt": 0x4A3A2E, "boot": 0x4A3528, "boot_mud": 0x3A2C24, "greave": 0x44424A, "greave_lt": 0x5C5A64, "greave_dk": 0x34323A,
    "steel": 0x9296A0, "steel_dk": 0x747884, "wood": 0x6A4E38, "cream": 0xF2E8CA, "cream_dk": 0xD2C6A2,
}
SKIN = ("skin_lt", "skin", "skin_dk")
PLATE = ("plate_lt", "plate", "plate_dk")
DARK = ("plate", "plate_dk", "plate_dk")
GOLD = ("gold", "gold", "gold_dk")
IRON = ("greave_lt", "greave", "greave_dk")
HELM = ("helm_lt", "helm", "helm_dk")

# joints (metres of the biped): the original's
HIP, KNEE, ANKLE, LEG_X = 1.15, 0.66, 0.2, 0.31
WAIST, NECK, TOP = 1.38, 2.0, 2.7
SH_X, SH_Y = 0.6, 2.0
# pose of the role fwd (idle_fwd / walk_fwd): both forearms level ahead; the right carries the sickle, the left guards
ELBOW = {"L": (0.66, 1.5, 0.04), "R": (-0.64, 1.5, 0.04)}
WRIST = {"L": (0.5, 1.4, 0.46), "R": (-0.44, 1.46, 0.5)}
ARC_C, ARC_R, ARC_Y = (0.1, 0.49), 0.68, 1.56      # the crescent lying flat in front of the chest: reads from both sides

CHEST = S.body([(1.26, 0.36, 0.27, 0.25), (1.5, 0.43, 0.33, 0.27), (1.82, 0.56, 0.45, 0.3), (2.02, 0.54, 0.45, 0.3),
                (2.16, 0.4, 0.35, 0.27), (2.26, 0.26, 0.25, 0.22)])
# unit outline of the helm: a keel down the face, round at the back (n00Z's)
KEEL = [(1, 0), (0.8, 0.6), (0.35, 0.92), (0, 1.12), (-0.35, 0.92), (-0.8, 0.6), (-1, 0), (-0.75, -0.7), (0, -1), (0.75, -0.7)]
HELM_Z = 0.26
# unit outline of a pauldron lame (n00Z's): its front and back ends rise to a point
PAULD = [(1, 0), (0.84, 0.55), (0.42, 1.0), (-0.2, 0.84), (-0.7, 0.38), (-0.7, -0.38), (-0.2, -0.84), (0.42, -1.0), (0.84, -0.55)]


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def helm_pt(k, y, grow=1.0):
    """The point k of the helm's KEEL outline at the height y, scaled by `grow` about the helm's axis."""
    t = min(max((y - 1.84) / 0.24, 0.0), 1.0) if y < 2.08 else -min((y - 2.08) / 0.2, 1.0) * 0.14
    w, f = (0.27 + 0.05 * t, 0.27 + 0.03 * t) if y < 2.08 else (0.32 + 0.28 * t, 0.3 + 0.28 * t)
    a, b = KEEL[k]
    return (w * a * grow, y, HELM_Z + f * b * grow)


def head():
    """Plain keeled iron helm closing to a pale spire, and the red T visor: its bar is a band folded round the keel
    to both sides of the helm, its stem runs down the keel."""
    z = HELM_Z
    S.loft("head", ("helm", "helm", "helm_dk"),
           [((0, 1.64, z + 0.06), 0.14, 0.18, 0.16), ((0, 1.84, z + 0.02), 0.27, 0.27, 0.25),
            ((0, 2.08, z), 0.32, 0.3, 0.3), ((0, 2.28, z - 0.02), 0.28, 0.26, 0.29)], axis=Y, outline=KEEL)
    S.loft("head", ("helm_lt", "helm_lt", "helm"),          # dome: round shoulders, a short point
           [((0, 2.26, z - 0.02), 0.285, 0.265, 0.295), ((0, 2.42, z - 0.03), 0.255, 0.24, 0.265),
            ((0, 2.56, z - 0.03), 0.18, 0.17, 0.19), ((0, 2.67, z - 0.01), 0.08, 0.08, 0.09), ((0, 2.74, z + 0.02), 0.0)],
           axis=Y, outline=KEEL)
    # the red T, thin and crisp on the iron face: an eye bar across the keel, a nasal slot down it
    S.hull("head", "visor", [helm_pt(k, y, g) for k in (1, 2, 3, 4, 5) for y in (2.09, 2.22) for g in (1.07, 0.7)])
    stem = []
    for y in (2.12, 1.78):
        zf = helm_pt(3, y)[2]
        stem += [(0, y, zf + 0.035), (-0.075, y, zf - 0.01), (0.075, y, zf - 0.01), (-0.075, y, zf - 0.15), (0.075, y, zf - 0.15)]
    S.hull("head", "visor", stem)


def torso():
    S.loft("spine", SKIN, [CHEST(t) for t in (1.26, 1.5, 1.82, 2.02, 2.16, 2.26)], sides=12, **CHEST.frame)
    for s in (-1, 1):
        S.plate("spine", ("skin_lt", "skin_lt", "skin_dk"),
                CHEST, [(s * 0.04, 2.1), (s * 0.3, 2.14), (s * 0.46, 2.0), (s * 0.42, 1.8), (s * 0.2, 1.71), (s * 0.04, 1.78)], lift=0.05)
    # back plate, with the gold band across its top
    S.plate("spine", DARK, CHEST, [(-0.3, 1.3), (0.3, 1.3), (0.47, 1.9), (0.41, 2.14), (-0.41, 2.14), (-0.47, 1.9)], face=-1, lift=0.09)
    S.plate("spine", GOLD, CHEST, [(-0.39, 2.06), (0.39, 2.06), (0.33, 2.2), (-0.33, 2.2)], face=-1, lift=0.13)
    S.hull("spine", DARK, S.ball((0, 2.14, 0.08), (0.3, 0.18, 0.29), n=12))          # gorget, on the head's pivot


def pelvis():
    S.loft("pelvis", SKIN, [((0, 0.88, 0), 0.28, 0.22), ((0, 1.0, 0), 0.43, 0.3), ((0, 1.22, 0), 0.4, 0.3), ((0, 1.3, 0), 0.36, 0.27)],
           sides=10, axis=Y)
    S.loft("pelvis", "belt", [((0, 1.19, 0), 0.38, 0.29), ((0, 1.23, 0), 0.42, 0.33), ((0, 1.36, 0), 0.41, 0.32), ((0, 1.4, 0), 0.37, 0.28)],
           sides=10, axis=Y)
    tab = [(-0.2, 1.3), (0.2, 1.3), (0.17, 0.98), (0, 0.82), (-0.17, 0.98)]
    S.profile("pelvis", "plate_dk", tab, 0.14, origin=(0, 0, 0.3), u=X, v=Y, bevel=0.02)                  # front tab, plain
    S.hull("pelvis", DARK, [(-0.4, 1.32, -0.2), (0.4, 1.32, -0.2), (-0.4, 1.32, -0.31), (0.4, 1.32, -0.31), (-0.34, 0.98, -0.24),
                            (0.34, 0.98, -0.24), (-0.34, 0.96, -0.42), (0.34, 0.96, -0.42), (0, 0.82, -0.3), (0, 0.8, -0.44)])   # back tasset, kicked out
    for s in (-1, 1):       # side tassets, flaring out over the thighs
        S.hull("pelvis", PLATE, [(s * 0.36, 1.32, 0.19), (s * 0.36, 1.32, -0.19), (s * 0.48, 1.32, 0.16), (s * 0.48, 1.32, -0.16),
                                 (s * 0.44, 0.95, 0.21), (s * 0.44, 0.95, -0.21), (s * 0.59, 0.98, 0.17), (s * 0.59, 0.98, -0.17),
                                 (s * 0.59, 1.13, 0.0)])


def legs(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "skin", hip, 0.24, 0.25, grow=1.0)
    S.limb(f"thigh.{side}", SKIN, hip + Vector((0, 0.04, 0)), knee, (0.25, 0.27), (0.19, 0.21), swell=1.08, bend=(0, 0, 0.02))
    S.joint(f"shin.{side}", "greave_dk", knee, 0.2, 0.21, grow=1.05)
    # greave: flared at the knee, calf to the back, closing on the ankle; the muddy boot under it
    S.loft(f"shin.{side}", IRON, [((x, 0.78, 0.03), 0.2, 0.2, 0.17), ((x, 0.66, 0.03), 0.235, 0.24, 0.22), ((x, 0.46, 0.02), 0.2, 0.19, 0.23),
                                  ((x, 0.36, 0.02), 0.205, 0.2, 0.2)], sides=8, axis=Y)
    S.loft(f"shin.{side}", "boot", [((x, 0.4, 0.02), 0.225, 0.22, 0.22), ((x, 0.16, 0.02), 0.24, 0.235, 0.225)], sides=8, axis=Y)
    S.hull(f"shin.{side}", GOLD, [(x, 0.86, 0.2), (x, 0.52, 0.22), (x + 0.18, 0.69, 0.15), (x - 0.18, 0.69, 0.15), (x, 0.72, 0.3), (x, 0.62, 0.29),
                                  (x + 0.1, 0.69, 0.02), (x - 0.1, 0.69, 0.02)])                          # poleyn
    S.joint(f"foot.{side}", "boot_mud", ankle, 0.2, 0.2, grow=1.0)
    shoe = [((x, 0.11, -0.22), 0.14, 0.08, 0.09), ((x, 0.12, -0.1), 0.22, 0.14, 0.1), ((x, 0.12, 0.12), 0.24, 0.13, 0.1),
            ((x, 0.1, 0.34), 0.22, 0.07, 0.08), ((x, 0.08, 0.5), 0.13, 0.02, 0.06)]
    S.loft(f"foot.{side}", ("boot", "boot", "boot_mud"), shoe, sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "boot_mud", [((x, 0.025, z), w, 0.025) for z, w in ((-0.25, 0.14), (-0.16, 0.24), (0.34, 0.25), (0.53, 0.14))],
           shape="rect", side=X, front=Y, axis=Z)


def pauldron(s, side):
    """One lame with a gold lip (n00Z has two and a gold lame between): a pale dome over the joint, drawn to a raised
    point front and back (PAULD), and a thick gold rim on its lower edge."""
    bone = f"arm.{side}"
    S.loft(bone, ("plate_lt", "plate_lt", "plate"),
           [((s * 0.3, 2.27, 0.03), 0.12, 0.25, 0.27), ((s * 0.5, 2.2, 0.03), 0.21, 0.32, 0.35), ((s * 0.7, 2.02, 0.03), 0.21, 0.34, 0.37),
            ((s * 0.8, 1.9, 0.03), 0.15, 0.31, 0.34)], outline=PAULD)
    S.loft(bone, GOLD, [((s * 0.77, 1.94, 0.03), 0.15, 0.32, 0.35), ((s * 0.86, 1.82, 0.03), 0.18, 0.35, 0.38), ((s * 0.9, 1.74, 0.03), 0.12, 0.31, 0.34)],
           outline=PAULD)


def gauntlet(bone, centre, out, up, thumb):
    """A closed iron gauntlet: a faceted block wider across the knuckles (they point `out`), a paler knuckle plate
    bent over them and a thumb wedge laid on the `thumb` side."""
    c, out, up = Vector(centre), Vector(out).normalized(), Vector(up).normalized()
    run = out.cross(up)
    pts = []
    for d, h, w in ((-0.12, 0.15, 0.17), (0.08, 0.19, 0.21), (0.2, 0.15, 0.2)):
        pts += [c + out * d + up * (a * h) + run * (b * w) for a, b in ((1, 0.7), (1, -0.7), (-1, 0.7), (-1, -0.7), (0.55, 1), (0.55, -1), (-0.55, 1), (-0.55, -1))]
    S.hull(bone, IRON, pts)
    S.hull(bone, "greave_lt", [c + out * d + up * h + run * (b * 0.24) for d, h in ((0.06, 0.225), (0.24, 0.17), (0.255, -0.04), (0.1, -0.02), (0.0, 0.1))
                               for b in (-1, 1)])
    t = Vector(thumb).normalized()
    S.loft(bone, "greave", [(c + t * 0.14 - out * 0.06, 0.08, 0.08), (c + t * 0.2 + out * 0.08, 0.075, 0.07), (c + t * 0.17 + out * 0.2, 0.0)], sides=5)


def couter(bone, elbow, back):
    """Gold elbow cap: a faceted diamond on the outside of the bent joint."""
    e, b = Vector(elbow), Vector(back).normalized()
    u = b.cross(Y).normalized()
    S.hull(bone, GOLD, [e + b * 0.1 + Y * 0.2, e + b * 0.1 - Y * 0.2, e + b * 0.08 + u * 0.17, e + b * 0.08 - u * 0.17, e + b * 0.3,
                        e - b * 0.02 + u * 0.1, e - b * 0.02 - u * 0.1])


def arms(s, side):
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    f = f"forearm.{side}"
    S.joint(f"arm.{side}", "skin", sh, 0.2, 0.21, grow=1.0)
    S.limb(f"arm.{side}", SKIN, sh, el, (0.2, 0.22), (0.16, 0.17), swell=1.1)
    S.joint(f, "skin_dk", el, 0.17, 0.17, grow=1.05)
    couter(f, el, (s * 0.5, -0.2, -1))
    S.loft(f, PLATE, [(el, 0.17, 0.17), (lerp(el, wr, 0.32), 0.215, 0.215), (lerp(el, wr, 0.8), 0.19, 0.19)], sides=8)        # vambrace
    S.loft(f, GOLD, [(lerp(el, wr, 0.56), 0.2, 0.2), (lerp(el, wr, 0.64), 0.235, 0.235), (lerp(el, wr, 0.84), 0.225, 0.225)], sides=8)     # cuff
    # the right closes on the haft (knuckles out), the left is a guard fist (knuckles ahead)
    if side == "R":
        gauntlet(f, lerp(el, wr, 1.06), (-1, 0, 0.15), Y, (0.3, 1, 0.2))
    else:
        gauntlet(f, lerp(el, wr, 1.06), (-0.35, 0, 1), Y, (-1, 0.5, 0))


def arc(radius, deg):
    a = math.radians(deg)
    return Vector((ARC_C[0] - radius * math.cos(a), ARC_Y, ARC_C[1] + radius * math.sin(a)))


def weapon():
    """Sickle in the right hand, level ahead: the haft along the forearm and the crescent lying flat in front of the
    chest, ONE lens-section skin from heel to point: steel on the inner bevel, a wide cream bevel on the outer edge
    (the pale band the match camera sees from above)."""
    f, hand = "forearm.R", Vector(WRIST["R"])
    S.lathe(f, "wood", hand + Vector((-0.02, -0.04, -0.4)), hand + Vector((0.04, 0.04, 0.3)), [(0.1, 0.0), (0.12, 0.3), (0.115, 0.75), (0.1, 1.0)], sides=6)
    # the original's pommel and ferrule, verbatim
    H.frustum(f, "gold", hand + Vector((-0.03, -0.05, -0.48)), hand + Vector((-0.02, -0.04, -0.38)), (0.15, 0.15), (0.12, 0.12), sides=6)
    H.frustum(f, "gold", hand + Vector((0.03, 0.03, 0.24)), hand + Vector((0.0, 0.04, 0.44)), (0.14, 0.14), (0.17, 0.1), sides=6)
    rings = []          # (degrees, inner radius, ridge radius, outer radius, half thickness)
    for deg, r_in, r_mid, r_out, t in ((20, 0.6, 0.66, 0.74, 0.07), (36, 0.5, 0.6, 0.86, 0.1), (62, 0.43, 0.55, 0.95, 0.11), (90, 0.4, 0.54, 0.98, 0.11),
                                       (118, 0.45, 0.58, 0.95, 0.1), (142, 0.56, 0.66, 0.88, 0.08), (160, 0.68, 0.73, 0.8, 0.05)):
        rings.append([arc(r_in, deg), arc(r_mid, deg) + Y * t, arc(r_out, deg), arc(r_mid, deg) - Y * t])
    rings.append([arc(ARC_R + 0.1, 166)] * 4)           # the point (the original's outer tip line)
    S.skin(f, "steel_dk", rings, paint=lambda k, i: ("steel", "cream", "cream_dk", "steel_dk")[i])


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        pauldron(s, side)
        arms(s, side)
    weapon()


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


H.build("n009", "biped", PALETTE, make, joints(), hand="R:0,1,0.1")      # the haft's line, not the crescent's tip
