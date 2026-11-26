"""r2-woodcraft: icons of what the carving knife makes, and of the hunter's boots that go into the wolf boots, in the icon
family's light (icons.py lays them out)."""

import math

from .geom import Mesh, rot_y, rot_z


def acorn_bomb():
    """A fat acorn in its cup, bound with cord, a short fuse smouldering from the cap."""
    m = Mesh("icon acorn bomb")
    m.ball((0, 0, 0.36), (0.36, 0.34, 0.38), "leather", detail=2, rough=0.03)
    m.ball((0, 0, 0.62), (0.34, 0.32, 0.12), "leather_dark", detail=1, rough=0.05)
    for z in (0.3, 0.44):
        m.tube([(0, 0, z), (0, 0, z + 0.03)], 0.37, "linen", sides=12, shade=0.85)
    m.tube([(0, 0, 0.72), (0.06, 0, 0.86), (0.14, 0, 0.92)], [0.025, 0.022, 0.02], "soot", sides=4)
    m.ball((0.16, 0, 0.94), (0.05, 0.05, 0.07), "flame", detail=1, kind="glow")
    return m


def hide_drum():
    """A squat hardwood drum, stag hide stretched over its head and laced down the sides."""
    m = Mesh("icon hide drum")
    m.tube([(0, 0, 0.0), (0, 0, 0.3), (0, 0, 0.6)], [0.44, 0.48, 0.44], "oak", sides=14)
    m.ball((0, 0, 0.6), (0.45, 0.45, 0.04), "plaster", detail=2, shade=1.1)
    m.tube([(0, 0, 0.56), (0, 0, 0.62)], 0.47, "oak_dark", sides=14)
    for i in range(8):
        a = math.tau * i / 8
        top = (0.46 * math.cos(a), 0.46 * math.sin(a), 0.58)
        low = (0.47 * math.cos(a + 0.4), 0.47 * math.sin(a + 0.4), 0.06)
        m.tube([top, low], 0.012, "linen", sides=3)
    m.tube([(0.1, -0.2, 0.66), (0.5, -0.5, 0.95)], [0.03, 0.025], "oak_pale", sides=5)
    return m


def horn():
    """A curved war horn with a brass mouth and a boar-hide strap, lying on its side."""
    m = Mesh("icon horn")
    curve = [(-0.62 + 0.3 * i, 0.22 * math.sin(i * 0.9), 0.2 + 0.06 * i) for i in range(5)]
    m.tube(curve, [0.05, 0.08, 0.12, 0.17, 0.22], "bone", sides=10, shade=0.95)
    m.tube([curve[-1], (0.66, 0.36, 0.48)], [0.22, 0.25], "brass", sides=12)
    m.tube([(-0.66, 0, 0.18), (-0.58, 0.02, 0.2)], 0.05, "brass", sides=8)
    for x in (-0.3, 0.2):
        m.tube([(x, 0.0, 0.2), (x + 0.02, 0.1, 0.36)], 0.04, "bark", sides=6)
    m.tube([(-0.3, 0.0, 0.3), (-0.05, -0.32, 0.12), (0.2, 0.0, 0.34)], 0.02, "bark", sides=4)
    return m


def boots(wolf=False):
    """A pair of tall leather boots, side by side; the wolf's are cuffed in grey fur."""
    m = Mesh("icon wolf boots" if wolf else "icon boots")
    leather = "leather_dark" if wolf else "leather"
    for x in (-0.22, 0.22):
        m.tube([(x, 0.05, 0.12), (x, 0.0, 0.5), (x, 0.0, 0.78)], [0.15, 0.13, 0.15], leather, sides=10)
        m.ball((x, -0.12, 0.1), (0.15, 0.28, 0.11), leather, detail=1, shade=0.9)
        m.box((x, -0.02, 0.02), (0.3, 0.6, 0.05), "soot", bevel=0.01)
        cuff = "stone_cool" if wolf else "oak_dark"
        m.tube([(x, 0.0, 0.72), (x, 0.0, 0.84)], [0.18, 0.19], cuff, sides=10, shade=1.05)
    return m


def scale_armor():
    """A bear-hide jerkin sewn over with rows of red fish scales."""
    m = Mesh("icon scale armor")
    m.box((0, 0, 0.55), (0.8, 0.44, 0.9), "oak_dark", bevel=0.1, taper=0.85, shade=0.85)
    for sx in (-1, 1):
        m.ball((sx * 0.48, 0, 0.9), (0.22, 0.24, 0.2), "fur", detail=1, rough=0.06)
    for row, z in enumerate((0.3, 0.45, 0.6, 0.75)):
        for k in range(5):
            x = -0.28 + 0.14 * k + (0.07 if row % 2 else 0)
            m.ball((x, 0.22, z), (0.07, 0.03, 0.08), "blood", detail=0, shade=1.1)
    return m


def gambler_kit():
    """A small dice cup tipped over, two bone dice rolled out beside a coin."""
    m = Mesh("icon gambler kit")
    cup = Mesh("icon gambler kit cup")
    cup.tube([(0, 0, 0), (0, 0, 0.5)], [0.22, 0.26], "leather", sides=12)
    cup.tube([(0, 0, 0.46), (0, 0, 0.52)], 0.27, "brass", sides=12)
    m.merge(cup, move=(-0.3, 0.1, 0.22), turn=rot_z(0.4) @ rot_y(math.pi / 2))
    for (x, y), turn in (((0.18, -0.12), 0.3), ((0.42, 0.12), -0.5)):
        m.box((x, y, 0.08), (0.16, 0.16, 0.16), "bone", turn=rot_z(turn), bevel=0.03)
    m.tube([(0.1, 0.36, 0), (0.1, 0.36, 0.04)], 0.13, "brass", sides=12, shade=0.9)
    return m
