"""Dragao Vermelho (n001), pilot 2 round 2, arm FORMA: every piece is modelled in n001_forma.forma (Forma-Pipe);
the rig, palette atlas, skin and clips are hand_unit's. Joints and pose constants are those of
tools/blender/units/n001.py, unchanged.

    FORMA=$PWD/tools/pilot2/forma-bin UNIT_SCRIPT=tools/pilot2/n001_forma.py OUT_ID=n001-p2-forma \
        tools/blender/hand_review.sh n001 drake
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import forma_bridge as FB  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's (red is the identity), plus one lighter iron for the collar's lock and chain
    "red": 0xD01A1E, "red_dk": 0x8E1218, "orange": 0xE8402A, "tan": 0xF0DCA8, "wing_arm": 0xE8402A,
    "membrane": 0x6A1424, "black": 0x3E1A20, "grey": 0x4A4D55, "eye": 0xFFD020, "horn": 0xF0DCA8,
    "white": 0xE8E2D0, "mouth": 0xFFB81A, "grey_lt": 0x7E828C,
}

SPINE = [(0, 0.9, -0.38), (0, 1.3, -0.08), (0, 1.66, 0.05)]
NECK = [(0, 1.66, 0.05), (0, 1.92, 0.26), (0, 2.2, 0.3)]
HEAD_TIP, JAW_A, JAW_B = (0, 2.4, 0.9), (0, 2.3, 0.45), (0, 2.2, 0.8)
TAIL = [(0, 0.9, -0.38), (0, 0.68, -0.88), (0, 0.48, -1.36), (0, 0.32, -1.75)]
HIP_X, HIP, KNEE, TOE = 0.3, (0.98, -0.38), (0.66, -0.06), (0.05, -0.2)
SH_X, SH_Y, SH_Z, EL, HAND = 0.56, 1.6, 0.06, (0.62, 1.22, 0.2), (0.58, 0.95, 0.3)
SHOULDER, WRIST, ROOT_REAR = (0.36, 1.68, 0.0), (0.8, 2.8, 0.1), (0.34, 1.32, -0.5)
FINGERS = [(1.85, 1.0, -0.95), (1.35, 1.05, -1.2), (0.85, 1.15, -1.1), (0.46, 1.4, -0.8)]

# the bones of the drake family carry a dot (spine.1, leg3.upper, wing1.lower): the parts write it as an underscore
FB._bone = lambda name: name.split("__")[0].replace("_", ".")


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def _away(p, a, b):
    """Distance from p to the segment a-b."""
    p, a, b = Vector(p), Vector(a), Vector(b)
    t = max(0.0, min(1.0, (p - a).dot(b - a) / (b - a).length_squared))
    return (p - a.lerp(b, t)).length


def inner(s, n):
    """The inner membrane hangs between the two wing bones: rigid on the arm and along the body, carried by the
    lower bone along the last finger, blended in between."""
    sh, wr, root, tip = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT_REAR, s), flip(FINGERS[3], s)

    def weigh(p):
        up, low = min(_away(p, sh, wr), _away(p, sh, root)), _away(p, wr, tip)
        k = up / (up + low) if up + low > 1e-6 else 0.0
        return {f"wing{n}.lower": k, f"wing{n}.upper": 1.0 - k}

    return weigh


SOFT = {"wing1_upper__inner": inner(1, 1), "wing2_upper__inner": inner(-1, 2)}


def make():
    FB.load(pathlib.Path(__file__).with_name("n001_forma.forma"), SOFT)


def joints():
    out = {"spine.1": (SPINE[0], SPINE[1]), "spine.2": (SPINE[1], SPINE[2]),
           "neck.1": (NECK[0], NECK[1]), "neck.2": (NECK[1], NECK[2]),
           "head": (NECK[2], HEAD_TIP), "jaw": (JAW_A, JAW_B)}
    for i in range(3):
        out[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 3), (-1, 4)):
        out[f"leg{n}.upper"] = ((s * HIP_X, HIP[0], HIP[1]), (s * HIP_X * 1.04, KNEE[0], KNEE[1]))
        out[f"leg{n}.lower"] = ((s * HIP_X * 1.04, KNEE[0], KNEE[1]), (s * HIP_X, TOE[0], TOE[1]))
    for s, n in ((1, 1), (-1, 2)):
        out[f"leg{n}.upper"] = ((s * SH_X, SH_Y, SH_Z), (s * EL[0], EL[1], EL[2]))
        out[f"leg{n}.lower"] = ((s * EL[0], EL[1], EL[2]), (s * HAND[0], HAND[1], HAND[2]))
    for s, n in ((1, 1), (-1, 2)):
        out[f"wing{n}.upper"] = (flip(SHOULDER, s), flip(WRIST, s))
        out[f"wing{n}.lower"] = (flip(WRIST, s), flip(FINGERS[0], s))
    return out


H.build("n001", "drake", PALETTE, make, joints())
