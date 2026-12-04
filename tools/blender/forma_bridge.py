"""Forma -> hand_unit bridge (pilot 2026-12): the geometry comes from a Forma-Pipe script, the rig, palette, skin
and clips stay hand_unit's.

A unit's Forma script (tools/forma/units/<id>.forma) names every part `<bone>__<anything>`, with the bone's dot
written as an underscore before L / R (forearm_L__fist -> bone forearm.L); the tone is the name of the part's
material, mat("stone", ...), a key of the unit's PALETTE (the colour given to Forma only paints its own preview).
One part is one bone: never add() across bones. Forma is Z-up; write it as Blender sees the unit: x = the
unit's left (+x is side "L"), y = minus the front, z = up, metres of the family.

    import forma_bridge as FB
    H.build("n000", "biped", PALETTE, FB.maker("n000"), joints())

FORMA=<binary> picks the forma CLI (default: `forma` on the PATH).
"""
import json
import os
import pathlib
import struct
import subprocess
import tempfile
import time

import bmesh
from mathutils import Matrix, Quaternion, Vector

import hand_unit as H

ROOT = pathlib.Path(__file__).resolve().parents[2]
WELD = 1e-5         # metres: Forma splits the vertices per face (flat normals); the pieces are welded back
STATS = {}          # what the last run measured: forma seconds, parts, triangles


def _glb(path):
    """[(node name, [positions], [triangles])] of a Forma GLB (node placements applied)."""
    data = path.read_bytes()
    n = struct.unpack_from("<I", data, 12)[0]
    doc = json.loads(data[20:20 + n])
    blob = data[20 + n + 8:]

    def read(i, fmt, width):
        acc = doc["accessors"][i]
        view = doc["bufferViews"][acc["bufferView"]]
        start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
        stride = view.get("byteStride") or struct.calcsize(fmt) * width
        return [struct.unpack_from(f"<{width}{fmt}", blob, start + k * stride) for k in range(acc["count"])]

    out = []
    for node in doc["nodes"]:
        if "mesh" not in node:
            continue
        place = _placed(node)       # Forma instances equal meshes (a mirrored pair): the node carries the placement
        for prim in doc["meshes"][node["mesh"]]["primitives"]:
            if "material" not in prim:
                raise SystemExit(f"forma_bridge: part {node['name']} has no mat(): its tone is the material's name")
            tone = doc["materials"][prim["material"]]["name"]
            pos = [tuple(place @ Vector(p)) for p in read(prim["attributes"]["POSITION"], "f", 3)]
            acc = doc["accessors"][prim["indices"]]
            fmt = {5121: "B", 5123: "H", 5125: "I"}[acc["componentType"]]
            idx = [i[0] for i in read(prim["indices"], fmt, 1)]
            out.append((node["name"], tone, pos, [idx[k:k + 3] for k in range(0, len(idx), 3)]))
    return out


def _placed(node):
    if "matrix" in node:
        m = node["matrix"]
        return Matrix([m[0::4], m[1::4], m[2::4], m[3::4]])
    t, r, s = node.get("translation", (0, 0, 0)), node.get("rotation", (0, 0, 0, 1)), node.get("scale", (1, 1, 1))
    return Matrix.LocRotScale(Vector(t), Quaternion((r[3], r[0], r[1], r[2])), Vector(s))


def _bone(name):
    bone = name.split("__")[0]
    for side in ("L", "R"):
        if bone.endswith("_" + side):
            bone = bone[:-2] + "." + side
    return bone


def load(script, soft=None):
    """Run Forma on `script` and register every part as a hand_unit piece. soft: {tone or part name: weigh} for the
    few pieces blended between bones (H.soft)."""
    forma = os.environ.get("FORMA", "forma")
    with tempfile.TemporaryDirectory() as tmp:
        glb = pathlib.Path(tmp) / "parts.glb"
        t0 = time.perf_counter()
        run = subprocess.run([forma, "eval", "--strict", "--scene", "--out", str(glb), str(script)],
                             capture_output=True, text=True)
        STATS["forma_s"] = time.perf_counter() - t0
        if run.returncode or not glb.exists():
            raise SystemExit(f"forma_bridge: forma failed on {script}\n{run.stdout}\n{run.stderr}")
        parts = _glb(glb)
    tris = 0
    for name, tone, pos, faces in parts:
        bone = _bone(name)
        bm = bmesh.new()
        # glTF is Y-up: (x, y, z) there is (x, -z, y) in Blender, which is what the Forma script wrote
        verts = [bm.verts.new(Vector((p[0], -p[2], p[1]))) for p in pos]
        for a, b, c in faces:
            try:
                bm.faces.new((verts[a], verts[b], verts[c]))
            except ValueError:      # a face Forma wrote twice
                pass
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=WELD)
        bmesh.ops.dissolve_limit(bm, angle_limit=0.0017, verts=bm.verts, edges=bm.edges)     # coplanar triangles back to one facet
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        tris += sum(len(f.verts) - 2 for f in bm.faces)
        obj = H._piece(bm, bone, tone)
        weigh = (soft or {}).get(name) or (soft or {}).get(tone)
        if weigh:
            H.soft(obj, weigh)
    STATS.update(parts=len(parts), tris=tris)
    print(f"FORMA_BRIDGE {pathlib.Path(script).name}: parts={len(parts)} tris={tris} forma_s={STATS['forma_s']:.3f}", flush=True)


def maker(unit, soft=None):
    return lambda: load(ROOT / "tools/forma/units" / f"{unit}.forma", soft)
