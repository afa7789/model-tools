"""Chaos Warrior (n009), v3: a Furnace Company mercenary in the Company's work uniform (user 2026-12-10).

    UNIT_SCRIPT=tools/v2/units/n009.py OUT_ID=n009-v3 tools/blender/hand_review.sh n009 biped

The v2 chassis (keeled iron helm with the red T visor, pauldrons, coat tails, muddy boots) dressed like the Twins and
the satyr: a sleeveless charcoal work coat and trousers in the satyr's charcoal with a lighter top tone, one grey belt
with a steel buckle, a red valve emblem high on the left breast. The demon stays a demon: bare, heavy orange arms and
the concept's short dark horns out of the helm. The pauldron keeps the concept's gold rim (the Champion, n00Z, has
wide cream horns and more gold). The sickle is heavier in the belly, with one notch in the spine, a bright cutting
edge on the inner curve and the cream bevel on the outer. Skeleton, joints, pose constants, the hand word and the
weapon's pommel, ferrule and tip point are the original's (tools/blender/units/n009.py).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # Company uniform: the satyr's warm charcoal hue, a step darker than the stone so the body reads below it,
                # and a clearly lighter top tone on the shoulders (the light block the match camera sees first),
                # one grey belt, red valve + red T on a pale iron helm (the bright head on the dark body, like the masks)
    "suit": 0x382D34, "suit_dk": 0x281F25, "suit_lt": 0x463840, "suit_hi": 0x7C6A76,
    "helm": 0x7C7A86, "helm_dk": 0x5C5A66, "helm_lt": 0xA6A4B0,
    "skin": 0xE07A30, "skin_dk": 0xBC5C22, "skin_lt": 0xEE9146, "visor": 0xF0241A, "valve": 0xE8341C, "valve_dk": 0xB8281A,
    "belt": 0x8A8892, "belt_dk": 0x6C6A74, "buckle": 0xC4C8D0,
    "boot": 0x4A3528, "boot_mud": 0x3A2C24, "greave": 0x5C5A64, "greave_lt": 0x76747E, "greave_dk": 0x46444C,
    "steel": 0x9296A0, "gold": 0xD8AE50, "gold_dk": 0xA98436, "steel_dk": 0x6A6E7A, "edge": 0xE4EAF2, "wood": 0x5A4232, "horn": 0x5E4E48, "horn_lt": 0x7A685E, "horn_dk": 0x463834, "cream": 0xF2E8CA, "cream_dk": 0xD2C6A2,
}
SKIN = ("skin_lt", "skin", "skin_dk")
SUIT = ("suit_lt", "suit", "suit_dk")
COAT_TOP = ("suit_hi", "suit_lt", "suit")          # what the match camera sees from above: shoulders, lapels, yoke
BELT = ("belt", "belt", "belt_dk")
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
    for s in (-1, 1):       # the concept's short dark horns, out of the helm's sides and up (the Champion's are wide and cream)
        horn = [((s * 0.22, 2.3, 0.24), 0.12), ((s * 0.42, 2.37, 0.25), 0.1), ((s * 0.54, 2.52, 0.24), 0.07), ((s * 0.58, 2.73, 0.22), 0.0)]
        S.sweep("head", ("horn_lt", "horn", "horn_dk"), horn, side=Z, sides=6)


def valve(centre, normal):
    """The Company's red valve wheel, flat on the coat: a rim with a hole, a cross of spokes and a hub."""
    n = Vector(normal).normalized()
    c = Vector(centre) + n * 0.03
    S.ring("spine", ("valve", "valve", "valve_dk"), c, n, 0.115, 0.04, segments=10, sides=4, squash=0.8, phase=0.5)
    u = n.cross(Y).normalized()
    v = u.cross(n).normalized()
    for a in (u + v, u - v):
        S.box("spine", "valve", c, (0.25, 0.045, 0.05), bevel=0.01, axes=(a.normalized(), n.cross(a).normalized(), n))
    S.hull("spine", "valve_dk", S.ball(c + n * 0.02, (0.05, 0.05, 0.04), n=8, axis=n))


def torso():
    """The sleeveless work coat: one skin over the chest, two broad lapels in the top tone, the valve emblem high on
    the left breast (above the level blade), a yoke across the back and a standing collar on the head's pivot."""
    S.loft("spine", SUIT, [CHEST(t) for t in (1.26, 1.5, 1.82, 2.02, 2.16, 2.26)], sides=12, **CHEST.frame)
    for s in (-1, 1):
        S.plate("spine", COAT_TOP, CHEST, [(s * 0.02, 1.8), (s * 0.2, 2.13), (s * 0.34, 2.12), (s * 0.3, 1.94), (s * 0.12, 1.74)], lift=0.06)
    p, n = S.on(CHEST, 0.3, 1.86)
    valve(p, n)
    S.plate("spine", COAT_TOP, CHEST, [(-0.3, 1.3), (0.3, 1.3), (0.47, 1.9), (0.41, 2.14), (-0.41, 2.14), (-0.47, 1.9)], face=-1, lift=0.07)
    S.hull("spine", COAT_TOP, S.ball((0, 2.14, 0.06), (0.3, 0.17, 0.28), n=12))          # standing collar, on the head's pivot


def pelvis():
    S.loft("pelvis", SUIT, [((0, 0.88, 0), 0.28, 0.22), ((0, 1.0, 0), 0.43, 0.3), ((0, 1.22, 0), 0.4, 0.3), ((0, 1.3, 0), 0.36, 0.27)],
           sides=10, axis=Y)
    S.loft("pelvis", BELT, [((0, 1.19, 0), 0.38, 0.29), ((0, 1.23, 0), 0.42, 0.33), ((0, 1.36, 0), 0.41, 0.32), ((0, 1.4, 0), 0.37, 0.28)],
           sides=10, axis=Y)
    S.box("pelvis", "buckle", (0, 1.295, 0.34), (0.22, 0.17, 0.07), bevel=0.02)
    tab = [(-0.2, 1.21), (0.2, 1.21), (0.17, 0.98), (0, 0.82), (-0.17, 0.98)]
    S.profile("pelvis", "suit_dk", tab, 0.14, origin=(0, 0, 0.3), u=X, v=Y, bevel=0.02)                   # coat front, closed
    S.hull("pelvis", SUIT, [(-0.4, 1.32, -0.2), (0.4, 1.32, -0.2), (-0.4, 1.32, -0.31), (0.4, 1.32, -0.31), (-0.34, 0.98, -0.24),
                            (0.34, 0.98, -0.24), (-0.34, 0.96, -0.42), (0.34, 0.96, -0.42), (0, 0.82, -0.3), (0, 0.8, -0.44)])   # coat tail, kicked out
    for s in (-1, 1):       # coat skirts, flaring out over the thighs
        S.hull("pelvis", SUIT, [(s * 0.36, 1.32, 0.19), (s * 0.36, 1.32, -0.19), (s * 0.48, 1.32, 0.16), (s * 0.48, 1.32, -0.16),
                                 (s * 0.44, 0.95, 0.21), (s * 0.44, 0.95, -0.21), (s * 0.59, 0.98, 0.17), (s * 0.59, 0.98, -0.17),
                                 (s * 0.59, 1.13, 0.0)])


def legs(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "suit", hip, 0.24, 0.25, grow=1.0)
    S.limb(f"thigh.{side}", SUIT, hip + Vector((0, 0.04, 0)), knee, (0.25, 0.27), (0.19, 0.21), swell=1.08, bend=(0, 0, 0.02))
    S.joint(f"shin.{side}", "suit_dk", knee, 0.2, 0.21, grow=1.05)
    # trouser leg: full at the knee, calf to the back, tucked into the muddy boot
    S.loft(f"shin.{side}", SUIT, [((x, 0.78, 0.03), 0.2, 0.2, 0.17), ((x, 0.66, 0.03), 0.235, 0.24, 0.22), ((x, 0.46, 0.02), 0.2, 0.19, 0.23),
                                  ((x, 0.36, 0.02), 0.205, 0.2, 0.2)], sides=8, axis=Y)
    S.loft(f"shin.{side}", "boot", [((x, 0.4, 0.02), 0.225, 0.22, 0.22), ((x, 0.16, 0.02), 0.24, 0.235, 0.225)], sides=8, axis=Y)
    S.hull(f"shin.{side}", IRON, [(x, 0.86, 0.2), (x, 0.52, 0.22), (x + 0.18, 0.69, 0.15), (x - 0.18, 0.69, 0.15), (x, 0.72, 0.3), (x, 0.62, 0.29),
                                  (x + 0.1, 0.69, 0.02), (x - 0.1, 0.69, 0.02)])                          # knee pad
    S.joint(f"foot.{side}", "boot_mud", ankle, 0.2, 0.2, grow=1.0)
    shoe = [((x, 0.11, -0.22), 0.14, 0.08, 0.09), ((x, 0.12, -0.1), 0.22, 0.14, 0.1), ((x, 0.12, 0.12), 0.24, 0.13, 0.1),
            ((x, 0.1, 0.34), 0.22, 0.07, 0.08), ((x, 0.08, 0.5), 0.13, 0.02, 0.06)]
    S.loft(f"foot.{side}", ("boot", "boot", "boot_mud"), shoe, sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "boot_mud", [((x, 0.025, z), w, 0.025) for z, w in ((-0.25, 0.14), (-0.16, 0.24), (0.34, 0.25), (0.53, 0.14))],
           shape="rect", side=X, front=Y, axis=Z)


def pauldron(s, side):
    """One charcoal lame in the uniform's top tone (the largest surface the match camera sees), drawn to a raised
    point front and back (PAULD), and a thick gold rim on its lower edge (the concept's trim; the Champion has more), hung
    high so the bare orange upper arm shows under it in profile."""
    bone = f"arm.{side}"
    S.loft(bone, ("suit_hi", "suit_lt", "suit"),
           [((s * 0.3, 2.27, 0.03), 0.12, 0.25, 0.27), ((s * 0.5, 2.2, 0.03), 0.21, 0.32, 0.35), ((s * 0.7, 2.07, 0.03), 0.21, 0.34, 0.37),
            ((s * 0.8, 1.96, 0.03), 0.15, 0.31, 0.34)], outline=PAULD)
    S.loft(bone, ("gold", "gold", "gold_dk"), [((s * 0.77, 2.0, 0.03), 0.15, 0.32, 0.35), ((s * 0.86, 1.89, 0.03), 0.18, 0.35, 0.38), ((s * 0.9, 1.82, 0.03), 0.12, 0.31, 0.34)],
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


def arms(s, side):
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    f = f"forearm.{side}"
    S.joint(f"arm.{side}", "skin", sh, 0.23, 0.24, grow=1.0)
    S.limb(f"arm.{side}", SKIN, sh, el, (0.23, 0.25), (0.19, 0.2), swell=1.12)                    # sleeveless coat: bare demon arm
    S.joint(f, "skin_dk", el, 0.2, 0.2, grow=1.05)
    S.loft(f, SKIN, [(el, 0.2, 0.2), (lerp(el, wr, 0.34), 0.25, 0.25), (lerp(el, wr, 0.8), 0.21, 0.21)], sides=8)         # bare demon forearm
    S.loft(f, IRON, [(lerp(el, wr, 0.8), 0.21, 0.21), (lerp(el, wr, 0.85), 0.235, 0.235), (lerp(el, wr, 0.94), 0.225, 0.225)], sides=8)       # gauntlet cuff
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
    chest, ONE lens-section skin from heel to point. A narrow neck off the ferrule, a heavy belly with one notch in
    the spine, then a long taper into the hooked point; the bright cutting edge runs along the inner curve, the wide cream bevel along the outer
    (the pale band the match camera sees from above), the dark spine under it."""
    f, hand = "forearm.R", Vector(WRIST["R"])
    S.lathe(f, "wood", hand + Vector((-0.02, -0.04, -0.4)), hand + Vector((0.04, 0.04, 0.3)), [(0.1, 0.0), (0.12, 0.3), (0.115, 0.75), (0.1, 1.0)], sides=6)
    # the original's pommel and ferrule, verbatim (steel, like the blade)
    H.frustum(f, "steel_dk", hand + Vector((-0.03, -0.05, -0.48)), hand + Vector((-0.02, -0.04, -0.38)), (0.15, 0.15), (0.12, 0.12), sides=6)
    H.frustum(f, "steel", hand + Vector((0.03, 0.03, 0.24)), hand + Vector((0.0, 0.04, 0.44)), (0.14, 0.14), (0.17, 0.1), sides=6)
    rings = []          # (degrees, inner radius, ridge radius, outer radius, half thickness)
    # one notch in the spine at the top of the belly, raked toward the point, inside the original's outer rim
    for deg, r_in, r_mid, r_out, t in ((20, 0.62, 0.67, 0.73, 0.06), (30, 0.56, 0.63, 0.8, 0.08), (44, 0.46, 0.57, 0.9, 0.1),
                                       (62, 0.39, 0.52, 0.96, 0.115), (82, 0.36, 0.5, 0.98, 0.12), (85, 0.36, 0.5, 0.88, 0.12),
                                       (104, 0.38, 0.52, 0.95, 0.115), (122, 0.46, 0.57, 0.92, 0.1), (138, 0.56, 0.63, 0.86, 0.08),
                                       (151, 0.65, 0.69, 0.81, 0.055), (160, 0.71, 0.74, 0.79, 0.035)):
        rings.append([arc(r_in, deg), arc(r_mid, deg) + Y * t, arc(r_out, deg), arc(r_mid, deg) - Y * t])
    rings.append([arc(ARC_R + 0.1, 166)] * 4)           # the point (the original's outer tip line)
    S.skin(f, "steel_dk", rings, paint=lambda k, i: ("edge", "cream", "cream_dk", "steel_dk")[i])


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
