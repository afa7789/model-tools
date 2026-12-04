"""Frost Wolf (n017), pilot 2, arm FORMA: every piece is modelled in n017_forma.forma (Forma-Pipe); the rig, palette
atlas, skin and clips are hand_unit's. Joints and pose constants are those of tools/blender/units/n017.py, unchanged.

    FORMA=$PWD/tools/pilot2/forma-bin UNIT_SCRIPT=tools/pilot2/n017_forma.py OUT_ID=n017-p2-forma \
        tools/blender/hand_review.sh n017 quadruped
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import forma_bridge as FB  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's, plus a fur shadow, a dark gold and the rope
    "fur": 0xDDE0E6, "grey": 0x8A9098, "black": 0x1E1E22, "paw": 0xF4F4F6, "gold": 0xD9A030,
    "eye": 0x30C8E8, "teeth": 0xE8D8B0, "fur_dk": 0xC0C6D0,
    "fur_sh": 0x9EA8BA, "gold_dk": 0x9E6E1A, "rope": 0xA89878,
}

FRONT = ((0.17, 0.74, 0.12), (0.17, 0.42, 0.2), (0.17, 0.17, 0.28))
HIND = ((0.18, 0.75, -0.5), (0.2, 0.5, -0.32), (0.18, 0.18, -0.58))
LEGS = ((1, FRONT, 1, 0.5), (-1, FRONT, 2, 0.5), (1, HIND, 3, -0.38), (-1, HIND, 4, -0.38))

FB._bone = lambda name: name.split("__")[0].replace("_", ".")     # spine_2__chest -> spine.2, leg1_upper__x -> leg1.upper


def mir(p, s):
    return (s * p[0], p[1], p[2])


def make():
    FB.load(pathlib.Path(__file__).with_name("n017_forma.forma"))


def joints():
    out = {
        "spine.1": ((0, 0.8, -0.55), (0, 0.9, 0.0)), "spine.2": ((0, 0.9, 0.0), (0, 0.9, 0.45)),
        "head": ((0, 0.95, 0.45), (0, 1.1, 1.05)),
        "tail.1": ((0, 0.88, -0.55), (0, 0.84, -0.85)), "tail.2": ((0, 0.84, -0.85), (0, 0.91, -1.17)),
    }
    for s, geo, n, _ in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n017", "quadruped", PALETTE, make, joints())
