"""Skeletal Mage (u00A, biped), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/u00A.py).

    UNIT_SCRIPT=tools/v2/units/u00A.py OUT_ID=u00A-v2 tools/blender/hand_review.sh u00A biped

A skeleton in a hooded petrol-teal oilskin rain cape, the cream gas-mask canister on the chest, the staff planted by
the right foot with a thick green lantern above the hood. The body is written as functions of points and tones
(skull, hood, cape, bone, boot, hand, fist, canister, staff) so the senior form u003 can be built from the same parts;
only make() binds this unit's measures and palette. The staff's brass ferrule and the lantern's pale top are the
original's pieces: anim_refresh.grips measures the right grip from their far vertices.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a top / under tone for cape, hood, bone, staff and canister
    "bone": 0xECE4CC, "bone_dk": 0x8E8262, "robe": 0x1F5560, "robe_dk": 0x173E48, "hood": 0x56A2AC, "boot": 0x24343A, "void": 0x2A2630,
    "eye": 0x2BE35A, "brass": 0xB08A3C, "wood": 0x9A8466, "cap": 0x3A3430, "glow": 0x2FE06A, "glow_lt": 0xB4FFD0,
    "mask": 0xCFC4A4,
    "robe_lt": 0x2A6672, "hood_lt": 0x6CB4BC, "hood_dk": 0x3E8792, "bone_md": 0xC6BB9C, "wood_dk": 0x74624A, "mask_dk": 0xA4987A,
}
ROBE = ("robe_lt", "robe", "robe_dk")
HOOD = ("hood_lt", "hood", "hood_dk")
BONE = ("bone", "bone", "bone_md")
WOOD = ("wood", "wood", "wood_dk")
MASK = ("mask", "mask", "mask_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.2, 0.72, 0.12, 0.24, 0.24, 0.24
WAIST, NECK, TOP = 1.5, 2.16, 2.72
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.46, 2.0, 0.56, 1.5, 1.05
# pose do papel (caster): cajado inclinado à frente na mão direita, lanterna verde acima do capuz e perto do centro
# (rodada 3: conjurador de pé com o cajado plantado: ponteira no chão ao lado do pé direito, haste quase a prumo)
BUTT, HEAD = (-0.7, 0.03, 0.24), (-0.56, 3.05, 0.6)
EL_R, WR_R = (-0.64, 1.52, 0.04), (-0.63, 1.55, 0.42)

SKULL_AT, SKULL_K = (0, 2.4, 0.22), 0.92
CHEST = S.body([(1.44, 0.46, 0.3, 0.3), (1.72, 0.5, 0.31, 0.33), (1.96, 0.64, 0.34, 0.38), (2.1, 0.5, 0.3, 0.34), (2.2, 0.3, 0.24, 0.26)])
SKIRT = [   # y, half width, front, back, pleat depth, tear
    (1.52, 0.46, 0.31, 0.31, 0.0, 0.0), (1.1, 0.63, 0.46, 0.48, 0.04, 0.0), (0.8, 0.81, 0.62, 0.64, 0.07, 0.0),
    (0.54, 0.93, 0.71, 0.73, 0.1, 0.12)]
FOLDS = 6


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def both(pts):
    return [(s * q[0], q[1], q[2]) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------------------------------------------------------------
# parts: every one takes its points and its tones
# ---------------------------------------------------------------------------------------------------------------------
def skull(bone, at, k, tones, jaw_tone, void, eye, tilt=0.0):
    """A sculpted skull about `at` (the middle of the face, between the sockets), `k` times 0.7 m tall: cranium, a
    brow ledge over two deep sockets, flared cheekbones, a nose hole and a darker jaw. `tilt` (degrees) leans it back
    about `at`, so the sockets look up at the match camera from under the brow."""
    c, a = Vector(at), math.radians(tilt)
    up, fwd = Vector((0, math.cos(a), -math.sin(a))), Vector((0, math.sin(a), math.cos(a)))

    def p(q):
        return c + (X * q[0] + up * q[1] + fwd * q[2]) * k

    def pts(qs):
        return [p(q) for q in both(qs)]

    dome = S.ball(p((0, 0.1, -0.05)), (0.26 * k, 0.2 * k, 0.26 * k), n=16, axis=up)
    face = [(0.22, 0.06, 0.23), (0.24, -0.1, 0.2), (0.14, -0.22, 0.24), (0, -0.22, 0.27), (0, 0.2, 0.2), (0.2, -0.2, 0.0)]
    S.hull(bone, tones, dome + pts(face))
    brow = [(0.27, 0.04, 0.18), (0.26, 0.13, 0.16), (0.23, 0.04, 0.3), (0, 0.0, 0.31), (0, 0.1, 0.3), (0, 0.16, 0.2)]
    S.hull(bone, tones, pts(brow))
    for s in (-1, 1):
        cheek = [(0.28, -0.09, 0.08), (0.27, -0.17, 0.07), (0.26, -0.1, 0.27), (0.21, -0.19, 0.27), (0.09, -0.13, 0.3),
                 (0.11, -0.2, 0.28), (0.27, -0.06, 0.2)]
        S.hull(bone, tones, [p(S.mirror(q, s)) for q in cheek])
        S.box(bone, void, p((s * 0.125, -0.045, 0.22)), (0.19 * k, 0.17 * k, 0.1 * k), bevel=0.02 * k,
              axes=(X - up * (s * 0.2), X * (s * 0.2) + up, fwd))
        S.box(bone, eye, p((s * 0.125, -0.05, 0.25)), (0.115 * k, 0.1 * k, 0.06 * k), bevel=0.015 * k, axes=(X, up, fwd))
    S.profile(bone, void, [(-0.055 * k, -0.06 * k), (0.055 * k, -0.06 * k), (0, 0.06 * k)], 0.08 * k, origin=p((0, -0.15, 0.27)),
              u=X, v=up)
    jaw = [(0.21, -0.2, 0.02), (0.2, -0.2, 0.2), (0.14, -0.36, 0.25), (0.15, -0.34, 0.05), (0, -0.38, 0.28), (0, -0.23, 0.28)]
    S.hull(bone, jaw_tone, pts(jaw))


def hood(bone, at, tones, lining, w=0.42, peak=0.44):
    """A cowl about `at` (the middle of the head): a dome hanging to the nape and rising to a peak at the back, sliced
    open at the front on a plane that leans back, so the skull stands clear of it from above; a dark lining inside."""
    c = Vector(at)
    opening, n = c + Vector((0, -0.02, 0.2)), Vector((0, 0.12, 1)).normalized()
    up = Vector((0, 1, -0.12)).normalized()
    dome = S.ball(c + Vector((0, 0.04, -0.06)), (w, 0.31, 0.38), n=18)
    rim = [(0, peak, -0.2), (0, -0.26, -0.46), (0.26, -0.38, -0.34), (w * 0.8, 0.3, 0.3), (0, 0.4, 0.3), (w, -0.2, 0.3),
           (w * 0.66, -0.4, 0.3)]
    S.mass(bone, tones, [*dome, *(c + Vector(q) for q in both(rim))], cuts=[(opening, n)])
    ring = []
    for i in range(8):
        a = i * math.pi / 4
        q = opening + X * (w * 0.76 * math.cos(a)) + up * (0.31 * math.sin(a))
        ring += [q + n * 0.015, q - n * 0.1]
    S.hull(bone, lining, ring)


def cape(tones, hem_tone, under, chest, trunk, skirt, folds, mid):
    """The rain cape: the trunk through the heights `trunk`, with a wide yoke over both shoulder pivots (spine), and ONE pleated bell below the
    waist (pelvis, soft on the thighs), its hem torn in `folds` large tongues a tone down."""
    S.loft("spine", tones, [chest(y) for y in trunk], sides=12, **chest.frame)

    def weigh(q):
        if q[1] > mid:
            return {"pelvis": 1.0}
        if abs(q[0]) < 0.08:
            return {"pelvis": 0.5, "thigh.L": 0.25, "thigh.R": 0.25}
        return {"pelvis": 0.5, "thigh.L" if q[0] > 0 else "thigh.R": 0.5}

    rings = [[(u, y + (zig if i % 2 else -zig), v) for i, (u, v) in enumerate(S.pleated(w, f, b, folds=folds, deep=deep))]
             for y, w, f, b, deep, zig in skirt]
    y, w, f, b, _, _ = skirt[-1]
    rings.append([(u * 0.6, y + 0.16, v * 0.6) for u, v in S.pleated(w, f, b, folds=folds)])
    band = (None,) * (len(skirt) - 2) + (hem_tone, under)
    for part in S.skin("pelvis", tones, rings, paint=lambda k, i: band[k]):
        H.soft(part, weigh)


def bone_limb(bone, tones, a, b, r, knob_a=0.0, knob_b=0.0):
    """A long bone from a to b: a shaft waisted in the middle, a faceted knob of that radius on either end."""
    S.limb(bone, tones, a, b, r * 1.1, r, swell=0.84, sides=6)
    for q, rk in ((a, knob_a), (b, knob_b)):
        if rk:
            S.hull(bone, tones, S.ball(q, rk, n=10))


def boot(shin, foot, tone, x, top, z=0.0):
    """A dark boot: a slouched shaft wide at its top on the shin, a wedge foot."""
    S.loft(shin, tone, [((x, top, z - 0.01), 0.15), ((x, top - 0.05, z - 0.01), 0.2, 0.2), ((x, 0.28, z), 0.16),
                        ((x, 0.1, z), 0.17, 0.19, 0.18)], sides=7, axis=-Y)
    pts = []
    for o in (-1, 1):
        pts += [(x + o * 0.17, 0.02, z - 0.2), (x + o * 0.14, 0.24, z - 0.15), (x + o * 0.19, 0.02, z + 0.22),
                (x + o * 0.15, 0.23, z + 0.12), (x + o * 0.14, 0.02, z + 0.5), (x + o * 0.1, 0.13, z + 0.5)]
    S.hull(foot, tone, pts)


def sleeve(side, tones, sh, el, cuff_to, r=0.18):
    """A short cape sleeve: the upper arm from under the yoke, an elbow on the pivot and a bell cuff that opens over
    the forearm bone as far as `cuff_to`."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    el, cuff_to = Vector(el), Vector(cuff_to)
    S.joint(up, tones[1], sh, r, r, grow=1.05)
    S.limb(up, tones, sh, el, r, r * 0.86, swell=1.05, sides=7)
    S.joint(fore, tones[1], el, r * 0.86, r * 0.86, grow=1.12)
    S.loft(fore, tones, [(el, r * 0.84), (el.lerp(cuff_to, 0.6), r * 1.05), (cuff_to, r * 1.25), (el.lerp(cuff_to, 1.12), r * 0.7)], sides=7)


def open_hand(bone, tone, wrist, tip, w, thumb=Z):
    """An open hand hanging from the wrist to the fingertips, `w` half wide: a wide palm, the fingers as one tapered
    slab and a thumb standing off it toward `thumb`."""
    a, b, t = Vector(wrist), Vector(tip), Vector(thumb).normalized()
    d = (b - a).normalized()
    side = d.cross(t).normalized()
    pts = []
    for o in (-1, 1):
        pts += [a + side * (o * w * 0.7) + t * e * w * 0.45 for e in (-1, 1)]
        pts += [a.lerp(b, 0.5) + side * (o * w) + t * e * w * 0.5 for e in (-1, 1)]
        pts += [b + side * (o * w * 0.55) + t * (0.1 + e * 0.25) * w for e in (-1, 1)]
    S.hull(bone, tone, pts)
    base = a.lerp(b, 0.2) + t * w * 0.4
    S.loft(bone, tone, [(base, w * 0.4), (base + t * w * 0.7 + d * 0.1, w * 0.36), (base + t * w * 0.8 + d * 0.24, w * 0.18)], sides=5)


def fist(bone, tones, thumb_tone, wrist, axis, r=0.17, out=(-0.75, 0.0, 0.3)):
    """A fist closed round a shaft that runs along `axis` through the wrist: a knuckled block on the shaft's own line
    and a thumb across it."""
    w, axis, out = Vector(wrist), Vector(axis).normalized(), Vector(out).normalized()
    c = w + out * 0.03
    S.hull(bone, tones, S.ring_points([(c - axis * 0.17, r * 0.9, r * 0.9), (c - axis * 0.08, r * 1.2, r * 1.25),
                                       (c + axis * 0.08, r * 1.25, r * 1.3), (c + axis * 0.16, r * 0.95, r * 0.95)], sides=7))
    S.loft(bone, thumb_tone, [(w + axis * 0.02 + Z * r + X * 0.15, 0.06), (w + axis * 0.1 + Z * (r + 0.06), 0.08),
                              (w + axis * 0.17 + Z * r - X * 0.14, 0.05)], sides=5, side=Y)


def canister(bone, tones, face_tone, a, b, r=0.26):
    """The gas-mask canister on the chest, a turned drum from a (in the chest) to b: a flange, the drum, a rolled rim
    and the dark filter face; a neck stub on top toward the jaw."""
    a, b = Vector(a), Vector(b)
    S.lathe(bone, tones, a, b, [(r * 0.8, 0.0), (r * 1.06, 0.12), (r * 1.06, 0.3), (r * 0.92, 0.38), (r * 0.92, 0.78), (r, 0.86),
                                (r, 1.0), (r * 0.6, 1.02)], sides=8)
    S.lathe(bone, face_tone, a, b, [(r * 0.62, 0.9), (r * 0.62, 1.1), (r * 0.36, 1.18)], sides=8)
    mid = a.lerp(b, 0.42)
    S.loft(bone, tones, [(mid + Y * r * 0.6, 0.12), (mid + Y * (r + 0.1), 0.11), (mid + Y * (r + 0.16) - Z * 0.03, 0.08)], sides=6, axis=Y)


def staff(bone, butt, head, wood, brass, cap, glow, glow_lt, bars=3):
    """BUTT -> HEAD on the original's measures: its ferrule, a thick turned shaft with a swell under the hand, a brass
    socket and the lantern: ONE bold green mass in a dark cage (gallery, bars, crown), the original's pale top on it."""
    a, b = Vector(butt), Vector(head)
    H.frustum(bone, brass, lerp(butt, head, -0.03), lerp(butt, head, 0.05), (0.12, 0.12), (0.13, 0.13), sides=6)   # ferrule
    S.lathe(bone, wood, a, b, [(0.14, 0.0), (0.19, 0.07), (0.17, 0.16), (0.17, 0.4), (0.2, 0.45), (0.2, 0.555), (0.17, 0.6),
                               (0.17, 0.63)], sides=6)
    S.lathe(bone, brass, a, b, [(0.16, 0.61), (0.2, 0.63), (0.2, 0.655), (0.15, 0.67), (0.24, 0.7)], sides=6)
    S.lathe(bone, cap, a, b, [(0.24, 0.69), (0.38, 0.705), (0.38, 0.725), (0.28, 0.74)], sides=6)
    S.lathe(bone, glow, a, b, [(0.28, 0.725), (0.385, 0.765), (0.375, 0.86), (0.27, 0.96)], sides=6)
    # the cage: `bars` thick dark bars leaning in from the gallery to a dark crown under the pale top (the green
    # shows between them from above)
    axis = (b - a).normalized()
    u, v = S._frame(axis, X, Z)
    for i in range(bars):
        turn = (i + 0.5) * 2 * math.pi / bars
        out = u * math.cos(turn) + v * math.sin(turn)
        S.loft(bone, cap, [(a.lerp(b, 0.73) + out * 0.385, 0.045, 0.04), (a.lerp(b, 0.86) + out * 0.385, 0.045, 0.04),
                           (a.lerp(b, 0.95) + out * 0.28, 0.045, 0.04)], shape="rect", side=axis.cross(out), front=out)
    S.lathe(bone, cap, a, b, [(0.27, 0.935), (0.31, 0.943), (0.31, 0.955), (0.27, 0.963)], sides=6)
    H.frustum(bone, glow_lt, lerp(butt, head, 0.96), lerp(butt, head, 1.04), (0.27, 0.27), (0.1, 0.1), sides=6)


# ---------------------------------------------------------------------------------------------------------------------
# this unit
# ---------------------------------------------------------------------------------------------------------------------
def leg(s, side):
    x = s * LEG_X
    bone_limb(f"thigh.{side}", BONE, (x, HIP, 0), (x, KNEE, 0), 0.12)
    bone_limb(f"shin.{side}", BONE, (x, KNEE, 0.01), (x, 0.4, 0), 0.115, knob_a=0.18)
    boot(f"shin.{side}", f"foot.{side}", "boot", x, 0.44)


def left_arm():
    el, wrist = (0.58, EL_Y, 0.03), (0.57, WR_Y + 0.02, 0.08)
    sleeve("L", ROBE, (SH_X, SH_Y, 0), el, lerp(el, wrist, 0.38))
    bone_limb("forearm.L", BONE, lerp(el, wrist, 0.1), wrist, 0.115, knob_b=0.15)
    open_hand("forearm.L", "bone_dk", (0.57, 1.06, 0.08), (0.57, 0.78, 0.1), 0.15)


def right_arm():
    sleeve("R", ROBE, (-SH_X, SH_Y, 0), EL_R, lerp(EL_R, WR_R, 0.4))
    bone_limb("forearm.R", BONE, lerp(EL_R, WR_R, 0.15), lerp(EL_R, WR_R, 0.92), 0.115)
    fist("forearm.R", BONE, "bone_md", WR_R, Vector(HEAD) - Vector(BUTT))


def make():
    hood("head", (0, 2.46, 0), HOOD, "void")
    skull("head", SKULL_AT, SKULL_K, BONE, "bone_dk", "void", "eye", tilt=18)
    cape(ROBE, "robe_dk", "void", CHEST, (1.44, 1.72, 1.96, 2.1, 2.2), SKIRT, FOLDS, (0.56 + WAIST) / 2)
    canister("spine", MASK, "bone_dk", (0, 1.7, 0.18), (0, 1.7, 0.66), r=0.28)
    for s, side in S.SIDES:
        leg(s, side)
    left_arm()
    right_arm()
    staff("forearm.R", BUTT, HEAD, WOOD, "brass", "cap", "glow", "glow_lt")


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0)), "forearm.L": ((EL_X, EL_Y, 0), (EL_X, WR_Y, 0)),
           "arm.R": ((-SH_X, SH_Y, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("u00A", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
