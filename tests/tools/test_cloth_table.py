"""tools/cloth_table.py: the cloth table never loses a unit in silence when it is rebuilt from scripts that did not
build that unit's GLB."""
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools/blender"))
import game_paths  # noqa: E402

try:
    game_paths.game()
except SystemExit:
    raise unittest.SkipTest("reads the game's tables: needs the game checkout (CF_GAME)") from None
import cloth_table as C  # noqa: E402

GLB = next(url for _, url, _ in C.model_rows())  # any current model: without a script its palette is unconfirmed
OLD = {"u1": ["u1\tabc\t6\t-1,0,-1,1,2,0\t2.0\t0.5\t3\tcape"]}


class CarryOverTest(unittest.TestCase):
    def rebuild(self, sha):
        models = [("u1", GLB, sha)]
        with tempfile.TemporaryDirectory() as units, mock.patch.object(C, "model_rows", return_value=models):
            return C.rows_of(pathlib.Path(units), OLD)

    def test_unconfirmed_unit_keeps_its_rows_while_its_glb_is_the_same(self):
        self.assertEqual(self.rebuild("abc"), (OLD["u1"], ["u1"], []))

    def test_new_glb_without_a_confirmed_palette_is_reported_not_dropped(self):
        self.assertEqual(self.rebuild("def"), ([], ["u1"], ["u1"]))

    def test_cell_of_reads_the_gltf_uv_from_the_top(self):
        self.assertEqual(C.cell_of((7.5 / 8, 1 - 0.5 / 8)), 7)   # tone 7: row 0, column 7
        self.assertEqual(C.cell_of((0.5 / 8, 1 - 1.5 / 8)), 8)   # tone 8: row 1, column 0


if __name__ == "__main__":
    unittest.main()
