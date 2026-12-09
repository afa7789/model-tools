"""Void Keeper (n01A), pod, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01A.py OUT_ID=n01A-v2 tools/blender/hand_review.sh n01A pod

The upgrade of the Void Walker (n019): the same void flesh (violet), olive stalk wood and fel green, grown from the
low dome into a tall bud. Two cupped petals, each ONE soft skin over body / stalk.1 / stalk.2 (dark foot, pale tip,
dark hollow inside), the left tall and straight, the right lower and flared; a wine-charcoal core fills the seam
between them and the green nucleus grows out of it and leans forward (where the pod looks); a lilac bulb sits in the
seam on the back; an olive calyx cups the foot of the bud and the four ribbon tendrils hang from knuckles sunk in it.
Skeleton, joints, extras and the clips are the original's (tools/blender/units/n01A.py), unchanged.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "petal": 0x47287C, "petal_dk": 0x2C1C4A, "petal_lt": 0x8452C8, "core": 0x2C1E2C, "lilac": 0xC4B0F0,
    "eye": 0x39FF14, "root": 0x9A9650, "root_dk": 0x4E4C2A,
    "hollow": 0x3A2664, "core_lt": 0x443048, "lilac_dk": 0x9A84CC, "eye_dk": 0x1FB81A, "root_lt": 0xB4B068,
}

# (x, z) do topo de cada tentaculo: os 3 da familia mais o 4o em ossos proprios (extras) para nao soltar na morte
ROOTS = {1: (-0.3, 0.12), 2: (0.3, -0.12), 3: (0.1, 0.2), 4: (-0.1, -0.22)}
# fitas largas: duas largas de frente, duas largas de perfil
WIDE = {1: (0.12, 0.065), 2: (0.12, 0.065), 3: (0.065, 0.12), 4: (0.065, 0.12)}

BODY, MID, TOP = {"body": 1.0}, {"stalk.1": 1.0}, {"stalk.2": 1.0}
W_RINGS = [BODY, BODY, {"body": 0.5, "stalk.1": 0.5}, MID, {"stalk.1": 0.4, "stalk.2": 0.6}, TOP, TOP]
# a petal: (y, seam x, reach outward, half width along z, lean of the ring's middle along z)
LEFT = [(1.0, 0.05, 0.1, 0.13, 0.0), (1.25, 0.09, 0.26, 0.3, 0.0), (1.55, 0.13, 0.31, 0.35, 0.0), (1.85, 0.17, 0.29, 0.33, 0.0),
        (2.08, 0.22, 0.24, 0.26, -0.02), (2.21, 0.28, 0.15, 0.15, -0.03), (2.28, 0.4, 0.0, 0.0, -0.05)]
RIGHT = [(1.0, 0.05, 0.1, 0.13, 0.0), (1.22, 0.09, 0.27, 0.3, 0.0), (1.48, 0.14, 0.32, 0.35, 0.0), (1.74, 0.21, 0.3, 0.32, 0.0),
         (1.94, 0.3, 0.25, 0.25, 0.02), (2.06, 0.4, 0.15, 0.14, 0.03), (2.13, 0.55, 0.0, 0.0, 0.05)]
BAND = ["petal_dk", "petal", "petal", "petal_lt", "petal_lt", "petal_lt"]
# the cupped section: five points of the outer arc, three of the hollow (edges 4 and 7 are the lip)
CUP = [(0.0, -1.0), (0.72, -0.74), (1.0, 0.0), (0.72, 0.74), (0.0, 1.0), (0.3, 0.55), (0.48, 0.0), (0.3, -0.55)]


def petal(s, rows):
    rings = [[(s * (x + t * o), y, lean + w * k) for o, k in CUP] for y, x, t, w, lean in rows]

    def paint(k, i):
        return BAND[k] if i < 4 else "root" if i in (4, 7) else "hollow"

    S.skin("body", "petal", rings, paint=paint, weights=W_RINGS)


def core():
    """The wine-charcoal heart in the seam between the petals, and the green nucleus that grows out of it."""
    rows = [(0.98, 0.07, 0.1), (1.25, 0.13, 0.2), (1.55, 0.18, 0.22), (1.85, 0.17, 0.2), (2.0, 0.12, 0.12)]
    S.sweep("body", ("core_lt", "core", "core"), [((0, y, 0), w, d) for y, w, d in rows], sides=8,
            weights=[BODY, BODY, {"body": 0.5, "stalk.1": 0.5}, MID, {"stalk.1": 0.5, "stalk.2": 0.5}])
    bud = [((0, 1.72, 0.02), 0.12, 0.12), ((0, 1.98, 0.08), 0.19, 0.2, 0.22), ((0, 2.2, 0.26), 0.17, 0.16, 0.2),
           ((0, 2.33, 0.46), 0.1, 0.09, 0.11), ((0, 2.4, 0.62), 0.0)]
    S.sweep("stalk.2", ("eye", "eye", "eye_dk"), bud, sides=8, weights=[MID, {"stalk.1": 0.5, "stalk.2": 0.5}, TOP, TOP, TOP])


def bulb():
    """Lilac bulb on the back, bedded in the seam between the petals."""
    S.mass("stalk.1", ("lilac", "lilac", "lilac_dk"), S.ball((0, 1.6, -0.34), (0.24, 0.34, 0.2), n=18))


def calyx():
    """Olive cup the bud stands in: the tendrils' knuckles sink into its rim."""
    S.loft("body", ("root", "root_dk", "root_dk"),
           [((0, 0.9, 0), 0.1, 0.09), ((0, 0.98, 0), 0.3, 0.24), ((0, 1.1, 0), 0.37, 0.3), ((0, 1.2, 0), 0.3, 0.27),
            ((0, 1.26, 0), 0.2, 0.2)], sides=10)


def root_points(n):
    x, z = ROOTS[n]
    return [(x, 1.1, z), (x * 1.3, 0.55, z * 1.3), (x * 1.6, 0.02, z * 1.6)]         # abrem para fora: quatro fitas


def tendrils():
    for n in ROOTS:
        a, b, c = root_points(n)
        w = WIDE[n]
        thin = tuple(r * 0.45 for r in w)
        S.joint(f"tendril{n}.1", "root", a, 0.12, 0.12, grow=1.1, n=16)
        S.limb(f"tendril{n}.1", ("root_lt", "root", "root"), a, b, w, tuple(r * 0.85 for r in w), swell=1.15, sides=6)
        S.joint(f"tendril{n}.2", "root_dk", b, 0.1, 0.1, grow=1.2, n=16)
        S.limb(f"tendril{n}.2", "root_dk", b, c, tuple(r * 0.85 for r in w), thin, swell=1.1, sides=6)     # pes escuros


def make():
    petal(-1, LEFT)
    petal(1, RIGHT)
    core()
    bulb()
    calyx()
    tendrils()


def joints():
    out = {"body": ((0, 0.95, 0), (0, 1.5, 0)), "stalk.1": ((0, 1.5, 0), (0, 1.95, 0)),
           "stalk.2": ((0, 1.95, 0), (0, 2.4, 0))}
    for n in (1, 2, 3):
        a, b, c = root_points(n)
        out[f"tendril{n}.1"], out[f"tendril{n}.2"] = (a, b), (b, c)
    return out


def extra_bones():
    a, b, c = root_points(4)
    return [("tendril4.1", "body", a, b), ("tendril4.2", "tendril4.1", b, c)]


def idle_sway(f, first, last, hit):
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    pose = {"body": (3 * math.sin(a), 0, 4 * math.cos(a), 0, 0.05 * (1 - math.cos(2 * a)) / 2, 0),
            "stalk.1": (5 * math.sin(a - 0.6), 0, 5 * math.cos(a - 0.6)),
            "stalk.2": (6 * math.sin(a - 1.1), 0, 6 * math.cos(a - 1.1))}
    for n in ROOTS:
        p = a - 0.8 * n
        pose[f"tendril{n}.1"] = (6 * math.sin(p), 0, 6 * math.cos(p))
        pose[f"tendril{n}.2"] = (8 * math.sin(p - 0.7), 0, 8 * math.cos(p - 0.7))
    return pose, {}


def drift_walk(f, first, last, hit):
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    pose = {"body": (10 + 4 * math.sin(2 * a), 0, 5 * math.sin(a), 0, 0.07 * (1 - math.cos(2 * a)) / 2, 0),
            "stalk.1": (-6 + 4 * math.sin(2 * a - 0.5), 0, 4 * math.sin(a - 0.5)),
            "stalk.2": (-4 + 5 * math.sin(2 * a - 1.0), 0, 5 * math.sin(a - 1.0))}
    for n in ROOTS:
        p = a - 0.9 * n
        pose[f"tendril{n}.1"] = (16 + 10 * math.sin(p), 0, 8 * math.cos(p))
        pose[f"tendril{n}.2"] = (14 + 12 * math.sin(p - 0.8), 0, 10 * math.cos(p - 0.8))
    return pose, {}


def tendril4_aim(share):
    x, z = ROOTS[4]
    d = math.hypot(x, z)
    ox, oy = x / d, -z / d
    return {"tendril4.1": (ox, oy, -1.0 + 0.8 * share), "tendril4.2": (ox, oy, -1.0 + 1.0 * share)}


def animate(arm):
    all_bones = ("body", "stalk.1", "stalk.2", *(f"tendril{n}.{p}" for n in ROOTS for p in (1, 2)))
    K.overlay(arm, {"idle": (idle_sway, all_bones, False), "walk": (drift_walk, all_bones, False)})
    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["pod"]["wilt"]
    aims = {4: tendril4_aim(0.6), **{d: tendril4_aim(1.0) for d in (5, 6, 7, 10)}}
    H._aimed_death(arm, act, {"keys": motion["keys"], "aims": aims})
    H._grounded(arm, act, motion["floor"], motion.get("grounds", "root"))


H.build("n01A", "pod", PALETTE, make, joints(), extras=extra_bones(), keyed=animate)
