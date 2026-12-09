"""Ancient Bear (n02B), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n02B.py OUT_ID=n02B-v2 tools/blender/hand_review.sh n02B quadruped

The upgrade of the Bear (n029, tools/v2/units/n029.py), in the same construction: one skin per spine bone on the
bear section, toned by facet, a serrated ridge on the midline, a wedge head with cheek ruffs, a dark mask and a pale
muzzle, a leg as a mass on the pivot, a knuckle, a shin and a paw with three claws. The older, heavier form:
ochre instead of rust, a taller hump, a moss mantle grown over the back with the ridge turned to light moss, a
bone rack of antlers, a crimson crest, sabre fangs under an open jaw and an ember on the chest (all the original's).
The face lies on a forehead plane tilted up to the match camera (two slanted dark eye patches down at the stop, an
ochre bridge between them, an amber eye in each, no brow over them), and a leg
is a mass tapering to a light knuckle on the pivot, a darker shin narrowing to the wrist and a wide toe mass,
with an elbow spur and a hock behind it.
Skeleton, joints and pose constants are the original's (tools/blender/units/n02B.py), unchanged; so is every antler
tip (the gore is read off the outer tine).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "fur": 0xB98A3C, "fur_dk": 0x86602C, "mane": 0x4A342A, "moss": 0x76922F, "moss_lt": 0xB4CC50, "tan": 0xD2B08A,
    "fang": 0xF0E4BE, "antler": 0xEEDFB2, "crest": 0xC8244E, "eye": 0xF5A020, "nose": 0x3E2C2A,
    "fur_top": 0xD6A650, "fur_lt": 0xC89A46, "fur_sh": 0x9E7432, "belly": 0x5E4428, "moss_dk": 0x5C7426,
    "tan_dk": 0xB09068, "antler_dk": 0xC9B88A, "crest_dk": 0x9C1C3E,
}
HIDE = ("fur_top", "fur", "belly")           # top / side / under
HAUNCH = ("fur_lt", "fur_sh", "fur_dk")
SHIN = ("fur_sh", "fur_dk", "belly")        # lower legs darker than the body, as the original's
PAW = ("fur_dk", "belly", "mane")
MOSS = ("moss", "moss_dk", "moss_dk")
BONE = ("antler", "antler", "antler_dk")

FRONT = ((0.42, 0.95, -0.05), (0.42, 0.5, -0.02), (0.36, 0.1, 0.0))
HIND = ((0.42, 0.95, -0.95), (0.42, 0.5, -0.95), (0.4, 0.1, -0.95))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))

# the trunk along z: (z, half width, depth up, depth down) about y = 1.0; the hump is the section at z = 0.08
TRUNK = S.body([(-1.42, 0.22, 0.02, 0.14), (-1.28, 0.46, 0.3, 0.3), (-0.95, 0.62, 0.5, 0.36), (-0.5, 0.64, 0.52, 0.34),
                (-0.1, 0.7, 0.68, 0.4), (0.08, 0.74, 0.82, 0.46), (0.34, 0.6, 0.52, 0.5), (0.52, 0.42, 0.3, 0.4)],
               origin=(0, 1.0, 0), along=Z, side=X, front=Y)
# a bear's section (n029's): broad crown, round shoulder, widest above the middle, flank tucking under to a flat belly
BEAR = [(1, 0.1), (0.9, 0.56), (0.62, 0.9), (0.24, 1), (-0.24, 1), (-0.62, 0.9), (-0.9, 0.56), (-1, 0.1), (-0.94, -0.4), (-0.7, -0.84),
        (-0.34, -1), (0.34, -1), (0.7, -0.84), (0.94, -0.4)]
ARC = ((0.0, 1.0), (0.24, 1.0), (0.62, 0.9), (0.9, 0.56), (1.0, 0.1))        # BEAR's top, from the midline out
# the moss mantle, nape to rump: (z, share of the back's width it covers)
MANTLE = (("spine.2", ((0.44, 0.3), (0.34, 0.56), (0.08, 0.76), (-0.1, 0.6))),
          ("spine.1", ((-0.1, 0.6), (-0.5, 0.4), (-0.95, 0.7), (-1.2, 0.56), (-1.3, 0.25))))
# the forehead plane the face lies on: a point of it, up along it, out of it (tilted up to the match camera)
BROW, UP, OUT = Vector((0, 1.36, 0.76)), Vector((0, 0.75, -0.66)), Vector((0, 0.66, 0.75))


def mir(p, s):
    return (s * p[0], p[1], p[2])


def ring(z, top, bot, w, crown=0.5, keel=0.5):
    """Ten points of a section at z for a hull: a crown, widest above the middle, a keel."""
    h = top - bot
    prof = ((crown, top), (0.88, top - 0.2 * h), (1.0, top - 0.5 * h), (0.84, bot + 0.18 * h), (keel, bot))
    return [(s * w * k, y, z) for k, y in prof for s in (-1, 1)]


def arc(a):
    """Height of the bear section's top (share of the depth up) at the share a of its half width."""
    a = abs(a)
    (a0, b0), (a1, b1) = next((p, q) for p, q in zip(ARC, ARC[1:]) if a <= q[0])
    return b0 + (b1 - b0) * (a - a0) / (a1 - a0)


def top_y(z):
    c, _, up, _ = TRUNK(z)
    return c.y + up


def fp(x, t, off=0.0):
    """A point of the face: x across, t up the forehead plane, `off` proud of it."""
    return BROW + X * x + UP * t + OUT * off


def mantle_section(z, f, lift=0.05):
    """The moss mantle's section at z, lying on the share f of the back: its top follows the trunk's own facets."""
    c, rw, up, _ = TRUNK(z)
    top = [(f * e * rw, arc(f * e) * up + lift) for e in (0.92, 0.6, 0.22, -0.22, -0.6, -0.92)]
    low = arc(0.5 * f) * up - 0.16
    return (c, [*top, (-0.5 * f * rw, low), (0.5 * f * rw, low)])


def tooth(bone, z0, h):
    """One tooth of the ridge: a wedge on the midline from z0 back, its tip leaning to the rear."""
    z1 = z0 - 0.4
    base = [(s * 0.16, top_y(z) - 0.04, z) for z in (z0, z1) for s in (-1, 1)]
    S.hull(bone, ("moss_lt", "moss_lt", "moss"), [*base, (-0.04, top_y(z1) + h, z1 + 0.05), (0.04, top_y(z1) + h, z1 + 0.05),
                                                  (0, top_y(z1) + 0.04, z1 - 0.04)])


def trunk():
    kw = {"outline": BEAR, **TRUNK.frame}
    S.tritone(S.loft("spine.1", "fur", [TRUNK(z) for z in (-1.42, -1.28, -0.95, -0.5, -0.1)] + [TRUNK(-0.04, -0.03)], **kw), HIDE)
    S.tritone(S.loft("spine.2", "fur", [TRUNK(z) for z in (-0.1, 0.08, 0.34, 0.52)], **kw), HIDE)
    for bone, rows in MANTLE:
        S.loft(bone, MOSS, [mantle_section(z, f) for z, f in rows], **TRUNK.frame)
    for bone, z0, h in (("spine.2", 0.32, 0.26), ("spine.1", -0.1, 0.3), ("spine.1", -0.5, 0.26), ("spine.1", -0.9, 0.2)):
        tooth(bone, z0, h)
    # the ridge's keel (n029's hackle, in light moss): one strip on the midline that the teeth stand on
    for bone, zs in (("spine.2", (0.4, 0.3, 0.08, -0.1)), ("spine.1", (-0.1, -0.5, -0.95, -1.24))):
        secs = [((0, top_y(z) - 0.02, z), 0.17 if z not in (0.4, -1.24) else 0.08, 0.11, 0.06) for z in zs]
        S.loft(bone, ("moss_lt", "moss_lt", "moss"), secs, outline=[(1, -1), (0.8, 0.1), (0.25, 1), (-0.25, 1), (-0.8, 0.1), (-1, -1)],
               **TRUNK.frame)
    # stub tail
    S.loft("tail.1", HIDE, [((0, 0.96, -1.3), 0.17, 0.15), ((0, 0.84, -1.46), 0.14, 0.12)], sides=6)
    S.loft("tail.2", ("fur_dk", "fur_dk", "belly"), [((0, 0.86, -1.42), 0.14, 0.12), ((0, 0.8, -1.54), 0.1, 0.09), ((0, 0.78, -1.6), 0.0)], sides=6)


def neck():
    """A shaggy collar round the neck, a dark ruff under the throat and the ember let into it."""
    S.hull("spine.2", HIDE, ring(0.24, 1.66, 0.62, 0.54) + ring(0.5, 1.44, 0.64, 0.5))
    S.hull("spine.2", ("belly", "belly", "mane"), [(-0.34, 0.98, 0.5), (0.34, 0.98, 0.5), (-0.4, 0.66, 0.44), (0.4, 0.66, 0.44), (0, 0.48, 0.56),
                                                   (-0.24, 0.56, 0.2), (0.24, 0.56, 0.2), (0, 0.74, 0.7)])
    S.hull("spine.2", "eye", [(0, 0.8, 0.72), (0.08, 0.68, 0.68), (-0.08, 0.68, 0.68), (0, 0.54, 0.62), (0, 0.68, 0.58), (0, 0.68, 0.72)])


def antlers(s):
    """Bone rack: a flattened beam swept back, a palm at the fork and four tines, each ending on the original's tip."""
    pts = [(s * 0.18, 1.32, 0.44), (s * 0.44, 1.7, 0.36), (s * 0.72, 2.0, 0.12), (s * 0.84, 2.2, -0.34)]
    S.loft("head", BONE, [(pts[0], 0.17, 0.15), (pts[1], 0.16, 0.13), (pts[2], 0.15, 0.12), (pts[3], 0.05, 0.05)], sides=6)
    tines = ((pts[1], (s * 0.44, 1.98, 0.8)), (pts[2], (s * 1.16, 2.3, 0.42)), (pts[2], (s * 0.56, 2.34, 0.02)),
             ((s * 0.78, 2.1, -0.1), (s * 1.12, 2.3, -0.2)))
    for p, q in tines:
        S.loft("head", BONE, [(p, 0.12, 0.1), (Vector(p).lerp(Vector(q), 0.55), 0.085, 0.075), (q, 0.035)], sides=5)
    # the palm: a web between the beam and the two tines of the main fork
    S.hull("head", BONE, [(s * 0.6, 1.84, 0.22), (s * 0.94, 2.16, 0.28), (s * 0.64, 2.18, 0.06), (s * 0.8, 2.12, -0.14),
                          (s * 0.74, 1.94, 0.02), (s * 0.66, 2.02, 0.2), (s * 0.82, 2.04, 0.14)])


def face(s):
    S.hull("head", ("fur_lt", "fur_lt", "fur"), [                              # cheek ruff, swept back and down
        (s * 0.3, 1.2, 0.5), (s * 0.34, 1.1, 0.8), (s * 0.54, 1.02, 0.46), (s * 0.5, 0.8, 0.5), (s * 0.28, 0.76, 0.78),
        (s * 0.24, 0.86, 0.9), (s * 0.24, 1.0, 0.4)])
    S.hull("head", ("fur_dk", "fur_dk", "belly"), [                            # round ear, low, outside the antler's root
        (s * 0.36, 1.34, 0.44), (s * 0.5, 1.26, 0.42), (s * 0.44, 1.3, 0.28), (s * 0.46, 1.56, 0.38), (s * 0.62, 1.5, 0.35),
        (s * 0.56, 1.6, 0.34), (s * 0.52, 1.44, 0.26), (s * 0.5, 1.42, 0.48)])
    # eye patch: a dark slanted plate flush on the forehead, down at the stop, turning the corner onto the cheek
    S.hull("head", ("mane", "mane", "nose"), [fp(s * x, t, off) for x, t, off in (
        (0.07, -0.25, 0.03), (0.09, -0.09, 0.03), (0.32, 0.08, 0.03), (0.25, -0.25, 0.03), (0.07, -0.2, -0.1), (0.3, 0.02, -0.1))]
        + [(s * 0.4, 1.2, 0.74), (s * 0.34, 1.08, 0.88), (s * 0.3, 1.1, 0.7)])
    S.hull("head", "eye", [fp(s * 0.11, -0.2, 0.06), fp(s * 0.14, -0.1, 0.06), fp(s * 0.3, 0.02, 0.06), fp(s * 0.29, -0.1, 0.06),
                           fp(s * 0.2, -0.1, 0.09), fp(s * 0.2, -0.1, -0.02)])
    S.loft("head", "fang", [((s * 0.13, 0.96, 1.0), 0.07), ((s * 0.135, 0.8, 1.02), 0.05), ((s * 0.14, 0.6, 1.0), 0.0)], sides=4)
    antlers(s)


def head():
    """Broad skull with a sloped forehead, an eye patch a side on it, a pale wedge muzzle, an open jaw and sabre fangs."""
    S.hull("head", ("fur_lt", "fur", "fur_sh"), ring(0.34, 1.5, 0.8, 0.4, crown=0.7) + ring(0.6, 1.54, 0.8, 0.46, crown=0.8)
           + ring(0.92, 1.2, 0.88, 0.3, crown=0.8))
    S.hull("head", ("tan", "tan", "tan_dk"), ring(0.82, 1.2, 0.9, 0.25, crown=0.6, keel=0.7) + ring(1.04, 1.12, 0.92, 0.18, crown=0.6, keel=0.8)
           + ring(1.1, 1.06, 0.93, 0.12, crown=0.6, keel=0.8))
    S.hull("head", "nose", [(-0.09, 1.13, 1.04), (0.09, 1.13, 1.04), (-0.1, 1.02, 1.12), (0.1, 1.02, 1.12), (-0.06, 1.1, 1.14),
                            (0.06, 1.1, 1.14), (0, 1.06, 1.16), (-0.07, 0.98, 1.06), (0.07, 0.98, 1.06)])
    S.hull("head", "mane", [(-0.14, 0.94, 0.6), (0.14, 0.94, 0.6), (-0.1, 0.94, 0.98), (0.1, 0.94, 0.98), (-0.14, 0.8, 0.6), (0.14, 0.8, 0.6),
                            (-0.08, 0.8, 0.96), (0.08, 0.8, 0.96)])                     # the mouth, dark between the jaws
    S.hull("head", ("fur_dk", "fur_dk", "belly"), [(-0.22, 0.9, 0.5), (0.22, 0.9, 0.5), (-0.18, 0.72, 0.56), (0.18, 0.72, 0.56),
                                                  (-0.11, 0.8, 1.0), (0.11, 0.8, 1.0), (-0.08, 0.72, 1.0), (0.08, 0.72, 1.0), (0, 0.68, 0.8)])
    for s in (-1, 1):
        face(s)
    # crimson crest on the crown, between the antlers: three flame fins leaning back, the middle one tallest
    for z0, z1, tip in ((0.68, 0.5, (1.74, 0.54)), (0.56, 0.34, (1.92, 0.36)), (0.4, 0.2, (1.74, 0.16))):
        S.hull("head", ("crest", "crest", "crest_dk"), [(-0.11, 1.44, z0), (0.11, 1.44, z0), (-0.1, 1.44, z1), (0.1, 1.44, z1),
                                                        (-0.03, *tip), (0.03, *tip), (0, tip[0] - 0.1, z0 - 0.02)])


def paw(bone, s, ank):
    """A plantigrade paw as a toe mass: narrow heel, instep rising to the wrist, a knuckle arch over wide toes, and
    three chunky claws fanned across its front (n029's, a size up)."""
    x, _, z = ank
    x *= s
    S.hull(bone, PAW, [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                       ((0.17, 0.0, -0.22), (0.14, 0.16, -0.18), (0.17, 0.28, 0.0), (0.24, 0.0, 0.0), (0.22, 0.22, 0.16),
                        (0.29, 0.0, 0.3), (0.27, 0.1, 0.33), (0.16, 0.17, 0.3), (0.2, 0.0, 0.36))])
    for k in (-1, 0, 1):
        cx, tip = x + k * 0.17, (x + k * 0.22, 0.0, z + 0.56 - abs(k) * 0.05)
        S.hull(bone, ("fang", "fang", "tan"), [(cx - 0.075, 0.0, z + 0.3), (cx + 0.075, 0.0, z + 0.3), (cx - 0.065, 0.14, z + 0.29),
                                               (cx + 0.065, 0.14, z + 0.29), (cx, 0.11, z + 0.43), tip])


# shoulder: a blade from the hump over the pivot, tapering to the elbow so the knuckle stands proud of it
SHOULDER = [(0.4, 1.64, 0.1), (0.42, 1.56, -0.2), (0.8, 1.32, 0.16), (0.87, 1.1, -0.02), (0.8, 1.28, -0.24), (0.66, 1.2, 0.32),
            (0.72, 0.84, 0.22), (0.74, 0.84, -0.24), (0.22, 0.84, 0.22), (0.22, 0.84, -0.24), (0.55, 0.5, 0.12), (0.55, 0.5, -0.12),
            (0.29, 0.5, 0.12), (0.29, 0.5, -0.12), (0.42, 0.44, 0.0)]
ELBOW = [(0.32, 0.84, -0.2), (0.54, 0.84, -0.2), (0.36, 0.6, -0.44), (0.48, 0.6, -0.44), (0.36, 0.46, -0.16), (0.48, 0.46, -0.16)]
# haunch: a deep round mass over the pivot, the stifle forward, tapering to the knee
THIGH = [(0.3, 1.4, -0.92), (0.34, 1.34, -0.66), (0.72, 1.14, -1.0), (0.79, 1.0, -0.78), (0.71, 1.16, -0.6), (0.5, 1.02, -1.26),
         (0.6, 0.74, -1.16), (0.58, 0.86, -0.5), (0.26, 0.82, -1.2), (0.26, 0.86, -0.52), (0.56, 0.52, -0.82), (0.28, 0.52, -0.82),
         (0.55, 0.5, -1.08), (0.29, 0.5, -1.08), (0.42, 0.44, -0.95)]


def leg(s, geo, n):
    """Mass on the pivot -> light knuckle -> darker shin narrowing to the wrist -> dark toe mass, wider than the wrist."""
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    hind = geo is HIND
    wrist = (ank[0], 0.22, ank[2])
    S.hull(up, HAUNCH, [mir(p, s) for p in (THIGH if hind else SHOULDER)])
    # knuckle: a faceted band on the pivot, proud of the tapered mass above and of the shin below
    S.loft(lo, "fur", [((knee[0], 0.63, knee[2]), 0.17, 0.18), ((knee[0], 0.52, knee[2]), 0.235, 0.25),
                       ((knee[0], 0.4, knee[2]), 0.19, 0.21)], sides=8)
    S.limb(lo, SHIN, knee, wrist, (0.19, 0.21), (0.145, 0.165), bend=(0, 0, -0.05) if hind else None, sides=8)
    if hind:        # hock: a heel point behind the shin
        x, z = ank[0], ank[2]
        S.hull(lo, SHIN, [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                          ((0.11, 0.54, -0.1), (0.08, 0.4, -0.32), (0.1, 0.2, -0.12), (0.1, 0.36, 0.0))])
    else:           # elbow: a spur behind the joint
        S.hull(up, ("fur", "fur_sh", "fur_dk"), [mir(q, s) for q in ELBOW])
    paw(lo, s, geo[2])


def make():
    trunk()
    neck()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.92, -1.05), (0, 1.0, -0.1)), "spine.2": ((0, 1.0, -0.1), (0, 1.05, 0.4)),
        "head": ((0, 1.05, 0.4), (0, 0.98, 1.0)),
        "tail.1": ((0, 0.88, -1.2), (0, 0.84, -1.4)), "tail.2": ((0, 0.84, -1.4), (0, 0.8, -1.58)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n02B", "quadruped", PALETTE, make, joints())
