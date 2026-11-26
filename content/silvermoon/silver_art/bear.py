"""The giant bear of the far lair: a hump of old fur on legs like posts, claws yellowed, one ear gone."""

import math
from types import SimpleNamespace

import numpy as np

from . import quad
from .geom import Mesh
from .motion import CYCLES, cycle
from .quad import Build, breath
from .rig import Pose, mirrored

SCALE = 1.5
STANCE = 0.25
RUN_FRAMES = 12

BONES = mirrored([
    ("root", None, (0, 0, 0), (0, 0, 0.1)),
    ("body", "root", (-0.5, 0, 0.76), (0.42, 0, 0.8)),
    ("neck", "body", (0.4, 0, 0.86), (0.66, 0, 0.98)),
    ("head", "neck", (0.66, 0, 0.98), (0.98, 0, 0.86)),
    ("jaw", "head", (0.86, 0, 0.84), (1.0, 0, 0.78)),
    ("ear_R", "head", (0.74, 0.1, 1.08), (0.7, 0.14, 1.16)),
    ("fore_R", "body", (0.34, 0.16, 0.74), (0.4, 0.16, 0.38)),
    ("wrist_R", "fore_R", (0.4, 0.16, 0.38), (0.4, 0.16, 0.04)),
    ("hind_R", "body", (-0.42, 0.17, 0.74), (-0.5, 0.17, 0.38)),
    ("hock_R", "hind_R", (-0.5, 0.17, 0.38), (-0.4, 0.17, 0.04)),
    ("tail", "body", (-0.56, 0, 0.74), (-0.62, 0, 0.7)),
])

LEGS = {
    "fore": (np.array([0.34, 0.74]), np.array([0.4, 0.38]), np.array([0.4, 0.04]), 1),
    "hind": (np.array([-0.42, 0.74]), np.array([-0.5, 0.38]), np.array([-0.4, 0.04]), -1),
}
FEET = (("wrist_R", (0.4, 0.16, 0.04), "fore"), ("hock_L", (-0.4, -0.17, 0.04), "hind"))
BUILD = Build(LEGS, crouch=0.04, scale=SCALE, stance=STANCE, high=0.1)


def mesh():
    m = Mesh("giant bear", grain=0.07)
    m.bone = "body"
    m.tube([(-0.58, 0, 0.7), (-0.4, 0, 0.76), (0.0, 0, 0.8), (0.34, 0, 0.88), (0.5, 0, 0.84)], [0.15, 0.27, 0.29, 0.3, 0.22], "oak_dark", sides=10, shade=0.85)
    m.ball((0.3, 0, 0.98), (0.3, 0.22, 0.17), "soot", shade=0.9)
    m.ball((0.1, 0, 0.62), (0.45, 0.2, 0.12), "weathered", shade=0.7)
    for s in (-1, 1):
        for i in range(6):
            x = -0.3 + 0.12 * i
            m.tube([(x, s * 0.26, 0.96), (x + 0.03, s * 0.32, 0.8), (x + 0.05, s * 0.22, 0.6)], [0.015, 0.02, 0.004], "soot", sides=4, shade=0.8)
        m.tube([(-0.05, s * 0.3, 0.9), (0.08, s * 0.33, 0.76), (0.18, s * 0.29, 0.6)], [0.008, 0.013, 0.004], "blood", sides=3)
        m.tube([(0.1, s * 0.31, 0.92), (0.2, s * 0.335, 0.78), (0.28, s * 0.3, 0.64)], [0.007, 0.012, 0.003], "bone", sides=3)
    m.bone = "neck"
    m.tube([(0.38, 0, 0.88), (0.54, 0, 0.98), (0.68, 0, 0.98)], [0.26, 0.22, 0.17], "oak_dark", sides=9, bones=[{"body": 0.5, "neck": 0.5}, {"neck": 1}, {"neck": 1}])
    m.bone = "tail"
    m.ball((-0.6, 0, 0.74), (0.07, 0.06, 0.07), "oak_dark")
    head(m)
    for side, s in (("L", -1), ("R", 1)):
        legs(m, side, s)
    return m


def head(m):
    m.bone = "head"
    m.ball((0.8, 0, 0.98), (0.2, 0.17, 0.16), "oak_dark", detail=2)
    m.ball((0.99, 0, 0.88), (0.14, 0.09, 0.075), "weathered", detail=1)
    m.ball((1.1, 0, 0.9), 0.04, "soot", detail=0)
    for s in (-1, 1):
        m.ball((0.9, s * 0.1, 1.03), (0.022, 0.014, 0.018), "ember", detail=0, kind="glow")
        m.bone = "ear_R" if s == 1 else "ear_L"
        if s == 1:
            m.ball((0.72, 0.13, 1.1), (0.06, 0.04, 0.06), "oak_dark", detail=1)
        else:
            m.tube([(0.72, -0.12, 1.08), (0.7, -0.14, 1.12)], [0.03, 0.01], "blood", sides=3)
        m.bone = "head"
    m.bone = "jaw"
    m.box((0.98, 0, 0.8), (0.16, 0.07, 0.03), "bone", bevel=0.01, shade=0.8)
    for s in (-1, 1):
        m.tube([(1.04, s * 0.04, 0.84), (1.04, s * 0.04, 0.9)], [0.012, 0.002], "bone", sides=3)
        m.tube([(1.04, s * 0.04, 0.8), (1.04, s * 0.04, 0.74)], [0.012, 0.002], "bone", sides=3)


def legs(m, side, s):
    for upper, lower, x, knee, paw in (("fore", "wrist", 0.34, 0.4, 0.4), ("hind", "hock", -0.42, -0.5, -0.4)):
        a, b = f"{upper}_{side}", f"{lower}_{side}"
        y = 0.16 if upper == "fore" else 0.17
        pts = [(x, s * y, 0.74), (knee, s * y, 0.38), (paw, s * y, 0.07)]
        m.tube(pts, [0.16, 0.1, 0.085], "oak_dark", sides=7, bones=[{a: 1}, {a: 0.4, b: 0.6}, {b: 1}])
        m.bone = b
        m.ball((paw + 0.05, s * y, 0.05), (0.12, 0.09, 0.05), "soot", detail=1)
        for c in (-1, 0, 1):
            m.tube([(paw + 0.13, s * y + c * 0.04, 0.05), (paw + 0.22, s * y + c * 0.045, 0.03)], [0.014, 0.003], "bone", sides=3)
        m.bone = "body"


def idle(frame, frames=4):
    w = breath(frame, frames)
    p = Pose()
    p.turn("neck", y=0.1 + 0.05 * w).turn("head", y=0.12 * w).turn("tail", y=0.1 * w)
    p.swell("body", z=1 + 0.015 * w)
    return p


def walk(frame, frames=24):
    a = cycle(frame, frames)
    p = quad.stride(BUILD, CYCLES["giant_bear"], frame, frames)
    p.turn("neck", y=0.1 + 0.06 * math.sin(a)).turn("head", y=0.15 - 0.08 * math.sin(a)).turn("body", z=0.04 * math.sin(a))
    return p


def run(frame, frames=RUN_FRAMES):
    a = cycle(frame, frames)
    p = quad.stride(BUILD, CYCLES["giant_bear_run"], frame, frames, high=0.15)
    p.turn("neck", y=-0.2 + 0.05 * math.sin(2 * a)).turn("head", y=0.2).turn("ear_R", y=0.3)
    return p


def attack(frame, frames=5):
    """Rears and swings both forepaws down."""
    k = frame / max(frames - 1, 1)
    rear = math.sin(math.pi * min(k * 1.1, 1))
    p = Pose()
    p.turn("body", y=-0.35 * rear).turn("neck", y=-0.2 * rear).turn("jaw", y=0.8 * rear)
    p.turn("fore_R", y=-1.0 * rear).turn("fore_L", y=-0.9 * rear).turn("wrist_R", y=0.4 * rear).turn("wrist_L", y=0.4 * rear)
    return p


def die(frame, frames=5):
    return quad.lie(frame, frames, fall=1.4)


CLIPS = (("idle", 4, 4, idle), ("walk", 24, 30, walk), ("run", RUN_FRAMES, 30, run), ("attack", 5, 14, attack), ("die", 5, 8, die))
BEAR = SimpleNamespace(BONES=BONES, mesh=mesh, CLIPS=CLIPS, FEET=FEET, walk=walk, run=run, STANCE=STANCE, RUN_FRAMES=RUN_FRAMES, SCALE=SCALE)
