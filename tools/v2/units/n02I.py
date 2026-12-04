"""Hrimthrusa Furioso (n02I), geometry standard v2: the same stout legendary walrus hunter (plum coat, golden layered
pauldrons, iron and gold crown with horns, gas mask with tusks, quiver with three crystal spears fanned over the head,
thin crystal spear in the left hand), rebuilt from lofted masses, joints on the pivots and designed plates.

    UNIT_SCRIPT=tools/v2/units/n02I.py OUT_ID=n02I-v2 tools/blender/hand_review.sh n02I biped

Skeleton, joints, pose constants, the spear bone and the H.build call are the original's (tools/blender/units/n02I.py).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S
import hand_unit as H
from hand_shapes import X, Y, Z

PALETTE = {     # the original's tones, plus a light step of coat, gold, skin and iron for the facets facing up
    "coat": 0x6A3454, "coat_dk": 0x4C2640, "skin": 0xC86C58, "skin_dk": 0x984B3F, "gold": 0xD8A82E, "gold_dk": 0xA07A20,
    "mask": 0x3A3C46, "iron": 0x565C6B, "goggle": 0xF0A020, "tusk": 0xE8DEC8, "boot": 0x6A3A2C, "fur": 0xA89878,
    "fur_lt": 0xCFC4AA, "beard": 0x8A745E, "wood": 0x4A3322, "crystal": 0x2FC4E8, "crystal_lt": 0x9AE6F8,
    "ice": 0x5AD8F4,
    "coat_lt": 0x824468, "gold_lt": 0xF0C648, "skin_lt": 0xDC8670, "iron_lt": 0x747B8C, "wood_lt": 0x64452E,
    "tusk_dk": 0xC2B596,
}
COAT = ("coat_lt", "coat", "coat_dk")
GOLD = ("gold_lt", "gold", "gold_dk")
SKIN = ("skin_lt", "skin", "skin_dk")
FUR = ("fur_lt", "fur", "fur")
ICE = ("crystal_lt", "crystal", "crystal")
WOOD = ("wood_lt", "wood", "wood")

HIP, KNEE, ANKLE, LEG_X = 0.85, 0.45, 0.17, 0.37
WAIST, NECK, TOP = 1.1, 2.0, 2.45
SH_X, SH_Y = 0.78, 2.0
# pose do papel (idle_caster / walk_caster): lança de cristal fina na mão esquerda por fora do flanco do casaco
BUTT, TIP = Vector((1.08, 1.46, -0.95)), Vector((0.98, 1.84, 1.92))
GRIP_L = 0.36
ELBOW = {"L": (1.02, 1.56, -0.25), "R": (-0.94, 1.52, 0.08)}
WRIST = {"L": tuple(BUTT.lerp(TIP, GRIP_L)), "R": (-0.86, 1.08, 0.32)}

AIM = (TIP - BUTT).normalized()
# the trunk: (height, half width, half depth front, half depth back). Belly forward at the belt, chest drawn back
# under the collar, the back nearly straight.
TRUNK = S.body([(0.62, 0.46, 0.50, 0.40), (0.78, 0.55, 0.66, 0.46), (1.12, 0.66, 0.83, 0.53), (1.42, 0.72, 0.79, 0.52),
                (1.72, 0.74, 0.65, 0.50), (1.98, 0.72, 0.50, 0.46), (2.10, 0.56, 0.40, 0.36), (2.22, 0.36, 0.32, 0.28)])
# a pauldron lame seen along its run: arched on top, flat underneath (u = front, v = up)
LAME = [(1.0, -0.5), (1.0, 0.4), (0.7, 1.0), (-0.7, 1.0), (-1.0, 0.4), (-1.0, -0.5)]
HEAD_Z = 0.37


def spike(bone, tone, a, b, w, d=None, **frame):
    """A faceted shard from a to its point b: four edges, widest a quarter of the way."""
    a, b, d = Vector(a), Vector(b), d or w * 0.7
    return S.loft(bone, tone, [(a, w * 0.7, d * 0.7), (a.lerp(b, 0.25), w, d), (b, 0.0, 0.0)], sides=4, shape="point",
                  axis=b - a, **frame)


def ring(bone, tone, a, b, r, lip=0.02, sides=8):
    """A chamfered hoop on the axis a -> b."""
    return S.lathe(bone, tone, a, b, [(r - lip, 0.0), (r, 0.2), (r, 0.8), (r - lip, 1.0)], sides=sides)


def head_crown():
    """Skull as one skin, jowls, the iron and gold crown, a central ice crystal with two smaller ones, curved horns."""
    S.loft("head", SKIN, [((0, 1.94, HEAD_Z), 0.26, 0.25), ((0, 2.10, HEAD_Z + 0.01), 0.325, 0.31, 0.29),
                          ((0, 2.28, HEAD_Z), 0.305, 0.29), ((0, 2.42, HEAD_Z - 0.01), 0.27, 0.26),
                          ((0, 2.52, HEAD_Z - 0.02), 0.21, 0.21), ((0, 2.57, HEAD_Z - 0.02), 0.10, 0.10)], sides=10, axis=Y)
    S.hull("head", "skin_dk", S.ball((0, 2.05, 0.45), (0.34, 0.12, 0.25), n=14))                 # jowls
    # crown: a gold band flaring up, an iron rim over it
    S.lathe("head", GOLD, (0, 2.30, HEAD_Z), (0, 2.43, HEAD_Z), [(0.30, 0.0), (0.335, 0.2), (0.35, 0.85), (0.32, 1.0)], sides=10)
    S.lathe("head", "iron", (0, 2.41, HEAD_Z), (0, 2.47, HEAD_Z), [(0.31, 0.0), (0.33, 0.4), (0.285, 1.0)], sides=10)
    spike("head", ICE, (0, 2.38, 0.64), (0, 2.74, 0.69), 0.10, 0.08, side=X, front=Z)
    for s in (-1, 1):
        spike("head", "ice", (s * 0.17, 2.40, 0.57), (s * 0.27, 2.62, 0.62), 0.075, 0.06, side=X, front=Z)
        horn = [((s * 0.25, 2.37, 0.38), 0.085), ((s * 0.38, 2.44, 0.40), 0.075), ((s * 0.47, 2.58, 0.45), 0.05),
                ((s * 0.49, 2.74, 0.52), 0.0)]
        S.loft("head", ("tusk", "tusk", "tusk_dk"), horn, sides=6)
        ring("head", "gold_dk", (s * 0.23, 2.36, 0.38), (s * 0.31, 2.41, 0.39), 0.105, sides=6)


def mask_tusks():
    """Gas mask: goggle strap, two rimmed lenses, a wedge snout with a nozzle, side filters; walrus tusks and whiskers."""
    S.lathe("head", "mask", (0, 2.20, HEAD_Z + 0.02), (0, 2.34, HEAD_Z + 0.02), [(0.30, 0.0), (0.325, 0.2), (0.325, 0.8), (0.30, 1.0)],
            sides=10)
    S.loft("head", "mask", [((0, 2.12, 0.46), 0.21, 0.16), ((0, 2.11, 0.64), 0.18, 0.14), ((0, 2.09, 0.73), 0.11, 0.09)],
           sides=8, axis=Z, side=X, front=Y)
    S.lathe("head", "iron_lt", (0, 2.09, 0.70), (0, 2.08, 0.80), [(0.085, 0.0), (0.095, 0.5), (0.07, 1.0)], sides=6)
    for s in (-1, 1):
        a, b = Vector((s * 0.13, 2.28, 0.56)), Vector((s * 0.135, 2.28, 0.68))
        S.lathe("head", "iron", a, b, [(0.105, 0.0), (0.105, 0.75), (0.085, 1.0)], sides=8)
        S.lathe("head", "goggle", a, b, [(0.07, 0.6), (0.07, 1.1), (0.04, 1.25)], sides=8)
        # side filter: a turned canister, its cap another tone
        fa, fb = Vector((s * 0.12, 2.09, 0.58)), Vector((s * 0.31, 2.03, 0.68))
        can = S.lathe("head", "iron", fa, fb, [(0.06, 0.0), (0.085, 0.45), (0.095, 0.8), (0.095, 0.95), (0.07, 1.0)], sides=8)
        S.split(can, fa.lerp(fb, 0.72), fb - fa, tone="gold_dk")
        # tusk: one curved skin to a point, a gold ring a third of the way
        tusk = [((s * 0.11, 2.04, 0.58), 0.075), ((s * 0.14, 1.82, 0.71), 0.07), ((s * 0.165, 1.58, 0.77), 0.05),
                ((s * 0.15, 1.34, 0.75), 0.0)]
        S.loft("head", ("tusk", "tusk", "tusk_dk"), tusk, sides=6, side=X, front=Z)
        ring("head", "gold", (s * 0.125, 1.91, 0.66), (s * 0.14, 1.79, 0.72), 0.09, sides=6)
        # whisker tuft hanging from the jowl
        S.loft("head", ("fur", "beard", "beard"), [((s * 0.22, 2.06, 0.52), 0.10, 0.08), ((s * 0.30, 1.86, 0.57), 0.095, 0.075),
                                                   ((s * 0.27, 1.62, 0.54), 0.0, 0.0)], sides=5)


def torso():
    """One belly-forward skin from hem to neck, split at the waist for the two bones; war belt, bandolier, lapels,
    fur hem and fur collar lie on it."""
    S.loft("pelvis", COAT, [TRUNK(t) for t in (0.62, 0.78, 1.12, 1.16)], sides=12, **TRUNK.frame)
    S.loft("spine", COAT, [TRUNK(t) for t in (1.08, 1.42, 1.72, 1.98, 2.10, 2.22)], sides=12, **TRUNK.frame)
    S.belt("pelvis", FUR, TRUNK, 0.62, 0.80, lift=0.045)                                           # fur hem
    S.belt("pelvis", GOLD, TRUNK, 1.01, 1.23, lift=0.045)                                         # war belt
    p, n = S.on(TRUNK, 0.0, 1.12)
    S.box("pelvis", "gold_dk", p + n * 0.03, (0.34, 0.30, 0.12), bevel=0.04, axes=(X, n.cross(X), n), taper=0.75)
    S.box("pelvis", "crystal", p + n * 0.09, (0.18, 0.16, 0.08), bevel=0.03, axes=(X, n.cross(X), n), taper=0.5)
    for s, flap in ((-1, "fur_lt"), (1, "gold")):
        p, n = S.on(TRUNK, s * 0.44, 0.92)
        across = Y.cross(n).normalized()
        up = n.cross(across)
        S.box("pelvis", "wood", p + n * 0.07, (0.26, 0.28, 0.16), bevel=0.04, axes=(across, up, n), taper=0.85)
        S.box("pelvis", flap, p + n * 0.13 + up * 0.08, (0.27, 0.13, 0.07), bevel=0.02, axes=(across, up, n))
    for s in (-1, 1):                                                                            # lapels, open to the collar
        S.band("spine", "coat_dk", TRUNK, [(s * 0.20, 1.26), (s * 0.27, 1.62), (s * 0.36, 1.97)], 0.16, lift=0.04)
    S.band("spine", WOOD, TRUNK, [(0.50, 2.02), (0.0, 1.62), (-0.52, 1.24)], 0.16, lift=0.06)      # bandolier
    S.band("spine", WOOD, TRUNK, [(0.50, 2.02), (0.1, 1.62), (-0.45, 1.24)], 0.16, face=-1, lift=0.05)
    # fur collar: a thick roll, high at the nape
    S.loft("spine", FUR, [((0, 1.94, 0.04), 0.46, 0.44, 0.38), ((0, 2.03, 0.05), 0.52, 0.50, 0.44), ((0, 2.13, 0.05), 0.46, 0.44, 0.40),
                          ((0, 2.20, 0.05), 0.34, 0.33, 0.32)], sides=8, axis=Y)


def quiver():
    """A staved quiver sunk into the back, three gold hoops, a fur mouth, and three crystal spears fanned over the head."""
    a, b = Vector((0, 1.08, -0.585)), Vector((0, 2.24, -0.735))

    def sec(t, grow=0.0, lip=1.0):
        return (a.lerp(b, t), (0.28 + 0.16 * t + grow) * lip, (0.19 + 0.07 * t + grow) * lip)
    S.loft("spine", WOOD, [sec(0.0, lip=0.7), sec(0.05), sec(1.0)], sides=8, axis=Y)
    for t in (0.2, 0.55, 0.9):
        S.loft("spine", GOLD, [sec(t - 0.06, 0.01), sec(t - 0.04, 0.035), sec(t + 0.04, 0.035), sec(t + 0.06, 0.01)], sides=8, axis=Y)
    S.loft("spine", FUR, [sec(0.97, 0.02), sec(1.02, 0.06), sec(1.08, 0.04), sec(1.11, -0.06)], sides=8, axis=Y)
    mouth = Vector((0, 2.26, -0.74))
    for x, y in ((-0.70, 2.88), (0.0, 3.06), (0.70, 2.88)):
        base, tip = mouth + Vector((x * 0.28, 0.0, 0.0)), Vector((x, y, -0.96))
        neck = base.lerp(tip, 0.44)
        S.lathe("spine", "gold_dk", base, neck, [(0.05, 0.0), (0.05, 0.84), (0.075, 0.88), (0.075, 1.0)], sides=6)
        S.loft("spine", ICE, [(neck, 0.06, 0.05), (base.lerp(tip, 0.58), 0.15, 0.065), (base.lerp(tip, 0.7), 0.125, 0.06),
                              (tip, 0.0, 0.0)], sides=4, shape="point", axis=tip - base, side=X, front=Z)


def pauldron(s):
    """Two overlapping arched lames with an iron crest, a fur lining under the lower one, and two ice shards."""
    def lame(tone, rows):
        return S.loft("spine", tone, [((s * x, y, z), [(a * w, b * h) for a, b in LAME]) for x, y, z, w, h in rows],
                      side=Z, front=Y)
    lame(FUR, [(0.52, 1.90, 0.0, 0.34, 0.12), (0.80, 1.82, 0.0, 0.40, 0.14), (1.07, 1.70, 0.0, 0.36, 0.10)])
    lame(("gold", "gold_dk", "gold_dk"), [(0.70, 2.00, 0.0, 0.40, 0.14), (0.86, 2.00, 0.0, 0.47, 0.20), (1.06, 1.90, 0.0, 0.48, 0.20),
                                          (1.17, 1.79, 0.0, 0.43, 0.12)])
    lame(GOLD, [(0.38, 2.16, 0.02, 0.30, 0.12), (0.52, 2.22, 0.02, 0.42, 0.22), (0.78, 2.19, 0.01, 0.47, 0.24),
                (0.98, 2.07, 0.01, 0.45, 0.20), (1.05, 2.00, 0.01, 0.40, 0.10)])
    # crest: a raised iron keel riding the top lame's ridge
    S.loft("spine", ("iron_lt", "iron", "iron"), [((s * 0.42, 2.31, 0.02), 0.0, 0.0), ((s * 0.52, 2.44, 0.02), 0.10, 0.08),
                                                  ((s * 0.78, 2.43, 0.01), 0.12, 0.09), ((s * 0.98, 2.27, 0.01), 0.10, 0.08),
                                                  ((s * 1.05, 2.12, 0.01), 0.0, 0.0)], sides=4, shape="point", side=Z, front=Y)
    spike("spine", ICE, (s * 0.74, 2.26, 0.06), (s * 1.06, 2.66, 0.04), 0.11, 0.09, side=Z)
    spike("spine", "ice", (s * 0.90, 2.10, -0.14), (s * 1.26, 2.36, -0.20), 0.09, 0.075, side=Z)


def arms():
    """Shoulder ball under the pauldron, upper arm, gold elbow cop on the pivot, short forearm with an iron bracer and
    a fur cuff, fists."""
    for s, side in S.SIDES:
        up, fore = f"arm.{side}", f"forearm.{side}"
        sh, elbow, wrist = Vector((s * SH_X, SH_Y - 0.05, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
        S.joint(up, "coat", sh, 0.29, 0.28, grow=1.05)
        S.limb(up, COAT, sh, elbow, (0.29, 0.28), (0.23, 0.22), swell=1.06, sides=8)
        S.joint(fore, "coat", elbow, 0.23, 0.22, grow=1.1)
        out = Vector((s * 0.6, 0, -0.8)).normalized()                                            # elbow cop: a pointed cap
        S.lathe(fore, ("gold", "gold_dk", "gold_dk"), elbow, elbow + out * 0.42, [(0.23, 0.0), (0.19, 0.58), (0.0, 1.0)], sides=6)
        S.limb(fore, "coat", elbow, elbow.lerp(wrist, 0.7), (0.23, 0.22), (0.21, 0.20), swell=1.1, sides=8)
        S.lathe(fore, ("iron_lt", "iron", "iron"), elbow.lerp(wrist, 0.3), elbow.lerp(wrist, 0.66),
                [(0.235, 0.0), (0.26, 0.15), (0.26, 0.85), (0.235, 1.0)], sides=8)
        ring(fore, FUR, elbow.lerp(wrist, 0.62), elbow.lerp(wrist, 0.94), 0.275, lip=0.04)
    S.joint("forearm.L", SKIN, BUTT.lerp(TIP, GRIP_L), 0.2, 0.2, grow=1.0, axis=AIM, squash=0.85, n=12)
    wrist = Vector(WRIST["R"])
    knuckles = wrist + Vector((0, -0.18, 0.14))
    S.hull("forearm.R", "skin", S.ball(wrist, 0.17, n=10) + S.ball(knuckles, (0.19, 0.15, 0.17), n=12)
           + S.ball(wrist + Vector((0.16, -0.08, 0.1)), 0.08, n=6))


def spear():
    """Thin crystal spear on the bone `spear`: turned gold shaft with a pommel and a collar, a wrapped grip, a barbed
    crystal blade of diamond section, flat as the original's."""
    def at(t):
        return BUTT.lerp(TIP, t)
    S.lathe("spear", "gold_dk", at(0.0), at(0.74), [(0.058, 0.0), (0.058, 0.9), (0.085, 0.92), (0.085, 1.0)], sides=6)
    S.lathe("spear", "wood", at(0.26), at(0.46), [(0.06, 0.0), (0.078, 0.08), (0.078, 0.92), (0.06, 1.0)], sides=6)
    S.lathe("spear", "gold", at(-0.02), at(0.06), [(0.0, -0.1), (0.1, 0.1), (0.1, 0.6), (0.07, 1.0)], sides=6)
    spike("spear", "crystal", at(-0.01), at(-0.11), 0.07, 0.07)
    S.loft("spear", ICE, [(at(0.725), 0.06, 0.045), (at(0.76), 0.185, 0.07), (at(0.83), 0.15, 0.065), (TIP, 0.0, 0.0)],
           sides=4, shape="point", axis=TIP - BUTT, side=X, front=Y)


def legs():
    """Thick thighs out of the coat, gold knee cops on the pivots, shins into a fur cuff, heavy boots with iron toes."""
    for s, side in S.SIDES:
        x = s * LEG_X
        S.limb(f"thigh.{side}", "coat", (x, HIP + 0.06, 0.02), (x, KNEE - 0.02, 0.02), 0.34, 0.26, sides=8)
        S.joint(f"shin.{side}", "coat_dk", (x, KNEE, 0.0), 0.26, 0.27, grow=1.02)
        S.lathe(f"shin.{side}", ("gold", "gold_dk", "gold_dk"), (x, KNEE + 0.03, 0.0), (x, KNEE + 0.03, 0.43),
                [(0.21, 0.0), (0.18, 0.62), (0.0, 1.0)], sides=6)                                  # knee cop: a pointed cap
        S.limb(f"shin.{side}", "coat_dk", (x, KNEE, 0), (x, 0.30, 0), 0.27, 0.23, swell=1.1, sides=8)
        ring(f"shin.{side}", FUR, (x, 0.29, -0.01), (x, 0.42, -0.01), 0.30, lip=0.04)
        S.loft(f"foot.{side}", "boot", [((x, 0.19, -0.26), 0.20, 0.13), ((x, 0.19, -0.18), 0.25, 0.17), ((x, 0.18, 0.16), 0.26, 0.16),
                                        ((x, 0.15, 0.30), 0.25, 0.12)], sides=8, axis=Z, side=X, front=Y)
        S.loft(f"foot.{side}", ("iron_lt", "iron", "iron"), [((x, 0.15, 0.24), 0.265, 0.135), ((x, 0.13, 0.42), 0.24, 0.10),
                                                             ((x, 0.10, 0.53), 0.15, 0.05)], sides=8, axis=Z, side=X, front=Y)
        S.loft(f"foot.{side}", "wood", [((x, 0.04, z), w, 0.04) for z, w in ((-0.29, 0.18), (-0.22, 0.26), (0.36, 0.27), (0.54, 0.16))],
               shape="rect", side=X, front=Y, axis=Z)


def make():
    head_crown()
    mask_tusks()
    torso()
    quiver()
    for s in (1, -1):
        pauldron(s)
    legs()
    arms()
    spear()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.35), (0, TOP, 0.35))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


BLADE = TIP - Vector(WRIST["L"])
SPEAR = [("spear", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (TIP - BUTT).normalized() * 0.6))]
H.build("n02I", "biped", PALETTE, make, joints(), extras=SPEAR, thrown="spear",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f};R:-", own_arm=True, faced=True,
        dropped=(0.25, -0.15, -0.95))
