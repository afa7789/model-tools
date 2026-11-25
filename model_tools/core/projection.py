"""Screen axes of an orthographic game camera, from the profile. Game axes: x east, y south, z up.
Squashes are rounded to six places, as the games' own camera constants are, so bakes stay byte-identical."""

import math

from .profile import ProfileError

PLACES = 6


def squashes(pitch):
    """How much the ground and a height shrink on screen for a camera looking `pitch` degrees down."""
    radians = math.radians(pitch)
    return round(math.sin(radians), PLACES), round(math.cos(radians), PLACES)


def axes(camera):
    """(right, down, toward_camera) as 3-tuples in game space, for an ortho camera."""
    if camera.projection != "ortho":
        raise ProfileError("screen axes are defined for ortho cameras only")
    ground, height = squashes(camera.pitch)
    yaw = math.radians(camera.yaw)
    c, s = math.cos(yaw), math.sin(yaw)
    right = (c, -s, 0.0)
    down = (s * ground, c * ground, -height)
    toward = (s * height, c * height, ground)
    return right, down, toward


def plane(camera, point):
    """A game point to pixels on the plane sprites are baked on."""
    right, down, _ = axes(camera)
    x = sum(p * a for p, a in zip(point, right))
    y = sum(p * a for p, a in zip(point, down))
    return x * camera.ppu, y * camera.ppu
