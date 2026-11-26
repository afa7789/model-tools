"""What comes for the village that walks on two legs or none: raiders, pirates, statues, the spirit hunter, a boat, trophies."""

import numpy as np

from . import motion, people
from .geom import Mesh
from .people import Look

# Hooded and mean, in the leather of whoever they last robbed.
RAIDER = Look("leather_dark", "weathered", legs="soot", skin="skin_pale", hair="hair_black", head="leather_cap", beard="full", girth=1.08, armour="gambeson", extras=("knife", "rope"), accent="blood")
# Salt-bleached rags, a bandaged head and bare arms; the only colour is verdigris.
PIRATE = Look("cloth_grey", "linen", legs="leather_dark", skin="skin_deep", hair="hair_red", head="bandage", beard="long", girth=0.98, armour="bare_arms", extras=("knife", "pouch"), accent="verdigris")
# Carved stone, all of it; the village's old watchers.
STATUE = Look("moss_stone", "stone", legs="stone", skin="stone_cool", hair="stone", head="shaved", beard="short", girth=1.12, armour="jerkin", accent="moss_stone")


def raider(look, seed):
    return people.body(look, seed=seed)


def statue(awake):
    m = people.body(STATUE, seed="statue awake" if awake else "statue")
    m.bone = "chest"
    m.tube([(0.1, 0.0, 1.38), (0.15, 0.03, 1.1)], [0.02, 0.012], "moss_stone", sides=3)
    if awake:
        # The eyes are the only thing that has changed.
        m.bone = "head"
        for s in (-1, 1):
            m.ball((0.19, s * 0.058, 1.79), 0.026, "ember", detail=0, kind="glow")
    return m


def hunter():
    """The spectre with a stag's skull and burning sockets: what hunts the dead."""
    m = people.spectre()
    m.bone = "head"
    m.ball((0.2, 0, 1.76), (0.12, 0.1, 0.12), "bone", detail=2)
    m.box((0.3, 0, 1.7), (0.16, 0.07, 0.06), "bone", bevel=0.015, shade=0.9)
    for s in (-1, 1):
        beam = [(0.1, s * 0.07, 1.9), (0.0, s * 0.16, 2.1), (-0.12, s * 0.2, 2.3)]
        m.tube(beam, [0.03, 0.022, 0.008], "bone", sides=5)
        for at, to in ((1, (0.1, s * 0.3, 2.28)), (2, (-0.3, s * 0.34, 2.46))):
            start = np.array(beam[at])
            m.tube([start, (start + np.array(to)) / 2, np.array(to)], [0.016, 0.012, 0.004], "bone", sides=4)
        m.ball((0.275, s * 0.05, 1.77), 0.034, "ember", detail=0, kind="glow")
    return m


def boat():
    """A black clinker boat drawn up on the bank: a ragged sail, oars shipped, a lantern at the prow."""
    m = Mesh("boat", grain=0.05)
    m.box((0, 0, 0.14), (2.6, 0.9, 0.1), "oak_dark", bevel=0.03)
    for s in (-1, 1):
        for i, z in enumerate((0.26, 0.4)):
            m.tube([(-1.35, s * (0.46 + 0.02 * i), z), (0, s * (0.52 + 0.02 * i), z - 0.04), (1.4, s * (0.4 + 0.02 * i), z + 0.08)], [0.07, 0.07, 0.06], "weathered" if i == 0 else "oak", sides=5, shade=0.9)
        m.tube([(-0.4, s * 0.52, 0.5), (0.2, s * 1.3, 0.2)], [0.025, 0.02], "oak_pale", sides=4)
    m.tube([(1.3, 0, 0.3), (1.6, 0, 0.6), (1.62, 0, 0.9)], [0.07, 0.06, 0.04], "oak_dark", sides=5)
    m.tube([(-1.3, 0, 0.3), (-1.5, 0, 0.5)], [0.07, 0.05], "oak_dark", sides=5)
    m.tube([(0.1, 0, 0.2), (0.1, 0, 2.2)], [0.05, 0.035], "oak", sides=5)
    m.poly([(0.12, 0.02, 2.1), (0.12, 0.8, 1.4), (0.12, 0.6, 0.6), (0.12, 0.0, 0.6)], "cloth_grey", shade=0.8)
    m.poly([(0.08, -0.02, 2.0), (0.08, -0.6, 1.3), (0.08, -0.5, 0.7), (0.08, 0, 0.7)], "linen", shade=0.7)
    m.ball((1.62, 0, 0.98), 0.07, "flame", detail=1, kind="glow")
    m.tube([(1.62, 0, 0.9), (1.62, 0, 1.04)], [0.07, 0.07], "iron", sides=4)
    return m


def trophy(kind):
    """A skull on a plank, fur at the neck: the keeper of a lair, to carry home."""
    bear = kind == "bear"
    fur, jaw = ("oak_dark", "weathered") if bear else ("stone_cool", "ash")
    big = 1.25 if bear else 1.0
    m = Mesh(f"icon trophy {kind}", grain=0.04)
    m.box((0, 0, 0.05), (0.8, 0.5, 0.08), "oak", bevel=0.02)
    m.ball((-0.15, 0, 0.2), (0.3 * big, 0.26 * big, 0.14), fur, detail=2, rough=0.05)
    m.ball((0.0, 0, 0.3), (0.17 * big, 0.15 * big, 0.13), "bone", detail=2)
    m.box((0.2 * big, 0, 0.27), (0.22 * big, 0.12, 0.09), "bone", bevel=0.02)
    for s in (-1, 1):
        m.tube([(0.28 * big, s * 0.04, 0.23), (0.28 * big, s * 0.04, 0.12)], [0.025, 0.004], "bone", sides=4)
        m.ball((0.08, s * 0.08, 0.35), 0.025, "ember", detail=0, kind="glow")
        ear = (0.16, s * 0.17, 0.46) if not bear else (0.0, s * 0.21, 0.43)
        m.tube([(0.0, s * 0.1, 0.38), ear], [0.045, 0.012], fur, sides=4)
    m.tube([(0.02, -0.1, 0.32), (0.16, 0.05, 0.22)], [0.008, 0.012], "blood", sides=3)
    return m
