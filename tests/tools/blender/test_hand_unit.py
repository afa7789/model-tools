"""SLOW=1 python3 -m unittest tests.tools.blender.test_hand_unit   (runs Blender, ~30 s)

The hand-made unit builder (tools/blender/hand_unit.py), through the approved Footman (units/hfoo.py) and a lizard
drawn level (units/n02Z.py)."""
import json
import math
import os
import pathlib
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools/blender"))

import rig_motions as M  # noqa: E402
import rig_poses as P  # noqa: E402

UNIT = ROOT / "tools/blender/units/hfoo.py"
BIPED = {"root", "pelvis", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R",
         "thigh.L", "shin.L", "foot.L", "thigh.R", "shin.R", "foot.R"}


def read_glb(path):
    data = path.read_bytes()
    return json.loads(data[20:20 + struct.unpack("<I", data[12:16])[0]])


@unittest.skipUnless(os.environ.get("SLOW") and shutil.which("blender"), "SLOW=1: Blender, ~10 s")
class Footman(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        out = pathlib.Path(cls.tmp.name) / "hfoo.glb"
        run = subprocess.run(["blender", "-b", "--factory-startup", "-P", str(UNIT), "--", str(out)],
                             capture_output=True, text=True, check=False)
        cls.log = run.stdout
        cls.doc = read_glb(out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_one_skinned_mesh_on_the_family_skeleton_with_its_clips(self):
        doc = self.doc
        with self.subTest("clips in the order data/models.tsv indexes them"):
            self.assertEqual([a["name"] for a in doc["animations"]],
                             ["attack", "attack2", "death", "idle", "spell", "walk"])
        with self.subTest("every biped bone is a joint"):
            joints = {doc["nodes"][j]["name"] for j in doc["skins"][0]["joints"]}
            self.assertEqual(joints, BIPED)
        with self.subTest("one mesh, one palette texture"):
            self.assertEqual((len(doc["meshes"]), len(doc["images"]), len(doc["materials"])), (1, 1, 1))
        with self.subTest("the rifle is found in the hand the sheet shows it in"):
            self.assertRegex(self.log, r"grip=\{'L': \(.*\), 'R': None\}")
        with self.subTest("the other hand is solved onto the rifle in the two-handed strikes (hand_unit._hold)"):
            self.assertRegex(self.log, r"other_hand_miss=\d+\.\d\d ")


LEVEL = ROOT / "tools/blender/units/n02Z.py"      # a lizard drawn level: its back and head point straight ahead
TURNS = """
import bpy, math, sys
bpy.ops.import_scene.gltf(filepath=sys.argv[-1])
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
m = arm.matrix_world.to_3x3()
def pitch(v):
    v = m @ v
    return math.degrees(math.atan2(v.z, -v.y))
rest = {b.name: pitch(b.tail_local - b.head_local) for b in arm.data.bones}
arm.animation_data.action = bpy.data.actions["idle"]
bpy.context.scene.frame_set(1)
print("IDLE_TURNS", {b: pitch(arm.pose.bones[b].tail - arm.pose.bones[b].head) - rest[b] for b in ("spine.1", "spine.2", "head")})
"""


@unittest.skipUnless(os.environ.get("SLOW") and shutil.which("blender"), "SLOW=1: Blender, ~20 s")
class LevelBones(unittest.TestCase):
    def test_a_bone_drawn_level_turns_the_way_its_family_bone_does(self):
        """Blender frames a bone level and straight ahead the other way round (rig_poses.flipped): unrolled
        (hand_unit._unflip), the idle tipped this lizard's back up and its head 19 degrees down."""
        def pitch(joint):
            h, t = joint
            return math.degrees(math.atan2(t[2] - h[2], h[1] - t[1]))

        family = {b: pitch(j) - pitch(P.joints("quadruped")[b])
                  for b, j in P.joints("quadruped", M.motion("quadruped", "idle")["clip"][0]).items()}
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "n02Z.glb"
            subprocess.run(["blender", "-b", "--factory-startup", "-P", str(LEVEL), "--", str(out)],
                           capture_output=True, check=True)
            log = subprocess.run(["blender", "-b", "--factory-startup", "--python-expr", TURNS, "--", str(out)],
                                 capture_output=True, text=True, check=True).stdout
        line = next(ln for ln in log.splitlines() if ln.startswith("IDLE_TURNS "))
        for bone, turn in eval(line[len("IDLE_TURNS "):]).items():      # noqa: S307 - our own probe's repr
            self.assertAlmostEqual(turn, family[bone], delta=2.0, msg=bone)


if __name__ == "__main__":
    unittest.main()


MORTAR = ROOT / "tools/blender/units/hmtm.py"     # a crew on `extras` bones, keyed by the unit itself (build(keyed=))


@unittest.skipUnless(os.environ.get("SLOW") and shutil.which("blender"), "SLOW=1: Blender, ~10 s")
class KeyedByTheUnit(unittest.TestCase):
    def test_the_units_own_keying_reaches_the_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "hmtm.glb"
            run = subprocess.run(["blender", "-b", "--factory-startup", "-P", str(MORTAR), "--", str(out)],
                                 capture_output=True, text=True, check=False)
            doc = read_glb(out)
        clips = {a["name"]: a for a in doc["animations"]}
        moved = {name: {doc["nodes"][c["target"]["node"]]["name"] for c in a["channels"]} for name, a in clips.items()}
        with self.subTest("the crew's legs and the wheels are keyed in the walk"):
            self.assertLessEqual({"ld.femur.L", "ld.calf.R", "gn.femur.R", "wheel1", "wheel4"}, moved["walk"])
        with self.subTest("the attack carries the unit's own contact frame"):
            self.assertEqual(clips["attack"]["extras"]["contact"], 29)
        with self.subTest("the hands reach the shell while they hold it (IK baked to keys)"):
            miss = [float(line.split("hand_miss=")[1]) for line in run.stdout.splitlines() if line.startswith("HMTM ")]
            self.assertEqual(len(miss), 5)
            self.assertLess(max(miss), 0.15)
