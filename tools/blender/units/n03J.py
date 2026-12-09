"""Ironpaw Guardian (n03J), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n03J.py OUT_ID=n03J-v2 tools/blender/hand_review.sh n03J biped

The middle form of the panda soldier (n03G -> n03J -> n03O), in the construction the two share: one skinned pear
trunk whose plum apron, cream belt and white rump are flat bands of the same skin, a hull skull with muzzle and
wrapping eye patches, a joint on every pivot, turned brass (pauldron domes, chest canteen). Its own gear and palette
stay: bare head (no hat: the white face and the dark ears are the top of the figure), slate-navy suit, plum apron
with three brass studs, brass pauldrons, heavy gauntlets, boots, the back board and the cream mash paddle. Constants,
joints and the build call are the original's (tools/blender/units/n03J.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a light step of the suit, the apron and the paddle's shaded faces
    "fur": 0xDDE1EC, "fur_dk": 0xC3C8D6, "patch": 0x3C4458, "ear": 0x4A5368, "navy": 0x4A5368, "navy_dk": 0x3A4256,
    "navy_lt": 0x5E6880, "maroon": 0x6E2A58, "maroon_lt": 0x8A3A70, "maroon_dk": 0x57204A, "brass": 0xF2B62A,
    "pauld": 0xE0A83A, "pauld_dk": 0xB98428, "rim": 0x6B6560, "glove": 0x4E453F, "glove_lt": 0x5E534B,
    "boot": 0x2B2523, "pole": 0x9A7A52, "pole_dk": 0x5E4A3A, "paddle": 0xE9DDBE, "paddle_dk": 0xCDBE98,
    "cream": 0xE7D2A0, "nose": 0x34343C, "eye": 0xF2F2F2,
}
SUIT = ("navy_lt", "navy", "navy_dk")

HIP, WAIST, NECK, TOP = 0.85, 1.4, 2.12, 2.72
KNEE, ANKLE, LEG_X = 0.55, 0.17, 0.39
SH_X, SH_Y = 0.68, 2.02
# papel fwd (idle_fwd / walk_fwd): pá de mosto nas duas mãos, cabo atrás do quadril direito, cabeça em T clara 1,3x
# inclinada à frente e para cima, passando do corpo pelo centro
BUTT, TIP = Vector((-1.0, 1.05, -0.75)), Vector((0.0, 1.75, 1.4))
ELBOW = {"L": (0.6, 1.52, 0.5), "R": (-1.0, 1.55, -0.32)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.64) + Vector((0.08, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.3) + Vector((-0.05, 0.03, 0)))}
HAFT = (TIP - BUTT).normalized()
ACROSS = (S.X - HAFT * HAFT.dot(S.X)).normalized()      # level-ish, across the haft: the T bar runs along it
FLAT = HAFT.cross(ACROSS)

# the trunk: (height, half width, half depth front, back). The pear comes from the depth ahead, not from the width:
# the haft passes the right flank 0.59 m from the trunk's axis and has to show between the two fists
BODY = S.body([(0.52, 0.4, 0.32, 0.32), (0.74, 0.62, 0.54, 0.5), (0.96, 0.69, 0.64, 0.54), (1.1, 0.7, 0.67, 0.55),
               (1.24, 0.68, 0.67, 0.55), (1.6, 0.6, 0.58, 0.5), (1.9, 0.6, 0.46, 0.45), (2.06, 0.46, 0.36, 0.36),
               (2.18, 0.3, 0.27, 0.27)])
ROWS = (0.52, 0.74, 0.96, 1.1, 1.24, 1.6, 1.9, 2.06, 2.18)
RINGS = [S.ring_points([BODY(t)], sides=12, **BODY.frame) for t in ROWS]


def _band(k, i):
    """The tone of the trunk facet above ring k on section edge i: apron ahead, belt right round, white rump behind."""
    a, b = RINGS[k][i], RINGS[k][(i + 1) % 12]
    x, z = (a.x + b.x) / 2, (a.z + b.z) / 2
    ahead = z > 0 and abs(x) < 0.42
    if ahead and 1 <= k <= 5:
        return "maroon"
    if k == 3:
        return "cream"
    if k == 2 and z < 0 and abs(x) < 0.42:
        return "fur"
    if k == 7:
        return "fur"
    return "navy_dk" if k == 0 else None


def torso():
    weights = []
    for t in ROWS:
        k = min(max((t - 1.2) / 0.35, 0.0), 1.0)
        weights.append({b: w for b, w in (("pelvis", 1 - k), ("spine", k)) if w > 0})
    S.skin("spine", SUIT, [[tuple(p) for p in ring] for ring in RINGS], paint=_band, weights=weights)
    # the apron's skirt: one chamfered plate hanging from the belly over the thighs, its three brass studs flush
    top, low = 1.0, 0.6
    zt, zl = BODY(top)[2] - 0.04, 0.52
    pts = []
    for y, z, w in ((top, zt, 0.4), (0.74, zl + 0.05, 0.46), (low + 0.08, zl, 0.47), (low, zl - 0.01, 0.4)):
        pts += [(s * w, y, z + dz) for s in (-1, 1) for dz in (0.0, -0.14)]
    S.hull("pelvis", "maroon", pts)
    for x in (-0.3, 0.0, 0.3):
        S.lathe("pelvis", "brass", (x, 0.76, zl - 0.02), (x, 0.762, zl + 0.085), [(0.13, 0.0), (0.13, 0.75), (0.09, 1.0)], sides=8)
    # the chest canteen: turned brass, one piece
    c = BODY(1.72)[2] + 0.06
    S.lathe("spine", "brass", (0.03, 1.5, c), (0.03, 1.96, c),
            [(0.08, 0.0), (0.16, 0.1), (0.18, 0.4), (0.14, 0.68), (0.08, 0.76), (0.08, 0.98), (0.0, 1.0)], sides=8)
    # the back board in its plum frame
    S.box("spine", "maroon_lt", (0, 1.68, -0.6), (1.0, 0.8, 0.22), bevel=0.05)
    S.box("spine", "cream", (0, 1.68, -0.71), (0.82, 0.64, 0.1), bevel=0.03)


def head():
    c = Vector((0, 2.4, 0.1))
    skull = S.ball(c, (0.47, 0.33, 0.39), n=20)
    skull += [Vector((s * 0.45, 2.26, 0.2)) for s in (-1, 1)] + [Vector((s * 0.22, 2.1, z)) for s in (-1, 1) for z in (-0.12, 0.2)]
    S.hull("head", "fur", skull)
    S.loft("head", "fur_dk", [((0, 2.31, 0.38), 0.22, 0.15), ((0, 2.29, 0.6), 0.17, 0.12), ((0, 2.28, 0.68), 0.1, 0.07)],
           sides=6, side=S.X, front=S.Y)
    S.box("head", "nose", (0, 2.33, 0.68), (0.16, 0.1, 0.07), bevel=0.02)
    for s in (-1, 1):
        patch = S.ball((s * 0.21, 2.46, 0.4), (0.15, 0.13, 0.09), n=12)
        S.hull("head", "patch", [*patch, Vector((s * 0.46, 2.33, 0.2)), Vector((s * 0.45, 2.46, 0.2))])
        S.box("head", "eye", (s * 0.19, 2.46, 0.475), (0.09, 0.045, 0.04), bevel=0.012)
        S.hull("head", "ear", S.ball((s * 0.36, 2.7, 0.0), (0.17, 0.15, 0.11), n=12))


def leg(s, side):
    x = s * LEG_X
    knee = (x, KNEE, 0.0)
    S.loft(f"thigh.{side}", "navy_dk", [((x, HIP + 0.1, 0), 0.27, 0.29), ((x, 0.72, 0.01), 0.29, 0.31), (knee, 0.26, 0.27)],
           sides=8, axis=S.Y)
    S.joint(f"shin.{side}", "navy", (x, KNEE + 0.03, 0.03), 0.26, 0.26, grow=1.06)
    S.lathe(f"shin.{side}", "boot", (x, 0.06, -0.03), (x, 0.56, -0.01),
            [(0.25, 0.0), (0.26, 0.5), (0.3, 0.9), (0.31, 1.0), (0.24, 1.0)], sides=8)       # the boot's flared shaft
    foot = S.loft(f"foot.{side}", "boot", [((x, 0.13, zz), w, up, 0.13) for zz, w, up in
                                          ((-0.3, 0.18, 0.08), (-0.16, 0.27, 0.17), (0.18, 0.29, 0.16), (0.36, 0.24, 0.08), (0.42, 0.15, 0.02))],
                  sides=8, side=S.X, front=S.Y, axis=S.Z)
    S.cut(foot, (0, 0.015, 0), (0, -1, 0))
    S.hull(f"foot.{side}", "glove", S.ball((x, 0.13, 0.27), (0.25, 0.13, 0.17), n=12))      # the toe cap, a step lighter


def arm(s, side, t):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up, "navy", sh + Vector((-s * 0.06, -0.02, 0)), 0.27, 0.27, grow=1.04)
    S.limb(up, SUIT, sh, el, (0.25, 0.26), (0.21, 0.22), swell=1.06)
    # the pauldron: a turned brass dome in a thin iron rim, low on the shoulder so the head stays the top
    a = sh + Vector((s * 0.02, 0.02, 0))
    d = Vector((s * 0.9, 0.44, 0)).normalized()
    S.lathe(up, "rim", a, a + d * 0.3, [(0.27, 0.0), (0.335, 0.4), (0.335, 0.62), (0.27, 0.72)], sides=10)
    S.lathe(up, ("pauld", "pauld_dk", "pauld_dk"), a, a + d * 0.3, [(0.29, 0.55), (0.3, 0.74), (0.24, 1.05), (0.12, 1.24), (0.0, 1.3)], sides=10)
    S.joint(fore, "navy", el, 0.22, 0.22, grow=1.06)
    S.limb(fore, "navy_dk", el, el.lerp(wr, 0.5), (0.21, 0.22), (0.2, 0.21))
    # the gauntlet: a flared cuff turned on the forearm, and the fist closed round the haft
    S.lathe(fore, "glove", el, wr, [(0.2, 0.36), (0.29, 0.42), (0.3, 0.52), (0.24, 0.8), (0.22, 1.0)], sides=8)
    grip = BUTT.lerp(TIP, t)
    out = (wr - grip).normalized()
    fist = S.ball(grip + out * 0.03, (0.24, 0.2, 0.24), n=14, axis=HAFT)
    fist += S.ring_points([(grip - out * 0.16, 0.15)], sides=6, axis=out)         # the knuckles, past the haft
    S.hull(fore, "glove_lt", fist)


def paddle():
    b = "forearm.R"
    frame = {"side": ACROSS, "front": FLAT}

    def at(k):
        return BUTT.lerp(TIP, k)
    S.lathe(b, "pole_dk", at(-0.012), at(0.06), [(0.0, 0.0), (0.12, 0.2), (0.14, 0.6), (0.11, 1.0)], sides=6)     # butt cap
    S.loft(b, "pole", [(at(0.03), 0.105), (at(0.3), 0.115), (at(0.64), 0.115), (at(0.8), 0.125)], sides=6, **frame)
    S.loft(b, "pole_dk", [(at(0.74), 0.13), (at(0.77), 0.165), (at(0.86), 0.175), (at(0.9), 0.3, 0.17), (at(0.915), 0.34, 0.15)],
           sides=6, **frame)                                                                                # the socket, spreading into the bar
    # the T bar: one drawn slab inside the original's corners, its near corners chamfered, the far edge a step darker
    neck, far = at(0.9), TIP + (TIP - at(0.9)) * 0.6
    ln = (far - neck).length
    cut = ln * 0.72         # two drawn pieces: S.split on a bevelled profile leaves open edges
    bar = [(-0.6, 0.0), (0.6, 0.0), (0.72, ln * 0.45), (0.72, cut), (-0.72, cut), (-0.72, ln * 0.45)]
    S.profile(b, "paddle", bar, 0.3, origin=neck, u=ACROSS, v=HAFT, bevel=0.04)
    S.profile(b, "paddle_dk", [(-0.72, cut - 0.02), (0.72, cut - 0.02), (0.72, ln), (-0.72, ln)], 0.3, origin=neck, u=ACROSS, v=HAFT, bevel=0.04)


def make():
    head()
    torso()
    for s, side, t in ((1, "L", 0.64), (-1, "R", 0.3)):
        arm(s, side, t)
        leg(s, side)
    paddle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.04), (s * LEG_X, 0.06, 0.4))
    return out


_W = Vector(WRIST["R"])
H.build("n03J", "biped", PALETTE, make, joints(), hand=f"R:{_W.x - TIP.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
