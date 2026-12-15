"""Generic tight alpha-crop shelf packer + optional Valve Dota 2 vertical value/highlight grade.

Keeps albedo, camera-space normal map, and world-Z height map 100% crop-for-crop aligned.
"""

import numpy as np

ATLAS_WIDTH = 4096
MARGIN = 2


def _inked_box(alpha: np.ndarray) -> tuple[int, int, int, int]:
    solid = alpha >= 0.5 / 255.0
    ys, xs = np.nonzero(solid.any(1))[0], np.nonzero(solid.any(0))[0]
    if not len(xs):
        return 0, 0, 1, 1
    h, w = alpha.shape
    return max(int(xs[0]) - MARGIN, 0), max(int(ys[0]) - MARGIN, 0), min(int(xs[-1]) + 1 + MARGIN, w), min(int(ys[-1]) + 1 + MARGIN, h)


def _place_shelves(sizes: list[tuple[int, int]], width: int) -> list[tuple[int, int]]:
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


def pack(sheet: np.ndarray, cell: tuple[int, int], across: int = ATLAS_WIDTH) -> tuple[np.ndarray, list[list[int]]]:
    """Crop every cell to its opaque alpha bbox and pack into shelves. Returns (atlas, records)."""
    cw, ch = cell
    frames = []
    for row in range(sheet.shape[0] // ch):
        for col in range(sheet.shape[1] // cw):
            frame = sheet[row * ch:(row + 1) * ch, col * cw:(col + 1) * cw]
            x0, y0, x1, y1 = _inked_box(frame[..., 3])
            frames.append((frame[y0:y1, x0:x1], x0, y0))
    spots = _place_shelves([piece.shape[:2] for piece, _, _ in frames], across)
    atlas_h = max(y + piece.shape[0] for (_, y), (piece, _, _) in zip(spots, frames))
    out = np.zeros((atlas_h, across, 4), dtype=np.float32)
    records = []
    for (x, y), (piece, left, top) in zip(spots, frames):
        h, w = piece.shape[:2]
        out[y:y + h, x:x + w] = piece
        records.append([x, y, w, h, left, top])
    return out, records


def repack(sheet: np.ndarray, cell: tuple[int, int], records: list[list[int]], across: int = ATLAS_WIDTH) -> np.ndarray:
    """Repack a sibling pass (normal or height) using the exact `records` returned by `pack`."""
    cw, ch = cell
    cols = sheet.shape[1] // cw
    atlas_h = max(y + h for _, y, _, h, _, _ in records)
    out = np.zeros((atlas_h, across) + sheet.shape[2:], dtype=np.float32)
    for i, (x, y, w, h, left, top) in enumerate(records):
        row, col = divmod(i, cols)
        y0, x0 = row * ch + top, col * cw + left
        out[y:y + h, x:x + w] = sheet[y0:y0 + h, x0:x0 + w]
    return out


def apply_dota_value_grade(alb: np.ndarray, nrm: np.ndarray, hgt: np.ndarray) -> np.ndarray:
    """Valve Dota 2 Character Art Guide: vertical bottom-to-top value ramp + top-plane rim + focal saturation."""
    out = alb.copy()
    mask = alb[..., 3] > 0.5
    if not mask.any():
        return out
    rgb = alb[..., :3]
    hz = hgt[..., 0]
    lo, hi = np.percentile(hz[mask], 5), np.percentile(hz[mask], 98)
    h_rel = np.clip((hz - lo) / max(hi - lo, 1e-4), 0.0, 1.0)
    ny = np.clip((nrm[..., 1] - 0.5) * 2.0, 0.0, 1.0)
    nz = np.clip((nrm[..., 2] - 0.5) * 2.0, 0.0, 1.0)
    top_light = np.clip(0.65 * ny + 0.35 * nz, 0.0, 1.0)
    graded = rgb * (0.80 + 0.44 * (h_rel ** 1.15))[..., None]
    rim = (top_light ** 1.4) * (0.25 + 0.75 * h_rel) * 0.11
    graded = graded + rim[..., None] * np.array([1.05, 1.02, 0.96], dtype=np.float32)
    luma = (0.2126 * graded[..., 0] + 0.7152 * graded[..., 1] + 0.0722 * graded[..., 2])[..., None]
    sat_mult = 0.88 + 0.40 * (h_rel ** 1.25)
    graded = luma + (graded - luma) * sat_mult[..., None]
    out[..., :3] = np.where(mask[..., None], np.clip(graded, 0.0, 1.0), rgb)
    return out
