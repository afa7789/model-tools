"""tools/blender/unit_keys.py: the tracks a unit script keys its own clips from (the matrices need Blender)."""
import pathlib
import sys
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools/blender"))

with mock.patch.dict(sys.modules, {"mathutils": mock.MagicMock()}):
    import unit_keys as K  # noqa: E402


class TrackTest(unittest.TestCase):
    TRACK = [(4, (0.0, 10.0)), (8, (1.0, 30.0)), (10, (0.0, 30.0))]

    def test_held_outside_the_keys_and_exact_on_them(self):
        self.assertEqual(K.ease(self.TRACK, 1), (0.0, 10.0))
        self.assertEqual(K.ease(self.TRACK, 8), (1.0, 30.0))
        self.assertEqual(K.ease(self.TRACK, 40), (0.0, 30.0))

    def test_eased_between_keys(self):
        self.assertEqual(K.ease(self.TRACK, 6), (0.5, 20.0))
        early, late = K.ease(self.TRACK, 5)[0], K.ease(self.TRACK, 7)[0]
        self.assertLess(early, 0.25)        # slow out of a key, slow into the next
        self.assertGreater(late, 0.75)

    def test_pad_fills_the_move(self):
        self.assertEqual(K.pad((5, 0, 0)), (5, 0, 0, 0.0, 0.0, 0.0))


if __name__ == "__main__":
    unittest.main()
