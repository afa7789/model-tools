"""Blood Fiend (n00L), geometry standard v2: the flayed demon as a few designed masses.

    UNIT_SCRIPT=tools/v2/units/n00L.py OUT_ID=n00L-v2 tools/blender/hand_review.sh n00L biped

The original's 231 muscle spindles become single skins (trunk, thigh, forearm) with muscle plates lying on them,
split by facet normal into three wine tones (off the team red, lighter on top). The signature shapes stay and grow:
bone spike on the skull, horns, the fang jaw across the chest, long bone claws, the heart high on the back, fat
blood drops under chin and elbows. Skeleton, joints, pose constants and the bare-hand grip word are the original's
(tools/blender/units/n00L.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "wine_lt": 0xA43040, "wine": 0x7F1A2E, "wine_dk": 0x5E1325, "deep": 0x3A0E1A, "hoof": 0x2A1218, "hoof_lt": 0x4A2029,
    "tendon": 0xD9BFA0, "tendon_dk": 0xA98870, "bone": 0xEADFC4, "bone_dk": 0xBFAE8C, "eye": 0xFFD23C,
    "blood": 0x6C000E, "heart": 0xFF5A1E, "heart_dk": 0xC2301A,
}
MUSCLE = ("wine_lt", "wine", "wine_dk")
PLATE = ("wine_lt", "wine_lt", "wine")
SHADE = ("wine", "wine_dk", "deep")
DEEP = ("wine_dk", "deep", "deep")
BONE = ("bone", "bone", "bone_dk")
SINEW = ("tendon", "tendon_dk", "tendon_dk")
HOOF = ("hoof_lt", "hoof", "hoof")

HIP, KNEE_Y, ANKLE, WAIST, NECK, TOP = 1.1, 0.64, 0.17, 1.36, 2.0, 2.5
SHOULDER, ELBOW, WRIST, FIST = (0.66, 1.98, 0.05), (0.8, 1.46, 0.26), (0.8, 0.9, 0.74), (0.8, 0.6, 0.92)

# the trunk: dry waist, chest pushed forward, wide lats, closing to the neck
CHEST = S.body([(1.28, 0.27, 0.2, 0.19), (1.55, 0.37, 0.27, 0.23), (1.86, 0.53, 0.36, 0.29), (2.1, 0.6, 0.38, 0.31),
                (2.27, 0.46, 0.3, 0.27), (2.38, 0.24, 0.2, 0.2)])


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def slab(bone, tone, outline, face, lift, sink=0.06):
    """A muscle plate on the trunk: the hull of an outline [(x, t)] laid on CHEST's surface, `lift` proud of it."""
    pts = []
    for x, t in outline:
        p, n = S.on(CHEST, x, t, face)
        pts += [p + n * lift, p - n * sink]
    mid = sum((Vector(q) for q in outline), Vector((0, 0))) / len(outline)
    p, n = S.on(CHEST, mid.x, mid.y, face)
    return S.hull(bone, tone, [*pts, p + n * lift * 1.5])


def drop(bone, top, length, r):
    """A fat hanging blood drop: thin neck, round belly, blunt end."""
    a = Vector(top)
    S.lathe(bone, "blood", a, a - S.Y * length, [(r * 0.5, 0.0), (r * 0.6, 0.38), (r, 0.72), (r * 0.8, 0.92), (0.0, 1.0)], sides=6)


def torso():
    S.loft("spine", MUSCLE, [CHEST(t) for t in (1.28, 1.55, 1.86, 2.1, 2.27, 2.38)], sides=10, **CHEST.frame)
    S.loft("pelvis", DEEP, [((0, 0.88, 0), 0.24, 0.19), ((0, 1.08, 0), 0.35, 0.25, 0.24), ((0, 1.4, 0), 0.27, 0.2, 0.19)],
           sides=8, axis=S.Y)
    S.hull("pelvis", SHADE, [(-0.2, 1.34, 0.17), (0.2, 1.34, 0.17), (-0.13, 1.0, 0.24), (0.13, 1.0, 0.24), (0, 0.9, 0.18),
                             (-0.16, 1.3, 0.05), (0.16, 1.3, 0.05), (0, 1.0, 0.08), (0, 1.2, 0.27)])      # lower belly wedge
    for s in (-1, 1):
        slab("spine", PLATE, [(s * 0.07, 2.22), (s * 0.34, 2.27), (s * 0.55, 2.13), (s * 0.5, 1.96), (s * 0.28, 1.88), (s * 0.07, 1.96)], 1, 0.07)   # pectoral
        slab("spine", PLATE, [(s * 0.09, 1.42), (s * 0.27, 1.4), (s * 0.5, 1.9), (s * 0.5, 2.1), (s * 0.24, 2.06), (s * 0.1, 1.8)], -1, 0.07)        # lat
        # trapezius: one wedge from the neck out over the shoulder joint
        S.loft("spine", MUSCLE, [((s * 0.06, 2.36, 0.0), 0.2, 0.2), ((s * 0.36, 2.3, 0.0), 0.19, 0.24), ((s * 0.68, 2.14, 0.03), 0.13, 0.2)],
               sides=6, side=S.Z, front=S.Y)
        # bone head of the humerus breaking out of the shoulder
        S.hull("spine", BONE, [(s * 0.6, 2.2, 0.18), (s * 0.58, 2.22, -0.14), (s * 0.8, 2.06, 0.2), (s * 0.8, 2.08, -0.16), (s * 0.92, 2.2, 0.02),
                               (s * 0.86, 2.36, 0.08), (s * 0.82, 2.38, -0.08), (s * 0.66, 2.34, 0.02)])
    S.hull("spine", "wine_dk", S.ball((0, 2.14, 0.14), (0.27, 0.22, 0.26), n=12))          # neck, on the head's pivot
    fangs()
    back()


def fangs():
    """The fang jaw across the chest: a curved bone bar and four tusks rising in front of the pectorals."""
    bar = []
    for x in (-0.54, -0.3, 0.0, 0.3, 0.54):
        for t, lift in ((1.5, 0.05), (1.72, 0.1)):
            p, n = S.on(CHEST, x * (0.84 if t < 1.6 else 1.0) * 0.9, t)
            bar += [p + n * lift, p - n * 0.06]
    S.hull("spine", BONE, bar)
    for x, h, r in ((-0.42, 0.56, 0.16), (-0.15, 0.36, 0.13), (0.15, 0.36, 0.13), (0.42, 0.56, 0.16)):
        p, n = S.on(CHEST, x, 1.68)
        a = p + n * 0.04
        S.loft("spine", BONE, [(a, r, r * 0.7), (a + S.Y * h * 0.5 + n * 0.07, r * 0.66, r * 0.5), (a + S.Y * h + n * 0.16, 0.0)], sides=4, shape="point")


def back():
    # the spine as one serrated sinew crest between the lats, and the heart seated high between the shoulder blades
    for t, r in ((1.42, 0.1), (1.62, 0.12), (1.82, 0.14)):            # three vertebra wedges, growing toward the heart
        p, n = S.on(CHEST, 0.0, t, -1)
        S.loft("spine", SINEW, [(p - n * 0.05 - S.Y * 0.05, r, r), (p + n * 0.1 + S.Y * 0.02, r * 0.8, r * 0.75), (p + n * 0.22 + S.Y * 0.12, 0.0)],
               sides=4, shape="point", side=S.X, front=S.Y)
    S.hull("spine", "deep", S.ball((0, 2.2, -0.2), (0.27, 0.22, 0.16), n=12))                                # socket
    S.hull("spine", ("heart", "heart", "heart_dk"), [(0, 2.42, -0.24), (-0.19, 2.3, -0.26), (0.16, 2.33, -0.27), (-0.14, 2.14, -0.3),
                                                      (0.17, 2.16, -0.3), (0, 2.02, -0.3), (0.03, 2.24, -0.44), (-0.08, 2.14, -0.4), (0, 2.2, -0.15)])


def head():
    skull = []
    for s in (-1, 1):
        skull += [(s * 0.23, 2.2, 0.18), (s * 0.27, 1.98, 0.2), (s * 0.19, 2.31, 0.36), (s * 0.25, 2.17, 0.56), (s * 0.27, 1.94, 0.46),
                  (s * 0.12, 2.04, 0.9), (s * 0.1, 1.9, 0.9), (s * 0.15, 1.84, 0.42), (s * 0.08, 2.12, 0.82)]
    S.hull("head", MUSCLE, skull)
    jaw = []
    for s in (-1, 1):
        jaw += [(s * 0.17, 1.88, 0.38), (s * 0.1, 1.86, 0.84), (s * 0.13, 1.72, 0.42), (s * 0.06, 1.74, 0.78)]
    S.hull("head", DEEP, jaw)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.2, 2.1, 0.66), (0.12, 0.11, 0.2), bevel=0.02, axes=((1, 0, 0.5), (0, 1, 0), (-0.5, 0, 1)))
        S.loft("head", BONE, [((s * 0.2, 2.2, 0.36), 0.11), ((s * 0.52, 2.27, 0.4), 0.09), ((s * 0.66, 2.52, 0.46), 0.0)], sides=5)     # horn
    S.loft("head", "tendon_dk", [((0, 2.2, 0.2), 0.3, 0.28), ((0, 2.34, 0.19), 0.24, 0.23)], sides=8, axis=S.Y)                        # spike collar
    S.loft("head", BONE, [((0, 2.3, 0.19), 0.24), ((0, 2.56, 0.17), 0.16), ((0, 2.74, 0.13), 0.1), ((0, 2.95, 0.1), 0.0)], sides=6)    # bone spike
    drop("head", (0, 1.8, 0.82), 0.52, 0.18)


def legs():
    for s, side in S.SIDES:
        hip, knee, ankle = (s * 0.27, HIP, 0), (s * 0.42, KNEE_Y, 0), (s * 0.4, ANKLE, 0)
        S.joint(f"thigh.{side}", "wine_dk", hip, 0.21, 0.21)
        S.loft(f"thigh.{side}", MUSCLE, [((s * 0.27, HIP + 0.08, 0), 0.2, 0.2), ((s * 0.35, 0.92, 0.03), 0.25, 0.26, 0.22),
                                          ((s * 0.42, KNEE_Y, 0), 0.17, 0.17)], sides=8)
        S.joint(f"shin.{side}", "wine_dk", knee, 0.17, 0.17, grow=1.2)                                           # knee, on the pivot
        S.loft(f"shin.{side}", SHADE, [(knee, 0.16, 0.16), ((s * 0.42, 0.44, -0.04), 0.2, 0.17, 0.23), (ankle, 0.13, 0.13)], sides=8)
        S.joint(f"foot.{side}", "deep", ankle, 0.14, 0.14, grow=1.2)
        x = s * 0.4
        hoof = []
        for o in (-1, 1):
            hoof += [(x + o * 0.17, 0.0, -0.2), (x + o * 0.13, 0.22, -0.17), (x + o * 0.13, 0.27, 0.05), (x + o * 0.2, 0.0, 0.2),
                     (x + o * 0.16, 0.0, 0.52), (x + o * 0.09, 0.1, 0.54), (x + o * 0.15, 0.2, 0.28)]
        S.hull(f"foot.{side}", HOOF, hoof)


def hand(side, s, wr, fi):
    """A lean hand ending in three long bone claws, the unit's weapon."""
    b = f"forearm.{side}"
    wr, fi = Vector(wr), Vector(fi)
    d = (fi - wr).normalized()
    S.hull(b, SHADE, S.ring_points([(wr - d * 0.04, 0.14, 0.14), (fi, 0.24, 0.18), (fi + d * 0.12, 0.2, 0.14)], sides=7))
    for dx in (-0.16, 0.0, 0.16):
        S.loft(b, BONE, [((fi.x + dx, fi.y + 0.02, fi.z + 0.12), 0.1, 0.11), ((fi.x + dx * 1.3, fi.y - 0.34, fi.z + 0.42), 0.085, 0.1),
                         ((fi.x + dx * 1.5, fi.y - 0.6, fi.z + 0.5), 0.0)], sides=4, shape="point")


def arms():
    for s, side in S.SIDES:
        sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
        a, b = f"arm.{side}", f"forearm.{side}"
        S.joint(a, MUSCLE, sh, 0.2, 0.2)                                                            # deltoid, on the pivot
        S.loft(a, MUSCLE, [(sh, 0.17, 0.17), (lerp(sh, el, 0.4), 0.16, 0.21, 0.15), (lerp(sh, el, 0.8), 0.12, 0.13, 0.16), (el, 0.12, 0.12)], sides=8)
        S.joint(a, "wine_dk", el, 0.13, 0.13, grow=1.3)                                             # elbow knot
        drop(a, (el[0] + s * 0.02, el[1] - 0.08, el[2] - 0.1), 0.56, 0.13)
        # forearm: thick below the elbow, drying to a sinew wrist
        S.loft(b, MUSCLE, [(el, 0.13, 0.13), (lerp(el, wr, 0.3), 0.2, 0.2, 0.17), (lerp(el, wr, 0.75), 0.14, 0.13), (wr, 0.11, 0.11)], sides=8)
        S.loft(b, SINEW, [(lerp(el, wr, 0.84), 0.15, 0.14), (lerp(el, wr, 0.92), 0.165, 0.155), (lerp(el, wr, 1.04), 0.15, 0.14)], sides=8)   # wrist cuff of sinew
        hand(side, s, wr, fi)


def make():
    head()
    torso()
    legs()
    arms()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * 0.27, HIP, 0), (s * 0.42, KNEE_Y, 0))
        out[f"shin.{side}"] = ((s * 0.42, KNEE_Y, 0), (s * 0.4, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.4, ANKLE, 0), (s * 0.4, 0.06, 0.5))
    return out


H.build("n00L", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus: a medida lia o punho como lâmina
