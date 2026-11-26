"""Models that only exist as icons, drawn facing the viewer (x right, y down, z out)."""

import math

import numpy as np

from . import parts
from .decals import patch
from .geom import Mesh, rot_x, rot_z
from .people import held


def wood():
    m = Mesh("icon wood")
    parts.log_pile(m, 0, 0, along="y", rows=3, long=1.3, r=0.17)
    return m


def food():
    m = Mesh("icon food")
    m.ball((0, 0, 0.28), (0.62, 0.4, 0.34), "oak_pale", detail=2)
    for i in (-1, 0, 1):
        m.box((i * 0.3, 0.02, 0.58), (0.08, 0.36, 0.07), "bone", rot_z(0.4), bevel=0.02)
    for x, y in ((0.45, 0.45), (0.62, 0.3), (0.38, 0.62), (0.6, 0.52)):
        m.ball((x, y, 0.14), 0.13, "berry", detail=1)
    m.leaves((0.5, 0.45, 0.28), 0.15, "leaf", 5, 0.1)
    return m


def meat():
    """A raw haunch on the bone, a rind of fat along one side."""
    m = Mesh("icon meat")
    m.ball((0.05, 0, 0.3), (0.5, 0.34, 0.3), "blood", detail=2, rough=0.05, shade=1.25)
    m.ball((-0.05, 0.06, 0.44), (0.36, 0.24, 0.16), "berry", detail=1, shade=0.9)
    m.tube([(-0.2, -0.22, 0.46), (0.25, -0.3, 0.4), (0.48, -0.1, 0.3)], [0.05, 0.06, 0.04], "plaster", sides=5, shade=0.95)
    m.tube([(0.35, 0.05, 0.3), (0.72, 0.1, 0.28), (0.95, 0.12, 0.26)], [0.07, 0.06, 0.06], "bone", sides=6)
    for y in (0.05, 0.19):
        m.ball((1.0, y, 0.26), (0.1, 0.09, 0.09), "bone", detail=1)
    return m


def egg():
    """One brown egg, a speck of dirt on it, in a nest of straw."""
    m = Mesh("icon egg")
    for i in range(6):
        a = math.tau * i / 6
        m.ball((0.3 * math.cos(a), 0.3 * math.sin(a), 0.06), (0.26, 0.17, 0.07), "wheat", detail=1, turn=rot_z(a + 0.5), shade=0.85 + 0.04 * (i % 3))
    m.ball((0, 0, 0.1), (0.3, 0.3, 0.09), "wheat", detail=1, shade=0.8)
    m.ball((0, 0, 0.38), (0.25, 0.25, 0.33), "paper", detail=2, shade=1.0)
    m.ball((0.08, -0.16, 0.44), (0.05, 0.03, 0.04), "mud", detail=1)
    return m


def hide(kind):
    """A pelt pegged out flat: legs, a neck, and the lighter belly showing round the edge."""
    deer = kind in ("deer", "cow")
    back, belly = ("bark", "weathered") if kind == "cow" else ("oak", "plaster") if deer else ("weathered", "birch")
    long, wide = (1.1, 0.7) if kind == "cow" else (0.95, 0.5) if deer else (0.6, 0.36)
    m = Mesh(f"icon hide {kind}")
    m.ball((0, 0, 0.05), (long, wide, 0.05), belly, detail=2, shade=0.9)
    m.ball((0, 0, 0.09), (long * 0.9, wide * 0.8, 0.05), back, detail=2, rough=0.04)
    for sx in (-1, 1):
        for sy in (-1, 1):
            at = (sx * long * 0.62, sy * wide * 0.85, 0.06)
            m.ball(at, (long * 0.22, wide * 0.28, 0.04), back, detail=1)
    m.ball((long * 1.0, 0, 0.07), (long * 0.26, wide * 0.3, 0.045), back, detail=1)
    m.ball((-long * 1.0, 0, 0.06), (long * 0.14, wide * 0.14, 0.04), belly, detail=1)
    m.tube([(-long * 0.3, -wide * 0.5, 0.12), (long * 0.1, -wide * 0.2, 0.13)], [0.012, 0.016], "blood", sides=3)
    return m


def powder():
    """A small leather pouch, its neck cinched with cord, and a little silver dust spilled before it."""
    m = Mesh("icon powder")
    m.ball((0, 0, 0.3), (0.42, 0.38, 0.36), "leather_dark", detail=2, shade=0.95)
    m.tube([(0, 0, 0.5), (0, 0, 0.74)], [0.2, 0.11], "leather_dark", sides=8)
    m.box((0, 0, 0.58), (0.3, 0.3, 0.06), "linen", bevel=0.02)
    m.tube([(0.14, 0.1, 0.58), (0.3, 0.2, 0.4), (0.34, 0.3, 0.2)], 0.02, "linen", sides=3)
    for x, y, r in ((0.55, 0.15, 0.17), (0.7, -0.08, 0.11), (0.45, -0.22, 0.1)):
        m.ball((x, y, 0.05), (r * 1.5, r * 1.2, 0.04), "silver", detail=1)
    m.ball((0.55, 0.1, 0.1), 0.045, "bone", detail=0, kind="glow")
    return m


def net():
    """A cast net folded on itself: crossed cord, knots, and the stone weights at its edge."""
    m = Mesh("icon net")
    for i in range(6):
        k = -0.5 + i * 0.2
        m.tube([(-0.62, k, 0.1), (0, k + 0.06, 0.22), (0.62, k - 0.02, 0.11)], 0.03, "weathered", sides=4)
        m.tube([(k, -0.62, 0.13), (k + 0.05, 0, 0.26), (k - 0.03, 0.62, 0.12)], 0.03, "weathered", sides=4)
    for x, y in ((-0.6, -0.6), (0.6, -0.6), (0.6, 0.6), (-0.6, 0.6), (0.0, 0.0)):
        m.ball((x, y, 0.1 if x or y else 0.28), 0.09, "stone", detail=1)
    return m


def iron():
    m = Mesh("icon iron")
    for at, turn in (((-0.25, 0, 0.16), 0.0), ((0.3, 0.1, 0.16), 0.2), ((0.02, 0.02, 0.46), -0.3)):
        m.box(at, (0.5, 0.75, 0.3), "iron", rot_z(turn), bevel=0.07, taper=0.8)
        m.box(np.add(at, (0, 0, 0.16)), (0.12, 0.3, 0.03), "rust_ore", rot_z(turn), bevel=0.01)
    return m


def silver():
    m = Mesh("icon silver")
    spikes = ((0, 0, 1.6, 0.0), (0.32, 0.0, 1.0, 0.5), (-0.1, 0.3, 1.05, -0.35), (0.3, 0.35, 0.6, 0.3))
    for x, y, tall, lean in spikes:
        top = (x + lean * tall * 0.6, y + 0.1, tall)
        m.tube([(x, y, 0), ((x + top[0]) / 2, y + 0.05, tall * 0.65), top], [0.2, 0.17, 0.01], "silver", sides=5)
    for x, y in ((0.1, 0.3), (-0.2, 0.2)):
        m.ball((x, y, 0.5), 0.06, "bone", detail=0, kind="glow")
    parts.rock(m, (0, 0, 0.05), (0.55, 0.5, 0.2), "ash")
    return m


def upright(item):
    source = held(item)
    out = Mesh(f"icon {item}")
    middle = (source.array().max(0) + source.array().min(0)) / 2
    # Stood up on screen, leaning on the diagonal.
    stand = np.array([[0, 1, 0], [0, 0, -1], [1, 0, 0]])
    out.merge(source, move=-(rot_z(0.75) @ stand @ middle), turn=rot_z(0.75) @ stand)
    return out


def tool(name):
    """A tool seen side on, leaning, its head in the plane of the picture (the held model's head
    points at the viewer once stood up, so it would not show)."""
    m = Mesh(f"icon {name}")
    m.tube([(0, 0.95, 0), (0, -0.85, 0)], [0.06, 0.05], "oak_pale", sides=6)
    HEADS[name](m)
    out = Mesh(f"icon {name} leaning")
    out.merge(m, turn=rot_z(0.6))
    return out


def axe_head(m):
    m.box((0.2, -0.62, 0), (0.4, 0.36, 0.1), "iron_bright", bevel=0.02)
    m.box((-0.07, -0.62, 0), (0.16, 0.22, 0.14), "iron", bevel=0.02)
    m.box((0.43, -0.62, 0), (0.07, 0.52, 0.1), "silver", bevel=0.015)


def pick_head(m):
    arc = [(x, -0.8 + 0.3 * (x / 0.6) ** 2, 0) for x in np.linspace(-0.6, 0.6, 7)]
    m.tube(arc, [0.015, 0.05, 0.075, 0.08, 0.075, 0.05, 0.015], "iron", sides=5)
    m.box((0, -0.8, 0), (0.12, 0.14, 0.14), "iron_bright", bevel=0.02)


def shovel_head(m):
    m.tube([(-0.16, -0.85, 0), (0.16, -0.85, 0)], 0.04, "oak_pale", sides=5)
    m.tube([(0, 0.5, 0), (0, 0.62, 0)], [0.07, 0.1], "iron", sides=6)
    m.box((0, 0.88, 0), (0.44, 0.5, 0.06), "iron_bright", bevel=0.02)
    m.ball((0, 1.1, 0), (0.22, 0.18, 0.03), "iron_bright", detail=1)


def rod_head(m):
    m.tube([(0, -0.85, 0), (0.04, -1.2, 0), (0.16, -1.55, 0)], [0.05, 0.03, 0.008], "oak_pale", sides=4)
    m.ball((0.1, 0.35, 0), (0.15, 0.15, 0.06), "brass", detail=1)
    m.tube([(0.16, -1.55, 0), (0.34, -1.2, 0), (0.4, -0.7, 0)], 0.012, "linen", sides=3)
    m.ball((0.4, -0.66, 0), 0.04, "iron_bright", detail=0)


HEADS = {"axe": axe_head, "pick": pick_head, "shovel": shovel_head, "rod": rod_head}


def knife():
    """A skinning knife lying on a scrap of hide: a short curved blade, a bone grip, a worn strap."""
    m = Mesh("icon knife")
    m.ball((0, 0, 0.03), (0.7, 0.38, 0.03), "weathered", detail=1, rough=0.04, shade=0.85)
    m.poly([(-0.1, -0.13, 0.12), (0.62, -0.02, 0.12), (0.68, 0.06, 0.12), (-0.1, 0.09, 0.12)], "iron_bright")
    m.poly([(-0.1, 0.09, 0.125), (0.68, 0.06, 0.125), (0.3, 0.13, 0.125), (-0.1, 0.12, 0.125)], "silver", shade=0.8)
    m.box((-0.2, -0.02, 0.13), (0.12, 0.24, 0.07), "iron", bevel=0.015)
    m.tube([(-0.28, -0.02, 0.15), (-0.72, -0.02, 0.15)], [0.075, 0.07], "bone", sides=6)
    for x in (-0.4, -0.52, -0.64):
        m.tube([(x, -0.02, 0.15), (x - 0.03, -0.02, 0.15)], 0.082, "leather_dark", sides=6)
    return m


def bait(special=False):
    """A little pot of earth with worms looping over the rim; the designer bait wears a feathered lure (r2-fishing)."""
    m = Mesh("icon bait special" if special else "icon bait")
    m.tube([(0, 0, 0), (0, 0, 0.34)], [0.34, 0.4], "oak_dark", sides=10)
    m.tube([(0, 0, 0.3), (0, 0, 0.37)], 0.44, "oak", sides=10)
    m.ball((0, 0, 0.36), (0.34, 0.34, 0.12), "mud", detail=1, rough=0.1, floor=0.3)
    for turn, lift in ((0.4, 0.0), (2.4, 0.05), (4.2, 0.0)):
        c, s = math.cos(turn), math.sin(turn)
        path = [(c * 0.12, s * 0.12, 0.44), (c * 0.3, s * 0.3, 0.52 + lift), (c * 0.5, s * 0.5, 0.4), (c * 0.58 + s * 0.1, s * 0.58 - c * 0.1, 0.14)]
        m.tube(path, [0.05, 0.05, 0.045, 0.03], "skin_pale", sides=5, shade=1.05)
    if special:
        m.leaves((0.0, 0.0, 0.62), (0.14, 0.14, 0.12), "flower", 5, 0.12)
        m.ball((0.0, 0.0, 0.52), 0.06, "brass", detail=1)
    return m


FISH = {
    # r2-fishing: the mod's fish proper. Length, girth, back, belly, fin, and whether the back is spotted.
    "blue": (0.8, 0.17, "water", "water_pale", "stone_cool", False),
    "green": (0.85, 0.18, "moss_stone", "oak_pale", "leaf", True),
    "red": (0.8, 0.18, "rust_ore", "bone", "berry", False),
    "blood": (0.95, 0.2, "blood", "skin_pale", "soot", True),
}


def fish(kind):
    """A fish laid on its side, head to the right."""
    length, girth, back, belly, fin, spotted = FISH[kind]
    m = Mesh(f"icon fish {kind}")
    m.ball((0, 0, girth * 0.9), (length * 0.5, girth, girth * 0.8), back, detail=2)
    m.ball((0.02, 0, girth * 0.5), (length * 0.46, girth * 0.82, girth * 0.5), belly, detail=1)
    tail = -length * 0.46
    m.poly([(tail, 0, girth * 0.9), (tail - length * 0.3, girth * 1.25, girth * 0.95), (tail - length * 0.3, -girth * 1.25, girth * 0.95)], fin)
    m.poly([(-0.06, girth * 0.85, girth * 0.7), (0.1, girth * 1.5, girth * 0.7), (0.14, girth * 0.85, girth * 0.7)], fin)
    m.poly([(-0.06, -girth * 0.85, girth * 0.7), (0.1, -girth * 1.5, girth * 0.7), (0.14, -girth * 0.85, girth * 0.7)], fin)
    for side in (-1, 1):
        m.ball((length * 0.34, side * girth * 0.62, girth * 1.05), 0.035, "soot", detail=0)
    for x in (-0.25, -0.05, 0.15, 0.3)[: 4 if spotted else 0]:
        m.ball((x, 0, girth * 1.62), (0.035, 0.035, 0.02), "berry", detail=0)
    return m


CRABS = {
    # r2-fishing: body width, shell, legs, and the snail shell a hermit crab carries.
    "hermit_crab": (0.3, "russet", "skin_tan", "oak_pale"),
    "king_crab": (0.52, "berry", "rust_ore", None),
    "head_crab": (0.4, "bone", "skin_pale", None),
}


def crab(kind):
    """A crab from above: a round shell, four legs a side and two claws forward."""
    width, shell, legs, carried = CRABS[kind]
    m = Mesh(f"icon crab {kind}")
    m.ball((0, 0, 0.16), (width * 0.8, width, 0.14), shell, detail=2)
    for side in (-1, 1):
        for i in range(4):
            y0 = side * width * 0.8
            x = -0.2 + i * 0.13
            m.tube([(x, y0, 0.12), (x - 0.06, y0 + side * 0.22, 0.14), (x - 0.12, y0 + side * 0.34, 0.03)], [0.035, 0.03, 0.02], legs, sides=4)
        m.tube([(width * 0.6, side * width * 0.5, 0.14), (width + 0.2, side * width * 0.6, 0.16)], [0.05, 0.04], legs, sides=5)
        m.ball((width + 0.28, side * width * 0.6, 0.16), (0.12, 0.08, 0.07), shell, detail=1)
    if carried:
        m.ball((-width * 0.5, 0, 0.36), (0.3, 0.26, 0.24), carried, detail=2, rough=0.05)
    return m


def lobster():
    """A long tail in segments, a fan at its end and two great claws."""
    m = Mesh("icon lobster")
    for i in range(6):
        x = 0.35 - i * 0.16
        m.ball((x, 0, 0.14), (0.11, 0.14 - i * 0.01, 0.1), "berry", detail=1, shade=1.0 - i * 0.03)
    m.poly([(-0.6, 0, 0.12), (-0.82, 0.2, 0.1), (-0.82, -0.2, 0.1)], "rust_ore")
    for side in (-1, 1):
        m.tube([(0.4, side * 0.1, 0.14), (0.62, side * 0.3, 0.16)], [0.04, 0.035], "rust_ore", sides=5)
        m.ball((0.75, side * 0.36, 0.16), (0.16, 0.09, 0.08), "berry", detail=1)
        m.tube([(0.5, side * 0.05, 0.16), (0.95, side * 0.12, 0.2)], 0.012, "rust_ore", sides=3)
    return m


def shell():
    """A scallop shell, ribs fanning from the hinge."""
    m = Mesh("icon shell")
    for i in range(7):
        a = -1.1 + i * (2.2 / 6)
        tip = (math.cos(a) * 0.55 - 0.2, math.sin(a) * 0.55, 0.1)
        m.tube([(-0.25, 0, 0.08), tip], [0.03, 0.09], "oak_pale", sides=5, shade=0.9 + 0.04 * (i % 2))
    m.ball((-0.25, 0, 0.08), (0.08, 0.12, 0.05), "bone", detail=1)
    return m


def starfish():
    """Five arms, thick at the heart."""
    m = Mesh("icon starfish")
    for i in range(5):
        a = math.tau * i / 5 + 0.3
        m.tube([(0, 0, 0.1), (math.cos(a) * 0.5, math.sin(a) * 0.5, 0.06)], [0.14, 0.04], "russet", sides=6)
    m.ball((0, 0, 0.12), (0.16, 0.16, 0.08), "wool_rust", detail=1)
    return m


def bones():
    """Two dried bones crossed, knobbed at both ends."""
    m = Mesh("icon dried bones")
    for a in (0.6, -0.6):
        c, s = math.cos(a) * 0.5, math.sin(a) * 0.5
        m.tube([(-c, -s, 0.08), (c, s, 0.1)], 0.05, "bone", sides=6)
        for end in (-1, 1):
            m.ball((end * c, end * s, 0.09), 0.08, "bone", detail=1, shade=0.95)
    return m


def jellyfish():
    """A pale dome trailing tentacles."""
    m = Mesh("icon jellyfish")
    m.ball((0.25, 0, 0.2), (0.3, 0.34, 0.16), "arcane", detail=2, shade=1.15)
    for i in range(5):
        y = -0.22 + i * 0.11
        m.tube([(0.05, y, 0.12), (-0.25, y + 0.05, 0.1), (-0.55, y - 0.03, 0.06)], [0.025, 0.018, 0.01], "water_pale", sides=4)
    return m


def squid():
    """A long mantle with a fin at its tip, arms trailing."""
    m = Mesh("icon squid")
    m.tube([(0.7, 0, 0.14), (0.3, 0, 0.18), (-0.05, 0, 0.16)], [0.04, 0.17, 0.13], "cloth_plum", sides=8)
    m.poly([(0.6, 0, 0.16), (0.78, 0.22, 0.14), (0.78, -0.22, 0.14)], "cloth_plum")
    for i in range(6):
        y = -0.15 + i * 0.06
        m.tube([(-0.05, y * 0.5, 0.14), (-0.4, y, 0.12), (-0.75, y * 1.6, 0.06)], [0.04, 0.025, 0.01], "skin_pale", sides=4)
    for side in (-1, 1):
        m.ball((-0.08, side * 0.1, 0.24), 0.04, "soot", detail=0)
    return m


def isopod():
    """A grey armoured bug, plate on plate."""
    m = Mesh("icon isopod")
    for i in range(7):
        x = 0.45 - i * 0.14
        m.ball((x, 0, 0.14), (0.09, 0.3 - abs(i - 3) * 0.03, 0.12), "stone_cool", detail=1, shade=0.9 + 0.05 * (i % 2))
    for side in (-1, 1):
        m.tube([(0.55, side * 0.06, 0.12), (0.8, side * 0.2, 0.1)], 0.015, "slate", sides=3)
    return m


def enclosure():
    """A woven fish pen: hoops of withy and the stakes between them."""
    m = Mesh("icon fish enclosure")
    for z in (0.05, 0.35, 0.65):
        ring = [(math.cos(a) * 0.5, math.sin(a) * 0.5, z) for a in np.linspace(0, math.tau, 13)]
        m.tube(ring, 0.03, "oak", sides=4)
    for a in np.linspace(0, math.tau, 9)[:-1]:
        c, s = math.cos(a) * 0.5, math.sin(a) * 0.5
        m.tube([(c, s, 0.02), (c, s, 0.7)], 0.02, "oak_dark", sides=4)
    m.ball((0, 0, 0.2), (0.25, 0.08, 0.08), "water", detail=1)
    return m


def diving_mask():
    """A leather-bound glass for under the water, its strap behind."""
    m = Mesh("icon diving mask")
    m.ball((0, 0, 0.14), (0.42, 0.28, 0.1), "leather_dark", detail=2)
    m.ball((0, 0, 0.22), (0.34, 0.2, 0.05), "water_pale", detail=1, shade=1.2)
    strap = [(math.cos(a) * 0.5, math.sin(a) * 0.36, 0.06) for a in np.linspace(0.4, math.tau - 0.4, 9)]
    m.tube(strap, 0.035, "leather", sides=4)
    return m


# r2-digging: the mod's herbs, as the shovel turns them up (GDD §6.8), and the merchant ship's wood alcohol. Spring
# water is the filled jar; elderflower is a crop's (farm.py).


def lemongrass():
    """A bundle of long blades, straw and green, tied near the foot."""
    m = Mesh("icon lemongrass")
    for i in range(7):
        a = (i - 3) * 0.16
        blade = "grass_dry" if i % 2 else "grass"
        m.tube([(0, 0, 0.0), (math.sin(a) * 0.1, 0.0, 0.4), (math.sin(a) * 0.34, math.cos(a) * 0.03, 0.95)], [0.035, 0.03, 0.008], blade, sides=4)
    m.tube([(-0.08, 0, 0.2), (0.08, 0, 0.2)], 0.075, "leather_dark", sides=6)
    return m


def jasmine():
    """A sprig of dark leaves with small white star flowers."""
    m = Mesh("icon jasmine")
    m.tube([(-0.4, 0, 0.05), (0.0, 0.02, 0.25), (0.38, 0.0, 0.5)], [0.03, 0.025, 0.015], "bark", sides=4)
    m.leaves((-0.05, 0.0, 0.28), (0.3, 0.14, 0.14), "leaf", 9, 0.12, shade=0.85)
    for x, z in ((0.38, 0.56), (0.18, 0.46), (-0.12, 0.38), (0.3, 0.3)):
        for k in range(5):
            a = k * math.tau / 5
            m.ball((x + math.cos(a) * 0.06, math.sin(a) * 0.06, z), 0.04, "bone", detail=0, shade=1.2)
        m.ball((x, 0, z + 0.01), 0.025, "wheat", detail=0)
    return m


def hops():
    """Three pale cones of overlapping scales hanging from a piece of bine."""
    m = Mesh("icon hops")
    m.tube([(-0.38, 0, 0.62), (0.0, 0, 0.72), (0.38, 0, 0.64)], 0.02, "grass_dry", sides=4)
    for x in (-0.25, 0.05, 0.3):
        for k in range(4):
            r = 0.13 - 0.02 * k
            m.ball((x, 0, 0.52 - k * 0.11), (r, r, 0.08), "grass", detail=1, shade=1.15 - 0.06 * k)
    m.leaves((0.0, 0.0, 0.74), (0.18, 0.1, 0.06), "leaf", 4, 0.14)
    return m


def cinnamon():
    """Three rolled quills of bark, tied with twine."""
    m = Mesh("icon cinnamon")
    for y, z in ((-0.12, 0.09), (0.12, 0.09), (0.0, 0.26)):
        m.tube([(-0.48, y, z), (0.48, y, z)], 0.085, "russet", sides=7, shade=0.95 + z * 0.4)
        m.ball((0.49, y, z), (0.01, 0.06, 0.06), "leather_dark", detail=0)
    m.tube([(-0.04, 0, 0.16), (0.04, 0, 0.16)], 0.25, "linen", sides=8)
    return m


def wood_alcohol():
    """A tall bottle of clear spirit, corked, with a paper label."""
    m = Mesh("icon wood alcohol")
    m.tube([(0, 0, 0), (0, 0, 0.55), (0, 0, 0.68), (0, 0, 0.95)], [0.24, 0.24, 0.1, 0.08], "water_pale", sides=10, shade=1.1)
    m.tube([(0, 0, 0.18), (0, 0, 0.4)], 0.25, "paper", sides=10)
    m.tube([(0, 0, 0.93), (0, 0, 1.06)], [0.09, 0.08], "oak_pale", sides=8)
    return m


def evidence_bag(full=False):
    m = Mesh(f"icon evidence {full}")
    m.ball((0, 0, 0.45), (0.5, 0.46, 0.52), "linen", detail=2, rough=0.04, floor=0)
    m.tube([(0, 0, 0.85), (0, 0, 1.2)], [0.16, 0.3], "linen", sides=8)
    m.tube([(0, 0, 0.9), (0, 0, 0.99)], 0.2, "leather_dark", sides=8)
    if not full:
        return m
    out = np.array([0.3, 0.3, 0.15])
    centre = np.array([0, 0, 0.5]) + out
    m.tube([centre, centre + out * 0.4], 0.2, "blood", sides=10)
    m.tube([centre + out * 0.42, centre + out * 0.5], 0.11, "berry", sides=8)
    m.leaves((0.1, 0.1, 1.15), 0.16, "bone", 8, 0.12)
    return m


def outline(m, points, colour, z=0.0, shade=1.0):
    m.poly([(x, y, z) for x, y in points], colour, shade)


def sole(kind):
    m = Mesh(f"icon sole {kind}", grain=0.0)
    toe = [(math.cos(a) * 0.42, -0.35 + math.sin(a) * 0.65) for a in np.linspace(math.pi, math.tau, 10)]
    heel = [(math.cos(a) * 0.3, 0.6 + math.sin(a) * 0.38) for a in np.linspace(0, math.pi, 8)]
    shape = toe + [(0.29, 0.2)] + heel + [(-0.29, 0.2)]
    outline(m, [(x * 1.16, y * 1.08) for x, y in shape], "leather_dark", shade=0.9)
    outline(m, shape, "oak_pale", 0.04, 1.1)
    SOLES[kind](m)
    return m


def studs(m):
    for x, y in ((0, -0.8), (-0.2, -0.55), (0.2, -0.55), (0, -0.3), (-0.2, -0.05), (0.2, -0.05), (-0.13, 0.6), (0.13, 0.6), (0, 0.82)):
        patch(m, x, y, 0.1, 0.1, "soot", z=0.08)
        patch(m, x - 0.02, y - 0.02, 0.04, 0.04, "iron_bright", z=0.12)


def horseshoe(m):
    arc = np.linspace(math.radians(140), math.radians(400), 14)
    for a, b in zip(arc, arc[1:]):
        quad = [(math.cos(v) * r, 0.45 + math.sin(v) * r * 1.25) for v, r in ((a, 0.1), (b, 0.1), (b, 0.26), (a, 0.26))]
        outline(m, quad, "soot", 0.08)
    for a in np.linspace(math.radians(160), math.radians(380), 5):
        patch(m, math.cos(a) * 0.18, 0.45 + math.sin(a) * 0.22, 0.03, 0.03, "iron_bright", z=0.12)


def patched(m):
    corners = [(-0.25, -0.65), (0.22, -0.75), (0.3, -0.2), (-0.2, -0.08)]
    outline(m, corners, "leather_dark", 0.08)
    for a, b in zip(corners, corners[1:] + corners[:1]):
        for k in (0.2, 0.5, 0.8):
            at = np.array(a) + (np.array(b) - np.array(a)) * k
            m.box((*at, 0.12), (0.16, 0.05, 0.03), "bone", rot_z(math.atan2(b[1] - a[1], b[0] - a[0]) + 1.57), bevel=0.01)


def smooth(m):
    outline(m, [(-0.27, 0.36), (0.27, 0.36), (0.27, 0.42), (-0.27, 0.42)], "leather_dark", 0.08)
    outline(m, [(-0.18, -0.75), (-0.1, -0.8), (-0.18, -0.2), (-0.25, -0.15)], "bone", 0.08)


SOLES = {"studs": studs, "horseshoe": horseshoe, "patched": patched, "smooth": smooth}


def gate_damage():
    m = Mesh("icon gate damage")
    for i in range(4):
        x = -0.6 + i * 0.4
        top = -0.8 + 0.2 * (i % 2)
        m.box((x, (top + 0.8) / 2, 0), (0.36, 0.8 - top, 0.12), "oak", bevel=0.03, shade=0.9 + 0.1 * (i % 2))
    m.box((0, 0.5, 0.1), (1.7, 0.16, 0.1), "iron", bevel=0.02)
    for dx in (-0.3, 0.0, 0.3):
        pts = [(dx + 0.25, -0.55, 0.14), (dx + 0.07, -0.1, 0.14), (dx - 0.22, 0.3, 0.14), (dx - 0.02, -0.12, 0.14)]
        m.poly(pts, "soot")
    return m


def broom():
    m = Mesh("icon swept")
    for i in range(5):
        arc = np.linspace(0.2, 2.4, 9)
        r = 0.4 + 0.17 * i
        for a, b in zip(arc, arc[1:]):
            m.beam((math.cos(a) * r - 0.1, math.sin(a) * r - 0.2, 0), (math.cos(b) * r - 0.1, math.sin(b) * r - 0.2, 0), 0.08, "grass_dry")
    m.beam((-0.9, -0.95, 0.2), (0.0, 0.0, 0.2), 0.11, "oak")
    for i in range(9):
        a = 0.25 + i * 0.15
        m.beam((0, 0, 0.2), (math.cos(a) * 0.65, math.sin(a) * 0.65, 0.22), 0.09, "thatch")
    return m


def jar(filled=False):
    """A clay jar with a rope round the neck; filled, the water shows in the mouth."""
    m = Mesh("icon jar")
    m.tube([(0, 0, 0), (0, 0, 0.22), (0, 0, 0.5), (0, 0, 0.66), (0, 0, 0.76)], [0.2, 0.34, 0.38, 0.2, 0.24], "leather_dark", sides=10)
    m.tube([(0, 0, 0.64), (0, 0, 0.7)], [0.24, 0.24], "linen", sides=10)
    if filled:
        m.ball((0, 0, 0.76), (0.2, 0.2, 0.03), "water", detail=1)
    return m


def flask(liquid, name):
    """A stoppered phial with a swollen belly; the liquid colour is the only thing that tells the phials apart."""
    m = Mesh(f"icon {name}")
    m.ball((0, 0, 0.3), (0.36, 0.36, 0.32), liquid, detail=2, shade=1.15)
    m.tube([(0, 0, 0.22), (0, 0, 0.3)], [0.37, 0.37], "slate", sides=12, shade=0.7)
    m.tube([(0, 0, 0.5), (0, 0, 0.56)], [0.16, 0.14], "slate", sides=10, shade=0.7)
    m.tube([(0, 0, 0.5), (0, 0, 0.9)], [0.1, 0.08], "slate", sides=8, shade=0.7)
    m.tube([(0, 0, 0.88), (0, 0, 1.02)], [0.11, 0.1], "oak_pale", sides=8)
    return m


# r2-brewing: the cauldron's drinks (GDD §6.8), in place of the broth and the tonics. The phials are `flask`.


def mug(liquid, name, glass=False, top=None):
    """A stout mug with a handle: iron-hooped staves, or clear glass; `top` is a head of foam or cream."""
    m = Mesh(f"icon {name}")
    wall = "water_pale" if glass else "oak"
    m.tube([(0, 0, 0), (0, 0, 0.62)], [0.34, 0.36], wall, sides=12, shade=1.1 if glass else 0.95)
    m.ball((0, 0, 0.6), (0.31, 0.31, 0.03), liquid, detail=1)
    if top:
        m.ball((0, 0, 0.66), (0.33, 0.33, 0.09), top, detail=1, shade=1.15)
    m.tube([(0.34, 0, 0.5), (0.56, 0, 0.44), (0.56, 0, 0.2), (0.34, 0, 0.14)], 0.05, wall, sides=6)
    if not glass:
        for z in (0.12, 0.5):
            m.tube([(0, 0, z), (0, 0, z + 0.05)], [0.37, 0.37], "iron", sides=12)
    return m


def cup(liquid, name):
    """A low cup with a handle on its saucer."""
    m = Mesh(f"icon {name}")
    m.tube([(0, 0, 0), (0, 0, 0.04)], [0.5, 0.48], "bone", sides=14, shade=0.95)
    m.tube([(0, 0, 0.04), (0, 0, 0.14), (0, 0, 0.4)], [0.16, 0.26, 0.36], "bone", sides=14)
    m.ball((0, 0, 0.38), (0.32, 0.32, 0.025), liquid, detail=1)
    m.tube([(0.34, 0, 0.34), (0.48, 0, 0.3), (0.46, 0, 0.18), (0.3, 0, 0.16)], 0.035, "bone", sides=6)
    return m


def bottle(liquid, name, lit=False):
    """A tall bottle with a paper label, corked; lit, a rag burns in its neck (the molotov)."""
    m = Mesh(f"icon {name}")
    m.tube([(0, 0, 0), (0, 0, 0.5)], [0.22, 0.22], liquid, sides=10, shade=1.05)
    m.tube([(0, 0, 0.5), (0, 0, 0.66), (0, 0, 0.92)], [0.22, 0.09, 0.08], "water_pale", sides=10, shade=1.1)
    m.tube([(0, 0, 0.18), (0, 0, 0.34)], 0.23, "paper", sides=10)
    if not lit:
        m.tube([(0, 0, 0.9), (0, 0, 1.02)], [0.09, 0.08], "oak_pale", sides=8)
        return m
    m.tube([(0, 0, 0.88), (0.04, 0, 1.02), (0.12, 0, 1.1)], [0.06, 0.05, 0.03], "linen", sides=5)
    m.ball((0.13, 0, 1.14), (0.08, 0.06, 0.13), "flame", detail=1, kind="glow")
    return m


def smoke_bomb():
    m = Mesh("icon smoke bomb")
    m.ball((0, 0, 0.34), (0.38, 0.38, 0.34), "soot", detail=2, rough=0.04)
    m.tube([(0, 0, 0.6), (0.08, 0, 0.8), (0.2, 0, 0.88)], [0.05, 0.035, 0.02], "linen", sides=4)
    m.ball((0.21, 0, 0.9), 0.05, "ember", detail=0, kind="glow")
    m.beam((-0.37, 0.05, 0.3), (0.37, 0.05, 0.36), 0.05, "iron")
    return m


def fire_oil():
    m = Mesh("icon fire oil")
    m.ball((0, 0, 0.3), (0.34, 0.3, 0.3), "leather", detail=2, shade=0.9)
    m.tube([(0, 0, 0.5), (0, 0, 0.8)], [0.1, 0.07], "leather_dark", sides=8)
    m.tube([(0, 0, 0.78), (0.02, 0, 0.98), (0.1, 0, 1.08)], [0.05, 0.04, 0.02], "linen", sides=4)
    m.ball((0.11, 0, 1.1), (0.07, 0.05, 0.12), "flame", detail=1, kind="glow")
    m.beam((-0.33, 0.1, 0.2), (0.33, 0.1, 0.2), 0.04, "iron")
    return m


def helm():
    m = Mesh("icon helm")
    m.ball((0, 0, 0.42), (0.5, 0.5, 0.46), "iron", detail=2, shade=0.85)
    m.tube([(0, 0, 0.18), (0, 0, 0.26)], [0.62, 0.6], "iron_bright", sides=14)
    m.box((0, 0.5, 0.36), (0.1, 0.06, 0.4), "iron_bright", bevel=0.01)
    m.beam((0, -0.45, 0.88), (0, 0.45, 0.88), 0.05, "iron_bright")
    return m


def mail():
    m = Mesh("icon mail")
    m.box((0, 0, 0.55), (0.8, 0.46, 0.9), "iron", bevel=0.1, taper=0.85, shade=0.85)
    for sx in (-1, 1):
        m.ball((sx * 0.5, 0, 0.9), (0.22, 0.24, 0.2), "iron_bright", detail=1, shade=0.8)
    m.box((0, 0, 0.35), (0.84, 0.5, 0.1), "leather_dark", bevel=0.02)
    for z in (0.5, 0.65, 0.8):
        m.box((0, 0.24, z), (0.7, 0.02, 0.03), "iron_bright", bevel=0.005)
    m.box((0, 0, 0.1), (0.7, 0.42, 0.22), "iron", bevel=0.04, shade=0.75)
    return m


def shield():
    """Round, seen face on: planks, an iron rim and boss."""
    m = Mesh("icon shield")
    m.ball((0, 0, 0.1), (0.78, 0.78, 0.09), "oak", detail=2)
    for x in (-0.4, -0.13, 0.13, 0.4):
        m.beam((x, -0.6 * math.cos(x * 1.6), 0.18), (x, 0.6 * math.cos(x * 1.6), 0.18), 0.03, "oak_dark")
    m.tube([(0, 0, 0.12), (0, 0, 0.16)], [0.8, 0.8], "iron", sides=18)
    m.ball((0, 0, 0.2), (0.2, 0.2, 0.12), "iron_bright", detail=1)
    return m


def dummy_icon():
    m = Mesh("icon dummy")
    m.tube([(0, 0, 0), (0, 0, 1.2)], [0.06, 0.05], "oak_dark", sides=6)
    m.beam((-0.4, 0, 0.9), (0.4, 0, 0.9), 0.05, "oak_dark")
    m.ball((0, 0, 0.75), (0.24, 0.16, 0.32), "thatch", detail=1)
    m.ball((0, 0, 1.28), (0.15, 0.14, 0.17), "linen", detail=1)
    m.box((0, 0.02, 0.9), (0.6, 0.24, 0.05), "cloth_grey", bevel=0.01)
    return m


def cloak():
    """A deer pelt cut and folded as a mantle, fur turned to the collar."""
    m = Mesh("icon cloak")
    m.ball((0, 0, 0.1), (0.8, 0.55, 0.09), "oak", detail=2, rough=0.04)
    m.ball((0, 0, 0.2), (0.6, 0.4, 0.07), "oak_pale", detail=2, rough=0.04, shade=0.9)
    m.tube([(-0.5, 0.0, 0.26), (-0.2, -0.12, 0.3), (0.2, -0.12, 0.3), (0.5, 0.0, 0.26)], [0.1, 0.12, 0.12, 0.1], "fur_light", sides=6)
    m.ball((0, 0.12, 0.3), (0.07, 0.04, 0.05), "brass", detail=1)
    return m


def satchel():
    m = Mesh("icon satchel")
    m.box((0, 0, 0.34), (0.74, 0.3, 0.55), "leather", bevel=0.07, taper=0.9)
    m.box((0, 0.02, 0.56), (0.78, 0.34, 0.22), "leather_dark", bevel=0.05)
    m.box((0, 0.2, 0.5), (0.1, 0.04, 0.16), "brass", bevel=0.01)
    m.tube([(-0.3, 0, 0.6), (-0.4, 0, 1.0), (0, 0, 1.15), (0.4, 0, 1.0), (0.3, 0, 0.6)], 0.03, "leather_dark", sides=4)
    return m
