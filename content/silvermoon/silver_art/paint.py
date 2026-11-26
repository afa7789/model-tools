"""Colour of every ground pixel, layer over layer."""

import numpy as np

from . import palette
from .fields import Noise, band, voronoi


def tone(name, shade=1.0):
    return palette.srgb(name, shade).astype(np.float32)


def mix(a, b, t):
    return a + (b - a) * t[..., None]


class Painter:
    def __init__(self, terrain, vale):
        self.terrain = terrain
        self.width, self.height = vale["size"]
        self.hearth = next(
            ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
            for r in (s["rect"] for s in vale["sites"] if s["kind"] == "hearth")
        )
        self.warp_x, self.warp_y = Noise(11), Noise(12)
        self.broad, self.fine, self.cells = Noise(13), Noise(14), Noise(15)

    def colour(self, x, y):
        wx = x + (self.warp_x.fbm(x * 0.55, y * 0.55) - 0.5) * 1.7
        wy = y + (self.warp_y.fbm(x * 0.55, y * 0.55) - 0.5) * 1.7
        weight = {name: self.terrain.sample(name, wx, wy) for name in self.terrain.masks}
        # Collision follows the cells, so rock and water keep nearly exact outlines.
        for name in ("rock", "cave", "water", "bridge"):
            weight[name] = self.terrain.sample(name, (x * 3 + wx) / 4, (y * 3 + wy) / 4)
        grain = self.fine.fbm(x * 4.5, y * 4.5, 2)
        out = self.meadow(x, y, weight, grain)
        for layer in (self.trampled, self.road, self.field, self.mine, self.plaza, self.river):
            out = layer(out, x, y, weight, grain)
        return self.beyond(out, x, y)

    def meadow(self, x, y, w, grain):
        n = self.broad.fbm(x * 0.22, y * 0.22)
        out = mix(tone("grass", 0.82), tone("grass", 0.98), band(0.25, 0.75, n))
        out = mix(out, tone("grass_dry", 0.82), band(0.58, 0.78, self.broad.fbm(x * 0.4 + 40, y * 0.4)))
        out = mix(out, tone("dirt", 0.85), band(0.70, 0.76, self.broad.fbm(x * 0.8, y * 0.8 + 70)) * 0.8)
        litter = mix(tone("forest", 1.0), tone("mud", 0.95), band(0.35, 0.8, self.broad.fbm(x * 0.7 + 9, y * 0.7)) * 0.75)
        speck = self.fine.at(x * 9, y * 9)
        litter = mix(litter, tone("leather", 0.85), band(0.86, 0.88, speck) * 0.5)
        litter = mix(litter, tone("grass", 0.72), band(0.6, 0.7, n))
        out = mix(out, litter, band(0.3, 0.75, w["forest"]))
        out *= (0.9 + 0.2 * grain)[..., None]
        return mix(out, tone("grass_dry", 0.95), band(0.90, 0.92, self.fine.at(x * 11 + 5, y * 11)) * 0.5)

    def trampled(self, out, x, y, w, grain):
        n = self.broad.fbm(x * 0.45 + 3, y * 0.45 + 8)
        soil = mix(tone("dirt", 0.88), tone("dirt", 1.06), band(0.3, 0.72, n))
        soil = mix(soil, tone("mud", 0.95), band(0.66, 0.72, self.broad.fbm(x * 0.9, y * 0.9)) * 0.8)
        soil *= (0.92 + 0.16 * grain)[..., None]
        soil = mix(soil, tone("thatch", 0.9), band(0.9, 0.92, self.fine.at(x * 3, y * 14)) * 0.6)
        amount = band(0.42, 0.56, w["village"] + (grain - 0.5) * 0.35)
        return mix(out, soil, amount * (1 - band(0.68, 0.76, n) * 0.5))

    def road(self, out, x, y, w, grain):
        edge = w["road"] + (grain - 0.5) * 0.3
        out = mix(out, tone("mud", 0.9), band(0.22, 0.36, edge) * 0.65)
        n = self.broad.fbm(x * 1.1, y * 1.1)
        packed = mix(tone("dirt", 0.92), tone("dirt", 1.12), band(0.3, 0.7, n)) * (0.93 + 0.14 * grain)[..., None]
        packed = mix(packed, tone("stone", 1.05), band(0.88, 0.9, self.fine.at(x * 7, y * 7)) * 0.75)
        return mix(out, packed, band(0.42, 0.56, edge))

    def field(self, out, x, y, w, grain):
        furrow = np.sin((y + (self.broad.at(x * 0.5, y * 0.1) - 0.5) * 0.5) * np.pi * 2 / 0.9)
        soil = mix(tone("mud", 0.85), tone("dirt", 1.0), band(-0.5, 0.6, furrow)) * (0.88 + 0.22 * grain)[..., None]
        sprout = band(0.5, 0.9, furrow) * band(0.72, 0.8, self.fine.at(x * 7, y * 7))
        soil = mix(soil, tone("grass_dry", 0.85), sprout)
        return mix(out, soil, band(0.45, 0.55, w["field"]))

    def mine(self, out, x, y, w, grain):
        gap, tint = voronoi(self.cells, x * 0.9, y * 0.9)
        rock = mix(tone("ash", 0.8), tone("stone_cool", 0.75), tint) * (0.6 + 0.4 * band(0.02, 0.14, gap))[..., None]
        out = mix(out, rock, band(0.35, 0.55, w["rock"] + (grain - 0.5) * 0.2))
        n = self.broad.fbm(x * 0.9, y * 0.9)
        floor = mix(tone("mud", 0.8), tone("stone", 0.72), band(0.3, 0.75, n)) * (0.86 + 0.24 * grain)[..., None]
        floor = mix(floor, tone("rust_ore", 0.65), band(0.94, 0.95, self.fine.at(x * 6, y * 6)) * 0.6)
        return mix(out, floor, band(0.42, 0.56, w["cave"] + (grain - 0.5) * 0.2))

    def plaza(self, out, x, y, w, grain):
        away = np.hypot(x - self.hearth[0], y - self.hearth[1]) + (self.broad.fbm(x * 0.7, y * 0.7) - 0.5) * 2.6
        amount = 1 - band(3.5, 4.4, away)
        gap, tint = voronoi(self.cells, x * 1.9, y * 1.9)
        stone = mix(tone("stone", 0.72), tone("stone", 0.92), tint)
        stone = mix(stone, tone("moss_stone", 0.8), band(0.72, 0.8, tint))
        stone = mix(tone("mud", 0.82), stone * (0.93 + 0.14 * grain)[..., None], band(0.03, 0.12, gap))
        stone = mix(stone, tone("soot", 1.1), (1 - band(1.0, 1.8, away)) * 0.6)
        return mix(out, stone, amount * band(0.3, 0.5, w["village"]))

    def river(self, out, x, y, w, grain):
        wet = w["water"] + (grain - 0.5) * 0.1
        out = mix(out, tone("mud", 0.9), band(0.12, 0.22, wet) * 0.85)
        out = mix(out, tone("mud", 0.7), band(0.3, 0.36, wet))
        water = mix(tone("water", 1.05), tone("water", 0.86), band(0.55, 0.8, wet))
        water = mix(water, tone("water", 0.68), band(0.82, 0.95, wet) * band(0.3, 0.7, self.broad.fbm(x * 0.5, y * 0.25)))
        flow = self.fine.fbm(x * 2.6 + np.sin(y * 0.8) * 0.8, y * 0.55, 2)
        water = mix(water, tone("water_pale", 0.8), band(0.66, 0.69, flow) * 0.75)
        water = mix(water, tone("water", 0.8), (1 - band(0.28, 0.32, flow)) * 0.6)
        water = self.shallows(water, x, y, w, grain, flow)
        water = mix(water, tone("water_pale", 0.95), band(0.48, 0.5, wet) * (1 - band(0.53, 0.56, wet)) * 0.6)
        return mix(out, water, band(0.46, 0.49, wet))

    def shallows(self, water, x, y, w, grain, flow):
        gap, tint = voronoi(self.cells, x * 2.3, y * 2.3)
        bed = mix(tone("dirt", 0.95), tone("stone", 1.05), tint)
        bed = mix(tone("mud", 0.8), bed, band(0.04, 0.2, gap))
        bed = mix(bed, tone("water", 1.2), 0.42 + 0.3 * grain)
        bed = mix(bed, tone("water_pale", 1.1), band(0.72, 0.75, flow) * 0.5)
        return mix(water, bed, band(0.3, 0.6, w["ford"]))

    def beyond(self, out, x, y):
        outside = np.maximum.reduce([-x, x - self.width, -y, y - self.height])
        dark = mix(out, out * np.array([0.5, 0.56, 0.62], np.float32), band(-1.5, 7.0, outside))
        return dark
