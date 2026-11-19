#!/usr/bin/env python3
"""Hole audit of building GLBs: open shells, inverted pieces and single-sided sheets. numpy only, no Blender.

    python3.14 tools/blender/building_holes.py <dir|file.glb> [...] [--report out.md] [--allow file.tsv] [--check]

The game draws buildings with backface culling on, so a piece that is not a closed, outward-facing solid
shows the background (or nothing) from some angle. A piece = the triangles of one node that share a vertex
(the building kit joins every part of a colour into one node; a kit part, or parts that touch, is a piece):
    open      edges used by exactly one triangle (a hole: missing cap, open rim)
    sheet     open and flat (one plane with no back side): needs thickness
    inverted  closed but the signed volume is negative (faces point inward: culled from outside)
    mixed     two neighbour triangles wind opposite ways (part of the piece is culled)
Solids that only touch (an edge with 3+ triangles) are not a problem. The table is sorted by what the match
camera can see: holes facing up or sideways first, a dome's open underside resting on the ground last.
--check exits 1 when a piece outside the allow-list (TSV: id, node, reason) has a problem.
"""
import argparse
import collections
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mesh_lint as L  # noqa: E402

WELD = 1e-4        # vertices closer than this are one (the kit's "zero" radius is 1e-4 .. 1e-3)
FLAT = 0.02        # a piece thinner than this share of its largest extent is a sheet
GROUND = 0.25      # a rim under this height with the hole facing down sits on the pad: nobody sees into it
VOLUME_EPS = 1e-9
UP = 1             # glTF: +y is up
SEVERITY = {"open": 0, "sheet": 1, "inverted": 2, "mixed": 3}
Piece = collections.namedtuple("Piece", "glb node part problem boundary tris size facing rim")


def node_matrix(node):
    if "matrix" in node:
        return np.array(node["matrix"], np.float64).reshape(4, 4).T
    m = np.eye(4)
    x, y, z, w = node.get("rotation", (0, 0, 0, 1))
    m[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                          [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                          [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    m[:3, :3] *= np.array(node.get("scale", (1, 1, 1)), np.float64)
    m[:3, 3] = node.get("translation", (0, 0, 0))
    return m


def node_meshes(doc, blob):
    """(node name, world positions, triangles) for every node with a mesh, primitives merged."""
    out = []

    def walk(idx, parent):
        node = doc["nodes"][idx]
        world = parent @ node_matrix(node)
        if "mesh" in node:
            pos, tri, base = [], [], 0
            for prim in doc["meshes"][node["mesh"]]["primitives"]:
                p = L.accessor(doc, blob, prim["attributes"]["POSITION"]).astype(np.float64)
                pos.append(p @ world[:3, :3].T + world[:3, 3])
                tri.append(L.accessor(doc, blob, prim["indices"]).astype(np.int64).reshape(-1, 3) + base)
                base += len(p)
            out.append((node.get("name", f"node{idx}"), np.vstack(pos), np.vstack(tri)))
        for child in node.get("children", ()):
            walk(child, world)

    for root in doc["scenes"][doc.get("scene", 0)]["nodes"]:
        walk(root, np.eye(4))
    return out


def weld(pos, tri):
    """Positions merged within WELD and the triangles that survive it (degenerate ones dropped)."""
    _, first, inverse = np.unique(np.round(pos / WELD).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    tri = inverse.reshape(-1)[tri]
    keep = (tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])
    return pos[first], tri[keep]


def union_find(n, pairs):
    """Root label per item after joining every pair."""
    parent = np.arange(n)

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for a, b in pairs:
        parent[find(b)] = find(a)
    return np.array([find(i) for i in range(n)])


def corners_of(tri):
    """The 3T directed edges of the triangles: corner k of triangle t is row k*T + t."""
    return np.vstack([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]])


def edges_of(tri):
    """Per corner: the id of its undirected edge, how many triangles use that edge, and whether the corner
    runs it from the lower vertex to the higher."""
    directed = corners_of(tri)
    _, edge, uses = np.unique(np.sort(directed, axis=1), axis=0, return_inverse=True, return_counts=True)
    edge = edge.reshape(-1)
    return edge, uses[edge], directed[:, 0] < directed[:, 1]


def pieces_of(tri, n_verts):
    """Piece label per triangle: triangles that share a welded vertex (one kit part, or parts that touch)."""
    return union_find(n_verts, np.vstack([tri[:, [0, 1]], tri[:, [1, 2]]]))[tri[:, 0]]


def paired(tri, values):
    """`values` (one per corner) of the two corners on every edge that exactly two triangles use: (E2, 2)."""
    edge, uses, _ = edges_of(tri)
    two = uses == 2
    order = np.argsort(edge[two], kind="stable")
    return values[two][order].reshape(-1, 2)


def shells_of(tri):
    """Shell label per triangle: triangles joined across edges that exactly two triangles use. Solids that only
    touch (an edge with 3+ uses) stay apart, so a small inverted solid is not hidden by a big one next to it."""
    return union_find(len(tri), paired(tri, np.tile(np.arange(len(tri)), 3)))


def mixed_edges(tri):
    """Edges two triangles share while running them the same way: one of the two is wound backwards."""
    pairs = paired(tri, edges_of(tri)[2])
    return int((pairs[:, 0] == pairs[:, 1]).sum())


def signed_volume(pos, tri):
    a, b, c = pos[tri[:, 0]], pos[tri[:, 1]], pos[tri[:, 2]]
    return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6.0)


def area_normal(pos, tri):
    """Sum of the area-weighted face normals: zero on a closed shell, minus the missing cap on an open one."""
    a, b, c = pos[tri[:, 0]], pos[tri[:, 1]], pos[tri[:, 2]]
    return np.cross(b - a, c - a).sum(axis=0) / 2.0


def is_flat(pos):
    """One plane: the thinnest principal extent is under FLAT of the largest."""
    centred = pos - pos.mean(axis=0)
    extent = np.sqrt(np.maximum(np.linalg.eigvalsh(centred.T @ centred / len(pos)), 0.0))
    return extent[0] <= FLAT * max(extent[2], 1e-9)


def inverted(pos, tri):
    """A closed shell of the piece has negative volume; shells that touch others (an edge with 3+ uses, so no
    clean shell of their own) are summed together."""
    _, uses, _ = edges_of(tri)
    clean = np.ones(len(tri), bool)
    np.logical_and.at(clean, np.tile(np.arange(len(tri)), 3), uses == 2)
    shells = shells_of(tri)
    dirty = np.isin(shells, np.unique(shells[~clean]))
    if any(signed_volume(pos, tri[shells == s]) < -VOLUME_EPS for s in np.unique(shells[~dirty])):
        return True
    return bool(dirty.any()) and signed_volume(pos, tri[dirty]) < -VOLUME_EPS


def opening(pos, tri):
    """Where an open piece's hole faces ("up", "down", "side") and the height of its rim."""
    _, uses, _ = edges_of(tri)
    rim = pos[np.unique(corners_of(tri)[uses == 1])]
    missing = -area_normal(pos, tri)
    lean = missing[UP] / max(np.linalg.norm(missing), 1e-9)
    return ("up" if lean > 0.5 else "down" if lean < -0.5 else "side"), float(rim[:, UP].max())


def problem_of(pos, tri):
    """(problem or "", boundary edges, where the hole faces, rim height) of one piece."""
    _, uses, _ = edges_of(tri)
    boundary = int((uses == 1).sum())
    if boundary:
        facing, rim = opening(pos, tri)
        return ("sheet" if is_flat(pos[np.unique(tri)]) else "open"), boundary, facing, rim
    if mixed_edges(tri):
        return "mixed", 0, "", 0.0
    return ("inverted" if inverted(pos, tri) else ""), 0, "", 0.0


def audit_mesh(glb_id, name, pos, tri):
    """Piece rows of one node's mesh (positions in world space)."""
    pos, tri = weld(pos, tri)
    if not len(tri):
        return []
    rows = []
    labels = pieces_of(tri, len(pos))
    for part, label in enumerate(np.unique(labels)):
        piece = tri[labels == label]
        problem, boundary, facing, rim = problem_of(pos, piece)
        if problem:
            size = float(np.ptp(pos[np.unique(piece)], axis=0).max())
            rows.append(Piece(glb_id, name, part, problem, boundary, len(piece), size, facing, rim))
    return rows


def audit(glb):
    """Every piece of the GLB with a problem, as Piece rows."""
    glb = pathlib.Path(glb)
    doc, blob = L.read_glb(glb)
    return [row for name, pos, tri in node_meshes(doc, blob) for row in audit_mesh(glb.stem, name, pos, tri)]


def glbs_of(paths):
    found = []
    for raw in paths:
        path = pathlib.Path(raw)
        found.extend(sorted(path.rglob("*.glb")) if path.is_dir() else [path])
    return found


def read_allow(path):
    """{(id, node)} from a TSV of id, node, reason ('*' as node allows the whole building)."""
    allow = set()
    if path and pathlib.Path(path).is_file():
        for line in pathlib.Path(path).read_text().splitlines():
            cols = line.split("\t")
            if len(cols) >= 2 and not line.startswith("#"):
                allow.add((cols[0], cols[1]))
    return allow


def allowed(row, allow):
    return (row.glb, row.node) in allow or (row.glb, "*") in allow


def hidden(row):
    """An open piece whose hole faces down onto the ground: closed for the record, invisible in the match."""
    return row.problem == "open" and row.facing == "down" and row.rim < GROUND


def sort_key(row):
    """Worst first: holes the camera can see into (by size), holes on the ground, sheets, inverted, mixed."""
    return (SEVERITY[row.problem], hidden(row), -row.boundary * row.size, row.glb, row.node, row.part)


def by_building(rows):
    """[(id, pieces, boundary edges, pieces the camera can see into)] worst building first."""
    tally = collections.defaultdict(lambda: [0, 0, 0])
    for r in rows:
        tally[r.glb][0] += 1
        tally[r.glb][1] += r.boundary
        tally[r.glb][2] += not hidden(r)
    return sorted(((g, n, b, v) for g, (n, b, v) in tally.items()), key=lambda t: (-t[3], -t[2], t[0]))


def report(rows, n_glbs, title):
    rows = sorted(rows, key=sort_key)
    kinds = collections.Counter(r.problem for r in rows)
    lines = [f"# {title}", "",
             f"{n_glbs} GLBs, {len({r.glb for r in rows})} with a problem, {len(rows)} pieces: "
             + (", ".join(f"{kinds[k]} {k}" for k in SEVERITY if kinds[k]) or "none") + ".", "",
             "## By building", "", "| id | pieces | exposed | boundary edges |", "|---|---|---|---|"]
    lines += [f"| {g} | {n} | {v} | {b} |" for g, n, b, v in by_building(rows)]
    lines += ["", "## By piece", "", "| id | piece | problem | boundary edges | hole faces | rim height | tris | size |",
              "|---|---|---|---|---|---|---|---|"]
    lines += [f"| {r.glb} | {r.node}#{r.part} | {r.problem} | {r.boundary} | {r.facing or '-'} | {r.rim:.2f} | {r.tris} | {r.size:.2f} |"
              for r in rows]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--report")
    ap.add_argument("--title", default="Building holes audit")
    ap.add_argument("--allow")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    glbs = glbs_of(args.paths)
    if not glbs:
        print(f"building-holes: no GLB under {' '.join(args.paths)}")
        return 2
    allow = read_allow(args.allow)
    rows = [r for glb in glbs for r in audit(glb) if not allowed(r, allow)]
    if args.report:
        pathlib.Path(args.report).write_text(report(rows, len(glbs), args.title))
    kinds = collections.Counter(r.problem for r in rows)
    print(f"building-holes: {len(glbs)} GLBs, {len({r.glb for r in rows})} with a problem, {len(rows)} pieces {dict(kinds)}")
    if args.check and rows:
        for g, n, b, _ in by_building(rows)[:20]:
            print(f"  {g}: {n} pieces, {b} boundary edges")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
