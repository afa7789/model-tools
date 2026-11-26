"""The grey wolf and the giant wolf of the lairs: one skeleton, two bodies. The giant is old, huge and scarred."""

import math
from types import SimpleNamespace

import numpy as np

from . import quad
from .geom import Mesh
from .motion import CYCLES, cycle
from .quad import Build, breath
from .rig import Pose, mirrored

STANCE = 0.25
RUN_FRAMES = 12

BONES = mirrored([
    ("root", None, (0, 0, 0), (0, 0, 0.1)),
    ("body", "root", (-0.46, 0, 0.64), (0.4, 0, 0.68)),
    ("neck", "body", (0.38, 0, 0.7), (0.7, 0, 0.88)),
    ("head", "neck", (0.7, 0, 0.88), (1.0, 0, 0.82)),
    ("jaw", "head", (0.88, 0, 0.8), (1.04, 0, 0.76)),
    ("ear_R", "head", (0.8, 0.07, 0.96), (0.76, 0.1, 1.08)),
    ("fore_R", "body", (0.3, 0.1, 0.62), (0.34, 0.1, 0.32)),
    ("wrist_R", "fore_R", (0.34, 0.1, 0.32), (0.34, 0.1, 0.04)),
    ("hind_R", "body", (-0.38, 0.11, 0.62), (-0.48, 0.11, 0.32)),
    ("hock_R", "hind_R", (-0.48, 0.11, 0.32), (-0.36, 0.11, 0.04)),
    ("tail", "body", (-0.5, 0, 0.66), (-0.8, 0, 0.5)),
])

LEGS = {
    "fore": (np.array([0.3, 0.62]), np.array([0.34, 0.32]), np.array([0.34, 0.04]), 1),
    "hind": (np.array([-0.38, 0.62]), np.array([-0.48, 0.32]), np.array([-0.36, 0.04]), -1),
}
FEET = (("wrist_R", (0.34, 0.1, 0.04), "fore"), ("hock_L", (-0.36, -0.11, 0.04), "hind"))


def mesh(giant):
    m = Mesh("giant wolf" if giant else "wolf", grain=0.06)
    coat, saddle, mane = ("stone_cool", "soot", "ash") if giant else ("ash", "weathered", "stone_cool")
    m.bone = "body"
    m.tube([(-0.5, 0, 0.6), (-0.35, 0, 0.64), (0.0, 0, 0.66), (0.3, 0, 0.68), (0.46, 0, 0.7)], [0.1, 0.19, 0.21, 0.22, 0.15], coat, sides=9)
    m.ball((0.28, 0, 0.55), (0.22, 0.15, 0.17), "bone", shade=0.8)
    m.ball((0.0, 0, 0.78), (0.5, 0.15, 0.1), saddle, shade=0.85)
    for s in (-1, 1):
        for i in range(5):
            x = -0.15 + 0.1 * i
            m.tube([(x, s * 0.17, 0.74), (x + 0.03, s * 0.2, 0.62), (x + 0.05, s * 0.14, 0.5)], [0.012, 0.015, 0.003], saddle, sides=4, shade=0.8)
    if giant:
        scars(m)
    m.bone = "neck"
    m.tube([(0.36, 0, 0.7), (0.54, 0, 0.82), (0.7, 0, 0.88)], [0.19, 0.15, 0.115], mane, sides=8, bones=[{"body": 0.5, "neck": 0.5}, {"neck": 1}, {"neck": 1}])
    m.bone = "tail"
    m.tube([(-0.5, 0, 0.66), (-0.66, 0, 0.58), (-0.82, 0, 0.44)], [0.06, 0.07, 0.03], coat, sides=6)
    head(m, giant, coat)
    for side, s in (("L", -1), ("R", 1)):
        legs(m, side, s, coat, giant)
    return m


def scars(m):
    """Old slashes across the flank and a torn ear: the lair's keeper has fought everything."""
    m.bone = "body"
    for s in (-1, 1):
        for i, (x, z) in enumerate(((-0.1, 0.78), (0.08, 0.76), (0.22, 0.72))):
            m.tube([(x, s * 0.2, z), (x + 0.1, s * 0.225, z - 0.12), (x + 0.2, s * 0.19, z - 0.26)], [0.006, 0.011, 0.003], "blood", sides=3)
            m.tube([(x + 0.02, s * 0.2, z), (x + 0.12, s * 0.225, z - 0.12)], [0.004, 0.008], "bone", sides=3, shade=0.9)


def head(m, giant, coat):
    m.bone = "head"
    m.ball((0.84, 0, 0.88), (0.15, 0.12, 0.12), coat, detail=2)
    m.box((0.98, 0, 0.82), (0.2, 0.085, 0.075), "bone", bevel=0.015, shade=0.85)
    m.ball((1.09, 0, 0.83), 0.03, "soot", detail=0)
    eye, kind = ("ember", "glow") if giant else ("soot", "lit")
    for s in (-1, 1):
        m.ball((0.92, s * 0.075, 0.91), (0.025, 0.014, 0.02), eye, detail=0, kind=kind)
        m.bone = "ear_R" if s == 1 else "ear_L"
        torn = giant and s == -1
        m.tube([(0.8, s * 0.07, 0.95), (0.77, s * 0.1, 1.06 - (0.06 if torn else 0))], [0.045, 0.008], "ash", sides=4)
        m.bone = "head"
    fangs(m, giant)


def fangs(m, giant):
    m.bone = "jaw"
    m.box((0.97, 0, 0.75), (0.18, 0.06, 0.03), "bone", bevel=0.01, shade=0.8)
    reach = 0.07 if giant else 0.04
    for x in (0.93, 1.03):
        for s in (-1, 1):
            m.tube([(x, s * 0.04, 0.79), (x, s * 0.04, 0.79 + reach)], [0.012, 0.002], "bone", sides=3)
    lower = 0.08 if giant else 0.02
    for x in (0.95, 1.04):
        for s in (-1, 1):
            m.tube([(x, s * 0.045, 0.77), (x, s * 0.045, 0.77 - lower)], [0.012, 0.002], "bone", sides=3)


def legs(m, side, s, coat, giant):
    for upper, lower, x, knee, paw in (("fore", "wrist", 0.3, 0.34, 0.34), ("hind", "hock", -0.38, -0.48, -0.36)):
        a, b = f"{upper}_{side}", f"{lower}_{side}"
        y = 0.1 if upper == "fore" else 0.11
        pts = [(x, s * y, 0.6), (knee, s * y, 0.32), (paw, s * y, 0.06)]
        radii = [0.1, 0.045, 0.035] if upper == "hind" else [0.09, 0.04, 0.034]
        m.tube(pts, radii, coat, sides=6, bones=[{a: 1}, {a: 0.4, b: 0.6}, {b: 1}])
        m.bone = b
        m.ball((paw + 0.03, s * y, 0.04), (0.08, 0.05, 0.04), "soot", detail=1)
        if giant:
            for c in (-1, 0, 1):
                m.tube([(paw + 0.09, s * y + c * 0.025, 0.04), (paw + 0.15, s * y + c * 0.03, 0.025)], [0.01, 0.002], "bone", sides=3)
        m.bone = "body"


def pace(name):
    def walk(frame, frames=24):
        a = cycle(frame, frames)
        p = quad.stride(BUILD[name], CYCLES[name], frame, frames)
        p.turn("neck", y=-0.05 + 0.05 * math.sin(a)).turn("head", y=0.12 - 0.04 * math.sin(a)).turn("tail", y=0.2)
        return p

    def run(frame, frames=RUN_FRAMES):
        a = cycle(frame, frames)
        p = quad.stride(BUILD[name], CYCLES[f"{name}_run"], frame, frames, high=0.2)
        p.turn("neck", y=-0.4 + 0.05 * math.sin(2 * a)).turn("head", y=0.25).turn("ear_R", y=0.5).turn("ear_L", y=0.5).turn("tail", y=-0.4)
        return p

    return walk, run


def idle(frame, frames=4):
    w = breath(frame, frames)
    p = Pose()
    p.turn("neck", y=0.05 + 0.03 * w).turn("head", y=0.04 * w).turn("tail", y=0.25 + 0.1 * w).turn("ear_R", y=0.1 * w).turn("ear_L", y=-0.1 * w)
    p.swell("body", z=1 + 0.012 * w)
    return p


def attack(frame, frames=5):
    """A lunge: the head drops and the jaws open, then snap shut."""
    k = frame / max(frames - 1, 1)
    bite = math.sin(math.pi * min(k * 1.2, 1))
    p = Pose()
    p.turn("body", y=-0.1 * bite).turn("neck", y=-0.35 * bite).turn("head", y=0.15 * bite).turn("jaw", y=1.0 * bite if k < 0.6 else 0.1)
    return p


def die(frame, frames=5):
    return quad.lie(frame, frames)


BUILD = {
    "wolf": Build(LEGS, crouch=0.04, scale=1.1, stance=STANCE, high=0.14),
    "giant_wolf": Build(LEGS, crouch=0.04, scale=1.9, stance=STANCE, high=0.14),
}


def variant(name, giant, scale):
    walk, run = pace(name)
    clips = (("idle", 4, 4, idle), ("walk", 24, 30, walk), ("run", RUN_FRAMES, 30, run), ("attack", 5, 14, attack), ("die", 5, 8, die))
    return SimpleNamespace(BONES=BONES, mesh=lambda: mesh(giant), CLIPS=clips, FEET=FEET, walk=walk, run=run, STANCE=STANCE, RUN_FRAMES=RUN_FRAMES, SCALE=scale)


WOLF = variant("wolf", False, 1.1)
GIANT = variant("giant_wolf", True, 1.9)
