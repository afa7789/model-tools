"""python3.14 -m unittest discover -s tests/tools/blender"""
import json
import pathlib
import struct
import sys
import tempfile
import unittest

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools/blender"))

import building_holes as H

CUBE = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], np.float64)
QUADS = ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))   # outward


def cube(offset=(0, 0, 0), skip=()):
    """Flat-shaded cube as the exporter writes it: every face has its own vertices."""
    pos, tri = [], []
    for k, quad in enumerate(QUADS):
        if k in skip:
            continue
        base = len(pos)
        pos.extend(CUBE[list(quad)] + np.array(offset, np.float64))
        tri += [(base, base + 1, base + 2), (base, base + 2, base + 3)]
    return np.array(pos), np.array(tri, np.int64)


def problems(pos, tri):
    return [(r.problem, r.boundary, r.facing) for r in H.audit_mesh("x", "node", pos, tri)]


def write_glb(path, pos, tri, translation=(0, 0, 0)):
    blob = pos.astype("<f4").tobytes() + tri.astype("<u4").tobytes()
    doc = {"asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": [0]}],
           "nodes": [{"name": "stone", "mesh": 0, "translation": list(translation)}],
           "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1}]}],
           "buffers": [{"byteLength": len(blob)}],
           "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": pos.size * 4},
                           {"buffer": 0, "byteOffset": pos.size * 4, "byteLength": tri.size * 4}],
           "accessors": [{"bufferView": 0, "componentType": 5126, "count": len(pos), "type": "VEC3"},
                         {"bufferView": 1, "componentType": 5125, "count": tri.size, "type": "SCALAR"}]}
    text = json.dumps(doc).encode()
    text += b" " * (-len(text) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(blob), 0x004E4942) + blob
    path.write_bytes(struct.pack("<III", 0x46546C67, 2, 12 + len(body)) + body)


class Pieces(unittest.TestCase):
    def test_closed_solids_are_clean_even_when_they_touch(self):
        self.assertEqual(problems(*cube()), [])
        pos_a, tri_a = cube()
        pos_b, tri_b = cube(offset=(1, 1, 0))          # shares one edge with the first: 4 triangles on it
        self.assertEqual(problems(np.vstack([pos_a, pos_b]), np.vstack([tri_a, tri_b + len(pos_a)])), [])

    def test_missing_face_is_open_and_says_where_the_hole_faces(self):
        self.assertEqual(problems(*cube(skip=(0,))), [("open", 4, "side")])      # the x = 0 face
        self.assertEqual(problems(*cube(skip=(2,))), [("open", 4, "down")])      # the y = 0 face: glTF y is up

    def test_single_quad_is_a_sheet(self):
        self.assertEqual([p[0] for p in problems(*cube(skip=(1, 2, 3, 4, 5)))], ["sheet"])

    def test_winding(self):
        pos, tri = cube()
        self.assertEqual(problems(pos, tri[:, ::-1]), [("inverted", 0, "")])
        one = tri.copy()
        one[:2] = one[:2, ::-1]
        self.assertEqual(problems(pos, one), [("mixed", 0, "")])

    def test_small_inverted_solid_next_to_a_big_one(self):
        pos_a, tri_a = cube()
        pos_b, tri_b = cube(offset=(1, 1, 0))
        pos_b = (pos_b - (1, 1, 0)) * 0.2 + (1, 1, 0)   # small, touching the big one at one corner
        both = problems(np.vstack([pos_a, pos_b]), np.vstack([tri_a, tri_b[:, ::-1] + len(pos_a)]))
        self.assertEqual(both, [("inverted", 0, "")])


class Files(unittest.TestCase):
    def test_check_report_and_allow_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            self.assertEqual(H.main([str(tmp), "--check"]), 2)          # a wrong folder must not pass empty
            write_glb(tmp / "good.glb", *cube())
            write_glb(tmp / "holed.glb", *cube(skip=(3,)), translation=(0, 2, 0))   # hole on top, rim at y = 3
            rows = H.audit(tmp / "holed.glb")
            self.assertEqual([(r.glb, r.node, r.problem, r.facing, r.rim) for r in rows], [("holed", "stone", "open", "up", 3.0)])
            self.assertEqual(H.main([str(tmp), "--check", "--report", str(tmp / "r.md")]), 1)
            self.assertIn("| holed | stone#0 | open | 4 | up | 3.00 |", (tmp / "r.md").read_text())
            (tmp / "allow.tsv").write_text("# id\tnode\treason\nholed\tstone\topen crate on purpose\n")
            self.assertEqual(H.main([str(tmp), "--check", "--allow", str(tmp / "allow.tsv")]), 0)


if __name__ == "__main__":
    unittest.main()
