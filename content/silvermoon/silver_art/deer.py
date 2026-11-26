"""The red deer: tawny hide gone dull, ribs and haunches sharp, antlers like old roots."""

import math

import numpy as np

from . import quad
from .geom import Mesh
from .motion import CYCLES, cycle
from .quad import Build, breath
from .rig import Pose, mirrored

SCALE = 1.0
STANCE = 0.25
RUN_FRAMES = 12

BONES = mirrored([
    ("root", None, (0, 0, 0), (0, 0, 0.15)),
    ("body", "root", (-0.5, 0, 0.98), (0.42, 0, 1.0)),
    ("neck", "body", (0.4, 0, 1.02), (0.72, 0, 1.42)),
    ("head", "neck", (0.72, 0, 1.42), (1.0, 0, 1.36)),
    ("jaw", "head", (0.88, 0, 1.34), (1.04, 0, 1.3)),
    ("ear_R", "head", (0.78, 0.07, 1.5), (0.7, 0.2, 1.58)),
    ("fore_R", "body", (0.32, 0.1, 0.98), (0.36, 0.1, 0.5)),
    ("wrist_R", "fore_R", (0.36, 0.1, 0.5), (0.34, 0.1, 0.04)),
    ("hind_R", "body", (-0.4, 0.11, 0.98), (-0.5, 0.11, 0.5)),
    ("hock_R", "hind_R", (-0.5, 0.11, 0.5), (-0.4, 0.11, 0.04)),
    ("tail", "body", (-0.54, 0, 0.98), (-0.62, 0, 0.92)),
])

LEGS = {
    "fore": (np.array([0.32, 0.98]), np.array([0.36, 0.5]), np.array([0.34, 0.04]), 1),
    "hind": (np.array([-0.4, 0.98]), np.array([-0.5, 0.5]), np.array([-0.4, 0.04]), -1),
}
BUILD = Build(LEGS, crouch=0.04, scale=SCALE, stance=STANCE, high=0.22)
FEET = (("wrist_R", (0.34, 0.1, 0.04), "fore"), ("hock_L", (-0.4, -0.11, 0.04), "hind"))


def mesh():
    m = Mesh("deer", grain=0.06)
    m.bone = "body"
    m.tube([(-0.56, 0, 0.92), (-0.4, 0, 0.99), (-0.05, 0, 1.0), (0.3, 0, 1.0), (0.46, 0, 1.0)], [0.12, 0.2, 0.21, 0.2, 0.15], "thatch", sides=10, shade=1.0)
    m.ball((0.0, 0, 0.86), (0.4, 0.17, 0.1), "plaster", shade=0.8)
    for s in (-1, 1):
        for i in range(5):
            x = -0.06 + 0.1 * i
            m.tube([(x, s * 0.2, 1.05), (x + 0.04, s * 0.225, 0.95), (x + 0.1, s * 0.17, 0.82)], [0.012, 0.015, 0.004], "oak_dark", sides=4, shade=0.8)
        m.tube([(-0.2, s * 0.2, 1.0), (-0.12, s * 0.21, 0.9), (-0.02, s * 0.18, 0.78)], [0.006, 0.014, 0.004], "blood", sides=3)
    m.bone = "neck"
    m.tube([(0.36, 0, 1.0), (0.52, 0, 1.2), (0.7, 0, 1.4)], [0.17, 0.11, 0.075], "thatch", sides=8, shade=1.0, bones=[{"body": 0.5, "neck": 0.5}, {"neck": 1}, {"neck": 1}])
    m.tube([(0.46, 0, 1.06), (0.6, 0, 1.28)], [0.09, 0.06], "oak_dark", sides=5)
    m.bone = "tail"
    m.ball((-0.57, 0, 0.94), (0.06, 0.05, 0.09), "plaster", shade=0.95)
    head(m)
    for side, s in (("L", -1), ("R", 1)):
        legs(m, side, s)
    return m


def head(m):
    m.bone = "head"
    m.tube([(0.72, 0, 1.42), (0.88, 0, 1.38), (1.0, 0, 1.34)], [0.085, 0.07, 0.04], "thatch", sides=7, shade=1.0)
    m.ball((1.01, 0, 1.335), (0.03, 0.03, 0.025), "soot", detail=0)
    m.box((0.95, 0, 1.31), (0.12, 0.06, 0.03), "plaster", bevel=0.008, shade=0.8)
    for s in (-1, 1):
        m.ball((0.88, s * 0.065, 1.425), (0.022, 0.014, 0.02), "soot", detail=0)
        bone = "ear_R" if s == 1 else "ear_L"
        m.bone = bone
        m.tube([(0.78, s * 0.07, 1.48), (0.74, s * 0.14, 1.56), (0.68, s * 0.22, 1.6)], [0.035, 0.04, 0.012], "oak_dark", sides=5)
        m.bone = "head"
        antler(m, s)


def antler(m, s):
    """A main beam sweeping back and up, with a brow tine and two more: old, uneven, bone-grey."""
    beam = [(0.8, s * 0.07, 1.52), (0.74, s * 0.12, 1.72), (0.62, s * 0.14, 1.92), (0.5, s * 0.12, 2.1)]
    m.tube(beam, [0.026, 0.022, 0.018, 0.008], "bone", sides=5, shade=0.8)
    for at, to, r in ((1, (0.92, s * 0.15, 1.78), 0.014), (2, (0.74, s * 0.2, 2.1), 0.013), (3, (0.38, s * 0.2, 2.2), 0.01)):
        start = np.array(beam[at])
        m.tube([start, (start + np.array(to)) / 2, np.array(to)], [r, r * 0.8, 0.004], "bone", sides=4, shade=0.75)


def legs(m, side, s):
    for upper, lower, x, knee, paw in (("fore", "wrist", 0.32, 0.36, 0.34), ("hind", "hock", -0.4, -0.5, -0.4)):
        a, b = f"{upper}_{side}", f"{lower}_{side}"
        y = 0.1 if upper == "fore" else 0.11
        pts = [(x, s * y, 0.96), (knee, s * y, 0.5), (paw, s * y, 0.07)]
        radii = [0.1, 0.045, 0.03] if upper == "hind" else [0.09, 0.04, 0.028]
        m.tube(pts, radii, "thatch", sides=6, shade=0.95, bones=[{a: 1}, {a: 0.4, b: 0.6}, {b: 1}])
        m.bone = b
        m.tube([(paw, s * y, 0.1), (paw + 0.015, s * y, 0.03)], [0.034, 0.03], "soot", sides=5)
        m.tube([(knee, s * y, 0.56), (paw, s * y, 0.3)], [0.034, 0.026], "oak_dark", sides=5, shade=1.0)


def idle(frame, frames=4):
    w = breath(frame, frames)
    p = Pose()
    p.turn("neck", y=-0.06 + 0.03 * w).turn("head", y=0.04 * w).turn("ear_R", y=0.15 * w).turn("ear_L", y=-0.1 * w).turn("tail", y=0.15 * w)
    p.swell("body", z=1 + 0.01 * w)
    return p


def walk(frame, frames=24):
    a = cycle(frame, frames)
    p = quad.stride(BUILD, CYCLES["deer"], frame, frames)
    p.turn("neck", y=-0.1 + 0.07 * math.sin(a)).turn("head", y=0.08 - 0.05 * math.sin(a)).turn("tail", y=0.2)
    return p


def run(frame, frames=RUN_FRAMES):
    a = cycle(frame, frames)
    p = quad.stride(BUILD, CYCLES["deer_run"], frame, frames, high=0.3)
    p.turn("neck", y=-0.35 + 0.05 * math.sin(2 * a)).turn("head", y=0.25).turn("ear_R", y=0.4).turn("ear_L", y=0.4).turn("tail", y=-0.6)
    return p


def eat(frame, frames=6):
    a = cycle(frame, frames)
    p = Pose()
    p.turn("body", y=0.05).turn("neck", y=1.0 + 0.06 * math.sin(a)).turn("head", y=0.35).turn("jaw", y=0.3 * (0.5 + 0.5 * math.sin(2 * a)))
    p.turn("ear_R", y=0.1 * math.sin(a)).turn("ear_L", y=-0.12 * math.sin(a)).turn("tail", y=0.1)
    return p


def die(frame, frames=5):
    return quad.lie(frame, frames)


CLIPS = (("idle", 4, 4, idle), ("walk", 24, 30, walk), ("run", RUN_FRAMES, 30, run), ("eat", 6, 6, eat), ("die", 5, 8, die))
