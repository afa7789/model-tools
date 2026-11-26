"""Clips, all procedural. Positive pitch tips a hanging limb backwards."""

import math
import re

import numpy as np

from .rig import Pose
from .stage import ROOT

# Metres of ground per cycle, two footfalls: one number shared with the simulation.
_GAIT = re.search(r"pub const gait = struct \{(.*?)\n\};", (ROOT / "src/core/config.zig").read_text(), re.S).group(1)
CYCLES = {name: float(value) for name, value in re.findall(r"pub const (\w+): f32 = ([0-9.]+);", _GAIT)}
CYCLE = CYCLES["human"]
# A touch over life size, to hold up beside the houses.
PEOPLE_SCALE = 1.08
STANCE = 0.35
WALK_FRAMES = 24


def cycle(frame, frames):
    return math.tau * frame / frames


def arms(p, right, left, elbow_r=-0.35, elbow_l=-0.35, out=0.12, twist=0.0):
    p.turn("arm_R", x=out, y=right, z=twist).turn("fore_R", y=elbow_r)
    p.turn("arm_L", x=-out, y=left, z=-twist).turn("fore_L", y=elbow_l)


def grip(p, pitch_sum, aim):
    """Keeps a held shaft at `aim` radians from upright, whatever the arm does."""
    p.turn("grip", y=aim - pitch_sum)


def idle(frame, frames=4):
    w = math.sin(cycle(frame, frames))
    p = Pose()
    p.turn("chest", y=0.04 + 0.025 * w).turn("head", y=-0.02 * w, z=0.07 * math.sin(cycle(frame, frames) + 1))
    arms(p, -0.05 + 0.03 * w, 0.05 - 0.03 * w)
    for side, s in (("L", -1), ("R", 1)):
        p.turn(f"thigh_{side}", x=0.05 * s, y=-0.04 * s)
    p.turn("cloak_a", y=0.05 + 0.04 * w).turn("cloak_b", y=0.05 * w)
    grip(p, 0.04 - 0.05 - 0.35, 0.12)
    return p


HIP, KNEE, ANKLE = np.array([0, 0.88]), np.array([0.03, 0.47]), np.array([-0.03, 0.12])
HIP_OVER_ANKLE = 0.655


def foot_path(phase, reach, stance, high):
    """Forward offset and lift. While planted it moves back exactly as fast as the ground."""
    if phase < stance:
        return reach / 2 - reach * phase / stance, 0.0
    v = (phase - stance) / (1 - stance)
    eased = v * v * (3 - 2 * v)
    return reach * (eased - 0.5), high * math.sin(math.pi * v) ** 0.8


def tilt(x, z):
    """The pitch that points a hanging limb along x, z."""
    return math.atan2(-x, -z)


def limb(joints, x, down, knee=1):
    """Two-bone IK in the plane of travel: turns for both bones. `knee` is 1 forward, -1 back."""
    top, middle, end = joints
    upper, lower = np.linalg.norm(middle - top), np.linalg.norm(end - middle)
    away = min(math.hypot(x, down), upper + lower - 1e-4)
    bend = math.acos(np.clip((upper**2 + away**2 - lower**2) / (2 * upper * away), -1, 1))
    first = tilt(x, -down) - knee * bend
    at = upper * np.array([-math.sin(first), -math.cos(first)])
    second = tilt(x - at[0], -down - at[1])
    turn = first - tilt(*(middle - top))
    return turn, second - tilt(*(end - middle)) - turn


def walk(frame, frames=WALK_FRAMES):
    phase = frame / frames
    bob = 0.028 * abs(math.sin(math.tau * phase))
    p = Pose(move=(0, 0, HIP_OVER_ANKLE + bob - (HIP[1] - ANKLE[1])), planted=True)
    swing = math.cos(math.tau * phase)
    p.turn("spine", y=0.13).turn("chest", y=0.05, z=-0.16 * swing).turn("head", y=-0.14, z=0.12 * swing)
    for side, offset in (("R", 0.0), ("L", 0.5)):
        x, lift = foot_path((phase + offset) % 1, CYCLE * STANCE / PEOPLE_SCALE, STANCE, 0.23)
        thigh, shin = limb((HIP, KNEE, ANKLE), x, HIP_OVER_ANKLE + bob - lift)
        p.turn(f"thigh_{side}", y=thigh).turn(f"shin_{side}", y=shin).turn(f"foot_{side}", y=-(thigh + shin) + 0.8 * lift)
    right = 0.55 * swing
    arms(p, right, -0.6 * swing, -0.6, -0.6)
    wave = math.sin(2 * math.tau * phase - 1.1)
    p.turn("cloak_a", y=0.1 + 0.07 * wave).turn("cloak_b", y=0.05 + 0.12 * math.sin(2 * math.tau * phase - 2.2))
    grip(p, 0.18 + right - 0.6, 0.2)
    return p


WORK = ((-2.2, 0.02), (-2.55, -0.05), (-1.7, 0.2), (-0.75, 0.55), (-0.6, 0.62), (-1.3, 0.35))


def work(frame, frames=6):
    lift, lean = WORK[frame]
    p = Pose()
    p.turn("spine", y=lean * 0.6).turn("chest", y=lean * 0.5).turn("head", y=0.15)
    arms(p, lift, lift, -0.3, -0.3, out=-0.22)
    for side, s in (("L", -1), ("R", 1)):
        p.turn(f"thigh_{side}", x=0.1 * s, y=-0.3 * lean - 0.1).turn(f"shin_{side}", y=0.6 * lean + 0.2)
        p.turn(f"foot_{side}", y=-0.3 * lean - 0.1)
    p.turn("cloak_a", y=0.1 - 0.2 * lean)
    grip(p, lean * 1.1 + lift - 0.3, 0.35 * lean)
    return p


def crouched(p, depth):
    """Knees bent by `depth` (0 to 1), feet where they were."""
    for side, s in (("L", -1), ("R", 1)):
        p.turn(f"thigh_{side}", x=0.08 * s, y=-1.1 * depth).turn(f"shin_{side}", y=1.8 * depth).turn(f"foot_{side}", y=-0.7 * depth)


def twisted(p, twist, lean):
    p.turn("spine", y=lean * 0.6, z=twist * 0.55).turn("chest", y=lean * 0.4, z=twist * 0.45).turn("head", z=-twist * 0.6)


# Axe across the body at waist height: wind back over the shoulder, cut, follow through.
CHOP = ((0.75, 0.0, -1.5, 1.25), (0.95, -0.05, -1.75, 1.15), (0.2, 0.12, -1.25, 1.45), (-0.55, 0.22, -0.95, 1.6), (-0.7, 0.2, -0.85, 1.55), (0.1, 0.05, -1.2, 1.35))


def chop(frame, frames=6):
    twist, lean, arm, aim = CHOP[frame]
    p = Pose()
    twisted(p, twist, lean)
    arms(p, arm, arm + 0.15, -0.55, -0.6, out=-0.25, twist=0.3 * twist)
    p.turn("thigh_L", y=-0.35).turn("shin_L", y=0.3).turn("thigh_R", y=0.25).turn("shin_R", y=0.12)
    p.turn("cloak_a", y=0.1 - 0.2 * lean)
    grip(p, lean + arm - 0.55, aim)
    return p


# Pick from over the head down to the stone at the feet.
MINE = ((-2.9, -0.1, -0.35), (-3.05, -0.15, -0.6), (-2.0, 0.25, 0.7), (-0.9, 0.6, 1.75), (-0.8, 0.62, 1.85), (-1.9, 0.2, 0.4))


def mine(frame, frames=6):
    arm, lean, aim = MINE[frame]
    p = Pose()
    p.turn("spine", y=lean * 0.6).turn("chest", y=lean * 0.5).turn("head", y=0.2)
    arms(p, arm, arm, -0.25, -0.25, out=-0.25)
    for side, s in (("L", -1), ("R", 1)):
        p.turn(f"thigh_{side}", x=0.12 * s, y=-0.35 * lean - 0.1).turn(f"shin_{side}", y=0.7 * lean + 0.15)
    p.turn("cloak_a", y=0.1 - 0.25 * lean)
    grip(p, lean * 1.1 + arm - 0.25, aim)
    return p


# Down on the haunches, hands to the ground and back to the basket at the hip.
GATHER = ((0.7, -1.6, -0.4), (0.78, -1.85, -0.5), (0.72, -0.9, -0.2), (0.7, -0.4, -1.6), (0.78, -0.5, -1.85), (0.72, -0.3, -0.9))


def gather(frame, frames=6):
    lean, right, left = GATHER[frame]
    p = Pose()
    crouched(p, 0.9)
    p.turn("spine", y=lean * 0.7).turn("chest", y=lean * 0.4).turn("head", y=0.25)
    arms(p, right, left, -0.4, -0.5, out=0.05)
    p.turn("cloak_a", y=0.3).turn("cloak_b", y=0.15)
    grip(p, lean + right - 0.4, 0.4)
    return p


# Foot on the blade, push, lift the earth and throw it aside.
DIG = ((0.25, -0.7, 0.0, 0.25, 0.0), (0.3, -0.75, 0.55, 0.2, 0.0), (0.45, -0.55, 0.15, 0.1, 0.0), (0.2, -1.25, 0.0, -0.4, 0.0), (0.1, -1.45, 0.0, -0.6, -0.55), (0.2, -0.9, 0.0, 0.0, -0.1))


def dig(frame, frames=6):
    lean, arm, foot, aim, twist = DIG[frame]
    p = Pose()
    twisted(p, twist, lean)
    arms(p, arm, arm + 0.2, -0.5, -0.7, out=-0.2)
    p.turn("thigh_R", y=-foot).turn("shin_R", y=foot * 0.9).turn("thigh_L", y=0.1).turn("shin_L", y=0.2 + 0.4 * lean)
    p.turn("cloak_a", y=0.1 - 0.2 * lean)
    grip(p, lean + arm - 0.5, aim)
    return p


def fish(frame, frames=6):
    """Rod out over the water, the tip nodding while the line waits."""
    bob = math.sin(cycle(frame, frames))
    p = Pose()
    p.turn("spine", y=0.08).turn("chest", y=0.05).turn("head", y=0.18)
    arms(p, -1.05 + 0.05 * bob, -0.95 + 0.04 * bob, -0.7, -0.75, out=-0.15)
    for side, s in (("L", -1), ("R", 1)):
        p.turn(f"thigh_{side}", x=0.08 * s, y=-0.05)
    p.turn("cloak_a", y=0.06 + 0.02 * bob)
    grip(p, 0.13 - 1.05 + 0.05 * bob - 0.7, 0.5 + 0.05 * bob)
    return p


# twist, lean, right arm, right elbow, shaft angle, stride
ATTACK = (
    (0.45, -0.05, 0.35, -1.3, 1.1, 0.1),
    (0.6, -0.1, 0.65, -1.5, 1.35, 0.2),
    (-0.4, 0.25, -0.95, -0.3, 1.62, 0.65),
    (-0.3, 0.22, -0.8, -0.35, 1.55, 0.55),
    (0.05, 0.1, -0.3, -0.7, 0.7, 0.25),
)


def attack(frame, frames=5):
    twist, lean, right, elbow, aim, stride = ATTACK[frame]
    p = Pose()
    p.turn("spine", y=lean * 0.6, z=twist * 0.5).turn("chest", y=lean * 0.4, z=twist * 0.5).turn("head", z=-twist)
    arms(p, right, 0.5 * lean - 0.4, elbow, -0.8)
    p.turn("thigh_L", y=-stride).turn("shin_L", y=stride * 0.8).turn("foot_L", y=0.1)
    p.turn("thigh_R", y=stride * 0.5).turn("shin_R", y=0.15).turn("foot_R", y=-stride * 0.4)
    p.turn("cloak_a", y=0.05 + stride * 0.08 - max(lean, 0) * 0.6).turn("cloak_b", y=stride * 0.08)
    grip(p, lean + right + elbow, aim)
    return p


def down(frame, frames=1):
    p = Pose(move=(-0.95, 0, 0.3))
    p.turn("root", y=1.45).turn("head", z=0.8, y=-0.2)
    arms(p, -2.2, -0.3, -0.5, -0.9, out=0.6)
    p.turn("thigh_L", x=-0.25, y=-0.4).turn("shin_L", y=0.8).turn("thigh_R", x=0.15, y=0.1)
    p.turn("cloak_a", y=0.35).turn("cloak_b", y=0.1)
    p.turn("grip", y=1.9)
    return p


def kneel():
    p = Pose()
    p.turn("spine", y=0.2).turn("head", y=0.35)
    arms(p, 0.45, 0.45, 0.2, 0.2, out=-0.35)
    for side, s in (("L", -1), ("R", 1)):
        p.turn(f"thigh_{side}", x=0.15 * s, y=-0.15).turn(f"shin_{side}", y=1.65).turn(f"foot_{side}", y=-0.2)
    p.turn("cloak_a", y=0.35).turn("cloak_b", y=0.5)
    return p


def float_by(frame, frames=4):
    a = cycle(frame, frames)
    p = Pose(move=(0, 0, 0.14 + 0.07 * math.sin(a)))
    arms(p, -0.35, -0.35, out=0.3)
    p.turn("cloak_a", y=0.06 + 0.07 * math.sin(a)).turn("cloak_b", y=0.08 + 0.14 * math.sin(a - 1))
    return p
