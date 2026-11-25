"""BC1 and BC3 in DDS: a quarter of the memory, read by the GPU as it is.

Range-fit along the principal axis of each block. Deterministic; numpy only.
"""

import struct

import numpy as np

CAPS_TEXTURE = 0x1000
FLAGS = 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000
FOURCC = 0x4
WEIGHTS = np.array([1.0, 0.0, 2 / 3, 1 / 3], np.float32)


def write(path, image):
    """image: H x W x 3 (BC1) or 4 (BC3), floats in 0..1. Padded to multiples of four."""
    values = np.clip(image, 0, 1).astype(np.float32)
    down, across = -values.shape[0] % 4, -values.shape[1] % 4
    values = np.pad(values, ((0, down), (0, across), (0, 0)), mode="edge")
    height, width, channels = values.shape
    blocks = values.reshape(height // 4, 4, width // 4, 4, channels).swapaxes(1, 2).reshape(-1, 16, channels)
    solid = blocks[..., 3] > 0.5 / 255 if channels == 4 else np.ones(blocks.shape[:2], bool)
    data = colour_blocks(blocks[..., :3] * 255, solid)
    if channels == 4:
        data = np.concatenate([alpha_blocks(blocks[..., 3] * 255), data], axis=1)
    code = b"DXT5" if channels == 4 else b"DXT1"
    header = struct.pack("<7I44x", 124, FLAGS, height, width, data.size, 0, 0)
    header += struct.pack("<2I4s5I", 32, FOURCC, code, 0, 0, 0, 0, 0) + struct.pack("<5I", CAPS_TEXTURE, 0, 0, 0, 0)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"DDS " + header + data.tobytes())


def colour_blocks(rgb, solid):
    count = np.maximum(solid.sum(1), 1)[:, None]
    mean = (rgb * solid[..., None]).sum(1) / count
    spread = (rgb - mean[:, None]) * solid[..., None]
    axis = principal(np.einsum("nki,nkj->nij", spread, spread))
    along = np.einsum("nki,ni->nk", spread, axis)
    high = to565(mean + axis * along.max(1)[:, None])
    low = to565(mean + axis * along.min(1)[:, None])
    # Four colours only while the first endpoint is the larger.
    first, second = np.maximum(high, low), np.minimum(high, low)
    ends = from565(first)[:, None], from565(second)[:, None]
    ramp = ends[0] * WEIGHTS[:, None] + ends[1] * (1 - WEIGHTS[:, None])
    picked = ((rgb[:, :, None] - ramp[:, None]) ** 2).sum(-1).argmin(-1).astype(np.uint32)
    picked[first == second] = 0
    bits = (picked << (2 * np.arange(16, dtype=np.uint32))).sum(1).astype(np.uint32)
    out = np.empty((len(rgb), 8), np.uint8)
    out[:, 0:2] = first.astype("<u2").reshape(-1, 1).view(np.uint8)
    out[:, 2:4] = second.astype("<u2").reshape(-1, 1).view(np.uint8)
    out[:, 4:8] = bits.astype("<u4").reshape(-1, 1).view(np.uint8)
    return out


def principal(spread):
    axis = np.tile(np.array([0.577, 0.578, 0.576], np.float32), (len(spread), 1))
    for _ in range(6):
        turned = np.einsum("nij,nj->ni", spread, axis)
        size = np.linalg.norm(turned, axis=1, keepdims=True)
        axis = np.where(size > 1e-4, turned / np.maximum(size, 1e-4), axis)
    return axis


def to565(rgb):
    five, six = np.rint(np.clip(rgb, 0, 255) / 255 * 31), np.rint(np.clip(rgb, 0, 255) / 255 * 63)
    return ((five[:, 0].astype(np.uint32) << 11) | (six[:, 1].astype(np.uint32) << 5) | five[:, 2].astype(np.uint32)).astype(np.uint16)


def from565(packed):
    r, g, b = (packed >> 11) & 31, (packed >> 5) & 63, packed & 31
    return np.stack([(r << 3) | (r >> 2), (g << 2) | (g >> 4), (b << 3) | (b >> 2)], axis=1).astype(np.float32)


def alpha_blocks(alpha):
    alpha = np.rint(alpha).astype(np.int32)
    high, low = alpha.max(1), alpha.min(1)
    steps = np.rint((high[:, None] - alpha) * 7 / np.maximum(high - low, 1)[:, None]).astype(np.int64)
    # Code 0 is the high end, 1 the low; 2 to 7 walk down between them.
    codes = np.where(steps == 0, 0, np.where(steps == 7, 1, steps + 1)).astype(np.uint64)
    bits = (codes << (3 * np.arange(16, dtype=np.uint64))).sum(1).astype("<u8")
    out = np.empty((len(alpha), 8), np.uint8)
    out[:, 0], out[:, 1] = high, low
    out[:, 2:] = bits.reshape(-1, 1).view(np.uint8)[:, :6]
    return out
