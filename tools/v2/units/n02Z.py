"""Salamander (n02Z), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n02Z.py OUT_ID=n02Z-v2 tools/blender/hand_review.sh n02Z quadruped

A low fire lizard of shaped masses: the trunk is one skin per spine bone on a lizard section (flat belly, wide flank,
narrow crown), toned by facet (pale back, sage flank, cream belly); the head is a wedge skull over an open orange
mouth and a dropped jaw; a leg is a shoulder cap on the pivot, a short upper limb, an elbow knuckle, a dark shin and a
splayed three-toed foot; the scorpion tail tapers to a hooked point and carries the lantern on a clamp.
Skeleton, joints, pose constants and clips are the original's (tools/blender/units/n02Z.py), unchanged.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # verde-oliva pastel acastanhado (salvia), faixa dorsal clara, barriga creme; barbatanas, boca e lanterna laranja
    "brown": 0x8E9064, "brown_dk": 0x5F6042, "back": 0xB4B688, "tan": 0xE8DEB8, "dark": 0x3A3E48, "orange": 0xFF8A14, "paw": 0x5C5644,
    "glow": 0xFFC83A,
    "sock": 0x45473A, "orange_dk": 0xD9650C, "tan_dk": 0xC4B88E, "dark_lt": 0x555A66,
}
HIDE = ("back", "brown", "tan")             # top / side / under
LIMB = ("brown", "brown_dk", "brown_dk")
SHIN = ("brown_dk", "sock", "sock")
FIN = ("orange", "orange", "orange_dk")

# juntas (x, y, z) do ombro/quadril, cotovelo/joelho e tornozelo: pernas abertas de lagarto
FRONT = ((0.3, 0.4, 0.35), (0.4, 0.26, 0.32), (0.42, 0.12, 0.34))
HIND = ((0.3, 0.42, -0.35), (0.4, 0.26, -0.35), (0.42, 0.12, -0.33))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))

# the trunk along z: (z, half width, depth up, depth down) about y = 0.47
TRUNK = S.body([(-0.68, 0.15, 0.15, 0.12), (-0.52, 0.28, 0.23, 0.19), (-0.3, 0.33, 0.25, 0.21), (-0.05, 0.28, 0.22, 0.2),
                (0.2, 0.33, 0.245, 0.21), (0.42, 0.27, 0.2, 0.19), (0.54, 0.2, 0.15, 0.15)],
               origin=(0, 0.47, 0), along=Z, side=X, front=Y)
# a lizard's section: narrow crown, shoulder facet, widest at the middle, flank tucking under to a flat belly
LIZARD = [(1, 0), (0.84, 0.6), (0.42, 1), (-0.42, 1), (-0.84, 0.6), (-1, 0), (-0.78, -0.62), (-0.4, -1), (0.4, -1), (0.78, -0.62)]
SKULL = [(1, -0.1), (0.82, 0.55), (0.4, 1), (-0.4, 1), (-0.82, 0.55), (-1, -0.1), (-0.86, -1), (0.86, -1)]
JAW = [(1, 1), (-1, 1), (-1, 0), (-0.6, -1), (0.6, -1), (1, 0)]
LAMP_Z = -0.6


def mir(p, s):
    return (s * p[0], p[1], p[2])


def skin(bone, tones, sections, outline, top=0.9, under=-0.3):
    """A loft along z on a drawn outline, toned by facet: only the crown takes the top tone (a dorsal stripe)."""
    return S.tritone(S.loft(bone, tones[1], sections, outline=outline, axis=Z, side=X, front=Y), tones, top=top, under=under)


def fin(bone, z, top, length=0.3, width=0.085):
    """A dorsal blade swept back: thick at the root, an edge on top."""
    base = 0.62
    pts = [(o * width, base, z + length * 0.5) for o in (-1, 1)] + [(o * width, base, z - length * 0.5) for o in (-1, 1)]
    pts += [(o * width * 0.55, base + (top - base) * 0.55, z - length * 0.42) for o in (-1, 1)]
    pts += [(0, base + (top - base) * 0.5, z + length * 0.22), (0, top, z - length * 0.3), (0, top - 0.05, z - length * 0.58)]
    S.hull(bone, FIN, pts)


def trunk():
    skin("spine.1", HIDE, [TRUNK(-0.68), TRUNK(-0.52), TRUNK(-0.3), TRUNK(-0.1), TRUNK(0.0, -0.025)], LIZARD)
    skin("spine.2", HIDE, [TRUNK(t) for t in (-0.1, -0.05, 0.2, 0.42, 0.54)], LIZARD)
    for z, top in ((0.27, 0.93), (-0.03, 0.97)):
        fin("spine.2", z, top)
    fin("spine.1", -0.32, 0.9, length=0.26)
    for s in (-1, 1):       # tubo de gas da nuca ate a anca, pendurado ao longo do flanco
        S.loft("spine.2", "dark_lt", [((s * 0.2, 0.62, 0.5), 0.055), ((s * 0.33, 0.6, 0.36), 0.055), ((s * 0.36, 0.52, 0.12), 0.055),
                                      ((s * 0.33, 0.5, -0.04), 0.055)], sides=5)
        S.loft("spine.1", "dark_lt", [((s * 0.33, 0.5, -0.04), 0.055), ((s * 0.36, 0.54, -0.18), 0.055), ((s * 0.3, 0.6, -0.3), 0.055)], sides=5)


def tail():
    """Cauda de escorpiao erguida que afina ate uma ponta em gancho e CARREGA a lanterna (identidade), no osso da cauda."""
    S.tritone(S.loft("tail.1", "brown", [((0, 0.5, -0.46), 0.24, 0.2), ((0, 0.6, -0.6), 0.21, 0.19), ((0, 0.8, -0.78), 0.15, 0.15)],
                     sides=8), HIDE)
    S.joint("tail.2", "brown", (0, 0.78, -0.76), 0.145, 0.145, grow=1.1, n=12)
    S.tritone(S.loft("tail.2", "brown", [((0, 0.78, -0.76), 0.145), ((0, 0.98, -0.89), 0.125), ((0, 1.16, -0.9), 0.1),
                                         ((0, 1.31, -0.84), 0.07), ((0, 1.4, -0.72), 0.0)], sides=8), HIDE)
    b = "tail.2"
    # clamp round the tail and the arm under the lantern
    S.loft(b, "dark", [((0, 0.93, -0.88), 0.155), ((0, 0.95, -0.885), 0.165), ((0, 1.0, -0.89), 0.165), ((0, 1.02, -0.89), 0.15)], sides=8)
    S.loft(b, "dark", [((0, 0.97, -0.84), 0.09, 0.05), ((0, 0.94, LAMP_Z), 0.1, 0.05)], shape="rect", side=X, front=Y)
    a, top = (0, 0.9, LAMP_Z), (0, 1.36, LAMP_Z)
    S.lathe(b, ("dark_lt", "dark", "dark"), a, top, [(0.1, 0.0), (0.25, 0.14), (0.25, 0.2)], sides=4)
    S.lathe(b, ("orange", "orange", "orange_dk"), a, top, [(0.29, 0.17), (0.3, 0.22), (0.26, 0.28)], sides=4)
    S.lathe(b, "glow", a, top, [(0.24, 0.24), (0.3, 0.44), (0.25, 0.74)], sides=8)
    S.lathe(b, ("orange", "orange_dk", "orange_dk"), a, top, [(0.2, 0.68), (0.25, 0.74), (0.11, 0.93), (0.0, 1.0)], sides=4)


def head():
    # cranio e focinho numa so cunha (crista clara, face salvia), boca aberta laranja, queixo creme caido, olhos ambar
    skin("head", ("back", "brown", "brown_dk"),
         [((0, 0.5, 0.36), 0.2, 0.15, 0.12), ((0, 0.5, 0.5), 0.27, 0.18, 0.12), ((0, 0.5, 0.66), 0.3, 0.17, 0.12),
          ((0, 0.475, 0.84), 0.23, 0.125, 0.095), ((0, 0.44, 1.0), 0.15, 0.075, 0.06), ((0, 0.42, 1.08), 0.09, 0.035, 0.04)], SKULL)
    S.loft("head", ("orange", "orange", "orange_dk"),
           [((0, 0.36, 0.5), 0.25, 0.04, 0.04), ((0, 0.355, 0.66), 0.31, 0.04, 0.05), ((0, 0.35, 0.84), 0.245, 0.04, 0.06),
            ((0, 0.34, 1.0), 0.165, 0.035, 0.06), ((0, 0.335, 1.07), 0.1, 0.03, 0.04)], shape="rect", axis=Z, side=X, front=Y)
    S.loft("head", ("tan", "tan", "tan_dk"),
           [((0, 0.31, 0.38), 0.2, 0.05, 0.07), ((0, 0.29, 0.6), 0.27, 0.045, 0.08), ((0, 0.26, 0.84), 0.21, 0.04, 0.065),
            ((0, 0.235, 1.03), 0.1, 0.03, 0.035)], outline=JAW, axis=Z, side=X, front=Y)
    for s in (-1, 1):
        # olho ambar: uma gema inclinada no canto do cranio, sob uma sobrancelha curta
        S.hull("head", "glow", [(s * 0.17, 0.6, 0.8), (s * 0.27, 0.54, 0.77), (s * 0.31, 0.57, 0.64), (s * 0.21, 0.67, 0.63),
                                (s * 0.29, 0.66, 0.68), (s * 0.2, 0.52, 0.68)])
        S.hull("head", "brown_dk", [(s * 0.15, 0.67, 0.7), (s * 0.29, 0.66, 0.66), (s * 0.32, 0.69, 0.56), (s * 0.18, 0.71, 0.54),
                                    (s * 0.31, 0.6, 0.56), (s * 0.17, 0.62, 0.56)])


def paw(bone, s, p):
    x, _, z = p
    x *= s
    S.hull(bone, ("paw", "sock", "sock"), [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                                           ((0.09, 0.0, -0.1), (0.07, 0.13, -0.07), (0.13, 0.0, 0.1), (0.1, 0.1, 0.08))])
    for k in (-1, 0, 1):
        fan = k * 0.1 + s * 0.04
        root, tip = (x + fan * 0.5, 0, z + 0.05), (x + fan * 1.5, 0, z + 0.3 - abs(k) * 0.05)
        S.hull(bone, ("paw", "sock", "sock"), [(root[0] + o * 0.06, y, root[2]) for o in (-1, 1) for y in (0.0, 0.11)]
               + [(tip[0] + o * 0.04, 0.0, tip[2] - 0.04) for o in (-1, 1)] + [(tip[0], 0.0, tip[2]), (tip[0], 0.07, tip[2] - 0.08)])


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    back = -1 if geo is FRONT else 1                  # the elbow points back, the knee forward
    # one muscle from inside the flank over the pivot to the elbow, deeper along the body than it is thick
    S.loft(up, LIMB, [((hip[0] - s * 0.1, hip[1] + 0.14, hip[2] - back * 0.02), 0.1, 0.15), (hip, 0.15, 0.2),
                      ((knee[0] + s * 0.02, knee[1], knee[2] + back * 0.03), 0.12, 0.14)], sides=8)
    S.joint(lo, "brown_dk", knee, 0.12, 0.12, grow=1.08, n=10)
    S.limb(lo, SHIN, knee, (ank[0], 0.07, ank[2]), 0.12, (0.1, 0.115))
    paw(lo, s, geo[2])


def make():
    trunk()
    tail()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.5, -0.5), (0, 0.5, -0.05)), "spine.2": ((0, 0.5, -0.05), (0, 0.5, 0.45)),
        "head": ((0, 0.5, 0.45), (0, 0.5, 1.0)),
        "tail.1": ((0, 0.55, -0.5), (0, 0.78, -0.76)), "tail.2": ((0, 0.78, -0.76), (0, 1.12, -0.84)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


def scurry(f, first, last, hit):
    """Ondulacao de lagarto no andar: corpo coleia de lado, cauda balanca contra e patas abrem passo mais largo."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s = math.sin(a)
    pose = {"spine.1": (0, 8 * s, 4 * s), "spine.2": (0, -10 * s, -4 * s), "head": (0, 8 * s, 0),
            "tail.1": (0, -14 * s, 0), "tail.2": (0, -12 * math.sin(a - 0.8), 0),
            "leg1.upper": (22 * s, 0, 0), "leg2.upper": (-22 * s, 0, 0),
            "leg3.upper": (-22 * s, 0, 0), "leg4.upper": (22 * s, 0, 0)}
    return pose, {}


def tail_fire(f, first, last, hit):
    """Chicote alto da cauda de escorpiao: tail.1 sobe acima das espinhas dorsais enquanto tail.2 aponta a lanterna
    laranja para a frente sem encostar no dorso, seguido de recuo do corpo."""
    c = hit or (first + 9)
    tracks = {
        "root": [(first, (0, 0, 0, 0, 0, 0)), (c - 4, (5, 0, 0, 0, 0, 0.12)), (c, (4, 0, 0, 0, 0, 0.14)),
                 (c + 3, (-10, 0, 0, 0, 0, -0.28)), (c + 6, (-7, 0, 0, 0, 0, -0.20)),
                 (c + 11, (0, 0, 0, 0, 0, 0.04)), (last, (0, 0, 0, 0, 0, 0))],
        "spine.1": [(first, (0, 0, 0)), (c - 4, (4, 0, 0)), (c, (6, 0, 0)), (c + 3, (-4, 0, 0)), (last, (0, 0, 0))],
        "spine.2": [(first, (0, 0, 0)), (c - 4, (4, 0, 0)), (c, (6, 0, 0)), (c + 3, (-4, 0, 0)), (last, (0, 0, 0))],
        "head": [(first, (0, 0, 0)), (c - 4, (8, 0, 0)), (c, (10, 0, 0)), (c + 3, (-10, 0, 0)), (last, (0, 0, 0))],
        "tail.1": [(first, (0, 0, 0)), (c - 4, (-28, 0, 0)), (c, (38, 0, 0)), (c + 2, (34, 0, 0)),
                   (c + 4, (16, 0, 0)), (c + 7, (20, 0, 0)), (c + 12, (6, 0, 0)), (last, (0, 0, 0))],
        "tail.2": [(first, (0, 0, 0)), (c - 4, (-16, 0, 0)), (c, (-28, 0, 0)), (c + 2, (-24, 0, 0)),
                   (c + 4, (-10, 0, 0)), (c + 7, (-12, 0, 0)), (c + 12, (-3, 0, 0)), (last, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}, {}


def animate(arm):
    K.overlay(arm, {"walk": (scurry, ("spine.1", "spine.2", "head", "tail.1", "tail.2",
                                      "leg1.upper", "leg2.upper", "leg3.upper", "leg4.upper"), True),
                    "attack": (tail_fire, ("root", "spine.1", "spine.2", "head", "tail.1", "tail.2"))})


H.build("n02Z", "quadruped", PALETTE, make, joints(), keyed=animate)
