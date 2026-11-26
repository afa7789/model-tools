"""Plain numpy mesh builder in game coordinates (x east, y south, z up)."""

import itertools
import math
import random
import zlib

import numpy as np

from . import palette


def rng_for(name):
    return random.Random(zlib.crc32(name.encode()))


def rot_x(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def rot_y(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rot_z(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def unit(v):
    return v / max(np.linalg.norm(v), 1e-9)


def _icosahedron():
    f = (1 + math.sqrt(5)) / 2
    v = [(-1, f, 0), (1, f, 0), (-1, -f, 0), (1, -f, 0), (0, -1, f), (0, 1, f),
         (0, -1, -f), (0, 1, -f), (f, 0, -1), (f, 0, 1), (-f, 0, -1), (-f, 0, 1)]
    faces = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4),
             (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8),
             (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    return [unit(np.array(p, dtype=float)) for p in v], faces


def _subdivide(verts, faces):
    verts = list(verts)
    middle = {}

    def between(a, b):
        key = (min(a, b), max(a, b))
        if key not in middle:
            middle[key] = len(verts)
            verts.append(unit(verts[a] + verts[b]))
        return middle[key]

    out = []
    for a, b, c in faces:
        ab, bc, ca = between(a, b), between(b, c), between(c, a)
        out += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
    return verts, out


_spheres = [_icosahedron()]
for _ in range(2):
    _spheres.append(_subdivide(*_spheres[-1]))


METALS = ("iron", "iron_bright", "silver", "brass")


class Mesh:
    """Faces carry a colour and a material; vertices carry bone weights."""

    def __init__(self, name="mesh", grain=0.05):
        self.rng = rng_for(name)
        self.grain = grain
        self.verts = []
        self.faces = []
        self.colours = []
        self.kinds = []
        self.weights = []
        self.bone = "root"
        # Faces marked crisp keep their points when a close-up subdivides the rest.
        self.hard = False
        self.crisp = []
        # Flat faces are never subdivided either, and are shaded in hard planes, so a brow or a jaw keeps its edges in a close-up.
        self.flat = False
        self.planes = []
        # Hair strands ride along as loose vertices, so the rig carries them like any other point.
        self.strands = []
        self.strand_radius = []
        self.strand_colour = []

    def add(self, verts, faces, colour, shade=1.0, kind="lit", weights=None):
        start = len(self.verts)
        self.verts.extend(np.asarray(p, dtype=float) for p in verts)
        self.weights.extend(weights or [{self.bone: 1.0}] * len(verts))
        if kind == "lit" and isinstance(colour, str) and colour in METALS:
            kind = "metal"
        base = palette.linear(colour, shade) if isinstance(colour, str) else np.asarray(colour) * shade
        self.crisp.extend([self.hard] * len(faces))
        self.planes.extend([self.flat] * len(faces))
        for face in faces:
            vary = 1.0 + self.rng.uniform(-self.grain, self.grain) * 2 if kind in ("lit", "metal") else 1.0
            self.faces.append(tuple(start + i for i in face))
            self.colours.append(np.clip(base * vary, 0, 1))
            self.kinds.append(kind)

    def array(self):
        return np.array(self.verts).reshape(-1, 3)

    def solid(self):
        """Which vertices belong to the skin: everything but the hairs."""
        keep = np.ones(len(self.verts), bool)
        for first, count in self.strands:
            keep[first: first + count] = False
        return keep

    def strand(self, points, radii, colours, weights):
        """One hair: root first. Radius and colour are per point; the faces never see it."""
        self.strands.append((len(self.verts), len(points)))
        self.verts.extend(np.asarray(p, dtype=float) for p in points)
        self.weights.extend(weights)
        self.strand_radius.extend(radii)
        self.strand_colour.extend(colours)

    def merge(self, other, move=(0, 0, 0), turn=None, scale=1.0):
        start = len(self.verts)
        verts = other.array() * scale
        if turn is not None:
            verts = verts @ turn.T
        self.strands.extend((first + start, count) for first, count in other.strands)
        self.strand_radius.extend(other.strand_radius)
        self.strand_colour.extend(other.strand_colour)
        self.verts.extend(verts + np.asarray(move, dtype=float))
        self.weights.extend(other.weights)
        self.faces.extend(tuple(start + i for i in face) for face in other.faces)
        self.colours.extend(other.colours)
        self.kinds.extend(other.kinds)
        self.crisp.extend(other.crisp)
        self.planes.extend(other.planes)

    # --- primitives

    def box(self, centre, size, colour, turn=None, bevel=0.03, taper=1.0, shade=1.0, kind="lit"):
        h = np.array(size, dtype=float) / 2
        b = min(bevel, h.min() * 0.6)
        verts, faces = _chamfered(h, b)
        scale = np.where(verts[:, 2:3] > 0, taper, 1.0)
        verts[:, :2] *= scale
        if turn is not None:
            verts = verts @ turn.T
        self.add(verts + np.asarray(centre), faces, colour, shade, kind)

    def span(self, lo, hi, colour, bevel=0.03, taper=1.0, shade=1.0, kind="lit"):
        lo, hi = np.array(lo, dtype=float), np.array(hi, dtype=float)
        self.box((lo + hi) / 2, hi - lo, colour, None, bevel, taper, shade, kind)

    def tube(self, points, radii, colour, sides=8, shade=1.0, kind="lit", bones=None, squash=1.0, phase=0.0):
        pts = [np.asarray(p, dtype=float) for p in points]
        radii = radii if isinstance(radii, (list, tuple)) else [radii] * len(pts)
        verts, weights, side = [], [], None
        for i, point in enumerate(pts):
            along = unit(pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)])
            side = _perpendicular(along, side)
            other = np.cross(along, side)
            for k in range(sides):
                a = math.tau * (k + phase) / sides
                verts.append(point + (side * math.cos(a) + other * math.sin(a) * squash) * radii[i])
                weights.append(bones[i] if bones else {self.bone: 1.0})
        self.add(verts, _tube_faces(len(pts), sides), colour, shade, kind, weights)

    def beam(self, a, b, width, colour, shade=1.0):
        self.tube([a, b], width * math.sqrt(0.5), colour, sides=4, shade=shade, phase=0.5)

    def ball(self, centre, radii, colour, detail=1, rough=0.0, turn=None, shade=1.0, kind="lit", floor=None):
        sphere, faces = _spheres[detail]
        verts = np.array(sphere) * np.broadcast_to(radii, 3)
        if rough:
            verts *= np.array([[1 + self.rng.uniform(-rough, rough)] for _ in sphere])
        if turn is not None:
            verts = verts @ turn.T
        verts += np.asarray(centre)
        if floor is not None:
            verts[:, 2] = np.maximum(verts[:, 2], floor)
        self.add(verts, faces, colour, shade, kind)

    def leaves(self, centre, radii, colour, count, size=0.17, shade=1.0):
        """A clump of little tilted cards: reads as foliage after the pixel pass."""
        centre, radii, rng = np.asarray(centre), np.broadcast_to(radii, 3), self.rng
        for _ in range(count):
            out = unit(np.array([rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0.25, 1)]))
            at = centre + out * radii * rng.uniform(0.72, 1.02)
            normal = unit(out + np.array([0, 0, 0.5]))
            a = _perpendicular(normal, np.array([rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1)]))
            b = np.cross(normal, a)
            s = size * rng.uniform(0.7, 1.3)
            lift = shade * (0.82 + 0.28 * (out[2] + 1) / 2) * rng.uniform(0.92, 1.08)
            self.add([at - a * s, at - b * s * 0.55, at + a * s, at + b * s * 0.55], [(0, 1, 2, 3)], colour, lift)

    def poly(self, verts, colour, shade=1.0, kind="lit", weights=None):
        self.add(verts, [tuple(range(len(verts)))], colour, shade, kind, weights)

    def ground_shade(self, height=0.7, low=0.62):
        """Cheap contact occlusion: darkens faces close to the ground."""
        verts = self.array()
        for i, face in enumerate(self.faces):
            if self.kinds[i] not in ("lit", "metal"):
                continue
            z = verts[list(face), 2].mean()
            k = min(max(z / height, 0.0), 1.0)
            self.colours[i] = self.colours[i] * (low + (1 - low) * k)


def _chamfered(h, b):
    """Eight corners, three vertices each, one per pulled-in axis."""
    signs = list(itertools.product((-1, 1), repeat=3))
    verts = []
    for sign in signs:
        for axis in range(3):
            inset = np.full(3, b)
            inset[axis] = 0
            verts.append(np.array(sign) * (h - inset))
    vid = {(sign, axis): 3 * i + axis for i, sign in enumerate(signs) for axis in range(3)}
    faces = [tuple(vid[(s, a)] for a in range(3)) for s in signs]
    for axis in range(3):
        faces.extend(_side_faces(axis, vid))
        faces.extend(_edge_faces(axis, vid, signs))
    return np.array(verts), faces


def _side_faces(axis, vid):
    return [tuple(vid[(s, axis)] for s in _face_ring(axis, side)) for side in (-1, 1)]


def _face_ring(axis, side):
    ring = []
    for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        sign = [u, v]
        sign.insert(axis, side)
        ring.append(tuple(sign))
    return ring


def _edge_faces(axis, vid, signs):
    others = [a for a in range(3) if a != axis]
    out = []
    for start in signs:
        if start[axis] != -1:
            continue
        end = list(start)
        end[axis] = 1
        end = tuple(end)
        out.append((vid[(start, others[0])], vid[(end, others[0])], vid[(end, others[1])], vid[(start, others[1])]))
    return out


def _perpendicular(along, previous):
    guess = previous if previous is not None else np.array([0, 0, 1.0])
    if abs(np.dot(guess, along)) > 0.97 * np.linalg.norm(guess):
        guess = np.array([1.0, 0, 0]) if abs(along[0]) < 0.9 else np.array([0, 1.0, 0])
    return unit(guess - along * np.dot(guess, along))


def _tube_faces(rings, sides):
    faces = []
    for r in range(rings - 1):
        for k in range(sides):
            n = (k + 1) % sides
            faces.append((r * sides + k, r * sides + n, (r + 1) * sides + n, (r + 1) * sides + k))
    last = (rings - 1) * sides
    faces += [tuple(range(sides - 1, -1, -1)), tuple(range(last, last + sides))]
    return faces
