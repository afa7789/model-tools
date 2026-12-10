"""Greater Skeleton Archer (n01L, biped), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/n01L.py). The senior form of the Skeleton Archer (n00D): the same skeleton (sculpted skull with
the green eyes, knobbed bones in three tones, dark gaiters and boots, a bolt-action rifle drawn in profile), heavier
and in its own gear.

    UNIT_SCRIPT=tools/v2/units/n01L.py OUT_ID=n01L-v2 tools/blender/hand_review.sh n01L biped

A skeleton in a blue-grey campaign greatcoat: ONE coat skin with lighter shoulders, a belt, a pleated skirt soft on
the thighs, a stand-up collar open at the throat (the bone neck shows), two crossed straps. A pale steel helmet with
a flared brim, cut high over the brow so the skull shows from the match camera, its neck guard darker. On the back a
pack with the green lantern on top. The long rifle is levelled ahead in both bone fists: a stock in profile, a steel
receiver with its bolt, a scope with two bells, a stepped barrel; its butt plate and muzzle brake are the original's
end pieces (the grips are measured from them).

skull, neck, bone_leg, shaft and knob are n00D's (copied: no import of another unit).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a top or shadow tone per material
    "coat": 0x72838C, "coat_dk": 0x55646D, "coat_lt": 0x93A2AA, "strap": 0x8A7556, "bone": 0xE8E1C8, "bone_dk": 0xB5A885,
    "helmet": 0xC2C8CE, "boot": 0x3E3832, "helmet_dk": 0x6E737B, "eye": 0x35E04A, "black": 0x2C2E33, "wood": 0x9C6638,
    "steel": 0x5A5E66, "steel_lt": 0xB4B9C0, "glow": 0x2FE06A, "pack": 0x4A4F45,
    "bone_lt": 0xF2ECD8, "helmet_md": 0xA3A9B1, "boot_lt": 0x524A42, "wood_lt": 0xB67C46, "wood_dk": 0x6E4A2E,
    "pack_lt": 0x5F6558, "pack_dk": 0x3A3E37, "steel_md": 0x7A7F88,
}
BONE = ("bone", "bone", "bone_dk")
SKULL = ("bone_lt", "bone", "bone_dk")
COAT = ("coat_lt", "coat", "coat_dk")
BOOT = ("boot_lt", "boot", "boot")
WOOD = ("wood_lt", "wood", "wood_dk")
STEEL = ("steel_md", "steel", "steel")
PACK = ("pack_lt", "pack", "pack_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.1, 0.5, 0.17, 0.28, 0.36, 0.4
WAIST, NECK, TOP = 1.42, 2.16, 2.72
SH_X, SH_Y = 0.58, 2.12
# pose do papel (idle_fwd / walk_fwd): fuzil nivelado na altura do peito FORA do flanco esquerdo do casaco (sem
# atravessar o tronco nem sobrar coronha atrás das costas sob a mochila), duas mãos no fuzil
BUTT, TIP = (0.68, 1.66, -0.18), (0.24, 1.62, 1.98)
ELBOW = {"L": (0.82, 1.64, -0.02), "R": (-0.62, 1.62, 0.42)}


def on_gun(t):
    return tuple(BUTT[i] + (TIP[i] - BUTT[i]) * t for i in range(3))


HAND_L, HAND_R = on_gun(0.24), on_gun(0.50)

# the coat's trunk: (height, half width, half depth front, back)
TRUNK_ROWS = ((1.34, 0.5, 0.38, 0.37), (1.6, 0.52, 0.4, 0.38), (1.9, 0.6, 0.42, 0.39), (2.06, 0.6, 0.4, 0.38),
              (2.16, 0.46, 0.32, 0.3), (2.26, 0.28, 0.24, 0.22))
TRUNK = S.body(TRUNK_ROWS)


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def hem(p):
    if p[1] > 0.9:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


# ---------------------------------------------------------------------------------------------------------------------
# the skeleton (n00D's parts)
# ---------------------------------------------------------------------------------------------------------------------
def shaft(bone, tones, a, b, ra, rb, waist=0.78):
    """A limb bone: a shaft that thins toward its middle and flares into both ends (the knobs sit on the pivots)."""
    mid = (ra + rb) / 2 * waist
    return S.tritone(S.loft(bone, tones[1], [(lerp(a, b, 0.0), ra), (lerp(a, b, 0.22), mid * 1.04), (lerp(a, b, 0.6), mid),
                                             (lerp(a, b, 0.86), rb * 0.96), (lerp(a, b, 1.0), rb)], sides=6), tones)


def knob(bone, tones, pivot, r, axis=Y, squash=1.0, n=12):
    """A knobbed joint on a pivot, toned by facet."""
    return S.tritone(S.joint(bone, tones[1], pivot, r, r, grow=1.0, axis=axis, squash=squash, n=n), tones)


def skull(tones, eye, socket, at=(0, 2.2, 0.0), k=1.0):
    """The skull on the head bone, `at` = the jaw hinge under its middle, k its size: a cranium that narrows to the
    upper jaw, a brow ridge standing over two sunken sockets (the lit eyes inside), cheekbones, a nose hole and a
    darker lower jaw with a chin."""
    o = Vector(at)

    def p(x, y, z):
        return o + Vector((x, y, z)) * k

    face = [p(s * x, y, z) for s in (-1, 1) for x, y, z in ((0.215, 0.27, 0.26), (0.24, 0.11, 0.2), (0.14, 0.0, 0.27),
                                                             (0.15, 0.0, -0.02))]
    S.mass("head", tones, [*S.ball(p(0, 0.26, -0.02), (0.26 * k, 0.2 * k, 0.28 * k), n=18), *face, p(0, 0.08, -0.27)])
    S.wedge("head", tones[0], p(0, 0.275, 0.3), (0.5 * k, 0.07 * k, 0.085 * k), bevel=0.012)                # brow ridge
    for s in (-1, 1):
        tilt = ((1, -s * 0.22, 0), (s * 0.22, 1, 0), Z)
        S.box("head", socket, p(s * 0.108, 0.18, 0.255), (0.175 * k, 0.15 * k, 0.05 * k), bevel=0.012, axes=tilt)
        S.box("head", eye, p(s * 0.108, 0.175, 0.285), (0.125 * k, 0.115 * k, 0.06 * k), bevel=0.01, axes=tilt)
        S.box("head", tones[0], p(s * 0.175, 0.085, 0.25), (0.15 * k, 0.065 * k, 0.12 * k), bevel=0.015,
              axes=((1, s * 0.3, -s * 0.5), (-s * 0.3, 1, 0), (s * 0.5, 0, 1)))                              # cheekbone
    S.box("head", socket, p(0, 0.075, 0.262), (0.075 * k, 0.1 * k, 0.04 * k), bevel=0.012, taper=0.6)       # nose hole
    S.box("head", tones[0], p(0, -0.005, 0.25), (0.25 * k, 0.05 * k, 0.07 * k), bevel=0.012)                # upper teeth
    jaw = [p(s * x, y, z) for s in (-1, 1) for x, y, z in ((0.2, 0.06, -0.03), (0.19, -0.07, 0.0), (0.115, -0.13, 0.26),
                                                            (0.13, -0.035, 0.29), (0.18, -0.02, 0.08))]
    S.hull("head", tones[2], [*jaw, p(0, -0.15, 0.29), p(0, -0.04, 0.31)])


def neck(tones, a=(0, 1.98, 0), b=(0, 2.22, 0), r=0.1):
    S.lathe("head", tones[1], a, b, [(r, 0.0), (r * 1.25, 0.2), (r * 0.9, 0.5), (r * 1.25, 0.78), (r, 1.0)], sides=6)


def bone_leg(s, side, tones, boot, hip, knee, ankle):
    """Thigh bone and shin bone between knobbed hip, knee and ankle; a dark gaiter open at its top and a boot. The
    senior's bones are thicker, and its gaiter reaches nearly to the knee (the original's)."""
    hip, knee, ankle = (Vector(S.mirror(q, s)) for q in (hip, knee, ankle))
    shaft(f"thigh.{side}", tones, hip, knee, 0.18, 0.17)
    knob(f"shin.{side}", tones, knee, 0.215)
    top = lerp(knee, ankle, 0.3)
    S.tritone(S.loft(f"shin.{side}", boot[1], [(top + Y * 0.05, 0.16), (top, 0.2, 0.195), (lerp(top, ankle, 0.55), 0.165),
                                               (ankle - Y * 0.02, 0.18, 0.185)], sides=7), boot)
    x = ankle.x
    foot = []
    for o in (-1, 1):
        foot += [(x + o * 0.19, 0.03, -0.16), (x + o * 0.16, ankle.y + 0.07, -0.12), (x + o * 0.2, 0.03, 0.22),
                 (x + o * 0.16, ankle.y + 0.06, 0.1), (x + o * 0.14, 0.03, 0.46), (x + o * 0.11, 0.13, 0.46)]
    S.mass(f"foot.{side}", boot, foot)


# ---------------------------------------------------------------------------------------------------------------------
# the senior's gear
# ---------------------------------------------------------------------------------------------------------------------
def helmet(y=2.5):
    """The steel helmet, one skin: a brim that flares and drops from the brow (cut high: the skull shows from the
    match camera) round to a deep neck guard, darker at the back, under a dome with a flattened crown."""
    n = 12

    def ring(h, w, f, b, drop=0.0, c=0.0):
        out = []
        for i in range(n):
            a = (i + 0.5) * 2 * math.pi / n                 # 0 = front, pi = back
            fore = math.cos(a)
            out.append((w * math.sin(a), h - drop * (1 - fore) / 2, c + (f if fore > 0 else b) * fore))
        return out

    rings = [ring(y + 0.03, 0.43, 0.3, 0.47, drop=0.21, c=-0.03), ring(y + 0.05, 0.335, 0.29, 0.35, drop=0.06, c=-0.03),
             ring(y + 0.13, 0.33, 0.325, 0.34), ring(y + 0.21, 0.25, 0.25, 0.26, c=-0.01), ring(y + 0.24, 0.1, 0.1, 0.1, c=-0.01)]
    back = set(range(n // 4, 3 * n // 4))

    def paint(k, i):
        return "helmet_dk" if k == 0 and i in back else None

    S.skin("head", ("helmet", "helmet", "helmet_md"), rings, paint=paint)


def collar():
    """The coat's stand-up collar on the shoulders, open in a V at the throat: the bone neck stands in it."""
    rows = ((2.06, 0.37, 0.31, 0.33), (2.2, 0.36, 0.3, 0.33), (2.31, 0.38, 0.31, 0.36))
    S.loft("spine", "coat_dk", [((0, h, -0.02), S.pleated(w, f, b, folds=5, gap=34, apex=0.45)) for h, w, f, b in rows],
           axis=Y)


def coat():
    """ONE coat: the trunk skin with lighter shoulders, the yoke over both arm pivots, a dark belt, the skirt flaring
    to an uneven hem (soft on the thighs, a dark vent down its front) and two crossed straps."""
    S.loft("spine", COAT, [TRUNK(r[0]) for r in TRUNK_ROWS], sides=12, **TRUNK.frame)
    S.mass("spine", ("coat_lt", "coat_lt", "coat"), S.ball((0, SH_Y + 0.03, -0.01), (SH_X + 0.1, 0.12, 0.3), n=20))
    S.belt("pelvis", "coat_dk", TRUNK, WAIST - 0.08, WAIST + 0.08, lift=0.04, sides=12)
    rows = ((1.38, 0.5, 0.385, 0.375, 0.0), (1.08, 0.57, 0.44, 0.42, 0.0), (0.77, 0.65, 0.51, 0.49, 0.035))
    wave = (0.0, 1.0, 0.2, -0.8, 0.4, 0.9, -0.3, -1.0, 0.1, 0.8, -0.6, 0.3, 1.0, -0.4)
    rings = [[(u, h + ragged * wave[i], v) for i, (u, v) in enumerate(S.pleated(w, f, b, folds=7, deep=0.07))]
             for h, w, f, b, ragged in rows]

    def paint(k, i):
        return "coat_dk" if k == 1 and i in (0, 13) else None

    for part in S.skin("pelvis", ("coat", "coat", "coat_dk"), rings, paint=paint):
        H.soft(part, hem)
    for face in (1, -1):
        S.band("spine", "strap", TRUNK, [(0.38, 2.1), (-0.4, 1.52)], 0.17, face=face, lift=0.04, sink=0.06)


def arm(s, side, hand, grip):
    """The sleeve: a shoulder cap on the pivot, the upper sleeve, an elbow, an open cuff to the middle of the forearm;
    out of it the forearm bone and a fist closed round the rifle's axis."""
    sh, elbow, hand = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(hand)
    S.mass(f"arm.{side}", ("coat_lt", "coat_lt", "coat"), S.ball(sh + Vector((s * 0.03, -0.05, 0)), (0.2, 0.17, 0.23), n=16))
    S.limb(f"arm.{side}", ("coat_lt", "coat_lt", "coat"), sh, elbow, (0.17, 0.2), (0.15, 0.17), swell=1.1, sides=7)
    S.joint(f"forearm.{side}", "coat", elbow, 0.16, 0.16, grow=1.1, n=12)
    wrist = elbow.lerp(hand, 0.5)
    S.loft(f"forearm.{side}", "coat_dk", [(elbow, 0.15), (elbow.lerp(hand, 0.3), 0.16), (wrist, 0.185), (wrist + (hand - elbow) * 0.02, 0.15)],
           sides=7)
    shaft(f"forearm.{side}", BONE, elbow.lerp(hand, 0.4), hand, 0.125, 0.12)
    S.hull(f"forearm.{side}", "bone_lt", S.ball(hand + Vector((s * 0.02, 0.0, 0)), (0.18, 0.15, 0.19), n=14, axis=grip))


def rifle(bone, wood, steel):
    """The long scoped rifle along BUTT -> TIP: the original's butt section and muzzle brake at the two ends (the
    grips are measured from them); between them a stock drawn in profile, a receiver with its bolt, a scope with two
    bells on its mounts and a stepped barrel."""
    b, m = Vector(BUTT), Vector(TIP)
    axis = (m - b).normalized()
    up = (Y - axis * Y.dot(axis)).normalized()
    out = axis.cross(up).normalized()
    if out.x < 0:
        out = -out
    length = (m - b).length
    H.frustum(bone, wood[2], tuple(b), tuple(b + axis * 0.05), (0.13, 0.21), (0.13, 0.205), sides=4)          # butt plate
    stock = [(0.03, -0.2), (0.03, 0.17), (0.3, 0.16), (0.44, 0.07), (0.62, 0.08), (0.72, 0.12), (0.62 * length, 0.11),
             (0.66 * length, 0.0), (0.74 * length, -0.01), (0.76 * length, -0.1), (0.6 * length, -0.15), (0.9, -0.17),
             (0.66, -0.11), (0.5, -0.085), (0.36, -0.12), (0.1, -0.21)]
    S.tritone(S.profile(bone, wood[1], stock, 0.27, origin=b, u=axis, v=up, bevel=0.02), wood)
    S.box(bone, steel[1], b + axis * 0.98 + up * 0.15, (0.13, 0.1, 0.42), bevel=0.025, axes=(out, up, axis))     # receiver
    grip = b + axis * 0.8 + up * 0.19 + out * 0.22
    S.loft(bone, steel[1], [(b + axis * 0.84 + up * 0.15, 0.045), (grip, 0.04)], sides=4)                       # bolt handle
    S.hull(bone, "steel_lt", S.ball(grip, 0.1, n=10))                                                           # its knob
    S.lathe(bone, steel[1], b + axis * (0.62 * length - 0.04), b.lerp(m, 0.88),
            [(0.12, 0.0), (0.12, 0.2), (0.095, 0.26), (0.09, 1.0)], sides=6)                                    # stepped barrel
    H.frustum(bone, "steel_lt", on_gun(0.88), on_gun(1.0), (0.13, 0.13), (0.14, 0.14), sides=6)                 # muzzle brake
    a, e = b.lerp(m, 0.36) + up * 0.27, b.lerp(m, 0.6) + up * 0.27
    S.lathe(bone, "steel_lt", a, e, [(0.1, 0.0), (0.1, 1.0)], sides=6)                                          # scope tube
    S.lathe(bone, "black", a, e, [(0.11, -0.02), (0.14, 0.0), (0.14, 0.17), (0.11, 0.2)], sides=6)              # its bells
    S.lathe(bone, "black", a, e, [(0.11, 0.8), (0.13, 0.83), (0.13, 1.0), (0.11, 1.02)], sides=6)
    for t in (0.33, 0.67):
        S.box(bone, steel[1], a.lerp(e, t) - up * 0.11, (0.09, 0.14, 0.1), bevel=0.02, axes=(out, up, axis))    # its mounts


def lantern(z=-0.56):
    """The pack on the back, a flap over its top, and the green lantern standing on it on the body's axis (below the
    helmet's brim): a dark foot, the faceted glass, a roof with eaves."""
    pts = []
    for s in (-1, 1):
        pts += [(s * 0.35, 1.38, -0.36), (s * 0.37, 1.42, -0.74), (s * 0.3, 1.9, -0.36), (s * 0.31, 1.88, -0.72),
                (s * 0.38, 1.66, -0.8)]
    S.mass("spine", PACK, [*pts, (0, 1.5, -0.84), (0, 1.84, -0.78)])
    S.hull("spine", "pack_lt", [(s * a, h, c) for s in (-1, 1) for a, h, c in ((0.33, 1.87, -0.34), (0.34, 1.86, -0.76),
                                                                                 (0.3, 1.95, -0.38), (0.3, 1.94, -0.72), (0.36, 1.7, -0.83))])
    S.lathe("spine", "black", (0, 1.92, z), (0, 2.0, z), [(0.22, 0.0), (0.22, 0.5), (0.17, 1.0)], sides=6)
    S.lathe("spine", "glow", (0, 1.98, z), (0, 2.3, z), [(0.14, 0.0), (0.243, 0.3), (0.243, 0.66), (0.14, 1.0)], sides=6)     # the lens
    for k in range(3):                                                                                           # the frame
        turn = math.pi / 2 + k * 2 * math.pi / 3
        post = Vector((0.25 * math.cos(turn), 0, 0.25 * math.sin(turn)))
        S.box("spine", "black", Vector((0, 2.14, z)) + post, (0.055, 0.34, 0.055), bevel=0.012)
    S.lathe("spine", "black", (0, 2.28, z), (0, 2.38, z), [(0.17, 0.0), (0.18, 0.25), (0.06, 1.0)], sides=6)


def make():
    skull(SKULL, "eye", "black", at=(0, 2.2, 0.07), k=1.04)
    neck(BONE, r=0.115)
    helmet()
    collar()
    coat()
    gun = Vector(TIP) - Vector(BUTT)
    for s, side in S.SIDES:
        bone_leg(s, side, BONE, BOOT, (LEG_X, HIP, 0), (KNEE_X, KNEE, 0), (FOOT_X, ANKLE, 0))
        arm(s, side, {"L": HAND_L, "R": HAND_R}[side], gun)
    rifle("forearm.L", WOOD, STEEL)
    lantern()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], {"L": HAND_L, "R": HAND_R}[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


_G = tuple(TIP[i] - HAND_L[i] for i in range(3))
H.build("n01L", "biped", PALETTE, make, joints(), hand=f"L:{_G[0]:.2f},{_G[2]:.2f},{_G[1]:.2f}",
        dropped=(0.68, -0.12, -0.72), flat=True)
