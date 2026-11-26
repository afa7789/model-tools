"""The kennel dog: floppy ears, tan coat, white bib. Never mistaken for the beast."""

import math

import numpy as np

from .geom import Mesh, rot_y
from .motion import CYCLES, WALK_FRAMES, cycle, foot_path, limb
from .rig import Pose, mirrored

BONES = mirrored([
    ("root", None, (0, 0, 0), (0, 0, 0.15)),
    ("body", "root", (-0.3, 0, 0.62), (0.3, 0, 0.64)),
    ("head", "body", (0.38, 0, 0.75), (0.75, 0, 0.92)),
    ("jaw", "head", (0.62, 0, 0.82), (0.86, 0, 0.78)),
    ("fore_R", "body", (0.3, 0.15, 0.58), (0.32, 0.16, 0.3)),
    ("wrist_R", "fore_R", (0.32, 0.16, 0.3), (0.34, 0.16, 0.04)),
    ("hind_R", "body", (-0.32, 0.15, 0.58), (-0.42, 0.16, 0.3)),
    ("hock_R", "hind_R", (-0.42, 0.16, 0.3), (-0.32, 0.16, 0.04)),
    ("tail", "body", (-0.46, 0, 0.66), (-0.72, 0, 0.9)),
])


def mesh():
    m = Mesh("hound")
    m.bone = "body"
    m.tube([(-0.52, 0, 0.6), (-0.3, 0, 0.64), (0.1, 0, 0.62), (0.36, 0, 0.66), (0.5, 0, 0.72)], [0.1, 0.22, 0.22, 0.25, 0.13], "oak_pale", sides=9)
    m.ball((0.4, 0, 0.58), (0.17, 0.17, 0.2), "bone")
    m.ball((-0.15, 0.06, 0.76), (0.22, 0.17, 0.11), "oak")
    face(m)
    for side, s in (("L", -1), ("R", 1)):
        legs(m, side, s)
        m.bone = "body"
        for i in range(4):
            x = -0.05 + 0.1 * i
            m.tube([(x, s * 0.17, 0.77), (x + 0.03, s * 0.225, 0.64), (x + 0.05, s * 0.12, 0.47)], [0.02, 0.024, 0.005], "oak", sides=4, shade=0.8)
        m.tube([(-0.3, s * 0.21, 0.72), (-0.24, s * 0.235, 0.64), (-0.14, s * 0.2, 0.55)], [0.004, 0.018, 0.004], "blood", sides=3)
    m.tube([(-0.46, 0, 0.66), (-0.62, 0, 0.76), (-0.72, 0, 0.94)], [0.06, 0.05, 0.015], "oak_pale", sides=5, bones=[{"tail": 1}] * 3)
    return m


def face(m):
    m.bone = "head"
    m.tube([(0.38, 0, 0.72), (0.55, 0, 0.86)], [0.15, 0.13], "oak_pale")
    m.tube([(0.43, 0, 0.74), (0.48, 0, 0.8)], 0.158, "leather_dark")
    for i in range(7):
        a = math.tau * i / 7
        at = np.array([0.455, math.cos(a) * 0.155, 0.77 + math.sin(a) * 0.155])
        m.tube([at, at + (0, math.cos(a) * 0.07, math.sin(a) * 0.07)], [0.025, 0.003], "iron", sides=4)
    m.ball((0.6, 0, 0.92), (0.19, 0.17, 0.17), "oak_pale", detail=2)
    m.box((0.8, 0, 0.88), (0.24, 0.17, 0.12), "bone", rot_y(0.2), bevel=0.05)
    m.ball((0.92, 0, 0.9), 0.06, "soot")
    for s in (-1, 1):
        m.ball((0.6, s * 0.18, 0.86), (0.11, 0.05, 0.16), "oak_dark")
        m.ball((0.75, s * 0.085, 0.98), 0.035, "soot", detail=0)
    m.bone = "jaw"
    m.box((0.75, 0, 0.78), (0.2, 0.12, 0.06), "oak", bevel=0.02)
    m.box((0.8, 0, 0.815), (0.13, 0.08, 0.02), "berry", bevel=0.005)


def legs(m, side, s):
    for upper, lower, x, knee, paw in (("fore", "wrist", 0.3, 0.32, 0.34), ("hind", "hock", -0.32, -0.42, -0.32)):
        a, b = f"{upper}_{side}", f"{lower}_{side}"
        pts = [(x, s * 0.15, 0.62), (knee, s * 0.16, 0.3), (paw, s * 0.16, 0.06)]
        m.tube(pts, [0.11, 0.06, 0.05], "oak_pale", sides=6, bones=[{a: 1}, {a: 0.4, b: 0.6}, {b: 1}])
        m.bone = b
        m.ball((paw + 0.03, s * 0.16, 0.045), (0.09, 0.07, 0.05), "bone")


def idle(frame, frames=4):
    w = math.sin(cycle(frame, frames))
    p = Pose()
    p.turn("head", y=0.06 * w, z=0.12 * w).turn("tail", x=0.5 * w).turn("jaw", y=0.12)
    return p


# shoulder or hip, elbow or knee, paw; and which way the middle joint bends
LEGS = {
    "fore": (np.array([0.3, 0.58]), np.array([0.32, 0.3]), np.array([0.34, 0.04]), -1),
    "hind": (np.array([-0.32, 0.58]), np.array([-0.42, 0.3]), np.array([-0.32, 0.04]), -1),
}
STANCE = 0.25
CROUCH = 0.06


def walk(frame, frames=WALK_FRAMES):
    phase = frame / frames
    a = cycle(frame, frames)
    p = Pose(move=(0, 0, -CROUCH), planted=True)
    p.turn("head", y=0.12 + 0.06 * math.sin(2 * a)).turn("tail", x=0.35 * math.sin(a), y=0.3)
    pairs = (("fore", "wrist", "R", 0.0), ("fore", "wrist", "L", 0.5), ("hind", "hock", "L", 0.0), ("hind", "hock", "R", 0.5))
    for upper, lower, side, offset in pairs:
        top, middle, end, knee = LEGS[upper]
        x, lift = foot_path((phase + offset) % 1, CYCLES["dog"] * STANCE, STANCE, 0.12)
        first, second = limb((top, middle, end), end[0] - top[0] + x, top[1] - CROUCH - end[1] - lift, knee)
        p.turn(f"{upper}_{side}", y=first).turn(f"{lower}_{side}", y=second)
    return p


def alert(frame, frames=4):
    p = Pose()
    bark = frame % 2
    p.turn("body", y=-0.08).turn("head", y=-0.2 - 0.15 * bark).turn("jaw", y=0.6 * bark).turn("tail", y=0.5)
    p.turn("fore_L", y=-0.2).turn("fore_R", y=-0.1)
    return p


CLIPS = (("idle", 4, 4, idle), ("walk", WALK_FRAMES, 30, walk), ("alert", 4, 6, alert))
