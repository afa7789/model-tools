"""Trees, rock, palisades, gates, resource nodes and loose things on the ground."""

import math

import numpy as np

from . import parts
from .geom import Mesh, rot_x, rot_y, rot_z


def pine(name, height, spread, colour, tiers):
    m = Mesh(name, grain=0.06)
    r = m.rng
    m.tube([(0, 0, 0), (0.03, 0.02, height * 0.5), (0, 0, height * 0.92)], [0.22, 0.13, 0.03], "bark", sides=7)
    for i in range(tiers):
        k = i / (tiers - 1)
        low = height * (0.17 + 0.64 * k)
        reach = spread * (1 - 0.76 * k) * r.uniform(0.9, 1.1)
        apex = np.array([r.uniform(-0.05, 0.05), r.uniform(-0.05, 0.05), low + height * 0.25])
        pine_tier(m, apex, low, reach, colour, 0.58 + 0.32 * k, 11 - int(4 * k))
    for i in range(7):
        a, z = i * 2.4, height * r.uniform(0.1, 0.4)
        out = np.array([math.cos(a), math.sin(a), 0]) * r.uniform(0.6, 1.0) * spread
        m.tube([(0, 0, z), out * 0.5 + (0, 0, z + 0.05), out + (0, 0, z - 0.12)], [0.06, 0.035, 0.004], "weathered", sides=4, shade=0.6)
    roots(m, 0.22)
    m.ground_shade(1.2, 0.8)
    return m


def roots(m, girth):
    for i in range(6):
        a = math.tau * i / 6 + m.rng.uniform(-0.3, 0.3)
        out = np.array([math.cos(a), math.sin(a), 0])
        m.tube([out * girth * 0.3 + (0, 0, 0.3), out * girth * 1.6 + (0, 0, 0.06), out * girth * 3.1], [0.1, 0.06, 0.005], "bark", sides=4, shade=0.75)


def pine_tier(m, apex, low, reach, colour, shade, boughs):
    r = m.rng
    turn = r.uniform(0, 1)
    for j in range(boughs):
        a = math.tau * (j + turn + r.uniform(-0.2, 0.2)) / boughs
        out = np.array([math.cos(a), math.sin(a), 0])
        side = np.array([-out[1], out[0], 0])
        long = reach * r.uniform(0.78, 1.12)
        tip = out * long + (0, 0, low - r.uniform(0.0, 0.22))
        middle = (apex + tip) / 2 + (0, 0, -0.06)
        wide = side * long * 0.3
        lift = shade * r.uniform(0.9, 1.1)
        m.poly([apex, middle - wide, tip], colour, lift)
        m.poly([apex, tip, middle + wide], colour, lift * 1.08)
        m.poly([middle - wide, tip, middle + wide, middle + (0, 0, 0.1)], colour, lift * 0.75)


def pine_a(w, d):
    return pine("pine_a", 4.5, 1.35, "pine", 7)


def pine_b(w, d):
    return pine("pine_b", 3.5, 1.15, "pine_blue", 6)


def oak(w, d):
    m = Mesh("oak")
    trunk = [(0, 0, 0), (0.17, 0.04, 0.6), (-0.1, 0.06, 1.2), (0.12, -0.05, 1.8), (0.0, -0.08, 2.4)]
    m.tube(trunk, [0.42, 0.27, 0.25, 0.17, 0.08], "bark", sides=9, shade=0.8)
    roots(m, 0.4)
    m.ball((0.12, 0.24, 1.05), (0.09, 0.07, 0.16), "soot")
    branch(m, np.array(trunk[2]), np.array([0.6, 1.0, 0.9]), 1.1, 0.12, 3)
    branch(m, np.array(trunk[3]), np.array([-1.0, 0.2, 0.9]), 1.0, 0.1, 3)
    for i in range(5):
        a = math.tau * i / 5
        out = np.array([math.cos(a), math.sin(a), 0])
        m.tube([out * 0.1 + (0, 0, 0.2), out * 0.5 + (0, 0, 0.0)], [0.12, 0.02], "bark", sides=5)
        m.tube([(0, 0, 1.4), out * 0.8 + (0, 0, 2.3)], [0.12, 0.03], "bark", sides=5)
    crowns = [(0, 0, 3.1, 0.95), (0.9, 0.1, 2.5, 0.75), (-0.8, 0.3, 2.6, 0.7), (0.1, 0.9, 2.4, 0.7),
              (-0.2, -0.85, 2.7, 0.75), (0.55, -0.6, 3.0, 0.6), (-0.5, 0.5, 3.0, 0.55)]
    for i, (x, y, z, r) in enumerate(crowns):
        tint = "grass" if i in (3, 4) else "leaf"
        m.ball((x, y, z), r * 0.68, "forest", detail=1, rough=0.3, shade=0.65)
        m.leaves((x, y, z), (r, r, r * 0.8), tint, int(130 * r), 0.15, 0.85)
    m.ground_shade(1.0, 0.7)
    return m


def birch(w, d):
    m = Mesh("birch")
    trunks = [((0.1, 0.0), (0.4, -0.2), 3.6), ((-0.1, 0.1), (-0.5, 0.35), 2.9)]
    for (bx, by), (tx, ty), tall in trunks:
        pts = [(bx, by, 0), ((bx + tx) / 2, (by + ty) / 2, tall * 0.5), (tx, ty, tall)]
        m.tube(pts, [0.15, 0.1, 0.03], "birch", sides=7)
        birch_bark(m, np.array([bx, by, 0]), np.array([tx, ty, tall]))
        for i in range(5):
            a = i * 2.4
            at = np.array([tx + math.cos(a) * 0.55, ty + math.sin(a) * 0.55, tall * 0.72 + i * 0.2])
            m.tube([(tx * 0.8, ty * 0.8, tall * 0.65), at], [0.04, 0.01], "birch", sides=4)
            m.ball(at, (0.36, 0.36, 0.28), "russet", detail=1, rough=0.3, shade=0.5)
            m.leaves(at, (0.55, 0.55, 0.42), "autumn" if i % 3 else "grass_dry", 85, 0.13)
    return m


def birch_bark(m, low, high):
    for i in range(9):
        k = 0.05 + i * 0.09
        at = low + (high - low) * k
        reach = 0.135 - 0.1 * k
        for d in ((1, 1, 0), (1, -0.3, 0), (-0.3, 1, 0)):
            if m.rng.random() < 0.6:
                out = np.array(d) / np.linalg.norm(d) * reach
                m.box(at + out, (0.07, 0.07, 0.05), "soot", bevel=0.005)


def dead_tree(w, d):
    m = Mesh("dead_tree")
    trunk = [(0, 0, 0), (0.1, 0, 0.9), (-0.06, 0.08, 1.8), (0.12, 0.02, 2.6)]
    m.tube(trunk, [0.33, 0.2, 0.15, 0.06], "weathered", sides=7, shade=0.75)
    branch(m, np.array(trunk[1]), np.array([1.0, 0.3, 0.8]), 1.0, 0.11, 3)
    branch(m, np.array(trunk[2]), np.array([-0.7, -0.5, 0.7]), 0.95, 0.1, 3)
    branch(m, np.array(trunk[2]), np.array([-0.2, 0.9, 0.6]), 0.8, 0.09, 2)
    branch(m, np.array(trunk[3]), np.array([0.3, -0.6, 1.0]), 0.8, 0.07, 2)
    m.ground_shade()
    return m


def branch(m, start, way, long, thick, depth):
    way = way / np.linalg.norm(way)
    end = start + way * long
    bend = (start + end) / 2 + np.array([0, 0, 0.08])
    m.tube([start, bend, end], [thick, thick * 0.7, thick * 0.35], "weathered", sides=5, shade=0.7)
    if depth <= 1:
        return
    for s in (-1, 1):
        wander = np.array([m.rng.uniform(-0.7, 0.7), s * m.rng.uniform(0.3, 0.8), m.rng.uniform(0, 0.7)])
        branch(m, end, way + wander, long * 0.62, thick * 0.5, depth - 1)


def bush(w, d):
    m = Mesh("bush")
    for x, y, r, tint in ((0, 0, 0.5, "leaf"), (0.4, 0.15, 0.33, "grass"), (-0.35, 0.25, 0.35, "forest"), (0.1, -0.35, 0.3, "leaf")):
        m.ball((x, y, r * 0.6), r * 0.7, "forest", detail=1, rough=0.15, shade=0.75, floor=0)
        m.leaves((x, y, r * 0.7), (r, r, r * 0.85), tint, int(120 * r), 0.11)
    for i in range(12):
        a = i * 2.4
        out = np.array([math.cos(a), math.sin(a), 0]) * 0.6
        m.tube([out * 0.2 + (0, 0, 0.1), out + (0, 0, m.rng.uniform(0.25, 0.6))], [0.035, 0.003], "bark", sides=3)
    m.ground_shade(0.5, 0.7)
    return m


CRAG_STEPS = 6


def cliff(w, d, tall=2.2):
    """Tiles into one mass: every border vertex repeats on the opposite border."""
    m = Mesh(f"cliff {tall}", grain=0.012)
    n, r = CRAG_STEPS, m.rng
    bumps = np.array([[[r.uniform(-0.1, 0.1), r.uniform(-0.1, 0.1), r.uniform(-0.12, 0.12)] for _ in range(n)] for _ in range(n)])
    top = np.empty((n + 1, n + 1, 3))
    for i in range(n + 1):
        for j in range(n + 1):
            # A hair over the footprint, or the pixel pass opens a seam between tiles.
            top[i, j] = np.array([(w + 0.07) * (i / n - 0.5), (d + 0.07) * (j / n - 0.5), tall]) + bumps[i % n, j % n]
    crown(m, top, tall)
    crag(m, [top[n, j] for j in range(n, -1, -1)], np.array([1.0, 0, 0]), tall)
    crag(m, [top[i, n] for i in range(n + 1)], np.array([0, 1.0, 0]), tall)
    crag(m, [top[0, j] for j in range(n + 1)], np.array([0.0, 0, 0]), tall)
    crag(m, [top[i, 0] for i in range(n, -1, -1)], np.array([0.0, 0, 0]), tall)
    return m


def crown(m, top, tall):
    for i in range(CRAG_STEPS):
        for j in range(CRAG_STEPS):
            a, b, c, d = top[i, j], top[i + 1, j], top[i + 1, j + 1], top[i, j + 1]
            low = (a[2] + b[2] + c[2] + d[2]) / 4 < tall
            tint, shade = ("moss_stone", 0.80) if low else ("stone", 0.70)
            first, second = ((a, b, c), (a, c, d)) if (i + j) % 2 else ((a, b, d), (b, c, d))
            m.poly(list(first), tint, shade)
            m.poly(list(second), tint, shade)
    for x, y in ((0.2, -0.3), (-0.4, 0.45)):
        m.leaves((x, y, tall + 0.05), (0.22, 0.22, 0.06), "forest", 9, 0.1, 1.1)


def crag(m, rim, out, tall):
    """Broken strata down one side. The end columns stay put, so neighbours line up."""
    levels = max(int(tall / 0.55), 2)
    rows = [rim]
    for level in range(1, levels + 1):
        z = tall * (1 - level / levels)
        bulge = [m.rng.uniform(-0.04, 0.2) + 0.12 * level / levels for _ in rim[:-1]]
        lift = [m.rng.uniform(-0.08, 0.08) if level < levels else 0.0 for _ in rim[:-1]]
        bulge.append(bulge[0])
        lift.append(lift[0])
        rows.append([np.array([p[0], p[1], z + up]) + out * push for p, push, up in zip(rim, bulge, lift)])
    for level, (above, below) in enumerate(zip(rows, rows[1:])):
        k = 1 - level / levels
        for i in range(len(rim) - 1):
            tint = ("stone", "stone", "stone", "moss_stone")[(i * 7 + level * 3) % 4]
            a, b, c, d = above[i], above[i + 1], below[i + 1], below[i]
            m.poly([a, b, c], tint, 0.62 + 0.36 * k)
            m.poly([a, c, d], tint, 0.56 + 0.34 * k)


def cliff_low(w, d):
    return cliff(w, d, 0.8)


def rubble(w, d):
    m = Mesh("rubble")
    r = m.rng
    for _ in range(int(w * d * 5)):
        x, y = r.uniform(-w / 2, w / 2), r.uniform(-d / 2, d / 2)
        high = max(1 - (2 * abs(x) / w) ** 2, 0.15) * max(1 - (2 * abs(y) / d) ** 4, 0.2)
        s = r.uniform(0.18, 0.48)
        tint = r.choice(("stone", "stone_cool", "ash", "dirt"))
        parts.rock(m, (x, y, high * r.uniform(0.05, 1.0)), (s, s * 0.9, s * 0.8), tint, rough=0.25, detail=0)
    for _ in range(3):
        y = r.uniform(-d / 2 + 0.3, d / 2 - 0.3)
        m.beam((-w / 2, y, 0.3), (w / 2, y + r.uniform(-0.8, 0.8), r.uniform(0.7, 1.3)), 0.2, "oak_dark")
    m.ground_shade()
    return m


def along_axis(m, axis):
    """Everything below is modelled along x and swapped for the y variant."""
    if axis == "x":
        return m
    out = Mesh("along y")
    out.merge(m, turn=np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]]))
    return out


def stake(m, x, y, tall, r=0.135, shade=1.0):
    lean = m.rng.uniform(-0.05, 0.05)
    pts = [(x, y, 0), (x + lean, y, tall - 0.4), (x + lean * 1.4, y, tall)]
    m.tube(pts, [r, r * 0.92, 0.012], "weathered", sides=6, shade=shade)
    m.tube([(x + lean, y, tall - 0.385), (x + lean * 1.4, y, tall - 0.02)], [r * 0.9, 0.02], "oak_pale", sides=6, shade=shade * 0.7)


def palisade(axis):
    m = Mesh("palisade")
    for i, tall in enumerate((1.98, 2.12, 1.9, 2.06)):
        stake(m, -0.375 + i * 0.25, 0.02 * (-1) ** i, tall, shade=(0.92, 0.8, 0.98, 0.86)[i])
    for z in (0.6, 1.4):
        for y in (-0.15, 0.17):
            m.span((-0.5, y - 0.045, z - 0.07), (0.5, y + 0.045, z + 0.07), "oak_dark", bevel=0.0)
        m.tube([(0.12, 0.21, z - 0.12), (0.14, 0.23, z + 0.12)], 0.035, "linen", sides=4, shade=0.8)
    m.ground_shade()
    return along_axis(m, axis)


def fence(axis):
    m = Mesh("fence")
    m.box((0, 0, 0.45), (0.14, 0.14, 0.9), "weathered")
    m.span((-0.5, -0.04, 0.62), (0.5, 0.04, 0.74), "oak_pale", bevel=0.0, shade=0.9)
    m.beam((-0.5, 0.08, 0.36), (0.5, 0.08, 0.32), 0.1, "weathered")
    m.leaves((0.2, 0.12, 0.1), (0.2, 0.1, 0.15), "grass_dry", 12, 0.08)
    return along_axis(m, axis)


def gate(axis, state):
    m = Mesh(f"gate {state}")
    GATE_STATES[state](m)
    m.ground_shade(0.5, 0.75)
    return along_axis(m, axis)


def gate_posts(m, tall=2.65):
    for x in (-1.92, 1.92):
        m.box((x, 0, tall / 2), (0.32, 0.36, tall), "oak_dark", bevel=0.05)
        m.box((x, 0, tall + 0.06), (0.42, 0.46, 0.14), "oak", bevel=0.04)
        m.box((x, 0, 0.15), (0.48, 0.55, 0.3), "stone", bevel=0.08)
        for z in (0.9, 1.9):
            m.box((x, 0, z), (0.36, 0.4, 0.09), "iron", bevel=0.02)


def gate_leaf(m, hinge, way, boards=6, height=2.1, jagged=False):
    hinge, way = np.asarray(hinge, dtype=float), np.asarray(way, dtype=float)
    turn = rot_z(math.atan2(way[1], way[0]))
    wide = 1.74 / 6
    for i in range(boards):
        at = hinge + way * wide * (i + 0.5)
        tall = height * (m.rng.uniform(0.35, 0.9) if jagged else 1 - 0.03 * (i % 2))
        shade = 0.82 + 0.1 * (i % 3)
        m.box(at + (0, 0, 0.08 + tall / 2), (wide - 0.02, 0.12, tall), "oak", turn, bevel=0.03, shade=shade)
    reach = hinge + way * wide * boards
    out = turn @ np.array([0, 0.09, 0])
    for side in (-1, 1):
        low = 0.45 * (1 if not jagged else 0.7)
        m.beam(hinge + out * side + (0, 0, low), reach + out * side + (0, 0, low), 0.11, "iron")
        if not jagged:
            m.beam(hinge + out * side + (0, 0, 1.7), reach + out * side + (0, 0, 1.7), 0.11, "iron")
            m.beam(hinge + out * side + (0, 0, 0.5), reach + out * side + (0, 0, 1.65), 0.1, "oak_dark")


def gate_closed(m):
    gate_posts(m)
    gate_leaf(m, (-1.75, 0, 0), (1, 0, 0))
    gate_leaf(m, (1.75, 0, 0), (-1, 0, 0))
    m.box((0, 0.17, 1.1), (1.5, 0.14, 0.17), "oak_pale", bevel=0.04)
    for x in (-0.55, 0.55):
        m.box((x, 0.2, 1.1), (0.12, 0.2, 0.28), "iron_bright", bevel=0.02)


def gate_open(m):
    gate_posts(m)
    gate_leaf(m, (-1.75, 0.15, 0), (0.17, 0.985, 0))
    gate_leaf(m, (1.75, 0.15, 0), (-0.17, 0.985, 0))


def gate_broken(m):
    gate_posts(m, 2.3)
    gate_leaf(m, (-1.75, 0, 0), (0.8, 0.6, 0), boards=4, jagged=True)
    gate_leaf(m, (1.75, 0, 0), (-0.9, -0.43, 0), boards=3, jagged=True)
    r = m.rng
    for _ in range(12):
        at = (r.uniform(-1.4, 1.4), r.uniform(-0.8, 0.9), 0.06)
        m.box(at, (r.uniform(0.4, 0.9), 0.12, 0.07), "oak_pale", rot_z(r.uniform(0, 3.1)), bevel=0.02)


def gate_site(m):
    for x in (-1.92, 1.92):
        m.box((x, 0, 0.6), (0.28, 0.3, 1.2), "oak_pale", bevel=0.05)
    m.tube([(-1.8, 0, 1.05), (0, 0.05, 0.6), (1.8, 0, 1.05)], 0.03, "linen", sides=4)
    for i in range(4):
        m.box((-1.1 + 0.05 * i, 0.5 + 0.17 * (i % 2), 0.07 + 0.1 * (i // 2)), (1.1, 0.16, 0.1), "oak_pale")
    m.box((0.02, 0.06, 0.62), (0.06, 0.2, 0.2), "wool_ochre", rot_x(0.8))


GATE_STATES = {"closed": gate_closed, "open": gate_open, "broken": gate_broken, "site": gate_site}


def node_wood(empty):
    m = Mesh(f"node wood {empty}")
    stump(m, -0.45, -0.25, 0.3)
    if empty:
        for _ in range(16):
            at = (m.rng.uniform(-0.8, 0.8), m.rng.uniform(-0.6, 0.6), 0.03)
            m.box(at, (0.17, 0.07, 0.04), "oak_pale", rot_z(m.rng.uniform(0, 3)), bevel=0.01)
        return m
    parts.log_pile(m, 0.35, 0.05, along="y", long=1.4, r=0.17)
    parts.log(m, (-0.9, 0.5, 0.17), (0.0, 0.85, 0.2), 0.16)
    m.beam((-0.45, -0.25, 0.4), (-0.75, 0.1, 0.8), 0.07, "oak")
    m.box((-0.45, -0.22, 0.45), (0.1, 0.26, 0.16), "iron_bright", bevel=0.02)
    return m


def stump(m, x, y, r):
    m.tube([(x, y, 0), (x, y, 0.4)], [r * 1.2, r], "bark", sides=8)
    m.tube([(x, y, 0.4), (x, y, 0.425)], r * 0.8, "oak_pale", sides=8)


def node_food(empty):
    m = Mesh(f"node food {empty}")
    r = m.rng
    if empty:
        for i in range(18):
            a = i * 2.4
            m.tube([(0, 0, 0), (math.cos(a) * 0.55, math.sin(a) * 0.55, r.uniform(0.25, 0.6))], [0.03, 0.01], "bark", sides=3)
        m.leaves((0, 0, 0.15), (0.5, 0.5, 0.15), "grass_dry", 14, 0.1, 0.8)
        return m
    for x, y in ((-0.25, -0.1), (0.35, 0.05), (0.0, 0.35)):
        m.leaves((x, y, 0.38), (0.42, 0.42, 0.36), "leaf", 45, 0.11)
        for _ in range(9):
            a = r.uniform(-0.9, 2.5)
            at = (x + math.cos(a) * 0.4, y + math.sin(a) * 0.4, r.uniform(0.25, 0.65))
            m.ball(at, 0.085, "berry", detail=0)
    for x, y in ((-0.6, 0.5), (-0.4, 0.65)):
        m.tube([(x, y, 0), (x, y, 0.2)], 0.05, "bone", sides=5)
        m.ball((x, y, 0.22), (0.15, 0.15, 0.09), "wool_rust")
    return m


def node_ore(kind, empty):
    m = Mesh(f"node {kind} {empty}")
    r = m.rng
    if empty:
        for _ in range(11):
            s = r.uniform(0.12, 0.28)
            parts.rock(m, (r.uniform(-0.6, 0.6), r.uniform(-0.5, 0.5), s * 0.4), (s, s, s * 0.7), "ash", detail=0)
        return m
    for x, y, s in ((-0.2, -0.2, 0.62), (0.4, 0.15, 0.45), (-0.35, 0.4, 0.36)):
        parts.rock(m, (x, y, s * 0.5), (s, s * 0.9, s * 0.9), "ash" if kind == "silver" else "stone", detail=1)
        ore(m, kind, x, y, s)
    return m


def ore(m, kind, x, y, s):
    r = m.rng
    tint = "silver" if kind == "silver" else "rust_ore"
    for i in range(5):
        a = -0.5 + i * 0.65
        low = np.array([x + math.cos(a) * s * 0.6, y + math.sin(a) * s * 0.6, s * r.uniform(0.45, 1.0)])
        out = np.array([math.cos(a), math.sin(a), 0.8]) * r.uniform(0.2, 0.34)
        if kind == "silver":
            m.tube([low, low + out], [0.13, 0.01], tint, sides=4)
            m.tube([low + out * 0.4, low + out * 1.02], [0.06, 0.005], "moon", sides=4, kind="glow")
        else:
            m.box(low + out * 0.45, (0.22, 0.2, 0.17), tint, rot_z(a) @ rot_y(0.5), bevel=0.05)
            m.box(low + out * 0.6, (0.1, 0.1, 0.08), "iron_bright", rot_z(a + 1), bevel=0.02)


def contract_pack():
    m = Mesh("contract pack")
    m.box((0, 0, 0.36), (0.5, 0.66, 0.7), "leather", rot_y(-0.2), bevel=0.14)
    m.box((0.12, 0, 0.62), (0.4, 0.68, 0.24), "leather_dark", rot_y(-0.2), bevel=0.08)
    for y in (-0.18, 0.18):
        m.box((0.3, y, 0.4), (0.07, 0.09, 0.4), "leather_dark", rot_y(-0.2), bevel=0.02)
        m.box((0.35, y, 0.38), (0.05, 0.1, 0.1), "brass", bevel=0.01)
    m.tube([(0.05, -0.42, 0.8), (0.0, 0.42, 0.84)], 0.15, "wool_rust", sides=7)
    parts.sack(m, 0.45, 0.4, s=0.6)
    return m


def dropped_bag():
    m = Mesh("bag")
    m.ball((0, 0, 0.28), (0.42, 0.38, 0.34), "leather", detail=1, rough=0.08, floor=0)
    m.tube([(0, 0, 0.55), (0.05, 0, 0.75)], [0.1, 0.16], "leather", sides=7)
    m.tube([(0, 0, 0.56), (0.01, 0, 0.62)], 0.12, "linen", sides=7)
    m.ball((0.35, 0.3, 0.07), 0.08, "brass", detail=0)
    m.box((-0.25, 0.4, 0.05), (0.25, 0.14, 0.08), "oak_pale", rot_z(0.5))
    return m


def empty_sack():
    """Turned out and left: flat, mouth open, lining showing."""
    m = Mesh("empty sack")
    m.ball((-0.08, 0, 0.05), (0.31, 0.25, 0.07), "leather", detail=1, rough=0.2, floor=0)
    m.tube([(0.14, 0, 0.07), (0.31, 0.04, 0.1)], [0.11, 0.19], "leather_dark", sides=8)
    m.ball((0.3, 0.04, 0.1), (0.08, 0.15, 0.07), "bone", detail=1, rough=0.3, floor=0)
    m.tube([(0.12, -0.14, 0.04), (0.26, -0.27, 0.03), (0.4, -0.2, 0.03)], 0.035, "bone", sides=4)
    return m


def grave():
    """A long mound under a plain cross, edged with a few stones."""
    m = Mesh("grave")
    m.ball((0, 0, 0.06), (0.72, 0.36, 0.2), "dirt", detail=2, rough=0.06, floor=0)
    m.ball((0.05, 0, 0.08), (0.5, 0.24, 0.17), "mud", detail=1, rough=0.1, floor=0.03)
    for i in range(7):
        a = math.tau * i / 7 + 0.2
        parts.rock(m, (math.cos(a) * 0.74, math.sin(a) * 0.4, 0.05), (0.1, 0.09, 0.07), "stone")
    m.beam((-0.62, 0, 0), (-0.62, 0, 1.5), 0.13, "oak_pale")
    m.beam((-0.62, -0.38, 1.1), (-0.62, 0.38, 1.1), 0.12, "oak_pale")
    return m


def evidence_peg():
    """Something was lifted from here, and someone said so."""
    m = Mesh("evidence peg")
    m.tube([(0, 0, 0), (0.02, 0, 0.8)], [0.08, 0.055], "oak_pale", sides=5)
    m.ball((0.05, 0.02, 0.7), (0.13, 0.13, 0.09), "bone", detail=1, rough=0.25)
    m.tube([(0.07, 0.04, 0.68), (0.2, 0.14, 0.56), (0.22, 0.2, 0.36)], [0.08, 0.06, 0.02], "bone", sides=5)
    for i in range(4):
        a = math.tau * i / 4 + 0.6
        m.ball((math.cos(a) * 0.3, math.sin(a) * 0.3, 0.05), (0.08, 0.07, 0.06), "ash", detail=0, rough=0.2)
    return m


def job_done():
    """A night's work finished: three stones, the cut rope, a white rag."""
    m = Mesh("job done")
    for x, y, z, r in ((-0.15, 0, 0.14, 0.3), (0.05, 0.05, 0.4, 0.2), (0, 0, 0.6, 0.13)):
        parts.rock(m, (x, y, z), (r, r * 0.9, r * 0.62), "ash")
    m.tube([(0, 0, 0.6), (0.02, 0, 1.05)], [0.04, 0.025], "oak_pale", sides=5)
    m.ball((0.06, 0, 0.98), (0.12, 0.12, 0.1), "bone", detail=1, rough=0.25)
    m.tube([(0.08, 0.02, 0.96), (0.24, 0.14, 0.84), (0.26, 0.22, 0.6)], [0.09, 0.07, 0.02], "bone", sides=5)
    m.tube([(0.2, -0.28, 0.04), (0.4, -0.1, 0.04), (0.28, 0.18, 0.04), (0.42, 0.28, 0.04)], 0.05, "bone", sides=4)
    return m


def trap(sprung):
    m = Mesh(f"trap {sprung}")
    m.box((0, 0, 0.06), (0.55, 0.3, 0.1), "iron", bevel=0.03)
    for side in (-1, 1):
        rise = 1.15 if sprung else 0.12
        pts = []
        for i in range(8):
            a = math.pi * i / 7
            flat = math.sin(a) * 0.52
            pts.append(np.array([math.cos(a) * 0.5, side * flat * math.cos(rise), 0.12 + flat * math.sin(rise)]))
        for p, q in zip(pts, pts[1:]):
            m.beam(p, q, 0.09, "iron_bright", 0.85)
            tip = (p + q) / 2 + ((0, -side * 0.16, 0.04) if sprung else (0, 0, 0.18))
            m.tube([(p + q) / 2, tip], [0.055, 0.004], "silver", sides=4)
    for i in range(5):
        m.box((0.6 + i * 0.12, 0.05 * (-1) ** i, 0.04), (0.14, 0.06, 0.04), "iron", rot_z(0.4 * (-1) ** i), bevel=0.01)
    return m


def ash_line(broken):
    m = Mesh(f"ash {broken}")
    r = m.rng
    steps = 34
    for i in range(steps):
        a = math.tau * i / steps
        if broken and (i % 11) < 4:
            continue
        rad = 0.9 * r.uniform(0.93, 1.07)
        at = (math.cos(a) * rad, math.sin(a) * rad, 0.025)
        m.ball(at, (0.16, 0.16, 0.03), "bone" if i % 3 else "cloth_grey", detail=0, rough=0.3)
    if broken:
        for _ in range(24):
            at = (r.uniform(-0.8, 0.8), r.uniform(-0.8, 0.8), 0.02)
            m.ball(at, (0.07, 0.07, 0.02), "cloth_grey", detail=0)
    return m
