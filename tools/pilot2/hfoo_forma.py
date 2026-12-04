"""Footman (hfoo), pilot 2, arm FORMA: every piece is modelled in hfoo_forma.forma (Forma-Pipe); the rig, palette,
skin and clips are hand_unit's. Joints and pose constants are those of tools/blender/units/hfoo.py, unchanged.

    FORMA=$PWD/tools/pilot2/forma-bin UNIT_SCRIPT=tools/pilot2/hfoo_forma.py OUT_ID=hfoo-p2-forma \
        tools/blender/hand_review.sh hfoo biped
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import forma_bridge as FB  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's (tools/blender/units/hfoo.py)
    "tunic": 0x565A4C, "tunic_dk": 0x464A3F, "breech": 0x40443A, "helmet": 0x6C6F7A, "helmet_dk": 0x54565F,
    "strap": 0x6E4A32, "pouch": 0x4E3F2E, "gold": 0xE2AA20, "skin": 0xA8826F, "blue": 0x4A70C8,
    "puttee": 0xB8A87E, "puttee_dk": 0x93845E, "boot": 0x4A352E, "sole": 0x1F1D1F, "black": 0x17161A, "eye": 0xFFD23C,
    "wood": 0xB58450, "steel": 0x9AA0AA, "blade": 0xE8E4D4,
    "helmet_lt": 0xB9BEC8, "tunic_lt": 0x6F7560, "scarf": 0x93845E,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, KNEE_Z = 1.08, 0.50, 0.17, 0.23, 0.30, 0.06
WAIST, NECK, TOP = 1.36, 2.10, 2.70
SH_X, SH_Y = 0.56, 2.02
BUTT, TIP = Vector((0.30, 1.42, -0.50)), Vector((0.02, 1.12, 1.77))
AXIS = (TIP - BUTT).normalized()
ELBOW = {"L": (0.50, 1.52, -0.34), "R": (-0.55, 1.50, 0.36)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.31) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.52) + Vector((-0.06, 0.03, 0)))}
SKIRT_MID = (0.98 + WAIST - 0.05) / 2


def hem(p):
    """A barra da saia do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


SOFT = {name: hem for name in ("pelvis__skirt", "pelvis__skirt_front", "pelvis__skirt_back")}   # by part, never by tone


def make():
    FB.load(pathlib.Path(__file__).with_name("hfoo_forma.forma"), SOFT)


H.build("hfoo", "biped", PALETTE, make, joints())
