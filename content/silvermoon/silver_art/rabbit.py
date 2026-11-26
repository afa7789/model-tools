"""The wild rabbit: lean, scarred, grey-brown. Ears torn, ribs showing; nothing of a pet about it."""

import math

import numpy as np

from . import quad
from .geom import Mesh
from .motion import CYCLES, cycle
from .quad import Build, breath
from .rig import Pose, mirrored

# Drawn a little over life size so it still reads at 40 pixels to the metre.
SCALE = 1.6
STANCE = 0.25
RUN_FRAMES = 12

BONES = mirrored([
    ("root", None, (0, 0, 0), (0, 0, 0.06)),
    ("body", "root", (-0.22, 0, 0.2), (0.12, 0, 0.22)),
    ("head", "body", (0.14, 0, 0.24), (0.3, 0, 0.27)),
    ("jaw", "head", (0.26, 0, 0.25), (0.34, 0, 0.24)),
    ("ear_R", "head", (0.2, 0.035, 0.3), (0.1, 0.055, 0.5)),
    ("fore_R", "body", (0.1, 0.055, 0.23), (0.12, 0.06, 0.12)),
    ("wrist_R", "fore_R", (0.12, 0.06, 0.12), (0.13, 0.06, 0.012)),
    ("hind_R", "body", (-0.14, 0.08, 0.23), (-0.2, 0.085, 0.12)),
    ("hock_R", "hind_R", (-0.2, 0.085, 0.12), (-0.12, 0.085, 0.012)),
    ("tail", "body", (-0.25, 0, 0.21), (-0.3, 0, 0.24)),
])

LEGS = {
    "fore": (np.array([0.1, 0.23]), np.array([0.12, 0.12]), np.array([0.13, 0.012]), 1),
    "hind": (np.array([-0.14, 0.23]), np.array([-0.2, 0.12]), np.array([-0.12, 0.012]), -1),
}
BUILD = Build(LEGS, crouch=0.02, scale=SCALE, stance=STANCE, high=0.07)
# One foot of each pair at rest, for the footing check: bone, and where its sole is.
FEET = (("wrist_R", (0.13, 0.06, 0.012), "fore"), ("hock_L", (-0.12, -0.085, 0.012), "hind"))


def mesh():
    m = Mesh("rabbit", grain=0.07)
    m.bone = "body"
    m.tube([(-0.25, 0, 0.2), (-0.17, 0, 0.225), (0.0, 0, 0.225), (0.12, 0, 0.225), (0.18, 0, 0.235)], [0.065, 0.11, 0.105, 0.095, 0.065], "weathered", sides=8, shade=0.8)
    m.ball((0.0, 0, 0.15), (0.15, 0.075, 0.055), "plaster", shade=0.85)
    for i in range(4):
        x = -0.02 + 0.045 * i
        m.tube([(x, 0.085, 0.24), (x + 0.015, 0.1, 0.19), (x + 0.035, 0.07, 0.15)], [0.012, 0.013, 0.003], "ash", sides=4, shade=0.9)
    m.tube([(-0.08, 0.1, 0.27), (-0.03, 0.105, 0.2), (0.02, 0.08, 0.14)], [0.004, 0.012, 0.003], "blood", sides=3)
    m.bone = "tail"
    m.ball((-0.27, 0, 0.22), (0.035, 0.03, 0.035), "plaster")
    head(m)
    for side, s in (("L", -1), ("R", 1)):
        legs(m, side, s)
    return m


def head(m):
    m.bone = "head"
    m.ball((0.23, 0, 0.265), (0.085, 0.062, 0.066), "weathered", detail=2)
    m.tube([(0.27, 0, 0.268), (0.35, 0, 0.248)], [0.046, 0.026], "weathered", sides=6)
    m.ball((0.355, 0, 0.248), 0.014, "soot", detail=0)
    for s in (-1, 1):
        m.ball((0.265, s * 0.052, 0.292), (0.016, 0.011, 0.014), "soot", detail=0)
    for s, top, torn in ((1, 0.5, False), (-1, 0.43, True)):
        m.bone = "ear_R" if s == 1 else "ear_L"
        m.tube([(0.2, s * 0.035, 0.3), (0.16, s * 0.05, 0.4), (0.1, s * 0.055, top)], [0.03, 0.033, 0.012], "ash", sides=5)
        m.tube([(0.2, s * 0.032, 0.31), (0.16, s * 0.044, 0.4), (0.12, s * 0.05, top - 0.02)], [0.016, 0.018, 0.005], "plaster", sides=4, shade=0.8)
        if torn:
            m.ball((0.1, s * 0.055, top), (0.01, 0.01, 0.012), "blood", detail=0)
    m.bone = "jaw"
    m.box((0.315, 0, 0.234), (0.07, 0.04, 0.014), "plaster", shade=0.8, bevel=0.005)


def legs(m, side, s):
    for upper, lower, x, knee, paw in (("fore", "wrist", 0.1, 0.12, 0.13), ("hind", "hock", -0.14, -0.2, -0.12)):
        a, b = f"{upper}_{side}", f"{lower}_{side}"
        y = 0.06 if upper == "fore" else 0.085
        pts = [(x, s * y, 0.22), (knee, s * (y + 0.005), 0.12), (paw, s * (y + 0.005), 0.02)]
        radii = [0.05, 0.03, 0.022] if upper == "hind" else [0.034, 0.024, 0.018]
        m.tube(pts, radii, "weathered", sides=6, bones=[{a: 1}, {a: 0.4, b: 0.6}, {b: 1}])
        m.bone = b
        m.ball((paw + 0.02, s * (y + 0.005), 0.014), (0.05, 0.022, 0.014), "ash")
    m.bone = "hind_" + side
    m.ball((-0.15, s * 0.085, 0.2), (0.095, 0.055, 0.1), "weathered", shade=0.95)


def idle(frame, frames=4):
    w = breath(frame, frames)
    p = Pose()
    p.turn("head", y=-0.08 + 0.04 * w).turn("ear_R", y=0.12 * w, z=0.1).turn("ear_L", y=-0.1 * w, z=-0.1).turn("tail", y=0.1 * w)
    p.swell("body", z=1 + 0.012 * w)
    return p


def walk(frame, frames=24):
    a = cycle(frame, frames)
    p = quad.stride(BUILD, CYCLES["rabbit"], frame, frames)
    p.turn("head", y=0.05 + 0.04 * math.sin(2 * a)).turn("ear_R", y=0.15).turn("ear_L", y=0.2).turn("tail", y=0.2)
    return p


def run(frame, frames=RUN_FRAMES):
    a = cycle(frame, frames)
    p = quad.stride(BUILD, CYCLES["rabbit_run"], frame, frames, high=0.09)
    p.turn("body", y=0.05 * math.sin(2 * a)).turn("head", y=-0.12).turn("ear_R", y=0.7).turn("ear_L", y=0.75).turn("tail", y=0.5)
    return p


def eat(frame, frames=6):
    a = cycle(frame, frames)
    p = Pose()
    p.turn("body", y=0.1).turn("head", y=0.55 + 0.12 * math.sin(a)).turn("jaw", y=0.35 * (0.5 + 0.5 * math.sin(2 * a)))
    p.turn("ear_R", y=0.2, z=0.08 * math.sin(a)).turn("ear_L", y=0.3, z=-0.06 * math.sin(a)).turn("tail", y=0.1)
    return p


def die(frame, frames=5):
    return quad.lie(frame, frames)


CLIPS = (("idle", 4, 4, idle), ("walk", 24, 30, walk), ("run", RUN_FRAMES, 30, run), ("eat", 6, 6, eat), ("die", 5, 8, die))
