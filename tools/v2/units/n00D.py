"""Skeleton Archer (n00D, biped), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/n00D.py). The sheet and the original draw a bolt-action rifle held in both hands, not a bow.

    UNIT_SCRIPT=tools/v2/units/n00D.py OUT_ID=n00D-v2 tools/blender/hand_review.sh n00D biped

A skeleton in a field cap. Bones are thick and few: a sculpted skull (brow ridge, sunken sockets with the green eyes,
cheekbones, a darker jaw), ONE ribcage (a shadow core under three broad rib bands and the shoulder yoke), a winged
pelvis, limb bones as tapered shafts between knobbed joints, in three tones (top, bone, shadow). Dark gaiters and
boots. The cap keeps its green band, flared crown, light top and drooping peak. The rifle is a stock drawn in
profile (butt, wrist under the left fist, fore-end under the right), a steel receiver with its bolt, a turned barrel;
its butt plate and muzzle are the original's end pieces (the grips are measured from them).

The body parts are functions of points and tones (skull, cap, ribcage, pelvis, bone_leg, bone_arm, rifle): the senior
form n01L is remade from them.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a top tone per material, the ribcage's shadow and a charcoal for the sockets
    "bone": 0xD6CDB0, "bone_dk": 0xA89C78, "cap": 0x8A6444, "cap_lt": 0xAE8660, "boot": 0x4A3626, "cap_dk": 0x5A3E2A,
    "band": 0x35E04A, "strap": 0x5A3A26, "cart": 0xEDEBE3, "wood": 0x6A4228, "steel": 0x8A8E96, "eye": 0x35E04A,
    "bone_lt": 0xE6DEC4, "hollow": 0x6E6046, "socket": 0x2C2822, "boot_lt": 0x5E4632, "wood_lt": 0x83573A,
    "wood_dk": 0x4E3020, "steel_lt": 0xA9ADB5,
}
BONE = ("bone", "bone", "bone_dk")          # the body keeps the original's value: shadow under, the hollow between
SKULL = ("bone_lt", "bone", "bone_dk")       # the face alone takes a lighter top: brow, cheekbones, teeth
CAP = ("cap_lt", "cap", "cap_dk")
BOOT = ("boot_lt", "boot", "boot")
WOOD = ("wood_lt", "wood", "wood_dk")
STEEL = ("steel_lt", "steel", "steel")

HIP, KNEE, ANKLE, LEG_X = 1.3, 0.74, 0.16, 0.2
WAIST, NECK, TOP = 1.55, 2.12, 2.74
SH_X, SH_Y = 0.4, 2.06
# pose do papel (idle_fwd / walk_fwd): fuzil nivelado na altura do peito FORA da caixa torácica esquerda (sem atravessar
# os quadris nem encostar na costela atrás), duas mãos no fuzil
BUTT, MUZZLE = (0.46, 1.72, -0.14), (0.20, 1.70, 1.82)
ELBOW = {"L": (0.60, 1.66, -0.04), "R": (-0.46, 1.64, 0.34)}


def on_rifle(t):
    return tuple(BUTT[i] + (MUZZLE[i] - BUTT[i]) * t for i in range(3))


HAND_L, HAND_R = on_rifle(0.24), on_rifle(0.52)

# the ribcage: (height, half width, half depth front, back)
CAGE_ROWS = ((1.6, 0.21, 0.16, 0.15), (1.68, 0.3, 0.2, 0.19), (1.82, 0.355, 0.235, 0.21), (1.96, 0.35, 0.22, 0.2),
             (2.06, 0.27, 0.17, 0.16))
CAGE = S.body(CAGE_ROWS)
RIBS = ((1.615, 1.72), (1.755, 1.87), (1.905, 2.005))        # three broad bands, the shadow core between them


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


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
    S.wedge("head", tones[0], p(0, 0.275, 0.3), (0.5 * k, 0.08 * k, 0.12 * k), bevel=0.012)                 # brow ridge
    for s in (-1, 1):
        tilt = ((1, -s * 0.22, 0), (s * 0.22, 1, 0), Z)
        S.box("head", socket, p(s * 0.108, 0.18, 0.255), (0.16 * k, 0.13 * k, 0.05 * k), bevel=0.012, axes=tilt)
        S.box("head", eye, p(s * 0.108, 0.18, 0.275), (0.09 * k, 0.08 * k, 0.04 * k), bevel=0.01, axes=tilt)
        S.box("head", tones[0], p(s * 0.175, 0.085, 0.25), (0.15 * k, 0.065 * k, 0.12 * k), bevel=0.015,
              axes=((1, s * 0.3, -s * 0.5), (-s * 0.3, 1, 0), (s * 0.5, 0, 1)))                              # cheekbone
    S.box("head", socket, p(0, 0.075, 0.262), (0.075 * k, 0.1 * k, 0.04 * k), bevel=0.012, taper=0.6)       # nose hole
    S.box("head", tones[0], p(0, -0.005, 0.25), (0.25 * k, 0.05 * k, 0.07 * k), bevel=0.012)                # upper teeth
    jaw = [p(s * x, y, z) for s in (-1, 1) for x, y, z in ((0.2, 0.06, -0.03), (0.19, -0.07, 0.0), (0.115, -0.13, 0.26),
                                                            (0.13, -0.035, 0.29), (0.18, -0.02, 0.08))]
    S.hull("head", tones[2], [*jaw, p(0, -0.15, 0.29), p(0, -0.04, 0.31)])


def neck(tones, a=(0, 1.98, 0), b=(0, 2.22, 0), r=0.1):
    S.lathe("head", tones[1], a, b, [(r, 0.0), (r * 1.25, 0.2), (r * 0.9, 0.5), (r * 1.25, 0.78), (r, 1.0)], sides=6)


def cap(tones, band, y=2.48):
    """The field cap on the skull from height y: the bright band round the head, a crown that flares and rises to the
    front under a lighter top, and a peak that droops over the brow."""
    S.loft("head", band, [((0, y, 0), 0.315, 0.315), ((0, y + 0.03, 0), 0.325, 0.325), ((0, y + 0.1, 0), 0.315, 0.32),
                          ((0, y + 0.125, 0), 0.29, 0.3)], sides=8, axis=Y)
    crown = S.ring_points([((0, y + 0.11, 0), 0.29, 0.3)], sides=8, axis=Y)
    crown += [q + Y * (0.035 * q.z / 0.4) for q in S.ring_points([((0, y + 0.26, 0.04), 0.39, 0.4)], sides=8, axis=Y)]
    crown += [q + Y * (0.035 * q.z / 0.4) for q in S.ring_points([((0, y + 0.32, 0.03), 0.26, 0.26)], sides=8, axis=Y)]
    S.tritone(S.hull("head", tones[1], crown), tones, under=-0.75)
    peak = []
    for s in (-1, 1):
        peak += [(s * 0.26, y + 0.1, 0.2), (s * 0.26, y + 0.04, 0.2), (s * 0.24, y + 0.05, 0.42), (s * 0.24, y + 0.01, 0.42),
                 (s * 0.17, y + 0.015, 0.55), (s * 0.17, y - 0.02, 0.55)]
    S.hull("head", tones[2], [*peak, (0, y + 0.01, 0.59), (0, y - 0.025, 0.59)])


def ribcage(tones, hollow, cage=CAGE, rows=CAGE_ROWS, ribs=RIBS, sh=(SH_X, SH_Y, 0.0)):
    """ONE ribcage on the spine bone: the shadow core, broad rib bands round it, a breastbone, the spine standing out
    of the back and running down to the pelvis, and the shoulder yoke over both arm pivots."""
    S.loft("spine", hollow, [cage(r[0]) for r in rows], sides=12, **cage.frame)
    for t0, t1 in ribs:
        S.tritone(S.belt("spine", tones[1], cage, t0, t1, lift=0.055, sides=12), tones)
    lo, hi = ribs[0][0], ribs[-1][1]
    front, n = S.on(cage, 0, (lo + hi) / 2)
    S.box("spine", tones[2], front + n * 0.045, (0.15, hi - lo + 0.02, 0.09), bevel=0.025, taper=0.7)        # breastbone
    back, n = S.on(cage, 0, (lo + hi) / 2, face=-1)
    S.box("spine", tones[0], back + n * 0.025, (0.15, hi - lo + 0.1, 0.09), bevel=0.03, axes=(X, Y, n), taper=0.6)     # spine, under the strap
    S.lathe("spine", tones[1], (0, lo - 0.2, -0.03), (0, lo + 0.04, -0.03),
            [(0.1, 0.0), (0.13, 0.22), (0.095, 0.5), (0.13, 0.78), (0.1, 1.0)], sides=6)                     # lumbar spine
    x, y, z = sh
    S.mass("spine", tones, S.ball((0, y + 0.01, z - 0.01), (x + 0.1, 0.09, 0.21), n=18))                     # shoulder yoke


def bandolier(strap, cart, cage=CAGE, path=((0.2, 2.0), (-0.2, 1.66))):
    """The cartridge strap from the left shoulder to the right hip, front and back, four large pale rounds on it."""
    S.band("spine", strap, cage, list(path), 0.16, lift=0.085, sink=0.06)
    S.band("spine", strap, cage, list(path), 0.16, face=-1, lift=0.085, sink=0.06)
    a, b = Vector((*path[0], 0)), Vector((*path[1], 0))
    ends = [S.on(cage, b.x, b.y, face)[0] for face in (1, -1)]            # the strap turns round the flank
    S.box("spine", strap, (ends[0] + ends[1]) / 2 - X * 0.04, (0.12, 0.17, (ends[0] - ends[1]).length + 0.1), bevel=0.03)
    for t in (0.14, 0.38, 0.62, 0.86):
        q = a.lerp(b, t)
        point, n = S.on(cage, q.x, q.y)
        along = (S.on(cage, b.x, b.y)[0] - S.on(cage, a.x, a.y)[0]).normalized()
        S.box("spine", cart, point + n * 0.11, (0.15, 0.1, 0.09), bevel=0.02, axes=(along.cross(n), along, n))


def pelvis(tones, hip=HIP, x=LEG_X):
    """The pelvis: two iliac wings flaring over the hip pivots, narrowing to the waist; the darker seat bones below."""
    wings = []
    for s in (-1, 1):
        wings += [(s * (x + 0.11), hip + 0.2, -0.02), (s * (x + 0.08), hip + 0.23, 0.11), (s * (x + 0.04), hip + 0.2, -0.15),
                  (s * 0.12, hip + 0.22, 0.0), (s * (x + 0.02), hip - 0.03, 0.02), (s * 0.13, hip - 0.06, 0.12)]
    S.mass("pelvis", tones, [*wings, (0, hip - 0.06, 0.15), (0, hip - 0.03, -0.12), (0, hip + 0.2, -0.18)])
    S.hull("pelvis", tones[2], [(s * a, hip + b, c) for s in (-1, 1)
                                for a, b, c in ((0.2, -0.02, 0.1), (0.12, -0.12, 0.12), (0.19, -0.03, -0.06), (0.1, -0.1, -0.04))])


def bone_leg(s, side, tones, boot, hip=(LEG_X, HIP, 0), knee=(LEG_X, KNEE, 0), ankle=(LEG_X, ANKLE, 0)):
    """Thigh bone and shin bone between knobbed hip, knee and ankle; a dark gaiter open at its top and a boot."""
    hip, knee, ankle = (Vector(S.mirror(q, s)) for q in (hip, knee, ankle))
    knob(f"thigh.{side}", tones, hip, 0.165)
    shaft(f"thigh.{side}", tones, hip, knee, 0.15, 0.14)
    knob(f"shin.{side}", tones, knee, 0.175)
    top = lerp(knee, ankle, 0.5)
    shaft(f"shin.{side}", tones, knee, lerp(knee, ankle, 0.62), 0.145, 0.12)
    S.tritone(S.loft(f"shin.{side}", boot[1], [(top + Y * 0.04, 0.15), (top, 0.185, 0.18), (lerp(top, ankle, 0.55), 0.155),
                                               (ankle - Y * 0.02, 0.165, 0.17)], sides=7), boot)
    x = ankle.x
    foot = []
    for o in (-1, 1):
        foot += [(x + o * 0.17, 0.03, -0.15), (x + o * 0.15, ankle.y + 0.07, -0.11), (x + o * 0.18, 0.03, 0.2),
                 (x + o * 0.15, ankle.y + 0.06, 0.1), (x + o * 0.13, 0.03, 0.44), (x + o * 0.1, 0.12, 0.44)]
    S.mass(f"foot.{side}", boot, foot)


def bone_arm(s, side, tones, elbow, hand, grip, sh=(SH_X, SH_Y, 0)):
    """Upper arm bone, a knobbed elbow, the forearm bone and a fist closed round the weapon's axis `grip`."""
    sh, elbow, hand = Vector(S.mirror(sh, s)), Vector(elbow), Vector(hand)
    knob(f"arm.{side}", tones, sh, 0.155)
    shaft(f"arm.{side}", tones, sh, elbow, 0.135, 0.12)
    knob(f"forearm.{side}", tones, elbow, 0.145)
    shaft(f"forearm.{side}", tones, elbow, hand, 0.125, 0.11)
    S.hull(f"forearm.{side}", tones[2], S.ball(hand + Vector((s * 0.02, -0.02, 0)), (0.15, 0.13, 0.16), n=14, axis=grip))


def rifle(bone, wood, steel, butt=BUTT, muzzle=MUZZLE):
    """The bolt-action rifle along butt -> muzzle on `bone`: the original's butt plate and muzzle piece at the ends
    (the grips are measured from them); between them a stock drawn in profile, a receiver with its bolt, a barrel."""
    b, m = Vector(butt), Vector(muzzle)
    axis = (m - b).normalized()
    up = (Y - axis * Y.dot(axis)).normalized()
    out = axis.cross(up).normalized()
    if out.x < 0:
        out = -out
    length = (m - b).length
    H.frustum(bone, wood[2], tuple(b), tuple(b + axis * 0.05), (0.13, 0.2), (0.13, 0.195), sides=4)          # butt plate
    stock = [(0.03, -0.19), (0.03, 0.15), (0.34, 0.14), (0.47, 0.06), (0.6, 0.11), (0.62 * length, 0.1),
             (0.66 * length, -0.02), (0.8 * length, -0.03), (0.82 * length, -0.09), (0.7 * length, -0.14), (0.84, -0.15), (0.64, -0.125), (0.56, -0.06), (0.42, -0.085), (0.12, -0.2)]
    S.tritone(S.profile(bone, wood[1], stock, 0.27, origin=b, u=axis, v=up, bevel=0.02), wood)
    S.box(bone, steel[1], b + axis * 0.83 + up * 0.15, (0.13, 0.1, 0.26), bevel=0.025, axes=(out, up, axis))              # bolt
    knob = b + axis * 0.72 + up * 0.2 + out * 0.2
    S.loft(bone, steel[1], [(b + axis * 0.74 + up * 0.16, 0.04), (knob, 0.035)], sides=4)                                 # bolt handle
    S.hull(bone, steel[0], S.ball(knob, 0.085, n=10))                                                                    # its knob
    S.lathe(bone, steel[1], b + axis * (0.62 * length - 0.04), b.lerp(m, 0.93),
            [(0.085, 0.0), (0.07, 0.12), (0.066, 0.93), (0.1, 0.95), (0.1, 1.0)], sides=6)                               # slim barrel, muzzle collar
    H.frustum(bone, steel[1], tuple(b.lerp(m, 0.93)), tuple(m), (0.0923, 0.0923), (0.09, 0.09), sides=6)     # muzzle


def make():
    skull(SKULL, "eye", "socket")
    neck(BONE)
    cap(CAP, "band")
    ribcage(BONE, "hollow")
    bandolier("strap", "cart")
    pelvis(BONE)
    gun = Vector(MUZZLE) - Vector(BUTT)
    for s, side in S.SIDES:
        bone_leg(s, side, BONE, BOOT)
        bone_arm(s, side, BONE, ELBOW[side], {"L": HAND_L, "R": HAND_R}[side], gun)
    rifle("forearm.L", WOOD, STEEL)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], {"L": HAND_L, "R": HAND_R}[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


_G = tuple(MUZZLE[i] - HAND_L[i] for i in range(3))
# flat=True + dropped=(0.15, -0.15, -0.98): deita o esqueleto plano e pousa o fuzil junto ao flanco/perna esquerda no
# chão com o braço esquerdo visivelmente ligado à coronha (antes _limp afastava o fuzil meio corpo para fora no ar)
H.build("n00D", "biped", PALETTE, make, joints(), hand=f"L:{_G[0]:.2f},{_G[2]:.2f},{_G[1]:.2f}",
        dropped=(0.15, -0.15, -0.98), flat=True)
