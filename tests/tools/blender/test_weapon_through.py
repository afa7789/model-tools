"""python3 -m unittest discover -s tests/tools/blender"""
import pathlib
import sys
import tempfile
import textwrap
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools/blender"))

import weapon_through as W  # noqa: E402

UNIT = """
import hand_unit as H


def make():
    H.frustum("spine", "tunic", (0, 1.2, 0), (0, 2.0, 0), (0.4, 0.3), (0.45, 0.3))
    H.frustum("forearm.R", "sleeve", (-0.6, 1.5, 0.1), (-0.6, 1.1, 0.5), (0.14, 0.14), (0.12, 0.12))
    H.frustum("forearm.R", "haft", {a}, {b}, (0.04, 0.04), (0.04, 0.04))


H.build("test", "biped", {{}}, make)
"""


class Through(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        self.modules = dict(sys.modules)

    def tearDown(self):
        for name in set(sys.modules) - set(self.modules):
            del sys.modules[name]
        sys.modules.update(self.modules)
        self.tmp.cleanup()

    def unit(self, name, a, b):
        (self.root / f"{name}.py").write_text(textwrap.dedent(UNIT).format(a=a, b=b))
        return self.root / f"{name}.py"

    def test_a_haft_through_the_chest_is_measured_and_one_beside_the_hip_is_clean(self):
        family, parts = W.pieces(self.unit("through", (-0.8, 1.6, 0.0), (0.8, 1.6, 0.0)))       # straight across the chest
        self.assertEqual(family, "biped")
        self.assertEqual(len(parts), 3)
        metres, what = W.scan(parts)["trunk"]
        self.assertGreater(metres, 0.4)
        self.assertIn("haft on forearm.R", what)
        _, parts = W.pieces(self.unit("beside", (-0.7, 1.2, -0.8), (-0.7, 1.4, 1.0)))             # outside the right hip
        self.assertEqual(W.scan(parts)["trunk"][0], 0.0)

    def test_a_haft_running_inside_its_own_sleeve_counts_past_the_grip(self):
        _, parts = W.pieces(self.unit("sleeve", (-0.6, 1.7, -0.1), (-0.6, 0.7, 0.9)))             # along the forearm's axis
        self.assertGreater(W.scan(parts)["sleeve"][0], 0.1)
        _, parts = W.pieces(self.unit("held", (-0.6, 0.6, 0.5), (-0.6, 2.2, 0.5)))                # crosses the hand only
        self.assertEqual(W.scan(parts)["sleeve"][0], 0.0)

    def test_report_lists_suspects_and_scripts_the_stub_cannot_run(self):
        self.unit("through", (-0.8, 1.6, 0.0), (0.8, 1.6, 0.0))
        self.unit("beside", (-0.7, 1.2, -0.8), (-0.7, 1.4, 1.0))
        (self.root / "broken.py").write_text("raise ValueError('no')\n")
        lines, suspects = W.report(self.root, ["beside", "broken", "through"])
        self.assertEqual(suspects, 1)
        self.assertTrue(lines[0].startswith("through"))
        self.assertIn("1 suspects, 1 clean, 1 not checked", lines[1])
        self.assertIn("broken ValueError", lines[2])


if __name__ == "__main__":
    unittest.main()
