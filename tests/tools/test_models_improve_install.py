"""tools/models_improve_install.py: the scale that keeps a metre of model the same size on screen, and the rest box."""
import json
import pathlib
import struct
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools/blender"))
import models_improve_install as M  # noqa: E402


def glb(lo, hi, scale=1.0):
    doc = json.dumps({"scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "scale": [scale] * 3}],
                      "meshes": [{"primitives": [{"attributes": {"POSITION": 0}}]}],
                      "accessors": [{"min": lo, "max": hi}]}).encode()
    doc += b" " * (-len(doc) % 4)
    return struct.pack("<III", 0x46546C67, 2, 20 + len(doc)) + struct.pack("<II", len(doc), 0x4E4F534A) + doc


class ScaleTest(unittest.TestCase):
    def test_box_goes_through_the_node_scale(self):
        self.assertEqual(M.box(glb([-1, 0, -1], [1, 3, 2], 2.0)), [4.0, 6.0, 6.0])

    def test_norm_is_height_or_four_fifths_of_the_footprint(self):
        self.assertEqual(M.norm([1.0, 2.7, 1.0]), 2.7)
        self.assertEqual(M.norm([1.0, 2.7, 5.0]), 4.0)

    def test_a_rifle_laid_flat_keeps_the_body_size(self):
        # the rifle tip was the top (3.0 m); levelled, the helmet is (2.7 m): the body would grow by 3.0 / 2.7
        self.assertEqual(M.kept_scale(1.14, [1.3, 3.0, 1.0], [1.3, 2.7, 2.8]), 1.026)

    def test_a_halo_does_not_shrink_the_body(self):
        self.assertEqual(M.kept_scale(1.0, [1.3, 2.7, 1.0], [1.3, 3.0, 1.0]), 1.111)

    def test_unlink_drops_links_not_their_targets(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            main, game = tmp / "main", tmp / "game/assets/models"
            main.mkdir()
            game.mkdir(parents=True)
            for name in ("hfoo.glb", "manifest.tsv"):
                (main / name).write_text("main")
                (game / name).symlink_to(main / name)
            M.real_tables(tmp / "game")
            M.unlink_prepared(tmp / "game", {"hfoo"})
            self.assertFalse((game / "hfoo.glb").exists())
            self.assertFalse((game / "manifest.tsv").is_symlink())
            (game / "manifest.tsv").write_text("mine")
            self.assertEqual((main / "manifest.tsv").read_text(), "main")
            self.assertEqual((main / "hfoo.glb").read_text(), "main")

    def test_a_model_the_tables_want_otherwise_loses_its_links(self):
        # the main checkout moved on (h05G is "new" there); fetch_models here would write "old" through the link
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            main, game = tmp / "main", tmp / "game"
            main.mkdir()
            (game / "assets/models").mkdir(parents=True)
            (game / "data").mkdir()
            (game / "scripts").mkdir()
            (game / "scripts/fetch_models.mjs").write_text("const expectedStamp = `${row.sha256} material-v1`;\n")
            (game / "data/building_models.tsv").write_text("unit_id\tsha256\nh05G\told\nh03O\tsame\n")
            for unit, sha in (("h05G", "new"), ("h03O", "same")):
                for name, text in ((f"{unit}.glb", "glb"), (f"{unit}.glb.sha256", f"{sha} material-v1")):
                    (main / name).write_text(text)
                    (game / "assets/models" / name).symlink_to(main / name)
            M.unlink_stale(game)
            models = game / "assets/models"
            self.assertFalse((models / "h05G.glb").exists() or (models / "h05G.glb.sha256").exists())
            self.assertTrue((models / "h03O.glb").is_symlink())
            self.assertEqual((main / "h05G.glb.sha256").read_text(), "new material-v1")


if __name__ == "__main__":
    unittest.main()
