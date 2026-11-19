"""Feathered Friend (perk_bird), bird family: measured on artifacts/model-sheets/refs/perk_bird/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/perk_bird.py -- <out.glb>

Scale 103 px per metre off the front/profile panels, ground y=0, head at +z. A round dark-grey bird with a
leather satchel on the breast (was team blue). The whole unit is ~6 game pixels, so it is few, large, high-contrast
shapes: two pale spread wing planes with charcoal tips, a gold head top (the goggles' gold), a thick orange beak, a
dark tail fan.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # few big blocks for ~6 game pixels: pale wings, charcoal tips and tail, gold head, orange beak and satchel
    "body": 0x4C564E, "wing_lt": 0xD6DEC2, "feather": 0x2E3430, "beak": 0xEC7C22,
    "leather": 0xC87A30, "leather_dk": 0x7E4A22, "gold": 0xF2B21C, "eye": 0x2A2420, "claw": 0x3C3632,
}
SH, WR, TIP = (0.42, 1.05, 0.15), (1.0, 1.1, -0.05), (1.65, 1.0, -0.45)
TAIL = [(0, 0.62, -0.45), (0, 0.6, -0.8), (0, 0.58, -1.1), (0, 0.56, -1.35)]
LEG = ((0.12, 0.3, 0.1), (0.12, 0.15, 0.12), (0.12, 0.03, 0.15))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def body():
    H.frustum("spine.1", "body", (0, 0.68, -0.55), (0, 0.66, -0.25), (0.3, 0.3), (0.44, 0.5))
    H.frustum("spine.1", "body", (0, 0.66, -0.25), (0, 0.66, 0.1), (0.44, 0.5), (0.46, 0.54))
    H.frustum("spine.2", "body", (0, 0.66, 0.1), (0, 0.7, 0.48), (0.46, 0.54), (0.34, 0.42))
    H.frustum("spine.2", "wing_lt", (0, 0.5, -0.1), (0, 0.52, 0.5), (0.3, 0.08), (0.26, 0.08), sides=4)
    H.frustum("neck.1", "body", (0, 1.0, 0.3), (0, 1.2, 0.38), (0.34, 0.3), (0.28, 0.26))
    H.frustum("neck.2", "body", (0, 1.2, 0.38), (0, 1.32, 0.4), (0.28, 0.26), (0.24, 0.24))


def head():
    """A big head whose whole top is the gold of the goggles, and a thick orange beak: the warm spot at the front."""
    for (z0, r0), (z1, r1) in zip(((0.08, 0.26), (0.3, 0.36), (0.52, 0.34)), ((0.3, 0.36), (0.52, 0.34), (0.68, 0.22))):
        H.frustum("head", "body", (0, 1.36, z0), (0, 1.37, z1), (r0, r0), (r1, r1))
    H.frustum("head", "gold", (0, 1.42, 0.36), (0, 1.78, 0.36), (0.44, 0.42), (0.3, 0.28))       # covers the whole crown seen from above
    H.frustum("head", "beak", (0, 1.34, 0.6), (0, 1.26, 1.15), (0.2, 0.17), (0.06, 0.05), sides=4)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.16, 1.36, 0.62), (s * 0.16, 1.36, 0.72), (0.06, 0.06), (0.05, 0.05), sides=6)


def satchel():
    H.box("spine.2", "leather", (0, 0.56, 0.64), (0.8, 0.5, 0.42))
    H.box("spine.2", "leather_dk", (0, 0.76, 0.66), (0.84, 0.12, 0.44))


def tail():
    radii = [(0.26, 0.08), (0.42, 0.07), (0.52, 0.06), (0.5, 0.05)]
    H.chain(["tail.1", "tail.2", "tail.3"], "feather", TAIL, radii, sides=4)


def legs():
    for s, n in ((1, 1), (-1, 2)):
        hip, knee, foot = (flip(p, s) for p in LEG)
        H.frustum(f"leg{n}.upper", "claw", hip, knee, (0.07, 0.07), (0.055, 0.055), sides=6)
        H.frustum(f"leg{n}.lower", "claw", knee, foot, (0.055, 0.055), (0.045, 0.045), sides=6)


def wing(s, n):
    """One flat spread plane per wing, seen whole from above: pale from the shoulder, the outer third charcoal."""
    up, low = f"wing{n}.upper", f"wing{n}.lower"

    def pt(x, z):
        return (s * x, 1.06 + 0.06 * z, z)
    H.panel(up, "wing_lt", [pt(0.3, 0.36), pt(1.04, 0.14), pt(1.04, -0.8), pt(0.3, -0.56)], thickness=0.16)
    H.panel(low, "wing_lt", [pt(0.98, 0.16), pt(1.24, 0.06), pt(1.24, -0.86), pt(0.98, -0.8)], thickness=0.14)
    H.panel(low, "feather", [pt(1.2, 0.08), pt(1.66, -0.2), pt(1.66, -0.78), pt(1.2, -0.86)], thickness=0.15)     # swept back: an arrow, not a cross


def make():
    body()
    head()
    satchel()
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
