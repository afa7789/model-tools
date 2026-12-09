"""Elemental da Terra (h034), geometry standard v2: quarried sandstone blocks instead of stacked prisms.

    UNIT_SCRIPT=tools/v2/units/h034.py OUT_ID=h034-v2 tools/blender/hand_review.sh h034 biped

Role brute (idle_brute / walk_brute), bare fists. Ochre sandstone golem: wedge trunk wide at the shoulders, short
legs, a tall boulder head ahead of the chest with one orange eye slit, dark fists under a pale knuckle slab, and the
crest of five standing sandstone shards with three orange crystals over the shoulders and back. Every mass is the hull
of designed points, sliced by planes into flat quarry faces (mesa tops, not round boulders) and toned by facet. A mass
sits on every pivot. Skeleton, joints, pose constants and the bare-fist grip word are the original's
(tools/blender/units/h034.py), unchanged. Pair: h03N, its upgrade (same ochre, log on the back).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {
    # the original's eight tones
    "sand": 0xC8963E, "sand_lt": 0xDDB45A, "sand_dk": 0x8A5F22, "deep": 0x5E4526, "slab": 0xEAD9A4, "slab_dk": 0xC2AD78,
    "gem": 0xFF7A1A, "slit": 0x4A3320,
    # facet tones of the same masses
    "sand_hi": 0xEBCB7A, "sand_md": 0xAA7A30, "sand_sh": 0x714C1D, "deep_lt": 0x79592F, "gem_lt": 0xFFA23E, "gem_dk": 0xDC5C10,
}
PALE = ("sand_hi", "sand_lt", "sand")               # shoulder blocks, head, light shards
BODY = ("sand", "sand_md", "sand_dk")               # trunk, knee rocks, mid shards
DARK = ("sand_md", "sand_dk", "sand_sh")            # arms and elbow rocks, thighs, shins, hips, neck, jaw
DEEP = ("deep_lt", "deep", "slit")                  # fists and feet
SLAB = ("slab_dk", "slab_dk", "sand_md")               # knuckle slab
GEM = ("gem_lt", "gem", "gem_dk")

HIP, KNEE, ANKLE, LEG_X = 1.0, 0.56, 0.17, 0.33
WAIST, NECK = 1.2, 2.0
# pose do papel: cotovelo à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco 16 graus)
SHOULDER, ELBOW, WRIST, FIST = (0.84, 1.98, 0.0), (1.0, 1.46, 0.3), (0.96, 0.98, 0.78), (0.96, 0.64, 1.0)
ZC = -0.08      # o tronco é jogado para trás: a cabeça sai à frente do peito

# the trunk: (height, half width, half depth) about the line x = 0, z = ZC: a wedge, wide at the shoulders
CHEST = S.body([(WAIST - 0.12, 0.33, 0.27), (1.55, 0.62, 0.39), (1.98, 0.84, 0.45), (2.3, 0.56, 0.37)], origin=(0, 0, ZC))


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def rock(bone, tones, points, jitter=0.05, seed=0, cuts=()):
    """A quarried block: the hull of the points, sliced by the planes in cuts = [(point, normal)], toned by facet."""
    piece = S.hull(bone, tones[1], points, jitter=jitter, seed=seed)
    for point, normal in cuts:
        S.cut(piece, point, normal)
    return S.tritone(piece, tones)


def head():
    """A tall boulder ahead of the chest: narrow chin, wide cheeks, a brow that overhangs the eye slit, a wedge crown."""
    skull = []
    for s in (-1, 1):
        skull += [(s * 0.2, 1.9, 0.3), (s * 0.19, 1.92, 0.7), (s * 0.31, 2.14, 0.24), (s * 0.3, 2.14, 0.8),
                  (s * 0.35, 2.34, 0.22), (s * 0.33, 2.28, 0.83), (s * 0.34, 2.54, 0.2), (s * 0.31, 2.5, 0.88),
                  (s * 0.25, 2.72, 0.24), (s * 0.22, 2.7, 0.74), (s * 0.1, 2.84, 0.34), (s * 0.09, 2.8, 0.6)]
    rock("head", PALE, skull, jitter=0.03, seed=5)
    S.box("head", "gem", (0, 2.38, 0.83), (0.5, 0.16, 0.12), bevel=0.03)                              # the eye slit
    # the jaw: a darker block that juts under the slit
    rock("head", DARK, [(s * x, y, z) for s in (-1, 1) for x, y, z in
                        ((0.23, 1.84, 0.4), (0.27, 2.12, 0.4), (0.2, 1.86, 0.84), (0.25, 2.14, 0.92), (0.12, 1.8, 0.66))],
         jitter=0.0)
    # the neck, on the head's pivot, sunk in the chest
    rock("head", DARK, S.ball((0, 2.0, 0.2), (0.32, 0.3, 0.28), n=14), jitter=0.05, seed=6)


def shard(tones, base, top, w, d, seed):
    """A standing sandstone flake: a five-sided slab that thins to a broken, slanted tip."""
    b, t = Vector(base), Vector(top)
    run = (t - b).normalized()
    pts = S.ring_points([(b - run * 0.2, w, d), (b.lerp(t, 0.45), w * 0.9, d * 0.95), (t, w * 0.34, d * 0.45)], sides=5)
    rock("spine", tones, [*pts, t + run * 0.1 + X * (w * 0.2)], jitter=0.05, seed=seed)


def crystal(base, top, r, seed):
    """An orange crystal: four faces, widest a third of the way up, ending in a point."""
    b, t = Vector(base), Vector(top)
    run = (t - b).normalized()
    pts = S.ring_points([(b - run * 0.15, r * 0.8), (b.lerp(t, 0.35), r)], sides=4)
    rock("spine", GEM, [*pts, t], jitter=0.03, seed=seed)


# playtest alpha-19 (original): a crest of standing sandstone flakes over the shoulders and back, three orange crystals
# between them, leaning back.  (x, base y, z, top (dx, y, dz), half width, half thickness, tones)
CREST = ((-0.62, 2.12, -0.42, (-0.12, 2.5, -0.1), 0.22, 0.15, DARK), (-0.32, 2.2, -0.46, (-0.04, 2.72, -0.16), 0.24, 0.16, PALE),
         (0.0, 2.24, -0.5, (0.0, 2.8, -0.2), 0.26, 0.17, BODY), (0.32, 2.2, -0.46, (0.04, 2.7, -0.16), 0.24, 0.16, PALE),
         (0.62, 2.12, -0.42, (0.12, 2.48, -0.1), 0.22, 0.15, DARK))
SHARDS = ((-0.46, 2.22, -0.56, (-0.2, 2.98, -0.5)), (0.16, 2.3, -0.62, (0.06, 3.08, -0.56)), (0.5, 2.2, -0.52, (0.22, 2.9, -0.44)))


def crest():
    for i, (x, y, z, (dx, top, dz), w, d, tones) in enumerate(CREST):
        shard(tones, (x, y, z + ZC), (x + dx, top, z + ZC + dz), w, d, 30 + i)
    for i, (x, y, z, (dx, top, dz)) in enumerate(SHARDS):
        crystal((x, y, z + ZC), (x + dx, top, z + ZC + dz), 0.19, 50 + i)


def torso():
    pts = S.ring_points([CHEST(t) for t in (WAIST - 0.12, 1.55, 1.98, 2.3)], sides=8, **CHEST.frame)
    # the wedge trunk, its two pectoral faces sliced flat toward the vein
    rock("spine", BODY, pts, jitter=0.04, seed=11,
         cuts=[((0.3, 1.8, 0.33 + ZC), (0.3, -0.12, 1)), ((-0.3, 1.8, 0.35 + ZC), (-0.34, -0.1, 1))])
    # the vein of the chest: a crystal set in the sternum
    rock("spine", GEM, [(0, 1.26, 0.2), (0.17, 1.6, 0.24), (-0.17, 1.6, 0.24), (0, 1.82, 0.26), (0, 1.58, 0.37)], jitter=0.0)
    rock("pelvis", DARK, S.ring_points([((0, 0.74, 0), 0.33, 0.26), ((0, 0.98, 0), 0.43, 0.32), ((0, WAIST + 0.04, 0), 0.4, 0.3)],
                                       sides=8, axis=Y), jitter=0.04, seed=3)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, fi = (Vector(mirror(p, s)) for p in (SHOULDER, ELBOW, WRIST, FIST))
    seed = 40 if s > 0 else 57
    # the shoulder block, on the pivot: a mesa whose top slopes down and out, its outer face quarried flat;
    # the arm leaves it through one flat face, square to the arm
    c = Vector((s * 0.9, 1.98, 0.0))
    radii = (0.5, 0.46, 0.5) if s > 0 else (0.48, 0.48, 0.52)
    rock(up, PALE, S.ball(c, radii, n=16), jitter=0.06, seed=seed,
         cuts=[(c + Vector((0, 0.27, 0)), (s * 0.42, 1, 0.14 * s)), (c + Vector((s * 0.36, 0, 0)), (s, -0.3, 0.1)),
               (sh.lerp(el, 0.45), el - sh), (c + Vector((0, 0, 0.46)), (s * 0.2, 0.25, 1)),
               (c + Vector((0, 0, -0.38)), (s * 0.15, 0.2, -1))])
    rock(up, DARK, S.ring_points([(sh, 0.27, 0.29), (sh.lerp(el, 0.5), 0.3, 0.31), (el, 0.23, 0.25)], sides=7), seed=seed + 1)
    # the elbow rock, on the pivot, larger than both limbs there, in the arm's own tone (one dark arm)
    rock(up, DARK, S.ball(el, (0.31, 0.29, 0.32), n=12), jitter=0.03, seed=seed + 2)
    # the forearm: a club that swells to the wrist
    rock(fore, DARK, S.ring_points([(el, 0.23, 0.25), (el.lerp(wr, 0.6), 0.3, 0.31), (el.lerp(wr, 1.05), 0.31, 0.33)], sides=7),
         seed=seed + 3)
    fist(fore, s, wr, fi, seed + 4)


def fist(bone, s, wr, fi, seed):
    """Larger than the head and dark: a block narrow at the wrist with a flat knuckle face, a thumb corner on the
    inside, and the pale knuckle slab lying on top and front (reads in profile and from above)."""
    d = (fi - wr).normalized()
    f = Vector((0, d.z, -d.y))             # across the knuckles: front and up
    pts = S.ring_points([(wr - d * 0.04, 0.31, 0.33), (wr + d * 0.26, 0.41, 0.43), (fi + d * 0.1, 0.4, 0.43),
                         (fi + d * 0.25, 0.3, 0.33)], sides=6, side=X, front=f)
    thumb = [fi + X * (-s * 0.5) + f * 0.12 + d * 0.02, fi + X * (-s * 0.46) + f * 0.2 - d * 0.22]
    rock(bone, DEEP, [*pts, *thumb], jitter=0.03, seed=seed, cuts=[(fi + d * 0.2, d)])
    plate = fi + f * 0.39 - d * 0.02
    S.tritone(S.box(bone, "slab_dk", plate, (0.64, 0.46, 0.13), bevel=0.05, axes=(X, d, f), taper=0.8), SLAB)


def leg(s, side):
    x = s * LEG_X
    seed = 70 + s
    rock(f"thigh.{side}", DARK, S.ring_points([((x, HIP + 0.1, 0), 0.28, 0.27), ((x + s * 0.02, 0.8, 0.01), 0.29, 0.3),
                                               ((x, KNEE - 0.04, 0), 0.22, 0.23)], sides=7, axis=Y), seed=seed)
    # the shin flares into the foot
    rock(f"shin.{side}", DARK, S.ring_points([((x, KNEE + 0.04, 0), 0.22, 0.23), ((x, 0.34, 0), 0.24, 0.25),
                                              ((x, ANKLE - 0.05, 0), 0.29, 0.29)], sides=7, axis=Y), seed=seed + 1)
    # the knee rock, on the pivot, its front quarried flat
    knee = [(x + o * a, KNEE + b, e) for o in (-1, 1) for a, b, e in
            ((0.2, 0.26, 0.02), (0.28, 0.08, -0.12), (0.29, 0.06, 0.2), (0.2, 0.2, 0.3), (0.24, -0.18, 0.26), (0.26, -0.2, -0.08),
             (0.1, 0.02, 0.37))]
    rock(f"shin.{side}", BODY, knee, jitter=0.03, seed=seed + 2)
    foot = []
    for o in (-1, 1):
        foot += [(x + o * 0.3, 0.0, -0.22), (x + o * 0.25, 0.24, -0.16), (x + o * 0.34, 0.0, 0.18), (x + o * 0.27, 0.3, 0.1),
                 (x + o * 0.28, 0.0, 0.52), (x + o * 0.2, 0.16, 0.5)]
    rock(f"foot.{side}", DEEP, foot, jitter=0.0)


def make():
    head()
    torso()
    crest()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0.1), (0, 2.3, 0.1))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


if __name__ == "__main__":
    H.build("h034", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus
