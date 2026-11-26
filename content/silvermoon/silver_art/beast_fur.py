"""Strand fur for the beast: tufts that lie back and taper, thick where the weight map says so.

Every strand is a short run of points rooted on a sleeve (a tube around a bone path) and skinned to the
same bones as the skin under it, so it moves with the rig in every clip.
"""

import math
from dataclasses import dataclass
from functools import cache
from typing import Callable

import numpy as np

from . import palette
from .geom import _perpendicular, unit

POINTS = 4
TIP_RADIUS = 0.0045


@cache
def tone(name, shade=1.0):
    return palette.linear(name, shade)


class Sleeve:
    """A tube around a path: where a root can sit, which way is out, which bones carry it."""

    def __init__(self, path, radii, bones, squash=1.0):
        self.path = np.asarray(path, dtype=float)
        self.radii, self.bones, self.squash = radii, bones, squash
        self.frames = []
        side = None
        for i in range(len(self.path)):
            along = unit(self.path[min(i + 1, len(self.path) - 1)] - self.path[max(i - 1, 0)])
            side = _perpendicular(along, side)
            self.frames.append((along, side, np.cross(along, side)))

    def at(self, t, angle):
        """Surface point, outward normal and the way along the path, at t in 0..1."""
        x = t * (len(self.path) - 1)
        i = min(int(x), len(self.path) - 2)
        k = x - i
        mix = lambda a, b: a * (1 - k) + b * k
        centre = mix(self.path[i], self.path[i + 1])
        along, side, other = (unit(mix(a, b)) for a, b in zip(self.frames[i], self.frames[i + 1]))
        radius = mix(self.radii[i], self.radii[i + 1])
        ring = side * math.cos(angle) + other * math.sin(angle) * self.squash
        return centre + ring * radius, unit(side * math.cos(angle) + other * math.sin(angle) / self.squash), along

    def carried_by(self, t):
        x = t * (len(self.path) - 1)
        i = min(int(x), len(self.path) - 2)
        k = x - i
        out = {}
        for bone, weight in self.bones[i].items():
            out[bone] = out.get(bone, 0) + weight * (1 - k)
        for bone, weight in self.bones[i + 1].items():
            out[bone] = out.get(bone, 0) + weight * k
        return out


@dataclass
class Spec:
    """One patch of fur. `profile(t, angle, point, normal)` is its weight map: density 0..1, length, lift."""

    tufts: int
    profile: Callable
    fall: tuple = (-0.9, 0, -0.5)
    along: float = 0.0
    strands: int = 6
    clump: float = 0.05
    thick: float = 0.03
    kink: float = 0.22
    droop: float = 0.4
    flick: float = 0.0
    follow: str = ""
    lag: float = 0.0
    roots: tuple = (("soot", 1.0), ("soot", 0.8), ("wool_rust", 0.7))
    tips: tuple = (("fur", 1.45), ("fur_light", 1.2), ("fur_light", 1.35), ("stone_cool", 1.2))


def grow(m, sleeve, spec, rng):
    placed = tries = 0
    while placed < spec.tufts and tries < spec.tufts * 60:
        tries += 1
        t, angle = rng.random(), rng.uniform(-math.pi, math.pi)
        point, normal, along = sleeve.at(t, angle)
        density, length, lift = spec.profile(t, angle, point, normal)
        if rng.random() > density:
            continue
        tuft(m, sleeve, spec, rng, (t, point, normal, along), (length, lift))
        placed += 1


def tuft(m, sleeve, spec, rng, place, shape):
    t, point, normal, along = place
    length, lift = shape
    heading = unit(normal * lift + unit(along * spec.along + np.array(spec.fall)))
    across = unit(np.cross(heading, normal))
    forward = np.cross(across, heading)
    phase = rng.uniform(0, math.tau)
    carried = sleeve.carried_by(t)
    root, rtone = spec.roots[rng.randrange(len(spec.roots))]
    tip, ttone = spec.tips[rng.randrange(len(spec.tips))]
    for _ in range(spec.strands):
        shift = (across * rng.gauss(0, 1) + forward * rng.gauss(0, 1)) * spec.clump * 0.5
        strand(m, (point - normal * 0.02, normal, heading, across), (shift, length * rng.uniform(0.75, 1.15), phase), spec, carried, ((root, rtone), (tip, ttone)))


def strand(m, frame, shape, spec, carried, colours):
    root, normal, heading, across = frame
    shift, length, phase = shape
    (a, ash), (b, bsh) = colours
    pts, radii, tint, weights = [], [], [], []
    for j in range(POINTS):
        s = j / (POINTS - 1)
        # The strands of a tuft start apart and meet at the tip, which is what makes it read as a tuft.
        p = root + shift * (1 - 0.8 * s) + heading * length * s
        p = p + across * spec.kink * length * math.sin(phase + 3.0 * s) * s
        p = p + np.array([0, 0, -spec.droop * length * s * s]) + normal * spec.flick * length * s**3
        pts.append(p)
        radii.append(max(spec.thick * (1 - s) ** 0.85, TIP_RADIUS))
        tint.append(tone(a, ash) * (1 - s**1.3) + tone(b, bsh) * s**1.3)
        weights.append(lag(carried, spec, s))
    m.strand(pts, radii, tint, weights)


def lag(carried, spec, s):
    """Tips hang off a follow bone, so they trail the body a beat behind."""
    if not spec.follow:
        return carried
    f = spec.lag * s**1.4
    out = {bone: w * (1 - f) for bone, w in carried.items()}
    out[spec.follow] = out.get(spec.follow, 0) + f * sum(carried.values())
    return out


# --- the groom: long on the mane, neck, upper back and tail; medium on shoulders and haunches;
# short and tight on forearms, shins, face and belly. Maps give (density, length, lift).

def coat_map(t, angle, point, normal):
    if normal[2] < -0.35:
        return 0.5, 0.06, 0.2
    return 0.9, (0.2 if t < 0.3 else 0.15), 0.3


def back_map(t, angle, point, normal):
    ridge = normal[2] > 0.35 and 0.1 < t < 0.85
    return (1.0 if ridge else 0.0), 0.3 + 0.08 * math.sin(math.pi * t), 0.55


def mane_map(t, angle, point, normal):
    """Fullest over the shoulders and neck, shorter toward the head so the face stays clear."""
    zone = 0.45 < t < 0.9 and normal[2] > -0.35
    return (1.0 if zone else 0.0), 0.2 + 0.28 * math.sin(math.pi * (t - 0.4) / 0.6), 0.7


def guard_map(t, angle, point, normal):
    """A few long guard hairs standing off the upper silhouette."""
    return (1.0 if normal[2] > 0.1 else 0.0), 0.42 + 0.2 * t, 0.8


def head_map(t, angle, point, normal):
    if t > 0.4:
        return 0.8, 0.04, 0.3
    return 1.0, (0.15 if abs(normal[1]) > 0.6 else 0.06), 0.5


def upper_map(t, angle, point, normal):
    """Shoulder and thigh: medium fur."""
    return (1.0 if t < 0.4 else 0.0), 0.16, 0.35


def lower_map(t, angle, point, normal):
    """Forearm and shin: short and tight, so the limb reads as a limb."""
    return (1.0 if t >= 0.4 else 0.0), 0.065, 0.25


def tail_map(t, angle, point, normal):
    return 1.0, 0.32 - 0.08 * t, 0.9


ICY = (("fur_light", 1.35), ("stone_cool", 1.35), ("cloth_grey", 1.3), ("fur", 1.45))
GRIZZLE = (("fur", 1.25), ("fur", 1.5), ("fur_light", 1.0), ("soot", 1.8))
TIGHT = {"strands": 4, "clump": 0.016, "thick": 0.014, "kink": 0.08, "droop": 0.1}


def patches(sleeves):
    """Every patch of fur and the sleeve it grows on."""
    spine = sleeves["spine"]
    out = [
        (spine, Spec(420, coat_map, thick=0.022, clump=0.03, tips=GRIZZLE)),
        (spine, Spec(110, back_map, fall=(-0.9, 0, -0.2), thick=0.03, tips=ICY, follow="mane_b", lag=0.5)),
        (spine, Spec(200, mane_map, fall=(-0.9, 0, -0.1), thick=0.032, tips=ICY, follow="mane_b", lag=0.7, flick=0.25)),
        (spine, Spec(70, guard_map, fall=(-0.6, 0, 0.4), strands=1, thick=0.011, clump=0.0, kink=0.3, tips=ICY, follow="mane_b", lag=0.6)),
        (sleeves["head"], Spec(150, head_map, fall=(-1, 0, -0.2), thick=0.015, strands=4)),
        (sleeves["tail"], Spec(130, tail_map, fall=(0, 0, -0.2), along=1.0, strands=6, thick=0.026, follow="tail_d", lag=0.5)),
    ]
    for side in ("L", "R"):
        for limb in ("arm", "leg"):
            sleeve = sleeves[f"{limb}_{side}"]
            out.append((sleeve, Spec(45, upper_map, fall=(-0.3, 0, -0.2), along=1.0, tips=GRIZZLE)))
            out.append((sleeve, Spec(110, lower_map, fall=(-0.2, 0, -0.1), along=1.0, tips=GRIZZLE, **TIGHT)))
    return out


def fur(m, sleeves, rng):
    for sleeve, spec in patches(sleeves):
        grow(m, sleeve, spec, rng)
