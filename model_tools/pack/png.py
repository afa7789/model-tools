"""Deterministic PNG writer: no metadata, no timestamps."""

import struct
import zlib

import numpy as np


def _chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)


def write(path, image):
    """image: H x W x 3 or 4, floats in 0..1 (sRGB, straight alpha) or uint8."""
    if image.dtype != np.uint8:
        image = np.rint(np.clip(image, 0, 1) * 255).astype(np.uint8)
    height, width, channels = image.shape
    rows = image.reshape(height, -1)
    up = rows.copy()
    up[1:] = rows[1:] - rows[:-1]
    raw = np.hstack([np.full((height, 1), 2, dtype=np.uint8), up]).tobytes()
    colour_type = 6 if channels == 4 else 2
    header = struct.pack(">IIBBBBB", width, height, 8, colour_type, 0, 0, 0)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = _chunk(b"IHDR", header) + _chunk(b"IDAT", zlib.compress(raw, 6)) + _chunk(b"IEND", b"")
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + data)
