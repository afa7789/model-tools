"""Soft terrain masks from the vale's cells."""

import numpy as np

PAD = 46
PER_METRE = 4
CLASSES = {"grass": ".", "forest": ",", "road": "=", "village": ":", "field": '"', "cave": "#", "rock": "^"}
WET = {"water": "~vb", "ford": "v", "bridge": "b"}
BLUR = {"road": 0.45, "village": 0.8, "field": 0.45, "cave": 0.35, "rock": 0.35, "water": 0.65, "ford": 0.8, "bridge": 0.3}


class Terrain:
    def __init__(self, vale):
        self.rows = vale["terrain"]
        codes = np.array([[ord(c) for c in row] for row in self.rows])
        wide = np.full((codes.shape[0] + 2 * PAD, codes.shape[1] + 2 * PAD), ord(","))
        wide[PAD:-PAD, PAD:-PAD] = codes
        self._extend_river(wide, codes)
        fine = wide.repeat(PER_METRE, 0).repeat(PER_METRE, 1)
        self.masks = {}
        for name, letters in {**CLASSES, **WET}.items():
            mask = np.isin(fine, [ord(c) for c in letters]).astype(np.float32)
            self.masks[name] = blur(mask, BLUR.get(name, 1.4) * PER_METRE)

    @staticmethod
    def _extend_river(wide, codes):
        for row, where in ((codes[0], slice(0, PAD)), (codes[-1], slice(-PAD, None))):
            for x in np.nonzero(row == ord("~"))[0]:
                wide[where, PAD + x] = ord("~")

    def sample(self, name, x, y):
        mask = self.masks[name]
        u = np.clip((x + PAD) * PER_METRE - 0.5, 0, mask.shape[1] - 1.001)
        v = np.clip((y + PAD) * PER_METRE - 0.5, 0, mask.shape[0] - 1.001)
        i, j = u.astype(np.int64), v.astype(np.int64)
        fu, fv = (u - i).astype(np.float32), (v - j).astype(np.float32)
        top = mask[j, i] * (1 - fu) + mask[j, i + 1] * fu
        low = mask[j + 1, i] * (1 - fu) + mask[j + 1, i + 1] * fu
        return top * (1 - fv) + low * fv

    def code(self, x, y):
        i, j = int(np.floor(x)), int(np.floor(y))
        inside = 0 <= j < len(self.rows) and 0 <= i < len(self.rows[0])
        return self.rows[j][i] if inside else ","


def blur(mask, sigma):
    reach = int(sigma * 2.5) + 1
    kernel = np.exp(-0.5 * (np.arange(-reach, reach + 1) / sigma) ** 2)
    kernel = (kernel / kernel.sum()).astype(np.float32)
    for axis in (0, 1):
        pad = [(0, 0), (0, 0)]
        pad[axis] = (reach, reach)
        edged = np.pad(mask, pad, mode="edge")
        out = np.zeros_like(mask)
        for k, weight in enumerate(kernel):
            window = [slice(None), slice(None)]
            window[axis] = slice(k, k + mask.shape[axis])
            out += edged[tuple(window)] * weight
        mask = out
    return mask
