"""Summoned Lobster (n00W), crawler: measured on artifacts/model-sheets/refs/n00W/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00W.py -- <out.glb>

Scale read off the profile: 300 px per metre, ground at y=0, body centre z=0, claw tips at z=+0.75.
The claws ride on extra bones claw.L / claw.R (the pinch clip keys them); the arm stubs sit on `body`; the extra side legs ride on the nearest walking leg bone.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

# match camera: pale mint claws and plates (they read on the blue disc), charcoal-teal body instead of black
PALETTE = {"teal": 0x86B8AC, "teal_dk": 0x5A8A82, "dark": 0x2F3B3A, "dark_lt": 0x44504E, "cyan": 0x22D2E0, "claw": 0xB4DCCB}

# direction of the family's leg bones (upper, lower) per unit of `a`: kept, the pieces are angled instead
HIP_Y, A = 0.27, 0.5
UP = (0.2722, -0.2525, 0.2722)
LO = (0.2228, -0.2625, 0.2228)
LEGS = ((1, 1, 1), (2, -1, 1), (3, -1, -1), (4, 1, -1))     # bone number, side x, side z


def shell():
    H.chain("body", "dark", [(0, 0.32, -0.36), (0, 0.32, -0.2), (0, 0.33, 0.05), (0, 0.33, 0.25), (0, 0.32, 0.38)],
            [(0.1, 0.09), (0.27, 0.2), (0.3, 0.22), (0.25, 0.2), (0.15, 0.12)], sides=8)
    H.frustum("body", "dark_lt", (0, 0.22, -0.3), (0, 0.22, 0.3), (0.2, 0.05), (0.24, 0.05), sides=6)
    for z0, z1, w in ((0.22, 0.04, 0.22), (0.06, -0.12, 0.25), (-0.1, -0.28, 0.2)):      # dorsal plates
        H.frustum("body", "teal", (0, 0.52, z0), (0, 0.5, z1), (w, 0.04), (w + 0.03, 0.045), sides=6)
        H.frustum("body", "teal_dk", (0, 0.56, z0 - 0.02), (0, 0.54, z1 + 0.02), (w - 0.07, 0.03), (w - 0.04, 0.03), sides=6)
    tail()


# cauda de lagosta (pedido 2026-11-20): quatro gomos que afinam para trás, cada um com a placa de cima em teal (claro e
# escuro alternados: os gomos leem), e o leque na ponta; tudo no osso body (o crawler não tem osso de cauda)
TAIL_Z = (-0.24, -0.4, -0.54, -0.67, -0.78)
TAIL_W = (0.22, 0.19, 0.16, 0.13, 0.1)
TAIL_H = (0.11, 0.1, 0.085, 0.07, 0.055)
TAIL_Y = (0.33, 0.32, 0.3, 0.28, 0.26)


def tail():
    for i in range(4):
        a, b = (0, TAIL_Y[i], TAIL_Z[i]), (0, TAIL_Y[i + 1], TAIL_Z[i + 1])
        H.frustum("body", "dark", a, b, (TAIL_W[i], TAIL_H[i]), (TAIL_W[i + 1], TAIL_H[i + 1]), sides=8)
        H.frustum("body", "teal" if i % 2 == 0 else "teal_dk", (0, TAIL_Y[i] + TAIL_H[i] * 0.75, TAIL_Z[i] + 0.02),
                  (0, TAIL_Y[i + 1] + TAIL_H[i + 1] * 0.75, TAIL_Z[i + 1] + 0.01),
                  (TAIL_W[i] + 0.015, 0.035), (TAIL_W[i + 1] + 0.005, 0.03), sides=6)
    z, y = TAIL_Z[-1], TAIL_Y[-1]
    for ang, length in ((-0.75, 0.17), (-0.38, 0.2), (0.0, 0.22), (0.38, 0.2), (0.75, 0.17)):     # leque: telso e urópodes
        tip = (math.sin(ang) * length, y - 0.01, z - math.cos(ang) * length)
        H.frustum("body", "teal", (math.sin(ang) * 0.02, y, z + 0.03), tip, (0.04, 0.025), (0.075, 0.02), sides=4)


def eyes():
    for s in (-1, 1):
        H.chain("head", "dark", [(s * 0.1, 0.42, 0.26), (s * 0.1, 0.54, 0.29), (s * 0.1, 0.64, 0.3)], [(0.045, 0.045), (0.03, 0.03), (0.028, 0.028)])
        H.frustum("head", "cyan", (s * 0.1, 0.63, 0.3), (s * 0.1, 0.72, 0.3), (0.075, 0.075), (0.075, 0.075))
    H.frustum("head", "dark", (0, 0.3, 0.3), (0, 0.3, 0.46), (0.14, 0.08), (0.07, 0.05))


def claw(s):
    """Arm in two dark stubs on the body; the big palm and both fingers ride on the claw bone (claw.L / claw.R).
    1.2x the sheet's claw and open sideways: the gap between the fingers faces the match camera."""
    bone = "claw.L" if s > 0 else "claw.R"
    H.frustum("body", "dark", (s * 0.18, 0.3, 0.28), (s * 0.3, 0.32, 0.4), (0.09, 0.09), (0.12, 0.11))
    # p3b: a peça da garra nasce no pivô do osso (dentro do coto do braço): girando, a garra não descola do corpo
    H.frustum(bone, "dark_lt", (s * 0.2, 0.31, 0.29), (s * 0.3, 0.32, 0.38), (0.07, 0.07), (0.12, 0.11))
    H.frustum(bone, "dark_lt", (s * 0.3, 0.32, 0.38), (s * 0.4, 0.33, 0.52), (0.12, 0.11), (0.15, 0.14))
    H.frustum(bone, "claw", (s * 0.4, 0.34, 0.48), (s * 0.5, 0.36, 0.82), (0.17, 0.17), (0.27, 0.22))        # palm
    H.chain(bone, "claw", [(s * 0.63, 0.36, 0.78), (s * 0.7, 0.36, 0.96), (s * 0.6, 0.36, 1.14)],          # outer finger
            [(0.13, 0.15), (0.11, 0.12), (0.02, 0.02)])
    H.chain(bone, "teal_dk", [(s * 0.37, 0.38, 0.78), (s * 0.3, 0.38, 0.95), (s * 0.38, 0.38, 1.1)],        # inner finger
            [(0.11, 0.13), (0.09, 0.1), (0.02, 0.02)])


def leg(n, sx, sz, dz):
    hx, hz = sx * 0.22, sz * 0.2 + dz
    hip = (hx, HIP_Y, hz)
    knee = (hx + sx * 0.26, HIP_Y + 0.08, hz + sz * 0.1)       # pieces splay wider than the bones' pivots
    foot = (knee[0] + sx * 0.2, 0.02, knee[2] + sz * 0.1)
    H.frustum(f"leg{n}.upper", "dark", (hx, HIP_Y + 0.02, hz), knee, (0.07, 0.07), (0.055, 0.055))
    H.frustum(f"leg{n}.lower", "teal", (knee[0] - sx * 0.02, knee[1] + 0.02, knee[2]), foot, (0.07, 0.07), (0.012, 0.012))
    return hip, knee, foot


def make():
    shell()
    eyes()
    for s in (-1, 1):
        claw(s)
    for n, sx, sz in LEGS:
        leg(n, sx, sz, 0)
        leg(n, sx, sz, -sz * 0.15)


def joints():
    out = {"body": ((0, 0.3, -0.36), (0, 0.32, 0.2)), "head": ((0, 0.32, 0.2), (0, 0.34, 0.4))}
    for n, sx, sz in LEGS:
        hip, knee, foot = (leg_geo(n, sx, sz))
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, foot)
    return out


def leg_geo(n, sx, sz):
    hx, hz = sx * 0.22, sz * 0.2
    hip = (hx, HIP_Y, hz)
    knee = (hx + sx * UP[0] * A, HIP_Y + UP[1] * A, hz + sz * UP[2] * A)
    return hip, knee, (knee[0] + sx * LO[0] * A, HIP_Y + (UP[1] + LO[1]) * A, knee[2] + sz * LO[2] * A)


EXTRAS = [("claw.L", "body", (0.2, 0.32, 0.3), (0.34, 0.34, 1.0)),
          ("claw.R", "body", (-0.2, 0.32, 0.3), (-0.34, 0.34, 1.0))]      # bones kept: the pinch clip turns them from here
H.build("n00W", "crawler", PALETTE, make, joints(), extras=EXTRAS)
