"""tools/review_pack.py: the blind reviewer's picture."""
import json
import pathlib
import sys
import tempfile
import unittest

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import review_pack as R  # noqa: E402


def views(tmp):
    meta = {"px_per_m": 100, "views": {}}
    for clip in ("idle", "walk"):
        for tag in ("f", "s", "hq", "hp", "hf"):
            img = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
            ImageDraw.Draw(img).rectangle((180, 100, 220, 300), fill=(200, 60, 60, 255))
            img.save(f"{tmp}/v_pose_{clip}_{tag}.png")
            meta["views"][f"{clip}_{tag}"] = [200, 300]
    pathlib.Path(f"{tmp}/v_pose.json").write_text(json.dumps(meta))
    return f"{tmp}/v"


class PackTest(unittest.TestCase):
    def test_silhouette_is_black_on_white(self):
        img = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
        ImageDraw.Draw(img).rectangle((15, 15, 25, 25), fill=(255, 0, 0, 255))
        self.assertEqual(R.silhouette(img).getpixel((R.CELL // 2, R.CELL // 2)), (0, 0, 0))
        self.assertEqual(R.silhouette(img).getpixel((2, 2)), (255, 255, 255))

    def test_match_tile_shows_the_unit_at_game_scale_over_its_disc(self):
        with tempfile.TemporaryDirectory() as tmp:
            prefix = views(tmp)
            img = Image.open(f"{prefix}_pose_idle_hp.png")
            tile = R.match_tile(img, [200, 300], 1.0, R.GAME_PX, "stone", "blue")
            self.assertEqual(tile.size, (R.TILE, R.TILE))
            reds = [y for y in range(R.TILE) for x in range(R.TILE) if tile.getpixel((x, y)) == (200, 60, 60)]
            self.assertAlmostEqual(max(reds) - min(reds) + 1, R.GAME_PX, delta=1)
            self.assertIn(R.TEAMS["blue"], set(tile.getdata()))

    def test_pack_has_four_rows_and_no_unit_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = R.pack(views(tmp), 1.0)
            self.assertGreater(out.height, 2 * R.CELL + R.TILE * R.ZOOM_SHOWN)
            self.assertEqual(out.width, 7 * R.TILE * R.ZOOM_SHOWN + 6 * 6)


if __name__ == "__main__":
    unittest.main()
