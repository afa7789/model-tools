"""Small modelled dressing for the ground."""

import math

import numpy as np

from . import parts
from .geom import Mesh


def tuft(colour, seed, blades=11, tall=0.3):
    m = Mesh(f"tuft {seed}")
    r = m.rng
    for _ in range(blades):
        a = r.uniform(0, math.tau)
        out = np.array([math.cos(a), math.sin(a), 0])
        side = np.array([-out[1], out[0], 0]) * 0.035
        base = out * r.uniform(0, 0.08)
        tip = base + out * r.uniform(0.08, 0.22) + (0, 0, tall * r.uniform(0.6, 1.1))
        m.poly([base - side, base + side, tip], colour, r.uniform(0.85, 1.1))
    return m


def fern(seed):
    m = Mesh(f"fern {seed}")
    for i in range(7):
        a = i * math.tau / 7 + m.rng.uniform(-0.3, 0.3)
        out = np.array([math.cos(a), math.sin(a), 0])
        side = np.array([-out[1], out[0], 0]) * 0.09
        mid = out * 0.25 + (0, 0, 0.22)
        tip = out * m.rng.uniform(0.4, 0.55) + (0, 0, 0.1)
        m.poly([(0, 0, 0.03), mid - side, tip, mid + side], "grass", m.rng.uniform(0.62, 0.84))
    return m


def flowers(colour, seed):
    m = tuft("grass", seed, blades=7, tall=0.22)
    for _ in range(5):
        at = (m.rng.uniform(-0.2, 0.2), m.rng.uniform(-0.2, 0.2), m.rng.uniform(0.15, 0.25))
        m.ball(at, 0.05, colour, detail=0)
    return m


def pebbles(seed, colour="stone", size=0.12, count=3):
    m = Mesh(f"pebbles {seed}")
    for _ in range(count):
        s = size * m.rng.uniform(0.6, 1.3)
        parts.rock(m, (m.rng.uniform(-0.2, 0.2), m.rng.uniform(-0.2, 0.2), s * 0.3), (s, s * 0.8, s * 0.6), colour, detail=0)
    return m


def mushrooms(seed):
    m = Mesh(f"mushrooms {seed}")
    for x, y, s in ((0, 0, 1.0), (0.16, 0.08, 0.7), (-0.05, 0.17, 0.55)):
        m.tube([(x, y, 0), (x, y, 0.17 * s)], 0.04 * s, "bone", sides=5)
        m.ball((x, y, 0.19 * s), (0.11 * s, 0.11 * s, 0.06 * s), "russet")
    return m


def fallen_log(seed):
    m = Mesh(f"log {seed}")
    parts.log(m, (-0.7, 0.1, 0.12), (0.7, -0.2, 0.14), 0.14, "bark")
    m.leaves((0.1, 0, 0.22), (0.3, 0.12, 0.05), "moss_stone", 10, 0.09)
    return m


def reeds(seed):
    m = tuft("grass_dry", seed, blades=9, tall=0.7)
    for _ in range(3):
        x, y = m.rng.uniform(-0.15, 0.15), m.rng.uniform(-0.15, 0.15)
        m.tube([(x, y, 0.55), (x, y, 0.75)], 0.045, "bark", sides=5)
    return m


def straw(seed):
    m = Mesh(f"straw {seed}")
    for _ in range(8):
        x, y, a = m.rng.uniform(-0.25, 0.25), m.rng.uniform(-0.25, 0.25), m.rng.uniform(0, math.pi)
        out = np.array([math.cos(a), math.sin(a), 0]) * 0.17
        side = np.array([-math.sin(a), math.cos(a), 0]) * 0.025
        at = np.array([x, y, 0.03])
        m.poly([at - out - side, at + out - side, at + out + side, at - out + side], "dirt", 1.22)
    return m


def kinds():
    """name: variants"""
    return {
        "grass": [tuft("grass", i, tall=0.22 + 0.05 * i) for i in range(4)],
        "dry": [tuft("grass_dry", i + 10) for i in range(3)],
        "fern": [fern(i) for i in range(3)],
        "flowers": [flowers("bone", 1), flowers("flower", 2), flowers("wheat", 3)],
        "pebbles": [pebbles(i) for i in range(4)],
        "dark_rock": [pebbles(i + 20, "ash", 0.22) for i in range(3)],
        "stepping": [pebbles(i + 30, "moss_stone", 0.3, 1) for i in range(3)],
        "mushrooms": [mushrooms(0)],
        "log": [fallen_log(0), fallen_log(1)],
        "reeds": [reeds(i) for i in range(3)],
        "wheat": [tuft("wheat", i + 40, blades=14, tall=0.42) for i in range(2)],
        "straw": [straw(i) for i in range(3)],
    }


# terrain code: (stamp, chance per square metre)
DENSITY = {
    ".": (("grass", 0.9), ("dry", 0.25), ("flowers", 0.09), ("pebbles", 0.05)),
    ",": (("grass", 0.45), ("fern", 0.2), ("dry", 0.08), ("mushrooms", 0.02), ("log", 0.008), ("pebbles", 0.03)),
    "=": (("pebbles", 0.06), ("grass", 0.05)),
    ":": (("straw", 0.025), ("pebbles", 0.04), ("grass", 0.09)),
    '"': (("wheat", 0.22), ("straw", 0.08)),
    "#": (("dark_rock", 0.07), ("pebbles", 0.08)),
    "^": (("dark_rock", 0.25),),
    "v": (("stepping", 0.22),),
    "~": (),
    "b": (),
}


def bridge(rect):
    x0, y0, x1, y1 = rect
    m = Mesh("bridge")
    count = int(round((x1 - x0) / 0.36))
    step = (x1 - x0) / count
    for i in range(count):
        x = x0 + step * i
        wonky = m.rng.uniform(-0.12, 0.12)
        shade = m.rng.uniform(0.8, 1.02)
        m.span((x, y0 - 0.05 + wonky, -0.1), (x + step - 0.035, y1 + 0.05 + wonky, 0.02), "weathered", shade=shade)
    for y in (y0 - 0.05, y1 + 0.02):
        m.span((x0, y - 0.1, 0), (x1, y + 0.1, 0.17), "oak_dark")
        for i in range(5):
            x = x0 + (x1 - x0) * i / 4
            m.box((x, y, 0.22), (0.22, 0.22, 0.44 if y < y0 else 0.3), "oak")
    return m
