"""python3 -m unittest discover -s tests/tools/blender"""
import itertools
import math
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools/blender"))

import attack_gate as G  # noqa: E402
import rig_families as RF  # noqa: E402
import rig_motions as M  # noqa: E402
import rig_poses as P  # noqa: E402
import rig_retarget as RT  # noqa: E402
import rig_strike as RS  # noqa: E402

SPEAR_UP = (("L", (0.0, -1.9, 0.3)), ("R", None))       # carried upright in the left hand


def tip(family, pose, side, blade):
    """World point of a blade's tip (wrist + the blade turned by the forearm)."""
    wrist = P.joints(family, pose)[f"forearm.{side}"][1]
    frame = P.frames(family, pose)[f"forearm.{side}"]
    return [wrist[i] + sum(frame[i][k] * blade[k] for k in range(3)) for i in range(3)]


class Repose(unittest.TestCase):
    def test_a_blade_points_where_asked_and_other_bones_stay(self):
        pose = {"spine": (20, 10, -15, 0), "thigh.L": (30, 0, 0, 0)}
        blade, w = P.unit((0.2, 0.5, 0.8)), P.unit((0.3, -1.0, -0.2))
        out = P.repose("biped", pose, {"arm.R": (0, -1, 0), "forearm.R": ((blade, w), ((0, 1, 0), (0, 0, -1)))})
        frame = P.frames("biped", out)["forearm.R"]
        got = [sum(frame[i][k] * blade[k] for k in range(3)) for i in range(3)]
        self.assertLess(math.dist(got, w), 1e-6)
        self.assertEqual(out["thigh.L"][:3], (30, 0, 0))
        arm = P.joints("biped", out)["arm.R"]
        self.assertLess(math.dist(P.unit([arm[1][i] - arm[0][i] for i in range(3)]), (0, -1, 0)), 1e-6)

    def test_mirror_swaps_the_sides(self):
        for family, name, layer in (("biped", "chop", "kaykit_biped"), ("mounted", "chop", "kaykit_rider"),
                                    ("naga", "stab", "kaykit_upper"), ("centaur", "chop", "kaykit_centaur")):
            bones = RT.MAPS[layer]["bones"]
            pose = M.motion(family, name)["clip"][9]
            was, now = P.joints(family, pose), P.joints(family, RS.mirror(pose, bones))
            for bone in (b for b in bones if b.endswith("forearm.L")):
                other = was[bone[:-1] + "R"][1]
                self.assertLess(math.dist(now[bone][1], (-other[0], other[1], other[2])), 1e-6, (family, bone))


class Strikes(unittest.TestCase):
    def test_the_armed_hand_strikes_and_the_body_stands(self):
        blade = SPEAR_UP[0][1]
        for name in ("chop", "slice_horizontal", "stab", "chop_2h", "tool_hammer"):
            with self.subTest(name):
                clip = M.motion("biped", name, 24, SPEAR_UP)["clip"]
                tips = [tip("biped", p, "L", blade) for p in clip]
                self.assertGreater(max(math.dist(tips[0], t) for t in tips), 0.8 * RF.top("biped"))
                self.assertLessEqual(max(abs(p["root"][3]) for p in clip), RS.ROOT_MAX * RF.top("biped") + 1e-6)
                self.assertLess(math.dist(tips[0], tips[-1]), 0.4)        # back in the stance (the body still settles)

    def test_a_work_loop_chains_its_blows_and_the_free_arm_waits(self):
        blade = SPEAR_UP[0][1]
        clip = M.motion("biped", "tool_hammer", 24, SPEAR_UP)["clip"]
        first, last = RS.STRIKES["tool_hammer"]["contacts"][0], RS.STRIKES["tool_hammer"]["contacts"][-1]
        tips = [tip("biped", p, "L", blade) for p in clip]
        carry = tip("biped", M.motion("biped", "idle")["clip"][0], "L", blade)
        self.assertGreater(min(math.dist(carry, t) for t in tips), 0.4, "the tool went back to the carry in a work clip")
        self.assertLess(math.dist(tips[0], tips[-1]), 0.05)       # the clips play back to back: one ready pose
        wrists = [P.joints("biped", p)["forearm.R"][1] for p in clip]      # the hand that holds nothing
        self.assertLess(max(math.dist(wrists[0], w) for w in wrists), 0.15 * RF.top("biped"))

    def test_a_braced_crossbow_keeps_both_arms_as_its_role_carries_them_and_the_body_takes_the_shot(self):
        grip = (("L", (-0.22, -1.43, 0.1)), ("R", None))                    # the stock in the rear hand, across its forearm
        m = M.motion("biped", "shoot_braced", 24, grip, carry="idle_fwd")
        clip, hit = m["clip"], m["hit"]
        cock = [hit + b for b in RS.STRIKES["shoot_braced"]["cock"]]
        for i, pose in enumerate(clip):
            for bone in ("arm.L", "forearm.L") + (() if cock[0] < i < cock[3] else ("arm.R", "forearm.R")):
                self.assertLess(math.dist(P.pad(pose.get(bone, ())), P.pad(clip[0].get(bone, ()))), 1e-6, f"{bone} moves: the prod rolls")
        front = [P.joints("biped", p)["forearm.R"][1][1] for p in clip]            # the front hand, armature y (back is +)
        self.assertGreater(front[cock[1]] - front[hit], 0.1, "the front hand does not go back to span the string")
        back = [P.pad(p.get("root", ()))[3] for p in clip]
        self.assertLess(min(back[hit:hit + 2]) - back[0], -0.05 * RF.top("biped"), "the shot does not shove the body back")
        self.assertLess(abs(back[-1] - back[0]), 0.02 * RF.top("biped"))    # and it comes home

    def test_a_staff_caster_draws_the_staff_up_at_its_side_and_thrusts_its_head_level_at_the_target(self):
        """Laid level on the shoulder (round 1) a staff read as a bazooka; tipped 45 degrees forward from the chest
        (round 2) its lower half ran through the front leg and from the match camera the head landed by the feet. Now:
        drawn up upright out at its side, then the head driven out nearly level at the target's body height, turned a
        little in toward its line (hand_unit._slid slides the staff through the fist, so the butt stays short); the
        head never dips below level; the empty hand opens ahead, not out to the side."""
        staff = (0.0, -1.7, 0.3)                                            # upright in the right hand
        for family in ("naga", "biped"):
            with self.subTest(family):
                m = M.motion(family, "staff_aim", 24, (("L", None), ("R", staff)))
                clip, hit = m["clip"], m["hit"]
                js = [P.joints(family, p) for p in clip]
                wrists = [j["forearm.R"][1] for j in js]
                tips = [tip(family, p, "R", staff) for p in clip]
                line = [P.unit([t[i] - w[i] for i in range(3)]) for t, w in zip(tips, wrists)]
                upright = [math.degrees(math.acos(d[2])) for d in line]
                top = RF.top(family)
                self.assertLess(upright[hit - 2], 25.0, "the staff is not drawn up before the shot")
                self.assertGreater(wrists[hit - 2][2] - wrists[0][2], 0.2 * top, "the hand does not draw the staff up")
                self.assertGreater(js[hit - 2]["arm.R"][0][0] - wrists[hit - 2][0], 0.1 * top, "the draw is not out at its side")
                self.assertTrue(70.0 < upright[hit] < 90.0, f"the staff at the shot is {upright[hit]:.0f} degrees off upright")
                self.assertLess(line[hit][1], -0.9, "the head does not lead toward the target")
                self.assertGreater(line[hit][0], 0.05, "the head does not turn in toward the target's line")
                for i in range(len(clip)):
                    self.assertLess(upright[i], 90.0, f"sample {i}: the head dips below level (a jab at the ground)")
                self.assertGreater(tips[hit - 2][1] - tips[hit][1], 0.25 * top, "no thrust of the head on the shot")
                self.assertGreater(wrists[hit][1], js[hit]["arm.R"][0][1] - 1.2 * top, "the hand flew off")
                free = [j["forearm.L"][1] for j in js]
                self.assertGreater(free[0][1] - free[hit][1], 0.15 * top, "the empty hand does not open toward the target")
                self.assertLess(free[hit][0] - js[hit]["arm.L"][0][0], 0.2 * top, "the empty hand is flung out to the side")
                self.assertLess(math.dist(tips[0], tips[-1]), 0.1)          # back in the stance
                self.assertLess(math.dist(free[0], free[-1]), 0.1)

    def test_a_staff_caster_keeps_a_held_off_hand_and_solves_on_its_own_arm(self):
        """"open" keys only an EMPTY other hand (a book stays as the reference carries it), and "own" makes staff_aim
        (and only the strikes that ask) solve the armed arm on the unit's own arm ("limb.<side>" of hand_unit)."""
        staff, book = (0.0, -1.7, 0.3), (0.1, 0.3, 0.0)
        plain = M.motion("biped", "staff_aim", 24, (("L", None), ("R", staff)))["clip"]
        held = M.motion("biped", "staff_aim", 24, (("L", book), ("R", staff)))["clip"]
        hit = M.motion("biped", "staff_aim", 24, (("L", None), ("R", staff)))["hit"]
        self.assertGreater(math.dist(P.joints("biped", plain[hit])["forearm.L"][1], P.joints("biped", held[hit])["forearm.L"][1]), 0.1)
        bent = (0.0, 0.1, -0.5, 0.0, 0.5, 0.0)                              # an arm modelled bent ahead, as the family sees it
        for name, moves in (("staff_aim", True), ("cast_staff", True), ("chop", False)):
            with self.subTest(name):
                a = M.motion("biped", name, 24, (("L", None), ("R", staff)))["clip"]
                b = M.motion("biped", name, 24, (("L", None), ("R", staff), ("limb.R", bent)))["clip"]
                differs = any(math.dist(P.joints("biped", p)["forearm.R"][1], P.joints("biped", q)["forearm.R"][1]) > 1e-6
                              for p, q in zip(a, b))
                self.assertEqual(differs, moves)

    def test_a_faced_staff_keeps_its_roll_through_the_aim_the_shot_and_the_cast(self):
        """A staff lying nearly along the forearm (a druid's, carried tilted ahead): the elbow's place decided its roll,
        so the crook spun 70 degrees between the aim and the shot and a half turn on the way into and out of a cast.
        Measured as the roll ABOUT the staff (the staff itself now tips 35 degrees from the hold to the shot)."""
        staff = (-0.134, -1.93, -0.929)                                     # e007: in the left hand, as its family sees it
        side = P.unit(P.cross(staff, (1.0, 0.0, 0.0)))                      # where a crook on it would open

        def steps(name, grip):
            m = M.motion("biped", name, 24, grip)
            frames = [P.frames("biped", p)["forearm.L"] for p in m["clip"]]
            on = [[[sum(f[i][k] * v[k] for k in range(3)) for i in range(3)] for f in frames] for v in (side, P.unit(staff))]
            crook, line = on
            turn = []
            for c0, c1, s0, s1 in zip(crook, crook[1:], line, line[1:]):
                carried = P.unit(P.turn(s0, s1, c0))                         # the crook carried along by the staff's own tip
                turn.append(math.degrees(math.acos(max(-1.0, min(1.0, sum(a * b for a, b in zip(carried, c1)))))))
            return m.get("hit"), turn

        faced = (("L", staff), ("R", None), ("face.L", (1.0,)))
        hit, turn = steps("staff_aim", faced)
        self.assertLess(max(turn[hit - 2:hit + 1]), 15.0, "the crook turns between the aim and the shot")   # 10 as keyed today
        self.assertLess(max(turn), 30.0, "the crook spins on the way into or out of the aim")
        self.assertLess(max(steps("cast_staff", faced)[1]), 30.0, "the crook spins on the way into or out of the cast")

    def test_a_staff_cast_lifts_the_staff_upright_opens_the_free_arm_and_is_short(self):
        staff = (0.0, -1.7, 0.3)                                            # upright in the right hand
        for family in ("naga", "biped"):
            with self.subTest(family):
                clip = M.motion(family, "cast_staff", 24, (("L", None), ("R", staff)))["clip"]
                self.assertLess(len(clip), 13, "a spell clip this long swallows the attack clips after it")
                wrists = [P.joints(family, p)["forearm.R"][1] for p in clip]
                tips = [tip(family, p, "R", staff) for p in clip]
                self.assertGreater(max(w[2] for w in wrists) - wrists[0][2], 0.08 * RF.top(family), "the staff was not lifted")
                held = [P.unit([t[i] - w[i] for i in range(3)]) for t, w in zip(tips[3:8], wrists[3:8])]
                self.assertGreater(min(d[2] for d in held), 0.85, "the staff is not upright while held")
                free = [P.joints(family, p)["forearm.L"][1] for p in clip]
                self.assertGreater(max(w[2] for w in free) - free[0][2], 0.15 * RF.top(family), "the free hand did not rise")
                self.assertLess(math.dist(free[0], free[-1]), 0.1)          # back in the stance
                self.assertLess(math.dist(tips[0], tips[-1]), 0.1)

    def test_a_naga_walk_sends_a_wave_down_the_tail_and_loops(self):
        walk = M.motion("naga", "walk")
        clip = M._slither("naga", walk)["clip"]
        self.assertEqual(len(clip), len(walk["clip"]))
        ends = [[P.joints("naga", p)[bone][1] for p in clip] for bone in ("tail.3", "tail.6")]
        was = [P.joints("naga", p)["tail.3"][1] for p in walk["clip"]]      # the reference wags the tip only
        sway = [max(p[0] for p in pts) - min(p[0] for p in pts) for pts in (was, *ends)]
        self.assertGreater(sway[1], sway[0] + 0.05 * RF.top("naga"), "the tail near the body stands still")
        self.assertGreater(sway[2], sway[1], "the wave does not grow toward the tip")
        self.assertLess(math.dist(ends[1][0], ends[1][-1]), 1e-6, "the loop does not close")

    def test_a_cast_leaves_the_staff_where_it_is_carried_and_the_free_hand_rises(self):
        staff = (0.0, -1.2, 0.3)                                            # upright in the right hand
        for name in ("cast_raise", "cast_long"):
            with self.subTest(name):
                clip = M.motion("biped", name, 24, (("L", None), ("R", staff)))["clip"]
                tips = [tip("biped", p, "R", staff) for p in clip]
                wrists = [P.joints("biped", p)["forearm.R"][1] for p in clip]
                line = [P.unit([t[i] - w[i] for i in range(3)]) for t, w in zip(tips, wrists)]
                self.assertLess(max(math.dist(line[0], d) for d in line), 0.35, "the staff turned in the hand")
                free = [P.joints("biped", p)["forearm.L"][1] for p in clip]
                self.assertGreater(max(math.dist(free[0], w) for w in free), 0.5 * RF.top("biped") * 0.5)
                self.assertLess(math.dist(free[0], free[-1]), 0.1)          # back in the stance

    def test_a_bare_hand_strikes_along_the_units_own_forearm(self):
        bent = (0.0, 0.7071, 0.7071)                 # a forearm drawn 45 degrees off the family's, in its frame
        straight = M.motion("biped", "punch", 24, (("L", None), ("R", ())))
        turned = M.motion("biped", "punch", 24, (("L", None), ("R", ()), ("axis.R", bent)))
        hit = turned["hit"]
        frame = P.frames("biped", turned["clip"][hit])["forearm.R"]
        aim = [sum(frame[i][k] * bent[k] for k in range(3)) for i in range(3)]
        self.assertLess(aim[1], -0.9, "the unit's forearm does not point at the target")     # forward is -y
        self.assertLess(abs(aim[2]), 0.25)
        plain = P.frames("biped", straight["clip"][straight["hit"]])["forearm.R"]
        self.assertLess(plain[1][1], -0.9)           # without the axis the family's own forearm points ahead

    def test_a_bow_stays_up_after_it_looses(self):
        clip = M.motion("biped", "bow", 24, (("L", (0.0, -0.2, 1.0)), ("R", None)))["clip"]
        wrists = [P.joints("biped", p)["forearm.L"][1] for p in clip]
        up = sum(w[2] - wrists[0][2] > 0.3 * RF.top("biped") * 0.5 for w in wrists)
        self.assertGreaterEqual(up, len(clip) // 2, "the bow arm is raised for less than half of the clip")

    def test_a_bow_is_drawn_to_the_cheek_and_comes_down_slowly(self):
        m = M.motion("biped", "bow", 24, (("L", (0.0, -0.2, 1.0)), ("R", None)))
        drawn = P.joints("biped", m["clip"][m["hit"] - 1])
        (shoulder, _), (elbow, wrist) = drawn["arm.R"], drawn["forearm.R"]
        # forward is -y; side-on the string shoulder is behind the head, and the cheek is at the head's own line
        self.assertGreaterEqual(wrist[1], drawn["head"][0][1], "the string hand stops ahead of the cheek")
        self.assertGreater(wrist[2] - shoulder[2], 0.1, "the string hand is drawn below the cheek")
        self.assertLess((wrist[1] - elbow[1]) / math.dist(elbow, wrist), -0.8, "the string forearm does not lie along the arrow")
        rest = P.joints("biped", m["clip"][0])["forearm.L"][1][2]
        late = P.joints("biped", m["clip"][m["hit"] + 4])["forearm.L"][1][2]
        self.assertGreater(late - rest, 0.3, "the bow snaps from the aim to the carry")
        after = [P.joints("biped", p)["forearm.R"][1][1] for p in m["clip"][m["hit"] + 2:]]
        nocked = P.joints("biped", m["clip"][m["hit"] - 5])["forearm.R"][1][1]         # the hand out at the bow, before the draw
        self.assertGreater(min(after), nocked + 0.2, "the string hand goes out to the bow again after the shot (a second draw)")
        self.assertLessEqual(len(m["clip"]), m["hit"] + 9, "the clip stands on after the arms are home")

    def test_an_archer_draws_side_on_with_the_arrow_between_the_hands(self):
        """Square to the target the hands were a shoulder apart across the shot and the draw read as holding the bow
        up. Held: the bow shoulder leads, the head still looks ahead, the string hand is far behind the bow hand along
        the shot and the forearm a unit SHOWS (folded on its bone, axis.R: n023) lies on the line between the hands.
        The pull shows over several samples, the loose leaves no frame between the hold and the open hand, and both
        arms stay up through the follow-through."""
        axis = tuple(P.unit((0.02, 0.95, -0.31)))
        for name in ("bow", "bow_up"):
            m = M.motion("biped", name, 24, (("L", (0.0, 0.9, 0.4)), ("R", None), ("axis.R", axis)))
            hit = m["hit"]

            def hands(sample):
                pose = m["clip"][sample]
                js, frame = P.joints("biped", pose), P.frames("biped", pose)["forearm.R"]
                elbow, wrist = js["forearm.R"]
                shown = [sum(frame[i][k] * axis[k] for k in range(3)) for i in range(3)]
                string = [elbow[i] + math.dist(elbow, wrist) * shown[i] for i in range(3)]
                return js, string, js["forearm.L"][1], shown

            js, string, bow, shown = hands(hit - 1)
            self.assertLess(js["arm.L"][0][1], js["arm.R"][0][1] - 0.5 * math.dist(js["arm.L"][0], js["arm.R"][0]), name)
            self.assertGreater(P.frames("biped", m["clip"][hit - 1])["head"][0][0], 0.95, f"{name}: the head turns away with the torso")
            arm = math.dist(*js["arm.R"]) + math.dist(*js["forearm.R"])
            self.assertGreater(string[1] - bow[1], 1.5 * arm, f"{name}: the string hand is not drawn back from the bow hand")
            line = P.unit([bow[i] - string[i] for i in range(3)])
            self.assertGreater(sum(a * b for a, b in zip(line, shown)), math.cos(math.radians(10)), f"{name}: the arrow is off the line between the hands")
            self.assertGreater(-line[1], math.cos(math.radians(30)), f"{name}: the line between the hands is not at the target")
            head, t = js["head"][0], (js["head"][0][1] - string[1]) / (bow[1] - string[1])
            beside = head[0] - (string[0] + (bow[0] - string[0]) * t)          # the string hand is the right: -x
            self.assertGreater(beside, 0.2 * math.dist(js["arm.L"][0], js["arm.R"][0]), f"{name}: the arrow passes through the head")
            pull = [hands(i)[1][1] for i in range(hit - 5, hit)]
            self.assertTrue(all(b > a for a, b in zip(pull, pull[1:])), f"{name}: the pull is not seen sample by sample {pull}")
            self.assertLess(max(b - a for a, b in zip(pull, pull[1:])), 0.6 * (pull[-1] - pull[0]), f"{name}: the pull shows in one sample")
            for after in (hit + 1, hit + RS.FOLLOW):
                late, open_, grip, _ = hands(after)
                self.assertGreater(open_[1], string[1], f"{name}: the open hand does not stay behind the cheek")
                self.assertGreater(grip[2] - late["arm.L"][0][2], -0.1 * arm, f"{name}: the bow is down before the follow-through ends")
            first, last = (P.joints("biped", m["clip"][i]) for i in (0, -1))
            for limb in ("arm.L", "forearm.L", "arm.R", "forearm.R"):       # home on the last sample, none spent standing there
                turn = [a - b for a, b in zip(P.unit([q - p for p, q in zip(*first[limb])]), P.unit([q - p for p, q in zip(*last[limb])]))]
                self.assertLess(math.hypot(*turn), 0.05, f"{name}: {limb} does not end in the carry")
            self.assertEqual(len(m["clip"]), hit + RS.STRIKES[name]["tail"] + 1, name)
        self.assertEqual(M.WINDUP["bow"][3], 1, "a frame between the hold and the loose tilts the arrow at the sky")

    def test_a_rider_slumps_when_the_mount_dies(self):
        for family in ("mounted", "mounted_flyer", "bird_rider"):
            with self.subTest(family):
                clip = M.motion(family, "death")["clip"]
                self.assertGreater(abs(clip[-1]["rider.spine"][0] - clip[0]["rider.spine"][0]), 45.0, "the rider sits upright on a dead mount")

    def test_a_flying_mount_shot_down_ends_on_its_side_with_the_rider_out_of_the_saddle(self):
        m = M.motion("mounted_flyer", "keyed_crash")
        first, last = m["clip"][0], m["clip"][-1]
        self.assertEqual(m["kind"], "death")
        up = [row[1] for row in P.frames("mounted_flyer", last)["root"]]        # the root's own up, in armature axes
        self.assertLess(abs(up[2]), 0.2, "the mount ends upright: it reads as a landing")
        self.assertGreater(last["rider.spine"][3] - first["rider.spine"][3], 0.3, "the rider is still sat in the saddle")
        spine = P.joints("mounted_flyer", last)["rider.spine"]
        self.assertLess(abs(spine[1][2] - spine[0][2]), 0.4 * math.dist(*spine), "the rider ends sat upright")

    def test_a_flying_mount_drives_in_under_a_thrown_weapon(self):
        still = M.motion("mounted_flyer", "cast")["clip"]
        m = M.motion("mounted_flyer", "throw", 24, (("L", None), ("R", (0.0, -1.5, 0.0))))
        travel = max(abs(pose["root"][3] - m["clip"][0]["root"][3]) for pose in m["clip"])
        self.assertGreater(travel, 0.2, "the mount only hovers under the throw")
        self.assertLess(max(abs(pose["root"][3]) for pose in still), travel)

    def test_the_contact_is_held_and_registered(self):
        m = M.motion("biped", "chop", 24, SPEAR_UP)
        hit = m["hit"]
        tips = [tip("biped", p, "L", SPEAR_UP[0][1]) for p in m["clip"]]
        self.assertLessEqual(hit, RS.LEAD)                                  # the wind-up is the clip's start
        self.assertLess(math.dist(tips[hit], tips[hit + 2]), 0.45)           # a 1.9 m spear on a breathing body
        self.assertLess(tips[hit][1], -1.0)                                 # the tip is out ahead (-y)

    def test_an_attack_lands_by_the_contact_frame(self):
        for family, pick in (("biped", "keyed_overhead+cast_raise"), ("quadruped", "bite"), ("spider", "bite")):
            for slot, _, _, contacts, _ in M.clips(family, {"attack": pick}):
                if slot.startswith("attack"):
                    self.assertLessEqual(contacts[0], M.CONTACT_MAX, (family, slot))
        work = M.clips("biped", {"attack": "tool_chop"}, {"R": (0.0, 1.0, 0.0), "L": None}, 1.0, (1.0, 1.0))
        self.assertLessEqual(next(c[3][0] for c in work if c[0] == "attack"), M.CONTACT)      # a work loop: as it was

    def test_the_contact_key_of_every_strike_sits_on_the_sample_the_clip_reports(self):
        """The game times the sim's hit on the reported contact: a strike whose keys before the contact do not fit in its
        lead has them pushed late, and the blade arrives a sample after the hit (the slices did, with LEAD 4)."""
        rest = ((0.0, 0.0, -1.0), (0.0, 0.0, -1.0))
        for name, spec in RS.STRIKES.items():
            if "contacts" in spec or not spec["keys"]:
                continue
            lead = spec.get("lead", RS.LEAD)
            for keys in {id(k): k for k in (spec["keys"], spec.get("upright"), spec.get("rider")) if k}.values():
                landed = [at for at, _, _, contact in RS.track(spec, keys, (lead,), 24, rest, "R") if contact]
                self.assertEqual(landed, [lead], name)

    def test_a_strike_is_wound_up_at_its_own_pace_and_held_before_the_contact(self):
        """The game starts the clip ahead of the hit, so the wind-up is keyed to be seen: a bow is up, drawn and held for
        half a second before it looses, a throw is cocked and held, a blade is raised and held; the contact is the frame
        named by WINDUP and the clip after it is unchanged."""
        grip = {"R": (0.0, 1.0, 0.0), "L": None}
        for name, row in (("bow", M.WINDUP["bow"]), ("throw", M.WINDUP["throw"]), ("chop", M._BLADE), ("shoot_2h", M._SHOT)):
            _, poses, _, contacts, _ = next(c for c in M.clips("biped", {"attack": name}, grip, 1.0, (1.0, 1.0)) if c[0] == "attack")
            _, rise, hold, strike = row
            self.assertEqual(contacts[0], 1 + rise + hold + strike, name)
            self.assertEqual(poses[1 + rise], poses[1 + rise + hold], name)        # the wound-up pose is held
            self.assertNotEqual(poses[1 + rise], poses[contacts[0]], name)
        self.assertGreaterEqual(M.WINDUP["bow"][1] + M.WINDUP["bow"][2], 11)       # 0.46 s from the carry to the full draw

    def test_new_strikes_exist_where_the_arms_are(self):
        for family in ("biped", "harpy", "naga", "wraith"):
            for name in ("claw_rake", "staff_point", "fist_slam", "reverse_slash", "hipfire_sweep"):
                self.assertEqual(M.motion(family, name)["kind"], "attack", (family, name))
        self.assertIsNotNone(M.motion("quadruped", "claw_chop").get("hit"))

    def test_without_a_grip_the_right_hand_strikes(self):
        self.assertEqual(RS.hands(RS.STRIKES["chop"], None), (("R",), "R"))
        self.assertEqual(RS.hands(RS.STRIKES["dual_chop"], dict(SPEAR_UP))[0], ("L", "R"))
        self.assertEqual(RS.hands(RS.STRIKES["chop"], dict(SPEAR_UP))[1], "L")


SWORD = (("L", None), ("R", (0.0, 1.0, 0.0)))           # along the right forearm
STAFF = (("L", None), ("R", (0.0, -1.8, 0.0)))          # carried upright in the right hand


def blade(family, name, grip, side="R", fore=None):
    """Where the blade of a side points on the strike's contact (the sample after the registered one:
    track pushes the keys one later), armature axes."""
    m = M.motion(family, name, 24, grip, 1.0)
    held = P.unit(dict(grip)[side] or (0.0, 1.0, 0.0))
    frame = P.frames(family, m["clip"][m["hit"] + 1])[fore or f"forearm.{side}"]
    return [sum(frame[i][k] * held[k] for k in range(3)) for i in range(3)]


def apart(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, sum(p * q for p, q in zip(a, b))))))


class Silhouettes(unittest.TestCase):
    def test_the_strikes_of_a_combo_end_apart(self):
        ends = {name: blade("biped", name, SWORD) for name in ("chop", "slice_horizontal", "slice_diagonal", "stab")}
        for (a, one), (b, other) in itertools.combinations(ends.items(), 2):
            self.assertGreater(apart(one, other), 30.0, (a, b))
        self.assertLess(ends["chop"][2], -0.5)                      # a chop ends pointing down
        self.assertLess(abs(ends["slice_horizontal"][2]), 0.2)      # a flat slice level

    def test_a_staff_jabs_level_and_stays_planted_while_the_free_hand_casts(self):
        jab, cast = blade("biped", "staff_point", STAFF), blade("biped", "cast_shoot", STAFF)
        self.assertLess(abs(jab[2]), 0.3)                           # the jab: level at the target
        self.assertGreater(cast[2], 0.8)                            # the cast: the staff stays upright
        self.assertGreater(apart(jab, cast), 35.0)
        self.assertEqual(RS.hands(RS.STRIKES["cast_shoot"], dict(STAFF)), (("L",), "R"))
        m = M.motion("biped", "cast_shoot", 24, STAFF, 1.0)
        fore = P.joints("biped", m["clip"][m["hit"] + 1])["forearm.L"]
        self.assertLess((fore[1][1] - fore[0][1]) / math.dist(*fore), -0.8)     # the free hand is thrust at the target
        self.assertEqual(RS.hands(RS.STRIKES["cast_shoot"], None), (("R",), "R"))       # nothing held: the right pushes

    def test_a_bare_hand_the_grip_names_strikes(self):
        self.assertEqual(RS.hands({"hands": "one"}, {"L": (), "R": None})[1], "L")
        self.assertEqual(RS.hands({"hands": "one"}, {"L": None, "R": None})[1], "R")
        self.assertEqual(RS.hands({"hands": "one"}, {"L": (), "R": (0.0, 1.0, 0.0)})[1], "R")

    def test_a_carried_bow_holds_its_aim_through_the_loose(self):
        """The stave rocked 28 degrees on the release for three samples: a bow flicking down and up inside the hold."""
        for name in ("keys", "upright"):
            keys = {at: P.unit(blade) for at, _, blade in RS.STRIKES["bow"][name]}
            turn = math.degrees(math.acos(min(1.0, sum(a * b for a, b in zip(keys[-1], keys[0])))))
            self.assertLessEqual(turn, RS.KICK_MAX, f"bow {name}: the stave kicks {turn:.0f} degrees on the loose")
            self.assertEqual(keys[2], keys[-1], f"bow {name}: the stave does not come back on its aim")

    def test_a_bow_no_hand_carries_stays_on_a_hanging_arm(self):
        m = M.motion("biped", "bow", 24, (("L", ()), ("R", None)), 1.0)
        head, tail = P.joints("biped", m["clip"][m["hit"] + 1])["arm.L"]
        self.assertLess((tail[2] - head[2]) / math.dist(head, tail), -0.7)      # the upper arm (and the bow on it) hangs
        fore = P.joints("biped", m["clip"][m["hit"] + 1])["forearm.L"]
        self.assertLess((fore[1][1] - fore[0][1]) / math.dist(*fore), -0.8)     # the forearm points at the target

    def test_a_bow_shot_high_cants_the_stave_and_kicks_on_the_release(self):
        m = M.motion("biped", "bow_up", 24, (("L", ()), ("R", None)), 1.0)

        def forward(sample):        # how far the upper arm (and the bow on it) swings forward, 0 hanging .. 1 level
            head, tail = P.joints("biped", m["clip"][sample])["arm.L"]
            return (head[1] - tail[1]) / math.dist(head, tail)
        aimed, loosed = forward(m["hit"] - 1), forward(m["hit"])
        self.assertGreater(aimed, forward(0) + 0.1)         # out of the body's outline
        self.assertLess(aimed, 0.6)                         # and far from level: a levelled stave is a lance
        self.assertGreater(loosed, aimed + 0.05)            # the release kicks it on
        self.assertLess(forward(m["hit"] + 6), loosed)      # the kick is over: the bow is back on its aim, still up
        self.assertLess(forward(len(m["clip"]) - 1), aimed)     # and down again by the end of the clip

    def test_a_gun_on_the_body_is_panned_by_the_torso(self):
        yaw = [P.pad(p.get("spine", ()))[1] for p in M.motion("biped", "hipfire_sweep", 24, None, 1.0)["clip"]]
        self.assertGreater(max(yaw) - min(yaw), 55.0)

    def test_the_free_arm_waits_while_the_other_throws(self):
        clip = M.motion("biped", "throw", 24, SWORD, 1.0)["clip"]
        idle = M.motion("biped", "idle")["clip"][0]
        for pose in clip:
            self.assertEqual(P.pad(pose["arm.L"]), P.pad(idle.get("arm.L", ())))

    def test_an_arm_the_grip_holds_still_waits_and_never_strikes(self):
        grip = (("L", ()), ("R", RS.STILL))
        self.assertEqual(RS.hands({"hands": "one"}, dict(grip))[1], "L")
        clip = M.motion("biped", "chop", 24, grip, 1.0)["clip"]
        idle = M.motion("biped", "idle")["clip"][0]
        self.assertTrue(all(P.pad(pose["arm.R"]) == P.pad(idle.get("arm.R", ())) for pose in clip))
        reach = [P.joints("biped", pose)["forearm.L"][1][2] for pose in clip]
        self.assertGreater(max(reach) - min(reach), 0.5)            # the left one chops

    def test_a_riders_cuts_come_down_ahead_from_two_wind_ups_and_never_point_back(self):
        grip = (("L", None), ("R", (0.0, 1.0, 0.0)))
        wound = {}
        for name in ("slice", "chop"):                      # the figure faces -y
            m = M.motion("mounted", name, 24, grip, 1.0)
            lines = [[row[1] for row in P.frames("mounted", pose)["rider.forearm.R"]] for pose in m["clip"]]
            self.assertLess(max(line[1] for line in lines), 0.35, f"{name}: the blade points behind the rider")
            down = blade("mounted", name, grip, fore="rider.forearm.R")
            self.assertLess(down[1], -0.7, f"{name}: the cut does not end ahead")
            self.assertLess(down[2], -0.2, f"{name}: the cut does not come down")
            wound[name] = lines[m["hit"] - 2]
        self.assertGreater(apart(wound["slice"], wound["chop"]), 35.0, "the two cuts are wound up alike")
        self.assertLess(wound["slice"][0], -0.6, "the slice is not wound up out at the weapon's side")
        self.assertGreater(wound["chop"][2], 0.8, "the chop is not wound up overhead")

    def test_a_riders_strike_is_solved_on_the_arm_the_unit_models(self):
        # an arm modelled raised with the weapon ahead (the family's hangs): upper arm out and down, forearm up and ahead
        own = (-0.40, 0.31, 0.10, 0.07, -0.36, -0.44)
        held = (-0.13, -0.31, -1.46)
        grip = (("L", None), ("R", held), ("own.R", own))
        limb = ("rider.arm.R", "rider.forearm.R")
        for name, keys in (("chop", RS._RIDER_CHOP), ("slice", RS._RIDER_SWEEP), ("wide_swing", M._RIDER_WIDE)):
            m = M.motion("mounted", name, 24, grip, 1.0)
            pose = m["clip"][m["hit"] + 1]
            shoulder, upper, fore, _, frame = RS._limb("mounted", pose, limb)
            wrist = RS._own_wrist("mounted", pose, limb, own)
            hand, weapon = next((h, w) for at, h, w in keys if at == 0)
            want = [shoulder[i] + c * (upper + fore) for i, c in enumerate(RS._world("R", hand))]
            self.assertLess(math.dist(wrist, want), 0.12 * (upper + fore), f"{name}: the unit's wrist is not where the key puts it")
            line = [sum(frame[i][k] * c for k, c in enumerate(P.unit(held))) for i in range(3)]
            self.assertLess(apart(line, P.unit(RS._world("R", weapon))), 12.0, f"{name}: the blade does not point as keyed")       # the mount lunges under it
            for bone in limb:                                   # as carried: the unit's rest
                for end in (m["clip"][0], m["clip"][-1]):
                    self.assertLess(max(abs(c) for c in P.pad(end[bone])[:3]), 6.0, f"{name}: {bone} does not start and end as carried")

    def test_a_standing_units_strike_is_solved_on_its_own_arm_when_it_asks(self):
        # u007 (hand_unit.build(own_arm=True)): a bare fist modelled raised ahead to hold a weight on a rope; solved on
        # the family's hanging arm and re-keyed as turns, the chop's wind-up put this wrist behind the shoulder
        own = (-0.26, 0.16, -0.46, 0.12, -0.44, -0.54)
        axis = (0.17, -0.62, -0.76)
        limb = ("arm.R", "forearm.R")
        drift = {}
        for name, keys in (("chop", RS._CHOP), ("slice_horizontal", RS._SLICE)):
            for asked in (True, False):
                grip = (("L", None), ("R", ()), ("axis.R", axis)) + ((("own.R", own),) if asked else ())
                m = M.motion("biped", name, 24, grip, 1.0)
                for at in (-2, 0):
                    pose = m["clip"][m["hit"] + (at or 1)]
                    shoulder, upper, fore, _, _ = RS._limb("biped", pose, limb)
                    wrist = RS._own_wrist("biped", pose, limb, own)
                    hand = next(h for k, h, _ in keys if k == at)
                    want = [shoulder[i] + c * (upper + fore) for i, c in enumerate(RS._world("R", hand))]
                    drift[name, asked, at] = math.dist(wrist, want) / (upper + fore)
                    if asked:
                        self.assertLess(drift[name, asked, at], 0.15, f"{name} {at}: the unit's wrist is not where the key puts it")
        self.assertGreater(drift["chop", False, -2], 0.4)       # what the opt-in is for

    def test_an_armed_rider_casts_with_the_weapon_lifted_upright_and_the_clip_is_short(self):
        grip = (("L", None), ("R", (0.0, 1.0, 0.0)))
        clip = M.motion("mounted", "cast_staff", 24, grip, 1.0)["clip"]
        self.assertLess(len(clip), 13, "a spell clip this long swallows the attack clips after it")
        up = [[row[1] for row in P.frames("mounted", pose)["rider.forearm.R"]][2] for pose in clip]
        self.assertGreater(max(up), 0.9, "the weapon is not lifted upright")

    def test_a_riders_lance_is_one_handed_and_so_solved_on_the_arm_the_unit_models(self):
        # two-handed ("two"), rig_strike.arms drops the rider's "own" arm and sends the rein/shield hand to the shaft:
        # a lance modelled raised ended upright through its rider's helmet in the wind-up (o00B)
        strike = M._strike(M.REF_MOTIONS["mounted"]["lance"][2], "lance")[0]
        self.assertEqual(RS.STRIKES[strike]["hands"], "one")
        self.assertIn("rider", RS.STRIKES[strike])

    def test_a_riders_lance_is_couched_and_thrust_level_and_forward(self):
        for at, (hand, blade) in ((k[0], k[1:]) for k in RS._LANCE):
            self.assertGreater(blade[1], 0.9, f"{at}: the tip is not at the target")
            self.assertGreater(blade[2], -0.35, f"{at}: the lance stabs down at the ground beside the mount")
            self.assertLess(hand[2], 0.0, f"{at}: raised over the shoulder it reads as a club")
            self.assertGreater(hand[0], 0.25, f"{at}: not on the weapon's side of the mount's head")
        self.assertLess(RS._LANCE[0][1][1], -0.2)        # drawn back first
        self.assertGreater(RS._LANCE[2][1][1], 0.9)      # then out at full reach

    def test_a_kodo_lumbers_and_its_rider_strikes_wide_of_its_head(self):
        def swing(clip, bone, axis):
            return max(P.pad(p[bone])[axis] for p in clip) - min(P.pad(p[bone])[axis] for p in clip)
        walks = {role: list(dict((s, k) for s, k, *_ in M.clips("mounted", {"idle": f"idle_{role}", "walk": f"walk_{role}"}))["walk"].values())
                 for role in ("rider", "kodo")}
        self.assertLess(swing(walks["rider"], "root", 2), 0.5)       # a horse does not roll
        self.assertGreater(swing(walks["kodo"], "root", 2), 12.0, "the body does not roll")
        self.assertGreater(swing(walks["kodo"], "root", 1), 10.0, "the front does not sway")
        self.assertGreater(swing(walks["kodo"], "head", 1), 20.0, "the head does not swing")
        self.assertGreater(swing(walks["kodo"], "leg1.upper", 0), 1.4 * swing(walks["rider"], "leg1.upper", 0), "the stride is a horse's")
        hoof = [min(j[1][2] for n, j in P.joints("mounted", p).items() if n.startswith("leg")) for p in walks["kodo"]]
        self.assertLess(max(hoof) - min(hoof), 0.005, "the lowest hoof leaves the floor")
        grip = (("L", None), ("R", (0.0, 1.0, 0.0)))
        out = {}
        for role in ("rider", "kodo"):
            m = M.motion("mounted", "chop", 24, grip, 1.0, 1.0, f"idle_{role}")
            wrist = [P.joints("mounted", pose)["rider.forearm.R"][1] for pose in m["clip"]]
            out[role] = min(w[0] for w in wrist), max(abs(w[0]) for w in wrist)
        self.assertGreater(out["kodo"][1], out["rider"][1] + 0.05, "the blow lands no further out than a horseman's")

    def test_a_riders_strike_starts_and_ends_with_the_arms_as_the_unit_carries_them(self):
        grip = (("L", None), ("R", (0.0, 1.0, 0.0)))
        for name in ("chop", "wide_swing", "cast"):         # the rider role holds the arms at rest in the idle and the walk
            clip = M.motion("mounted", name, 24, grip, 1.0)["clip"]
            for pose, bone in itertools.product((clip[0], clip[-1]), ("rider.arm.R", "rider.forearm.R")):
                self.assertLess(max(abs(c) for c in P.pad(pose[bone])[:3]), 10.0, (name, bone))

    def test_a_role_bipeds_strike_starts_and_ends_with_the_arms_as_its_role_holds_them(self):
        grip = (("L", None), ("R", (0.0, 1.0, 0.0)))
        for carry, bones in (("idle_fwd", ("arm.L", "forearm.L", "arm.R", "forearm.R")), ("idle_shoulder", ("arm.R", "forearm.R"))):
            held = M.motion("biped", carry, 24, grip)["clip"][0]
            for name in ("chop", "wide_swing", "shoot_2h", "cast_raise"):
                clip = M.motion("biped", name, 24, grip, 1.0, 1.0, carry)["clip"]
                for pose, bone in itertools.product((clip[0], clip[-1]), bones):
                    if name == "shoot_2h" and bone.endswith(".L"):
                        continue                            # a two-handed grip: the other hand goes to the shaft
                    off = max(abs(a - b) for a, b in zip(P.pad(pose[bone])[:3], P.pad(held[bone])[:3]))
                    self.assertLess(off, 13.0, (carry, name, bone))    # a chop's first sample is already winding up
        free = M.motion("biped", "chop", 24, grip, 1.0)["clip"][0]          # no role: the family's idle arm, as before
        self.assertGreater(max(abs(c) for c in P.pad(free["arm.R"])[:3]), 10.0)

    def test_a_standing_idle_breathes_and_a_mount_nods_with_the_feet_still(self):
        for family, idle, torso, legs in (("biped", "idle_fwd", "spine", ("thigh.L", "shin.R", "root")),
                                          ("biped", "idle", "spine", ("thigh.L", "shin.R", "root")),
                                          ("mounted", "idle_rider", "rider.spine", ("leg1.upper", "leg3.lower", "root"))):
            base = M.motion(family, idle)
            poses = dict((slot, keys) for slot, keys, *_ in M.clips(family, {"idle": idle}))["idle"]
            frames = sorted(poses)
            self.assertGreater(frames[-1] - frames[0], 1.5 * base["frames"], (family, idle))     # one breath: two loops
            pitch = [P.pad(poses[f][torso])[0] for f in frames]
            self.assertGreater(max(pitch) - min(pitch), 3.5, (family, idle))                    # reads at match scale
            self.assertEqual(P.pad(poses[frames[0]][torso]), P.pad(base["clip"][0][torso]))     # strikes start from it
            for bone in legs:                                                                   # the feet do not slide
                for i, f in enumerate(frames):
                    want = P.pad(base["clip"][round(i * (len(base["clip"]) - 1) * 2 / len(frames)) % (len(base["clip"]) - 1)][bone])
                    self.assertLess(max(abs(a - b) for a, b in zip(P.pad(poses[f][bone]), want)), 4.0, (family, bone))
        nod = [P.pad(pose["head"])[0] for pose in poses.values()]                               # the mount's own head
        self.assertGreater(max(nod) - min(nod), 8.0)
        drake = dict((slot, keys) for slot, keys, *_ in M.clips("drake"))["idle"]               # a flyer already beats its wings
        self.assertLessEqual(max(drake) - min(drake), M.motion("drake", M.DEFAULTS["drake"]["idle"])["frames"] + 1)

    def test_a_riders_wide_swing_never_takes_the_hand_behind_the_shoulder(self):
        clip = M.motion("mounted", "wide_swing", 24, (("L", None), ("R", (0.0, 1.0, 0.0))), 1.0)["clip"]
        for pose in clip:                                   # the figure faces -y
            joints = P.joints("mounted", pose)
            self.assertLess(joints["rider.forearm.R"][1][1] - joints["rider.arm.R"][0][1], 0.05)

    def test_a_riders_wide_swing_is_wound_up_raised_ahead_and_barely_turns_what_is_on_his_back(self):
        m = M.motion("mounted", "wide_swing", 24, (("L", None), ("R", (0.0, 1.0, 0.0))), 1.0)
        wound = [row[1] for row in P.frames("mounted", m["clip"][m["hit"] - 2])["rider.forearm.R"]]
        self.assertLess(wound[1], -0.3, "the blade is not ahead at the wind-up")       # the figure faces -y
        self.assertGreater(wound[2], 0.3, "the blade is not raised at the wind-up")
        yaw = [P.pad(pose["rider.spine"])[1] for pose in m["clip"]]
        self.assertLess(max(abs(y) for y in yaw), 20.0, "the rider's trunk (and a banner on his back) whips round")
        self.assertLess(max(abs(b - a) for a, b in zip(yaw, yaw[1:])), 15.0, "the trunk turns in one sample (a pop)")
        biped = M.motion("biped", "wide_swing", 24, (("L", None), ("R", (0.0, 1.0, 0.0))), 1.0)["clip"]
        self.assertGreater(max(abs(P.pad(pose["spine"])[1]) for pose in biped), 35.0)   # a figure on its feet still twists

    def test_a_mount_walks_with_a_wide_stride_a_rising_body_and_a_rider_that_sits_it_out(self):
        base = M.motion("mounted", "walk")["clip"]
        walk = dict((slot, keys) for slot, keys, *_ in M.clips("mounted", {"walk": "walk_rider"}))["walk"]
        poses = [walk[f] for f in sorted(walk)]

        def swing(clip, bone, axis=0):
            return max(P.pad(p[bone])[axis] for p in clip) - min(P.pad(p[bone])[axis] for p in clip)
        self.assertGreater(swing(poses, "leg1.upper"), 1.2 * swing(base, "leg1.upper"), "the stride is the reference's")
        self.assertGreater(swing(poses, "head"), 15.0, "the mount's head does not nod")
        self.assertGreater(swing(poses, "tail.1", 2), 20.0, "the tail does not swish")
        seat = [P.joints("mounted", p)["rider.spine"][0][2] for p in poses]
        self.assertGreater(max(seat) - min(seat), 0.05 * RF.top("mounted"), "the body does not rise and fall")
        hoof = [min(j[1][2] for n, j in P.joints("mounted", p).items() if n.startswith("leg")) for p in poses]
        self.assertLess(max(hoof) - min(hoof), 0.005, "the lowest hoof leaves the floor")
        trunk = [P.joints("mounted", p)["rider.spine"] for p in poses]
        lean = [math.degrees(math.atan2(t[1] - h[1], t[2] - h[2])) for h, t in trunk]
        self.assertLess(max(lean) - min(lean), 8.0, "the rider (and what he carries) is thrown about")
        for family, slot in (("mounted_flyer", "walk"), ("quadruped", "walk")):     # only a rider's mount on legs
            got = dict((s, k) for s, k, *_ in M.clips(family))[slot]
            ref = M.motion(family, M.DEFAULTS[family][slot])["clip"]
            self.assertEqual(P.pad(got[sorted(got)[3]]["root"]), P.pad(ref[3]["root"]), family)

    def test_a_sidearm_throw_never_takes_the_hand_behind_the_shoulder(self):
        for family in ("biped", "harpy"):                   # the figure faces -y
            clip = M.motion(family, "throw_side", 24, (("L", None), ("R", (0.0, 1.0, 0.0))), 1.0)["clip"]
            back = [P.joints(family, p)["forearm.R"][1][1] - P.joints(family, p)["arm.R"][0][1] for p in clip]
            self.assertLess(max(back), back[0] + 1e-6, family)              # never further back than the arm hangs
            reach = [P.joints(family, p)["forearm.R"][1][1] for p in clip]
            self.assertGreater(max(reach) - min(reach), 0.4, family)        # and the hand does go out at the target

    def test_an_overarm_throw_cocks_over_the_shoulder_not_behind_it(self):
        for family in ("biped", "harpy", "centaur", "wraith"):      # the figure faces -y: behind is +y
            clip = M.motion(family, "throw", 24, (("L", None), ("R", (0.0, 1.0, 0.0))), 1.0)["clip"]
            joints = [P.joints(family, p) for p in clip]
            back = [j["forearm.R"][1][1] - j["arm.R"][0][1] for j in joints]
            self.assertLess(max(back), max(back[0], 0.0) + 0.05, family)    # the wrist: never behind the shoulder
            cocked = max(joints, key=lambda j: j["forearm.R"][1][2])       # the wind-up: the hand at its highest
            self.assertGreater(cocked["forearm.R"][1][2], cocked["arm.R"][0][2], family)   # above the shoulder
            reach = [j["forearm.R"][1][1] for j in joints]
            self.assertGreater(max(reach) - min(reach), 0.4, family)        # and the hand does go out at the target

    def test_a_throw_passes_ahead_with_the_weapon_before_it_lets_go(self):
        """The sample before the release has the hand ahead of the shoulder and the weapon tipped at the target (from
        the cocked pose straight to the release the weapon went up and vanished), and the release is at full stretch."""
        blade = (0.0, 1.0, 0.0)
        m = M.motion("biped", "throw", 24, (("L", None), ("R", blade)), 1.0)
        clip, hit = m["clip"], m["hit"]
        before, at = (P.joints("biped", clip[i]) for i in (hit - 1, hit))
        ahead = before["arm.R"][0][1] - before["forearm.R"][1][1]
        self.assertGreater(ahead, 0.3 * RF.top("biped") * 0.25, "the hand is not ahead before the release")
        pointing = P.unit([t - w for t, w in zip(tip("biped", clip[hit - 1], "R", blade), before["forearm.R"][1])])
        self.assertLess(pointing[1], -0.4, "the weapon does not point at the target before the release")
        out = at["arm.R"][0][1] - at["forearm.R"][1][1]
        self.assertGreater(out, ahead, "the release is not further out than the whip")

    def test_a_cast_raises_the_free_hand_up_and_out_to_its_side(self):
        """Read from the high camera a hand raised ahead of the face moved toward the camera: the cast's hand goes up
        AND out to its own side; with both hands full the main one hoists its weapon over the shoulder."""
        for grip, side in (((("L", None), ("R", (0.0, -1.2, 0.3))), "L"), ((("L", (0.0, 1.0, 0.0)), ("R", (0.0, 1.0, 0.0))), "R")):
            with self.subTest(side=side):
                m = M.motion("biped", "cast_raise", 24, grip)
                pose = P.joints("biped", m["clip"][m["hit"]])
                shoulder, wrist = pose[f"arm.{side}"][0], pose[f"forearm.{side}"][1]
                out = (wrist[0] - shoulder[0]) * (1 if side == "L" else -1)
                self.assertGreater(wrist[2], shoulder[2], "the hand is not over the shoulder")
                self.assertGreater(out, 0.15, "the hand is not out at its side")

    def test_a_drakes_claw_is_not_its_breath(self):
        """The drake's spell (claw) mantles the wings OUT where the breath sweeps them back, and rakes the fore claws."""
        claw, breath = (M.motion("drake", n) for n in ("claw", "breath"))
        hit = M._LUNGE_HIT

        def wing_back(pose):
            j = P.joints("drake", pose)["wing1.lower"]
            return j[1][1] - j[0][1]
        self.assertLess(wing_back(claw["clip"][hit]), wing_back(breath["clip"][hit]) - 0.2)
        paws = [P.joints("drake", claw["clip"][i])["leg1.lower"][1][1] for i in (0, hit)]
        self.assertLess(paws[1], paws[0] - 0.2, "the fore claw does not reach out ahead")



def ring(start, turn, radius, frames=16, z=1.0):
    """A point carried `turn` degrees round the vertical axis, level, from `start` (0 ahead: -y)."""
    angles = [math.radians(start + turn * i / (frames - 1)) for i in range(frames)]
    return [(radius * math.sin(a), -radius * math.cos(a), z) for a in angles]


class Gate(unittest.TestCase):
    def grade(self, tips):
        still = [(0.0, 0.0, 0.0)] * len(tips)
        return G.grade({"tip": tips}, {"tip": tips}, still, [(0.0, 0.0, 1.0)] * len(tips), 1.0)

    def test_a_held_thrust_passes_and_a_flick_fails(self):
        out = [(0.0, -0.1 * min(i, 6), 1.0) for i in range(12)]
        flick = [(0.0, -0.2 * (i if i <= 6 else 12 - i), 1.0) for i in range(13)]
        self.assertEqual(self.grade(out)["fails"], [])
        self.assertTrue(self.grade(flick)["fails"])

    def test_a_swing_backward_is_no_strike(self):
        back = [(0.0, 0.1 * min(i, 8) - 1.0, 1.0) for i in range(12)]
        self.assertLess(self.grade(back)["strike"], 0.3)

    def test_a_torn_mesh_fails_whatever_the_clip(self):
        fine = {"strike": 1.0, "line": 1.0, "arm": 1.0, "root": 0.0, "torso": 0.0, "move": 1.0}
        self.assertEqual(G.fails({**fine, "gap": 0.02, "ribbon": 3.0}), [])
        fine["sweep"] = 360.0
        for kind in ("melee", "ranged", "body", "spin"):
            self.assertEqual(G.fails({**fine, "gap": 0.02, "ribbon": 3.0}, kind), [], kind)
            self.assertTrue(G.fails({**fine, "gap": G.GAP + 0.01, "ribbon": 0.0}, kind), kind)
            self.assertTrue(G.fails({**fine, "gap": 0.0, "ribbon": G.RIBBON + 1}, kind), kind)

    def ridden(self, name, lunge, kind="melee"):
        """A held thrust of `name` while the root drives `lunge` body heights forward with it."""
        frames = 12
        root = [(0.0, -lunge * min(i, 6) / 6, 0.0) for i in range(frames)]
        tips = [(0.0, r[1] - 0.1 * min(i, 6), 1.0) for i, r in enumerate(root)]
        limb = [(0.0, -0.1 * min(i, 6), 1.0) for i in range(frames)]
        return G.grade({name: tips}, {name: limb}, root, [(0.0, 0.0, 1.0)] * frames, 1.0, kind=kind)

    def test_a_riders_strike_is_judged_on_a_mount_that_lunges(self):
        rider, foot = self.ridden("rider.forearm.R:tip", 0.36), self.ridden("forearm.R:tip", 0.36)
        self.assertEqual(rider["fails"], [])
        self.assertAlmostEqual(rider["strike"], 0.6)        # measured from the mount, not from the ground
        self.assertEqual(foot["fails"], [f"root 0.36 > {G.ROOT}"])
        self.assertEqual((foot["strike"], foot["root"]), (rider["strike"], rider["root"]))
        self.assertEqual(self.ridden("rider.forearm.R:tip", 0.7)["fails"], [f"root 0.70 > {G.LEAP}"])

    def test_a_mount_does_not_excuse_a_spin(self):
        m = {"strike": 1.0, "line": 1.0, "arm": 1.0, "root": 0.36, "torso": 0.0, "move": 1.0, "sweep": 360.0,
             "mounted": True}
        self.assertEqual(G.fails(m, "spin"), [f"root 0.36 > {G.ROOT}"])
        self.assertEqual(G.fails(m), [])
        self.assertEqual(G.fails({**m, "mounted": False}), [f"root 0.36 > {G.ROOT}"])

    def test_a_body_without_a_striking_limb_strikes_with_its_foremost_point(self):
        tail = (0.0, -0.2, 1.2)
        self.assertEqual(G.foremost([(0.3, 0.1, 1.0), (0.0, -0.9, 1.1), (0.0, 0.4, 2.0)], tail), (0.0, -0.9, 1.1))
        self.assertEqual(G.foremost([], tail), tail)
        self.assertEqual(G.foremost([(0.0, 0.5, 1.0)], tail), tail)      # nothing ahead of the bone's own tail

    def spin(self, tips, root=None):
        frames = len(next(iter(tips.values())))
        root = root or [(0.0, 0.0, 0.0)] * frames
        return G.grade(tips, tips, root, [(0.0, 0.0, 1.0)] * frames, 1.0, kind="spin")

    def test_only_a_spin_clip_is_judged_by_its_sweep(self):
        self.assertEqual(G.kind_of("spin_2h"), "spin")
        for clip, kind in (("chop_2h", "melee"), ("slice_2h", "melee"), ("spit", "ranged"), ("strike", "body"), ("", "melee")):
            self.assertEqual(G.kind_of(clip), kind, clip)

    def test_a_rider_spell_only_has_to_show(self):
        self.assertEqual(G.kind_of("mount_cast"), "ranged")      # h016: the rider casts, nothing is struck
        self.assertEqual(G.kind_of("mount_kick"), "body")

    def test_a_level_turn_with_the_weapon_out_passes_wherever_it_ends(self):
        for end in (360.0, 300.0, -360.0):                  # a blade that comes to rest behind the root still spun
            got = self.spin({"tip": ring(-150.0, end, 0.5)})
            self.assertEqual(got["fails"], [], end)
            self.assertAlmostEqual(got["sweep"], abs(end), delta=1.0)
            self.assertEqual(got["sweeper"], "tip")

    def test_a_clip_that_does_not_turn_is_no_spin(self):
        still = [(0.0, -0.5, 1.0)] * 20
        half = ring(-90.0, 180.0, 0.5, 8)
        self.assertTrue(self.spin({"tip": still})["fails"])                     # an idle
        self.assertTrue(self.spin({"tip": half + half[::-1]})["fails"])         # half a turn there and back
        self.assertTrue(self.spin({"tip": ring(0.0, 200.0, 0.5)})["fails"])     # a wide slice

    def test_a_chop_from_the_shoulder_is_no_spin(self):
        # over the top in one frame (behind and high -> ahead and low), a still hold, then the blade is
        # carried round the side back up to the shoulder: 390 degrees one way seen from above, none of it level
        chop = [(0.05, 0.45, 1.1)] * 3 + [(0.35, -0.42, 0.1)] * 5
        back = [(p[0], p[1], 0.1 + 0.9 * i / 11) for i, p in enumerate(ring(40.0, -245.0, 0.5, 12))]
        got = self.spin({"tip": chop + back})
        self.assertTrue(got["fails"])
        self.assertLess(got["sweep"], 200.0)

    def test_a_body_that_turns_with_the_weapon_tucked_is_no_spin(self):
        got = self.spin({"tip": ring(0.0, 360.0, 0.15), "head:tip": ring(0.0, 360.0, 0.35)})    # a plume is no blade
        self.assertTrue(got["fails"])
        self.assertEqual(self.spin({"tip": ring(0.0, 360.0, G.REACH + 0.02)})["fails"], [])

    def test_a_spin_stays_on_the_spot(self):
        tips = ring(0.0, 360.0, 0.5)
        root = [(0.0, -0.02 * i, 0.0) for i in range(len(tips))]
        carried = [(p[0], p[1] + r[1], p[2]) for p, r in zip(tips, root)]
        self.assertEqual([f.split()[0] for f in self.spin({"tip": carried}, root)["fails"]], ["root"])

    def test_the_other_kinds_ignore_the_sweep(self):
        tips = {"tip": ring(0.0, 360.0, 0.5)}
        self.assertNotIn("sweep", self.grade(tips["tip"]))
        self.assertNotIn("sweep", G.line("attack", self.grade(tips["tip"])))
        self.assertIn("sweep 360 deg (tip)", G.line("attack", self.spin(tips)))

    def test_a_softer_strike_travels_less(self):
        def far(soft):
            clip = M.motion("biped", "chop", 24, SPEAR_UP, soft)["clip"]
            tips = [tip("biped", p, "L", SPEAR_UP[0][1]) for p in clip]
            return max(math.dist(tips[0], t) for t in tips)
        self.assertLess(far(0.55), 0.9 * far(1.0))

    def test_the_reference_chop_passes_with_its_blade_and_not_bare(self):
        self.assertEqual(G.grade_ref("kk_melee", "Melee_1H_Attack_Chop", 0.5)["fails"], [])
        self.assertTrue(G.grade_ref("kk_melee", "Melee_1H_Attack_Chop")["fails"])

    def test_harpy_death_stops_flapping_and_idle_calmer_than_walk(self):
        """Harpy death_a must not layer Dragon_Flying (dead wings jabbed the floor and floated the corpse);
        idle wing beat must be calmer than walk; cast_staff must exist on harpy."""
        death = M.motion("harpy", "death_a", 24)["clip"]
        for bone in ("wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower"):
            span = max(abs(P.pad(p.get(bone, ()))[c]) for p in death for c in range(3))
            self.assertLess(span, 1e-6, (bone, span))
        clips = {slot: poses for slot, poses, *_ in M.clips("harpy")}
        idle_z = max(abs(P.pad(p.get("wing1.upper", ()))[2]) for p in clips["idle"].values())
        walk_z = max(abs(P.pad(p.get("wing1.upper", ()))[2]) for p in clips["walk"].values())
        self.assertGreater(idle_z, 5.0)
        self.assertLess(idle_z, walk_z * 0.7)
        self.assertEqual(M.motion("harpy", "cast_staff")["kind"], "spell")

    def test_work_tools_strike_forward_and_sidearm_whips_ahead(self):
        """tool_pickaxe strikes forward-down ahead (not straight down into the feet), tool_chop wind-up stays
        angled forward (not 60 deg sideways), and throw_side sweeps ahead before release."""
        b = (0.0, 1.0, 0.0)
        grip = (("L", None), ("R", b))
        pick = M.motion("biped", "tool_pickaxe", 24, grip, 1.0)["clip"]
        hit_p = RS.STRIKES["tool_pickaxe"]["contacts"][0]
        pdir = P.unit([t - w for t, w in zip(tip("biped", pick[hit_p], "R", b), P.joints("biped", pick[hit_p])["forearm.R"][1])])
        self.assertLess(pdir[1], -0.75, f"tool_pickaxe not forward: {pdir}")
        self.assertGreater(pdir[2], -0.65, f"tool_pickaxe too steep down: {pdir}")
        chop = M.motion("biped", "tool_chop", 24, grip, 1.0)["clip"]
        wu = RS.STRIKES["tool_chop"]["contacts"][0] - 1
        cdir = P.unit([t - w for t, w in zip(tip("biped", chop[wu], "R", b), P.joints("biped", chop[wu])["forearm.R"][1])])
        self.assertLess(cdir[1], -0.6, f"tool_chop wind-up too sideways: {cdir}")
        side = M.motion("harpy", "throw_side", 24, grip, 1.0)
        whip = P.joints("harpy", side["clip"][side["hit"] - 1])
        self.assertGreater(whip["arm.R"][0][1] - whip["forearm.R"][1][1], 0.25, "throw_side does not whip ahead")

    def test_shoot_2h_dart_and_slice_diagonal_stay_forward_and_controlled(self):
        """shoot_2h uses own-arm solve with controlled recoil (not 45 deg overhead snap), dart cocks out ahead of
        the shoulder and pushes forward before release, and slice_diagonal finishes ahead at mid height."""
        b = (0.0, 1.0, 0.0)
        grip = (("L", None), ("R", b))
        s2 = M.motion("biped", "shoot_2h", 24, grip, 1.0, 1.0, "idle_fwd")
        self.assertTrue(RS.STRIKES["shoot_2h"].get("own"))
        # recoil stays controlled: barrel z component at contact < 0.35 (well below a 45 deg snap)
        hit = s2["hit"]
        sdir = P.unit([t - w for t, w in zip(tip("biped", s2["clip"][hit], "R", b), P.joints("biped", s2["clip"][hit])["forearm.R"][1])])
        self.assertLess(sdir[2], 0.35, f"shoot_2h recoil climbs too high: {sdir}")
        self.assertLess(sdir[1], -0.85, f"shoot_2h recoil not aimed forward: {sdir}")
        # dart: wind-up stays ahead of shoulder, whip (-1) pushes well ahead before release
        dart = M.motion("biped", "dart", 24, grip, 1.0)
        dh = dart["hit"]
        for off in (-3, -2, -1):
            js = P.joints("biped", dart["clip"][dh + off])
            self.assertGreater(js["arm.R"][0][1] - js["forearm.R"][1][1], 0.0, f"dart key {off} behind shoulder")
        whip_d = P.joints("biped", dart["clip"][dh - 1])
        self.assertGreater(whip_d["arm.R"][0][1] - whip_d["forearm.R"][1][1], 0.30, "dart does not push ahead before release")
        # slice_diagonal: finishes forward and clear of the knees (hand well ahead, blade not straight down)
        diag = M.motion("biped", "slice_diagonal", 24, grip, 1.0)
        ddir = P.unit([t - w for t, w in zip(tip("biped", diag["clip"][diag["hit"]], "R", b), P.joints("biped", diag["clip"][diag["hit"]])["forearm.R"][1])])
        self.assertLess(ddir[1], -0.55, f"slice_diagonal contact not forward: {ddir}")
        self.assertGreater(ddir[2], -0.65, f"slice_diagonal contact too low into knees: {ddir}")

    def test_dual_chop_spin_2h_and_standing_wide_swing_stay_ahead_of_the_body(self):
        """dual_chop uses own-arm compact overhead raise ahead of shoulders (not flung back), spin_2h finishes
        across in front after the 360 turn (not pointing straight behind), and standing wide_swing winds up
        out-ahead while keeping a brute/fwd off-arm in stance."""
        b = (0.0, 1.0, 0.0)
        dual_grip = (("L", b), ("R", b))
        dc = M.motion("biped", "dual_chop", 24, dual_grip, 1.0)
        self.assertTrue(RS.STRIKES["dual_chop"].get("own"))
        for side in ("L", "R"):
            wu = P.joints("biped", dc["clip"][dc["hit"] - 2])
            self.assertGreater(wu[f"arm.{side}"][0][1] - wu[f"forearm.{side}"][1][1], 0.0, f"dual_chop {side} behind shoulder")
        # spin_2h: after the 360 root turn (+7/+9) the blade finishes IN FRONT (-y), never pointing behind (+y)
        sp = M.motion("biped", "spin_2h", 24, (("L", None), ("R", b)), 1.0)
        for off in (7, 9):
            idx = min(sp["hit"] + off, len(sp["clip"]) - 1)
            sdir = P.unit([t - w for t, w in zip(tip("biped", sp["clip"][idx], "R", b), P.joints("biped", sp["clip"][idx])["forearm.R"][1])])
            self.assertLess(sdir[1], -0.4, f"spin_2h +{off} finishes pointing behind: {sdir}")
        # standing wide_swing: wind-up ahead of shoulder, and brute role holds the non-striking arm at stance
        ws = M.motion("biped", "wide_swing", 24, (("L", None), ("R", b)), 1.0, carry="idle_brute")
        self.assertTrue(M.PROC_STRIKES["wide_swing"].get("own"))
        w_wu = P.joints("biped", ws["clip"][ws["hit"] - 2])
        self.assertGreater(w_wu["arm.R"][0][1] - w_wu["forearm.R"][1][1], -0.05, "wide_swing wind-up behind shoulder")
        idle_l = P.pad(ws["clip"][0].get("arm.L", ()))
        for pose in ws["clip"]:
            self.assertLess(math.dist(P.pad(pose.get("arm.L", ())), idle_l), 1e-6, "brute off-arm left stance in wide_swing")

    def test_hipfire_sweep_stays_level_at_hip_and_pans_across_front(self):
        """hipfire_sweep solves on the unit's own arm, stays low at hip height (never shoved up to shoulder level),
        and pans smoothly across both sides of the target line."""
        self.assertTrue(RS.STRIKES["hipfire_sweep"].get("own"))
        self.assertTrue(RS.STRIKES["hipfire_sweep"].get("faced"))
        b = (0.0, 0.0, -1.0)
        grip = (("L", None), ("R", b))
        clip = M.motion("biped", "hipfire_sweep", 24, grip, 1.0, carry="idle_fwd")["clip"]
        xs, zs = [], []
        for pose in clip[1:16]:
            js = P.joints("biped", pose)
            sh_z, wr_z = js["arm.R"][0][2], js["forearm.R"][1][2]
            self.assertLess(wr_z, sh_z - 0.10, f"hipfire_sweep wrist lifted to shoulder height: {wr_z} vs {sh_z}")
            d = P.unit([t - w for t, w in zip(tip("biped", pose, "R", b), js["forearm.R"][1])])
            xs.append(d[0])
            zs.append(d[2])
        self.assertLess(min(xs), -0.25, f"hipfire_sweep never pans to right side: {xs}")
        self.assertGreater(max(xs), 0.25, f"hipfire_sweep never pans to left side: {xs}")
        self.assertGreater(min(zs), -0.25, f"hipfire_sweep nozzle tips down: {zs}")

    def test_harpy_loop_sweeps_wings_behind_and_hovers(self):
        """Harpy idle/walk replace Dragon_Flying's forward fold with out-and-back wingbeats + hover bob:
        wings always stay behind the shoulders and above the floor, with walk beating wider than idle."""
        clips = {slot: poses for slot, poses, *_ in M.clips("harpy")}
        for slot in ("idle", "walk"):
            w1 = [P.pad(p.get("wing1.upper", ())) for p in clips[slot].values()]
            w2 = [P.pad(p.get("wing2.upper", ())) for p in clips[slot].values()]
            self.assertGreater(min(v[2] for v in w1), 5.0, f"harpy {slot} wing1 folded forward")
            self.assertLess(max(v[2] for v in w2), -5.0, f"harpy {slot} wing2 folded forward")
            self.assertGreater(min(v[0] for v in w1), -12.0, f"harpy {slot} wing1 dipped below floor")
            bobs = [P.pad(p.get("root", ()))[4] for p in clips[slot].values()]
            self.assertGreater(max(bobs) - min(bobs), 0.08, f"harpy {slot} missing hover bob")
        idle_span = max(P.pad(p.get("wing1.upper", ()))[0] for p in clips["idle"].values()) - min(
            P.pad(p.get("wing1.upper", ()))[0] for p in clips["idle"].values())
        walk_span = max(P.pad(p.get("wing1.upper", ()))[0] for p in clips["walk"].values()) - min(
            P.pad(p.get("wing1.upper", ()))[0] for p in clips["walk"].values())
        self.assertGreater(walk_span, idle_span * 1.5, (idle_span, walk_span))

    def test_mounted_flyer_javelin_keeps_wingbeat_through_recovery(self):
        """mounted_flyer javelin/mount_cast keep wings beating smoothly through recovery without freezing
        in _WINGS_BACK, while throw (h016) keeps its breath lunge untouched."""
        self.assertIs(M.MOUNT_LUNGES["mounted_flyer"]["throw"], M.LUNGES["drake"]["breath"])
        for name in ("javelin", "mount_cast"):
            spec = M.MOUNT_LUNGES["mounted_flyer"][name]
            self.assertNotIn("aims", spec)
            clip = M.motion("mounted_flyer", name, 24)["clip"]
            mid = [P.pad(p.get("wing1.upper", ())) for p in clip[5:-2]]
            span = max(max(v[c] for v in mid) - min(v[c] for v in mid) for c in range(3))
            self.assertGreater(span, 20.0, f"{name} wings froze mid-clip: {span}")

    def test_spike_gore_pitches_forward_with_arms_ahead_and_dart_holds_follow_through(self):
        """keyed_spike_gore pitches spine+head boldly forward to aim the dorsal spike at the target while
        both arms stay braced ahead of hips; dart holds its extended follow-through through +4."""
        gore = M.BIPED["spike_gore"]["keys"]
        self.assertLessEqual(gore[4]["spine"][0], -55, "spike_gore spine barely pitches forward")
        self.assertLessEqual(gore[4]["head"][0], -20, "spike_gore head stays aimed upward")
        for f in (2, 4, 5):
            for arm in ("arm.L", "arm.R"):
                self.assertGreater(gore[f][arm][0], 0, f"spike_gore frame {f} {arm} sweeps behind hips")
        b = (0.0, 1.0, 0.0)
        dart = M.motion("biped", "dart", 24, (("L", None), ("R", b)), 1.0)
        follow = P.joints("biped", dart["clip"][dart["hit"] + 4])
        self.assertGreater(follow["arm.R"][0][1] - follow["forearm.R"][1][1], 0.35, "dart drops arm right after release")


if __name__ == "__main__":
    unittest.main()
