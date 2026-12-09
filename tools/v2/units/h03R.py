"""Elemental do Raio Maior (h03R, family wraith), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/h03R.py), in the construction language of its predecessor h03P (tools/v2/units/h03P.py).

    UNIT_SCRIPT=tools/v2/units/h03R.py OUT_ID=h03R-v2 tools/blender/hand_review.sh h03R wraith

The same storm cloud on one lightning bolt, grown into a thunderhead: a wide body with ONE flat dark belly line, round
billows piled on it a tone lighter per tier (no dark foot per puff: that drew crevices and read as boulders), and a
pale crown of its own on the head bone. What h03R has and h03P does not: a dark pauldron with a wide gold rim on BOTH
shoulders, a gold cuff on each thick cloud arm, a gold core on the chest. Lightning is few and large: the tail bolt
swept back under the funnel and one stout bolt behind each pauldron, on the spine as the original's (h03P's shoulder
antennas). The hands are the original's, piece for piece (two lobes and a spark): the grip measure reads them.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a top tone for the pauldrons
    "under": 0x423A58, "cloud_dk": 0x585072, "cloud": 0x766E92, "cloud_lt": 0xA29BBE, "cloud_hi": 0xD6D1E8,
    "plate": 0x34343E, "plate_lt": 0x4C4E58, "gold": 0xE2AE3C, "bolt": 0x5CD6F5, "glow": 0xEAFFFF,
}
LOW = ("cloud_dk", "cloud_dk", "under")
IRON = ("plate_lt", "plate", "plate")

W = 0.88
SH_X = 0.85 * W
SHOULDER, ELBOW, WRIST = (SH_X, 1.9, 0.05), (SH_X, 1.35, 0.05), (SH_X, 0.9, 0.05)
BELLY = 1.3     # the one flat line under the body
# the classic bolt, base to tip: (share of its length, share of its width across)
BOLT = [(0.0, 0.5), (0.44, 0.22), (0.36, 0.95), (1.0, 0.0), (0.56, -0.22), (0.64, -0.95), (0.0, -0.5)]
# a billow along its own axis: (position as a share of the up radius, share of the radius across); flat foot
DOME = [(-0.5, 0.0), (-0.5, 0.74), (-0.24, 0.97), (0.12, 1.0), (0.48, 0.87), (0.78, 0.6), (0.95, 0.3), (1.0, 0.0)]
# the storm body, few large billows: (tone, centre, radii (side, up, front), lean of its axis (x, z), sides)
LOBES = (
    (LOW, (0.0, 1.49, -0.06), (0.74, 0.38, 0.58), (0.0, 0.0), 10),             # belly: its foot is the flat line
    ("cloud", (0.0, 1.80, 0.10), (0.56, 0.40, 0.42), (0.0, 0.2), 9),           # chest: the gold core lies on it
    ("cloud", (-0.42, 1.78, -0.30), (0.44, 0.38, 0.40), (-0.35, -0.3), 9),     # flanks, billowing back
    ("cloud", (0.42, 1.78, -0.30), (0.44, 0.38, 0.40), (0.35, -0.3), 9),
    ("cloud", (0.0, 1.86, -0.48), (0.46, 0.38, 0.36), (0.0, -0.4), 9),         # back
    ("cloud_lt", (-0.54, 2.08, 0.0), (0.40, 0.34, 0.38), (-0.4, 0.1), 9),      # shoulders of cloud
    ("cloud_lt", (0.54, 2.08, 0.0), (0.40, 0.34, 0.38), (0.4, 0.1), 9),
    ("cloud_lt", (0.0, 2.16, -0.36), (0.48, 0.32, 0.34), (0.0, -0.35), 9),     # upper back
    ("cloud_lt", (0.0, 2.12, 0.22), (0.38, 0.26, 0.28), (0.0, 0.4), 8),        # brow over the core
)
CROWN = (       # the thunderhead's top, on the head bone
    ("cloud_hi", (0.0, 2.40, -0.06), (0.40, 0.32, 0.38), (0.0, 0.0), 9),
    ("cloud_hi", (-0.22, 2.56, -0.08), (0.27, 0.27, 0.28), (-0.45, 0.0), 8),
    ("cloud_hi", (0.22, 2.56, -0.08), (0.27, 0.27, 0.28), (0.45, 0.0), 8),
    ("cloud_hi", (0.0, 2.66, -0.14), (0.28, 0.27, 0.28), (0.0, -0.2), 8),
)
# the funnel under the belly: (height, half width, half depth, twist in degrees)
FUNNEL = ((BELLY + 0.06, 0.50, 0.42, 0), (1.18, 0.44, 0.38, 18), (1.06, 0.31, 0.27, 40), (0.96, 0.20, 0.18, 66),
          (0.88, 0.11, 0.10, 96))


def bolt(bone, tone, base, tip, across, width, thick, bevel=0.02):
    """One large zigzag bolt drawn in profile from base to tip, `width` across in the plane of `across`."""
    base, tip = Vector(base), Vector(tip)
    run = tip - base
    u = run.normalized()
    v = (Vector(across) - u * u.dot(Vector(across))).normalized()
    outline = [(a * run.length, b * width) for a, b in BOLT]
    return S.profile(bone, tone, outline, thick, origin=base, u=u, v=v, bevel=bevel)


def puff(bone, tones, centre, radii, lean=(0.0, 0.0), sides=9, turn=0.0, axis=None):
    """One billow: a round faceted dome with a flat foot, leaning out along its own axis (or standing on `axis`)."""
    c = Vector(centre)
    d = Vector(axis).normalized() if axis else Vector((lean[0], 1.0, lean[1])).normalized()
    rx, ry, rz = radii
    side = Vector((math.cos(turn), 0, math.sin(turn)))
    return S.loft(bone, tones, [(c + d * (ry * h), rx * w, rz * w) for h, w in DOME], sides=sides, axis=d, side=side)


def funnel():
    """A twisted, scalloped funnel that closes on the tail bolt: the storm's swirling underside."""
    rings = []
    for y, rw, rd, twist in FUNNEL:
        ring = []
        for i in range(8):
            a = math.radians(twist) + i * math.pi / 4
            k = 1.0 if i % 2 else 0.8
            ring.append((rw * k * math.cos(a), y, -0.05 + rd * k * math.sin(a)))
        rings.append(ring)
    S.skin("spine", "under", rings)


def torso():
    funnel()
    for k, (tones, centre, radii, lean, sides) in enumerate(LOBES):
        puff("spine", tones, centre, radii, lean, sides, turn=0.37 * k)
    # the gold core on the chest: a faceted gold boss and a point of light in it
    a, b = Vector((0, 1.84, 0.40)), Vector((0, 1.86, 0.66))
    S.lathe("spine", "gold", a, b, [(0.30, 0.0), (0.30, 0.45), (0.21, 0.8), (0.0, 0.8)], sides=8)
    S.lathe("spine", "glow", a, b, [(0.17, 0.7), (0.12, 1.0), (0.0, 1.3)], sides=8)


def head():
    for k, (tones, centre, radii, lean, sides) in enumerate(CROWN):
        puff("head", tones, centre, radii, lean, sides, turn=0.5 * k)


def tail():
    """One thick bolt under the funnel, swept back: all there is in the hover gap."""
    bolt("base", "bolt", (0.04, 1.12, -0.05), (0.0, 0.1, -1.2), (0.6, 0, 0.8), 0.4, 0.24, bevel=0.03)


def lobe(bone, tone, centre, radii):
    """The original's cloud lobe, vertex for vertex (an ellipsoidal icosphere, smooth shaded): only for the hand."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
    cx, cy, cz = centre
    rx, ry, rz = radii
    for v in bm.verts:
        v.co = H.to_blender((cx + v.co.x * rx, cy + v.co.y * ry, cz + v.co.z * rz))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return H.rounded(H._piece(bm, bone, tone))


def hand(s, fore):
    """The hand is the original's, piece for piece: its two lobes of vapour and the spark out of them. The grip
    measure reads the forearm's vertices beyond its weapon range, which are that spark's point and the lobe's edge,
    so the strikes get the input they were tuned on. Nothing else on the forearm may reach past that range (0.5 m
    from the bone): a larger hand bolt would change the measure."""
    sw = s * W
    lobe(fore, "cloud_dk", (sw * 0.78, 0.86, 0.32), (0.24, 0.21, 0.22))
    lobe(fore, "cloud", (sw * 0.75, 0.74, 0.36), (0.19, 0.16, 0.18))
    H.frustum(fore, "bolt", (sw * 0.75, 0.70, 0.38), (sw * 0.72, 0.50, 0.44), (0.09, 0.09), (0.015, 0.015), sides=4)


def arm(s, side):
    """A thick arm of cloud: one core per bone with a billow bulging out of it at the shoulder and at the elbow, a
    wide gold cuff and the original's hand under it (hand()); on the shoulder a dark pauldron
    with a wide gold rim; the bolt behind it stands on the spine."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = (Vector(S.mirror(p, s)) for p in (SHOULDER, ELBOW, WRIST))
    S.loft(up, "cloud", [(sh, 0.25), (sh.lerp(el, 0.5), 0.24), (el, 0.21)], sides=8)
    S.loft(fore, "cloud", [(el, 0.21), (el.lerp(wr, 0.6), 0.22), (wr, 0.2)], sides=8)
    puff(up, "cloud_lt", sh.lerp(el, 0.3) + Vector((-s * 0.04, 0, 0)), (0.33, 0.36, 0.34), sides=9, turn=0.5,
         axis=(s, 0.3, 0.0))
    puff(fore, "cloud", el + Vector((-s * 0.02, -0.03, 0.02)), (0.29, 0.31, 0.3), sides=9, turn=0.9,
         axis=(s, -0.3, 0.25))
    cuff_a, cuff_b = el.lerp(wr, 0.5), el.lerp(wr, 0.98)
    S.lathe(fore, "gold", cuff_a, cuff_b, [(0.2, -0.04), (0.28, 0.06), (0.29, 0.9), (0.2, 1.02)], sides=8)
    hand(s, fore)
    # pauldron: a faceted cap turned on the shoulder's slope, the rim a wide gold band under it
    a, b = Vector((s * 0.52, 2.42, 0.0)), Vector((s * 1.0, 1.94, 0.02))
    S.lathe(up, "gold", a, b, [(0.32, 0.6), (0.41, 0.7), (0.41, 0.98), (0.32, 1.0)], sides=8)
    S.lathe(up, IRON, a, b, [(0.0, 0.0), (0.2, 0.08), (0.33, 0.38), (0.37, 0.74), (0.37, 0.9), (0.24, 0.92)], sides=8)
    bolt("spine", "bolt", (s * 0.64, 2.2, -0.06), (s * 1.12, 2.98, -0.5), (s * 0.8, 0, 0.6), 0.36, 0.16)


def make():
    torso()
    head()
    tail()
    for s, side in S.SIDES:
        arm(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.9, 0.05), (s * SH_X, 1.35, 0.05))
        out[f"forearm.{side}"] = ((s * SH_X, 1.35, 0.05), (s * SH_X, 0.9, 0.05))
    return out


H.build("h03R", "wraith", PALETTE, make, joints())
