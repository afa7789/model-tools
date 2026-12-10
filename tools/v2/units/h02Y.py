"""Greater Elemental Of Water (h02Y), v2 LIGHT FINISHING PASS (side output: the user compares it with the original).

    blender -b --factory-startup -P tools/v2/units/h02Y.py -- <out.glb>

Same wave, proportions, palette, pose and shells as tools/blender/units/h02Y.py. The water (wave wall, rear wave, the
two foam lips, the jet arms) was already one rounded skin per volume in hand_parts_water: it is called unchanged.
Only the two parts that were stacked primitives are re-skinned on the SAME outline:
- each shell rib: two 4-sided frusta with an open kink in the middle -> one skin through the same three sections;
- the pool: seven overlapping discs -> one low lobed skin with the same footprint (+ the same wet patch inside).
A lighter top tone on the wave was tried (the curl in "pool", round 3) and dropped: the tone seam cuts the smooth
skin in a hard band and the crest reads as a separate block, the "ice" reading the original removed.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_parts_water as W  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # teal profundo (o mais escuro dos tres), poca ciano-petroleo, espuma quase branca nas cristas
    "deep": 0x0B3640, "body_dk": 0x104E5E, "body": 0x146C80, "lt": 0x46B4C2, "foam": 0xEAF8F4, "pool": 0x1F869C,
    "shell": 0xF6D7BE, "shell_dk": 0xE0957A,        # conchas das ombreiras: coral claro e coral (o acento quente sobre o teal)
}
K, HEIGHT = 1.1, 3.4
W.setup(K, HEIGHT)

BODY = [((0.04, -0.26), (1.0, 0.92)), ((0.32, -0.28), (0.92, 0.88)), ((0.78, -0.3), (0.86, 0.84)),
        ((1.28, -0.2), (0.86, 0.72)), ((1.78, -0.06), (0.9, 0.66)), ((2.2, 0.16), (0.94, 0.58)),
        ((2.5, 0.42), (0.96, 0.48)), ((2.74, 0.72), (0.96, 0.38)), ((2.84, 1.06), (0.94, 0.3))]
HOOK = [((2.84, 1.06), (0.94, 0.3)), ((2.72, 1.38), (0.92, 0.24)), ((2.46, 1.54), (0.86, 0.2)), ((2.24, 1.48), (0.74, 0.13))]
YK = 1.16
BODY = [((y * YK, z), r) for (y, z), r in BODY]
HOOK = [((y * YK, z), r) for (y, z), r in HOOK]
REAR = [((0.3, -0.5), (0.7, 0.5)), ((0.9, -0.62), (0.72, 0.46)), ((1.4, -0.66), (0.72, 0.4)), ((1.72, -0.56), (0.68, 0.3)),
        ((1.8, -0.36), (0.6, 0.2))]
SH = {"L": (0.7, 1.8, 0.1), "R": (-0.7, 1.8, 0.1)}
EL = {"L": (0.9, 1.2, 0.42), "R": (-0.9, 1.2, 0.42)}
WR = {"L": (0.92, 0.66, 1.06), "R": (-0.92, 0.66, 1.06)}
LOBES = [(40, 0.84, 0.34), (140, 0.8, 0.34), (220, 0.78, 0.32), (305, 0.84, 0.34), (0, 1.04, 0.3)]


def make():
    puddle(0.94, LOBES)
    W.mass(BODY + HOOK[1:], sides=16)      # stays ONE tone: see the docstring
    W.mass(REAR, tone="body_dk", sides=14)
    W.lip(2.84 * YK, 1.3, 0.86, 0.22)
    W.lip(1.84, -0.4, 0.5, 0.16)
    for side in "LR":
        W.jet(side, SH[side], EL[side], WR[side], 0.3, tone="lt")
    for s in (-1, 1):
        shell(s)


def puddle(radius, lobes, steps=40, shrink=0.86):
    """W.puddle's footprint (main disc + round lobes) as ONE low skin instead of seven overlapping discs; the wet
    patch inside is the original's disc."""
    k = K
    discs = [(0.0, 0.0, radius)] + [(math.sin(math.radians(d)) * dist, math.cos(math.radians(d)) * dist, r) for d, dist, r in lobes]

    def reach(a, grow):         # how far the union of the discs (radii * grow) runs from the centre toward angle a
        dx, dz, best = math.sin(a), math.cos(a), 0.0
        for cx, cz, r in discs:
            along, r = cx * dx + cz * dz, r * grow
            off2 = cx * cx + cz * cz - along * along
            if off2 < r * r:
                best = max(best, along + math.sqrt(r * r - off2))
        return best

    def ring(grow, y):
        return [(math.sin(a) * reach(a, grow) * k, y * k, math.cos(a) * reach(a, grow) * k)
                for a in (2 * math.pi * i / steps for i in range(steps))]
    S.skin("root", "pool", [ring(1.0, 0.0), ring(shrink, 0.07)])
    H.frustum("root", "body_dk", (0.0, 0.0, 0.0), (0.0, 0.1 * k, 0.0), (radius * 0.7 * k,) * 2, (radius * 0.7 * k * shrink,) * 2, sides=12)


SHELL_HINGE, SHELL_R, SHELL_RIBS = (1.0, 1.72, 0.18), 0.95, 7


def rib(tone, points, radii):
    """One rib of the scallop: ONE 4-sided skin through the sections H.chain stacked as two frusta (their two rings
    at the middle point did not meet: an open kink). End rings are the frusta's own, the middle one their mean."""
    def ring(i, j):             # the ring frustum (points[i] -> points[i + 1]) puts at points[j], family coordinates
        a, b = H.to_blender(points[i]), H.to_blender(points[i + 1])
        d = (b - a).normalized()
        u = Vector((1, 0, 0)) - d * d.x
        u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
        return [Vector((p.x, p.z, -p.y)) for p in H._ring(H.to_blender(points[j]), u, d.cross(u), radii[j], 4)]
    mid = [(p + q) / 2 for p, q in zip(ring(0, 1), ring(1, 1))]
    return S.skin("spine", tone, [ring(0, 0), mid, ring(1, 2)])


def shell(s):
    k = K
    hinge = Vector((s * SHELL_HINGE[0], SHELL_HINGE[1], SHELL_HINGE[2]))
    up, fwd = Vector((-s * 0.45, 0.89, 0.0)).normalized(), Vector((0.0, 0.0, 1.0))
    out = Vector((s, 0.5, 0.0)).normalized()
    tips = []
    for i in range(SHELL_RIBS):
        a = math.radians(-75 + 150 * i / (SHELL_RIBS - 1))
        tips.append(hinge + (up * math.cos(a) + fwd * math.sin(a)) * SHELL_R)
    sc = [tuple(v * k for v in p) for p in [hinge, *tips]]
    H.panel("spine", "shell_dk", sc, 0.05 * k)
    for i, tip in enumerate(tips):
        mid = hinge.lerp(tip, 0.55) + out * 0.16
        pts = [tuple(v * k for v in p) for p in (hinge + out * 0.02, mid, tip + out * 0.03)]
        rib("shell" if i % 2 == 0 else "shell_dk", pts, [(0.05 * k, 0.06 * k), (0.09 * k, 0.17 * k), (0.06 * k, 0.16 * k)])
    H.frustum("spine", "shell", tuple(v * k for v in hinge - up * 0.04), tuple(v * k for v in hinge + up * 0.12),
              (0.08 * k, 0.2 * k), (0.07 * k, 0.16 * k), sides=4)


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


H.build("h02Y", "wraith", PALETTE, make, joints())
