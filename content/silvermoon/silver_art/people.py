"""Eight neighbours, the night guard and what hands can hold. One armature for all."""

import math
from dataclasses import dataclass

import numpy as np

from . import parts
from .geom import Mesh, rot_x, rot_y, rot_z
from .rig import mirrored

BONES = mirrored([
    ("root", None, (0, 0, 0), (0, 0, 0.2)),
    ("hips", "root", (0, 0, 0.86), (0, 0, 0.99)),
    ("spine", "hips", (0, 0, 0.99), (0, 0, 1.22)),
    ("chest", "spine", (0, 0, 1.22), (0, 0, 1.5)),
    ("head", "chest", (0.02, 0, 1.54), (0.02, 0, 2.0)),
    ("arm_R", "chest", (0, 0.31, 1.44), (-0.03, 0.39, 1.11)),
    ("fore_R", "arm_R", (-0.03, 0.39, 1.11), (0.06, 0.42, 0.82)),
    ("hand_R", "fore_R", (0.06, 0.42, 0.82), (0.09, 0.42, 0.71)),
    ("grip", "hand_R", (0.1, 0.43, 0.78), (0.1, 0.43, 1.05)),
    ("thigh_R", "hips", (0, 0.145, 0.88), (0.03, 0.155, 0.47)),
    ("shin_R", "thigh_R", (0.03, 0.155, 0.47), (-0.03, 0.16, 0.12)),
    ("foot_R", "shin_R", (-0.03, 0.16, 0.12), (0.2, 0.17, 0.05)),
    ("cloak_a", "chest", (-0.2, 0, 1.44), (-0.32, 0, 0.95)),
    ("cloak_b", "cloak_a", (-0.32, 0, 0.95), (-0.42, 0, 0.4)),
])


@dataclass(frozen=True)
class Look:
    cloak: str
    tunic: str
    legs: str = "leather_dark"
    skin: str = "skin_tan"
    hair: str = "oak_dark"
    head: str = "cropped"
    beard: str = "short"
    girth: float = 1.0
    armour: str = "jerkin"
    extras: tuple = ()
    accent: str = "soot"  # the small, saturated third colour: straps, bands, trim


WOOL_COLOUR = {"ochre": "wool_ochre", "rust": "wool_rust", "moss": "wool_moss", "indigo": "wool_indigo"}
WOOLS = ("ochre", "rust", "moss", "indigo") * 2  # mirrors src/sim/setup.zig

# All men, told apart by headgear, beard, build and what they wear to survive.
NEIGHBOURS = (
    # Each: main = the wool cloak, second = tunic and gear, accent = straps and trim.
    # 0 straw + steel + verdigris. Pauldron and axe on the hip.
    Look("ochre", "stone_cool", legs="soot", hair="hair_black", head="coif", beard="full", armour="mail", extras=("pauldron", "axe"), accent="verdigris"),
    # 1 oxblood + grey felt + brass. The widest hat and the widest man.
    Look("rust", "stone_cool", legs="ash", skin="skin_pale", hair="oak", head="brim", beard="full", girth=1.34, extras=("pouch", "knife"), accent="brass"),
    # 2 lichen + slate + blood. Hooded, slim, a quiver standing over the shoulder.
    Look("moss", "slate", legs="soot", skin="skin_pale", hair="hair_red", head="hood", beard="short", girth=0.8, extras=("quiver", "rope"), accent="blood"),
    # 3 indigo + stone + brass. Ear-flapped cap, a satchel at the hip.
    Look("indigo", "stone", legs="ash", hair="oak_dark", head="leather_cap", beard="moustache", girth=0.86, armour="gambeson", extras=("satchel", "knife"), accent="brass"),
    # 4 straw + slate + verdigris. Bald, broad, a bundle of wood on the back.
    Look("ochre", "slate", legs="soot", skin="skin_deep", hair="hair_black", head="shaved", beard="full", girth=1.2, extras=("faggot", "pouch"), accent="verdigris"),
    # 5 oxblood + cold grey + verdigris. Grey-bearded, a pick over the shoulder.
    Look("rust", "cloth_grey", legs="soot", skin="skin_deep", hair="iron_bright", head="cropped", beard="long", girth=1.0, armour="gambeson", extras=("rope", "carried_pick"), accent="verdigris"),
    # 6 lichen + stone + verdigris. Bandaged head, a bedroll across the shoulders.
    Look("moss", "stone", legs="ash", skin="skin_pale", hair="oak_dark", head="bandage", beard="long", girth=1.12, extras=("bedroll", "knife"), accent="verdigris"),
    # 7 indigo + grey + blood. Skullcap, mail, a round shield on the back.
    Look("indigo", "cloth_grey", legs="soot", hair="hair_black", head="skullcap", beard="short", girth=0.96, armour="mail", extras=("shield", "pouch"), accent="blood"),
)

GUARD = Look("ash", "soot", legs="soot", head="kettle", beard="full", girth=1.12, armour="mail", extras=("tabard", "pauldron"))
# The wandering peddler: a long hood, a grey beard and everything he owns on a frame behind him.
PEDDLER = Look("leather_dark", "cloth_grey", legs="soot", skin="skin_pale", hair="iron_bright", head="hood", beard="long", girth=0.94, armour="gambeson", extras=("pack_frame", "pouch", "rope"), accent="brass")
# The village's troops: one trade each, told apart by helmet and what they carry, all in drab with a band of blood-red.
SPEARMAN = Look("ash", "cloth_grey", legs="soot", head="kettle", beard="short", girth=1.1, armour="mail", extras=("tabard", "shield"), accent="blood")
ARCHER = Look("moss", "slate", legs="leather_dark", skin="skin_pale", hair="hair_red", head="hood", beard="short", girth=0.84, armour="gambeson", extras=("quiver", "rope"), accent="verdigris")
TORCHBEARER = Look("rust", "soot", legs="soot", skin="skin_deep", hair="hair_black", head="coif", beard="full", girth=1.06, armour="jerkin", extras=("pouch", "rope"), accent="ember")
CONJURER = Look("cloth_plum", "cloth_grey", legs="cloth_grey", skin="skin_pale", hair="iron_bright", head="skullcap", beard="long", girth=0.9, armour="gambeson", extras=("pouch", "bedroll"), accent="arcane")
# S2: the stranger at the crossroads, and a seat's spouse and child. Grey and brown, nothing bright.
WANDERER = Look("ash", "weathered", legs="cloth_grey", skin="skin_deep", hair="iron_bright", head="hood", beard="long", girth=0.9, armour="gambeson", extras=("rope", "satchel"), accent="brass")
SPOUSE = Look("moss", "cloth_grey", legs="ash", skin="skin_pale", hair="oak", head="hood", beard="none", girth=0.82, extras=("pouch",), accent="verdigris")
CHILD = Look("rust", "cloth_grey", legs="ash", skin="skin_pale", hair="oak_dark", head="cropped", beard="none", girth=0.8, armour="jerkin", accent="soot")
GENERIC = Look("ochre", "cloth_grey")
CAPTIVE = Look("ash", "weathered", legs="cloth_grey", skin="skin_pale", hair="oak", beard="short", girth=0.92, armour="bare_arms")


def body(look, kind="lit", seed="body"):
    """kind='holdout' makes the silhouette that hides held items."""
    m = Mesh(seed, grain=0.06)
    legs(m, look)
    torso(m, look)
    for side in "LR":
        arm(m, look, side)
    head(m, look)
    if kind == "holdout":
        m.kinds = ["holdout"] * len(m.kinds)
        return m
    ARMOUR[look.armour](m, look)
    dress(m, look)
    return m


def legs(m, look):
    for side, s in (("L", -1), ("R", 1)):
        thigh, shin, foot = f"thigh_{side}", f"shin_{side}", f"foot_{side}"
        pts = [(0, s * 0.13, 0.94), (0.03, s * 0.145, 0.72), (0.035, s * 0.155, 0.5), (0.02, s * 0.156, 0.43), (-0.02, s * 0.158, 0.31), (-0.03, s * 0.16, 0.13)]
        bones = [{thigh: 1}, {thigh: 1}, {thigh: 0.7, shin: 0.3}, {shin: 0.9, thigh: 0.1}, {shin: 1}, {shin: 1}]
        m.tube(pts, [0.135, 0.125, 0.082, 0.082, 0.092, 0.062], look.legs, sides=10, bones=bones)
        m.bone = shin
        m.ball((0.085, s * 0.155, 0.46), (0.055, 0.075, 0.08), look.legs, shade=1.1)
        for i in range(3):
            z = 0.21 + i * 0.075
            m.tube([(-0.024, s * 0.16, z), (-0.02, s * 0.158, z + 0.035)], 0.1, look.legs, sides=8, shade=0.8 + 0.07 * i)
        m.tube([(-0.03, s * 0.16, 0.2), (-0.03, s * 0.16, 0.07)], [0.1, 0.088], "ash", sides=8, shade=0.8)
        m.bone = foot
        m.box((0.06, s * 0.165, 0.075), (0.31, 0.16, 0.12), "ash", bevel=0.05, taper=0.8, shade=0.8)
        m.box((0.065, s * 0.165, 0.018), (0.33, 0.17, 0.036), "soot", bevel=0.01)
        m.box((0.04, s * 0.165, 0.12), (0.07, 0.18, 0.03), "iron", bevel=0.008)
    m.bone = "root"


def torso(m, look):
    g = look.girth
    pts = [(0, 0, 0.82), (0.02, 0, 0.98), (0.03, 0, 1.16), (0.025, 0, 1.36), (0.0, 0, 1.48), (0, 0, 1.58)]
    radii = [0.16 * g, 0.16 * g, 0.165 * g, 0.205, 0.175, 0.07]
    bones = [{"hips": 1}, {"hips": 0.5, "spine": 0.5}, {"spine": 0.6, "chest": 0.4}, {"chest": 1}, {"chest": 1}, {"chest": 1}]
    m.tube(pts, radii, look.tunic, sides=14, bones=bones, squash=1.45)
    for side, s in (("L", -1), ("R", 1)):
        # Short split tails: a tunic, never the hem of a dress.
        for x, shade in ((0.14 * g, 0.85), (-0.14 * g, 0.7)):
            top = {"hips": 1}
            low = {"hips": 0.45, f"thigh_{side}": 0.55}
            drop = m.rng.uniform(0.7, 0.77)
            quad = [(x, s * 0.03, 0.95), (x * 0.85, s * 0.235 * g, 0.95), (x, s * 0.25 * g, drop + 0.05), (x * 1.25, s * 0.07, drop)]
            m.poly(quad, look.tunic, shade, weights=[top, top, low, low])
    m.bone = "hips"
    m.tube([(0.02, 0, 0.93), (0.02, 0, 1.0)], 0.172 * g, "soot", sides=14, squash=1.45)
    m.box((0.02 + 0.175 * g, 0, 0.965), (0.035, 0.1, 0.085), "brass", bevel=0.012, shade=0.75)
    m.box((0.02 + 0.195 * g, 0, 0.965), (0.02, 0.045, 0.04), "soot", bevel=0.004)
    m.bone = "root"


def arm(m, look, side):
    s = 1 if side == "R" else -1
    upper, fore, hand = f"arm_{side}", f"fore_{side}", f"hand_{side}"
    sleeve = look.skin if look.armour == "bare_arms" else look.tunic
    pts = [(0, s * 0.25, 1.47), (-0.01, s * 0.33, 1.36), (-0.03, s * 0.375, 1.15), (-0.01, s * 0.39, 1.06), (0.01, s * 0.405, 0.98), (0.05, s * 0.42, 0.84)]
    bones = [{upper: 1}, {upper: 1}, {upper: 0.7, fore: 0.3}, {fore: 1}, {fore: 1}, {fore: 1}]
    m.tube(pts, [0.115, 0.108, 0.072, 0.078, 0.076, 0.05], sleeve, sides=10, shade=0.88, bones=bones)
    m.bone = fore
    m.tube([(0.0, s * 0.4, 1.02), (0.045, s * 0.418, 0.86)], [0.086, 0.062], "ash", sides=8, shade=0.9)
    for k in (0.25, 0.75):
        at = np.array([0.0, s * 0.4, 1.02]) * (1 - k) + np.array([0.045, s * 0.418, 0.86]) * k
        m.tube([at, at + (0.006, 0, -0.025)], 0.087 - 0.02 * k, "soot", sides=8)
    m.bone = hand
    m.box((0.075, s * 0.425, 0.775), (0.11, 0.085, 0.125), look.skin, rot_y(0.2), bevel=0.03, shade=0.9)
    m.box((0.13, s * 0.395, 0.79), (0.05, 0.04, 0.07), look.skin, bevel=0.012, shade=0.82)
    m.bone = "root"


def head(m, look):
    m.bone = "head"
    skin = look.skin
    m.tube([(0.0, 0, 1.52), (0.035, 0, 1.68)], [0.095, 0.082], skin, sides=10, shade=0.8)
    m.ball((0.035, 0, 1.775), (0.15, 0.128, 0.158), skin, detail=2)
    # A square jaw and a heavy brow read as a man from above.
    m.box((0.09, 0, 1.685), (0.17, 0.2, 0.115), skin, bevel=0.035, shade=0.9)
    m.box((0.163, 0, 1.805), (0.055, 0.19, 0.035), skin, bevel=0.012, shade=0.78)
    m.tube([(0.165, 0, 1.8), (0.225, 0, 1.745)], [0.018, 0.034], skin, sides=5, shade=0.95)
    for s in (-1, 1):
        m.box((0.172, s * 0.056, 1.783), (0.02, 0.045, 0.022), "soot", bevel=0.005)
        m.box((0.18, s * 0.058, 1.815), (0.03, 0.07, 0.022), look.hair, rot_x(s * 0.2), bevel=0.006)
        m.ball((0.03, s * 0.132, 1.76), (0.035, 0.022, 0.048), skin, shade=0.8)
    BEARDS[look.beard](m, look)
    HEADS[look.head](m, look)
    m.bone = "root"


def moustache(m, look):
    for s in (-1, 1):
        m.tube([(0.195, 0, 1.718), (0.185, s * 0.06, 1.71), (0.15, s * 0.1, 1.665)], [0.03, 0.027, 0.006], look.hair, sides=5)


def beard_short(m, look):
    m.box((0.1, 0, 1.662), (0.17, 0.208, 0.085), look.hair, bevel=0.035)
    moustache(m, look)


def beard_full(m, look):
    beard_short(m, look)
    m.ball((0.12, 0, 1.63), (0.11, 0.12, 0.105), look.hair, detail=2, rough=0.14)
    for s in (-1, 1):
        m.tube([(0.07, s * 0.115, 1.78), (0.11, s * 0.105, 1.66)], [0.03, 0.045], look.hair, sides=5)


def beard_long(m, look):
    beard_full(m, look)
    for y in (-0.06, 0, 0.06):
        low = 1.4 + m.rng.uniform(-0.03, 0.05)
        m.tube([(0.15, y, 1.64), (0.22, y * 1.1, 1.53), (0.21, y * 0.6, low)], [0.06, 0.045, 0.006], look.hair, sides=5, shade=0.9)


def beard_none(m, look):
    """A clean jaw: the spouse and the child."""


BEARDS = {"short": beard_short, "full": beard_full, "long": beard_long, "moustache": moustache, "none": beard_none}


def hair_cap(m, colour, grow=1.0):
    m.ball((-0.005, 0, 1.828), (0.148 * grow, 0.137 * grow, 0.13 * grow), colour, detail=2, rough=0.05)


def cropped(m, look):
    hair_cap(m, look.hair)
    for _ in range(14):
        a, b = m.rng.uniform(1.2, math.tau - 1.2), m.rng.uniform(0.2, 1.1)
        out = np.array([math.cos(a) * math.cos(b) * 0.15, math.sin(a) * math.cos(b) * 0.14, math.sin(b) * 0.14])
        at = np.array([0, 0, 1.82]) + out
        m.tube([at, at + out * 0.35 + (-0.02, 0, -0.03)], [0.03, 0.004], look.hair, sides=4)


def shaved(m, look):
    m.box((0.02, 0.06, 1.925), (0.17, 0.018, 0.018), "russet", rot_z(0.3), bevel=0.004, shade=0.7)


def bandage(m, look):
    hair_cap(m, look.hair)
    m.tube([(0.03, 0, 1.83), (0.025, 0, 1.89)], [0.158, 0.145], "linen", sides=12, shade=0.75)
    m.box((0.14, -0.07, 1.865), (0.035, 0.06, 0.04), "blood", bevel=0.01)
    m.tube([(-0.12, 0.03, 1.85), (-0.22, 0.07, 1.7)], [0.035, 0.005], "linen", sides=4, shade=0.6)


def coif(m, look):
    m.ball((-0.03, 0, 1.8), (0.16, 0.165, 0.19), "iron", detail=2, rough=0.05)
    m.tube([(-0.02, 0, 1.68), (-0.01, 0, 1.55)], [0.15, 0.165], "iron", sides=12, shade=0.8, squash=1.2)
    m.tube([(0.02, 0, 1.91), (0.0, 0, 1.97)], [0.135, 0.06], look.accent, sides=10)


def brim(m, look):
    hair_cap(m, look.hair, 0.95)
    for i in range(14):
        a, b = math.tau * i / 14, math.tau * (i + 1) / 14
        sag = lambda t: 1.865 - 0.035 * abs(math.sin(t)) - 0.02 * max(math.cos(t), 0)
        ring = [(math.cos(a) * 0.15, math.sin(a) * 0.15, 1.895), (math.cos(b) * 0.15, math.sin(b) * 0.15, 1.895),
                (math.cos(b) * 0.3, math.sin(b) * 0.29, sag(b)), (math.cos(a) * 0.3, math.sin(a) * 0.29, sag(a))]
        m.poly(ring, look.tunic, 1.0 + 0.1 * (i % 2))
    m.tube([(0, 0, 1.88), (-0.02, 0.01, 2.02), (-0.05, 0.02, 2.06)], [0.158, 0.125, 0.05], look.tunic, sides=12, shade=1.05)
    m.tube([(0, 0, 1.895), (-0.004, 0, 1.935)], 0.16, look.accent, sides=12)


def hood(m, look):
    cloth_of = WOOL_COLOUR.get(look.cloak, look.cloak)
    m.ball((-0.045, 0, 1.81), (0.17, 0.175, 0.185), cloth_of, detail=2, shade=0.95, rough=0.04)
    m.tube([(-0.09, 0, 1.92), (-0.25, 0, 1.9), (-0.33, 0, 1.74)], [0.12, 0.06, 0.006], cloth_of, sides=6, shade=0.7)
    arch = [(0.1 + 0.02 * math.sin(a), math.cos(a) * 0.15, 1.78 + math.sin(a) * 0.17) for a in np.linspace(-0.3, math.pi + 0.3, 9)]
    m.tube(arch, 0.032, cloth_of, sides=5, shade=0.72)


def leather_cap(m, look):
    hair_cap(m, look.hair, 0.96)
    m.ball((-0.01, 0, 1.875), (0.162, 0.152, 0.12), look.tunic, detail=2, shade=1.1)
    for s in (-1, 1):
        m.box((0.01, s * 0.145, 1.79), (0.13, 0.03, 0.16), look.tunic, rot_x(s * 0.2), bevel=0.012, shade=0.85)
    m.box((0.02, 0, 1.985), (0.22, 0.035, 0.025), look.accent, bevel=0.006)


def skullcap(m, look):
    hair_cap(m, look.hair)
    m.ball((0.0, 0, 1.885), (0.163, 0.155, 0.125), "iron", detail=2)
    m.tube([(0.01, 0, 1.855), (0.01, 0, 1.89)], 0.164, "iron", sides=12, shade=0.6)
    m.box((0.172, 0, 1.8), (0.025, 0.035, 0.12), "iron", bevel=0.006, shade=0.8)


def kettle(m, look):
    m.ball((0.02, 0, 1.885), (0.168, 0.16, 0.14), "iron", detail=2)
    m.tube([(0.02, 0, 1.855), (0.02, 0, 1.89)], [0.27, 0.19], "iron", sides=14, shade=0.7)


HEADS = {
    "cropped": cropped, "shaved": shaved, "bandage": bandage, "coif": coif, "brim": brim,
    "hood": hood, "leather_cap": leather_cap, "skullcap": skullcap, "kettle": kettle,
}


def jerkin(m, look):
    g = look.girth
    m.bone = "chest"
    for s in (-1, 1):
        panel = [(0.205, s * 0.03, 1.46), (0.15, s * 0.22, 1.44), (0.17 * g, s * 0.22 * g, 1.04), (0.215 * g, s * 0.035, 1.02)]
        m.poly(panel, look.tunic, 0.72, weights=[{"chest": 1}, {"chest": 1}, {"spine": 1}, {"spine": 1}])
    for i in range(4):
        z = 1.1 + 0.095 * i
        m.beam((0.228, -0.04, z), (0.232, 0.04, z + 0.03), 0.018, "soot")


def gambeson(m, look):
    g = look.girth
    m.bone = "chest"
    for i in range(-3, 4):
        a = i * 0.38
        c, s = math.cos(a), math.sin(a) * 1.4
        pts = [(0.215 * c, 0.215 * s, 1.43), (0.03 + 0.18 * g * c, 0.18 * g * s, 1.2), (0.02 + 0.17 * g * c, 0.17 * g * s, 1.02)]
        m.tube(pts, 0.024, "linen", sides=4, shade=0.5, bones=[{"chest": 1}, {"spine": 1}, {"hips": 0.5, "spine": 0.5}])


def mail(m, look):
    g = look.girth
    for i in range(7):
        z = 1.02 + 0.062 * i
        r = (0.17 * g) * (1 - i / 6) + 0.208 * i / 6
        bone = "spine" if i < 3 else "chest"
        m.bone = bone
        m.tube([(0.025, 0, z), (0.025, 0, z + 0.05)], [r + 0.012, r + 0.003], "iron", sides=14, squash=1.43, shade=0.65 + 0.2 * (i % 2))
    m.beam((0.235, -0.2, 1.44), (0.2, 0.18, 1.02), 0.06, look.accent)


def bare_arms(m, look):
    jerkin(m, look)
    m.bone = "chest"
    m.beam((0.225, 0.17, 1.46), (0.21, -0.15, 1.04), 0.07, look.accent)


ARMOUR = {"jerkin": jerkin, "gambeson": gambeson, "mail": mail, "bare_arms": bare_arms}


def tatter(m, torn, i):
    """How far one point of a torn hem rides up."""
    if not torn:
        return 0.0
    return m.rng.uniform(0, torn) * (1 if i % 2 else 0.3)


def cloth(m, rings, start, end, steps, colour, weigh, shade=1.0, folds=0.0, torn=0.0):
    """rings: (z, depth, width, shift back). `weigh` gives each vertex its bones."""
    verts, weights = [], []
    last = len(rings) - 1
    for r, (z, depth, width, back) in enumerate(rings):
        for i in range(steps + 1):
            a = start + (end - start) * i / steps
            k = 1 + folds * (r / last) * (1 if i % 2 else -1)
            hang = tatter(m, torn, i) if r == last else 0.0
            verts.append((math.cos(a) * depth * k - back, math.sin(a) * width * k, z + hang))
            weights.append(weigh(r, a))
    wide = steps + 1
    for r in range(last):
        for i in range(steps):
            ids = (r * wide + i, r * wide + i + 1, (r + 1) * wide + i + 1, (r + 1) * wide + i)
            pleat = (0.86 + 0.14 * (i % 2)) * (1 - 0.18 * r / last)
            m.add([verts[j] for j in ids], [(0, 1, 2, 3)], colour, shade * pleat, weights=[weights[j] for j in ids])


def cloak_weight(ring, _angle):
    table = ({"chest": 1}, {"chest": 0.5, "cloak_a": 0.5}, {"cloak_a": 1}, {"cloak_a": 0.5, "cloak_b": 0.5}, {"cloak_b": 1})
    return table[ring]


def dress(m, look):
    """The cloak is evidence: short enough to free the legs, coloured enough to name its wool."""
    colour = WOOL_COLOUR.get(look.cloak, look.cloak)
    g = look.girth
    rings = [(1.52, 0.17, 0.24, 0.03), (1.36, 0.21, 0.29, 0.06), (1.16, 0.22 * g, 0.3 * g, 0.1),
             (0.94, 0.24 * g, 0.32 * g, 0.15), (0.7, 0.26 * g, 0.34 * g, 0.2)]
    cloth(m, rings, 1.95, math.tau - 1.95, 16, colour, cloak_weight, folds=0.06, torn=0.2)
    collar = [(1.62, 0.12, 0.14, 0.01), (1.54, 0.21, 0.3, 0.01), (1.4, 0.255, 0.4, 0.03)]
    cloth(m, collar, 0.3, math.tau - 0.3, 18, colour, lambda r, a: {"chest": 1}, shade=1.12, folds=0.05, torn=0.05)
    front_fall(m, colour, g)
    m.bone = "chest"
    m.ball((0.19, 0.14, 1.485), 0.035, "iron_bright", detail=0)
    for extra in look.extras:
        EXTRAS[extra](m, look)
    m.bone = "root"


def front_fall(m, colour, girth):
    """The cloak comes over both shoulders and down the front, so its wool is read from any side."""
    chest, waist = {"chest": 1}, {"hips": 0.5, "spine": 0.5}
    out = max(0.262, 0.2 * girth + 0.03)
    for s in (-1, 1):
        low = 0.98 + m.rng.uniform(-0.04, 0.06)
        band = [(0.235, s * 0.1, 1.53), (0.16, s * 0.3, 1.5), (out - 0.03, s * 0.25, low + 0.1), (out, s * 0.13, low)]
        m.poly(band, colour, 1.08, weights=[chest, chest, waist, waist])


def pauldron(m, look):
    m.bone = "arm_L"
    for i in range(3):
        m.ball((0, -0.3 - 0.035 * i, 1.48 - 0.07 * i), (0.14 - 0.015 * i, 0.1, 0.075), "iron", detail=1, shade=0.95 - 0.15 * i)


def axe(m, look):
    m.bone = "hips"
    m.beam((0.06, -0.31, 1.02), (-0.12, -0.34, 0.6), 0.04, "oak_dark")
    m.poly([(0.06, -0.33, 1.0), (0.2, -0.335, 1.04), (0.22, -0.335, 0.87), (0.04, -0.33, 0.93)], "iron_bright")


def knife(m, look):
    m.bone = "hips"
    m.beam((0.12, -0.25, 0.97), (-0.02, -0.3, 0.7), 0.06, look.accent)
    m.beam((0.12, -0.25, 0.97), (0.17, -0.235, 1.07), 0.04, "bone")


def quiver(m, look):
    m.bone = "chest"
    m.tube([(-0.33, 0.1, 1.05), (-0.3, -0.2, 1.6)], [0.07, 0.085], look.tunic, sides=7, shade=0.8)
    for i in range(4):
        at = np.array([-0.3 + 0.02 * (i % 2), -0.2 + 0.03 * i, 1.6])
        m.tube([at, at + (0, -0.06, 0.14)], [0.025, 0.004], "bone", sides=4, shade=0.75)


def satchel(m, look):
    m.bone = "hips"
    m.box((0.0, -0.34, 0.86), (0.3, 0.14, 0.26), look.tunic, bevel=0.05, shade=0.9)
    m.box((0.0, -0.42, 0.92), (0.26, 0.025, 0.12), look.accent, bevel=0.008)
    m.beam((0.06, -0.28, 0.99), (0.22, 0.12, 1.43), 0.05, look.accent)


def pouch(m, look):
    m.bone = "hips"
    m.ball((0.17, 0.2, 0.88), (0.08, 0.08, 0.1), look.tunic, rough=0.08, shade=0.9)


def rope(m, look):
    m.bone = "hips"
    for i in range(8):
        a, b = math.tau * i / 8, math.tau * (i + 1) / 8
        p = (0.03 + math.cos(a) * 0.11, -0.31, 0.86 + math.sin(a) * 0.11)
        q = (0.03 + math.cos(b) * 0.11, -0.31, 0.86 + math.sin(b) * 0.11)
        m.beam(p, q, 0.05, "linen", shade=0.7)


def bedroll(m, look):
    m.bone = "chest"
    m.tube([(-0.37, -0.28, 1.4), (-0.37, 0.28, 1.4)], 0.11, look.tunic, sides=9, shade=1.1)
    for y in (-0.17, 0.17):
        m.tube([(-0.37, y - 0.025, 1.4), (-0.37, y + 0.025, 1.4)], 0.118, look.accent, sides=9)


def faggot(m, look):
    """A bundle of cut wood standing on the back: a load seen from any side."""
    m.bone = "chest"
    for i, (y, lean) in enumerate(((-0.12, -0.05), (0.0, 0.0), (0.12, 0.05), (-0.04, 0.02))):
        top = (-0.4 + 0.02 * i, y * 1.3 + lean, 1.78 + 0.04 * (i % 2))
        m.tube([(-0.3, y, 0.95), top], [0.05, 0.045], "stone", sides=5, shade=1.1 + 0.06 * i)
    for z in (1.1, 1.5):
        m.tube([(-0.35, -0.2, z), (-0.35, 0.2, z)], 0.075, look.accent, sides=6)


def pack_frame(m, look):
    """A wooden frame standing over the shoulders, loaded: a roll, a sack, a pot and a coil of cord."""
    m.bone = "chest"
    for y in (-0.2, 0.2):
        m.beam((-0.33, y, 0.92), (-0.42, y * 0.9, 2.0), 0.04, "oak_dark")
    for z, x in ((1.1, -0.36), (1.55, -0.39), (1.98, -0.42)):
        m.beam((x, -0.24, z), (x, 0.24, z), 0.04, "oak")
    m.ball((-0.5, 0.0, 1.3), (0.2, 0.3, 0.26), "wool_rust", rough=0.08, shade=0.8)
    m.ball((-0.5, 0.0, 0.98), (0.2, 0.26, 0.2), "leather", rough=0.07, shade=0.85)
    m.tube([(-0.46, -0.3, 1.78), (-0.46, 0.3, 1.78)], 0.1, "linen", sides=8, shade=0.8)
    m.tube([(-0.62, 0.12, 1.25), (-0.62, 0.12, 1.5)], [0.07, 0.09], "iron", sides=7)
    m.ball((-0.5, -0.1, 1.98), (0.14, 0.16, 0.1), "weathered", rough=0.08)


def carried_pick(m, look):
    """A pick shouldered: head up past the ear, haft down the back."""
    m.bone = "chest"
    m.beam((-0.3, 0.2, 0.95), (-0.28, -0.2, 1.7), 0.04, "oak_dark")
    m.tube([(-0.28, -0.46, 1.62), (-0.28, -0.26, 1.76), (-0.28, -0.1, 1.76), (-0.28, 0.08, 1.64)], [0.01, 0.045, 0.045, 0.01], "iron_bright", sides=5)


def shield(m, look):
    """A round shield slung on the back: a disc that reads from every side."""
    m.bone = "chest"
    m.tube([(-0.4, 0, 1.3), (-0.47, 0, 1.3)], [0.3, 0.01], look.tunic, sides=14, shade=1.15)
    m.tube([(-0.44, 0, 1.3), (-0.5, 0, 1.3)], [0.1, 0.01], look.accent, sides=10)


def tabard(m, look):
    front = [(1.4, 0.25, 0.22, 0), (1.04, 0.26, 0.25, 0), (0.68, 0.28, 0.27, 0)]
    cloth(m, front, -0.6, 0.6, 5, "blood", lambda r, a: {"chest": 1} if r < 1 else {"hips": 1}, shade=0.9, torn=0.1)


EXTRAS = {
    "pauldron": pauldron, "axe": axe, "knife": knife, "quiver": quiver, "satchel": satchel,
    "pouch": pouch, "rope": rope, "bedroll": bedroll, "tabard": tabard,
    "faggot": faggot, "carried_pick": carried_pick, "shield": shield, "pack_frame": pack_frame,
}


def held(item, frame=0):
    m = Mesh(f"held {item}", grain=0.01)
    m.bone = "grip"
    HELD[item](m, frame)
    return m


GRIP = np.array([0.1, 0.43, 0.78])


def held_torch(m, frame):
    m.tube([GRIP - (0, 0, 0.22), GRIP + (0, 0, 0.5)], [0.04, 0.065], "oak", sides=6)
    m.tube([GRIP + (0, 0, 0.4), GRIP + (0, 0, 0.58)], [0.07, 0.1], "soot", sides=7)
    x, y, z = GRIP + (0, 0, 0.55)
    parts.flames(m, x, y, z, 0.68, count=4, phase=frame / 4)


def held_spear(m, frame, metal="iron_bright"):
    m.tube([GRIP - (0, 0, 0.58), GRIP + (0, 0, 0.9)], 0.05, "oak_pale", sides=6)
    neck, top = GRIP + (0, 0, 0.88), GRIP + (0, 0, 1.28)
    m.tube([neck, neck + (0, 0, 0.12), top], [0.06, 0.14, 0.005], metal, sides=4)
    m.tube([neck - (0, 0, 0.08), neck + (0, 0, 0.02)], 0.075, "leather_dark", sides=6)


def held_silver(m, frame):
    held_spear(m, frame, "silver")
    neck = GRIP + (0, 0, 0.84)
    m.tube([neck + (0, 0, 0.02), neck + (0, 0, 0.17), neck + (0, 0, 0.47)], [0.07, 0.17, 0.004], "silver", sides=4, kind="glow")
    for s in (-1, 1):
        ribbon = [neck, neck + (-0.06, s * 0.16, -0.12), neck + (-0.12, s * 0.2, -0.42)]
        m.tube(ribbon, [0.07, 0.07, 0.02], "wool_indigo", sides=4)


def halberd(m, frame=0):
    m.tube([GRIP - (0, 0, 0.6), GRIP + (0, 0, 1.0)], 0.05, "oak_dark", sides=6)
    top = GRIP + (0, 0, 0.88)
    m.poly([top, top + (0.3, 0, 0.14), top + (0.33, 0, -0.2), top + (0, 0, -0.1)], "iron_bright")
    m.tube([top + (0, 0, 0.1), top + (0, 0, 0.4)], [0.07, 0.005], "iron_bright", sides=4)


def held_axe(m, frame=0):
    m.tube([GRIP - (0, 0, 0.3), GRIP + (0, 0, 0.5)], [0.04, 0.035], "oak", sides=6)
    top = GRIP + (0, 0, 0.42)
    m.poly([top + (0, 0, 0.08), top + (0.24, 0, 0.14), top + (0.27, 0, -0.1), top + (0, 0, -0.04)], "iron_bright")
    m.box(top + (-0.03, 0, 0.02), (0.07, 0.06, 0.13), "iron", bevel=0.01)


def held_pick(m, frame=0):
    m.tube([GRIP - (0, 0, 0.3), GRIP + (0, 0, 0.55)], [0.04, 0.036], "oak_dark", sides=6)
    top = GRIP + (0, 0, 0.52)
    m.tube([top + (0.34, 0, -0.08), top + (0.12, 0, 0.02), top + (-0.12, 0, 0.02), top + (-0.3, 0, -0.1)], [0.012, 0.04, 0.04, 0.012], "iron", sides=5)


def held_shovel(m, frame=0):
    m.tube([GRIP - (0, 0, 0.75), GRIP + (0, 0, 0.42)], 0.035, "oak_pale", sides=6)
    m.tube([GRIP + (-0.08, 0, 0.42), GRIP + (0.08, 0, 0.42)], 0.03, "oak_pale", sides=5)
    blade = GRIP - (0, 0, 0.92)
    m.box(blade, (0.26, 0.03, 0.32), "iron", bevel=0.02)


def held_rod(m, frame=0):
    tip = GRIP + (0, 0, 1.2)
    m.tube([GRIP - (0, 0, 0.3), GRIP + (0, 0, 0.6), tip], [0.03, 0.02, 0.006], "oak_pale", sides=5)
    sway = 0.04 * math.sin(math.tau * frame / 6)
    m.tube([tip, tip + (0.05 + sway, 0, -0.45), tip + (0.08 + sway, 0, -0.95)], 0.008, "linen", sides=3)


def held_bow(m, frame=0):
    """A short bow, the string drawn a little when the frame is late in the swing."""
    top, low = GRIP + (0.04, 0, 0.55), GRIP + (0.04, 0, -0.35)
    m.tube([low, GRIP + (0.14, 0, 0.1), top], [0.02, 0.035, 0.02], "oak_dark", sides=5)
    draw = 0.0 if frame < 2 else 0.1
    m.tube([top, GRIP + (0.04 - draw, 0, 0.1), low], 0.006, "linen", sides=3)


def held_staff(m, frame=0):
    """A tall staff topped by a small cold light."""
    m.tube([GRIP - (0, 0, 0.55), GRIP + (0, 0, 1.05)], [0.045, 0.035], "oak_dark", sides=6)
    top = GRIP + (0, 0, 1.12)
    m.ball(top, 0.085, "arcane", detail=1, kind="glow")
    for s in (-1, 1):
        m.beam(top - (0, 0, 0.12), top + (0.0, s * 0.1, 0.05), 0.02, "iron")


def held_pike(m, frame=0):
    held_spear(m, frame)


HELD = {
    "bow": held_bow, "staff": held_staff,
    "torch": held_torch, "spear": held_spear, "silver": held_silver, "halberd": halberd,
    "axe": held_axe, "pick": held_pick, "shovel": held_shovel, "rod": held_rod,
}


def spectre():
    """The echo of a dead neighbour: no face, no colour, no trait to read."""
    m = Mesh("ghost", grain=0.03)
    rings = [(1.68, 0.15, 0.17, 0), (1.42, 0.25, 0.34, 0), (1.05, 0.24, 0.3, 0.03), (0.62, 0.3, 0.34, 0.06), (0.12, 0.36, 0.4, 0.12)]
    cloth(m, rings, 0, math.tau, 12, "moon", cloak_weight, folds=0.2, shade=1.05)
    for side, s in (("L", -1), ("R", 1)):
        bones = [{f"arm_{side}": 1}, {f"fore_{side}": 1}]
        m.tube([(0, s * 0.28, 1.44), (0.1, s * 0.46, 0.8)], [0.12, 0.05], "moon", shade=0.9, bones=bones)
    m.bone = "head"
    m.ball((-0.03, 0, 1.8), (0.24, 0.24, 0.27), "moon", detail=2)
    m.ball((0.12, 0, 1.78), (0.13, 0.16, 0.18), "slate", detail=2)
    for s in (-1, 1):
        m.ball((0.245, s * 0.075, 1.82), 0.05, "bone", detail=0, kind="glow")
    return m
