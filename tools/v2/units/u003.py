"""Greater Skeletal Mage (u003, biped), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/u003.py). The senior form of the Skeletal Mage u00A: the same skull, cowl, robe, bones and hands.

    UNIT_SCRIPT=tools/v2/units/u003.py OUT_ID=u003-v2 tools/blender/hand_review.sh u003 biped

A hooded skeleton in a long flared rust-brown robe under two big khaki shoulder plates, the forked staff planted by the
right foot with the green arc framed between its prongs above the hood, and a leather drum pack on the back topped by
two cream insulators with a green spark between them. The staff's ferrule and the arc's pale top are the original's
pieces: anim_refresh.grips measures the right grip from their far vertices.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a top / under tone for robe, hood, plates, bone, staff and insulators
    "robe": 0x6B4632, "robe_dk": 0x4A3022, "hood": 0x8A6046, "pad": 0x8E7E58, "pad_dk": 0x5E523B, "bone": 0xEEE7D0,
    "bone_dk": 0x8E8262, "staff": 0x9A8A62, "eye": 0x35E04A, "pack": 0x5A5F56, "ring": 0xEFE6C8, "cork": 0x5A4A36,
    "glow": 0x2FE06A, "glow_lt": 0xB4FFD0,
    "robe_lt": 0x7A5139, "hood_lt": 0x9C7052, "hood_dk": 0x744E38, "pad_lt": 0xA08F66, "bone_md": 0xC8BD9E,
    "staff_dk": 0x74674A, "ring_dk": 0xC4B994,
}
ROBE = ("robe_lt", "robe", "robe_dk")
HOOD = ("hood_lt", "hood", "hood_dk")
PAD = ("pad_lt", "pad", "pad_dk")
BONE = ("bone", "bone", "bone_md")
WOOD = ("staff", "staff", "staff_dk")
RING = ("ring", "ring", "ring_dk")
LEATHER = ("pad_dk", "pad_dk", "cork")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.2, 0.72, 0.18, 0.26, 0.28, 0.27
WAIST, NECK, TOP = 1.5, 2.16, 2.72
SH_X, SH_Y, EL_X, EL_Y = 0.5, 2.0, 0.48, 1.5
# pose do papel (caster): cajado bifurcado inclinado à frente na mão direita, forquilha com arco verde acima do capuz
# (rodada 3: conjurador de pé com o cajado plantado: ponteira no chão ao lado do pé direito, haste quase a prumo)
BUTT, FORK = (-0.7, 0.03, 0.24), (-0.56, 3.0, 0.6)
EL_R, WR_R = (-0.66, 1.6, 0.04), (-0.63, 1.58, 0.43)
PACK_Z = -0.52

SKULL_AT, SKULL_K = (0, 2.4, 0.22), 0.95
CHEST = S.body([(1.44, 0.4, 0.29, 0.29), (1.72, 0.44, 0.3, 0.31), (1.96, 0.54, 0.32, 0.34), (2.1, 0.44, 0.28, 0.32), (2.2, 0.28, 0.23, 0.25)])
SKIRT = [   # y, half width, front, back, pleat depth, tear
    (1.52, 0.4, 0.3, 0.3, 0.0, 0.0), (1.1, 0.5, 0.38, 0.4, 0.04, 0.0), (0.74, 0.6, 0.46, 0.48, 0.07, 0.0),
    (0.52, 0.66, 0.5, 0.52, 0.09, 0.0), (0.34, 0.7, 0.53, 0.55, 0.1, 0.04)]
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


def foot(bone, tone, x, z=0.0):
    """A bare bone foot: one wedge from the heel to the toes, high at the ankle."""
    pts = []
    for o in (-1, 1):
        pts += [(x + o * 0.17, 0.02, z - 0.2), (x + o * 0.13, 0.24, z - 0.13), (x + o * 0.2, 0.02, z + 0.2),
                (x + o * 0.15, 0.22, z + 0.1), (x + o * 0.17, 0.02, z + 0.5), (x + o * 0.12, 0.11, z + 0.5)]
    S.hull(bone, tone, pts)


def pauldron(s, side, tones, under):
    """The big shoulder plate, falling from the collar over the arm: a ridged upper plate and a darker lame under it."""
    def m(pts):
        return [(s * x, y, z) for x, y, z in pts]

    S.hull(f"arm.{side}", tones, m([(0.24, 2.3, 0.22), (0.24, 2.3, -0.24), (0.46, 2.4, 0.0), (0.82, 2.06, 0.2), (0.82, 2.06, -0.22),
                                    (0.86, 1.94, 0.0), (0.3, 2.08, 0.3), (0.3, 2.08, -0.32), (0.76, 1.9, 0.26), (0.76, 1.9, -0.28)]))
    S.hull(f"arm.{side}", under, m([(0.42, 2.0, 0.27), (0.42, 2.0, -0.29), (0.84, 1.84, 0.0), (0.8, 1.7, 0.19), (0.8, 1.7, -0.21),
                                    (0.5, 1.78, 0.25), (0.5, 1.78, -0.27), (0.74, 1.62, 0.0)]))


def pack(bone, z, leather, ring, cork, glow):
    """The drum pack on the back, lying across it, and on its top two ceramic insulators of two fat ribs each, spread
    apart and standing behind the hood, with the spark as one green mass between them."""
    S.lathe(bone, leather, (-0.42, 1.84, z), (0.42, 1.84, z), [(0.2, 0.0), (0.29, 0.07), (0.29, 0.93), (0.2, 1.0)], sides=8)
    zi = z - 0.12
    for x in (-0.4, 0.4):
        S.lathe(bone, ring, (x, 2.06, zi), (x, 2.62, zi), [(0.11, 0.0), (0.11, 0.1), (0.17, 0.18), (0.17, 0.44), (0.11, 0.52), (0.11, 0.58),
                                                           (0.155, 0.66), (0.155, 0.88), (0.1, 0.96), (0.1, 1.0)], sides=7)
        S.lathe(bone, cork, (x, 2.06, zi), (x, 2.62, zi), [(0.08, 0.98), (0.08, 1.12), (0.04, 1.16)], sides=6)
    c = Vector((0, 2.44, zi))
    S.hull(bone, glow, [c + X * 0.22, c - X * 0.22, c + Y * 0.17, c - Y * 0.17, c + Z * 0.17, c - Z * 0.17])


def staff(bone, butt, fork, wood, dark, glow, glow_lt):
    """BUTT -> FORK on the original's measures: its ferrule, a thick turned shaft with a swell under the hand, a dark
    socket and cradle, the yoke with two prongs and ONE bold green mass framed between them, the original's pale top
    on it."""
    a, b = Vector(butt), Vector(fork)

    def at(t, x=0.0):
        return a.lerp(b, t) + X * x

    H.frustum(bone, dark, lerp(butt, fork, -0.03), lerp(butt, fork, 0.05), (0.12, 0.12), (0.12, 0.12), sides=6)   # ferrule
    S.lathe(bone, wood, a, b, [(0.12, 0.0), (0.16, 0.06), (0.14, 0.14), (0.14, 0.44), (0.17, 0.48), (0.17, 0.57), (0.14, 0.61),
                               (0.14, 0.74)], sides=6)
    S.lathe(bone, dark, a, b, [(0.15, 0.7), (0.2, 0.72), (0.2, 0.75), (0.16, 0.77)], sides=6)
    d = (b - a).normalized()
    fwd = X.cross(d).normalized()
    yoke = [at(0.73), at(0.76, -0.3), at(0.76, 0.3), at(0.83, -0.44), at(0.83, 0.44), at(0.85, -0.3), at(0.85, 0.3)]
    S.hull(bone, wood, [p + fwd * e for p in yoke for e in (-0.15, 0.15)])
    for s in (-1, 1):
        S.loft(bone, wood, [(at(0.8, s * 0.33), 0.15, 0.15), (at(0.92, s * 0.47), 0.13, 0.14), (at(1.04, s * 0.56), 0.1, 0.1)], sides=6)
    S.hull(bone, dark, S.ring_points([(at(0.82), 0.24, 0.2), (at(0.87), 0.3, 0.24)], sides=6, axis=d))                # cradle
    S.hull(bone, glow, S.ring_points([(at(0.85), 0.24, 0.2), (at(0.92), 0.45, 0.3), (at(1.0), 0.34, 0.2)], sides=6, axis=d))
    H.frustum(bone, glow_lt, lerp(butt, fork, 1.0), lerp(butt, fork, 1.1), (0.34, 0.16), (0.08, 0.06), sides=6)     # chama alta


# ---------------------------------------------------------------------------------------------------------------------
# this unit
# ---------------------------------------------------------------------------------------------------------------------
def leg(s, side):
    k, f = s * KNEE_X, s * FOOT_X
    bone_limb(f"thigh.{side}", BONE, (s * LEG_X, HIP, 0), (k, KNEE, 0), 0.12)
    bone_limb(f"shin.{side}", BONE, (k, KNEE, 0.01), (f, ANKLE, 0), 0.115, knob_a=0.17, knob_b=0.15)
    foot(f"foot.{side}", "bone_dk", f)


def left_arm():
    """Braço livre: pende ao lado (é o que balança no walk do papel)."""
    el, wrist = (EL_X, EL_Y, 0.08), (0.52, 1.22, 0.1)
    pauldron(1, "L", PAD, "pad_dk")
    sleeve("L", ROBE, (SH_X, SH_Y, 0), el, wrist, r=0.19)
    open_hand("forearm.L", "bone", wrist, (0.52, 0.86, 0.13), 0.15)


def right_arm():
    pauldron(-1, "R", PAD, "pad_dk")
    sleeve("R", ROBE, (-SH_X, SH_Y, 0), EL_R, lerp(EL_R, WR_R, 0.5), r=0.19)
    bone_limb("forearm.R", BONE, lerp(EL_R, WR_R, 0.3), lerp(EL_R, WR_R, 0.92), 0.11)
    fist("forearm.R", BONE, "bone_md", WR_R, Vector(FORK) - Vector(BUTT))


def make():
    hood("head", (0, 2.46, 0), HOOD, "robe_dk", w=0.44, peak=0.64)
    skull("head", SKULL_AT, SKULL_K, BONE, "bone_dk", "robe_dk", "eye", tilt=18)
    cape(ROBE, "robe_dk", "robe_dk", CHEST, (1.44, 1.72, 1.96, 2.1, 2.2), SKIRT, FOLDS, (0.34 + WAIST) / 2)
    S.loft("spine", "robe_dk", [CHEST(t, g) for t, g in ((1.9, 0.0), (1.97, 0.05), (2.1, 0.05), (2.24, 0.04))], sides=12, **CHEST.frame)   # collar
    S.loft("pelvis", "robe_dk", [((0, 1.46, 0.27), 0.09, 0.05), ((0, 1.1, 0.36), 0.11, 0.05), ((0, 0.74, 0.44), 0.13, 0.05),
                                 ((0, 0.4, 0.5), 0.14, 0.05)], shape="rect")                                       # front seam
    pack("spine", PACK_Z, LEATHER, RING, "cork", "glow")
    for s, side in S.SIDES:
        leg(s, side)
    left_arm()
    right_arm()
    staff("forearm.R", BUTT, FORK, WOOD, "pad_dk", "glow", "glow_lt")


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0.08)), "forearm.L": ((EL_X, EL_Y, 0.08), (EL_X, 1.0, 0.08)),
           "arm.R": ((-SH_X, SH_Y, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("u003", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
