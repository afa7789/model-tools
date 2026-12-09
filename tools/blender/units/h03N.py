"""Elemental da Terra Maior (h03N), geometry standard v2: ochre sandstone boulders instead of stacked prisms.

    UNIT_SCRIPT=tools/v2/units/h03N.py OUT_ID=h03N-v2 tools/blender/hand_review.sh h03N biped

Role brute (idle_brute / walk_brute), bare fists. The upgrade of h034 (Elemental da Terra): the same ochre sandstone and
orange glow, the heavier form. What is its own and stays: the crest of three pale slabs in a row along the head (the
middle one tallest, swept back) on an ember bed, the molten cleft down the chest plugged by a rust drill, the copper
hoops on the wrists and the log strapped across the back. Every stone mass is the convex hull of designed, jittered
points, sliced where it meets another and toned by facet (top / side / under); a joint rock sits on every pivot.
Skeleton, joints, pose constants and the bare-fist grip word are the original's (tools/blender/units/h03N.py).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {
    # the original's eleven tones
    "sand": 0xC8963E, "sand_lt": 0xDDB45A, "sand_dk": 0x96702F, "deep": 0x5E4526, "crest": 0xE6D096, "crest_dk": 0xC2A66A,
    "rust": 0x8A4A30, "beam": 0x7A3A26, "beam_lt": 0xA2583A, "ring": 0xF0A66A, "lava": 0xFF7A1E,
    # facet tones of the same masses
    "sand_md": 0xB08336, "sand_sh": 0x7C5B28, "deep_lt": 0x775A32, "deep_dk": 0x4A361F, "crest_sh": 0xA38A54,
    "beam_dk": 0x5F2D1F, "ring_dk": 0xC98350, "lava_dk": 0xE2600F,
}
ROCK = ("sand_lt", "sand", "sand_md")           # chest, head
MID = ("sand", "sand_md", "sand_dk")            # elbow rocks
LEGS = ("sand_dk", "sand_dk", "sand_sh")        # thighs and shins: the dark base under the pale top
KNEE_ROCK = ("sand_md", "sand_dk", "sand_sh")
PALE = ("sand_lt", "sand", "sand_dk")           # shoulder boulders
DARK = ("sand_md", "sand_dk", "sand_sh")        # arms, legs and belly
DEEP = ("deep_lt", "deep", "deep_dk")           # fists, feet, hips
SLAB = ("crest", "crest", "crest_dk")           # the middle crest slab
SLAB_DK = ("crest_dk", "crest_dk", "crest_sh")  # the other two and the side fins
WOOD = ("beam_lt", "beam", "beam_dk")

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.54, 0.2, 0.3
WAIST, NECK = 1.3, 2.05
# pose do papel: cotovelo à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco 16 graus)
SHOULDER, ELBOW, WRIST, FIST = (0.92, 2.1, 0.0), (1.08, 1.5, 0.3), (1.02, 1.0, 0.74), (1.02, 0.66, 0.92)
ZC = -0.05
BEAM_A, BEAM_B = (0.72, 1.0, -0.6), (-0.66, 2.3, -0.56)     # tora: mais curta (as pontas compridas viravam uma barra reta no perfil)

# the trunk, a wedge wide at the shoulders: (height, half width, half depth front, half depth back) about z = ZC
CHEST = S.body([(1.0, 0.44, 0.34, 0.32), (1.32, 0.66, 0.46, 0.42), (1.8, 0.84, 0.55, 0.47), (2.2, 0.86, 0.5, 0.46),
                (2.46, 0.5, 0.34, 0.34)], origin=(0, 0, ZC))
LEVELS = (1.0, 1.32, 1.8, 2.2, 2.46)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def rock(bone, tones, points, jitter=0.03, seed=0, cuts=()):
    """A boulder: the hull of the points, sliced by the planes in cuts = [(point, normal)], toned by facet."""
    piece = S.hull(bone, tones[1], points, jitter=jitter, seed=seed)
    for point, normal in cuts:
        S.cut(piece, point, normal)
    return S.tritone(piece, tones)


def torso():
    chest = S.hull("spine", "sand", S.ring_points([CHEST(t) for t in LEVELS], 9, **CHEST.frame), jitter=0.04, seed=11)
    # the molten cleft: a wedge, wide under the collar and closed above the belly, the glow a core inside
    halves = S.split(chest, (0.02, 2.1, 0.3), (1, 0.08, 0), gap=0.34, taper=(0, 0.22, 0))
    # each half breaks into a pale chest over a darker belly, on a plane of its own
    for half, level, tilt in zip(halves, (1.74, 1.64), (0.22, -0.3)):
        upper, belly = S.split(half, (0, level, 0), (tilt, -1, 0.12))
        S.tritone(upper, ROCK)
        S.tritone(belly, DARK)
    S.hull("spine", "lava", S.ring_points([CHEST(t, -0.08) for t in (1.1, 1.32, 1.8, 2.2, 2.4)], 9, **CHEST.frame))
    # the drill that plugs the foot of the cleft: a stepped rust cone
    S.lathe("spine", ("beam_lt", "rust", "beam"), (0, 1.42, 0.34), (0, 1.38, 0.82),
            [(0.23, 0.0), (0.23, 0.2), (0.17, 0.26), (0.18, 0.5), (0.11, 0.56), (0.12, 0.76), (0.0, 1.0)], sides=7)
    rock("pelvis", DEEP, S.ring_points([((0, 0.76, 0), 0.38, 0.3), ((0, 1.0, 0), 0.48, 0.36), ((0, 1.16, 0), 0.46, 0.34)], 8, axis=Y),
         seed=3)
    beam()


def beam():
    """The log strapped across the back: hewn, a little thicker at the low end, pale end grain, two rust hoops."""
    a, b = Vector(BEAM_A), Vector(BEAM_B)
    S.lathe("spine", WOOD, a, b, [(0.0, -0.03), (0.15, -0.03), (0.2, 0.02), (0.18, 0.5), (0.17, 0.98), (0.13, 1.03), (0.0, 1.03)], sides=6)
    for t in (0.3, 0.68):
        S.lathe("spine", "rust", a.lerp(b, t - 0.045), a.lerp(b, t + 0.045), [(0.2, 0.0), (0.235, 0.25), (0.235, 0.75), (0.2, 1.0)], sides=6)


def slab(z, top, w, d, tones, seed):
    """One standing slab of the crest: a thick tooth that leans back and ends in a broken, slanted edge."""
    base, tip = Vector((0, 2.34, z)), Vector((0, top, z - 0.3))
    mid = base.lerp(tip, 0.5)
    points = [base + Vector((sx * w, 0, sz * d)) for sx in (-1, 1) for sz in (-1, 1)]
    points += [mid + Vector((sx * w * 0.95, 0, sz * d * 0.9)) for sx in (-1, 1) for sz in (-1, 1)]
    points += [tip + Vector((sx * w * 0.55, 0, d * 0.35)) for sx in (-1, 1)]
    points += [tip + Vector((sx * w * 0.45, -0.16, -d * 0.5)) for sx in (-1, 1)]
    rock("head", tones, points, jitter=0.03, seed=seed)


def head():
    """A carved block ahead of the shoulders on a thick neck: heavy brow over one glowing slit, a jaw that juts."""
    rock("head", ROCK, S.ring_points([((0, 1.95, 0.0), 0.42, 0.36), ((0, 2.2, 0.06), 0.37, 0.33), ((0, 2.42, 0.1), 0.3, 0.28)], 7),
         seed=5)                                                                                              # neck
    skull = []
    for s in (-1, 1):
        skull += [(s * 0.16, 2.1, 0.1), (s * 0.18, 2.1, 0.5), (s * 0.31, 2.28, 0.04), (s * 0.25, 2.26, 0.54),
                  (s * 0.28, 2.5, 0.0), (s * 0.2, 2.48, 0.56), (s * 0.15, 2.68, 0.02), (s * 0.13, 2.6, 0.4),
                  (s * 0.12, 2.13, 0.58)]
    rock("head", ROCK, skull, jitter=0.0)
    S.box("head", "lava", (0, 2.38, 0.55), (0.46, 0.12, 0.1), bevel=0.02)                                     # the eye slit
    rock("head", ROCK, [(s * x, y, z) for s in (-1, 1) for x, y, z in
                        ((0.3, 2.44, 0.38), (0.19, 2.64, 0.32), (0.22, 2.45, 0.68), (0.09, 2.57, 0.6))],
         jitter=0.0)                                                                                          # brow
    rock("head", ("sand", "sand_md", "sand_dk"), [(s * x, y, z) for s in (-1, 1) for x, y, z in
                                                  ((0.22, 2.08, 0.36), (0.28, 2.31, 0.4), (0.17, 2.1, 0.64), (0.24, 2.31, 0.65))],
         jitter=0.0)                                                                                          # jaw
    # the crest: an ember bed along the crown and nape, three slabs standing in it, a fin each side
    rock("head", ("lava", "lava", "lava_dk"), [(sx * w, y, z) for sx in (-1, 1) for w, y, z in
                                               ((0.34, 2.42, 0.14), (0.28, 2.66, 0.08), (0.38, 2.42, -0.66), (0.3, 2.64, -0.58))],
         jitter=0.0)
    slab(0.06, 3.0, 0.2, 0.18, SLAB_DK, 1)
    slab(-0.22, 3.36, 0.22, 0.19, SLAB, 2)
    slab(-0.52, 3.0, 0.2, 0.18, SLAB_DK, 3)
    for s in (-1, 1):
        rock("head", SLAB_DK, [(s * 0.2, 2.36, 0.06), (s * 0.22, 2.36, -0.34), (s * 0.4, 2.38, 0.0), (s * 0.42, 2.38, -0.3),
                               (s * 0.5, 2.74, -0.22), (s * 0.56, 2.7, -0.36), (s * 0.3, 2.6, -0.1), (s * 0.3, 2.6, -0.34)], jitter=0.0)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, fi = (Vector(mirror(p, s)) for p in (SHOULDER, ELBOW, WRIST, FIST))
    seed = 40 if s > 0 else 57
    # the shoulder boulder, on the pivot: huge, sliced flat underneath, a peak toward the neck
    c = Vector((s * 0.96, 2.08, ZC))
    radii = (0.47, 0.43, 0.47) if s > 0 else (0.45, 0.45, 0.45)
    rock(up, PALE, [*S.ball(c, radii, n=20), (s * 0.72, 2.58, ZC - 0.04)], jitter=0.09, seed=seed,
         cuts=[(c + Vector((0, -0.3, 0)), (s * 0.15, -1, 0.1))])
    rock(up, DARK, S.ring_points([(sh, 0.3, 0.32), (sh.lerp(el, 0.5), 0.32, 0.33), (el, 0.25, 0.27)], 7), seed=seed + 1)
    # the elbow rock, on the pivot, with a point to the back and outside
    rock(fore, MID, [*S.ball(el, 0.3, n=14), el + Vector((s * 0.2, 0.2, -0.32))], jitter=0.07, seed=seed + 2)
    # the forearm: a club that swells to the wrist
    rock(fore, DARK, S.ring_points([(el, 0.25, 0.27), (el.lerp(wr, 0.55), 0.32, 0.33), (el.lerp(wr, 1.05), 0.33, 0.33)], 7), seed=seed + 3)
    d = (fi - wr).normalized()
    S.lathe(fore, ("ring", "ring", "ring_dk"), wr - d * 0.1, wr + d * 0.1,
            [(0.34, 0.0), (0.42, 0.22), (0.43, 0.5), (0.42, 0.78), (0.34, 1.0)], sides=8)                     # copper hoop
    fist(fore, s, wr, d)


def fist(bone, s, wr, d):
    """Larger than the head: narrow at the wrist, a sloping back of the hand, three knuckle stones, a thumb wedge."""
    f = Vector((0, d.z, -d.y))             # across the knuckles: front and up
    c = wr + d * 0.38

    def at(xo, fo, do):
        return c + X * (xo * s) + f * fo + d * do

    body = []
    for o in (-1, 1):
        k = 1.0 if o < 0 else 0.84           # the little-finger side is shorter
        body += [at(o * 0.23, 0.17, -0.3), at(o * 0.18, 0.23, -0.27), at(o * 0.23, -0.18, -0.29), at(o * 0.17, -0.23, -0.24),
                 at(o * 0.37, 0.15, -0.02), at(o * 0.3, 0.29, 0.02), at(o * 0.36, -0.15, -0.04), at(o * 0.27, -0.28, -0.02),
                 at(o * 0.33, 0.22, 0.18 * k), at(o * 0.35, 0.0, 0.25 * k), at(o * 0.27, -0.09, 0.28 * k), at(o * 0.24, -0.25, 0.12 * k)]
    rock(bone, DEEP, body, jitter=0.0)
    for xo, w, do in ((-0.23, 0.24, 0.18), (0.02, 0.25, 0.23), (0.25, 0.21, 0.14)):                           # knuckle blocks
        S.box(bone, "deep", at(xo, 0.15, do), (w, 0.28, 0.2), bevel=0.06, axes=(X, f, d), taper=0.8)
    S.limb(bone, "deep", at(-0.35, 0.0, -0.13), at(-0.31, 0.13, 0.22), 0.13, 0.08, sides=5)                   # thumb


def leg(s, side):
    x = s * LEG_X
    seed = 70 + s
    rock(f"thigh.{side}", LEGS, S.ring_points([((x, HIP + 0.08, 0), 0.3, 0.3), ((x + s * 0.02, 0.8, 0.01), 0.32, 0.33),
                                               ((x, KNEE - 0.06, 0), 0.24, 0.26)], 7, axis=Y), seed=seed)
    rock(f"shin.{side}", LEGS, S.ring_points([((x, KNEE + 0.06, 0), 0.25, 0.26), ((x, 0.38, -0.01), 0.26, 0.27),
                                              ((x, ANKLE - 0.04, 0), 0.31, 0.31)], 7, axis=Y), seed=seed + 1)
    rock(f"shin.{side}", KNEE_ROCK, S.ball((x, KNEE + 0.02, 0.06), (0.26, 0.22, 0.26), n=14), jitter=0.03, seed=seed + 2,
         cuts=[((x, KNEE, 0.29), (0, -0.25, 1))])                                                             # knee rock, on the pivot
    foot = []
    for o in (-1, 1):
        foot += [(x + o * 0.27, 0.0, -0.2), (x + o * 0.22, 0.24, -0.16), (x + o * 0.31, 0.0, 0.12), (x + o * 0.25, 0.27, 0.14),
                 (x + o * 0.27, 0.0, 0.5), (x + o * 0.19, 0.13, 0.53), (x + o * 0.22, 0.23, 0.36)]
    rock(f"foot.{side}", DEEP, foot, jitter=0.0)


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0.1), (0, 2.5, 0.1))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


if __name__ == "__main__":
    H.build("h03N", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus
