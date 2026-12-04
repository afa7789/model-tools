"""Light Tank (h06T), pilot 2, arm FORMA: every piece is modelled in h06T_forma.forma (Forma-Pipe); the rig, palette
atlas, skin and clips are hand_unit's. Family, joints and build arguments are those of tools/blender/units/h06T.py.

    FORMA=$PWD/tools/pilot2/forma-bin UNIT_SCRIPT=tools/pilot2/h06T_forma.py OUT_ID=h06T-p2-forma \
        tools/blender/hand_review.sh h06T vehicle
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import forma_bridge as FB  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's (tools/blender/units/h06T.py)
    "mustard": 0xC9A019, "deck": 0xE6C23A, "olive": 0x6B5A1E, "under": 0x3E372C, "tyre": 0x4A4540,
    "hub": 0x8C6F1C, "steel": 0x9A968E, "gun": 0x3A3E46, "muzzle": 0x5A5F6A, "lamp": 0xFF6A14, "soot": 0x38322E,
}

WHEEL_X0, WHEEL_X1 = 0.58, 0.92
AXLES = (("wheel1", "wheel2", 0.38, 0.36), ("wheel3", "wheel4", -0.4, 0.4))
TURRET_RING = ((0, 1.1, 0.1), (0, 1.1, 0.6))


def make():
    FB.load(pathlib.Path(__file__).with_name("h06T_forma.forma"))


def joints():
    out = {"head": TURRET_RING}
    for (bl, br, z, r) in AXLES:
        out[bl] = ((WHEEL_X0, r, z), (WHEEL_X1, r, z))
        out[br] = ((-WHEEL_X0, r, z), (-WHEEL_X1, r, z))
    return out


H.build("h06T", "vehicle", PALETTE, make, joints())
