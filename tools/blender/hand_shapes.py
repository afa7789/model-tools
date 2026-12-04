"""Shapes for hand_unit scripts (geometry standard v2, docs/GEOMETRY-STANDARD-V2.md): the helpers the six pilot
scripts (tools/pilot2/*_blender.py) each had to invent, under one set of names.

    import hand_unit as H
    import hand_shapes as S
    CHEST = S.body([(1.3, 0.36, 0.30, 0.28), (1.8, 0.52, 0.40, 0.34), (2.1, 0.3, 0.24)])     # t, half width, front, back
    def make():
        S.loft("spine", ("tunic_lt", "tunic", "tunic_dk"), [CHEST(y) for y in (1.3, 1.8, 2.1)], sides=12, **CHEST.frame)
        S.band("spine", "strap", CHEST, [(-0.3, 1.4), (0.35, 2.0)], 0.15)
        S.joint("arm.L", "tunic", SHOULDER, 0.17, 0.15)
        S.limb("arm.L", "tunic", SHOULDER, ELBOW, 0.17, 0.13)

Conventions, as hand_unit's: points are family coordinates (x = side with L at +x, y = up, z = front), metres, tuples
or Vectors. A shape (loft, lathe, limb, hull, joint, box, wedge, profile, band, belt) takes (bone, tone, ...) first, makes
one rigid piece with H._piece and returns it. `tone` is one tone, or a (top, side, under) triple: the piece is then split
by facet normal (tritone) and the list of parts returned. cut, split and tritone take a piece that exists and rewrite it:
call them before H.soft, which keys weights by vertex index. ball, ring_points, body and on only return points.
"""
import itertools
import math
import random

import bmesh
import bpy
import hand_unit as H
from mathutils import Vector

X, Y, Z = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))      # side (L is +x), up, front
SIDES = ((1, "L"), (-1, "R"))
TOP, UNDER = 0.5, -0.3      # tritone: a facet whose normal rises above TOP is "top", one that sinks below UNDER is "under"
CORNERS = ((1, 1), (-1, 1), (-1, -1), (1, -1))


def K(p):
    """A family point as the Blender-space Vector the mesh is built in."""
    return H.to_blender(Vector(p))


def mirror(p, s):
    """The point on side s (+1 left, -1 right)."""
    return (s * p[0], p[1], p[2])


# ---------------------------------------------------------------------------------------------------------------------
# finishing: weld, face outward, tone
# ---------------------------------------------------------------------------------------------------------------------
def _done(bm, bone, tone):
    """Close a solid: weld (a zero-radius ring becomes a point), n-gons to triangles (a concave cap stays the outline
    drawn), normals outward, then one piece, or three by facet normal."""
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method="EAR_CLIP")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if isinstance(tone, str):
        return H._piece(bm, bone, tone)
    return tritone(H._piece(bm, bone, tone[1]), tone)


def _bone(obj):
    return next(bone for piece, bone in H.PIECES if piece is obj)


def _like(obj, bm, tone):
    """A new piece from bm on obj's bone, a rider's or held as obj is."""
    new = H._piece(bm, _bone(obj), tone)
    new["rider"], new["held"] = obj["rider"], obj["held"]
    return new


def tritone(obj, tones, top=TOP, under=UNDER):
    """Split a piece into up to three by facet normal: tones = (top, side, under). The planes of a mass stay readable
    at 20 px without a texture, and a dark body gets a lighter top for the match camera. Replaces obj, returns the
    parts (open shells: cut and split come first)."""
    src = bmesh.new()
    src.from_mesh(obj.data)
    src.normal_update()

    def pick(face):
        return tones[0] if face.normal.z > top else tones[2] if face.normal.z < under else tones[1]

    parts = []
    for tone in dict.fromkeys(tones):
        part = src.copy()
        part.normal_update()
        bmesh.ops.delete(part, geom=[f for f in part.faces if pick(f) != tone], context="FACES")
        if part.faces:
            parts.append(_like(obj, part, tone))
        else:
            part.free()
    src.free()
    H.PIECES[:] = [p for p in H.PIECES if p[0] is not obj]
    bpy.data.objects.remove(obj, do_unlink=True)
    return parts


def cut(obj, point, normal):
    """Slice off what lies beyond the plane (the side `normal` points to) and cap it: a big chamfer, a sloped armour
    face, a flat sole under a rounded mass. Returns obj."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    made = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-5, plane_co=K(point),
                                  plane_no=K(normal).normalized(), clear_outer=True)
    bmesh.ops.holes_fill(bm, edges=[e for e in made["geom_cut"] if isinstance(e, bmesh.types.BMEdge)], sides=0)
    if not bm.faces:
        bm.free()
        raise ValueError(f"cut: nothing of {obj.name} is left behind the plane at {tuple(point)}")
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method="EAR_CLIP")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(obj.data)
    bm.free()
    return obj


def split(obj, point, normal, gap=0.0, taper=(0, 0, 0), tone=None):
    """Cut a piece in two at the plane, both capped: returns (the part behind the plane, the part `normal` points to).
    `tone` paints the second part (a boot under a shin, a tip of another colour). `gap` opens a seam that wide at
    `point`; `taper` tilts the two faces apart along that vector, so the seam is a wedge that closes at one end (lava
    cracks: put a glowing core inside)."""
    n, lean, p = Vector(normal).normalized(), Vector(taper), Vector(point)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    other = _like(obj, bm, tone or obj["tone"])
    return cut(obj, p - n * gap / 2, n + lean), cut(other, p + n * gap / 2, lean - n)


# ---------------------------------------------------------------------------------------------------------------------
# sections and skins
# ---------------------------------------------------------------------------------------------------------------------
def _axes(run, side, front):
    """The side and front a piece running along `run` measures its sections by, when the script names none: x and z,
    or the next family axis when the piece runs along one of them."""
    if side is None:
        side = Z if abs(run.x) > 0.9 else X
    if front is None:
        front = next(a for a in (Z, Y, X) if abs(run.dot(a)) <= 0.9 and abs(a.dot(side)) < 0.9)
    return Vector(side), Vector(front)


def _frame(d, side, front, last=None):
    """(u, v) across the direction d: u toward `side`, v toward `front`, the same way round on every ring of a piece."""
    u = side - d * d.dot(side)
    if u.length < 1e-3:
        u = last - d * d.dot(last) if last is not None else front.cross(d)
    u.normalize()
    v = d.cross(u)
    return u, (-v if v.dot(front) < 0 else v)


def _outline(sides, shape):
    """The unit outline of a section: "poly" has a flat face to the front, "point" an edge to front and back (a blade),
    "rect" is a box section."""
    if shape == "rect":
        return CORNERS
    turn = math.pi / 2 if shape == "point" else math.pi / sides
    return [(math.cos(turn + i * 2 * math.pi / sides), math.sin(turn + i * 2 * math.pi / sides)) for i in range(sides)]


def _section(centre, u, v, dims, unit):
    if not isinstance(dims[0], (int, float)):           # an outline drawn in metres
        return [centre + u * a + v * b for a, b in dims[0]]
    rw, rf, rb = (tuple(dims) + (dims[-1],) * 2)[:3]
    return [centre + u * (rw * a) + v * ((rf if b > 0 else rb) * b) for a, b in unit]


def _rings(sections, sides, side, front, axis, shape, outline):
    centres = [Vector(s[0]) for s in sections]
    run = (Vector(axis) if axis is not None else centres[-1] - centres[0]).normalized()
    side, front = _axes(run, side, front)
    unit = outline or _outline(sides, shape)
    rings, u = [], None
    for i, s in enumerate(sections):
        d = run if axis is not None else (centres[min(i + 1, len(centres) - 1)] - centres[max(i - 1, 0)]).normalized()
        u, v = _frame(d, side, front, u)
        rings.append(_section(centres[i], u, v, s[1:], unit))
    return rings


def _skin(bm, rings):
    """Quads between consecutive rings of bmesh verts and a cap on each end."""
    n = len(rings[0])
    for a, b in itertools.pairwise(rings):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])


def loft(bone, tone, sections, sides=8, side=None, front=None, axis=None, shape="poly", outline=None):
    """One closed, flat-faceted skin through the sections: a trunk, a thigh, a boot, a stock. Every taper, chamfer ring
    and bulge is a section, so a mass is one designed solid, not stacked prisms. A section is
        (centre, half width[, half depth to the front[, half depth to the back]])      or      (centre, [(u, v), ...])
    the first sized on `sides` points (`shape`: "poly", "point", "rect") or on `outline`, a unit outline [(u, v)] of
    your own (a ribcage with a keel); the second an outline in metres, the same number of points on every section.
    u runs toward `side`, v toward `front` (default x and z, or the next axis for a piece that runs along one). Rings
    stand across the path (mitred), or all across `axis` when given. A zero half width ends the skin in a point."""
    bm = bmesh.new()
    rings = _rings(sections, sides, side, front, axis, shape, outline)
    _skin(bm, [[bm.verts.new(K(p)) for p in ring] for ring in rings])
    return _done(bm, bone, tone)


def ring_points(sections, sides=8, **frame):
    """The points of loft's rings without the skin, for hull: a boulder limb or a rock trunk is the hull of two or
    three rings, jittered."""
    kw = {"side": None, "front": None, "axis": None, "shape": "poly", "outline": None, **frame}
    return [p for ring in _rings(sections, sides, **kw) for p in ring]


def lathe(bone, tone, a, b, profile, sides=10):
    """A turned part on the axis a -> b: a barrel, a wheel, a chimney, a helmet, a canteen. profile = [(radius,
    position)], position as a share of a -> b (0 at a, 1 at b; outside 0..1 runs past the ends); radius 0 closes in a
    point."""
    a, b = Vector(a), Vector(b)
    return loft(bone, tone, [(a.lerp(b, t), r) for r, t in profile], sides, axis=b - a)


def limb(bone, tone, a, b, ra, rb, bend=None, swell=1.0, sides=8, **frame):
    """A tapered segment from joint a to joint b: an upper arm, a shin, a tail link. ra / rb are a radius or (half
    width, half depth front[, back]) at each end. `swell` scales the section two fifths of the way (a muscle belly, a
    calf), `bend` moves that section off the line (a bowed leg, a curved horn). Its ends are plain: put a joint on each
    pivot. `frame`: loft's side, front, shape, outline."""
    a, b, ra, rb = Vector(a), Vector(b), _dims(ra), _dims(rb)
    sections = [(a, *ra), (b, *rb)]
    if bend or swell != 1.0:
        mid = [(p + (q - p) * 0.4) * swell for p, q in zip(ra, rb)]
        sections.insert(1, (a.lerp(b, 0.4) + Vector(bend or (0, 0, 0)), *mid))
    return loft(bone, tone, sections, sides, **frame)


def _dims(r):
    return (r, r, r) if isinstance(r, (int, float)) else (tuple(r) + (r[-1],) * 2)[:3]


# ---------------------------------------------------------------------------------------------------------------------
# hulls
# ---------------------------------------------------------------------------------------------------------------------
def hull(bone, tone, points, jitter=0.0, seed=0):
    """The convex hull of designed points: a boulder, sloped armour, a skull, a fist. `jitter` moves every point in or
    out from the middle by up to that share (seeded: the same rock every build). Convex only: a wheel arch, a V blade
    or a recess is several pieces, or a cut."""
    pts = [Vector(p) for p in points]
    if jitter:
        rng, mid = random.Random(seed), sum(pts, Vector()) / len(pts)
        pts = [mid + (p - mid) * (1 + rng.uniform(-jitter, jitter)) for p in pts]
    bm = bmesh.new()
    made = bmesh.ops.convex_hull(bm, input=[bm.verts.new(K(p)) for p in pts])
    dead = {e for k in ("geom_interior", "geom_unused") for e in made[k] if isinstance(e, bmesh.types.BMVert)}
    bmesh.ops.delete(bm, geom=[v for v in dead if v.is_valid], context="VERTS")
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(4), verts=bm.verts[:], edges=bm.edges[:])
    return _done(bm, bone, tone)


def ball(centre, radii, n=14, axis=Y):
    """n points spread on an ellipsoid, for hull: radii = one radius or (across, along `axis`, across). Few points
    give a faceted knuckle, not a sphere."""
    r = (radii,) * 3 if isinstance(radii, (int, float)) else radii
    d = Vector(axis).normalized()
    u, v = _frame(d, *_axes(d, None, None))
    out = []
    for i in range(n):
        h = 1 - 2 * (i + 0.5) / n
        w, turn = math.sqrt(max(0.0, 1 - h * h)), i * 2.399963
        out.append(Vector(centre) + u * (r[0] * w * math.cos(turn)) + d * (r[1] * h) + v * (r[2] * w * math.sin(turn)))
    return out


def joint(bone, tone, pivot, ra, rb, grow=1.15, axis=Y, squash=1.0, n=14):
    """A mass centred on a pivot that both neighbouring limbs sink into, so no gap opens when the clips turn them: a
    shoulder cap, an elbow or knee ball, a boot collar. ra / rb are the two limbs' radii there (a number or loft
    dims); the ball is `grow` times the larger. `squash` flattens it along `axis` (a collar: axis = the limb's line,
    squash 0.5)."""
    r = max(max(_dims(ra)), max(_dims(rb))) * grow
    return hull(bone, tone, ball(pivot, (r, r * squash, r), n, axis))


# ---------------------------------------------------------------------------------------------------------------------
# blocks and plates
# ---------------------------------------------------------------------------------------------------------------------
def _bevel(bm, offset):
    """Chamfer every real edge by `offset` (one flat segment: facets, not rounding)."""
    if not offset:
        return
    bm.normal_update()
    sharp = [e for e in bm.edges if e.calc_face_angle(0.0) > 0.1]
    bmesh.ops.bevel(bm, geom=sharp, offset=offset, offset_type="OFFSET", segments=1, profile=0.5, affect="EDGES",
                    clamp_overlap=True)


def box(bone, tone, centre, size, bevel=0.03, axes=(X, Y, Z), taper=1.0):
    """A chamfered block: a pouch, a buckle, an eye, a hatch. size is along each of `axes` (turn them to lay it on a
    surface: axes = (across, along, normal) with the normal from on()); `taper` shrinks its face on the third axis."""
    c, (ax, ay, az) = Vector(centre), (Vector(a).normalized() for a in axes)
    hx, hy, hz = (s / 2 for s in size)
    bm = bmesh.new()
    _skin(bm, [[bm.verts.new(K(c + ax * (a * hx * k) + ay * (b * hy * k) + az * (e * hz))) for a, b in CORNERS]
               for e, k in ((-1, 1.0), (1, taper))])
    _bevel(bm, bevel)
    return _done(bm, bone, tone)


def profile(bone, tone, outline, thickness, origin=(0, 0, 0), u=Z, v=Y, bevel=0.0):
    """A 2D outline [(a, b)] (any shape, concave too) drawn in the plane through `origin` spanned by u and v, extruded
    to `thickness` (half each side): a rifle stock, a blade, an armour plate, a fin, a jaw seen from the side."""
    o, u, v = Vector(origin), Vector(u).normalized(), Vector(v).normalized()
    half = u.cross(v).normalized() * thickness / 2
    bm = bmesh.new()
    _skin(bm, [[bm.verts.new(K(o + u * a + v * b + half * k)) for a, b in outline] for k in (-1, 1)])
    _bevel(bm, bevel)
    return _done(bm, bone, tone)


def wedge(bone, tone, centre, size, bevel=0.02, axes=(X, Y, Z)):
    """A chamfered ramp: full height (second axis) at its back, falling to an edge at the far end of the third axis,
    flat underneath: a toe cap, a glacis, a visor, a shoulder slope. size is along each of `axes`."""
    _, ay, az = (Vector(a).normalized() for a in axes)
    hy, hz = size[1] / 2, size[2] / 2
    return profile(bone, tone, [(-hz, -hy), (hz, -hy), (-hz, hy)], size[0], centre, az, ay, bevel)


# ---------------------------------------------------------------------------------------------------------------------
# a body and what lies on it
# ---------------------------------------------------------------------------------------------------------------------
def body(rows, origin=(0, 0, 0), along=Y, side=X, front=Z):
    """The section function of a round body, shared by its loft and by what lies on it. rows = [(t, half width, half
    depth front[, back])], t in metres along `along` from `origin` (an upright trunk: t is the height; a wolf's trunk:
    along=Z, front=Y, so "front" is its back and "back" its belly). Returns sec(t, grow=0) -> a loft section, the rows
    interpolated and grown by `grow` metres; sec.frame is loft's keywords:
        S.loft(bone, tone, [sec(t) for t in ...], sides=12, **sec.frame)"""
    rows = sorted((r[0], *_dims(r[1:])) for r in rows)

    def sec(t, grow=0.0):
        t = min(max(t, rows[0][0]), rows[-1][0])
        a, b = next((p, q) for p, q in itertools.pairwise(rows) if t <= q[0])
        k = (t - a[0]) / (b[0] - a[0])
        return (sec.origin + sec.along * t, *(a[i] + (b[i] - a[i]) * k + grow for i in (1, 2, 3)))

    sec.origin, sec.along, sec.side, sec.front = Vector(origin), Vector(along), Vector(side), Vector(front)
    sec.frame = {"axis": sec.along, "side": sec.side, "front": sec.front}
    return sec


def _at(sec, x, t, face, off=0.0):
    """The point of the body's elliptical surface at (x across, t along), on its front (face 1) or back (-1), `off`
    metres proud of it."""
    _, rw, rf, rb = sec(t)
    depth = (rf if face > 0 else rb) * math.sqrt(max(0.0, 1.0 - (x / rw) ** 2))
    return sec.origin + sec.along * t + sec.side * x + sec.front * (face * (depth + off))


def on(sec, x, t, face=1):
    """(point, outward normal) of the body's surface at (x across, t along), front (face 1) or back (-1): where a
    pouch, a medal or a spine plate sits, and the third axis of its box."""
    e = 0.01
    n = (_at(sec, x + e, t, face) - _at(sec, x - e, t, face)).cross(_at(sec, x, t + e, face) - _at(sec, x, t - e, face))
    n.normalize()
    return _at(sec, x, t, face), (n if n.dot(sec.front) * face > 0 else -n)


def band(bone, tone, sec, path, width, face=1, lift=0.035, sink=0.05, steps=4):
    """A strap or a plate lying ON a body, along path = [(x across, t along)] over its front (face 1) or back (-1): a
    bandolier, a harness, a coat front, a sash. It stands `lift` proud of the surface and `sink` into it, so there is
    no gap and no flat board through a curved chest. The surface is the ellipse of sec's rows: the loft's facets lie
    up to 4% inside it at 12 sides (sink covers that); it does not follow a body lofted with its own outline, and a
    path must stay inside the body's width."""
    pts = [Vector(a).lerp(Vector(b), k / steps) for a, b in itertools.pairwise(path) for k in range(steps)] + [Vector(path[-1])]
    bm = bmesh.new()
    rings = []
    for i, p in enumerate(pts):
        run = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        across = Vector((-run.y, run.x)) * width / 2
        rings.append([bm.verts.new(K(_at(sec, e.x, e.y, face, off)))
                      for e, off in ((p + across, -sink), (p - across, -sink), (p - across, lift), (p + across, lift))])
    _skin(bm, rings)
    return _done(bm, bone, tone)


def belt(bone, tone, sec, t0, t1, lift=0.03, sides=12):
    """A band right round the body from t0 to t1, `lift` proud of it, its two edges chamfered: a belt, a collar, a
    cuff, a hoop. Give it the body loft's `sides` so its facets follow the body's."""
    edge = min(0.025, (t1 - t0) / 4)
    rows = ((t0, lift * 0.3), (t0 + edge, lift), (t1 - edge, lift), (t1, lift * 0.3))
    return loft(bone, tone, [sec(t, grow) for t, grow in rows], sides, **sec.frame)


def membrane(bone, tone, hub, rim, thick=0.035):
    """Wing or web membrane: a fan of triangles from the hub through the rim points, with thickness. The rim need
    not be planar, so it can billow and fold on the fingers. Give it a value apart from body and bone."""
    bm = bmesh.new()
    h = bm.verts.new(K(hub))
    vs = [bm.verts.new(K(q)) for q in rim]
    for a, b in itertools.pairwise(vs):
        bm.faces.new((h, a, b))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def sheet(bone, tone, grid, thick=0.05):
    """Cloth with thickness through a grid of points (rows of equal length): cape, sail, banner, skirt panel. It can
    billow both ways; a zigzag last row is a torn hem."""
    bm = bmesh.new()
    rows = [[bm.verts.new(K(p)) for p in row] for row in grid]
    for a, b in itertools.pairwise(rows):
        for i in range(len(a) - 1):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)
