"""Ancient Wandigoo (n013), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n013.py OUT_ID=n013-v2 tools/blender/hand_review.sh n013 biped

The elder of the Wandigoo (tools/v2/units/n012.py), in the same construction: one white trunk skin (narrow waist, wide
shoulders), a fur skin over the hump and down the back (here the slate saddle), a white skull hull framing a purple face
with an open mouth, an arm of shoulder cap, upper arm, elbow ball, forearm, purple fist and three claws. What is its
own stays: heavier and taller, a row of five cyan ice crystals from nape to waist standing on the saddle, two ice horns,
big tusks, purple boots and the cable tail. Skeleton, joints, pose constants and build keywords are the original's
(tools/blender/units/n013.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "fur": 0xDCD8F0, "fur_dk": 0xB9B1DA, "purple": 0x6B5B9A, "purple_dk": 0x4E4177, "saddle": 0x4E6078,
    "saddle_dk": 0x3E4E64, "ice": 0x2CE6C0, "ice_lt": 0xB6FFEA, "claw": 0xE6D0A0, "tusk": 0xEBDDB0, "eye": 0xFFA21C,
    "mouth": 0x2A1030, "cable": 0x6A6A74,
    "fur_sh": 0x9F97C6, "purple_lt": 0x8372B0, "saddle_lt": 0x637A94, "ice_dk": 0x1DB598, "cable_dk": 0x4C4C56,
}
FUR = ("fur", "fur", "fur_dk")
SHADE = ("fur", "fur_dk", "fur_sh")
SADDLE = ("saddle_lt", "saddle", "saddle_dk")
SKIN = ("purple_lt", "purple", "purple_dk")
JAW = ("purple", "purple_dk", "purple_dk")

# pose do papel brute: punhos pendendo à frente dos joelhos (o clipe inclina o tronco 16 graus: ficam altos e à frente)
SH, EL, WR = (0.86, 2.0, 0.3), (0.98, 1.25, 0.52), (0.93, 0.52, 0.92)
HIP = (0.3, 1.2, -0.15)
KNEE, ANKLE = (0.34, 0.6, 0.05), (0.34, 0.16, -0.12)

HIPS = [(1, 0), (0.8, 0.75), (0.25, 1), (-0.25, 1), (-0.8, 0.75), (-1, 0), (-0.7, -0.85), (0, -1), (0.7, -0.85)]
# the crest, nape to waist: (root, tip, radius), the original's
CREST = [((0, 2.2, 0.3), (0, 2.82, 0.1), 0.38), ((0, 2.2, 0.1), (0, 2.75, -0.35), 0.36), ((0, 2.0, -0.05), (0, 2.45, -0.62), 0.33),
         ((0, 1.8, -0.15), (0, 2.1, -0.74), 0.3), ((0, 1.6, -0.2), (0, 1.75, -0.74), 0.26)]


def sym(points):
    """Both sides of points given on +x."""
    return [(s * x, y, z) for x, y, z in points for s in ((1, -1) if x else (1,))]


def face(points):
    """Head points drawn on the Wandigoo's head, moved to the elder's (higher, further forward, a broader skull)."""
    return [(x * 1.15, y + 0.26, z + 0.2) for x, y, z in points]


def head():
    # skull: one white hull from the crown down round the face, a blunt crest on top
    skull = S.ring_points([((0, 2.16, 0.32), 0.26, 0.2), ((0, 2.05, 0.56), 0.39, 0.32), ((0, 1.9, 0.8), 0.35, 0.27)], sides=8)
    S.hull("head", FUR, [*skull, (0, 2.27, 0.5), (0, 2.2, 0.72)])
    # face: brow to upper lip, one purple wedge standing out of the fur
    S.hull("head", SKIN, face(sym([(0.26, 1.8, 0.62), (0.24, 1.72, 0.8), (0.17, 1.62, 0.9), (0.2, 1.52, 0.88), (0.27, 1.52, 0.6),
                                   (0.3, 1.64, 0.56), (0, 1.7, 0.89)])))
    S.hull("head", "mouth", face(sym([(0.18, 1.54, 0.84), (0.16, 1.32, 0.8), (0.22, 1.54, 0.58), (0.2, 1.32, 0.58)])))
    S.hull("head", JAW, face(sym([(0.24, 1.36, 0.5), (0.2, 1.35, 0.85), (0.16, 1.2, 0.8), (0.2, 1.22, 0.5), (0, 1.34, 0.93),
                                  (0, 1.17, 0.82)])))
    S.hull("head", JAW, face(sym([(0.3, 1.8, 0.6), (0.29, 1.87, 0.66), (0.27, 1.78, 0.85), (0, 1.91, 0.7), (0, 1.8, 0.92),
                                  (0, 1.76, 0.7)])))                                               # heavy brow
    for s in (-1, 1):
        # eye: a slanted wedge under the brow, high at the temple
        S.hull("head", "eye", face([(s * 0.05, 1.6, 0.9), (s * 0.22, 1.62, 0.84), (s * 0.24, 1.76, 0.82), (s * 0.06, 1.69, 0.89),
                                    (s * 0.07, 1.66, 0.7), (s * 0.2, 1.7, 0.7)]))
        # tusks: the elder's, from the lower jaw up past the lip
        a, b = Vector((s * 0.25, 1.6, 1.0)), Vector((s * 0.34, 1.95, 1.16))
        S.loft("head", "tusk", [(a, 0.1, 0.09), (a.lerp(b, 0.5) + Vector((s * 0.05, 0, 0.05)), 0.085, 0.075), (b, 0.0)], sides=5)
        S.loft("head", "tusk", [((s * 0.13, 1.79, 1.05), 0.06), ((s * 0.13, 1.64, 1.1), 0.0)], sides=4)      # upper fangs
        # short ice horn, bent back
        a, b = Vector((s * 0.27, 2.1, 0.64)), Vector((s * 0.54, 2.6, 0.52))
        S.loft("head", ("ice", "ice", "ice_dk"),
               [(a, 0.16), (a.lerp(b, 0.5) + Vector((s * 0.09, -0.03, 0.06)), 0.12), (b, 0.0)], sides=5)


def crystal(k, a, b, r):
    """One ice crystal of the crest: a six-sided shard, broad across the back, its tip off centre and its top cut."""
    a, b = Vector(a), Vector(b)
    lean = Vector((0.1 if k % 2 else -0.1, 0, 0))
    pts = S.ring_points([(a, r * 0.85, r), (a.lerp(b, 0.5) + lean * 0.5, r * 0.62, r * 0.74)], sides=6, side=X)
    S.mass("spine", ("ice_lt" if k % 2 else "ice", "ice", "ice_dk"), [*pts, b + lean, a.lerp(b, 0.84) - lean + Vector((0, 0, 0.1))])


def saddle():
    """Slate fur saddle, one skin: a drape down the back, a cape between the shoulders, the blunt hump."""
    rows = [((0, 1.34, -0.38), 0.34, 0.06, 0.1), ((0, 1.6, -0.32), 0.52, 0.16, 0.2), ((0, 1.86, -0.12), 0.66, 0.3, 0.4),
            ((0, 2.06, -0.02), 0.7, 0.38, 0.46), ((0, 2.24, 0.04), 0.62, 0.36, 0.42), ((0, 2.36, 0.08), 0.42, 0.26, 0.3),
            ((0, 2.43, 0.1), 0.18, 0.12, 0.12)]
    S.loft("spine", SADDLE, rows, sides=10, axis=Y)
    for s in (-1, 1):                                   # two torn tips of the hem
        S.hull("spine", ("saddle", "saddle", "saddle_dk"), [(s * 0.1, 1.42, -0.34), (s * 0.42, 1.44, -0.34), (s * 0.12, 1.42, -0.5),
                                                            (s * 0.38, 1.44, -0.5), (s * 0.32, 1.1, -0.48), (s * 0.26, 1.14, -0.38)])


def tail():
    """The cable tail: one bent skin from the rump, ending in a hook."""
    path = [((0.1, 1.2, -0.4), 0.1), ((0.0, 0.9, -0.62), 0.095), ((0.3, 0.5, -0.57), 0.09), ((0.6, 0.4, -0.52), 0.09),
            ((0.78, 0.52, -0.5), 0.085), ((0.72, 0.72, -0.5), 0.0)]
    S.sweep("pelvis", ("cable", "cable", "cable_dk"), path, side=Z, sides=5)


def torso():
    S.loft("pelvis", SHADE, [((0, 0.92, -0.12), 0.32, 0.28), ((0, 1.05, -0.12), 0.48, 0.4), ((0, 1.35, -0.1), 0.47, 0.4),
                             ((0, 1.5, -0.08), 0.42, 0.36)], axis=Y, outline=HIPS)
    S.loft("spine", FUR, [((0, 1.36, -0.08), 0.42, 0.36, 0.36), ((0, 1.6, 0.0), 0.56, 0.44, 0.4), ((0, 1.88, 0.12), 0.84, 0.56, 0.46),
                          ((0, 2.04, 0.2), 0.78, 0.5, 0.46), ((0, 2.18, 0.24), 0.46, 0.34, 0.36)], sides=10, axis=Y)
    S.joint("spine", FUR, (0, 1.98, 0.42), 0.36, 0.34, grow=1.0, n=12)                          # thick neck on the head's pivot
    saddle()
    for k, (a, b, r) in enumerate(CREST):
        crystal(k, a, b, r)
    tail()


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = (Vector(S.mirror(p, s)) for p in (SH, EL, WR))
    S.hull(a, FUR, S.ball((s * 0.84, 1.98, 0.3), (0.44, 0.36, 0.44), n=14))                     # deltoid on the shoulder pivot
    S.limb(a, FUR, sh, el, (0.34, 0.33), (0.26, 0.26), swell=1.12)
    S.joint(f, SHADE, el, 0.26, 0.27, grow=1.1, n=12)
    S.limb(f, FUR, el, el.lerp(wr, 0.5), 0.26, 0.31)
    # fur cuff: closes the forearm over the fist with a torn edge
    cuff = S.ring_points([(el.lerp(wr, 0.42), 0.3), (el.lerp(wr, 0.56), 0.36)], sides=8)
    torn = [el.lerp(wr, 0.74) + Vector((s * 0.34, 0, 0.0)), el.lerp(wr, 0.76) + Vector((s * -0.1, 0.1, 0.3)),
            el.lerp(wr, 0.72) + Vector((s * -0.2, -0.1, -0.26))]
    S.hull(f, FUR, [*cuff, *torn])
    # fist: one purple mass, broad at the knuckles, thumb inside
    mid = el.lerp(wr, 0.8) + Vector((0, 0, 0.03))
    knuckles = S.ring_points([(el.lerp(wr, 0.55), 0.28, 0.26), (mid, 0.41, 0.35), (wr, 0.34, 0.27)], sides=6)
    S.hull(f, SKIN, [*knuckles, (wr[0] - s * 0.4, wr[1] + 0.22, wr[2] - 0.02), (wr[0] - s * 0.42, wr[1] + 0.04, wr[2] + 0.1),
                     (wr[0], wr[1] - 0.14, wr[2] + 0.06), (wr[0] + s * 0.299, wr[1] - 0.009, wr[2] + 0.192)])
    # the grip is measured on the forearm's far points: the inner claw's tip and the fist's outer front corner are the
    # original's
    for dx in (-0.2, 0.0, 0.2):
        root = wr + Vector((dx, -0.04, 0.1))
        tip = wr + (Vector((-s * 0.265, -0.373, 0.319)) if dx * s < 0 else Vector((dx * 1.2, -0.36, 0.34)))
        S.loft(f, "claw", [(root, 0.11, 0.1), (root.lerp(tip, 0.5) + Vector((0, 0.04, 0.05)), 0.085, 0.075), (tip, 0.0)], sides=4)


def leg(s, side):
    hip, knee, an = (Vector(S.mirror(p, s)) for p in (HIP, KNEE, ANKLE))
    t, sh, ft = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    S.joint(t, SHADE, hip, 0.33, 0.3, grow=1.0, n=12)
    S.limb(t, SHADE, hip, knee, (0.34, 0.35), (0.25, 0.26), swell=1.1)
    S.joint(sh, FUR, knee + Vector((0, 0, 0.04)), 0.25, 0.25, grow=1.0, n=12)
    S.limb(sh, SHADE, knee, an + Vector((0, 0.2, 0)), (0.27, 0.27), (0.22, 0.22), swell=1.15)
    x = an[0]
    # purple boot of bare skin: a collar with a torn top on the shin, the foot a wedge
    collar = S.ring_points([((x, 0.1, an[2]), 0.25, 0.26), ((x, 0.4, an[2]), 0.27, 0.28)], sides=6, axis=Y)
    S.hull(sh, SKIN, [*collar, (x + 0.1, 0.56, an[2] + 0.2), (x - 0.16, 0.52, an[2] - 0.16)])
    S.hull(ft, SKIN, [(x + o * w, y, z) for o in (-1, 1) for w, y, z in
                      ((0.17, 0.0, -0.3), (0.15, 0.22, -0.26), (0.26, 0.0, 0.1), (0.22, 0.3, 0.04), (0.24, 0.0, 0.46), (0.18, 0.13, 0.44))])
    for dx in (-0.12, 0.12):
        S.loft(ft, "claw", [((x + dx, 0.07, 0.42), 0.075, 0.06), ((x + dx * 1.2, 0.02, 0.62), 0.0)], sides=4)


def make():
    head()
    torso()
    for s, side in S.SIDES:
        arm(s, side)
        leg(s, side)


def joints():
    out = {"pelvis": ((0, 1.2, -0.12), (0, 1.4, -0.1)), "spine": ((0, 1.4, -0.1), (0, 2.1, 0.3)),
           "head": ((0, 2.0, 0.45), (0, 2.2, 0.9))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        out[f"foot.{side}"] = ((s * ANKLE[0], ANKLE[1], ANKLE[2]), (s * ANKLE[0], 0.06, 0.4))
    return out


H.build("n013", "biped", PALETTE, make, joints(), flat=True)
