"""Elemental da Agua Menor (h02W, family wraith), v2 as a LIGHT FINISHING PASS of the original
(tools/blender/units/h02W.py): same wave, same rings, same palette, same pose, same pieces in the same places.

    UNIT_SCRIPT=tools/v2/units/h02W.py OUT_ID=h02W-v2 tools/blender/hand_review.sh h02W wraith

The original is already one lofted skin per volume (hand_parts_water). Only the finish changes:
- the pool, seven stacked discs (a main disc and five lobes running through each other, plus the wet patch), is
  ONE low skin on the same lobed outline, with the same wet patch inside;
- the wave keeps its rings; its facets that look up (the back slope and the top of the crest) take the pool's
  lighter cyan, so the one-tone mass has a top tone for the match camera (no new tone in the palette);
- the curl's tip closes in a small round end instead of a flat six-sided cut.
The foam roll and the two jets (arms) are the original's own calls, untouched: the grip measure reads the same
geometry on the forearm bones.
"""
import math
import pathlib
import sys

import bmesh

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_parts_water as W  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's, unchanged
    "deep": 0x0F4852, "body_dk": 0x166C7C, "body": 0x1E93A4, "lt": 0x62D2D8, "foam": 0xEAF8F4, "pool": 0x2FA3B6,
}
K, HEIGHT = 0.98, 2.5
W.setup(K, HEIGHT)

BODY = [((0.04, -0.2), (0.9, 0.8)), ((0.26, -0.22), (0.8, 0.76)), ((0.62, -0.24), (0.7, 0.72)),
        ((1.0, -0.16), (0.64, 0.62)), ((1.38, -0.02), (0.62, 0.56)), ((1.72, 0.18), (0.58, 0.5)),
        ((2.0, 0.42), (0.52, 0.42)), ((2.24, 0.7), (0.48, 0.34)), ((2.34, 1.02), (0.46, 0.27))]
HOOK = [((2.34, 1.02), (0.46, 0.27)), ((2.22, 1.34), (0.44, 0.22)), ((1.98, 1.48), (0.38, 0.18)), ((1.78, 1.42), (0.24, 0.12))]
TIP = [((1.71, 1.385), (0.13, 0.065))]      # the curl's end closes round (the original stopped in a flat cut)
SH = {"L": (0.46, 1.36, 0.08), "R": (-0.46, 1.36, 0.08)}
EL = {"L": (0.69, 0.92, 0.3), "R": (-0.69, 0.92, 0.3)}
WR = {"L": (0.72, 0.52, 0.6), "R": (-0.72, 0.52, 0.6)}
LOBES = [(40, 0.72, 0.3), (140, 0.7, 0.3), (220, 0.68, 0.28), (305, 0.72, 0.3), (0, 0.9, 0.26)]
# how many facets of each band, the ones that look most up and back, take the top tone: a sheet of lighter water
# that runs down the whole back from the crest to the pool (a cut across one ring read as a cap, steps as a T)
SHEEN = [4, 4, 4, 4, 4, 4, 4, 6, 6, 6, 4, 0]


def wave(rings, tone="body", top="pool", sides=14):
    """W.mass's own skin (same rings, same frames, same soft weights, shaded round), its up-facing facets in `top`."""
    k = W.STATE["k"]
    centres = [H.to_blender((0.0, y * k, z * k)) for (y, z), _ in rings]
    bm = bmesh.new()
    loops = []
    for (u, v), c, (_, (ru, rv)) in zip(W._frames(centres), centres, rings):
        loops.append([bm.verts.new(c + u * ru * k * math.cos(2 * math.pi * (j + 0.5) / sides)
                                   + v * rv * k * math.sin(2 * math.pi * (j + 0.5) / sides)) for j in range(sides)])
    for a, b in zip(loops, loops[1:]):
        for j in range(sides):
            bm.faces.new((a[j], a[(j + 1) % sides], b[(j + 1) % sides], b[j]))
    bm.faces.new(loops[0][::-1])
    bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    bm.faces.index_update()
    tones = [tone] * len(bm.faces)
    for band, n in enumerate(SHEEN):        # the faces were made band by band, `sides` to a band
        faces = sorted(bm.faces[band * sides:(band + 1) * sides], key=lambda f: -(f.normal.z + f.normal.y))
        for f in faces[:n]:
            tones[f.index] = top
    for part in S._parts(bm, "spine", tones):
        H.soft(H.rounded(part), W.flow)


def _reach(a, radius):
    """How far the pool runs from its centre at angle a (radians from the front): the main disc or a lobe."""
    far = radius
    for deg, dist, r in LOBES:
        off = dist * math.sin(a - math.radians(deg))
        if abs(off) < r and math.cos(a - math.radians(deg)) > 0:
            far = max(far, dist * math.cos(a - math.radians(deg)) + math.sqrt(r * r - off * off))
    return far


def pool(radius, n=40):
    """The original's puddle (a disc and five round lobes) as ONE low skin on their common outline, and its wet patch."""
    k = W.STATE["k"]
    rim = [(_reach(2 * math.pi * i / n, radius), 2 * math.pi * i / n) for i in range(n)]
    low = [(math.sin(a) * r * k, 0.0, math.cos(a) * r * k) for r, a in rim]
    high = [(math.sin(a) * (r - 0.06) * k, 0.07 * k, math.cos(a) * (r - 0.06) * k) for r, a in rim]
    S.skin("root", "pool", [low, high])
    H.frustum("root", "body_dk", (0.0, 0.0, 0.0), (0.0, 0.1 * k, 0.0), (radius * 0.7 * k,) * 2, (radius * 0.7 * 0.86 * k,) * 2, sides=12)


def make():
    pool(0.82)
    wave(BODY + HOOK[1:] + TIP)
    W.lip(2.3, 1.24, 0.5, 0.2)
    for side in "LR":
        W.jet(side, SH[side], EL[side], WR[side], 0.25)


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


H.build("h02W", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
