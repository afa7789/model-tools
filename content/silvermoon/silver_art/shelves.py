"""Animation sheets are mostly air, so each frame is cropped to its ink before it ships.

The game uploads the result as it is: nothing is decoded only to be thrown away.
"""

import numpy as np

ATLAS_WIDTH = 4096
# Clear pixels kept round the ink, for the outline shader.
MARGIN = 2


def pack(sheet, cell, across=ATLAS_WIDTH):
    """Returns the packed image and, per frame in reading order, x, y, w, h and the offset in its cell."""
    width, height = cell
    frames = []
    for row in range(sheet.shape[0] // height):
        for col in range(sheet.shape[1] // width):
            frame = sheet[row * height: (row + 1) * height, col * width: (col + 1) * width]
            x0, y0, x1, y1 = _inked(frame[..., 3])
            frames.append((frame[y0:y1, x0:x1], x0, y0))
    crops = _place([piece.shape[:2] for piece, _, _ in frames], across)
    out = np.zeros((max(y + piece.shape[0] for (_, y), (piece, _, _) in zip(crops, frames)), across, 4), np.float32)
    records = []
    for (x, y), (piece, left, top) in zip(crops, frames):
        h, w = piece.shape[:2]
        out[y: y + h, x: x + w] = piece
        records.append([x, y, w, h, left, top])
    return out, records


def unpack(atlas, record, cell):
    """One frame back in its cell."""
    x, y, w, h, left, top = record
    out = np.zeros((cell[1], cell[0], 4), np.float32)
    out[top: top + h, left: left + w] = atlas[y: y + h, x: x + w]
    return out


def _inked(alpha):
    # What survives eight bits, as the game will see it.
    solid = alpha >= 0.5 / 255
    ys, xs = np.nonzero(solid.any(1))[0], np.nonzero(solid.any(0))[0]
    if not len(xs):
        return 0, 0, 1, 1
    height, width = alpha.shape
    x0, y0 = max(int(xs[0]) - MARGIN, 0), max(int(ys[0]) - MARGIN, 0)
    return x0, y0, min(int(xs[-1]) + 1 + MARGIN, width), min(int(ys[-1]) + 1 + MARGIN, height)


def _place(sizes, width):
    """Tallest first keeps the shelves full; each frame still gets its own answer back."""
    spots = [(0, 0)] * len(sizes)
    x = y = shelf = 0
    for i in sorted(range(len(sizes)), key=lambda k: (-sizes[k][0], k)):
        h, w = sizes[i]
        if x + w > width:
            x, y, shelf = 0, y + shelf, 0
        spots[i] = (x, y)
        x += w
        shelf = max(shelf, h)
    return spots
