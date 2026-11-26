"""Turns meshes into cells, sheets and manifest records."""

import math

import numpy as np

from . import pixel, projection as pj

STATIC_FACTOR = 3
SHEET_FACTOR = 2
# Grid instances sit far apart along the view axis, so none shades another.
DEPTH_STEP = 14.0
# Columns in one render. Wider, and the render passes 16384 pixels or the last cells step behind the camera.
BLOCK = 8


def bounds(meshes, shadow):
    points = []
    for mesh in meshes:
        verts = mesh.array()
        points.append(pj.plane(verts))
        if shadow:
            points.append(pj.plane(pj.cast_shadow(verts)))
    every = np.concatenate(points)
    return np.floor(every.min(0)).astype(int) - 2, np.ceil(every.max(0)).astype(int) + 2


def still(stage, mesh, shadow=False, outline=True, quantised=True):
    """Returns image and anchor (the pixel of the game origin)."""
    lo, hi = bounds([mesh], shadow)
    width, height = (hi - lo).tolist()
    stage.clear()
    stage.frame(lo[0], lo[1], width, height, STATIC_FACTOR)
    stage.add(mesh.array(), mesh)
    colour = stage.render()
    cast = shadow_pass(stage, [(pj.cast_shadow(mesh.array()), mesh)]) if shadow else None
    return pixel.sprite(colour, STATIC_FACTOR, cast, outline, quantised), (int(-lo[0]), int(-lo[1]))


def shadow_pass(stage, items):
    stage.clear()
    for verts, mesh in items:
        stage.add(verts, mesh, mask=True)
    return stage.render()


def shadow_mask(stage, mesh):
    """Coverage only, for shadows that are pressed into the ground."""
    flat = pj.cast_shadow(mesh.array())
    points = pj.plane(flat)
    lo = np.floor(points.min(0)).astype(int) - 2
    hi = np.ceil(points.max(0)).astype(int) + 2
    stage.clear()
    stage.frame(lo[0], lo[1], int(hi[0] - lo[0]), int(hi[1] - lo[1]), SHEET_FACTOR)
    stage.add(flat, mesh, mask=True)
    return pixel.box_down(stage.render()[..., 3:4], SHEET_FACTOR)[..., 0], (int(-lo[0]), int(-lo[1]))


def facing(direction):
    a = direction * math.pi / 4
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def grid(stage, rows, cell, anchor, shadow=True, outline=True, quantised=True, factor=SHEET_FACTOR, density=1):
    """rows: list of lists of (verts, mesh), one render for the whole block."""
    width, height = cell
    columns = max(len(row) for row in rows)
    if columns > BLOCK:
        starts = range(0, columns, BLOCK)
        blocks = [grid(stage, [row[at: at + BLOCK] for row in rows], cell, anchor, shadow, outline, quantised, factor, density) for at in starts]
        return np.concatenate(blocks, axis=1)
    stage.clear()
    stage.frame(-anchor[0], -anchor[1], width * columns, height * len(rows), factor * density)
    cast = []
    for r, row in enumerate(rows):
        for c, (verts, mesh) in enumerate(row):
            move = pj.RIGHT * (c * width / pj.PPU) + pj.DOWN * (r * height / pj.PPU)
            move = move + pj.TOWARD_CAMERA * DEPTH_STEP * (r * columns + c)
            stage.add(verts + move, mesh)
            if shadow:
                cast.append((pj.cast_shadow(verts) + move, mesh))
    colour = stage.render()
    covered = shadow_pass(stage, cast) if shadow else None
    return pixel.sprite(colour, factor, covered, outline, quantised)
