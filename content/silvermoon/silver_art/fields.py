"""Seeded scalar fields for the ground bake."""

import numpy as np


class Noise:
    def __init__(self, seed, size=256):
        self.size = size
        self.table = np.random.RandomState(seed).rand(size, size).astype(np.float32)

    def at(self, x, y):
        """Value noise in 0..1."""
        x0, y0 = np.floor(x), np.floor(y)
        fx, fy = (x - x0).astype(np.float32), (y - y0).astype(np.float32)
        fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
        i, j = x0.astype(np.int64) % self.size, y0.astype(np.int64) % self.size
        i1, j1 = (i + 1) % self.size, (j + 1) % self.size
        top = self.table[j, i] * (1 - fx) + self.table[j, i1] * fx
        low = self.table[j1, i] * (1 - fx) + self.table[j1, i1] * fx
        return top * (1 - fy) + low * fy

    def fbm(self, x, y, octaves=3):
        total, amount, weight = 0.0, 0.5, 0.0
        for k in range(octaves):
            total = total + self.at(x * 2**k + 17.3 * k, y * 2**k + 31.7 * k) * amount
            weight += amount
            amount *= 0.5
        return total / weight


def band(low, high, value):
    t = np.clip((value - low) / (high - low), 0, 1)
    return (t * t * (3 - 2 * t)).astype(np.float32)


def voronoi(noise, x, y):
    """Distance to the border between jittered cells, and a random value per cell."""
    cx, cy = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    first = np.full(x.shape, 9.0, np.float32)
    second = first.copy()
    tint = np.zeros(x.shape, np.float32)
    size, table = noise.size, noise.table
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            i, j = (cx + dx) % size, (cy + dy) % size
            px = cx + dx + 0.15 + 0.7 * table[j, i]
            py = cy + dy + 0.15 + 0.7 * table[(j + 97) % size, (i + 41) % size]
            d = np.hypot(px - x, py - y).astype(np.float32)
            closer = d < first
            second = np.where(closer, first, np.minimum(second, d))
            tint = np.where(closer, table[(j + 13) % size, (i + 7) % size], tint)
            first = np.where(closer, d, first)
    return second - first, tint
