"""Chaos Champion (n00Z), v3: a Furnace Company officer (tools/v2/CHAOS-CORP.md), the senior form of the Chaos
Warrior (n009, same Company uniform, same kind of horned demon).

    UNIT_SCRIPT=tools/v2/units/n00Z.py OUT_ID=n00Z-v3 tools/blender/hand_review.sh n00Z biped

Red-orange demon body kept bare where it reads (chest in the open V of the coat, both arms); the plate armour of v2
becomes a charcoal officer's coat (one skin, lighter top, gold lapels down to the skirt), charcoal trousers, tall
boots, one grey belt with the red valve emblem of the Company as its buckle, and the same keeled horned helm and
pauldrons recoloured to the uniform (each a value step apart from the coat). The weapon is the user's new curved
sword (coordinator 2026-12-10, grip gate waived for it): a short wrapped hilt with a flat gold pommel block, a guard
with one pale spur hooking forward, one broad crescent blade sweeping forward and up to a long point, the back
concave with a small hook near the guard; dark steel with a pale edge band. Skeleton, joints, pose constants and the
spell keys are the original's, unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # Company uniform (charcoal with a lighter top, never black, as the Twins' suit), demon skin, gold trim
    "coat_hi": 0x4F474C, "coat": 0x332E31, "coat_dk": 0x241F22,
    "pauld_hi": 0x5B5358, "pauld": 0x3E383C, "helm_hi": 0x665D63, "helm": 0x463F44,
    "trouser_hi": 0x3D373A, "trouser": 0x2B2629, "boot_hi": 0x3E3330, "boot": 0x2A2220, "sole": 0x1E1918,
    "skin": 0xD8702C, "skin_dk": 0xB4561F, "skin_lt": 0xE98A42, "gold": 0xD8AE50, "gold_dk": 0xA98436,
    "horn": 0xF2E8CA, "horn_dk": 0xCDBE98, "visor": 0x2A1618, "eye": 0x30FF40,
    "belt": 0x77727A, "belt_dk": 0x5C5860, "valve": 0xB5202C, "valve_dk": 0x861820,
    "steel_hi": 0x7A8490, "steel": 0x5A626E, "steel_dk": 0x454C57, "edge": 0xD6DDE5, "edge_dk": 0xAEB7C2, "wrap": 0x4A2A24,
}
SKIN = ("skin_lt", "skin", "skin_dk")
COAT = ("coat_hi", "coat", "coat_dk")
PAULD = ("pauld_hi", "pauld", "coat_dk")
HELM = ("helm_hi", "helm", "coat_dk")
TROUSER = ("trouser_hi", "trouser", "coat_dk")
BOOT = ("boot_hi", "boot", "sole")
GOLD = ("gold", "gold", "gold_dk")
BONE = ("horn", "horn", "horn_dk")
STEEL = ("steel_hi", "steel", "steel_dk")
EDGE = ("edge", "edge", "edge_dk")

# joints (metres of the biped): the original's
HIP, KNEE, ANKLE, LEG_X = 1.15, 0.66, 0.2, 0.31
WAIST, NECK, TOP = 1.38, 2.0, 2.7
SH_X, SH_Y, EL_Y, WR_Y = 0.66, 2.0, 1.47, 0.85
HAND_X = 0.7
# the original's pose: the right hand in front of the chest; the sword now points forward and up from it
ELBOW_R, HAND_R = (-0.78, 1.5, 0.1), (-0.72, 1.55, 0.6)
# along the blade: up, forward and leaning out; its flat faces level, between the side and the front, so both lane
# profiles and the match front see the crescent (a blade along the camera's line would show only its edge)
AIM = Vector((-0.34, 0.83, 0.44)).normalized()
BACK = AIM.cross(Vector((0.79, 0, 0.61))).normalized()
BACK = BACK if BACK.y > 0 else -BACK       # toward the blade's back: up, back and in; the edge faces out and forward
FLAT = AIM.cross(BACK).normalized()        # the blade's thickness

# the trunk: dry waist, chest pushed forward, closing to the neck (t, half width, front, back)
CHEST = S.body([(1.26, 0.36, 0.27, 0.25), (1.5, 0.43, 0.33, 0.27), (1.82, 0.57, 0.46, 0.3), (2.02, 0.56, 0.47, 0.3),
                (2.16, 0.42, 0.37, 0.27), (2.26, 0.26, 0.25, 0.22)])
# unit outline of the helm: a keel down the face, round at the back
KEEL = [(1, 0), (0.8, 0.6), (0.35, 0.92), (0, 1.12), (-0.35, 0.92), (-0.8, 0.6), (-1, 0), (-0.75, -0.7), (0, -1), (0.75, -0.7)]
HELM_Z = 0.26
# unit outline of the pauldron (u out of the shoulder, v to the front): its front and back ends rise to a point
PAULD_OUT = [(1, 0), (0.84, 0.55), (0.42, 1.0), (-0.2, 0.84), (-0.7, 0.38), (-0.7, -0.38), (-0.2, -0.84), (0.42, -1.0), (0.84, -0.55)]
# the coat: (t, grow, gap in degrees each side of the front); the V opens from the belt to the collar
COAT_ROWS = [(1.24, 0.05, 9), (1.5, 0.045, 20), (1.82, 0.045, 33), (2.02, 0.045, 42), (2.15, 0.05, 54)]
SKIRT = [(1.36, 0.43, 0.33, 0.32, 22), (1.12, 0.5, 0.37, 0.38, 30), (1.01, 0.535, 0.385, 0.405, 33), (0.87, 0.575, 0.415, 0.445, 38)]
#        y, w, front, back, gap: the last band is the gold hem
FOLDS = 8
TAIL = (0.0, 0.0, 0.14, 0.2)          # how far each skirt ring falls at the back
LAPEL = (0, 2 * FOLDS - 1)          # the section edges next to the two lips: the gold lapels
# the sword in (a along AIM, b toward BACK) metres from the hand: the cutting edge (guard to point, a convex arc with
# the belly widest near the middle) and the back (point to guard: concave, a small hook rising near the guard)
EDGE_LINE = [(0.18, -0.09), (0.36, -0.24), (0.58, -0.35), (0.8, -0.37), (1.0, -0.3), (1.17, -0.14), (1.31, 0.07),
             (1.42, 0.29), (1.49, 0.47)]
BACK_LINE = [(1.34, 0.34), (1.14, 0.23), (0.92, 0.15), (0.68, 0.11), (0.5, 0.11), (0.43, 0.19), (0.33, 0.31), (0.31, 0.22),
             (0.28, 0.1), (0.18, 0.08)]
BAND = [0.07, 0.1, 0.12, 0.13, 0.12, 0.11, 0.09, 0.06, 0.0]          # the pale edge band's width at each edge point


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def face_z(x):
    """The helm's front surface at the brow, x across."""
    return HELM_Z + 0.34 - 0.62 * abs(x)


def head():
    """Keeled helm closing to a spire, a dark eye slot under a gold brow plate, green slanted eyes, the wide cream
    horns in gold ferrules."""
    z = HELM_Z
    S.loft("head", HELM, [((0, 1.66, z + 0.06), 0.14, 0.18, 0.16), ((0, 1.84, z + 0.02), 0.27, 0.27, 0.25),
                          ((0, 2.08, z), 0.32, 0.3, 0.3), ((0, 2.26, z - 0.02), 0.28, 0.26, 0.29)], axis=Y, outline=KEEL)
    S.loft("head", ("helm_hi", "helm_hi", "helm"), [((0, 2.24, z - 0.02), 0.285, 0.265, 0.295), ((0, 2.38, z - 0.03), 0.2, 0.19, 0.22),
                                                    ((0, 2.5, z - 0.02), 0.1, 0.1, 0.11), ((0, 2.64, z + 0.02), 0.0)],
           axis=Y, outline=KEEL)
    slot = []
    for x in (-0.27, -0.13, 0.0, 0.13, 0.27):
        slot += [(x, y, face_z(x) + d) for y in (1.92, 2.1) for d in (0.025, -0.12)]
    S.hull("head", "visor", slot)
    brow = []           # gold brow plate: a triangle with its point up the spire, overhanging the slot
    for x, y in ((-0.33, 2.1), (0.33, 2.1), (-0.3, 2.2), (0.3, 2.2), (0, 2.06), (0, 2.42)):
        brow += [(x, y, face_z(x) + 0.08 - (y - 2.1) * 0.25), (x, y, face_z(x) - 0.1)]
    S.hull("head", GOLD, brow)
    S.hull("head", GOLD, [(x, y, face_z(0) + d) for x in (-0.055, 0.055) for y, d in ((2.1, 0.09), (1.88, 0.07), (2.1, -0.1), (1.88, -0.1))])   # nasal
    for s in (-1, 1):
        eye = [(-0.105 * s, -0.06), (0.12 * s, -0.015), (0.14 * s, 0.075), (-0.085 * s, 0.015)]       # wide enough to read
        S.profile("head", "eye", eye, 0.1, origin=(s * 0.165, 2.005, face_z(0.165) + 0.01), u=(1, 0, -0.62 * s), v=Y)
        horn = [((s * 0.2, 2.17, 0.34), 0.2), ((s * 0.52, 2.33, 0.38), 0.19), ((s * 0.76, 2.53, 0.39), 0.16),
                ((s * 0.9, 2.76, 0.38), 0.115), ((s * 0.95, 2.96, 0.35), 0.06), ((s * 0.95, 3.08, 0.33), 0.0)]
        S.sweep("head", BONE, horn, side=Z, sides=6)
        S.loft("head", GOLD, [((s * 0.24, 2.19, 0.345), 0.225), ((s * 0.36, 2.25, 0.36), 0.22)], sides=6, side=Z, front=Y)     # ferrule


def lapels(k, i):
    return "gold" if i in LAPEL else None


def torso():
    """Bare chest in the open V of the officer's coat: the coat is one skin round the trunk, its lips gold."""
    S.loft("spine", SKIN, [CHEST(t) for t in (1.26, 1.5, 1.82, 2.02, 2.16, 2.26)], sides=12, **CHEST.frame)
    for s in (-1, 1):
        S.plate("spine", ("skin_lt", "skin_lt", "skin_dk"),
                CHEST, [(s * 0.04, 2.1), (s * 0.3, 2.14), (s * 0.4, 2.0), (s * 0.36, 1.8), (s * 0.2, 1.71), (s * 0.04, 1.78)], lift=0.05)
    rings = []
    for t, g, gap in COAT_ROWS:
        _, w, f, b = CHEST(t, g)
        rings.append([(u, t, v) for u, v in S.pleated(w, f, b, folds=FOLDS, gap=gap, apex=0.4)])
    S.skin("spine", COAT, rings, paint=lapels)
    S.hull("spine", COAT, S.ball((0, 2.14, 0.06), (0.32, 0.2, 0.3), n=12))          # high collar, on the head's pivot


def pelvis():
    """Charcoal trousers, the grey belt with the Company's red valve as its buckle, the coat skirt over the hips."""
    S.loft("pelvis", TROUSER, [((0, 0.88, 0), 0.28, 0.22), ((0, 1.0, 0), 0.43, 0.3), ((0, 1.22, 0), 0.4, 0.3), ((0, 1.3, 0), 0.36, 0.27)],
           sides=10, axis=Y)
    # the officer's tails: the two lower rings fall and reach further at the back
    rings = [[(u, y - TAIL[k] * max(0.0, -v / b), v * (1 + 0.5 * TAIL[k] * (v < 0)))
              for u, v in S.pleated(w, f, b, folds=FOLDS, deep=0.03, gap=gap, apex=0.5)] for k, (y, w, f, b, gap) in enumerate(SKIRT)]
    mid, hem = {"pelvis": 0.7, "thigh.L": 0.15, "thigh.R": 0.15}, {"pelvis": 0.5, "thigh.L": 0.25, "thigh.R": 0.25}
    S.skin("pelvis", COAT, rings, paint=lambda k, i: "gold" if k == 2 else lapels(k, i),
           weights=[{"pelvis": 1.0}, {"pelvis": 1.0}, mid, hem])
    S.loft("pelvis", ("belt", "belt", "belt_dk"),
           [((0, 1.21, 0), 0.47, 0.37, 0.36), ((0, 1.24, 0), 0.5, 0.4, 0.39), ((0, 1.36, 0), 0.49, 0.39, 0.38), ((0, 1.39, 0), 0.46, 0.36, 0.35)],
           sides=12, axis=Y)
    # the valve: one flat red wheel plate, a darker hub, standing on the belt's front
    S.lathe("pelvis", ("valve", "valve", "valve_dk"), (0, 1.3, 0.37), (0, 1.3, 0.47), [(0.17, 0.0), (0.17, 0.6), (0.14, 1.0)], sides=8)
    S.lathe("pelvis", "valve_dk", (0, 1.3, 0.45), (0, 1.3, 0.5), [(0.06, 0.0), (0.05, 1.0)], sides=6)


def legs(s, side):
    """Trouser thigh, a knee the boot's flared cuff sits on, a tall boot with a calf, a foot with a toe and a sole."""
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "trouser", hip, 0.24, 0.25, grow=1.0)
    S.limb(f"thigh.{side}", TROUSER, hip + Vector((0, 0.04, 0)), knee, (0.25, 0.27), (0.19, 0.21), swell=1.08, bend=(0, 0, 0.02))
    S.joint(f"shin.{side}", "trouser", knee, 0.2, 0.21, grow=1.02)
    S.loft(f"shin.{side}", BOOT, [((x, 0.78, 0.03), 0.2, 0.22, 0.19), ((x, 0.72, 0.03), 0.24, 0.255, 0.225), ((x, 0.64, 0.03), 0.235, 0.24, 0.23),
                                  ((x, 0.46, 0.02), 0.205, 0.19, 0.235), ((x, 0.28, 0.02), 0.21, 0.2, 0.21), ((x, 0.16, 0.02), 0.235, 0.23, 0.22)],
           sides=8, axis=Y)
    S.loft(f"shin.{side}", GOLD, [((x, 0.8, 0.03), 0.215, 0.235, 0.205), ((x, 0.75, 0.03), 0.255, 0.27, 0.24), ((x, 0.69, 0.03), 0.25, 0.265, 0.235)],
           sides=8, axis=Y)                                                                             # boot cuff rim
    S.joint(f"foot.{side}", "boot", ankle, 0.2, 0.2, grow=1.0)
    shoe = [((x, 0.11, -0.22), 0.14, 0.08, 0.09), ((x, 0.12, -0.1), 0.22, 0.14, 0.1), ((x, 0.12, 0.12), 0.24, 0.13, 0.1),
            ((x, 0.1, 0.34), 0.22, 0.07, 0.08), ((x, 0.08, 0.5), 0.13, 0.02, 0.06)]
    S.loft(f"foot.{side}", BOOT, shoe, sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "sole", [((x, 0.025, z), w, 0.025) for z, w in ((-0.25, 0.14), (-0.16, 0.24), (0.34, 0.25), (0.53, 0.14))],
           shape="rect", side=X, front=Y, axis=Z)


def left_arm():
    """The free arm (it swings): bare demon arm, a charcoal gauntlet cuff with a gold rim, closed charcoal glove."""
    sh, el = Vector((SH_X, SH_Y, 0)), Vector((SH_X + 0.02, EL_Y, 0.02))
    S.joint("arm.L", "skin", sh, 0.2, 0.21, grow=1.0)
    S.limb("arm.L", SKIN, sh, el, (0.2, 0.22), (0.15, 0.16), swell=1.12)
    fe, wr = Vector((HAND_X, EL_Y, 0)), Vector((HAND_X, 1.0, 0.03))
    S.joint("forearm.L", "skin_dk", fe, 0.16, 0.16, grow=1.05)
    S.loft("forearm.L", SKIN, [(fe + Vector((0, -0.02, 0)), 0.16, 0.16), (lerp(fe, wr, 0.35), 0.19, 0.2, 0.18), (wr, 0.17, 0.17)], sides=8)
    S.loft("forearm.L", COAT, [((HAND_X, 1.11, 0.02), 0.19, 0.19), ((HAND_X, 1.07, 0.02), 0.225, 0.225), ((HAND_X, 0.99, 0.03), 0.21, 0.21)],
           sides=8, axis=Y)
    S.loft("forearm.L", "gold", [((HAND_X, 1.13, 0.02), 0.215, 0.215), ((HAND_X, 1.07, 0.02), 0.235, 0.235)], sides=8, axis=Y)
    S.hull("forearm.L", COAT, S.ring_points([((HAND_X, 1.02, 0.04), 0.15, 0.13), ((HAND_X, 0.82, 0.08), 0.21, 0.19, 0.15),
                                             ((HAND_X, 0.66, 0.13), 0.16, 0.13, 0.1)], sides=7, axis=Y))
    S.loft("forearm.L", "coat", [((HAND_X - 0.17, 0.96, 0.1), 0.07, 0.08), ((HAND_X - 0.2, 0.8, 0.2), 0.06, 0.07),
                                 ((HAND_X - 0.16, 0.7, 0.26), 0.0)], sides=5)                          # thumb


def inset(line, widths):
    """The line moved into the blade (to its left, walking guard to point) by each point's width."""
    out = []
    for i, ((a, b), w) in enumerate(zip(line, widths)):
        (a0, b0), (a1, b1) = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
        da, db = a1 - a0, b1 - b0
        n = (da * da + db * db) ** 0.5
        out.append((a - db / n * w, b + da / n * w))
    return out


def sword(f, hand):
    """Short wrapped hilt, flat gold pommel block, guard bar with a pale spur hooking forward, the crescent blade."""
    def at(a, b=0.0):
        return hand + AIM * a + BACK * b
    frame = {"origin": hand, "u": AIM, "v": BACK}
    S.lathe(f, "wrap", at(-0.22), at(0.13), [(0.06, 0.0), (0.07, 0.2), (0.06, 0.4), (0.07, 0.6), (0.06, 0.8), (0.065, 1.0)], sides=6)
    S.box(f, GOLD, at(-0.25), (0.17, 0.08, 0.22), bevel=0.025, axes=(FLAT, AIM, BACK))                     # pommel block
    S.box(f, "steel_dk", at(0.155), (0.15, 0.06, 0.36), bevel=0.02, axes=(FLAT, AIM, BACK))               # guard bar
    spur = [(0.12, -0.13), (0.19, -0.14), (0.27, -0.27), (0.4, -0.45), (0.23, -0.37), (0.13, -0.22)]
    S.profile(f, EDGE, spur, 0.09, **frame)
    S.profile(f, STEEL, EDGE_LINE + BACK_LINE, 0.12, **frame)
    S.profile(f, EDGE, EDGE_LINE + inset(EDGE_LINE, BAND)[-2::-1], 0.135, **frame)


def right_arm():
    """Right arm bent: the hand holds the hilt in front of the chest, the sword forward and up."""
    f, sh, el, hand = "forearm.R", Vector((-SH_X, SH_Y, 0)), Vector(ELBOW_R), Vector(HAND_R)
    S.joint("arm.R", "skin", sh, 0.2, 0.21, grow=1.0)
    S.limb("arm.R", SKIN, sh, el, (0.2, 0.22), (0.16, 0.17), swell=1.1)
    S.joint(f, "skin_dk", el, 0.17, 0.17, grow=1.05)
    S.loft(f, SKIN, [(el, 0.17, 0.17), (lerp(el, hand, 0.3), 0.205, 0.2), (lerp(el, hand, 0.64), 0.18, 0.18)], sides=8)
    S.loft(f, COAT, [(lerp(el, hand, 0.62), 0.2, 0.2), (lerp(el, hand, 0.68), 0.23, 0.23), (lerp(el, hand, 0.86), 0.2, 0.2)], sides=8)
    S.loft(f, "gold", [(lerp(el, hand, 0.6), 0.215, 0.215), (lerp(el, hand, 0.68), 0.24, 0.24)], sides=8)
    S.hull(f, COAT, S.ball(hand, (0.19, 0.17, 0.19), n=14, axis=AIM))                                       # glove closed on the grip
    sword(f, hand)


def pauldron(s, side):
    """One charcoal lame over the joint flaring out, a step lighter than the coat, drawn to a raised point front and
    back, and one thick gold rim on its lower edge."""
    bone = f"arm.{side}"
    S.loft(bone, PAULD, [((s * 0.3, 2.3, 0.02), 0.13, 0.28, 0.3), ((s * 0.52, 2.23, 0.02), 0.23, 0.4, 0.43), ((s * 0.76, 2.02, 0.02), 0.23, 0.43, 0.46),
                         ((s * 0.94, 1.79, 0.02), 0.19, 0.42, 0.45), ((s * 0.99, 1.71, 0.02), 0.16, 0.4, 0.43)], outline=PAULD_OUT)
    S.loft(bone, GOLD, [((s * 0.93, 1.8, 0.02), 0.16, 0.41, 0.44), ((s * 1.02, 1.68, 0.02), 0.2, 0.45, 0.48), ((s * 1.05, 1.59, 0.02), 0.13, 0.4, 0.43)],
           outline=PAULD_OUT)


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        pauldron(s, side)
    left_arm()
    right_arm()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), (SH_X, EL_Y, 0))
    out["forearm.L"] = ((HAND_X, EL_Y, 0), (HAND_X, WR_Y, 0))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


def _warcry(f, first, last, _hit):
    """Grito de guerra (CastRoar): ergue a montante verde inclinada à frente e para fora (lâmina larga bem legível de
    cima, sem encurtar num ponto vertical) enquanto o braço esquerdo dobra forte em punho cerrado sem esticar."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-10, 18, 0), "head": sc(-16, -10, 0),
        "arm.R": sc(-95, -22, -38), "forearm.R": sc(162, 18, -16),
        "arm.L": sc(-28, 14, 38), "forearm.L": sc(-72, 0, 14),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_warcry, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})


H.build("n00Z", "biped", PALETTE, make, joints(), own_arm=True, faced=True, keyed=animate)
