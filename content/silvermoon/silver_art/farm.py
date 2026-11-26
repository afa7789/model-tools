"""J3: the garden bed, what grows in it, and the seeds and crops as items. r2-farming: the mod's eight crops, by seed
price; each bed is one crop's plants, and what it drops is the item. Muted, in the dark-fantasy palette: wheat straw,
corn husk, the bush's leather-green, coffee's red cherries, elderflower's bone umbels, a blue-grey tulip, winter's kiss
a frosted moon-white, the blood rose an oxblood. Origin is the bed's centre (2x2)."""

import math

from . import nature
from .geom import Mesh, rot_z

CROPS = ("wheat", "corn", "bush", "coffee", "elderflower", "tulip", "winters_kiss", "blood_rose")
STAGES = ("planted", "sprout", "half", "ripe", "spoiled")
# How grown each stage is; spoiled is a ripe plant gone bad.
GROWN = {"planted": 0.0, "sprout": 0.35, "half": 0.65, "ripe": 1.0, "spoiled": 1.0}
# Three rows of three, so a bed reads as a bed even when young.
_JITTER = Mesh("canteiro plants").rng
# Where each plant stands is the same at every stage, so a bed grows in place.
PLANTS = tuple((x + _JITTER.uniform(-0.06, 0.06), y + _JITTER.uniform(-0.06, 0.06)) for y in (-0.55, 0.0, 0.55) for x in (-0.55, 0.0, 0.55))


def bed():
    """A frame of rough planks on corner posts, the earth heaped and furrowed inside."""
    m = Mesh("canteiro")
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.box((sx * 0.93, sy * 0.93, 0.2), (0.16, 0.16, 0.4), "oak_dark", bevel=0.03)
    for z, shade in ((0.1, 0.9), (0.27, 1.0)):
        for s in (-1, 1):
            m.box((0, s * 0.93, z), (1.86, 0.09, 0.15), "weathered", bevel=0.02, shade=shade)
            m.box((s * 0.93, 0, z), (0.09, 1.86, 0.15), "weathered", bevel=0.02, shade=shade)
    m.box((0, 0, 0.14), (1.78, 1.78, 0.22), "mud", bevel=0.06)
    for y in (-0.55, 0.0, 0.55):
        m.box((0, y, 0.27), (1.6, 0.2, 0.06), "dirt", bevel=0.03, shade=0.85)
    return m


def sown(crop, stage):
    """The bed with a crop in it at one of its five looks."""
    m = bed()
    for x, y in PLANTS:
        PLANT[crop](m, x, y, stage)
    m.ground_shade(0.5, 0.75)
    return m


def leaf_tuft(m, x, y, z, reach, stage, count=7):
    colour = "grass_dry" if stage == "spoiled" else "leaf"
    # Lifted a little: a dark leaf on dark earth would hide the first green.
    m.leaves((x, y, z), (reach, reach, reach * 0.9), colour, count, 0.07 + 0.06 * min(reach / 0.3, 1), shade=1.0 if stage == "spoiled" else 1.35)


def seedling(m, x, y):
    """Just planted: a pale seed in the furrow and a thread of green."""
    m.ball((x, y, 0.31), 0.055, "bone", detail=0)
    m.tube([(x + 0.05, y, 0.3), (x + 0.07, y, 0.44)], [0.018, 0.008], "grass", sides=3, shade=1.4)


def stalks(m, x, y, s, bad, tall, colour, count=5):
    """Thin stems in a tuft, each tipped with its head: the grain crops."""
    for k in range(count):
        a = k * math.tau / count + 0.5
        foot = (x + math.cos(a) * 0.05, y + math.sin(a) * 0.05, 0.3)
        tip = (x + math.cos(a) * 0.12 * s, y + math.sin(a) * 0.12 * s, 0.32 + tall * s)
        m.tube([foot, tip], [0.016, 0.008], "grass_dry" if bad or s >= 1 else "grass", sides=3, shade=1.2)
        if s >= 0.65:
            m.ball(tip, (0.035, 0.035, 0.07), "mud" if bad else colour, detail=0)


def wheat(m, x, y, stage):
    s = GROWN[stage]
    if s == 0:
        return seedling(m, x, y)
    stalks(m, x, y, s, stage == "spoiled", 0.42, "wheat", 7)


def corn(m, x, y, stage):
    s = GROWN[stage]
    if s == 0:
        return seedling(m, x, y)
    bad = stage == "spoiled"
    m.tube([(x, y, 0.3), (x, y, 0.3 + 0.62 * s)], [0.03, 0.018], "grass_dry" if bad else "grass", sides=4)
    leaf_tuft(m, x, y, 0.4 + 0.25 * s, 0.1 + 0.08 * s, stage, 6)
    if s >= 0.65:
        m.ball((x + 0.05, y, 0.5 + 0.2 * s), (0.04, 0.04, 0.1), "mud" if bad else "wool_ochre", detail=0)


def shrub(m, x, y, stage, fruit, size=0.2):
    """A low round bush; ripe, it carries its fruit or blossom."""
    s = GROWN[stage]
    if s == 0:
        return seedling(m, x, y)
    leaf_tuft(m, x, y, 0.34 + size * s, size * (0.6 + 0.6 * s), stage, 9)
    if s < 0.65 or fruit is None:
        return
    bad = stage == "spoiled"
    for k in range(3):
        a = k * math.tau / 3 + 0.9
        m.ball((x + math.cos(a) * size * 0.7, y + math.sin(a) * size * 0.7, 0.36 + size * s), 0.035, "soot" if bad else fruit, detail=0)


def bush(m, x, y, stage):
    shrub(m, x, y, stage, None, 0.22)


def coffee(m, x, y, stage):
    shrub(m, x, y, stage, "berry", 0.2)


def elderflower(m, x, y, stage):
    shrub(m, x, y, stage, "bone", 0.18)


def bloom(m, x, y, stage, petal, cup):
    """One stem and its flower: a closed bud while young, open once grown."""
    s = GROWN[stage]
    if s == 0:
        return seedling(m, x, y)
    bad = stage == "spoiled"
    top = 0.32 + 0.38 * s
    m.tube([(x, y, 0.3), (x, y, top)], [0.016, 0.01], "grass_dry" if bad else "grass", sides=3)
    leaf_tuft(m, x, y, 0.36, 0.08 + 0.05 * s, stage, 4)
    if s >= 0.65:
        r = 0.05 + 0.05 * s
        m.ball((x, y, top + r * 0.6), (r, r, r * cup), "soot" if bad else petal, detail=1)


def tulip(m, x, y, stage):
    bloom(m, x, y, stage, "wool_indigo", 1.3)


def winters_kiss(m, x, y, stage):
    bloom(m, x, y, stage, "moon", 0.7)


def blood_rose(m, x, y, stage):
    bloom(m, x, y, stage, "blood", 0.9)


PLANT = {
    "wheat": wheat,
    "corn": corn,
    "bush": bush,
    "coffee": coffee,
    "elderflower": elderflower,
    "tulip": tulip,
    "winters_kiss": winters_kiss,
    "blood_rose": blood_rose,
}


def wild(stage):
    """A food plant coming back where it was picked: a few shoots, then half a bush without its fruit."""
    m = Mesh(f"node food {stage}")
    s = 0.4 if stage == "sprout" else 0.7
    for x, y in ((-0.25, -0.1), (0.35, 0.05), (0.0, 0.35)):
        m.leaves((x, y, 0.1 + 0.3 * s), (0.42 * s, 0.42 * s, 0.36 * s), "leaf", int(45 * s), 0.07 + 0.05 * s)
    if stage == "half":
        m.ball((0.1, 0.2, 0.3), 0.06, "berry", detail=0)
    return m


# Items. Modelled lying on the ground, like the other emblems.

def pouch(crop):
    """A small leather bag, its mouth tied, a few seeds spilled at its foot in the crop's own colour."""
    seed = SEED_COLOUR[crop]
    m = Mesh(f"icon seed {crop}")
    m.ball((0, 0, 0.3), (0.4, 0.32, 0.34), "leather", detail=2, rough=0.05)
    m.tube([(0, 0, 0.5), (0, 0, 0.72)], [0.15, 0.08], "leather", sides=7)
    m.tube([(0, 0, 0.72), (0, 0, 0.9)], [0.08, 0.17], "leather_dark", sides=7)
    m.tube([(0, 0, 0.66), (0, 0, 0.7)], 0.11, "linen", sides=7)
    for i in range(6):
        a = i * 1.1
        m.ball((0.3 + 0.12 * math.cos(a), 0.36 + 0.09 * math.sin(a), 0.06), (0.09, 0.06, 0.05), seed, detail=0)
    return m


SEED_COLOUR = {
    "wheat": "wheat",
    "corn": "wool_ochre",
    "bush": "leaf",
    "coffee": "berry",
    "elderflower": "bone",
    "tulip": "wool_indigo",
    "winters_kiss": "moon",
    "blood_rose": "blood",
}


def icon_wheat():
    """A sheaf, bound at the waist."""
    m = Mesh("icon wheat")
    for k in range(9):
        a = k * math.tau / 9
        lean = 0.18 + 0.06 * (k % 2)
        foot = (math.cos(a) * 0.1, math.sin(a) * 0.1, 0.0)
        tip = (math.cos(a) * lean, math.sin(a) * lean, 0.85)
        m.tube([foot, tip], [0.025, 0.015], "grass_dry", sides=3)
        m.ball(tip, (0.05, 0.05, 0.11), "wheat", detail=0)
    m.tube([(0, 0, 0.34), (0, 0, 0.42)], 0.16, "leather", sides=8)
    return m


def icon_corn():
    """Two ears in their husks."""
    m = Mesh("icon corn")
    for dx, turn in ((-0.16, 0.3), (0.18, -0.25)):
        m.ball((dx, 0, 0.3), (0.13, 0.13, 0.36), "wool_ochre", detail=2, turn=rot_z(turn))
        m.leaves((dx, 0.04, 0.22), (0.16, 0.12, 0.28), "grass_dry", 6, 0.14)
    return m


def icon_bush():
    """A cut branch of the bush, leaf on leaf."""
    m = Mesh("icon bush")
    m.tube([(-0.3, 0, 0.05), (0.3, 0.05, 0.25)], [0.04, 0.02], "bark", sides=4)
    m.leaves((0, 0.02, 0.3), (0.38, 0.22, 0.22), "leaf", 16, 0.14, shade=1.2)
    return m


def icon_coffee():
    """A small sack of beans, a few spilled."""
    m = Mesh("icon coffee")
    m.ball((0, 0, 0.28), (0.36, 0.3, 0.3), "linen", detail=2, rough=0.04)
    m.tube([(0, 0, 0.5), (0, 0, 0.66)], [0.14, 0.09], "linen", sides=7)
    for i in range(7):
        a = i * 0.9
        m.ball((0.32 + 0.12 * math.cos(a), 0.3 + 0.1 * math.sin(a), 0.05), (0.07, 0.05, 0.04), "leather_dark", detail=0)
    return m


def icon_elderflower():
    """A flat-topped head of small pale flowers on its stalk."""
    m = Mesh("icon elderflower")
    m.tube([(0, 0, 0.0), (0, 0, 0.5)], [0.03, 0.02], "grass", sides=4)
    for k in range(7):
        a = k * math.tau / 7
        m.tube([(0, 0, 0.5), (math.cos(a) * 0.25, math.sin(a) * 0.25, 0.62)], [0.012, 0.01], "grass", sides=3)
        m.ball((math.cos(a) * 0.25, math.sin(a) * 0.25, 0.66), 0.07, "bone", detail=0, shade=1.1)
    m.ball((0, 0, 0.68), 0.08, "bone", detail=0)
    return m


def flower_icon(name, petal, cup):
    """Three stems of one flower, cut and laid down."""
    m = Mesh(f"icon {name}")
    for x, tall in ((-0.18, 0.8), (0.05, 0.95), (0.26, 0.72)):
        m.tube([(x * 0.3, 0, 0), (x, 0, tall)], [0.03, 0.02], "grass", sides=4)
        m.ball((x, 0, tall + 0.08), (0.12, 0.12, 0.12 * cup), petal, detail=1)
    m.leaves((0, 0, 0.25), (0.22, 0.1, 0.1), "leaf", 6, 0.12)
    return m


ICONS = {
    "wheat": icon_wheat,
    "corn": icon_corn,
    "bush": icon_bush,
    "coffee": icon_coffee,
    "elderflower": icon_elderflower,
    "tulip": lambda: flower_icon("tulip", "wool_indigo", 1.3),
    "winters_kiss": lambda: flower_icon("winters kiss", "moon", 0.7),
    "blood_rose": lambda: flower_icon("blood rose", "blood", 0.9),
}
