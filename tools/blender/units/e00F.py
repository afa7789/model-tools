"""Gigante da Montanha (e00F), geometry standard v2: boulder masses instead of stacked prisms.

    UNIT_SCRIPT=tools/v2/units/e00F.py OUT_ID=e00F-v2 tools/blender/hand_review.sh e00F biped

Role brute (idle_brute / walk_brute), bare stone fists. Every mass is the convex hull of designed, jittered rings or
boulders (hand_shapes), toned by facet (top / side / under). A joint mass sits on every pivot (shoulder inside the
pauldron, elbow rock, knee rock, wrist inside the fist). The shoulder boulders are sliced flat underneath and carry a
moss canopy that is the same boulder grown and cut on a tilted plane, so the moss line is irregular and the stone lip
shows toward the neck. Skeleton, joints, pose constants and the bare-fist grip word are the original's
(tools/blender/units/e00F.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {
    # the original's seven tones
    "stone": 0x968F82, "stone_dk": 0x5F564C, "stone_lt": 0xBDB6A4, "head": 0xD2CCB8, "moss": 0x5C9A2C, "moss_lt": 0xC2E23A,
    "brow": 0x3E3A36,
    # facet tones of the same masses
    "stone_md": 0x7C7468, "fore_dk": 0x4C443C, "head_md": 0xB2AB98, "head_dk": 0x8F8878, "moss_hi": 0x77B43A,
    "moss_dk": 0x44781F, "lime_md": 0xA2C830, "lime_dk": 0x80A224,
}
ROCK = ("stone_lt", "stone", "stone_md")            # trunk, upper arms, shins
PALE = ("head", "stone_lt", "stone")                # shoulder boulders, fists, elbow and knee rocks
DARK = ("stone_md", "stone_dk", "fore_dk")          # forearms, thighs, hump, hips
HEAD = ("head", "head_md", "head_dk")
MOSS = ("moss_hi", "moss", "moss_dk")
LIME = ("moss_lt", "lime_md", "lime_dk")

HIP, KNEE, ANKLE = 1.0, 0.55, 0.14
WAIST, NECK, TOP = 1.3, 2.1, 2.72
LEG_X = 0.3
SHOULDER, ELBOW, WRIST, FIST = (0.9, 2.0, 0.04), (1.22, 1.5, 0.3), (1.26, 1.04, 0.66), (1.26, 0.76, 0.84)

# the trunk: (height, half width, half depth front, half depth back) about the line x = 0, z = 0.04
CHEST = S.body([(1.24, 0.40, 0.29, 0.30), (1.66, 0.60, 0.44, 0.38), (2.0, 0.60, 0.46, 0.36), (2.26, 0.34, 0.3, 0.26)],
               origin=(0, 0, 0.04))


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def rock(bone, tones, points, jitter=0.05, seed=0, cuts=()):
    """A boulder: the hull of the points, sliced by the planes in cuts = [(point, normal)], toned by facet."""
    piece = S.hull(bone, tones[1], points, jitter=jitter, seed=seed)
    for point, normal in cuts:
        S.cut(piece, point, normal)
    return S.tritone(piece, tones)


def rings(sections, sides=8, grow=0.0, **frame):
    """The ring points of the sections, every half width grown by `grow` metres (a moss coat over the same rock)."""
    return S.ring_points([(s[0], *(r + grow for r in s[1:])) for s in sections], sides=sides, **frame)


def torso():
    chest = S.hull("spine", "stone", rings([CHEST(t) for t in (1.24, 1.66, 2.0, 2.26)], 9, **CHEST.frame), jitter=0.04, seed=11)
    # the sternum cleft of the concept: a wedge, wide under the collar and closing toward the belly, dark inside
    right, left = S.split(chest, (0.05, 2.0, 0.3), (1, 0.12, 0), gap=0.12, taper=(0, 0.15, 0))
    S.tritone(right, ROCK)
    S.tritone(left, ROCK)
    S.hull("spine", "fore_dk", rings([CHEST(t, -0.07) for t in (1.3, 1.66, 2.0, 2.2)], 9, **CHEST.frame))
    # hips of dark rock and a moss girdle over them, higher on the left
    rock("pelvis", DARK, rings([((0, 0.84, 0), 0.3, 0.25), ((0, 1.02, 0), 0.43, 0.32), ((0, 1.2, 0), 0.4, 0.3)], 8, axis=Y), seed=3)
    rock("pelvis", MOSS, rings([((0, 1.0, 0.01), 0.4, 0.3), ((0, 1.14, 0.02), 0.48, 0.37, 0.34), ((0, 1.36, 0.03), 0.45, 0.35, 0.33)],
                               9, axis=Y), jitter=0.06, seed=4, cuts=[((0, 1.3, 0), (-0.45, 1, 0.1))])
    # moss climbing the belly to the left pectoral: the chest's own rock grown, cut to its lower left front
    rock("spine", MOSS, rings([CHEST(t) for t in (1.24, 1.66, 2.0, 2.26)], 9, grow=0.05, **CHEST.frame), jitter=0.04, seed=11,
         cuts=[((0.1, 1.5, 0.3), (-0.45, 1, 0.1)), ((0, 1.5, 0.04), (-0.25, 0, -1)), ((-0.06, 1.4, 0.3), (-1, 0.3, 0))])
    # the hump: one dark boulder behind the shoulders, sliced where it meets the back
    rock("spine", DARK, S.ball((0.03, 1.9, -0.3), (0.44, 0.4, 0.3), n=16), jitter=0.09, seed=8)
    # collar of lime moss the head sits in
    rock("spine", LIME, rings([((0, 2.04, 0.03), 0.5, 0.42, 0.4), ((0, 2.2, 0.05), 0.46, 0.4, 0.36), ((0, 2.33, 0.07), 0.3, 0.28, 0.25)],
                               9, axis=Y), jitter=0.07, seed=6)


def head():
    """A carved block, ahead of the shoulders (hunched): flat crown, heavy brow, wide cheeks, a jaw that juts."""
    skull = []
    for s in (-1, 1):
        skull += [(s * 0.17, 2.08, 0.02), (s * 0.19, 2.08, 0.4), (s * 0.27, 2.34, -0.03), (s * 0.28, 2.3, 0.42),
                  (s * 0.26, 2.52, -0.02), (s * 0.27, 2.56, 0.47), (s * 0.19, 2.68, 0.02), (s * 0.2, 2.68, 0.4),
                  (s * 0.14, 2.46, 0.5), (s * 0.15, 2.14, 0.47)]
    rock("head", HEAD, skull, jitter=0.0)
    for s in (-1, 1):                                                                                         # sockets, in the brow's shadow
        S.box("head", "brow", (s * 0.135, 2.45, 0.47), (0.17, 0.11, 0.08), bevel=0.025)
    rock("head", ("head", "head_md", "head_dk"), [(s * x, y, z) for s in (-1, 1) for x, y, z in
                                                  ((0.04, 2.52, 0.48), (0.09, 2.32, 0.48), (0.07, 2.34, 0.58), (0.035, 2.5, 0.54))],
         jitter=0.0)                                                                                          # nose
    rock("head", ("head", "head", "head_md"), [(s * 0.29, y, z) for s in (-1, 1) for y, z in
                                               ((2.5, 0.4), (2.62, 0.42), (2.53, 0.56), (2.6, 0.54))], jitter=0.0)   # brow ridge
    S.box("head", "brow", (0, 2.25, 0.46), (0.26, 0.055, 0.06), bevel=0.015)                                  # mouth
    rock("head", ("head_md", "head_md", "head_dk"), [(s * x, y, z) for s in (-1, 1) for x, y, z in
                                                     ((0.2, 2.08, 0.34), (0.24, 2.22, 0.36), (0.17, 2.1, 0.52), (0.19, 2.22, 0.53))],
         jitter=0.0)                                                                                          # jaw
    rock("head", LIME, S.ball((0.01, 2.72, 0.2), (0.3, 0.14, 0.3), n=16), jitter=0.08, seed=2,
         cuts=[((0, 2.64, 0.2), (0, -1, 0))])                                                                 # moss slab on the crown


def shoulder_pad(s):
    """The shoulder boulder (on the trunk: the role's arms rest in front): sliced flat underneath, its moss canopy the
    same boulder grown, cut on a plane that drops outward and back, so the stone lip shows toward the neck."""
    c = Vector((s * 0.76, 2.2, -0.02))
    seed = 21 if s > 0 else 34
    radii = (0.47, 0.38, 0.46) if s > 0 else (0.44, 0.36, 0.48)
    rock("spine", PALE, S.ball(c, radii, n=20), jitter=0.09, seed=seed, cuts=[(c + Vector((0, -0.24, 0)), (s * 0.12, -1, 0))])
    lip = (-s * 0.55, -1, 0.3) if s > 0 else (-s * 0.42, -1, 0.42)
    rock("spine", MOSS, S.ball(c, tuple(r * 1.1 for r in radii), n=20), jitter=0.09, seed=seed,
         cuts=[(c + Vector((-s * 0.06, 0.1, 0)), lip)])


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, fi = (Vector(mirror(p, s)) for p in (SHOULDER, ELBOW, WRIST, FIST))
    seed = 40 if s > 0 else 57
    S.joint(up, "stone", sh, 0.28, 0.28, grow=1.1)                                                            # under the pauldron
    rock(up, ROCK, rings([(sh, 0.28, 0.28), (sh.lerp(el, 0.5), 0.32, 0.3), (el, 0.24, 0.24)], 7), seed=seed)
    # the elbow rock, on the pivot, with a point to the back and outside
    rock(fore, PALE, [*S.ball(el, 0.28, n=14), el + Vector((s * 0.2, 0.2, -0.3))], jitter=0.07, seed=seed + 1)
    # the forearm: a dark club that swells to the wrist
    club = [(el, 0.24, 0.24), (el.lerp(wr, 0.55), 0.32, 0.31), (el.lerp(wr, 1.05), 0.33, 0.31)]
    rock(fore, DARK, rings(club, 7), seed=seed + 2)
    if s > 0:       # moss on the outside of the left forearm only: the club's own rock grown, cut to its outer top
        rock(fore, MOSS, rings(club, 7, grow=0.05), seed=seed + 2,
             cuts=[(el.lerp(wr, 0.5) + Vector((0.0, 0, 0)), (-1, -0.3, 0.1)), (el.lerp(wr, 0.35), (0, 1, 0.9)),
                   (el.lerp(wr, 0.8), (0, -1, 0.1))])
    fist(fore, s, wr, fi, seed + 3)


def fist(bone, s, wr, fi, seed):
    """Larger than the head: narrow at the wrist, a sloping back of the hand, three knuckle stones, a thumb wedge."""
    d = (fi - wr).normalized()
    f = Vector((0, d.z, -d.y))             # across the knuckles: front and up
    c = wr + d * 0.42

    def at(xo, fo, do):
        return c + X * (xo * s) + f * fo + d * do

    body = []
    for o in (-1, 1):
        k = 1.0 if o < 0 else 0.84           # the little-finger side is shorter
        body += [at(o * 0.25, 0.18, -0.34), at(o * 0.2, 0.25, -0.3), at(o * 0.25, -0.2, -0.32), at(o * 0.18, -0.25, -0.26),
                 at(o * 0.4, 0.16, -0.02), at(o * 0.32, 0.31, 0.02), at(o * 0.39, -0.16, -0.04), at(o * 0.29, -0.3, -0.02),
                 at(o * 0.36, 0.24, 0.2 * k), at(o * 0.38, 0.0, 0.27 * k), at(o * 0.29, -0.1, 0.3 * k), at(o * 0.26, -0.27, 0.13 * k)]
    rock(bone, PALE, body, jitter=0.0)
    for xo, w, do in ((-0.25, 0.25, 0.2), (0.02, 0.26, 0.25), (0.27, 0.22, 0.15)):                           # knuckle blocks
        S.box(bone, "stone", at(xo, 0.16, do), (w, 0.3, 0.22), bevel=0.06, axes=(X, f, d), taper=0.8)
    S.limb(bone, "stone", at(-0.38, 0.0, -0.14), at(-0.33, 0.14, 0.24), 0.14, 0.08, sides=5)                  # thumb


def leg(s, side):
    x = s * LEG_X
    seed = 70 + s
    thigh = [((x, HIP + 0.08, 0), 0.28, 0.28), ((x + s * 0.02, 0.8, 0.01), 0.31, 0.32), ((x, KNEE - 0.06, 0), 0.23, 0.24)]
    rock(f"thigh.{side}", DARK, rings(thigh, 7, axis=Y), seed=seed)
    if s < 0:       # moss on the right thigh only: the thigh's own rock grown, cut to its outer front
        rock(f"thigh.{side}", MOSS, rings(thigh, 7, grow=0.05, axis=Y), seed=seed,
             cuts=[((x, 0.8, 0.0), (1, 0.2, -0.7)), ((x - 0.2, 1.0, 0.2), (0.6, 1, 0)), ((x, 0.66, 0.2), (0, -1, -0.8))])
    # the shin flares into the foot like a trunk into its roots
    rock(f"shin.{side}", ROCK, rings([((x, KNEE + 0.06, 0), 0.23, 0.23), ((x, 0.36, -0.01), 0.24, 0.25),
                                      ((x, ANKLE - 0.02, 0), 0.31, 0.3)], 7, axis=Y), seed=seed + 1)
    rock(f"shin.{side}", PALE, S.ball((x, KNEE + 0.02, 0.07), (0.25, 0.24, 0.25), n=14),
         jitter=0.03, seed=seed + 2, cuts=[((x, KNEE, 0.27), (0, -0.25, 1))])                                                                          # knee rock, on the pivot
    foot = []
    for o in (-1, 1):
        foot += [(x + o * 0.3, 0.0, -0.24), (x + o * 0.24, 0.24, -0.2), (x + o * 0.36, 0.0, 0.1), (x + o * 0.27, 0.26, 0.12),
                 (x + o * 0.33, 0.0, 0.32), (x + o * 0.22, 0.17, 0.34)]
    rock(f"foot.{side}", ("stone", "stone_md", "stone_dk"), foot, jitter=0.0)
    for dx, dz, r in ((s * 0.3, 0.52, 0.15), (s * 0.02, 0.68, 0.17), (-s * 0.24, 0.56, 0.14)):                # three root toes
        S.loft(f"foot.{side}", "stone_dk", [((x + dx * 0.4, 0.1, 0.16), r, 0.1), ((x + dx * 0.85, 0.07, dz * 0.75), r * 0.85, 0.075),
                                            ((x + dx, 0.04, dz), r * 0.5, 0.04)], sides=5, side=X, front=Y)


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
        shoulder_pad(s)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


if __name__ == "__main__":
    H.build("e00F", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus
