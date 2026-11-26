import math
import pathlib
import unittest

from model_tools import cli
from model_tools.core import blender, profile, projection

ROOT = pathlib.Path(__file__).resolve().parents[2]


class ProfileTest(unittest.TestCase):
    def test_both_games_load(self):
        for name in ("silvermoon", "castle_fight"):
            loaded = profile.load(ROOT / "profiles" / f"{name}.toml")
            self.assertEqual(loaded.name, name)

    def test_missing_table_is_refused(self):
        with self.assertRaises(profile.ProfileError):
            profile.parse({"project": {"name": "x"}, "camera": {"projection": "ortho", "ppu": 1}}, ".")

    def test_ortho_needs_ppu(self):
        raw = {"project": {"name": "x"}, "camera": {"projection": "ortho"}, "output": {"adapter": "a", "root": "r"}}
        with self.assertRaises(profile.ProfileError):
            profile.parse(raw, ".")


class ProjectionTest(unittest.TestCase):
    def setUp(self):
        self.camera = profile.load(ROOT / "profiles" / "silvermoon.toml").camera

    def test_silvermoon_constants(self):
        """The numbers of silver_art/projection.py and src/render/camera.zig."""
        self.assertEqual(projection.squashes(55), (0.819152, 0.573576))
        half = math.sqrt(0.5)
        right, down, toward = projection.axes(self.camera)
        for got, want in zip(right, (half, -half, 0.0)):
            self.assertAlmostEqual(got, want, places=15)
        for got, want in zip(down, (half * 0.819152, half * 0.819152, -0.573576)):
            self.assertAlmostEqual(got, want, places=15)
        for got, want in zip(toward, (half * 0.573576, half * 0.573576, 0.819152)):
            self.assertAlmostEqual(got, want, places=15)

    def test_a_metre_east_is_forty_pixels_on_the_diagonal(self):
        x, y = projection.plane(self.camera, (1, 0, 0))
        self.assertAlmostEqual(x, 40 * math.sqrt(0.5))
        self.assertAlmostEqual(y, 40 * math.sqrt(0.5) * 0.819152)


class CliTest(unittest.TestCase):
    def test_profile_shows(self):
        self.assertEqual(cli.main(["profile", "--profile", str(ROOT / "profiles" / "silvermoon.toml")]), 0)

    def test_tool_missing_from_a_profile_says_so(self):
        self.assertEqual(cli.main(["sprite", "--profile", str(ROOT / "profiles" / "castle_fight.toml"), "bake"]), 3)
        self.assertEqual(cli.main(["lowpoly", "--profile", str(ROOT / "profiles" / "silvermoon.toml"), "review"]), 3)

    def test_unknown_sprite_stage(self):
        self.assertEqual(cli.main(["sprite", "--profile", str(ROOT / "profiles" / "silvermoon.toml"), "paint"]), 2)

    def test_bad_profile_exits_2(self):
        self.assertEqual(cli.main(["profile", "--profile", str(ROOT / "no-such.toml")]), 2)

    def test_blender_command(self):
        got = blender.command("render.py", ["icons"], blender="blender")
        self.assertEqual(got, ["blender", "-b", "--factory-startup", "-noaudio", "--python-exit-code", "1", "--python", "render.py", "--", "icons"])


if __name__ == "__main__":
    unittest.main()
