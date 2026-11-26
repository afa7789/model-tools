"""Walk and run for four-legged game. A trot: each front foot lands with the hind foot across from it.

An animal module gives its proportions; the foot paths here move back exactly as fast as the ground,
so a planted hoof does not slide (check.py measures it).
"""

import math
from dataclasses import dataclass

import numpy as np

from .motion import cycle, foot_path, limb
from .rig import Pose

# Which leg lands with which, and when in the cycle.
PAIRS = (("fore", "wrist", "R", 0.0), ("hind", "hock", "L", 0.0), ("fore", "wrist", "L", 0.5), ("hind", "hock", "R", 0.5))


@dataclass
class Build:
    # shoulder or hip, elbow or knee, foot, as (x, z); and which way the middle joint bends
    legs: dict
    crouch: float
    scale: float
    stance: float = 0.25
    high: float = 0.12


def stride(build, metres, frame, frames, high=None):
    """The legs of a trot that covers `metres` of ground in one cycle, as a planted pose."""
    phase = frame / frames
    p = Pose(move=(0, 0, -build.crouch), planted=True)
    for upper, lower, side, offset in PAIRS:
        top, middle, end, knee = build.legs[upper]
        x, lift = foot_path((phase + offset) % 1, metres * build.stance / build.scale, build.stance, build.high if high is None else high)
        first, second = limb((top, middle, end), end[0] - top[0] + x, top[1] - build.crouch - end[1] - lift, knee)
        p.turn(f"{upper}_{side}", y=first).turn(f"{lower}_{side}", y=second)
    return p


def lie(frame, frames, fall=1.5):
    """Down onto one side, legs stiffening: the last frame stays."""
    k = frame / max(frames - 1, 1)
    eased = k * k * (3 - 2 * k)
    p = Pose()
    p.turn("root", x=fall * eased)
    p.turn("head", y=-0.4 * eased, z=0.5 * eased)
    for side, s in (("R", 1), ("L", -1)):
        p.turn(f"fore_{side}", y=-0.9 * eased, x=0.3 * s * eased).turn(f"wrist_{side}", y=-0.5 * eased)
        p.turn(f"hind_{side}", y=0.8 * eased, x=-0.2 * s * eased).turn(f"hock_{side}", y=0.6 * eased)
    return p


def breath(frame, frames):
    return math.sin(cycle(frame, frames))
