"""Infernal (n000), pilot 2, arm FORMA: every piece is modelled in n000_forma.forma (Forma-Pipe); the rig, palette
atlas, skin and clips are hand_unit's. Joints and pose constants are those of tools/blender/units/n000.py.

    FORMA=tools/pilot2/forma-bin UNIT_SCRIPT=tools/pilot2/n000_forma.py OUT_ID=n000-p2-forma \
        tools/blender/hand_review.sh n000 biped
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import forma_bridge as FB  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # black-green rock in three values, green lava with a hot heart, stone skull one step above the body
    "stone": 0x2A2E24, "stone_lt": 0x414736, "stone_dk": 0x1B1E17, "glow": 0x9BFF2A, "glow_hot": 0xDCFF4A,
    "spike": 0xEADFC0, "bone": 0x565A45, "bone_dk": 0x23261C,
}

LEG_X, HIP, KNEE, ANKLE = 0.36, 1.0, 0.52, 0.2
SHOULDER, ELBOW, WRIST, FIST = (0.8, 2.2, 0.05), (0.96, 1.62, 0.3), (0.93, 1.08, 0.72), (0.93, 0.72, 0.92)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def make():
    FB.load(pathlib.Path(__file__).with_name("n000_forma.forma"))


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.5, 0)), "spine": ((0, 1.5, 0), (0, 2.2, 0)), "head": ((0, 2.2, 0), (0, 2.7, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.08, 0.5))
    return out


H.build("n000", "biped", PALETTE, make, joints())
