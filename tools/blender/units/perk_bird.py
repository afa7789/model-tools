"""Feathered Friend (perk_bird, family bird), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/perk_bird.py OUT_ID=perk_bird-v2 tools/blender/hand_review.sh perk_bird bird

Same skeleton, pose constants, palette hues and build call as tools/blender/units/perk_bird.py. The unit is ~6
game pixels, so it stays four colour masses: pale wings, charcoal primaries and tail, the gold crest, the orange beak,
on a dark-grey body. Construction: the body is ONE swept skin from the tail root through the breast up the neck,
soft ring by ring on the spine and neck bones, with a pale belly painted by section edge. The head is a sculpted
hull under a gold feathered crest: a crown that hugs the skull, its front edge set back as the brow over each eye,
and three broad points swept back over the nape; the beak is two mandibles. Each wing is one
airfoil skin (thick leading edge, pale, three broad secondary points on the trailing edge) soft across the wrist and
buried in the body at the root, with a joint mass on the shoulder pivot, and three broad blunt charcoal primaries
on the hand. The tail is a fan of three broad feathers; the feet are shanks with three toes forward and one back.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S
import hand_unit as H
from hand_shapes import X, Y, Z

PALETTE = {     # the original's tones, plus a shade step of each mass and a pale belly (a value step under the wings)
    "body": 0x4C564E, "wing_lt": 0xD6DEC2, "feather": 0x2E3430, "beak": 0xEC7C22,
    "gold": 0xF2B21C, "eye": 0x2A2420, "claw": 0x3C3632,
    "body_dk": 0x404942, "belly": 0xA4AB8E, "wing_md": 0xB9C1A5, "feather_dk": 0x262B28, "beak_dk": 0xC45E18,
    "gold_dk": 0xC98C12,
}
SH, WR, TIP = (0.42, 1.05, 0.15), (1.0, 1.1, -0.05), (1.65, 1.0, -0.45)
TAIL = [(0, 0.62, -0.45), (0, 0.6, -0.8), (0, 0.58, -1.1), (0, 0.56, -1.35)]
LEG = ((0.12, 0.3, 0.1), (0.12, 0.15, 0.12), (0.12, 0.03, 0.15))
S1, S2, N1, N2 = "spine.1", "spine.2", "neck.1", "neck.2"
WING = ("wing_lt", "wing_lt", "wing_md")
CAP = ("gold", "gold", "gold_dk")
QUILL = ("feather", "feather", "feather_dk")


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def ramp(value, bones, cuts, half):
    """Weights along a chain: bones[i] up to cuts[i], blended over +-half round each cut."""
    for i, c in enumerate(cuts):
        if value < c - half:
            return {bones[i]: 1.0}
        if value <= c + half:
            w = (value - (c - half)) / (2 * half)
            return {bones[i]: 1.0 - w, bones[i + 1]: w}
    return {bones[-1]: 1.0}


# the trunk: tail root -> belly -> breast -> up the neck; (centre, half width, reach up, reach down), weights
TRUNK = [
    ((0, 0.75, -0.68), 0.1, 0.07, 0.07, {S1: 1}),
    ((0, 0.72, -0.52), 0.25, 0.24, 0.24, {S1: 1}),
    ((0, 0.68, -0.3), 0.4, 0.43, 0.46, {S1: 1}),
    ((0, 0.67, -0.02), 0.47, 0.52, 0.54, {S1: 0.5, S2: 0.5}),
    ((0, 0.7, 0.22), 0.45, 0.5, 0.5, {S2: 1}),
    ((0, 0.8, 0.4), 0.38, 0.42, 0.38, {S2: 1}),             # the breast, rounding up into the neck
    ((0, 1.0, 0.47), 0.3, 0.3, 0.28, {S2: 0.5, N1: 0.5}),
    ((0, 1.2, 0.46), 0.25, 0.25, 0.24, {N1: 1}),
    ((0, 1.34, 0.42), 0.2, 0.2, 0.2, {N2: 1}),
]
BELLY = (6, 7, 8, 9, 10)    # section edges (of 12) under the trunk and up the breast: the pale belly
FLANK = (5, 11)             # the breast's sides ahead of the wings, the belly facets the match camera sees


def trunk():
    sections = [s[:4] for s in TRUNK]
    S.sweep(S1, "body", sections, sides=12, weights=[s[4] for s in TRUNK],
            paint=lambda k, i: "belly" if (i in BELLY and 1 <= k <= 7) or (i in FLANK and 3 <= k <= 5) else None)


def head():
    """A round skull, the gold feathered crest on its crown (its front edge the brow), an eye under it, two mandibles."""
    skull = [(0, 1.44, 0.06), (0, 1.66, 0.3), (0, 1.58, 0.58), (0, 1.42, 0.68), (0, 1.16, 0.6), (0, 1.06, 0.36),
             (0, 1.2, 0.1), (0.3, 1.34, 0.4), (0.27, 1.52, 0.3), (0.24, 1.2, 0.32), (0.2, 1.36, 0.62),
             (0.2, 1.5, 0.12), (0.18, 1.58, 0.48), (0.14, 1.18, 0.56), (0.18, 1.26, 0.1)]
    S.hull("head", ("body", "body", "body_dk"), both(skull))
    crown = [(0, 1.58, 0.5), (0.16, 1.55, 0.46), (0.25, 1.53, 0.3), (0.2, 1.5, 0.08), (0, 1.48, 0.02),
             (0.14, 1.66, 0.36), (0.16, 1.66, 0.12), (0, 1.71, 0.3), (0, 1.69, 0.08)]
    S.hull("head", CAP, both(crown))         # hugs the skull; its front edge, set back, is the brow over each eye
    crest = [(0, 0.26, [(0, 1.68, 0.36), (0, 1.75, 0.04), (0, 1.64, -0.24), (0, 1.47, -0.42)]),
             (1, 0.21, [(0.12, 1.63, 0.34), (0.22, 1.66, 0.06), (0.28, 1.56, -0.16), (0.3, 1.42, -0.3)]),
             (-1, 0.21, [(-0.12, 1.63, 0.34), (-0.22, 1.66, 0.06), (-0.28, 1.56, -0.16), (-0.3, 1.42, -0.3)])]
    for s, w, path in crest:    # three broad points swept back over the nape; the outer two tilt up, crown points
        sections = [(c, w * f, 0.07, 0.05) for c, f in zip(path, (0.8, 1.0, 0.8, 0.3))]
        S.loft("head", CAP, sections, sides=4, shape="point", side=(s, 0.25 * abs(s), 0) if s else X, front=Y)
    for s in (-1, 1):
        S.hull("head", "eye", S.ball((s * 0.26, 1.38, 0.55), (0.06, 0.11, 0.1), n=10))
    upper = [(0.23, 1.47, 0.5), (0.23, 1.29, 0.52), (0, 1.55, 0.5), (0.16, 1.45, 0.86), (0.15, 1.31, 0.88),
             (0, 1.5, 0.88), (0.05, 1.32, 1.12), (0, 1.3, 1.17), (0, 1.22, 1.13)]
    S.hull("head", ("beak", "beak", "beak_dk"), both(upper))
    lower = [(0.17, 1.3, 0.6), (0.15, 1.19, 0.58), (0, 1.16, 0.6), (0.07, 1.25, 0.94), (0, 1.21, 0.95), (0, 1.26, 0.99)]
    S.hull("head", "beak_dk", both(lower))


def tail():
    """Three broad, blunt feathers fanned from the tail root; the middle one on top."""
    bones = ("tail.1", "tail.2", "tail.3")
    for dx, dy in ((-1, -0.02), (1, -0.02), (0, 0.0)):
        root, end = (dx * 0.05, 0.72 + dy, -0.45), (dx * 0.34, 0.62 + dy, -1.36)
        sections = [(tuple(a + (b - a) * t for a, b in zip(root, end)), w, 0.04, 0.03)
                    for t, w in ((0.0, 0.12), (0.35, 0.22), (0.85, 0.27), (1.0, 0.16))]
        for part in S.loft("tail.1", QUILL, sections, sides=4, shape="point", side=across(root, end), front=Y):
            H.soft(part, lambda p: ramp(-p[2], bones, (0.8, 1.1), 0.1))


def across(a, b):
    """The across direction of a flat feather lying from a to b."""
    run = (b[0] - a[0], 0.0, b[2] - a[2])
    return (-run[2], 0.0, run[0]) if run[2] < 0 else (run[2], 0.0, -run[0])


def legs():
    for s, n in ((1, 1), (-1, 2)):
        hip, knee, foot = (flip(p, s) for p in LEG)
        up, low = f"leg{n}.upper", f"leg{n}.lower"
        S.limb(up, "body", hip, knee, 0.1, 0.065, sides=6)                     # feathered thigh
        S.joint(low, "claw", knee, 0.05, 0.05, grow=1.2, n=8)
        S.limb(low, "claw", knee, foot, 0.05, 0.04, sides=5)
        x = foot[0]
        for dx, dz in ((-0.08, 0.17), (0.0, 0.21), (0.08, 0.17), (0.0, -0.12)):
            S.limb(low, "claw", foot, (x + dx, 0.015, foot[2] + dz), (0.045, 0.03), (0.015, 0.012), sides=4)


SECTION = ((0.0, 0.0), (0.2, 0.6), (0.55, 0.35), (1.0, -0.15), (0.55, -0.18), (0.2, -0.4))   # chord share, thickness share
WING_RINGS = [  # span x, height, leading edge z, smooth chord end z, trailing point z, thickness, weights (up / low / body)
    (0.18, 0.98, 0.3, -0.4, -0.4, 0.16, "body"),
    (0.42, 1.06, 0.32, -0.62, -0.62, 0.16, "up"),
    (0.58, 1.09, 0.3, -0.7, -0.58, 0.15, "up"),      # notch between two secondaries: only the trailing point moves
    (0.72, 1.1, 0.26, -0.8, -0.8, 0.14, "up"),
    (0.86, 1.1, 0.2, -0.83, -0.7, 0.13, "up"),       # notch
    (1.0, 1.1, 0.14, -0.86, -0.86, 0.12, "mid"),
    (1.12, 1.08, 0.08, -0.82, -0.82, 0.1, "low"),
    (1.2, 1.07, 0.03, -0.7, -0.7, 0.08, "low"),
]
PRIMARIES = [   # root, tip, half width: three broad blunt flight feathers on the hand
    ((1.08, 1.06, 0.02), (1.66, 1.0, -0.18), 0.19),
    ((1.08, 1.05, -0.3), (1.68, 0.99, -0.52), 0.2),
    ((1.04, 1.04, -0.56), (1.52, 0.99, -0.88), 0.19),
]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    names = {"body": {S2: 1.0}, "up": {up: 1.0}, "mid": {up: 0.5, low: 0.5}, "low": {low: 1.0}}
    rings = []
    for x, y, le, env, te, t, _ in WING_RINGS:
        c = le - env        # the inner points follow the smooth chord, so the notches do not twist the top facets
        rings.append([(s * x, y + t * k, te if a == 1.0 else le - c * a) for a, k in SECTION])
    S.skin(up, WING, rings, weights=[names[r[6]] for r in WING_RINGS])
    S.joint(up, WING, flip(SH, s), 0.17, 0.17, grow=1.05)                        # shoulder: the pivot inside a covert
    for root, tip, w in PRIMARIES:
        a, b = flip(root, s), flip(tip, s)
        sections = [(tuple(p + (q - p) * k for p, q in zip(a, b)), w * f, 0.05, 0.04)
                    for k, f in ((0.0, 0.7), (0.35, 1.0), (0.85, 0.95), (1.0, 0.55))]
        S.loft(low, QUILL, sections, sides=4, shape="point", side=Z, front=Y)


def make():
    trunk()
    head()
    tail()
    legs()
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"spine.1": ((0, 0.68, -0.55), (0, 0.66, 0.1)), "spine.2": ((0, 0.66, 0.1), (0, 0.7, 0.48)),
           "neck.1": ((0, 1.0, 0.3), (0, 1.2, 0.38)), "neck.2": ((0, 1.2, 0.38), (0, 1.32, 0.4)),
           "head": ((0, 1.32, 0.4), (0, 1.36, 0.95))}
    for i in range(3):
        out[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 1), (-1, 2)):
        out[f"leg{n}.upper"] = (flip(LEG[0], s), flip(LEG[1], s))
        out[f"leg{n}.lower"] = (flip(LEG[1], s), flip(LEG[2], s))
        out[f"wing{n}.upper"] = (flip(SH, s), flip(WR, s))
        out[f"wing{n}.lower"] = (flip(WR, s), flip(TIP, s))
    return out


H.build("perk_bird", "bird", PALETTE, make, joints())
