"""python3 -m unittest discover -s tests/tools -p 'test_assign*.py'"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools/blender"))
import game_paths  # noqa: E402

try:
    game_paths.game()
except SystemExit:
    raise unittest.SkipTest("reads the game's tables: needs the game checkout (CF_GAME)") from None

import assign_model_clips as A  # noqa: E402

KAYKIT = ["Idle", "1H_Melee_Attack_Chop", "1H_Melee_Attack_Stab", "1H_Melee_Attack_Slice_Diagonal",
          "2H_Ranged_Shoot", "Spellcast_Raise", "Walking_A"]


class Names(unittest.TestCase):
    def test_armature_prefixes_and_truncated_tails_are_dropped(self):
        self.assertEqual(A.clean_name("Rig|Walk"), "Walk")
        self.assertEqual(A.clean_name("CharacterArmature|CharacterArmature|CharacterArmature|Punch|"
                                     "CharacterArmature|Pun"), "Punch")
        self.assertEqual(A.clean_name("EnemyArmature|EnemyArmature|EnemyArmature|Attack"), "Attack")
        self.assertEqual(A.clean_name("Bip001|Bip001|Take 001|BaseLayer"), "Take 001")
        self.assertEqual(A.clean_name("Spider_Walk"), "Spider_Walk")


class Combo(unittest.TestCase):
    def test_named_strikes_are_not_padded_with_others(self):
        names = KAYKIT + ["Punch", "Kick"]
        self.assertEqual(A.combo(names, ["stab"]), [2])

    def test_ranged_motions_are_whole_names(self):
        self.assertTrue(A.RANGED_MOTIONS.match("breath"))
        self.assertTrue(A.RANGED_MOTIONS.match("keyed_pulse"))
        self.assertFalse(A.RANGED_MOTIONS.match("keyed_lash"))
        self.assertFalse(A.RANGED_MOTIONS.match("bowl_slam"))

    def test_kaykit_names_in_the_registry_order(self):
        self.assertEqual(A.combo(KAYKIT, ["slice_diagonal", "chop", "stab"]), [3, 1, 2])

    def test_a_melee_unit_grows_to_the_strikes_the_model_has(self):
        names = ["Idle", "Walk", "Attack1", "Attack2", "Attack3", "Death"]
        self.assertEqual(A.combo(names, ["bite"]), [2, 3, 4])

    def test_ranged_units_keep_one_shot(self):
        names = ["Idle", "Gun_Shoot", "Punch", "Sword_Slash"]
        self.assertEqual(A.combo(names, ["bow"]), [1])

    def test_a_clip_name_twice_counts_once(self):
        names = ["Attack", "Idle", "Attack", "Walk"]          # with and without the armature prefix
        self.assertEqual(A.combo(names, ["bite"]), [0])

    def test_running_attacks_are_not_strikes(self):
        self.assertEqual(A.combo(["Idle", "Run_Attack", "Punch"], ["chop"]), [2])

    def test_our_built_models_carry_the_combo_and_spell(self):
        names = ["attack", "attack2", "death", "idle", "spell", "walk"]
        self.assertEqual(A.combo(names, ["chop"]), [0, 1])
        self.assertEqual(A.spell(names, "cast_raise"), 4)

    def test_the_spell_is_never_an_attack_clip(self):
        names = ["Idle", "Spell1", "Spell2"]
        self.assertEqual(A.spell(names, "cast_shoot", attack=[1]), 2)
        self.assertIsNone(A.spell(["Idle", "Spell1"], "cast_shoot", attack=[1]))

    def test_injected_clips_are_the_combo_spell(self):
        names = ["Take 001", "cf_attack", "cf_attack2", "cf_death", "cf_spell"]
        self.assertEqual(A.combo(names, ["chop", "stab"]), [1, 2])
        self.assertEqual(A.spell(names, "cast_raise", attack=[1, 2]), 4)

    def test_spell_by_name_then_by_kind(self):
        self.assertEqual(A.spell(KAYKIT, "cast_raise"), 5)
        self.assertEqual(A.spell(["Idle", "Spell2"], "cast_raise"), 1)
        self.assertIsNone(A.spell(["Idle", "Walk"], "cast_raise"))


class ProcClips(unittest.TestCase):
    ROW = {"clip_attack": "0,1,2", "clip_spell": "5"}

    def test_spin_and_swing_reuse_the_units_own_clips(self):
        unit = {"attack": "chop_2h+slice_2h+spin_2h", "spell": "cheer"}
        self.assertEqual(A.proc_clips(self.ROW, unit), {"clip_spin": "2", "clip_swing": "1"})

    def test_the_spell_clip_serves_when_the_combo_has_no_such_motion(self):
        unit = {"attack": "chop", "spell": "spin_2h"}
        self.assertEqual(A.proc_clips({"clip_attack": "0", "clip_spell": "3"}, unit),
                         {"clip_spin": "3", "clip_swing": "-1"})

    def test_a_unit_without_the_motion_keeps_minus_one_and_the_body_whirls(self):
        unit = {"attack": "punch+dual_chop", "spell": "cast_raise"}
        self.assertEqual(A.proc_clips({"clip_attack": "0,1", "clip_spell": "4"}, unit),
                         {"clip_spin": "-1", "clip_swing": "-1"})
        self.assertEqual(A.proc_clips(self.ROW, None), {"clip_spin": "-1", "clip_swing": "-1"})

    def test_a_combo_that_lost_a_clip_is_not_guessed_at(self):
        unit = {"attack": "chop+slice_horizontal", "spell": "cast_raise"}
        self.assertEqual(A.proc_clips({"clip_attack": "0", "clip_spell": "4"}, unit)["clip_swing"], "-1")

    def test_a_proc_clip_of_its_own_wins_over_the_combo(self):
        unit = {"attack": "chop+slice_horizontal", "spell": "spin_2h", "spin": "whirl", "swing": "wide_swing"}
        names = ["attack", "attack2", "idle", "spell", "spin", "swing"]
        self.assertEqual(A.proc_clips({"clip_attack": "0,1", "clip_spell": "3"}, unit, names),
                         {"clip_spin": "4", "clip_swing": "5"})
        self.assertEqual(A.proc_clips({"clip_attack": "0,1", "clip_spell": "3"}, unit, names[:4]),
                         {"clip_spin": "3", "clip_swing": "1"})      # no such clip in the GLB: the combo's

    def test_the_table_lists_both_procs(self):
        self.assertEqual(set(A.PROC_MOTIONS), {"clip_spin", "clip_swing"})

    def test_second_weapon_clip_is_the_models_own_attack_air(self):
        self.assertEqual(A.weapon2_clip(["attack", "attack2", "attack_air", "death", "idle", "spell", "walk"]), "2")
        self.assertEqual(A.weapon2_clip(["attack", "death", "idle", "walk"]), "-1")
        self.assertEqual(A.combo(["attack", "attack2", "attack_air", "death", "idle", "walk"], ["x", "y"]), [0, 1])


if __name__ == "__main__":
    unittest.main()
