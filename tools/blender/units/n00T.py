"""Forest Spider (n00T), spider family: measured on artifacts/model-sheets/refs/n00T/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00T.py -- <out.glb>

Scale off the front panel: 145 px per metre (legs span +-1.03), ground y=0, head at +z.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import rig_families as R  # noqa: E402

PALETTE = {
    "brown": 0x5B4636, "brown_dk": 0x3E3026, "brown_lt": 0x6E5642, "olive": 0x7A7A2C,
    "olive_dk": 0x5F5F22, "glow": 0xA4EA2C, "lime": 0xCDEB6A, "tan": 0xA88A5E,
}

# abdomen outline, front to back: (z, half width, half height, centre y)
ABD = ((0.12, 0.2, 0.2, 0.74), (-0.05, 0.36, 0.38, 0.76), (-0.3, 0.43, 0.44, 0.76),
       (-0.55, 0.4, 0.41, 0.72), (-0.75, 0.27, 0.28, 0.66), (-0.9, 0.1, 0.1, 0.6))
BANDS = ((0.02, -0.27), (-0.4, -0.7))       # two wide light-lime saddles, on the top half only
KNEE_Y, KNEE_R = 1.0, 0.75
# feet read off the top panel (x, z) for the +x side; legs 4, 3, 5, 6 mirror 1, 2, 8, 7
FEET = {1: (0.95, 0.62), 2: (0.45, 1.05), 8: (1.05, -0.2), 7: (0.75, -0.8)}
MIRROR = {4: 1, 3: 2, 5: 8, 6: 7}   # the sheet's knees stand about a metre up and 0.7 out


def prof(z, grow=1.0):
    for a, b in zip(ABD, ABD[1:]):
        if b[0] <= z <= a[0]:
            t = (a[0] - z) / (a[0] - b[0])
            rx, ry, cy = (a[i] + (b[i] - a[i]) * t for i in (1, 2, 3))
            return (0, cy, z), (rx * grow, ry * grow)
    raise ValueError(z)


def saddle(z):
    """A ring lifted off the abdomen's axis: it clears the shell on top and sinks into it below."""
    (x, y, zz), (rx, ry) = prof(z)
    return (x, y + ry * 0.42, zz), (rx * 0.9, ry * 0.7)


def abdomen():
    for a, b in zip(ABD, ABD[1:]):
        H.frustum("abdomen", "brown", (0, a[3], a[0]), (0, b[3], b[0]), (a[1], a[2]), (b[1], b[2]))
    for z0, z1 in BANDS:
        cuts = [z0] + [a[0] for a in ABD if z1 < a[0] < z0] + [z1]
        for za, zb in zip(cuts, cuts[1:]):
            (pa, ra), (pb, rb) = saddle(za), saddle(zb)
            H.frustum("abdomen", "lime", pa, pb, ra, rb)
    for s in (-1, 1):   # the green spinneret tips at the back
        H.frustum("abdomen", "glow", (s * 0.07, 0.7, -0.84), (s * 0.08, 0.62, -1.1), (0.05, 0.05), (0.008, 0.008), sides=4)


def thorax():
    H.frustum("body", "brown_lt", (0, 0.62, 0.42), (0, 0.66, 0.05), (0.2, 0.18), (0.3, 0.26))
    H.frustum("body", "brown_lt", (0, 0.66, 0.05), (0, 0.7, -0.22), (0.3, 0.26), (0.22, 0.2))


def head():
    H.frustum("head", "brown_lt", (0, 0.58, 0.3), (0, 0.56, 0.7), (0.21, 0.19), (0.19, 0.18))
    H.frustum("head", "brown_lt", (0, 0.56, 0.7), (0, 0.5, 0.88), (0.19, 0.18), (0.14, 0.13))
    for x, y in ((0.045, 0.64), (-0.045, 0.64), (0.11, 0.62), (-0.11, 0.62), (0.07, 0.55), (-0.07, 0.55), (0.0, 0.58)):
        H.frustum("head", "glow", (x, y, 0.8), (x, y, 0.92), (0.035, 0.035), (0.025, 0.025), sides=4)
    # leva seq: os olhos miudos sumiam na partida; uma crista de olhos verde no alto da cabeca (acento visto de cima)
    H.frustum("head", "glow", (0, 0.72, 0.5), (0, 0.7, 0.82), (0.13, 0.07), (0.1, 0.05), sides=6)
    for s in (-1, 1):
        H.frustum("head", "tan", (s * 0.1, 0.5, 0.82), (s * 0.08, 0.2, 1.04), (0.09, 0.09), (0.02, 0.02), sides=6)       # presas grossas e claras
        H.frustum("head", "glow", (s * 0.1, 0.5, 0.84), (s * 0.085, 0.34, 0.98), (0.05, 0.05), (0.02, 0.02), sides=6)


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def leg_joints(bone):
    """hip / knee / foot of a family leg, the knee raised to the sheet's arch."""
    n = bone.split(".")[0]
    table = {b[0]: b for b in R.SPIDER}
    hip, foot = table[f"{n}.upper"][2], table[f"{n}.lower"][3]
    r = math.hypot(hip[0], hip[2])
    k = KNEE_R / r
    m = int(n[3:])
    fx, fz = FEET.get(m) or FEET[MIRROR[m]]
    foot = (fx if m in FEET else -fx, foot[1], fz)
    return hip, (hip[0] * k, KNEE_Y, hip[2] * k), foot


def leg(n):
    hip, knee, foot = leg_joints(f"leg{n}")
    # leva seq: pernas 1,5x mais grossas (liam com 1 px e piscavam); o par da frente, que ergue no bote, e claro
    front = n in (2, 3)       # o par que o clipe bite ergue
    k = 1.75 if front else 1.5
    upper, lower = ("tan", "tan") if front else ("brown", "brown")
    H.chain(f"leg{n}.upper", upper, [hip, lerp(hip, knee, 0.55), knee], [(0.12 * k, 0.12 * k), (0.11 * k, 0.11 * k), (0.085 * k, 0.085 * k)])
    H.frustum(f"leg{n}.lower", "olive_dk", knee, lerp(knee, foot, 0.2), (0.095 * k, 0.095 * k), (0.08 * k, 0.08 * k))
    H.chain(f"leg{n}.lower", lower, [lerp(knee, foot, 0.18), lerp(knee, foot, 0.6), foot],
            [(0.08 * k, 0.08 * k), (0.06 * k, 0.06 * k), (0.03 * k, 0.03 * k)])


def make():
    abdomen()
    thorax()
    head()
    for n in range(1, 9):
        leg(n)


def joints():
    out = {}
    for n in range(1, 9):
        hip, knee, foot = leg_joints(f"leg{n}")
        out[f"leg{n}.upper"], out[f"leg{n}.lower"] = (hip, knee), (knee, foot)
    return out


# leva seq: sem fit=True. O corpo e baixo e comprido: com o bote medido pelo comprimento a raiz andava 0,99 alturas
# (gate: bite > 0,6); no passo da familia fica em 0,43 e a mordida continua a mesma
H.build("n00T", "spider", PALETTE, make, joints())
