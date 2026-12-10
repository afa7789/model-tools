"""Ice Queen (n014), geometry standard v2: the original's concept, skeleton and pose (tools/blender/units/n014.py).

    UNIT_SCRIPT=tools/v2/units/n014.py OUT_ID=n014-v2 tools/blender/hand_review.sh n014 biped

Long flared purple coat as ONE pleated skin (the folds are in the section, not sticks laid on it) with the white hem
cut from the same skin, a large pale capelet over both shoulders with a notch for the brooch, bell sleeves with fur
cuffs, a hood round a pale face, a tiara of three large blades, and the staff leaning forward in the right hand with
a long gem-cut crystal (pavilion, girdle, crown) in a gold setting. The ferrule and the crystal's apex are where the
original's staff ends were: the grip is measured between them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import Y  # noqa: E402

PALETTE = {
    "purple": 0x8440A8, "purple_dk": 0x5C2C80, "purple_lt": 0xA264C4, "snow": 0xEEE8FB, "white": 0xD6CCF0, "white_dk": 0xA99CD0,
    "gold": 0xE0AC38, "gold_dk": 0xB07E24, "black": 0x3A3040, "boot": 0x57496A, "sole": 0x2A2230,
    "cyan": 0x22C8E0, "cyan_lt": 0xA0F0F8, "cyan_dk": 0x1A9CC0, "face": 0xF3DCCB, "brown": 0x5A4030,
}
COAT = ("purple_lt", "purple", "purple_dk")
FUR = ("snow", "white", "white_dk")
ICE = ("cyan_lt", "cyan", "cyan_dk")
GOLD = ("gold", "gold", "gold_dk")

HIP, KNEE, ANKLE, LEG_X = 1.2, 0.6, 0.1, 0.2
WAIST, NECK, TOP = 1.5, 2.1, 2.72
SH_X, SH_Y = 0.44, 1.85
R_EL, R_WR = (-0.72, 1.48, -0.04), (-0.58, 1.5, 0.46)
L_EL, L_WR = (0.53, 1.46, -0.06), (0.55, 1.1, 0.1)
BUTT, HEAD = (-0.76, 0.25, -0.15), (-0.36, 2.36, 1.05)

CHEST = S.body([(1.40, 0.22, 0.19, 0.18), (1.50, 0.2, 0.17, 0.165), (1.66, 0.25, 0.215, 0.18), (1.82, 0.31, 0.25, 0.2),
                (2.0, 0.3, 0.2, 0.2), (2.12, 0.17, 0.16, 0.16)])
# the skirt: (height, half width, half depth front, back, pleat depth as a share of the radius)
SKIRT = [(0.46, 0.57, 0.46, 0.5, 0.22), (0.68, 0.53, 0.42, 0.45, 0.2), (0.98, 0.42, 0.33, 0.35, 0.13),
         (1.25, 0.31, 0.25, 0.26, 0.05), (1.47, 0.215, 0.185, 0.18, 0.0)]
PLEATS = 7          # odd: no fold on the centre line, the coat is not a striped bell
MANTLE = [(1.0, 0.5), (0.62, 1.0), (0.2, 0.92), (0.0, 0.62), (-0.2, 0.92), (-0.62, 1.0), (-1.0, 0.5),
          (-1.0, -0.55), (-0.6, -1.0), (0.6, -1.0), (1.0, -0.55)]        # a notch at the throat for the brooch
CAPE = [(1.72, 0.58, 0.31, 0.33), (1.79, 0.6, 0.34, 0.36), (1.94, 0.54, 0.29, 0.3), (2.05, 0.36, 0.22, 0.23), (2.11, 0.2, 0.18, 0.19)]
TIP = (-0.336, 2.5261, 1.0525)      # the crystal's apex, the staff's highest vertex: where the original's lantern top was (the grip is measured to it)


def hem(p):
    """The coat's hem follows the thigh of its side; its top stays on the pelvis."""
    if p[1] > 0.95:
        return {"pelvis": 1.0}
    t = (0.95 - p[1]) / 0.5
    return {"pelvis": 1 - min(1.0, t) * 0.6, "thigh.L" if p[0] > 0 else "thigh.R": min(1.0, t) * 0.6}


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def pleated(y, rw, rf, rb, deep):
    """One section of the skirt in metres: 2 * PLEATS points, every second one drawn in (a fold)."""
    out = []
    for i in range(2 * PLEATS):
        a = math.pi / 2 + 2 * math.pi * (i + 0.5) / (2 * PLEATS)
        k = 1 - deep * (i % 2)
        c, s = math.cos(a) * k, math.sin(a) * k
        out.append((rw * c, (rf if s > 0 else rb) * s))
    return ((0, y, 0), out)


def head():
    hood = S.loft("head", "purple", [((0, 2.06, 0), 0.17, 0.17), ((0, 2.2, -0.01), 0.21, 0.2, 0.21), ((0, 2.37, -0.02), 0.25, 0.225, 0.25),
                                     ((0, 2.52, -0.03), 0.22, 0.2, 0.23), ((0, 2.62, -0.04), 0.15, 0.14, 0.16), ((0, 2.67, -0.04), 0.0)],
                  sides=10, axis=Y)
    S.cut(hood, (0, 2.36, 0.13), (0, -0.3, 1))                     # the face opening: a flat slanted cut
    S.tritone(hood, COAT)
    # a pale face: one plane with brow, cheeks and a narrow chin, proud of the hood's opening
    S.hull("head", "face", [(s * x, y, z) for s in (-1, 1) for x, y, z in
                            ((0.125, 2.46, 0.16), (0.155, 2.38, 0.19), (0.1, 2.25, 0.2), (0.0, 2.17, 0.2), (0.0, 2.35, 0.25),
                             (0.0, 2.46, 0.2), (0.12, 2.46, 0.04), (0.08, 2.2, 0.06))])
    # goggles (the original's visor): a dark frame wider than the face, two large icy lenses proud of it
    S.box("head", "purple_dk", (0, 2.40, 0.22), (0.205, 0.08, 0.06), bevel=0.01)
    for s in (-1, 1):   # lenses tipped up toward the match camera, saturated so they read on the pale face
        S.box("head", "cyan", (s * 0.095, 2.41, 0.275), (0.085, 0.065, 0.025), bevel=0.012,
              axes=((1, 0, -s * 0.3), (0, 1, -0.6), (s * 0.3, 0.6, 1)))
    # tiara: a band and three large blades, the tall one over the brow
    S.tritone(S.lathe("head", "gold", (0, 2.46, -0.03), (0, 2.56, -0.03), [(0.2, 0.0), (0.255, 0.15), (0.27, 1.0), (0.18, 1.0)], sides=10), GOLD)
    for deg, tall, wide in ((0, 0.3, 0.15), (125, 0.27, 0.14), (-125, 0.27, 0.14)):
        a = math.radians(deg)
        r, t = Vector((math.sin(a), 0, math.cos(a))), Vector((math.cos(a), 0, -math.sin(a)))
        base = Vector((0, 2.52, -0.03)) + r * 0.225
        S.loft("head", "gold", [(base, wide, 0.055), (base + r * 0.03 + Y * tall * 0.4, wide * 0.85, 0.045), (base + r * 0.06 + Y * tall, 0.0)],
               sides=4, shape="point", side=t, front=r)
    S.box("head", "cyan", (0, 2.52, 0.23), (0.11, 0.11, 0.06), bevel=0.02, taper=0.5)      # the ice stone on the tiara


def body():
    S.loft("spine", "purple", [CHEST(y) for y in (1.44, 1.5, 1.66, 1.82, 2.0, 2.12)], sides=10, **CHEST.frame)
    S.belt("pelvis", "gold", CHEST, 1.43, 1.55, lift=0.045, sides=10)
    # the capelet: one large pale mass over both shoulders, notched at the throat
    S.tritone(S.loft("spine", "white", [((0, y, 0.0), [(a * w, b * (f if b > 0 else k)) for a, b in MANTLE]) for y, w, f, k in CAPE],
                     axis=Y), FUR)
    S.box("spine", "gold", (0, 1.88, 0.3), (0.2, 0.22, 0.1), bevel=0.025, axes=(S.X, (0, 1, -0.45), (0, 0.45, 1)), taper=0.6)   # brooch
    skirt = S.loft("pelvis", "purple", [pleated(*row) for row in SKIRT], axis=Y)
    top, band = S.split(skirt, (0, 0.66, 0), (0, -1, 0), tone="white")
    H.soft(top, hem)
    H.soft(band, hem)


def leg(s, side):
    x = s * LEG_X
    S.limb(f"thigh.{side}", "purple_dk", (x, HIP + 0.05, 0), (x, KNEE, 0.02), (0.14, 0.15), (0.12, 0.13), sides=6)
    S.joint(f"shin.{side}", "boot", (x, KNEE, 0.02), 0.13, 0.13, n=10)
    S.limb(f"shin.{side}", "black", (x, KNEE, 0.01), (x, 0.16, 0), (0.14, 0.15), (0.115, 0.125, 0.135), swell=1.15, sides=6)
    S.lathe(f"shin.{side}", "boot", (x, 0.42, 0.01), (x, 0.56, 0.01), [(0.14, 0.0), (0.175, 0.3), (0.185, 1.0), (0.13, 1.0)], sides=6)   # folded cuff
    # the boot: heel, raised instep, a toe that narrows and lifts; the sole is cut from the same skin
    foot = S.loft(f"foot.{side}", "black", [((x, lift, z), [(-w, 0.0), (w, 0.0), (w, h * 0.55), (w * 0.5, h), (-w * 0.5, h), (-w, h * 0.55)])
                                            for z, w, h, lift in ((-0.2, 0.09, 0.14, 0.0), (-0.13, 0.135, 0.27, 0.0), (0.03, 0.15, 0.3, 0.0),
                                                                  (0.2, 0.155, 0.17, 0.0), (0.33, 0.12, 0.11, 0.015), (0.42, 0.05, 0.06, 0.05))],
                  axis=S.Z, side=S.X, front=Y)
    S.split(foot, (0, 0.055, 0), (0, -1, 0), tone="sole")


def arm(s, side, el, wr):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh = (s * SH_X, SH_Y, 0)
    S.joint(a, "purple", sh, 0.13, 0.14, grow=1.0, n=10)                               # under the capelet
    S.limb(a, "purple", sh, el, (0.13, 0.14), (0.12, 0.125), swell=1.2, sides=6)
    S.joint(f, "purple_dk", el, 0.12, 0.125, grow=1.2, n=12)                              # the elbow: a darker cap both sleeves sink into
    # the forearm is a bell sleeve: narrow at the elbow, wide at the fur cuff
    S.limb(f, "purple", el, lerp(el, wr, 0.7), (0.11, 0.115), (0.155, 0.16), sides=6)
    S.tritone(S.lathe(f, "white", lerp(el, wr, 0.6), lerp(el, wr, 0.9), [(0.15, 0.0), (0.19, 0.2), (0.205, 0.8), (0.13, 1.0)], sides=6), FUR)


def hands():
    d = Vector(HEAD) - Vector(BUTT)
    S.hull("forearm.R", "black", S.ball(lerp(BUTT, HEAD, 0.592), (0.135, 0.12, 0.135), n=12, axis=d))     # closed on the shaft
    tip = (L_WR[0], L_WR[1] - 0.24, L_WR[2] + 0.05)
    S.loft("forearm.L", "black", [(lerp(L_WR, tip, -0.1), 0.09, 0.1), (lerp(L_WR, tip, 0.5), 0.1, 0.13), (lerp(L_WR, tip, 1.0), 0.07, 0.08)],
           sides=6)


def staff():
    f, d = "forearm.R", Vector(HEAD) - Vector(BUTT)
    S.lathe(f, "brown", BUTT, HEAD, [(0.085, 0.0), (0.1, 0.3), (0.1, 0.6), (0.085, 0.76)], sides=6)
    H.frustum(f, "gold", lerp(BUTT, HEAD, -0.03), lerp(BUTT, HEAD, 0.05), (0.13, 0.13), (0.11, 0.11), sides=6)       # ferrule, as the original's: the grip's other end
    S.tritone(S.lathe(f, "gold", BUTT, HEAD, [(0.1, 0.68), (0.14, 0.71), (0.21, 0.765), (0.21, 0.785), (0.13, 0.785)], sides=6), GOLD)   # setting
    # the crystal: a long gem cut, pavilion point in the setting, a girdle, a tall crown to the apex
    S.tritone(S.loft(f, "cyan", [(lerp(BUTT, HEAD, 0.74), 0.0), (lerp(BUTT, HEAD, 0.79), 0.15), (lerp(BUTT, HEAD, 0.865), 0.265),
                                 (lerp(BUTT, HEAD, 0.89), 0.265), (lerp(BUTT, HEAD, 0.99), 0.14), (TIP, 0.0)], sides=6, axis=d), ICE)


def make():
    head()
    body()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    hands()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), L_EL), "forearm.L": (L_EL, L_WR),
           "arm.R": ((-SH_X, SH_Y, 0), R_EL), "forearm.R": (R_EL, R_WR)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.4))
    return out


H.build("n014", "biped", PALETTE, make, joints(), dropped="ground", flat=True)
