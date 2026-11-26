"""The projection of src/render/camera.zig, in numpy."""

import math

import numpy as np

PPU = 40
HALF = math.sqrt(0.5)
GROUND_SQUASH = 0.819152
HEIGHT_SQUASH = 0.573576

# Game axes are x east, y south, z up. These are the screen axes expressed in game space.
RIGHT = np.array([HALF, -HALF, 0.0])
DOWN = np.array([HALF * GROUND_SQUASH, HALF * GROUND_SQUASH, -HEIGHT_SQUASH])
TOWARD_CAMERA = np.array([HALF * HEIGHT_SQUASH, HALF * HEIGHT_SQUASH, GROUND_SQUASH])

# Sun high on the screen's left, a little from above. Never changes with direction.
SUN = np.array([-0.60, 0.27, 0.75]) / np.linalg.norm([-0.60, 0.27, 0.75])
SHADOW_SLOPE = np.array([-SUN[0] / SUN[2], -SUN[1] / SUN[2]]) * 0.42


def plane(points):
    """Game points to pixels on the plane on which ground and sprites are baked."""
    p = np.asarray(points, dtype=np.float64)
    return np.stack([p @ RIGHT, p @ DOWN], axis=-1) * PPU


def unplane(px, py):
    """Plane pixels back to ground x, y."""
    difference = px / (PPU * HALF)
    total = py / (PPU * HALF * GROUND_SQUASH)
    return (total + difference) / 2, (total - difference) / 2


def to_blender(points):
    return np.asarray(points, dtype=np.float64) * np.array([1.0, -1.0, 1.0])


def cast_shadow(points):
    """Flattens points onto the ground along a shortened sun ray."""
    flat = np.array(points, dtype=np.float64)
    height = np.maximum(flat[..., 2], 0)
    flat[..., 0] += height * SHADOW_SLOPE[0]
    flat[..., 1] += height * SHADOW_SLOPE[1]
    flat[..., 2] = 0.0
    return flat
