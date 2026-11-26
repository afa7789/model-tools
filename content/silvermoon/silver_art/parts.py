"""Reusable pieces of village carpentry and masonry."""

import math

import numpy as np

from .geom import rot_x, rot_y, rot_z, unit


class Side:
    """A wall the camera can see: 'x' is the east face, 'y' the south face."""

    def __init__(self, face, half_width, half_depth):
        self.face = face
        self.out = half_width if face == "x" else half_depth
        self.half = half_depth if face == "x" else half_width

    def at(self, along, out, z):
        if self.face == "x":
            return np.array([self.out + out, along, z])
        return np.array([along, self.out + out, z])

    def size(self, along, out, tall):
        return (out, along, tall) if self.face == "x" else (along, out, tall)


def sides(hw, hd):
    return [Side("x", hw, hd), Side("y", hw, hd)]


def masonry(m, hw, hd, low, high, colour="stone", block=0.55):
    """Coursed stone skirting on the two visible faces over a dark core."""
    m.span((-hw + 0.04, -hd + 0.04, low), (hw - 0.04, hd - 0.04, high), "ash", bevel=0.02)
    courses = max(int((high - low) / 0.27), 1)
    tall = (high - low) / courses
    for side in sides(hw, hd):
        for row in range(courses):
            _course(m, side, low + tall * (row + 0.5), tall, colour, block, row % 2)


def _course(m, side, z, tall, colour, block, shift):
    along = -side.half - (block / 2 if shift else 0)
    while along < side.half:
        end = along + block * m.rng.uniform(0.75, 1.2)
        a, b = max(along, -side.half), min(end, side.half)
        along = end
        if b - a < 0.06:
            continue
        size = side.size(b - a - 0.03, 0.12, tall - 0.03)
        tint = m.rng.choice((colour, colour, colour, "moss_stone", "stone_cool"))
        m.box(side.at((a + b) / 2, -0.04, z), size, tint, bevel=0.035, shade=m.rng.uniform(0.88, 1.08))


def timber_wall(m, hw, hd, low, high, fill="plaster", frame="oak_dark", step=1.25):
    m.span((-hw + 0.06, -hd + 0.06, low), (hw - 0.06, hd - 0.06, high), fill, bevel=0.01)
    for side in sides(hw, hd):
        count = max(int(round(2 * side.half / step)), 1)
        for i in range(count + 1):
            along = -side.half + 0.07 + (2 * side.half - 0.14) * i / count
            lean = m.rng.uniform(-0.06, 0.06)
            m.beam(side.at(along - lean, -0.01, low), side.at(along + lean, -0.01, high), m.rng.uniform(0.13, 0.19), frame, m.rng.uniform(0.7, 1.0))
        for z in (low + 0.07, high - 0.07):
            m.box(side.at(0, -0.01, z), side.size(2 * side.half, 0.12, 0.15), frame, bevel=0.025)
        first = -side.half + 0.07
        next_post = first + (2 * side.half - 0.14) / count
        m.beam(side.at(first, 0.01, low + 0.1), side.at(next_post, 0.01, high - 0.1), 0.11, frame)
        decay(m, side, low, high)


def decay(m, side, low, high):
    """Cracks, fallen plaster and damp rising from the footing."""
    for _ in range(int(side.half * 4)):
        along = m.rng.uniform(-side.half + 0.2, side.half - 0.2)
        z = m.rng.uniform(low + 0.15, high - 0.2)
        crack = [side.at(along + m.rng.uniform(-0.09, 0.09), -0.045, z - 0.13 * k) for k in range(3)]
        m.tube(crack, [0.014, 0.01, 0.003], "soot", sides=3)
    for _ in range(int(side.half * 2.5)):
        along = m.rng.uniform(-side.half + 0.25, side.half - 0.25)
        size = side.size(m.rng.uniform(0.18, 0.4), 0.03, m.rng.uniform(0.12, 0.3))
        m.box(side.at(along, -0.055, low + m.rng.uniform(0.1, 0.4)), size, "mud", bevel=0.01, shade=0.8)


def window(m, side, along, z, wide=0.5, tall=0.6, lit=True):
    m.box(side.at(along, 0.0, z), side.size(wide + 0.16, 0.1, tall + 0.16), "oak_dark", bevel=0.02)
    pane = "window" if lit else "soot"
    m.box(side.at(along, 0.05, z), side.size(wide, 0.04, tall), pane, bevel=0.005, kind="glow" if lit else "lit")
    m.box(side.at(along, 0.08, z), side.size(0.06, 0.04, tall), "oak_dark", bevel=0.005)
    m.box(side.at(along, 0.08, z), side.size(wide, 0.04, 0.06), "oak_dark", bevel=0.005)
    for s in (-1, 1):
        at = side.at(along + s * (wide * 0.75 + 0.06), 0.05, z)
        m.box(at, side.size(wide * 0.38, 0.07, tall + 0.08), "oak", bevel=0.02, shade=0.9)
    m.box(side.at(along, 0.1, z - tall / 2 - 0.1), side.size(wide + 0.3, 0.2, 0.08), "oak_pale", bevel=0.02)


def door(m, side, along, low, wide=0.9, tall=1.5):
    m.box(side.at(along, 0.0, low + tall / 2), side.size(wide + 0.22, 0.12, tall + 0.12), "oak_dark", bevel=0.03)
    for i in range(4):
        at = side.at(along + (i - 1.5) * wide / 4, 0.06, low + tall / 2)
        m.box(at, side.size(wide / 4 - 0.02, 0.06, tall - 0.06), "oak", bevel=0.02, shade=0.85 + 0.09 * (i % 2))
    for z in (0.3, 1.1):
        m.box(side.at(along, 0.1, low + z), side.size(wide * 0.85, 0.04, 0.08), "iron", bevel=0.01)
    m.box(side.at(along, 0.32, 0.07), side.size(wide + 0.3, 0.45, 0.14), "stone", bevel=0.04)


def roof_slope(m, eave_a, eave_b, ridge_b, ridge_a, colour, rows=6, tile=0.36, ragged=0.07):
    """Sagging, slipped and patched with moss. Only long roofs sag."""
    a, b, c, d = (np.asarray(p, dtype=float) for p in (eave_a, eave_b, ridge_b, ridge_a))
    normal = unit(np.cross(b - a, d - a))
    normal = normal if normal[2] >= 0 else -normal
    droop = roof_droop(np.linalg.norm(b - a))
    # The ridge gives way; the eaves stay on the walls.
    on = lambda u, v: _bilinear(a, b, c, d, u, v) - np.array([0, 0, droop * 4 * u * (1 - u) * max(v, 0) ** 3])
    for i in range(6):
        u0, u1 = i / 6, (i + 1) / 6
        m.poly([on(u0, 0), on(u1, 0), on(u1, 1), on(u0, 1)], "soot")
    columns = max(int(np.linalg.norm(b - a) / tile), 2)
    for row in range(rows):
        shift = 0.5 * (row % 2)
        cuts = sorted({0.0, 1.0, *[(i + shift) / columns for i in range(1, columns)]})
        for left, right in zip(cuts, cuts[1:]):
            _tile(m, on, normal, (left + 0.004, right - 0.004), (row, rows), colour, ragged)


def roof_droop(long):
    return min(long * 0.04, 0.22) if long > 2.2 else 0.0


def _tile(m, on, normal, across, place, colour, ragged):
    (left, right), (row, rows) = across, place
    luck = m.rng.random()
    if luck < 0.045:
        return  # fallen: the rot under it shows
    slip = m.rng.uniform(0.06, 0.14) if luck > 0.94 else m.rng.uniform(0, ragged)
    v0 = row / rows - slip
    v1 = min((row + 1.25) / rows, 1.0)
    lift = m.rng.uniform(0.05, 0.12)
    cock = m.rng.uniform(-0.02, 0.02)
    quad = [
        on(left, v0) + normal * lift,
        on(right, v0 + cock) + normal * lift,
        on(right, v1) + normal * 0.025,
        on(left, v1) + normal * 0.025,
    ]
    skirt = [quad[0], quad[1], quad[1] - normal * 0.05, quad[0] - normal * 0.05]
    shade = m.rng.uniform(0.68, 1.1) * (0.9 + 0.12 * row / rows)
    m.poly(quad, colour, shade)
    m.poly(skirt, colour, 0.45)
    if luck > 0.86 and luck <= 0.94:
        m.leaves((quad[0] + quad[1]) / 2, (0.14, 0.1, 0.03), "moss_stone", 6, 0.07, 0.8)


def _bilinear(a, b, c, d, u, v):
    low = a + (b - a) * u
    high = d + (c - d) * u
    return low + (high - low) * v


def gable_roof(m, hw, hd, eave, rise, colour="shingle", gable="plaster", over=0.28, rows=6, tile=0.36, along="x"):
    """Ridge along x, or along y when asked."""
    if along == "y":
        turn = rot_z(math.pi / 2)
        inner = type(m)("roof")
        inner.rng = m.rng
        gable_roof(inner, hd, hw, eave, rise, colour, gable, over, rows, tile)
        return m.merge(inner, turn=turn)
    top = eave + rise
    drop = rise * over / hd
    left, right = -hw - over, hw + over
    for s in (-1, 1):
        edge = s * (hd + over)
        roof_slope(m, (left, edge, eave - drop), (right, edge, eave - drop), (right, 0, top), (left, 0, top), colour, rows, tile)
    for s in (-1, 1):
        x = s * (hw - 0.08)
        m.poly([(x, -hd + 0.06, eave - 0.02), (x, hd - 0.06, eave - 0.02), (x, 0, top - 0.06)], gable)
        barge = s * (hw + over)
        for t in (-1, 1):
            m.beam((barge, t * (hd + over), eave - drop + 0.06), (barge, 0, top + 0.06), 0.14, "oak_dark")
    low = top + 0.07 - roof_droop(right - left)
    m.beam((left - 0.06, 0, top + 0.07), (0, 0, low), 0.17, "oak_dark")
    m.beam((0, 0, low), (right + 0.06, 0, top + 0.07), 0.17, "oak_dark")
    for x in (left, right):
        for t in (-1, 1):
            # Crossed horns over each gable.
            m.tube([(x, -t * 0.12, top - 0.05), (x, t * 0.2, top + 0.4), (x, t * 0.16, top + 0.62)], [0.07, 0.04, 0.004], "soot", sides=5)


def barrel(m, x, y, z=0.0, r=0.3, tall=0.7):
    pts = [(x, y, z), (x, y, z + tall * 0.5), (x, y, z + tall)]
    m.tube(pts, [r * 0.85, r, r * 0.85], "oak", sides=10)
    for k in (0.17, 0.8):
        m.tube([(x, y, z + tall * k), (x, y, z + tall * k + 0.06)], r * 0.98, "iron", sides=10)
    m.tube([(x, y, z + tall), (x, y, z + tall + 0.01)], r * 0.66, "soot", sides=10)


def crate(m, x, y, z=0.0, s=0.6, turn=0.0):
    r = rot_z(turn)
    m.box((x, y, z + s / 2), (s, s, s), "oak", r, bevel=0.03)
    for dz in (0.08, s - 0.08):
        m.box((x, y, z + dz), (s + 0.05, s + 0.05, 0.09), "oak_dark", r, bevel=0.02)
    m.box((x, y, z + s + 0.015), (s * 0.7, s * 0.7, 0.03), "oak_pale", r, bevel=0.01)


def sack(m, x, y, z=0.0, colour="linen", s=1.0):
    m.ball((x, y, z + 0.25 * s), (0.27 * s, 0.25 * s, 0.31 * s), colour, rough=0.07, floor=z)
    m.tube([(x, y, z + 0.5 * s), (x, y, z + 0.64 * s)], [0.07 * s, 0.11 * s], colour, sides=6)


def log_pile(m, x, y, along="x", rows=3, long=0.9, r=0.13):
    reach = np.array([long / 2, 0, 0]) if along == "x" else np.array([0, long / 2, 0])
    across = np.array([0, 1.0, 0]) if along == "x" else np.array([1.0, 0, 0])
    for row in range(rows):
        for i in range(rows - row):
            c = np.array([x, y, r + row * r * 1.7]) + across * (i - (rows - row - 1) / 2) * r * 2
            log(m, c - reach, c + reach, r)


def log(m, a, b, r, bark="bark"):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    m.tube([a, b], r, bark, sides=7)
    for end, d in ((a, unit(a - b)), (b, unit(b - a))):
        m.tube([end + d * 0.004, end + d * 0.02], r * 0.74, "oak_pale", sides=7)


def rock(m, centre, radii, colour="stone", rough=0.18, detail=1, shade=1.0):
    turn = rot_z(m.rng.uniform(0, math.tau)) @ rot_x(m.rng.uniform(-0.2, 0.2)) @ rot_y(m.rng.uniform(-0.2, 0.2))
    m.ball(centre, radii, colour, detail, rough, turn, shade, floor=0.0)


def flames(m, x, y, z, size=1.0, count=5, phase=0.0):
    for layer, (colour, scale) in enumerate((("ember", 1.0), ("flame", 0.68), ("flame_core", 0.38))):
        for i in range(count):
            a = math.tau * i / count
            wave = math.sin(phase * math.tau + i * 2.3 + layer)
            r = (0.17 if i else 0.0) * size * scale
            base = np.array([x + math.cos(a) * r, y + math.sin(a) * r, z])
            base += np.array([0.25, 0.25, 0.1]) * layer * 0.3 * size
            tall = size * scale * (0.72 + 0.25 * wave) * (1.35 if i == 0 else 0.8)
            lean = np.array([math.cos(a + wave), math.sin(a + wave), 0]) * 0.1 * size
            pts = [base, base + (0, 0, tall * 0.35), base + lean + (0, 0, tall)]
            m.tube(pts, [0.12 * size * scale, 0.17 * size * scale, 0.01], colour, sides=6, kind="glow")
