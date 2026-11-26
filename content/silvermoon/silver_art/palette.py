"""Shared OKLCH ramps. Every pixel of every sprite lands on one of these colours."""

import math

import numpy as np

# name: (lightness, chroma, hue)
BASE = {
    "ash": (0.30, 0.012, 70),
    "soot": (0.22, 0.012, 60),
    "stone": (0.53, 0.015, 90),
    "stone_cool": (0.49, 0.011, 225),
    "moss_stone": (0.48, 0.027, 120),
    "oak": (0.46, 0.065, 60),
    "oak_dark": (0.36, 0.048, 55),
    "oak_pale": (0.63, 0.065, 75),
    "weathered": (0.52, 0.022, 75),
    "bark": (0.37, 0.035, 55),
    "plaster": (0.60, 0.020, 85),
    "thatch": (0.49, 0.035, 78),
    "shingle": (0.40, 0.040, 30),
    "slate": (0.40, 0.025, 255),
    "bone": (0.88, 0.025, 88),
    "birch": (0.80, 0.015, 95),
    "paper": (0.80, 0.055, 82),
    "dirt": (0.52, 0.040, 70),
    "mud": (0.37, 0.035, 62),
    "grass": (0.40, 0.030, 120),
    "grass_dry": (0.48, 0.035, 95),
    "forest": (0.30, 0.022, 150),
    "pine": (0.34, 0.022, 160),
    "pine_blue": (0.32, 0.018, 190),
    "leaf": (0.38, 0.035, 125),
    "autumn": (0.50, 0.060, 65),
    "russet": (0.43, 0.075, 40),
    "water": (0.30, 0.022, 200),
    "water_pale": (0.48, 0.022, 200),
    "wool_ochre": (0.74, 0.042, 98),  # pale straw: off the ground's brown, still the yellow seat
    "wool_rust": (0.42, 0.095, 12),  # cold oxblood: off the ground's 31 degrees
    "wool_moss": (0.56, 0.044, 142),  # lifted lichen: apart from the dark canopy
    "wool_indigo": (0.37, 0.058, 258),
    "linen": (0.62, 0.022, 78),
    "cloth_grey": (0.46, 0.012, 260),
    "cloth_plum": (0.36, 0.050, 330),
    "leather": (0.44, 0.080, 52),
    "leather_dark": (0.31, 0.045, 48),
    "skin_pale": (0.70, 0.045, 55),
    "skin_tan": (0.60, 0.058, 55),
    "skin_deep": (0.56, 0.045, 45),
    "hair_black": (0.25, 0.015, 280),
    "hair_red": (0.50, 0.115, 45),
    "iron": (0.45, 0.014, 250),
    "iron_bright": (0.68, 0.018, 250),
    "rust_ore": (0.55, 0.120, 48),
    "silver": (0.84, 0.035, 250),
    "moon": (0.78, 0.075, 250),
    "brass": (0.72, 0.120, 82),
    "fur": (0.30, 0.022, 285),
    "fur_light": (0.47, 0.025, 275),
    "blood": (0.39, 0.115, 25),
    "berry": (0.52, 0.180, 18),
    "wheat": (0.58, 0.055, 88),
    "arcane": (0.67, 0.130, 305),
    "flower": (0.62, 0.025, 320),
    "ember": (0.70, 0.185, 48),
    "flame": (0.83, 0.160, 78),
    "flame_core": (0.95, 0.085, 98),
    "window": (0.78, 0.130, 70),
    "eye": (0.88, 0.160, 95),
    "verdigris": (0.50, 0.045, 190),  # the cold accent of three neighbours
}

SHADES = (0.36, 0.48, 0.60, 0.72, 0.84, 0.93, 1.0, 1.09, 1.20)

_TO_LMS = np.array(
    [
        [0.4122214708, 0.5363325363, 0.0514459929],
        [0.2119034982, 0.6806995451, 0.1073969566],
        [0.0883024619, 0.2817188376, 0.6299787005],
    ]
)
_TO_LAB = np.array(
    [
        [0.2104542553, 0.7936177780, -0.0040720468],
        [1.9779986000, -2.4285922050, 0.4505937099],
        [0.0259040371, 0.7827717662, -0.8086757660],
    ]
)
_FROM_LMS = np.linalg.inv(_TO_LMS)
_FROM_LAB = np.linalg.inv(_TO_LAB)


def linear_to_srgb(v):
    v = np.clip(v, 0, 1)
    return np.where(v <= 0.0031308, v * 12.92, 1.055 * v ** (1 / 2.4) - 0.055)


def srgb_to_linear(v):
    v = np.asarray(v, dtype=np.float32)
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)


def oklab(linear):
    return np.cbrt(np.maximum(linear @ _TO_LMS.T, 0)) @ _TO_LAB.T


def oklch_linear(l, c, h):
    lab = np.array([l, c * math.cos(math.radians(h)), c * math.sin(math.radians(h))])
    return np.clip((lab @ _FROM_LAB.T) ** 3 @ _FROM_LMS.T, 0, 1)


def linear(name, shade=1.0):
    l, c, h = BASE[name]
    return oklch_linear(min(l * shade, 0.98), c, h)


def srgb(name, shade=1.0):
    return linear_to_srgb(linear(name, shade))


def _shade(l, c, h, k):
    """Shadows drift cool, highlights drift warm."""
    cool = min(max(1 - k, -0.25), 0.7)
    a = c * math.cos(math.radians(h)) - 0.004 * cool
    b = c * math.sin(math.radians(h)) - 0.026 * cool
    chroma = math.hypot(a, b) * (0.75 + 0.25 * min(k, 1))
    return oklch_linear(min(l * k, 0.985), chroma, math.degrees(math.atan2(b, a)))


def swatches():
    return np.array([linear_to_srgb(_shade(l, c, h, k)) for l, c, h in BASE.values() for k in SHADES])


_lookup = None


def _build_lookup():
    levels = np.linspace(0, 1, 64, dtype=np.float32)
    cube = np.stack(np.meshgrid(levels, levels, levels, indexing="ij"), -1).reshape(-1, 3)
    colours = swatches()
    wanted = oklab(srgb_to_linear(cube))
    offered = oklab(srgb_to_linear(colours))
    best = np.empty(len(cube), dtype=np.int32)
    for at in range(0, len(cube), 4096):
        gap = ((wanted[at:at + 4096, None, :] - offered[None, :, :]) ** 2).sum(-1)
        best[at:at + 4096] = gap.argmin(1)
    return colours[best].astype(np.float32)


def quantise(rgb):
    global _lookup
    if _lookup is None:
        _lookup = _build_lookup()
    i = np.clip(np.rint(rgb * 63), 0, 63).astype(np.int32)
    return _lookup[i[..., 0] * 4096 + i[..., 1] * 64 + i[..., 2]]
