"""The shared pixel pass: hard alpha, palette, one-pixel dark rim, no halos."""

import numpy as np

from . import palette

SHADOW_RGB = np.array([0.075, 0.078, 0.115], dtype=np.float32)
SHADOW_ALPHA = 0.30


def box_down(image, factor):
    h, w = image.shape[0] // factor, image.shape[1] // factor
    clipped = image[: h * factor, : w * factor]
    return clipped.reshape(h, factor, w, factor, -1).mean(axis=(1, 3))


def premultiplied_down(rgba, factor):
    rgb = rgba[..., :3] * rgba[..., 3:4]
    small = box_down(np.concatenate([rgb, rgba[..., 3:4]], axis=-1), factor)
    alpha = small[..., 3:4]
    return np.concatenate([small[..., :3] / np.maximum(alpha, 1e-4), alpha], axis=-1)


def shifted(mask, dy, dx, fill=False):
    out = np.full_like(mask, fill)
    h, w = mask.shape[:2]
    src = mask[max(-dy, 0): h - max(dy, 0), max(-dx, 0): w - max(dx, 0)]
    out[max(dy, 0): h - max(-dy, 0), max(dx, 0): w - max(-dx, 0)] = src
    return out


def rim(solid):
    """1 at silhouette pixels on the lit side, 2 on the shaded side."""
    right_open = ~shifted(solid, 0, -1)
    below_open = ~shifted(solid, -1, 0)
    left_open = ~shifted(solid, 0, 1)
    above_open = ~shifted(solid, 1, 0)
    shaded = solid & (right_open | below_open)
    lit = solid & (left_open | above_open) & ~shaded
    return lit * 1 + shaded * 2


def sprite(render, factor, shadow=None, outline=True, quantised=True):
    small = premultiplied_down(render, factor)
    solid = small[..., 3] >= 0.5
    rgb = small[..., :3].copy()
    if outline:
        edge = rim(solid)
        rgb[edge == 1] *= 0.80
        rgb[edge == 2] *= 0.58
    if quantised:
        rgb = palette.quantise(rgb)
    out = np.zeros_like(small)
    out[solid, :3] = rgb[solid]
    out[solid, 3] = 1.0
    if shadow is not None:
        cast = (box_down(shadow[..., 3:4], factor)[..., 0] >= 0.5) & ~solid
        out[cast, :3] = SHADOW_RGB
        out[cast, 3] = SHADOW_ALPHA
    return out


def smooth(render, factor):
    """For icons and portraits: anti-aliased, still no halo."""
    small = premultiplied_down(render, factor)
    small[small[..., 3] < 0.02] = 0
    return small


def over(base, top, x, y):
    """Straight-alpha composite of `top` onto `base` in place, clipped."""
    h, w = top.shape[:2]
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, base.shape[1]), min(y + h, base.shape[0])
    if x0 >= x1 or y0 >= y1:
        return
    src = top[y0 - y: y1 - y, x0 - x: x1 - x]
    dst = base[y0:y1, x0:x1]
    a = src[..., 3:4]
    if dst.shape[-1] == 3:
        dst[...] = src[..., :3] * a + dst * (1 - a)
        return
    alpha = a + dst[..., 3:4] * (1 - a)
    dst[..., :3] = (src[..., :3] * a + dst[..., :3] * dst[..., 3:4] * (1 - a)) / np.maximum(alpha, 1e-5)
    dst[..., 3:4] = alpha
