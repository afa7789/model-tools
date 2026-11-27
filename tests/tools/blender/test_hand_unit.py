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


DRUID = ROOT / "tools/blender/units/e007.py"      # a standing caster, staff in the role's hold (build(dropped=))
STAFF = """
import bpy, math, sys
from mathutils import Vector
bpy.ops.import_scene.gltf(filepath=sys.argv[-1])
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
body = next(o for o in bpy.data.objects if o.type == "MESH" and o.vertex_groups.get("forearm.L"))
g = {body.vertex_groups[n].index for n in ("forearm.L", "staff.L") if body.vertex_groups.get(n)}     # staff.L: hand_unit._slid
arm.data.pose_position = "REST"
bpy.context.view_layer.update()
head = arm.matrix_world @ arm.pose.bones["forearm.L"].head
tip = max((body.matrix_world @ v.co for v in body.data.vertices if any(e.group in g and e.weight > 0.5 for e in v.groups)),
          key=lambda p: (p - head).length)
local = (arm.matrix_world @ arm.pose.bones["forearm.L"].matrix).inverted() @ tip
arm.data.pose_position = "POSE"
def at(clip, frame):
    arm.animation_data.action = bpy.data.actions[clip]
    arm.animation_data.action_slot = bpy.data.actions[clip].slots[0]
    bpy.context.scene.frame_set(frame)
    pb = arm.pose.bones["forearm.L"]
    line = (arm.matrix_world @ pb.matrix @ local) - (arm.matrix_world @ pb.head)
    return tuple(line.normalized())
last = int(bpy.data.actions["death"].frame_range[1])
def headward(frame):       # the staff line along the trunk (pelvis -> head joints; imported tails are guessed): > 0 while its head points past the shoulders
    line = Vector(at("death", frame))
    pb = arm.pose.bones
    return line.dot((arm.matrix_world.to_3x3() @ (pb["head"].head - pb["pelvis"].head)).normalized())
print("STAFF", {"idle": at("idle", 1), "death": at("death", 1), "lying": at("death", last),
                "headward": min(headward(f) for f in range(int(bpy.data.actions["death"].frame_range[0]), last + 1))})
"""


@unittest.skipUnless(os.environ.get("SLOW") and shutil.which("blender"), "SLOW=1: Blender, ~20 s")
class StandingDrop(unittest.TestCase):
    def test_a_standing_units_weapon_starts_the_death_as_carried_and_ends_lying(self):
        """The family's death starts with the arms hanging: a staff carried in the caster's hold swung level in the
        first frame and ended under the body. build(dropped=) keys the weapon arm from the carry down to the ground."""
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "e007.glb"
            subprocess.run(["blender", "-b", "--factory-startup", "-P", str(DRUID), "--", str(out)],
                           capture_output=True, check=True)
            log = subprocess.run(["blender", "-b", "--factory-startup", "--python-expr", STAFF, "--", str(out)],
                                 capture_output=True, text=True, check=True).stdout
        seen = eval(next(ln for ln in log.splitlines() if ln.startswith("STAFF "))[len("STAFF "):])     # noqa: S307 - our own probe's repr
        turn = math.degrees(math.acos(max(-1.0, min(1.0, sum(a * b for a, b in zip(seen["idle"], seen["death"]))))))
        self.assertLess(turn, 20.0, "the staff starts the death where the idle carries it")
        self.assertLess(abs(seen["lying"][2]), 0.5, "the staff ends lying (elbow to staff head within 30 degrees of the ground)")
        self.assertGreater(seen["headward"], 0.0, "the staff falls with the body, head past the shoulders: it never "
                           "turns end over end (the searched drop turned the arm 178 degrees, the crescent through the legs)")

ICE_QUEEN = ROOT / "tools/blender/units/n014.py"      # staff_aim, dropped="ground"
SLID = """
import bpy, json, struct, sys
from mathutils import Vector
path = sys.argv[-1]
bpy.ops.import_scene.gltf(filepath=path)
data = open(path, "rb").read()
contact = {a["name"]: (a.get("extras") or {}).get("contact") for a in json.loads(data[20:20 + struct.unpack("<I", data[12:16])[0]])["animations"]}
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
pb = arm.pose.bones
def play(clip, frame):
    arm.animation_data.action = bpy.data.actions[clip]
    arm.animation_data.action_slot = bpy.data.actions[clip].slots[0]
    bpy.context.scene.frame_set(frame)
def headward():            # the staff (its bone runs from the fist toward the head) along pelvis -> head
    line = (arm.matrix_world.to_3x3() @ pb["staff.R"].matrix.to_3x3() @ Vector((0, 1, 0))).normalized()
    return line.dot((arm.matrix_world.to_3x3() @ (pb["head"].head - pb["pelvis"].head)).normalized())
out = {}
play("attack", 1)
out["rest"] = pb["staff.R"].location.y
play("attack", contact["attack"])
out["shot"] = pb["staff.R"].location.y
play("idle", 1)
out["idle"] = pb["staff.R"].location.y
death = bpy.data.actions["death"].frame_range
out["headward"] = min((play("death", f), headward())[1] for f in range(int(death[0]), int(death[1]) + 1))
print("SLID", out)
"""


@unittest.skipUnless(os.environ.get("SLOW") and shutil.which("blender"), "SLOW=1: Blender, ~15 s")
class StaffSlides(unittest.TestCase):
    def test_the_staff_slides_through_the_fist_on_the_shot_and_the_dropped_staff_never_reverses(self):
        """staff_aim levels the head at the target: gripped at its middle, the staff's lower half then ran through the
        legs or stuck out behind. hand_unit._slid puts the staff on its own bone and slides it ahead through the fist
        while it is tipped (nothing at rest, nothing in the other clips). And the searched drop (dropped="ground")
        turned the arm 145 degrees on n014, the staff end over end: it now falls with the body, head past the head."""
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "n014.glb"
            subprocess.run(["blender", "-b", "--factory-startup", "-P", str(ICE_QUEEN), "--", str(out)],
                           capture_output=True, check=True)
            log = subprocess.run(["blender", "-b", "--factory-startup", "--python-expr", SLID, "--", str(out)],
                                 capture_output=True, text=True, check=True).stdout
        seen = eval(next(ln for ln in log.splitlines() if ln.startswith("SLID "))[len("SLID "):])     # noqa: S307 - our own probe's repr
        self.assertAlmostEqual(seen["rest"], 0.0, places=3)
        self.assertAlmostEqual(seen["idle"], 0.0, places=3)
        self.assertGreater(seen["shot"], 0.6, "the staff did not slide ahead through the fist on the shot")
        self.assertGreater(seen["headward"], 0.0, "the dropped staff turns end over end")


GHOUL = ROOT / "tools/blender/units/n00K.py"     # death_a, a big fist carried raised, a hook in the other hand
LIMP = """
import bpy, sys
bpy.ops.import_scene.gltf(filepath=sys.argv[-1])
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
body = next(o for o in bpy.data.objects if o.type == "MESH" and o.vertex_groups.get("forearm.L"))
names = {g.index: g.name for g in body.vertex_groups}
top = [names[max(v.groups, key=lambda e: e.weight).group] if v.groups else "" for v in body.data.vertices]
def posed(clip, frame):
    arm.animation_data.action = bpy.data.actions[clip]
    arm.animation_data.action_slot = bpy.data.actions[clip].slots[0]
    bpy.context.scene.frame_set(frame)
    ev = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [ev.matrix_world @ v.co for v in ev.data.vertices]
death = [int(f) for f in bpy.data.actions["death"].frame_range]
lying = posed("death", death[1])
arms = [c.z for c, t in zip(lying, top) if t.startswith(("arm.", "forearm."))]
rest = [c.z for c, t in zip(lying, top) if not t.startswith(("arm.", "forearm."))]
idle = posed("idle", int(bpy.data.actions["idle"].frame_range[0]))
first = posed("death", death[0])
hands = [i for i, t in enumerate(top) if t.startswith("forearm.")]
print("LIMP", {"arms": max(arms), "body": max(rest), "start": max((idle[i] - first[i]).length for i in hands)})
"""


@unittest.skipUnless(os.environ.get("SLOW") and shutil.which("blender"), "SLOW=1: Blender, ~10 s")
class LimpCorpse(unittest.TestCase):
    def test_the_arms_lie_as_the_familys_and_start_as_the_idle_carries_them(self):
        """death_a keyed each arm bone's turn from the family's hanging rest: turned from an arm modelled raised, the
        corpse kept a fist locked straight up like a pole (n00K: 2.49 m, over its 2.22 m dorsal fins). hand_unit._limp
        lays the arms as the family's lie, starting from the idle's carry."""
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "n00K.glb"
            subprocess.run(["blender", "-b", "--factory-startup", "-P", str(GHOUL), "--", str(out)],
                           capture_output=True, check=True)
            log = subprocess.run(["blender", "-b", "--factory-startup", "--python-expr", LIMP, "--", str(out)],
                                 capture_output=True, text=True, check=True).stdout
        seen = eval(next(ln for ln in log.splitlines() if ln.startswith("LIMP "))[len("LIMP "):])     # noqa: S307 - our own probe's repr
        self.assertLess(seen["arms"], seen["body"] - 0.5, "an arm stands up off the corpse")
        # the hands still move with the trunk (the reference's first death frame stands 0.27 m off the idle's): 0.54 m
        self.assertLess(seen["start"], 0.8, "the death's first frame pops the hands away from the idle's carry (was 2.32 m)")


if __name__ == "__main__":
    unittest.main()
