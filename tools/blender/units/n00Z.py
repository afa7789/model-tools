"""Chaos Champion (n00Z), geometry standard v2: the senior, heavier brother of the Chaos Warrior (n009).

    UNIT_SCRIPT=tools/v2/units/n00Z.py OUT_ID=n00Z-v2 tools/blender/hand_review.sh n00Z biped

Same chassis as n009 (bare orange trunk, plated back, tassets, gold knee, pointed helm, pauldrons with a gold lip),
grown: keeled helm with a gold brow plate and green eyes under it, wide cream horns in gold ferrules, pauldrons of two
lames with the gold lame between, a broad cleaver with the green edge up. Skeleton, joints, pose constants, the spell
keys and the weapon's two end pieces (pommel, tip: the grip is measured on them) are the original's
(tools/blender/units/n00Z.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's, plus a top and an under tone per mass; no flat black
    "petrol": 0x1F5F6C, "petrol_dk": 0x1A4650, "petrol_lt": 0x2F7E8E, "skin": 0xD8702C, "skin_dk": 0xB4561F,
    "skin_lt": 0xE98A42, "gold": 0xD8AE50, "gold_dk": 0xA98436, "horn": 0xF2E8CA, "horn_dk": 0xCDBE98, "visor": 0x123038,
    "belt": 0x4A3A2E, "boot": 0x4A3528, "boot_mud": 0x3A2C24, "greave": 0x34444C, "greave_lt": 0x4B5F69,
    "greave_dk": 0x27343B, "steel": 0x8C96A2, "steel_dk": 0x6C7682, "wood": 0x6A4E38, "eye": 0x30FF40, "edge": 0x38F048,
}
SKIN = ("skin_lt", "skin", "skin_dk")
PLATE = ("petrol_lt", "petrol", "petrol_dk")
DARK = ("petrol", "petrol_dk", "petrol_dk")
GOLD = ("gold", "gold", "gold_dk")
BONE = ("horn", "horn", "horn_dk")
IRON = ("greave_lt", "greave", "greave_dk")

# joints (metres of the biped): the original's
HIP, KNEE, ANKLE, LEG_X = 1.15, 0.66, 0.2, 0.31
WAIST, NECK, TOP = 1.38, 2.0, 2.7
SH_X, SH_Y, EL_Y, WR_Y = 0.66, 2.0, 1.47, 0.85
HAND_X = 0.7
# pose of the role `shoulder`: the right hand holds the grip in front of the chest, the blade lies on the right
# pauldron and points back and up
ELBOW_R, HAND_R = (-0.78, 1.5, 0.1), (-0.72, 1.55, 0.6)
AIM, EDGE_UP = Vector((0, 0.83, -0.56)), Vector((0, 0.56, 0.83))

# the trunk: dry waist, chest pushed forward, closing to the neck (t, half width, front, back)
CHEST = S.body([(1.26, 0.36, 0.27, 0.25), (1.5, 0.43, 0.33, 0.27), (1.82, 0.57, 0.46, 0.3), (2.02, 0.56, 0.47, 0.3),
                (2.16, 0.42, 0.37, 0.27), (2.26, 0.26, 0.25, 0.22)])
# unit outline of the helm: a keel down the face, round at the back
KEEL = [(1, 0), (0.8, 0.6), (0.35, 0.92), (0, 1.12), (-0.35, 0.92), (-0.8, 0.6), (-1, 0), (-0.75, -0.7), (0, -1), (0.75, -0.7)]
HELM_Z = 0.26
# unit outline of a pauldron lame (u out of the shoulder, v to the front): its front and back ends rise to a point
PAULD = [(1, 0), (0.84, 0.55), (0.42, 1.0), (-0.2, 0.84), (-0.7, 0.38), (-0.7, -0.38), (-0.2, -0.84), (0.42, -1.0), (0.84, -0.55)]


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def face_z(x):
    """The helm's front surface at the brow, x across."""
    return HELM_Z + 0.34 - 0.62 * abs(x)


def head():
    """Keeled helm closing to a pale spire, a dark eye slot under a gold brow plate, green slanted eyes, and the wide
    cream horns in gold ferrules."""
    z = HELM_Z
    S.loft("head", PLATE, [((0, 1.66, z + 0.06), 0.14, 0.18, 0.16), ((0, 1.84, z + 0.02), 0.27, 0.27, 0.25),
                           ((0, 2.08, z), 0.32, 0.3, 0.3), ((0, 2.26, z - 0.02), 0.28, 0.26, 0.29)], axis=Y, outline=KEEL)
    S.loft("head", ("petrol_lt", "petrol_lt", "petrol"), [((0, 2.24, z - 0.02), 0.285, 0.265, 0.295), ((0, 2.38, z - 0.03), 0.2, 0.19, 0.22),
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
        eye = [(-0.075 * s, -0.045), (0.085 * s, -0.01), (0.1 * s, 0.055), (-0.06 * s, 0.01)]
        S.profile("head", "eye", eye, 0.09, origin=(s * 0.155, 2.005, face_z(0.155) + 0.01), u=(1, 0, -0.62 * s), v=Y)
        horn = [((s * 0.2, 2.17, 0.34), 0.2), ((s * 0.52, 2.33, 0.38), 0.19), ((s * 0.76, 2.53, 0.39), 0.16),
                ((s * 0.9, 2.76, 0.38), 0.115), ((s * 0.95, 2.96, 0.35), 0.06), ((s * 0.95, 3.08, 0.33), 0.0)]
        S.sweep("head", BONE, horn, side=Z, sides=6)
        S.loft("head", GOLD, [((s * 0.24, 2.19, 0.345), 0.225), ((s * 0.36, 2.25, 0.36), 0.22)], sides=6, side=Z, front=Y)     # ferrule


def torso():
    S.loft("spine", SKIN, [CHEST(t) for t in (1.26, 1.5, 1.82, 2.02, 2.16, 2.26)], sides=12, **CHEST.frame)
    for s in (-1, 1):
        S.plate("spine", ("skin_lt", "skin_lt", "skin_dk"),
                CHEST, [(s * 0.04, 2.1), (s * 0.3, 2.14), (s * 0.47, 2.0), (s * 0.43, 1.8), (s * 0.2, 1.71), (s * 0.04, 1.78)], lift=0.05)
    # back plate, with the gold band across its top
    S.plate("spine", DARK, CHEST, [(-0.3, 1.3), (0.3, 1.3), (0.48, 1.9), (0.42, 2.14), (-0.42, 2.14), (-0.48, 1.9)], face=-1, lift=0.09)
    S.plate("spine", GOLD, CHEST, [(-0.4, 2.04), (0.4, 2.04), (0.34, 2.2), (-0.34, 2.2)], face=-1, lift=0.13)
    S.hull("spine", DARK, S.ball((0, 2.14, 0.08), (0.31, 0.19, 0.3), n=12))          # gorget, on the head's pivot


def pelvis():
    S.loft("pelvis", SKIN, [((0, 0.88, 0), 0.28, 0.22), ((0, 1.0, 0), 0.43, 0.3), ((0, 1.22, 0), 0.4, 0.3), ((0, 1.3, 0), 0.36, 0.27)],
           sides=10, axis=Y)
    S.loft("pelvis", "belt", [((0, 1.19, 0), 0.38, 0.29), ((0, 1.23, 0), 0.42, 0.33), ((0, 1.36, 0), 0.41, 0.32), ((0, 1.4, 0), 0.37, 0.28)],
           sides=10, axis=Y)
    tab = [(-0.2, 1.3), (0.2, 1.3), (0.17, 0.98), (0, 0.8), (-0.17, 0.98)]
    S.profile("pelvis", "gold", [(a * 1.22, 1.3 + (b - 1.3) * 1.12) for a, b in tab], 0.08, origin=(0, 0, 0.29), u=X, v=Y)
    S.profile("pelvis", "petrol_dk", tab, 0.12, origin=(0, 0, 0.31), u=X, v=Y, bevel=0.02)
    S.hull("pelvis", DARK, [(x, y, z) for x, y in ((-0.4, 1.32), (0.4, 1.32), (-0.32, 0.98), (0.32, 0.98), (0, 0.84))
                            for z in (-0.2, -0.33)])                                                    # back tasset
    for s in (-1, 1):       # side tassets, flaring out over the thighs
        S.hull("pelvis", PLATE, [(s * 0.36, 1.32, 0.19), (s * 0.36, 1.32, -0.19), (s * 0.48, 1.32, 0.16), (s * 0.48, 1.32, -0.16),
                                 (s * 0.44, 0.93, 0.21), (s * 0.44, 0.93, -0.21), (s * 0.6, 0.96, 0.17), (s * 0.6, 0.96, -0.17),
                                 (s * 0.6, 1.12, 0.0)])


def legs(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "skin", hip, 0.24, 0.25, grow=1.0)
    S.limb(f"thigh.{side}", SKIN, hip + Vector((0, 0.04, 0)), knee, (0.25, 0.27), (0.19, 0.21), swell=1.08, bend=(0, 0, 0.02))
    S.joint(f"shin.{side}", "greave_dk", knee, 0.2, 0.21, grow=1.05)
    # greave: flared at the knee, calf to the back, closing on the ankle; the boot under it
    S.loft(f"shin.{side}", IRON, [((x, 0.78, 0.03), 0.2, 0.2, 0.17), ((x, 0.66, 0.03), 0.235, 0.24, 0.22), ((x, 0.46, 0.02), 0.2, 0.19, 0.23),
                                  ((x, 0.3, 0.02), 0.205, 0.2, 0.2)], sides=8, axis=Y)
    S.loft(f"shin.{side}", "boot", [((x, 0.32, 0.02), 0.225, 0.22, 0.22), ((x, 0.16, 0.02), 0.235, 0.23, 0.22)], sides=8, axis=Y)
    S.hull(f"shin.{side}", GOLD, [(x, 0.88, 0.2), (x, 0.5, 0.22), (x + 0.19, 0.69, 0.15), (x - 0.19, 0.69, 0.15), (x, 0.72, 0.31), (x, 0.62, 0.3),
                                  (x + 0.1, 0.69, 0.02), (x - 0.1, 0.69, 0.02)])                          # poleyn
    S.joint(f"foot.{side}", "boot_mud", ankle, 0.2, 0.2, grow=1.0)
    shoe = [((x, 0.11, -0.22), 0.14, 0.08, 0.09), ((x, 0.12, -0.1), 0.22, 0.14, 0.1), ((x, 0.12, 0.12), 0.24, 0.13, 0.1),
            ((x, 0.1, 0.34), 0.22, 0.07, 0.08), ((x, 0.08, 0.5), 0.13, 0.02, 0.06)]
    S.loft(f"foot.{side}", ("boot", "boot", "boot_mud"), shoe, sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "greave_dk", [((x, 0.025, z), w, 0.025) for z, w in ((-0.25, 0.14), (-0.16, 0.24), (0.34, 0.25), (0.53, 0.14))],
           shape="rect", side=X, front=Y, axis=Z)


def couter(bone, elbow):
    """Gold elbow cap: a faceted diamond behind the joint."""
    e = Vector(elbow)
    S.hull(bone, GOLD, [e + Vector(p) for p in ((0, 0.2, -0.1), (0, -0.2, -0.1), (0.17, 0, -0.08), (-0.17, 0, -0.08), (0, 0, -0.3),
                                                (0.1, 0, 0.02), (-0.1, 0, 0.02))])


def left_arm():
    """The free arm (it swings): hanging, petrol vambrace with a gold cuff, closed iron gauntlet."""
    sh, el = Vector((SH_X, SH_Y, 0)), Vector((SH_X + 0.02, EL_Y, 0.02))
    S.joint("arm.L", "skin", sh, 0.2, 0.21, grow=1.0)
    S.limb("arm.L", SKIN, sh, el, (0.2, 0.22), (0.15, 0.16), swell=1.12)
    fe, wr = Vector((HAND_X, EL_Y, 0)), Vector((HAND_X, 1.0, 0.03))
    S.joint("forearm.L", "skin_dk", fe, 0.16, 0.16, grow=1.05)
    couter("forearm.L", fe)
    S.loft("forearm.L", PLATE, [(fe + Vector((0, -0.02, 0)), 0.17, 0.17), (lerp(fe, wr, 0.35), 0.215, 0.22, 0.2), (wr, 0.19, 0.19)], sides=8)
    S.loft("forearm.L", GOLD, [((HAND_X, 1.15, 0.02), 0.2, 0.2), ((HAND_X, 1.11, 0.02), 0.235, 0.235), ((HAND_X, 0.99, 0.03), 0.23, 0.23)],
           sides=8, axis=Y)
    S.hull("forearm.L", IRON, S.ring_points([((HAND_X, 1.02, 0.04), 0.15, 0.13), ((HAND_X, 0.82, 0.08), 0.21, 0.19, 0.15),
                                             ((HAND_X, 0.66, 0.13), 0.16, 0.13, 0.1)], sides=7, axis=Y))
    S.loft("forearm.L", "greave", [((HAND_X - 0.17, 0.96, 0.1), 0.07, 0.08), ((HAND_X - 0.2, 0.8, 0.2), 0.06, 0.07),
                                   ((HAND_X - 0.16, 0.7, 0.26), 0.0)], sides=5)                          # thumb


def blade(f, at):
    """Between the original's guard station and its tip pieces: a narrow ricasso over the pauldron, then the steel
    back steps down into a broad belly; the green edge is a ridge along the top (the side the match camera sees)."""
    def steel(lo, hi):
        return [(0, lo), (0.05, lo + 0.08), (0.05, hi), (-0.05, hi), (-0.05, lo + 0.08)]

    def green(b, top):
        return [(-0.08, b), (0.08, b), (0.08, top - 0.06), (0, top), (-0.08, top - 0.06)]

    frame = {"side": X, "front": EDGE_UP, "axis": AIM}
    S.loft(f, ("steel", "steel", "steel_dk"), [(at(d), steel(lo, hi)) for d, lo, hi in (
        (0.54, -0.13, 0.08), (0.84, -0.13, 0.08), (0.94, -0.33, 0.08), (1.25, -0.31, 0.09), (1.5, -0.27, 0.1))], **frame)
    S.loft(f, "edge", [(at(d), green(b, top)) for d, b, top in ((0.54, 0.05, 0.2), (0.9, 0.05, 0.24), (1.12, 0.06, 0.33), (1.5, 0.08, 0.32))],
           **frame)
    # the original's tip pieces, verbatim: the grip is measured on their far vertices
    H.frustum(f, "steel", at(1.5, -0.1), at(1.86, 0.0), (0.05, 0.17), (0.02, 0.02), sides=4)
    H.frustum(f, "edge", at(1.5, 0.2), at(1.86, 0.06), (0.08, 0.12), (0.03, 0.03), sides=4)


def right_arm_and_blade():
    """Right arm bent: the hand holds the grip in front of the chest; the cleaver lies on the pauldron."""
    f, sh, el, hand = "forearm.R", Vector((-SH_X, SH_Y, 0)), Vector(ELBOW_R), Vector(HAND_R)
    S.joint("arm.R", "skin", sh, 0.2, 0.21, grow=1.0)
    S.limb("arm.R", SKIN, sh, el, (0.2, 0.22), (0.16, 0.17), swell=1.1)
    S.joint(f, "skin_dk", el, 0.17, 0.17, grow=1.05)
    couter(f, el)
    S.loft(f, PLATE, [(el, 0.17, 0.17), (lerp(el, hand, 0.35), 0.21, 0.21), (lerp(el, hand, 0.72), 0.19, 0.19)], sides=8)
    S.hull(f, IRON, S.ball(hand, (0.2, 0.17, 0.2), n=14, axis=AIM))                                       # gauntlet closed on the grip
    S.box(f, "greave_lt", hand + Vector((0, 0.02, 0.17)), (0.34, 0.2, 0.12), bevel=0.04, axes=(X, AIM, EDGE_UP))     # knuckle plate

    def at(d, up=0.0):
        return hand + AIM * d + EDGE_UP * up
    S.lathe(f, "wood", at(-0.42), at(0.5), [(0.07, 0.0), (0.09, 0.3), (0.085, 0.7), (0.07, 1.0)], sides=6)       # grip
    H.frustum(f, "gold", at(-0.52), at(-0.36), (0.13, 0.13), (0.1, 0.1), sides=6)                               # pommel: the original's
    guard = []          # one swept quillon: long on the edge side, short under the back (it sits on the pauldron)
    for d, up, w in ((0.42, -0.17, 0.1), (0.58, -0.17, 0.1), (0.42, 0.12, 0.12), (0.6, 0.12, 0.12), (0.52, 0.32, 0.08), (0.68, 0.42, 0.05)):
        guard += [at(d, up) + X * w, at(d, up) - X * w]
    S.hull(f, GOLD, guard)
    blade(f, at)


def pauldron(s, side):
    """Two lames with a gold lip: a pale dome over the joint, a darker lame flaring out under it, both drawn to a
    raised point front and back (PAULD), and one thick gold rim on the lower edge."""
    bone = f"arm.{side}"
    S.loft(bone, ("petrol_lt", "petrol_lt", "petrol"),
           [((s * 0.3, 2.3, 0.02), 0.13, 0.28, 0.3), ((s * 0.52, 2.23, 0.02), 0.23, 0.4, 0.43), ((s * 0.76, 2.02, 0.02), 0.23, 0.43, 0.46),
            ((s * 0.87, 1.89, 0.02), 0.16, 0.39, 0.42)], outline=PAULD)
    S.loft(bone, DARK, [((s * 0.78, 1.95, 0.02), 0.15, 0.38, 0.41), ((s * 0.94, 1.78, 0.02), 0.19, 0.42, 0.45), ((s * 0.99, 1.71, 0.02), 0.16, 0.4, 0.43)],
           outline=PAULD)
    S.loft(bone, GOLD, [((s * 0.96, 1.75, 0.02), 0.16, 0.41, 0.44), ((s * 1.02, 1.68, 0.02), 0.19, 0.44, 0.47), ((s * 1.05, 1.61, 0.02), 0.13, 0.4, 0.43)],
           outline=PAULD)


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        pauldron(s, side)
    left_arm()
    right_arm_and_blade()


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
