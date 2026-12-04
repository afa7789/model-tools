"""Dragon Turtle (n007), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n007.py OUT_ID=n007-v2 tools/blender/hand_review.sh n007 quadruped

The maroon carapace is the mass the match camera sees: one faceted dome, five large scute plates a tone lighter (three
vertebral, two flank plates each side), a cream rim that parts it from the team disc, and five large hooked spikes
(a dark socket of shell, a cream horn). Head, neck and legs are burnt orange, a value apart from the shell: a wedge
skull with a hooked beak over a cream tooth row and a dropped jaw, amber eyes under brows; a leg is a cap on the pivot
under the rim, a stout upper limb, a knee knuckle, a darker shin flaring to a pad with three big claws.
Skeleton, joints and pose constants are the original's (tools/blender/units/n007.py), unchanged.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # casco bordô mantido (decisão do usuário); cabeça e patas em laranja-queimado, de outro valor que o disco vermelho;
    # aro e espinhos creme; nada laranja em cima do casco, o acento são os olhos. As chaves red/red_dk são a pele.
    "red": 0xD98A3A, "red_dk": 0xB0682A, "red_lt": 0xEBA24E, "shell": 0x451422, "shell_lt": 0x641C2E, "shell_hi": 0x7C2436,
    "spike": 0xC8AE80, "cream": 0xF2E2B8, "olive": 0x7B7B50, "orange": 0xFFD23C, "mouth": 0x5A1A1E,
}
SKIN = ("red_lt", "red", "red_dk")
SHIN = ("red", "red_dk", "red_dk")

SHELL_Z = -0.33   # centro do casco
Y0, RX, RY, RZ = 0.68, 0.63, 0.5, 0.73      # the dome: an ellipsoid cap over the rim

# juntas (metros): (x, y, z) do ombro/quadril, cotovelo/joelho e pulso/tornozelo
FRONT = ((0.5, 0.55, 0.2), (0.6, 0.3, 0.25), (0.57, 0.1, 0.32))
HIND = ((0.5, 0.55, -0.62), (0.6, 0.3, -0.58), (0.56, 0.1, -0.65))
LEGS = ((1, FRONT, 1, 0.52), (-1, FRONT, 2, 0.52), (1, HIND, 3, -0.45), (-1, HIND, 4, -0.45))   # lado, perna, numero, ponta dos dedos

SKULL = [(1, -0.1), (0.82, 0.55), (0.4, 1), (-0.4, 1), (-0.82, 0.55), (-1, -0.1), (-0.86, -1), (0.86, -1)]
JAW = [(1, 1), (-1, 1), (-1, 0), (-0.6, -1), (0.6, -1), (1, 0)]


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def dome(u, w, g=1.0):
    """The point of the carapace over the plan position (u, w) (the unit disc: u across, w to the front), grown g
    times from the dome's centre."""
    k = math.sqrt(max(0.0, 1.0 - u * u - w * w))
    return (RX * u * g, Y0 + RY * k * g, SHELL_Z + RZ * w * g)


def scute(tone, corners, lift=1.09):
    """A raised plate on the dome: its outline in plan (u, w), a chamfered edge, the face following the curve."""
    cu, cw = (sum(c[i] for c in corners) / len(corners) for i in (0, 1))
    face = [(u + (cu - u) * 0.14, w + (cw - w) * 0.14) for u, w in corners]
    face += [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(face, face[1:] + face[:1])] + [(cu, cw)]
    pts = [dome(u, w, lift) for u, w in face] + [dome(u, w, g) for u, w in corners for g in (1.02, 0.9)]
    return S.hull("spine.1", tone, pts)


def spike(p, q, r, hook=(0, 0, -0.06)):
    """A large hooked spike from p (inside the shell) to its tip q: a dark socket of shell, a cream horn."""
    mid = tuple(a + b for a, b in zip(lerp(p, q, 0.5), hook))
    obj = S.loft("spine.1", "shell", [(p, r, r * 1.25), (mid, r * 0.55, r * 0.7), (q, 0.0)], sides=5)
    d = tuple(b - a for a, b in zip(p, q))
    S.split(obj, lerp(p, q, 0.36), d, tone="cream")


def shell():
    z = SHELL_Z
    ring = [dome(c * math.cos(a), c * math.sin(a)) for c in (1.0, 0.93, 0.72, 0.42) for a in (i * math.pi / 6 for i in range(12))]
    S.hull("spine.1", "shell", [*ring, dome(0, 0)])
    # the rim: a flared cream lip right round, bone underneath
    S.loft("spine.1", ("cream", "cream", "spike"),
           [((0, 0.47, z), 0.6, 0.7), ((0, 0.56, z), 0.76, 0.86), ((0, 0.62, z), 0.78, 0.88), ((0, 0.7, z), 0.72, 0.82), ((0, 0.75, z), 0.6, 0.7)], sides=12, axis=Y)
    # vertebral plates (lightest) and one flank plate each side
    scute("shell_hi", [(-0.2, 0.84), (0.2, 0.84), (0.34, 0.5), (0.28, 0.36), (-0.28, 0.36), (-0.34, 0.5)])
    scute("shell_hi", [(-0.3, 0.27), (0.3, 0.27), (0.38, 0.0), (0.3, -0.27), (-0.3, -0.27), (-0.38, 0.0)])
    scute("shell_hi", [(-0.28, -0.36), (0.28, -0.36), (0.34, -0.55), (0.18, -0.86), (-0.18, -0.86), (-0.34, -0.55)])
    for s in (-1, 1):
        scute("shell_lt", [(s * 0.44, 0.5), (s * 0.4, 0.06), (s * 0.92, 0.06), (s * 0.78, 0.5), (s * 0.5, 0.74)], lift=1.07)
        scute("shell_lt", [(s * 0.4, -0.06), (s * 0.44, -0.55), (s * 0.5, -0.76), (s * 0.78, -0.5), (s * 0.92, -0.06)], lift=1.07)
    # belly: skin under the rim and a chamfered olive plastron
    S.loft("spine.1", "red_dk", [((0, 0.36, z), 0.44, 0.56), ((0, 0.5, z), 0.56, 0.68)], sides=10, axis=Y)
    S.loft("spine.1", "olive", [((0, 0.24, z + 0.02), 0.38, 0.5), ((0, 0.3, z + 0.02), 0.5, 0.62), ((0, 0.42, z + 0.02), 0.54, 0.66)],
           sides=8, axis=Y)


def shell_spikes():
    for w, top, r in ((0.58, 1.5, 0.16), (0.0, 1.6, 0.19), (-0.58, 1.44, 0.16)):       # os do centro mais altos
        p = dome(0, w, 0.9)
        spike(p, (0, top, p[2] - 0.12), r)
    for s in (-1, 1):
        p = dome(s * 0.66, -0.04, 0.88)
        spike(p, (s * 0.88, 1.26, p[2] - 0.1), 0.15, hook=(s * 0.02, 0.04, -0.03))


def skin(bone, tones, sections, outline, top=0.6, under=-0.3):
    return S.tritone(S.loft(bone, tones[1], sections, outline=outline, axis=Z, side=X, front=Y), tones, top=top, under=under)


def head():
    # skull and hooked beak in one wedge, a cream tooth row, a dropped jaw
    skin("head", SKIN,
         [((0, 0.72, 0.4), 0.2, 0.15, 0.13), ((0, 0.75, 0.56), 0.26, 0.17, 0.15), ((0, 0.75, 0.7), 0.25, 0.16, 0.15),
          ((0, 0.72, 0.86), 0.18, 0.12, 0.12), ((0, 0.68, 0.98), 0.12, 0.08, 0.1), ((0, 0.62, 1.03), 0.06, 0.04, 0.06)], SKULL)
    S.loft("head", "cream", [((0, 0.575, 0.54), 0.235, 0.05), ((0, 0.575, 0.7), 0.24, 0.05), ((0, 0.57, 0.86), 0.175, 0.05),
                             ((0, 0.56, 0.98), 0.1, 0.04)], shape="rect", axis=Z, side=X, front=Y)
    S.loft("head", ("red_dk", "red_dk", "mouth"),
           [((0, 0.48, 0.42), 0.17, 0.05, 0.07), ((0, 0.47, 0.6), 0.23, 0.05, 0.08), ((0, 0.46, 0.82), 0.17, 0.045, 0.06),
            ((0, 0.45, 0.97), 0.08, 0.035, 0.035)], outline=JAW, axis=Z, side=X, front=Y)
    for s in (-1, 1):
        # amber eye: a slanted gem on the corner of the skull under a short brow
        S.hull("head", "orange", [(s * 0.15, 0.82, 0.86), (s * 0.27, 0.79, 0.74), (s * 0.27, 0.86, 0.6), (s * 0.19, 0.9, 0.62),
                                  (s * 0.285, 0.84, 0.68), (s * 0.2, 0.74, 0.72), (s * 0.24, 0.74, 0.62)])
        # the brow: a ridge slanting down to the snout, over the eye's inner edge
        S.hull("head", "red_dk", [(s * 0.05, 0.9, 0.84), (s * 0.14, 0.88, 0.86), (s * 0.24, 0.95, 0.5), (s * 0.1, 0.97, 0.46),
                                  (s * 0.2, 0.96, 0.62), (s * 0.08, 0.84, 0.6), (s * 0.24, 0.84, 0.48)])


def neck_tail():
    # the neck: one skin out of the shell's mouth, olive throat; a collar fold where it leaves the shell
    S.loft("spine.2", ("red_lt", "red", "olive"),
           [((0, 0.52, -0.06), 0.3, 0.2, 0.2), ((0, 0.6, 0.18), 0.28, 0.2, 0.2), ((0, 0.66, 0.36), 0.23, 0.17, 0.17),
            ((0, 0.7, 0.5), 0.19, 0.15, 0.14)], sides=8, side=X, front=Y)
    S.hull("spine.2", "red_dk", S.ring_points([((0, 0.55, 0.02), 0.34, 0.22, 0.22), ((0, 0.58, 0.14), 0.32, 0.24, 0.22)],
                                               sides=8, side=X, front=Y, axis=(0, 0.3, 1)))
    S.limb("tail.1", SKIN, (0, 0.47, -0.8), (0, 0.42, -1.06), (0.2, 0.16), (0.11, 0.1), side=X, front=Y)
    S.loft("tail.2", SKIN, [((0, 0.42, -1.06), 0.11, 0.1), ((0, 0.38, -1.18), 0.07, 0.07), ((0, 0.34, -1.28), 0.0)],
           sides=8, side=X, front=Y)


def paw(bone, s, p, toe_z):
    x, _, z = p
    x *= s
    S.hull(bone, SHIN, [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                        ((0.15, 0.0, -0.13), (0.12, 0.17, -0.1), (0.19, 0.0, 0.12), (0.15, 0.15, 0.1))])
    for k in (-1, 0, 1):        # three big claws
        root, tip = x + k * 0.12, x + k * 0.17 + s * 0.02
        reach = toe_z - abs(k) * 0.04
        S.hull(bone, "cream", [(root + o * 0.055, y, z + 0.08) for o in (-1, 1) for y in (0.0, 0.13)]
               + [(tip + o * 0.03, 0.0, reach - 0.05) for o in (-1, 1)] + [(tip, 0.0, reach), (tip, 0.08, reach - 0.09)])


def leg(s, geo, n, toe_z):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    root = (hip[0] - s * 0.08, hip[1] - 0.05, hip[2])                 # the limb leaves the body inboard, under the rim's lip
    S.joint(up, "red", root, 0.17, 0.17, grow=1.0, n=12)
    S.loft(up, SKIN, [(root, 0.14, 0.19), (lerp(hip, knee, 0.45), 0.19, 0.21), (knee, 0.17, 0.18)], sides=8)
    S.joint(lo, "red", knee, 0.17, 0.17, grow=1.0, n=10)
    S.limb(lo, SHIN, knee, (ank[0], 0.08, ank[2]), (0.16, 0.17), (0.17, 0.19))
    paw(lo, s, geo[2], toe_z)


def make():
    shell()
    shell_spikes()
    neck_tail()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.6, -0.85), (0, 0.62, -0.3)), "spine.2": ((0, 0.62, -0.3), (0, 0.62, 0.3)),
        "head": ((0, 0.62, 0.3), (0, 0.7, 1.0)),
        "tail.1": ((0, 0.45, -0.85), (0, 0.42, -1.06)), "tail.2": ((0, 0.42, -1.06), (0, 0.34, -1.28)),
    }
    for s, geo, n, _ in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n007", "quadruped", PALETTE, make, joints())
