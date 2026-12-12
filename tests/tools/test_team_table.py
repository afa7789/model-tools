"""tools/team_table.py: which tones and materials are team pieces, the colour key raylib will see, and the
checks that keep a building's other materials from being painted too."""
import importlib
import json
import pathlib
import struct
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools/blender"))
import game_paths  # noqa: E402

try:
    game_paths.game()
except SystemExit:
    raise unittest.SkipTest("reads the game's tables: needs the game checkout (CF_GAME)") from None
T = importlib.import_module("team_table")


def glb(materials):
    """Minimal GLB with only the materials (what team_table reads from a building)."""
    body = json.dumps({"asset": {"version": "2.0"}, "materials": materials}).encode()
    body += b" " * (-len(body) % 4)
    chunks = struct.pack("<I4s", len(body), b"JSON") + body + struct.pack("<I4s", 0, b"BIN\0")
    return struct.pack("<4sII", b"glTF", 2, 12 + len(chunks)) + chunks


def material(name, rgb):
    return {"name": name, "pbrMetallicRoughness": {"baseColorFactor": [c / 255 for c in rgb] + [1]}}


class TeamTableTest(unittest.TestCase):
    def test_names_are_anchored(self):
        self.assertTrue(all(T.TONE.search(n) for n in ("team", "team_dk", "team_lt")))
        self.assertFalse(any(T.TONE.search(n) for n in ("steam", "teamster", "red_team")))
        self.assertTrue(all(T.MATERIAL.search(n) for n in ("team", "orc_team", "orc_team_dk", "orc_team_dark",
                                                            "canvas_team_light")))
        self.assertFalse(any(T.MATERIAL.search(n) for n in ("orc_steam", "teamster", "orc_hide")))

    def test_loaded_colour_truncates_like_raylib(self):
        self.assertEqual(T.loaded_rgb([1.0, 0.5, 0.0]), (255, 127, 0))

    def test_building_row_lists_team_colours_and_flags_lookalikes(self):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "b1.glb"
            path.write_bytes(glb([material("orc_hide", (120, 90, 60)), material("orc_team", (200, 200, 200)),
                                  material("orc_team_dk", (140, 140, 140))]))
            row = T.building_row("b1", path, "abc", T.MATERIAL).split("\t")
            self.assertEqual(row[:2], ["b1", "abc"])
            self.assertEqual(len(row[2].removeprefix("rgb:").split(",")), 2)
            self.assertEqual(T.building_problems("b1", path, T.MATERIAL), [])
            path.write_bytes(glb([material("orc_steel", (200, 200, 201)), material("orc_team", (200, 200, 200)),
                                  material("orc_team_lt", (230, 200, 200))]))
            problems = T.building_problems("b1", path, T.MATERIAL)
            self.assertTrue(any("orc_steel" in p for p in problems))   # the game would paint it too
            self.assertTrue(any("orc_team_lt" in p for p in problems))  # not neutral grey

    def test_stand_in_never_overwrites_the_real_table(self):
        with self.assertRaises(SystemExit):
            T.main(["--tones", "cape", "--out", str(T.TABLE)])


if __name__ == "__main__":
    unittest.main()
