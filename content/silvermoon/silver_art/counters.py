"""r2-counters: icons of the village's counters against the beast. The throwing dagger, the urn and the mob torch, in the
icon family's light (icons.py lays them out)."""

import math

from .geom import Mesh, rot_z


def throwing_dagger():
    """A slim leaf blade with no guard to speak of, a cord-wrapped grip and a ring at the pommel, lying on the diagonal."""
    m = Mesh("icon throwing dagger")
    m.poly([(0.05, -0.07, 0.1), (0.85, 0.0, 0.1), (0.05, 0.07, 0.1)], "iron_bright")
    m.poly([(0.05, 0.0, 0.11), (0.85, 0.0, 0.11), (0.05, 0.07, 0.11)], "silver", shade=0.8)
    m.box((0.0, 0, 0.1), (0.06, 0.2, 0.06), "iron", bevel=0.015)
    m.tube([(-0.03, 0, 0.1), (-0.5, 0, 0.1)], [0.05, 0.045], "leather_dark", sides=6)
    for x in (-0.12, -0.24, -0.36):
        m.tube([(x, 0, 0.1), (x - 0.03, 0, 0.1)], 0.055, "linen", sides=6)
    ring = [(-0.62 + 0.1 * math.cos(a), 0.1 * math.sin(a), 0.1) for a in (math.tau * i / 10 for i in range(11))]
    m.tube(ring, 0.022, "iron", sides=4)
    out = Mesh("icon throwing dagger leaning")
    out.merge(m, turn=rot_z(0.7))
    return out


def urn():
    """A squat clay urn with a lid, bound in a bronze band, a ward-mark glowing faint on its belly."""
    m = Mesh("icon urn")
    m.tube([(0, 0, 0.0), (0, 0, 0.2), (0, 0, 0.5), (0, 0, 0.72)], [0.28, 0.5, 0.48, 0.26], "russet", sides=12)
    m.tube([(0, 0, 0.72), (0, 0, 0.8)], [0.3, 0.3], "russet", sides=12, shade=0.85)
    m.ball((0, 0, 0.84), (0.26, 0.26, 0.08), "oak_dark", detail=1)
    m.ball((0, 0, 0.94), 0.06, "brass", detail=0)
    m.tube([(0, 0, 0.42), (0, 0, 0.48)], 0.5, "brass", sides=12, shade=0.9)
    m.ball((0.47, -0.1, 0.32), (0.03, 0.09, 0.09), "arcane", detail=1, kind="glow")
    return m


def mob_torch():
    """A thick pitch torch bound in rags and iron bands, its flame high: the torch the crowd carries out at night."""
    m = Mesh("icon mob torch")
    m.tube([(0, -0.9, 0), (0, 0.35, 0)], [0.07, 0.09], "oak_dark", sides=6)
    m.tube([(0, 0.3, 0), (0, 0.62, 0)], [0.14, 0.16], "cloth_grey", sides=8, shade=0.8)
    for y in (0.32, 0.6):
        m.tube([(0, y, 0), (0, y + 0.04, 0)], 0.17, "iron", sides=8)
    m.ball((0, 0.8, 0), (0.16, 0.26, 0.16), "flame", detail=1, kind="glow")
    m.ball((0, 0.76, 0), (0.09, 0.15, 0.09), "flame_core", detail=1, kind="glow")
    out = Mesh("icon mob torch leaning")
    out.merge(m, turn=rot_z(-0.6))
    return out
