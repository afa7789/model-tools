"""Unit models built by hand from the approved concept sheet: faceted wedge pieces, each rigid on one bone
of a rig family (tools/blender/rig_families), the family's clips keyed the way anim_refresh keys them, one
64x64 palette texture with a flat colour per piece.

A unit is a script in tools/blender/units/<id>.py:

    import hand_unit as H
    PALETTE = {"tunic": 0x565A4C, ...}                 # tone -> sRGB hex, read off the sheet
    def make():
        H.frustum("spine", "tunic", (0, 1.3, 0), (0, 2.0, 0), (0.45, 0.37), (0.54, 0.39))
    H.build("hfoo", "biped", PALETTE, make, joints={"arm.L": ((0.56, 2.02, 0), (0.56, 1.5, 0))})

    blender -b --factory-startup -P tools/blender/units/<id>.py -- <out.glb>

Coordinates are the families': x left (+) / right (-), y up, z front, metres (a biped stands about 2.7).
`joints` moves a family bone's head and tail onto the model's own joint; the bone keeps its parent and
should keep its rest direction, since the clips turn it from there.
"""
import contextlib
import functools
import math
import pathlib
import sys

import bmesh
import bpy
from mathutils import Matrix, Quaternion, Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import anim_refresh as AR  # noqa: E402
import build_unit as BU  # noqa: E402
import rig_poses as P  # noqa: E402

CELLS = 8           # the palette is CELLS x CELLS flat cells
HANDS = pathlib.Path(__file__).resolve().parents[2] / "data/hand_grip.tsv"     # unit_id, hand (anim_refresh.held's words), note
PIECES = []         # (object, bone)
HELD = {"miss": None}   # _hold's result for the unit being built: worst miss of the other hand, forearm lengths
WEIGHTS = {}        # object name -> {vertex index: {bone: weight}} for the few soft pieces
RIDING = {"on": False, "held": False}       # pieces made inside riding() belong to a mount's rider, held(): its weapon


def to_blender(p):
    return Vector((p[0], -p[2], p[1]))


def _ring(centre, u, v, radii, sides):
    ru, rv = radii
    if sides == 4:
        return [centre + u * x + v * y for x, y in ((ru, rv), (-ru, rv), (-ru, -rv), (ru, -rv))]
    step = 2 * math.pi / sides
    return [centre + u * ru * math.cos((i + 0.5) * step) + v * rv * math.sin((i + 0.5) * step) for i in range(sides)]


@contextlib.contextmanager
def riding():
    """Pieces made inside are the rider's though they sit on the mount's bones (legs astride the saddle, reins, a coat
    skirt): build(rider=k) scales them with the rider."""
    RIDING["on"] = True
    try:
        yield
    finally:
        RIDING["on"] = False


@contextlib.contextmanager
def held():
    """Pieces made inside are a rider's weapon or banner: build(rider=k) moves them with the grown hand (the tail of
    their bone) but keeps their size, so the unit's footprint (and the collision radius measured from it) holds."""
    RIDING["held"] = True
    try:
        yield
    finally:
        RIDING["held"] = False


def _piece(bm, bone, tone):
    mesh = bpy.data.meshes.new(tone)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(f"{tone}.{len(PIECES)}", mesh)
    bpy.context.collection.objects.link(obj)
    obj["tone"] = tone
    obj["rider"] = int(RIDING["on"] or bone.startswith("rider."))
    obj["held"] = int(RIDING["held"])
    PIECES.append((obj, bone))
    return obj


def frustum(bone, tone, a, b, ra, rb, sides=8):
    """A tapered prism from a to b, rigid on `bone`, painted `tone`. ra / rb are (half width, half depth)
    at each end, measured across x and across the other axis; 4 sides is a tapered box, more is a polygon
    with a flat face to the front."""
    a, b = to_blender(a), to_blender(b)
    d = (b - a).normalized()
    u = Vector((1, 0, 0)) - d * d.x
    u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
    v = d.cross(u)
    bm = bmesh.new()
    low, high = ([bm.verts.new(p) for p in _ring(c, u, v, r, sides)] for c, r in ((a, ra), (b, rb)))
    for i in range(sides):
        j = (i + 1) % sides
        bm.faces.new((low[i], low[j], high[j], high[i]))
    bm.faces.new(low[::-1])
    bm.faces.new(high)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _piece(bm, bone, tone)


def box(bone, tone, centre, size):
    """An upright box: size is (x, y, z)."""
    x, y, z = centre
    half = (size[0] / 2, size[2] / 2)
    return frustum(bone, tone, (x, y - size[1] / 2, z), (x, y + size[1] / 2, z), half, half, sides=4)


def chain(bones, tone, points, radii, sides=6):
    """Consecutive frusta through `points`, radii[i] = (half width, half depth) at points[i]: a curved blade,
    a horn, a tail, a neck. `bones` is one bone for all segments or one per segment."""
    names = [bones] * (len(points) - 1) if isinstance(bones, str) else list(bones)
    return [frustum(names[i], tone, points[i], points[i + 1], radii[i], radii[i + 1], sides)
            for i in range(len(points) - 1)]


def arrow_bone(parent, wrist, toward, name="arrow"):
    """The `extras` row of an arrow held in the hand on `parent` (a forearm): a prop bone from the wrist along
    `toward` (the forearm's own line, so a draw that lays the forearm at the target lays the arrow there). With
    build(thrown=name) it leaves at the shot and a new one is in the hand by the end of the clip."""
    d = Vector(toward).normalized()
    return (name, parent, tuple(wrist), tuple(Vector(wrist) + d * 0.5))


def arrow(row, shaft, tip, feather, length=1.0):
    """The pieces of the arrow of arrow_bone's `row`: nock and feathers behind the hand, the head ahead of it."""
    name, _, head, tail = row
    d = (Vector(tail) - Vector(head)).normalized()

    def at(t):
        return tuple(Vector(head) + d * t)
    frustum(name, shaft, at(-0.15), at(length - 0.3), (0.03, 0.03), (0.03, 0.03), sides=4)
    frustum(name, tip, at(length - 0.3), at(length - 0.15), (0.065, 0.065), (0.008, 0.008), sides=4)
    frustum(name, feather, at(-0.15), at(0.02), (0.075, 0.02), (0.035, 0.02), sides=4)


def lifted(p, pivot, degrees):
    """The point p (x, y, z) turned `degrees` nose-up (forward toward up) about the axis across the body through
    pivot (y, z): a head drawn lower than the unit carries it, turned as one piece about where it meets the neck."""
    a = math.radians(degrees)
    dy, dz = p[1] - pivot[0], p[2] - pivot[1]
    return (p[0], pivot[0] + dz * math.sin(a) + dy * math.cos(a), pivot[1] + dz * math.cos(a) - dy * math.sin(a))


def wheel(bone, tone, centre, radius, width, sides=12):
    """A wheel lying on its axle (the x axis), centred on `centre`: put the wheel bone's head there."""
    x, y, z = centre
    return frustum(bone, tone, (x - width / 2, y, z), (x + width / 2, y, z), (radius, radius), (radius, radius), sides)


def wheel_marks(bone, spoke, lug, centre, radius, side, lugs=5):
    """What makes a turning wheel read (hmtm's): spokes in a cross and an off-centre rivet on the outer face at
    `centre` (side +1 = the wheel's outside is +x), and `lugs` blocks round the rim. A plain many-sided disc shows no
    turn at all; the rivet and the odd lug count tell the way it turns at the sheet's eight frames a loop."""
    x, y, z = centre
    for size in ((0.05, 2 * radius * 0.86, 0.08), (0.05, 0.08, 2 * radius * 0.86)):
        box(bone, spoke, (x, y, z), size)
    box(bone, lug, (x + side * 0.02, y + radius * 0.4, z + radius * 0.4), (0.05, radius * 0.18, radius * 0.18))
    for i in range(lugs):
        a = 2 * math.pi * i / lugs
        box(bone, lug, (x - side * 0.04, y + (radius + 0.005) * math.cos(a), z + (radius + 0.005) * math.sin(a)),
            (0.14, radius * 0.16, radius * 0.16))


def panel(bone, tone, points, thickness=0.03):
    """A thin flat plate with the outline `points` (coplanar, any order around the outline): a wing
    membrane, a cloak, a fin, a banner."""
    pts = [to_blender(p) for p in points]
    centre = sum(pts, Vector()) / len(pts)
    normal = sum(((pts[i] - centre).cross(pts[(i + 1) % len(pts)] - centre) for i in range(len(pts))), Vector())
    half = normal.normalized() * thickness / 2
    bm = bmesh.new()
    front, back = [bm.verts.new(p + half) for p in pts], [bm.verts.new(p - half) for p in pts]
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        bm.faces.new((front[i], front[j], back[j], back[i]))
    bm.faces.new(front)
    bm.faces.new(back[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _piece(bm, bone, tone)


def soft(obj, weigh):
    """Blend one piece between bones: weigh((x, y, z) in family coordinates) -> {bone: weight}."""
    WEIGHTS[obj.name] = {v.index: weigh((v.co.x, v.co.z, -v.co.y)) for v in obj.data.vertices}
    return obj


ROUND = 50.0        # degrees: a rounded piece's edges sharper than this stay crisp (the caps of a frustum)


def rounded(obj):
    """Shade one piece smooth round its section (a liquid body, a bubble): its long edges are blended, its caps and
    any edge over ROUND degrees stay crisp. Everything else in a unit keeps flat facets."""
    obj["rounded"] = 1
    return obj


def _shade(obj):
    """Flat facets, or (rounded) smooth faces with the sharp edges marked so the exporter splits them."""
    if not obj.get("rounded"):
        for poly in obj.data.polygons:
            poly.use_smooth = False
        return
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    for face in bm.faces:
        face.smooth = True
    for edge in bm.edges:
        edge.smooth = len(edge.link_faces) == 2 and edge.calc_face_angle() <= math.radians(ROUND)
    bm.to_mesh(obj.data)
    bm.free()


def _palette(palette, out):
    names = list(palette)
    if len(names) > CELLS * CELLS:
        raise SystemExit(f"palette has {len(names)} tones, the atlas holds {CELLS * CELLS}")
    size, cell = 64, 64 // CELLS
    img = bpy.data.images.new("palette", size, size, alpha=False)
    px = []
    for y in range(size):
        for x in range(size):
            i = (y // cell) * CELLS + x // cell
            rgb = palette[names[i]] if i < len(names) else 0
            px += [((rgb >> shift) & 0xFF) / 255.0 for shift in (16, 8, 0)] + [1.0]
    img.pixels = px
    img.filepath_raw = str(out.with_suffix(".palette.png"))
    img.file_format = "PNG"
    img.save()
    img.pack()
    mat = bpy.data.materials.new("paint")
    mat.use_nodes = True
    tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image, tex.interpolation = img, "Closest"
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    mat.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.9
    return mat, {n: ((i % CELLS + 0.5) / CELLS, (i // CELLS + 0.5) / CELLS) for i, n in enumerate(names)}


def _skin(obj, bone):
    custom = WEIGHTS.get(obj.name)
    if custom is None:
        obj.vertex_groups.new(name=bone).add(range(len(obj.data.vertices)), 1.0, "REPLACE")
        return
    groups = {}
    for index, weights in custom.items():
        for name, weight in weights.items():
            groups.setdefault(name, obj.vertex_groups.new(name=name) if name not in groups else groups[name])
            groups[name].add([index], weight, "REPLACE")


def _decimated(obj, ratio):
    """A piece collapsed to `ratio` of its faces: a unit modelled rich first, then cut to its budget piece by piece
    (after the join the flat UVs and the rigid skin would smear across pieces)."""
    bpy.context.view_layer.objects.active = obj
    obj.modifiers.new("budget", "DECIMATE").ratio = ratio
    bpy.ops.object.modifier_apply(modifier="budget")


def _join(palette, out, decimate=None):
    mat, cells = _palette(palette, out)
    bpy.ops.object.select_all(action="DESELECT")
    for obj, bone in PIECES:
        if decimate and len(obj.data.polygons) > 12:        # a box or a 4-sided wedge has nothing to give
            _decimated(obj, decimate)
        _shade(obj)
        for loop in obj.data.uv_layers.new(name="UVMap").data:
            loop.uv = cells[obj["tone"]]
        obj.data.materials.append(mat)
        _skin(obj, bone)
        obj.select_set(True)
    bpy.context.view_layer.objects.active = PIECES[0][0]
    bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    body.name = "body"
    return body


FAMILY_REST = {}    # arm bone -> its rest orientation in the family's own skeleton (_family_rest)
FAMILY_FRAMES = {}  # every bone -> its rest orientation in the family's own skeleton (_limp)


def _arm_bone(name):
    return name.endswith((".L", ".R")) and name[:-2].endswith("arm")       # arm, forearm, a rider's


def _family_rest():
    """The family's own arm bones at rest (their orientation), before the unit's joints move them."""
    rig = BU.build_armature()
    FAMILY_REST.clear()
    FAMILY_REST.update({b.name: b.matrix_local.to_3x3() for b in rig.data.bones if _arm_bone(b.name)})
    FAMILY_FRAMES.clear()
    FAMILY_FRAMES.update({b.name: b.matrix_local.to_3x3() for b in rig.data.bones})
    data = rig.data
    bpy.data.objects.remove(rig)
    bpy.data.armatures.remove(data)


def _turns(arm):
    """{arm bone: (family rest -> unit rest) as a quaternion, in the unit bone's frame}. A unit's arm is modelled
    where its sheet draws it (a forearm folded up to carry a staff), the clips are keyed for the family's hanging
    arm: turned by these, a clip's rotation moves the unit's bone as it moves the family's, seen from outside."""
    return {b.name: (b.matrix_local.to_3x3().inverted() @ FAMILY_REST[b.name]).to_quaternion()
            for b in arm.data.bones if b.name in FAMILY_REST}


def _family_grip(arm, grip, own=False):
    """The grips (blades in the unit's forearm frames) in the family's forearm frames: the strikes are solved on
    the family's arm, where the weapon must lie as it lies in the world at rest."""
    out, bones = dict(grip), arm.data.bones
    for bone in bones:
        blade = grip.get(bone.name[-1]) if bone.name.endswith(("forearm.L", "forearm.R")) else None
        if blade and any(blade) and bone.name in FAMILY_REST:
            out[bone.name[-1]] = tuple(FAMILY_REST[bone.name].inverted() @ bone.matrix_local.to_3x3() @ Vector(blade))
        elif not blade and bone.name.endswith(("forearm.L", "forearm.R")) and bone.name in FAMILY_REST:
            # a bare hand strikes along the UNIT's forearm (rig_strike axis): an arm drawn bent ahead of the family's
            # hanging one otherwise ends every punch and cast that much higher
            out["axis." + bone.name[-1]] = tuple(FAMILY_REST[bone.name].inverted() @ bone.matrix_local.to_3x3() @ Vector((0, 1, 0)))
    for side in "LR":
        # a rider's arms are modelled in the pose (the one role a riding family has holds them at the unit's rest):
        # its strikes are solved on the unit's own arm (rig_strike._own), given as it lies in the family's frames
        # `own`: a standing unit asks for the same (build(own_arm=True)): an arm modelled far from the family's hanging
        # one (a fist raised to hold a weight on a rope) had its wrist land behind the shoulder in a chop's wind-up.
        # "limb.<side>": the same for every standing arm, used only by the strikes that ask for it (rig_strike "own")
        limb = [bones.get(f"rider.{part}.{side}") or (own and bones.get(f"{part}.{side}")) for part in ("arm", "forearm")]
        if all(b and b.name in FAMILY_REST for b in limb):
            out["own." + side] = tuple(c for b in limb for c in FAMILY_REST[b.name].inverted() @ (b.tail_local - b.head_local))
        limb = [bones.get(f"{part}.{side}") for part in ("arm", "forearm")]
        if all(b and b.name in FAMILY_REST for b in limb):
            out["limb." + side] = tuple(c for b in limb for c in FAMILY_REST[b.name].inverted() @ (b.tail_local - b.head_local))
    return out


def _as_family(arm, act, turns):
    """Re-key a strike's arm bones so each turns in the world as the family's does (_turns)."""
    arm.animation_data.action = act
    curves = [f for layer in act.layers for s in layer.strips for cb in s.channelbags for f in cb.fcurves]
    frames = sorted({round(k.co[0]) for f in curves for k in f.keyframe_points})
    keys = []
    for frame in frames:
        bpy.context.scene.frame_set(frame)
        keys.append({name: q @ arm.pose.bones[name].rotation_quaternion @ q.inverted() for name, q in turns.items()})
    last = {}
    for frame, pose in zip(frames, keys):
        for name, q in pose.items():
            q.make_compatible(last.get(name, q))
            last[name] = q
            arm.pose.bones[name].rotation_quaternion = q
            arm.pose.bones[name].keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


DROPPED = (0.85, -0.12, 0.45)    # out to its side, a little behind (the ground under a rider on its back), toward the head: where a fallen rider's weapon points, as its trunk sees it
DROP_BY = 0.4       # share of the death clip by which the weapon arm has dropped


def _dropped(arm, act, grip, where=None):
    """A rider's weapon arm in the reference's death: it starts as the unit carries it and drops out to the rider's
    own side, the weapon laid out past the shoulder, by DROP_BY of the clip. The reference's dying arm, keyed for an
    arm that hangs, turned an arm modelled raised with the weapon ahead across the rider: on the first frame the blade
    lay through its own head (a pop from the idle), and it ended inside the fallen rider and the mount. The arm turns
    as one piece about the shoulder, in the trunk's frame: laid on its back, the rider has the weapon on the ground
    beside it. `where` (build(dropped=)): a standing unit asks for the same on its own arm, and says where the weapon
    points once it lies (out to its side, behind, toward the head, as its trunk sees it; DROPPED for a rider): the
    family's death starts with the arms hanging, so a staff carried in the role's hold swung level in the first frame.
    `where` "ground": the direction is searched (_on_ground): one direction for every staff left the staffs of most
    casters standing 2-3 m up beside the corpse, the hand being wherever the rigid arm put it."""
    side = BU.sibling("rig_strike").hands({"hands": "one"}, grip)[1]
    upper, fore = (arm.pose.bones.get(f"rider.{part}.{side}") or (where and arm.pose.bones.get(f"{part}.{side}")) for part in ("arm", "forearm"))
    blade = (grip or {}).get(side)
    if not upper or not fore or not blade or not any(blade):
        return
    rest = upper.bone.matrix_local.to_3x3()
    line = (fore.bone.matrix_local.to_3x3() @ Vector(blade)).normalized()

    def turned(out, ahead, up, roll=0.0):
        aim = Vector((out if side == "L" else -out, -ahead, up)).normalized()
        turn = line.rotation_difference(aim)
        if roll:        # then about the laid line (through the shoulder): a crook/crescent head lies flat, not on edge
            turn = Quaternion(aim, math.radians(roll)) @ turn
        return (rest.inverted() @ turn.to_matrix() @ rest).to_quaternion()

    first, last = (int(round(f)) for f in act.frame_range)
    for cb in (cb for layer in act.layers for strip in layer.strips for cb in strip.channelbags):
        for curve in [f for f in cb.fcurves if f.data_path.startswith((f'pose.bones["{upper.name}"]', f'pose.bones["{fore.name}"]'))]:
            cb.fcurves.remove(curve)
    arm.animation_data.action = act
    by = first + max(2, round((last - first) * DROP_BY))
    down = _on_ground(arm, upper, fore, (first, by, last), turned, line) if where == "ground" else turned(*(where or DROPPED))
    for frame in range(first, by + 1):
        t = (frame - first) / (by - first)
        upper.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(down, t * t * (3 - 2 * t))
        fore.rotation_quaternion = (1, 0, 0, 0)
        for bone in (upper, fore):
            bone.keyframe_insert("rotation_quaternion", frame=frame)
    for bone in (upper, fore):
        bone.keyframe_insert("rotation_quaternion", frame=last)
        bone.rotation_quaternion = (1, 0, 0, 0)
    arm.animation_data.action = None


GROUND_TRIES = 96       # directions tried for a weapon laid on the ground (_on_ground)
GROUND_ROLLS = (0.0, 90.0, 180.0, 270.0)        # and rolls about the laid line (where the fist and forearm end up)
GROUND_CROSS = 0.01     # metres of height one weapon face through the body costs (_on_ground)
GROUND_HEADWARD = 2.0   # metres of height a weapon pointing toward the feet costs, per unit of the cosine (_on_ground)
GROUND_TURN = 0.005     # metres of height a degree of the arm's turn past GROUND_FREE costs (the arm wheels round the staff)
GROUND_FREE = 90.0


def _on_ground(arm, upper, fore, frames, turned, line):
    """The turn of a dropped arm (turned(out, ahead, up, roll) -> the upper arm's) that lays what the forearm holds
    lowest beside the body on the last frame of the death: of GROUND_TRIES directions x GROUND_ROLLS, the one whose
    highest weapon vertex is least above the body's floor, a weapon point under that floor counting double (the death
    is settled on its lowest vertex: a staff driven into the ground would lift the corpse), every weapon face through
    the body GROUND_CROSS more, and the weapon (`line`, in the forearm's rest) pointing toward the feet GROUND_HEADWARD
    more, both on every frame of the drop as _dropped keys it (`frames`: first, dropped by, last) and on the last. The
    lowest lay alone was a REVERSAL on 17 of 18 staff casters (upper arm turned 124-178 degrees, head toward the feet):
    the swing to it ran the staff end over end through the legs. Turned no further than the body falls, the staff
    follows it and lies past the head; the roll puts the fist where the staff can lie lowest. A turn past GROUND_FREE
    costs GROUND_TURN a degree (half a turn wheels the whole arm round the staff in the fall)."""
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    parts = {o.name: _drop_parts(o, fore.name, upper.name) for o in meshes}
    trunk = (arm.pose.bones.get("pelvis"), arm.pose.bones.get("head"))
    along = fore.bone.matrix_local.to_3x3().inverted() @ line

    def measured(frame):
        return _drop_measured(frame, meshes, parts, fore, along, trunk)

    def cost(q, weapon, floor, crossed, headward):
        turn = math.degrees(2 * math.acos(min(1.0, abs(q.w))))
        return (max(weapon) - floor + 2 * max(0.0, floor - min(weapon)) + GROUND_CROSS * crossed
                + GROUND_HEADWARD * max(0.0, -headward) + GROUND_TURN * max(0.0, turn - GROUND_FREE)), turn

    def dropping(q, first, by):       # (faces crossed, worst headward) over the drop as _dropped keys it
        crossed, worst = 0, 1.0
        for frame in range(first + 1, by + 1):
            t = (frame - first) / (by - first)
            upper.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(q, t * t * (3 - 2 * t))
            _, _, n, h = measured(frame)
            crossed, worst = crossed + n, min(worst, h)
        return crossed, worst

    first, by, last_frame = frames
    best = None
    for (x, y, z), roll in ((d, roll) for d in _sphere(GROUND_TRIES) for roll in GROUND_ROLLS):
        q = turned(x, y, z, roll)
        upper.rotation_quaternion, fore.rotation_quaternion = q, (1, 0, 0, 0)
        weapon, floor, crossed, headward = measured(last_frame)
        if not weapon:
            return q
        if best is not None and cost(q, weapon, floor, crossed, headward)[0] >= best[0]:
            continue        # the drop itself is measured only for a lay that could win
        n, worst = dropping(q, first, by)
        total, turn = cost(q, weapon, floor, crossed + n, min(headward, worst))
        if best is None or total < best[0]:
            best = (total, q, turn, roll, crossed + n, max(weapon) - floor, min(headward, worst))
    upper.rotation_quaternion, fore.rotation_quaternion = (1, 0, 0, 0), (1, 0, 0, 0)
    print(f"ON_GROUND {upper.name}: turn {best[2]:.0f} deg, roll {best[3]:.0f}, crossings {best[4]}, weapon top "
          f"{best[5]:.2f} m over the floor, headward >= {best[6]:.2f}", flush=True)
    return best[1]


def _sphere(n):
    """n directions spread evenly over the sphere (Fibonacci), as (x, y, z)."""
    for k in range(n):
        z = 1 - 2 * (k + 0.5) / n
        a = k * math.pi * (3 - math.sqrt(5))
        r = math.sqrt(1 - z * z)
        yield r * math.cos(a), r * math.sin(a), z


def _drop_parts(obj, fore, upper, held=()):
    """(vertices on the forearm `fore` and the bones in `held` (props under it), their faces, the faces of the body
    without that arm) of a skinned mesh."""
    names = {g.index: g.name for g in obj.vertex_groups}
    top = [names[max(v.groups, key=lambda e: e.weight).group] if v.groups else "" for v in obj.data.vertices]
    polys = [p.vertices[:] for p in obj.data.polygons]
    mine = {fore, *held}
    return ({v for v, t in enumerate(top) if t in mine}, [p for p in polys if all(top[i] in mine for i in p)],
            [p for p in polys if not any(top[i] in mine or top[i] == upper for i in p)])


def _drop_measured(frame, meshes, parts, fore, along, trunk):
    """On `frame` as posed now: (weapon vertex heights, the body's floor, weapon faces through the body, the weapon
    line `along` (forearm rest frame) dotted with the trunk's pelvis -> head; 1 without those bones)."""
    bpy.context.scene.frame_set(frame)
    bpy.context.view_layer.update()
    weapon, body, crossed = [], [], 0
    for o in meshes:
        ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
        mine, held, rest = parts[o.name]
        co = [ev.matrix_world @ v.co for v in ev.data.vertices]
        for i, c in enumerate(co):
            (weapon if i in mine else body).append(c.z)
        if held and rest:
            crossed += len(BVHTree.FromPolygons(co, held).overlap(BVHTree.FromPolygons(co, rest)))
    pelvis, head = trunk
    headward = 1.0
    if pelvis and head:
        headward = (fore.matrix.to_3x3() @ along).normalized().dot((head.head - pelvis.head).normalized())
    return weapon, min(body), crossed, headward


FLAT_FROM, FLAT_TO = 0.35, 0.7     # shares of the death clip over which the chest is laid down (the reference's fall)


def _flattened(arm, act):
    """The family's death laid flat: the reference ends on its back with the chest raised (10 degrees on the family,
    15-25 on a robed figure whose coat props its hips), which reads as a stiff body propped on an elbow, not a corpse.
    The spine is turned at the waist, over the fall (FLAT_FROM to FLAT_TO of the clip), until the waist -> neck line of
    the last frame lies level; the head and the arms go down with it. AR.settle lifts the body back onto the floor."""
    spine, head = arm.pose.bones.get("spine"), arm.pose.bones.get("head")
    if not spine or not head:
        return
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    bpy.context.scene.frame_set(last)
    line = head.head - spine.head           # armature space
    level = Vector((line.x, line.y, 0.0))
    if level.length < 1e-6 or line.z <= 0.0:
        arm.animation_data.action = None
        return
    was = spine.rotation_quaternion.copy()
    spine.matrix = Matrix.Translation(spine.head) @ line.rotation_difference(level).to_matrix().to_4x4() @ Matrix.Translation(-spine.head) @ spine.matrix
    delta = was.inverted() @ spine.rotation_quaternion
    start, end = (first + round((last - first) * share) for share in (FLAT_FROM, FLAT_TO))
    keyed = []
    for frame in range(first, last + 1):
        bpy.context.scene.frame_set(frame)
        keyed.append(spine.rotation_quaternion.copy())
    for frame, q in zip(range(first, last + 1), keyed):
        t = min(max((frame - start) / max(end - start, 1), 0.0), 1.0)
        spine.rotation_quaternion = q @ Quaternion((1, 0, 0, 0)).slerp(delta, t * t * (3 - 2 * t))
        spine.keyframe_insert("rotation_quaternion", frame=frame)
    spine.rotation_quaternion = (1, 0, 0, 0)
    arm.animation_data.action = None


LIMP_BY = 0.5      # share of the death clip by which the arms lie as the family's lie (the reference's fall)
LIMP_ROLLS = 24    # turns of a held weapon about the forearm tried for the corpse (_limp)
LIMP_TURN = 200.0  # degrees the forearm may roll on the way down (further reads as a twirl of the wrist)
LIMP_SPREADS = (0.5, 0.75, 1.0)    # shares of the reference's arm turns the corpse may keep, the least that fits first:
SPREAD_SINK = 0.02                 # flung wide they read as poles from the match camera; how far an arm may sink (m)
LIMP_UNDER = 5.0  # metres of height a metre of weapon under the corpse's floor costs (_laid_roll: settle floats the corpse)
LIMP_GAIN = 0.3   # metres lower a hand holding something still (no weapon: bolas, a shield on the chest) must lie to be rolled


def _limp(arm, act, grip, skip=None):
    """The family's death with the unit's arms lying as the FAMILY's lie, not turned as they turn. The reference keys
    each arm bone's turn from the family's hanging rest; on an arm modelled raised (a big fist carried up, a weapon
    held ahead) the same turn from its own rest locked the arm straight up off the corpse like a pole (n00K, n012,
    h034, u008...). Here every arm bone starts as the idle carries it (no pop from a role's hold) and goes, by LIMP_BY
    of the clip, to lie as the family's arm lies relative to its parent, part of its turn kept (_spread; the reference's
    flail of the first frames, turned on a held weapon, threw a gun upright and a spear down through the feet; its arms
    flung wide read from the match camera as poles off the corpse). A weapon held on the forearm is
    turned about the forearm on the way (_laid_roll) to lie lowest beside the body: a sword hung through the floor, a
    hammer stood up under the corpse. `skip`: the side _dropped keys itself."""
    pbs = arm.pose.bones
    sides = [(side, chain) for side, chain in ((s, [pbs.get(f"arm.{s}"), pbs.get(f"forearm.{s}")]) for s in "LR")
             if side != skip and all(b and b.parent and b.name in FAMILY_FRAMES and b.parent.name in FAMILY_FRAMES for b in chain)]
    if not sides:
        return
    first, last = (int(round(f)) for f in act.frame_range)
    by = first + max(2, round((last - first) * LIMP_BY))
    idle = bpy.data.actions.get("idle")
    carried = _sampled(arm, idle, [int(round(idle.frame_range[0]))]).popitem()[1] if idle else None
    poses = _sampled(arm, act, range(first, last + 1))
    ease = {f: (lambda t: t * t * (3 - 2 * t))(min(1.0, (f - first) / (by - first))) for f in poses}
    limp, rolls = {}, {}
    for side, chain in sides:
        blade = (grip or {}).get(side)
        armed = bool(blade)     # a weapon, or a hand that holds something still (bolas, a shield): rolled to lie
        for k in LIMP_SPREADS:      # the least spread that keeps the arm (and what it holds, rolled to lie) off the floor
            limp.update(_limp_keys(chain, k, poses, carried, ease))
            if armed:
                rolls[chain[1].name], under = _laid_roll(arm, *chain, poses, limp, ease, 0.0 if any(blade) else LIMP_GAIN)
            else:
                under = _sunk(arm, chain, poses[last], limp, last)
            if under <= SPREAD_SINK:
                break
        print(f"LIMP arm.{side}: spread {k:.2f} of the reference's turns, {under:.2f} m under the corpse's floor", flush=True)
    arm.animation_data.action = act
    for (name, f), q in sorted(limp.items(), key=lambda e: e[0][1]):
        pbs[name].rotation_quaternion = q @ Quaternion((0, 1, 0), math.radians(rolls.get(name, 0.0)) * ease[f])
        pbs[name].keyframe_insert("rotation_quaternion", frame=f)
    for pb in pbs:
        pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
    arm.animation_data.action = None


def _limp_keys(chain, spread, poses, carried, ease):
    """{(bone, frame): turn} of the arm `chain` going from the idle's carry (`carried`) to lying as the family's arm
    lies with `spread` of the reference's turn kept, by `ease` per frame."""
    out = {}
    for b in chain:
        flat = _lies(b)
        held = carried[b.name][0] if carried else poses[min(poses)][b.name][0]
        for f, pose in poses.items():
            down = flat @ Quaternion((1, 0, 0, 0)).slerp(pose[b.name][0], spread)
            if held.dot(down) < 0:
                down.negate()
            out[(b.name, f)] = held.slerp(down, ease[f])
    return out


def _sunk(arm, chain, pose, limp, frame):
    """Metres the arm `chain` (with what hangs from its forearm) lies under the rest of the corpse's floor on `frame`
    (posed as `pose`, the arms as `limp` has them): a long arm tucked in went into the ground and settle lifted the
    whole corpse onto it."""
    upper, fore = chain
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    parts = {o.name: _drop_parts(o, fore.name, upper.name, [upper.name, *(c.name for c in fore.children_recursive)]) for o in meshes}
    arm.animation_data.action = None
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = pose[pb.name]
    for (name, f), q in limp.items():
        if f == frame:
            arm.pose.bones[name].rotation_quaternion = q
    limb, floor, _, _ = _drop_measured(frame, meshes, parts, fore, Vector((0, 1, 0)), (None, None))
    return max(0.0, floor - min(limb)) if limb else 0.0


def _lies(b):
    """The local turn that makes the unit's bone `b` lie in its parent as the family's bone lies in the family's."""
    unit, parent = b.bone.matrix_local.to_3x3(), b.parent.bone.matrix_local.to_3x3()
    return (unit.inverted() @ parent @ FAMILY_FRAMES[b.parent.name].inverted() @ FAMILY_FRAMES[b.name]).to_quaternion()


def _sampled(arm, action, frames):
    """{frame: {bone: (rotation, location)}} of `action`, every bone from rest on each frame."""
    arm.animation_data.action = action
    out = {}
    for frame in frames:
        for pb in arm.pose.bones:
            pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
        bpy.context.scene.frame_set(frame)
        out[frame] = {pb.name: (pb.rotation_quaternion.copy(), pb.location.copy()) for pb in arm.pose.bones}
    return out


def _laid_roll(arm, upper, fore, poses, limp, ease, gain=0.0):
    """(degrees about the forearm's own line, metres it then lies under the corpse's floor): the roll, turned in as
    the arm goes limp (`ease` per frame), that lays what the forearm holds lowest beside the body on the last frame of
    the death (`poses`: the clip's, the arms `limp`): the highest weapon vertex over the body's floor, a weapon point
    under that floor LIMP_UNDER times more (settle lifts the whole corpse onto it: it floats) and every weapon face
    through the body GROUND_CROSS more (as _on_ground). Either way round to that roll is tried (up to LIMP_TURN): on
    the way the weapon must not go under the rest floor either (a spear held ahead swung down through the feet)."""
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    parts = {o.name: _drop_parts(o, fore.name, upper.name, [c.name for c in fore.children_recursive]) for o in meshes}
    arm.animation_data.action = None
    last = max(poses)
    measured = functools.partial(_held_measured, arm, meshes, parts, fore, poses, limp, ease)
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
    weapon, floor, _, _ = _drop_measured(last, meshes, parts, fore, Vector((0, 1, 0)), (None, None))
    if not weapon:
        return 0.0, 0.0
    ground = min(min(weapon), floor)
    transit = [f for f in sorted(poses) if 0.0 < ease[f] < 1.0]
    best = unrolled = None
    for k in range(LIMP_ROLLS):
        roll = 360.0 * k / LIMP_ROLLS
        weapon, floor, crossed = measured(last, roll)
        top, under = max(weapon) - floor, max(0.0, floor - min(weapon))
        laid = top + LIMP_UNDER * under + GROUND_CROSS * crossed
        for way in (w for w in (roll, roll - 360.0) if abs(w) <= LIMP_TURN):
            path = sum(LIMP_UNDER * max(0.0, ground - min(measured(f, way)[0])) for f in transit)
            best = min(best or (laid + path, way, crossed, top, path, under), (laid + path, way, crossed, top, path, under),
                       key=lambda c: (round(c[0], 6), abs(c[1])))
        unrolled = unrolled or best
    if best[0] - GROUND_CROSS * best[2] > unrolled[0] - GROUND_CROSS * unrolled[2] - gain:
        best = unrolled         # `gain`: a roll must lay it that much lower (faces through aside: a shield on the chest) to be worth the turn
    print(f"LIMP {fore.name}: roll {best[1]:.0f} deg, weapon top {best[3]:.2f} m over the floor, crossings {best[2]}, "
          f"under the floor on the way {best[4] / LIMP_UNDER:.2f} m (sum over the frames)", flush=True)
    return best[1], best[5]


def _held_measured(arm, meshes, parts, fore, poses, limp, ease, frame, roll):
    """_drop_measured's (weapon heights, body floor, faces through) on `frame` posed as `poses` with the arms `limp` and
    the forearm `fore` turned `roll` degrees about its line, as far as the arm has gone limp (`ease`)."""
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = poses[frame][pb.name]
    for (name, f), q in limp.items():
        if f == frame:
            arm.pose.bones[name].rotation_quaternion = q
    fore.rotation_quaternion = limp[(fore.name, frame)] @ Quaternion((0, 1, 0), math.radians(roll) * ease[frame])
    return _drop_measured(frame, meshes, parts, fore, Vector((0, 1, 0)), (None, None))[:3]


def _level(head, tail):
    return P.flipped([b - a for a, b in zip(P.bp(head), P.bp(tail))])


def _unflip(arm, family):
    """Roll half a turn each bone (arms aside) that Blender frames the other way round from its family bone: one of the
    two lies level and straight ahead (rig_poses.flipped), the other does not. The clips are keyed on the family's
    frames, so such a bone pitched backwards in every one of them (a beast's back drawn level dipped where the family's
    rises, a level head nodded up). Arms are re-keyed from their own rest instead (_turns)."""
    names = [name for name, (head, tail) in BU.BONE_MAP.items()
             if not _arm_bone(name) and _level(head, tail) != _level(*family[name])]
    if not names:
        return
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    for name in names:
        arm.data.edit_bones[name].roll = math.pi
    bpy.ops.object.mode_set(mode="OBJECT")


def _grown(p, seat, k):
    return tuple(c + k * (q - c) for q, c in zip(p, seat))


def _rider_grown(k):
    """Scale the rider (rider.* bones, and every piece made on them or inside riding()) by k about its seat, the head
    of rider.spine: the mount keeps its size, the rider reads in proportion to it. A weapon made inside held() only
    follows its hand (the tail of its bone)."""
    seat = BU.BONE_MAP["rider.spine"][0]
    hands = {n: to_blender(_grown(t, seat, k)) - to_blender(t) for n, (_, t) in BU.BONE_MAP.items()}
    BU.BONES = [(n, p, *((_grown(h, seat, k), _grown(t, seat, k)) if n.startswith("rider.") else (h, t)))
                for n, p, h, t in BU.BONES]
    BU.BONE_MAP = {name: (head, tail) for name, _, head, tail in BU.BONES}
    centre = to_blender(seat)
    for obj, bone in ((o, b) for o, b in PIECES if o.get("rider")):
        for v in obj.data.vertices:
            v.co = v.co + hands[bone] if obj.get("held") else centre + (v.co - centre) * k


def _rider_hand(hand, k):
    """The table's blades ("R:out,forward,up") of a rider grown by k."""
    words = []
    for word in (hand or "").split(";"):
        side, _, aim = word.partition(":")
        if aim.count(",") == 2:
            aim = ",".join(f"{float(c) * k:.3f}" for c in aim.split(","))
        words.append(f"{side}:{aim}" if aim else side)
    return ";".join(words) if hand else hand


def _armature(family, joints, extras, rider=None):
    BU.load_family(family, extras)
    _family_rest()
    unknown = set(joints or ()) - {b[0] for b in BU.BONES}
    if unknown:
        raise SystemExit(f"joints name bones the {family} family lacks: {sorted(unknown)}")
    own = dict(BU.BONE_MAP)
    BU.BONES = [(name, parent, *(joints or {}).get(name, (head, tail))) for name, parent, head, tail in BU.BONES]
    BU.BONE_MAP = {name: (head, tail) for name, _, head, tail in BU.BONES}
    if rider:
        _rider_grown(rider)
    used = {bone for _, bone in PIECES} | {b for w in WEIGHTS.values() for per in w.values() for b in per}
    missing = used - set(BU.BONE_MAP)
    if missing:
        raise SystemExit(f"pieces sit on bones the {family} family lacks: {sorted(missing)}")
    arm = BU.build_armature()
    _unflip(arm, own)
    return arm


TWO_HANDED = ("chop_2h", "slice_2h", "stab_2h", "spin_2h", "shoot_2h", "burst_2h", "hipfire_sweep")
ON_WEAPON = 0.6     # forearm lengths off the weapon's line within which a resting hand counts as holding it


def _two_handed(picks):
    """Names of the unit's actions that are two-handed strikes, from its picks ({slot: "clip+clip"})."""
    out = []
    for slot in ("attack", "spin", "swing"):
        clips = [c for c in str((picks or {}).get(slot) or "").split("+") if c and c != "-"]
        out += [slot + (str(i + 1) if i else "") for i, clip in enumerate(clips) if clip in TWO_HANDED]
    return out


def _holding(arm, grip):
    """(main side, other side) when the unit's rest pose has its other hand ON the weapon its main hand holds (the
    other wrist within ON_WEAPON forearm lengths of the blade's line), else None: a one-handed or bare rest pose."""
    main = BU.sibling("rig_strike").hands({"hands": "one"}, grip)[1]
    blade = (grip or {}).get(main)
    other = "L" if main == "R" else "R"
    bones = arm.data.bones
    if not blade or not any(blade) or not {f"forearm.{main}", f"forearm.{other}", f"arm.{other}"} <= set(bones.keys()):
        return None
    line = (bones[f"forearm.{main}"].matrix_local.to_3x3() @ Vector(blade)).normalized()
    d = bones[f"forearm.{other}"].tail_local - bones[f"forearm.{main}"].tail_local
    off = (d - line * d.dot(line)).length
    return (main, other) if off <= ON_WEAPON * bones[f"forearm.{other}"].length else None


def _hold(arm, grip, picks):
    """Keep the other hand on a two-handed weapon through the unit's two-handed strikes. The strikes are solved on the
    family's hanging arms and re-keyed as turns from the unit's own rest: the main arm carries the weapon there, but the
    other arm, sent after the FAMILY's main hand, left the weapon of a unit modelled with both hands on it (a rifle
    levelled ahead, a bayonet in low guard). Here the other arm is solved on the unit itself: a point fixed on the main
    forearm (where the other wrist rests on the weapon) is the target of a two-bone IK, baked frame by frame into the
    other arm's own keys. Returns the worst miss left, in forearm lengths (a thrust past the arm's reach), or None when
    the unit has no two-handed strike or does not rest with both hands on the weapon."""
    sides, names = _holding(arm, grip), _two_handed(picks)
    actions = [a for a in bpy.data.actions if a.name in names]
    if not sides or not actions:
        return None
    main, other = sides
    upper, fore = arm.pose.bones[f"arm.{other}"], arm.pose.bones[f"forearm.{other}"]
    target = bpy.data.objects.new("grip", None)
    bpy.context.collection.objects.link(target)
    target.parent, target.parent_type, target.parent_bone = arm, "BONE", f"forearm.{main}"
    bpy.context.view_layer.update()
    target.matrix_world = arm.matrix_world @ Matrix.Translation(fore.bone.tail_local)      # the other wrist at rest
    ik = fore.constraints.new("IK")
    ik.target, ik.chain_count = target, 2
    scene, miss = bpy.context.scene, 0.0
    for act in actions:
        arm.animation_data.action = act
        first, last = (int(round(f)) for f in act.frame_range)
        solved = {}
        for frame in range(first, last + 1):
            scene.frame_set(frame)
            bpy.context.view_layer.update()
            solved[frame] = (upper.matrix.copy(), fore.matrix.copy())
            wrist = arm.matrix_world @ (fore.matrix @ Vector((0, fore.bone.length, 0)))
            miss = max(miss, (wrist - target.matrix_world.translation).length / fore.bone.length)
        ik.mute = True
        for frame, (m_upper, m_fore) in solved.items():
            scene.frame_set(frame)
            upper.matrix = m_upper
            bpy.context.view_layer.update()
            fore.matrix = m_fore
            bpy.context.view_layer.update()
            for bone in (upper, fore):
                bone.keyframe_insert("rotation_quaternion", frame=frame)
        ik.mute = False
    fore.constraints.remove(ik)
    bpy.data.objects.remove(target)
    arm.animation_data.action = None
    return miss


# A unit's own wings on a family whose clips never key wings (a biped with wings, `extras` wing<N>.upper/.lower): per
# clip (name prefix): beats over the clip, flap (degrees, tip up/down) and fold (degrees, tip swept back) of the beat.
# Light: a slow breathe in the idle, a beat in the walk, one wide beat in a strike or a cast, folded down in death.
WING_BEAT = {"idle": (1, 7.0, 6.0), "walk": (2, 18.0, 4.0), "attack": (1, 26.0, 0.0), "spin": (2, 22.0, 0.0),
             "swing": (1, 22.0, 0.0), "spell": (2, 20.0, 0.0)}
WING_DROOP = (-28.0, 32.0)      # death: flap and fold reached at the last frame


def _moving_bones(act):
    """Bones an action really turns or moves (the builder keys every bone, the still ones with one value)."""
    return {f.data_path.split('"')[1] for layer in act.layers for st in layer.strips for cb in st.channelbags
            for f in cb.fcurves if f.data_path.startswith("pose.bones") and len(f.keyframe_points)
            and max(k.co[1] for k in f.keyframe_points) - min(k.co[1] for k in f.keyframe_points) > 1e-4}


def _drop_keys(act, bones):
    """Remove the action's curves of these bones (their still keys would interleave with the beat)."""
    for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
        for f in [f for f in cb.fcurves if f.data_path.startswith("pose.bones") and f.data_path.split('"')[1] in bones]:
            cb.fcurves.remove(f)


def _wing_axes(bone):
    """(flap, fold) axes in the bone's own rest frame: a turn about flap lifts the tip, about fold sweeps it back."""
    d = (bone.tail_local - bone.head_local).normalized()
    to_local = bone.matrix_local.to_3x3().inverted()
    flap = d.cross(Vector((0, 0, 1))).normalized()
    fold = Vector((0, 0, 1 if d.x >= 0 else -1))
    return (to_local @ flap).normalized(), (to_local @ fold).normalized()


def _wing_turn(act, t, lag=0.0):
    """(flap, fold) degrees of a wing bone at share t of the clip, its beat `lag` radians behind."""
    if act.name.startswith("death"):
        return WING_DROOP[0] * t, WING_DROOP[1] * t
    beats, flap, fold = next((v for k, v in WING_BEAT.items() if act.name.startswith(k)), (1, 10.0, 0.0))
    phase = 2 * math.pi * beats * t - lag
    return flap * math.sin(phase), fold * (0.5 - 0.5 * math.cos(phase))


def _own_wings(arm, extras):
    """Key a beat on the unit's own wing bones (`extras` wing<N>.*) no clip moves (_wing_turn): the lower bone follows
    the upper, smaller and late. A family's wing bones are left alone (a wind elemental's blades are wing bones)."""
    own = {e[0] for e in extras or () if e[0].startswith("wing")}
    keyed = set().union(*(_moving_bones(a) for a in bpy.data.actions)) if own and bpy.data.actions else set()
    wings = [pb for pb in arm.pose.bones if pb.name in own and pb.name not in keyed]
    if not wings:
        return []
    axes = {pb.name: _wing_axes(pb.bone) for pb in wings}
    for act in bpy.data.actions:
        first, last = (int(round(f)) for f in act.frame_range)
        _drop_keys(act, set(axes))
        arm.animation_data.action = act
        for frame in sorted(set(range(first, last + 1, 2)) | {last}):
            t = (frame - first) / max(last - first, 1)
            for pb in wings:
                lower = pb.name.endswith(".lower")
                flap, fold = _wing_turn(act, t, 0.7 if lower else 0.0)
                share = 0.6 if lower else 1.0
                f_axis, d_axis = axes[pb.name]
                pb.rotation_quaternion = (Quaternion(f_axis, math.radians(flap * share))
                                          @ Quaternion(d_axis, math.radians(fold * share)))
                pb.keyframe_insert("rotation_quaternion", frame=frame)
    for pb in wings:
        pb.rotation_quaternion = (1, 0, 0, 0)
    arm.animation_data.action = None
    return [pb.name for pb in wings]


# The flying families' wing beat in idle and walk (docs/wing-flap.md), keyed on the UNIT's own wing bones in the body's
# axes. The family clips turn the wings in the family's bone frames, and a unit's wings are modelled far from those
# (raised 36-86 deg, swept back up to 65 deg): the turns landed as a small, mostly vertical beat with no fold, different
# on the two sides. Here the stroke is set in body directions: the shoulder->tip line runs from `top` down to `bottom`
# degrees of elevation (`bottom` raised until no wing vertex comes under the floor _flap_floor sets; `top` then rises
# to keep `arc` of stroke, up to vertical), sweeping
# `sweep` deg forward on the downstroke and as far back on the upstroke about the wing's own sweep (`glide` more back in
# the walk); it pronates `pronate` deg going down and supinates coming up; the elbow opens `open` deg on the downstroke
# and folds on the upstroke until the span is `fold` of the open one (at most `flex` deg past rest); the elbow and tip
# lag the shoulder by `lag` radians, the tip keeping `tip` of the shoulder's elevation change late. The body rises as
# the wings go down, `bob` of the tip's vertical travel. `down`: share of a beat on the downstroke; `beat`: frames of
# one beat (whole beats per clip). Heavy flyers beat slower and with an even down/up split, light ones faster.
FLAP_HEAVY = {"down": 0.5, "beat": 28, "top": 80.0, "bottom": -45.0, "arc": 100.0, "sweep": 24.0, "glide": -12.0,
              "fold": 0.55, "open": 25.0, "flex": 75.0, "pronate": 20.0, "lag": 0.6, "tip": 0.5, "bob": 0.07}
FLAP_LIGHT = {**FLAP_HEAVY, "down": 0.42, "beat": 14}
FLAP = {"drake": FLAP_HEAVY, "mounted_flyer": FLAP_HEAVY, "wyrm": FLAP_HEAVY, "bird": FLAP_LIGHT, "bird_rider": FLAP_LIGHT}
# Every unit of these families flies in the game (the perk bird too), drawn Config::UnitFlyLift = 0.9 u over the ground
# with the lowest point of its rest pose on that lift (UnitModels.cpp NormalizeModel/DrawInstance: a metre of the model
# is 1.1 * size * scale / bodySize u, size <= 1.5). So the ground lies at least 0.9 / (1.1 * 1.5) = 0.55 bodySize under
# the rest pose's lowest point; a wing may dip FLAP_BELOW bodySize under it and still clear the ground.
FLAP_BELOW = 0.5
FLAP_CLIPS = ("idle", "walk")
FLAP_SAMPLES = 16       # stroke angles the floor is checked at


def _flap_phase(u, down):
    """Stroke angle (0 = wings up, pi = wings down) at `u` beats: the downstroke takes `down` of each beat."""
    b = u % 1.0
    return math.pi * b / down if b < down else math.pi * (1.0 + (b - down) / (1.0 - down))


def _flexion(u, lower, deg):
    """Turn that bends the lower wing bone `deg` degrees toward the upper one (negative: opens the elbow)."""
    axis = lower.cross(-u)
    if axis.length < 1e-4:
        axis = lower.cross(Vector((0, 1, 0)))
    return Quaternion(axis.normalized(), math.radians(deg))


def _wing_points(arm, bone):
    """Rest positions (armature space) of every third vertex of the unit's meshes skinned mostly to `bone`."""
    out = []
    for o in (o for o in arm.children if o.type == "MESH" and bone in o.vertex_groups):
        g, to_arm = o.vertex_groups[bone].index, arm.matrix_world.inverted() @ o.matrix_world
        out += [to_arm @ v.co for v in list(o.data.vertices)[::3] if any(e.group == g and e.weight > 0.5 for e in v.groups)]
    return out


def _flap_floor(arm):
    """Height no wing vertex may dip under: the rest pose's lowest point lowered FLAP_BELOW of the game's bodySize
    (UnitModels.cpp NormalizeModel: the height, or the footprint without the span)."""
    pts = [arm.matrix_world.inverted() @ o.matrix_world @ v.co
           for o in arm.children if o.type == "MESH" for v in list(o.data.vertices)[::3]]
    if not pts:
        return 0.0
    dx, dy, dz = (max(p[i] for p in pts) - min(p[i] for p in pts) for i in range(3))
    body = max(dz, 0.8 * min(dx, dy), max(dz, 0.8 * dx, 0.8 * dy) / 1.8)
    return min(p.z for p in pts) - FLAP_BELOW * body


def _wing_rest(arm, n, floor):
    """The unit's wing n at rest: side, rest frames, directions and lengths of the two bones, elbow angle, and the
    vertices each bone carries."""
    up, low = arm.data.bones[f"wing{n}.upper"], arm.data.bones[f"wing{n}.lower"]
    sh, el, tip = up.head_local.copy(), low.head_local.copy(), low.tail_local.copy()
    u, lower = el - sh, tip - el
    return {"side": 1 if tip.x >= sh.x else -1, "ru": up.matrix_local.to_quaternion(), "rl": low.matrix_local.to_quaternion(),
            "sh": sh, "el": el, "u": u.normalized(), "l": lower.normalized(), "a": u.length, "b": lower.length,
            "alpha": math.degrees((-u).angle(lower)),
            "pts": (_wing_points(arm, up.name), _wing_points(arm, low.name)), "floor": floor}


def _stroke(r, k, glide):
    """The stroke of a wing (rest `r`, FLAP row `k`): the open span line `w`, elevation centre and half arc, sweep
    centre, elbow angles open and shut, and the body's bob."""
    a, b = r["a"], r["b"]
    opened = min(175.0, r["alpha"] + k["open"])
    span = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(opened)))
    want = (a * a + b * b - (k["fold"] * span) ** 2) / (2 * a * b)
    shut = min(max(math.degrees(math.acos(max(-1.0, min(1.0, want)))), 30.0, r["alpha"] - k["flex"]), opened - 10.0)
    w = (r["u"] * a + (_flexion(r["u"], r["l"], r["alpha"] - opened) @ r["l"]) * b).normalized()
    sweep = math.degrees(math.atan2(-w.y, r["side"] * w.x))
    st = {"w": w, "span": span, "opened": opened, "shut": shut,
          "centre": max(-30.0, min(-5.0, sweep)) + (k["glide"] if glide else 0.0)}
    bottom = k["bottom"]
    while _arc(st, k, bottom) and bottom < 0 and _lowest(r, st, k) < r["floor"]:
        bottom += 5.0
    return st


def _arc(st, k, bottom):
    """Set the stroke's elevation centre, half arc and body bob for this `bottom` (`top` rises to keep `arc`)."""
    top = min(90.0, max(k["top"], bottom + k["arc"]))
    st.update(mid=(top + bottom) / 2, amp=(top - bottom) / 2,
              lift=k["bob"] * st["span"] * (math.sin(math.radians(top)) - math.sin(math.radians(bottom))) / 2)
    return st


def _lowest(r, st, k):
    """Lowest height of the wing's vertices over the stroke (the body as at rest)."""
    low = math.inf
    for i in range(FLAP_SAMPLES):
        shoulder, lower = _wing_turns(r, st, k, 2 * math.pi * i / FLAP_SAMPLES)
        elbow = r["sh"] + shoulder @ (r["el"] - r["sh"])
        low = min(low, *(r["sh"].z + (shoulder @ (p - r["sh"])).z for p in r["pts"][0]),
                  *(elbow.z + (lower @ (p - r["el"])).z for p in r["pts"][1]), elbow.z)
    return low


def _wing_turns(r, st, k, theta):
    """(upper, lower) turns of a wing's bones from rest at stroke angle theta, in the armature's rest axes (x out on
    wing1, -y forward, z up)."""
    s = r["side"]
    e = math.radians(st["mid"] + st["amp"] * math.cos(theta))
    sw = math.radians(st["centre"] + k["sweep"] * math.sin(theta))
    line = Vector((s * math.cos(e) * math.cos(sw), -math.cos(e) * math.sin(sw), math.sin(e)))
    shoulder = Quaternion(line, math.radians(s * k["pronate"] * math.sin(theta))) @ st["w"].rotation_difference(line)
    late = theta - k["lag"]
    alpha = (st["opened"] + st["shut"]) / 2 + (st["opened"] - st["shut"]) / 2 * math.sin(late)
    bend = _flexion(shoulder @ r["u"], shoulder @ r["l"], r["alpha"] - alpha)
    drop = k["tip"] * st["amp"] * (math.cos(late) - math.cos(theta))
    lag = Quaternion(Vector((0, -1, 0)), math.radians(s * drop))
    twist = Quaternion(lag @ bend @ shoulder @ r["l"], math.radians(s * 0.5 * k["pronate"] * math.sin(late)))
    return shoulder, twist @ lag @ bend @ shoulder


def _wing_pose(r, st, k, theta):
    """(upper, lower) pose quaternions of a wing at stroke angle theta: _wing_turns carried into each bone's own
    frame (the parent's own turn rides on top)."""
    shoulder, lower = _wing_turns(r, st, k, theta)
    ru, rl = r["ru"], r["rl"]
    return ru.inverted() @ shoulder @ ru, rl.inverted() @ shoulder.inverted() @ lower @ rl


def _bobbed(arm, first, thetas, lift):
    """The root raised as the wings go down: lowest with the wings up (theta 0), highest with them down."""
    pb = arm.pose.bones["root"]
    was = []
    for i in range(len(thetas)):
        bpy.context.scene.frame_set(first + i)
        was.append(pb.location.copy())
    for i, theta in enumerate(thetas):
        pb.location = was[i] + Vector((0, -lift * math.cos(theta), 0))      # the root's local y is up
        pb.keyframe_insert("location", frame=first + i)


def _key_wings(arm, rests, strokes, k, first, thetas):
    before = {}
    for i, theta in enumerate(thetas):
        for n, r in rests.items():
            for part, q in zip(("upper", "lower"), _wing_pose(r, strokes[n], k, theta)):
                pb = arm.pose.bones[f"wing{n}.{part}"]
                if pb.name in before and before[pb.name].dot(q) < 0:
                    q.negate()
                before[pb.name] = pb.rotation_quaternion = q
                pb.location = (0, 0, 0)
                pb.keyframe_insert("rotation_quaternion", frame=first + i)
                pb.keyframe_insert("location", frame=first + i)


def _flap(arm):
    """Key the FLAP beat on the idle and walk of a flying family's unit, over whatever the family keyed on its wings.
    The clip's frames first..last loop in the game (last + 1 is first again), so the period is last - first + 1."""
    k = FLAP.get(BU.FAMILY)
    wings = [n for n in (1, 2) if {f"wing{n}.upper", f"wing{n}.lower"} <= set(arm.pose.bones.keys())]
    if not k or not wings:
        return
    floor = _flap_floor(arm)
    rests = {n: _wing_rest(arm, n, floor) for n in wings}
    for act in [bpy.data.actions[name] for name in FLAP_CLIPS if name in bpy.data.actions]:
        first, last = (round(f) for f in act.frame_range)
        period = last - first + 1
        beats = max(1, round(period / k["beat"]))
        strokes = {n: _stroke(r, k, act.name == "walk") for n, r in rests.items()}
        thetas = [_flap_phase(i * beats / period, k["down"]) for i in range(period)]
        _drop_keys(act, {f"wing{n}.{part}" for n in wings for part in ("upper", "lower")})
        arm.animation_data.action = act
        _bobbed(arm, first, thetas, max(st["lift"] for st in strokes.values()))
        _key_wings(arm, rests, strokes, k, first, thetas)
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
    arm.animation_data.action = None


SLIDE_KEEP = 0.22       # share of the staff's length (at least SLIDE_MIN metres) left behind the fist once it has slid
SLIDE_MIN = 0.25
SLIDE_FROM, SLIDE_BY = 10.0, 30.0       # degrees past its carry the staff tips before it slides, and by which it has slid all the way
STAFF_OFF = 0.25        # mean metres off the forearm bone past which a piece on the forearm is the staff, not the fist or a sleeve
SLIDE_STEP = 0.05       # metres a staff off its carry slides on at a time until its butt is clear of the body
SLIDE_MOVED = 5.0       # degrees off its carry past which a staff is in the strike (not at rest: a rest that crosses is the model's)


def slide_share(tilt, carried):
    """How far (0..1) a staff tipped `tilt` degrees off upright has slid through the hand, carried `carried` off
    upright: none until SLIDE_FROM past the carry (an upright draw stays gripped where it was), all of it by SLIDE_BY
    more, smoothly between (it slides back the same way as it rises)."""
    t = min(max((tilt - carried - SLIDE_FROM) / SLIDE_BY, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _clip_of(name, picks):
    """The motion an action plays, from the unit's picks: attack, attack2... are the combo of the attack slot."""
    slot = name.rstrip("0123456789")
    clips = str((picks or {}).get(slot) or "").split("+")
    index = int(name[len(slot):] or 1) - 1
    return clips[index] if 0 <= index < len(clips) else None


def _off_segment(p, a, b):
    ab = b - a
    t = min(max((p - a).dot(ab) / max(ab.length_squared, 1e-9), 0.0), 1.0)
    return (p - (a + ab * t)).length


def _islands(mesh, verts):
    """The connected pieces (vertex lists) of the mesh's vertices `verts`."""
    links = {i: [] for i in verts}
    for e in mesh.edges:
        a, b = e.vertices
        if a in links and b in links:
            links[a].append(b)
            links[b].append(a)
    out, seen = [], set()
    for start in verts:
        if start in seen:
            continue
        island, todo = [], [start]
        seen.add(start)
        while todo:
            i = todo.pop()
            island.append(i)
            todo += [j for j in links[i] if j not in seen]
            seen.update(links[i])
        out.append(island)
    return out


def _staff_pieces(body, group, elbow, wrist):
    """The vertices of the pieces rigid on the forearm `group` that lie off its bone (elbow -> wrist) by more than
    STAFF_OFF on average: the staff and its head, not the fist or the sleeve."""
    mesh = body.data
    rigid = {v.index for v in mesh.vertices if len(v.groups) == 1 and v.groups[0].group == group.index}
    return [i for island in _islands(mesh, rigid)
            if sum(_off_segment(mesh.vertices[j].co, elbow, wrist) for j in island) / len(island) > STAFF_OFF
            for i in island]


def _staff_bone(arm, body, side, staff, wrist, line):
    """The prop bone `staff.<side>` under the forearm, from the wrist along the staff, with the staff's vertices."""
    name = f"staff.{side}"
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    bone = arm.data.edit_bones.new(name)
    bone.head, bone.tail = wrist, wrist + line * 0.3
    bone.parent = arm.data.edit_bones[f"forearm.{side}"]
    bpy.ops.object.mode_set(mode="OBJECT")         # (frees the Bone references taken before)
    body.vertex_groups[f"forearm.{side}"].remove(staff)
    body.vertex_groups.new(name=name).add(staff, 1.0, "REPLACE")
    pb = arm.pose.bones[name]
    pb.rotation_mode = "QUATERNION"
    return pb


def _slide_keys(arm, act, pb, slide, most, crossed):
    """Key the staff bone's slide along its line on every frame of `act`: slide_share of `slide` by its tilt off the
    carry, then (off the carry by SLIDE_MOVED) on, up to `most`, while it crosses body faces the carry does not.
    Returns the most it slid on past its share."""
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    tilts = []
    for frame in range(first, last + 1):
        bpy.context.scene.frame_set(frame)
        d = (arm.matrix_world.to_3x3() @ pb.matrix.to_3x3() @ Vector((0, 1, 0))).normalized()
        tilts.append(math.degrees(math.acos(max(-1.0, min(1.0, d.z)))))
    bpy.context.scene.frame_set(first)
    carried = crossed(0.0)      # the body faces the carry itself crosses are the model's, not the strike's
    ats, pushed = [], 0.0       # all measured before the first key: a keyed location would be re-applied on each frame_set
    for frame, tilt in zip(range(first, last + 1), tilts):
        at = found = slide * slide_share(tilt, tilts[0])
        if abs(tilt - tilts[0]) > SLIDE_MOVED:      # off the carry (tipped, or drawn up): slid on until clear of the body
            bpy.context.scene.frame_set(frame)
            n = best = len(crossed(at) - carried)
            tried = at
            while n and tried < most:
                tried = min(most, tried + SLIDE_STEP)
                n = len(crossed(tried) - carried)
                if n < best:
                    best, found = n, tried
        pushed = max(pushed, found - at)
        ats.append(found)
    for frame, at in zip(range(first, last + 1), ats):
        pb.location = (0.0, at, 0.0)
        pb.keyframe_insert("location", frame=frame)
    return pushed


def _slid(arm, body, grip):
    """A staff the strikes "slide" (rig_strike: staff_aim) moves along its own line through the fist while it is tipped
    forward past its carry (slide_share): a staff gripped at its middle and levelled at the target otherwise ran its
    lower half down through the front leg and the hem, or stuck out behind the caster. The staff's pieces (those on
    the weapon forearm lying off its bone: not the fist or the sleeve) go onto a prop bone `staff.<side>` under the
    forearm, from the wrist along the staff, at rest where they were (every other clip is unchanged); each sliding
    clip keys it per frame, so that only SLIDE_KEEP of the staff stays behind the fist when it is levelled; on any frame
    off the carry (the upright draw too) it slides on, SLIDE_STEP at a time up to the butt at the fist, while it goes
    through body faces the carry does not (a fist that lands close to the chest, a wide hip under the draw)."""
    rs = BU.sibling("rig_strike")
    acts = [a for a in bpy.data.actions if rs.STRIKES.get(_clip_of(a.name, BU.ANIM) or "", {}).get("slide")]
    side = rs.hands({"hands": "one"}, grip)[1]
    blade = (grip or {}).get(side)
    fore = arm.data.bones.get(f"forearm.{side}")
    group = body.vertex_groups.get(f"forearm.{side}")
    if not acts or not fore or not group or not blade or not any(blade):
        return
    line = (fore.matrix_local.to_3x3() @ Vector(blade)).normalized()
    wrist = fore.tail_local.copy()
    staff = _staff_pieces(body, group, fore.head_local, wrist)
    if not staff:
        return
    mesh = body.data
    along = [(mesh.vertices[i].co - wrist).dot(line) for i in staff]
    length = max(along) - min(along)
    slide = max(0.0, -min(along) - max(SLIDE_KEEP * length, SLIDE_MIN))
    pb = _staff_bone(arm, body, side, staff, wrist, line)
    mine = set(staff)
    arm_groups = {g.index for g in body.vertex_groups if g.name in (f"forearm.{side}", f"arm.{side}")}
    top = [max(v.groups, key=lambda e: e.weight).group if v.groups else -1 for v in mesh.vertices]
    polys = [p.vertices[:] for p in mesh.polygons]
    held = [p for p in polys if all(i in mine for i in p)]
    rest = [p for p in polys if not any(i in mine or top[i] in arm_groups for i in p)]

    def crossed(at):
        pb.location = (0.0, at, 0.0)
        bpy.context.view_layer.update()
        co = [v.co for v in body.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices]
        return {j for _, j in BVHTree.FromPolygons(co, held).overlap(BVHTree.FromPolygons(co, rest))}

    most = -min(along) - SLIDE_MIN / 2        # the butt at the fist
    pushed = max(_slide_keys(arm, act, pb, slide, most, crossed) for act in acts)
    pb.location = (0.0, 0.0, 0.0)
    arm.animation_data.action = None
    print(f"SLID {pb.name}: {len(staff)} vertices, staff {length:.2f} m, slides {slide:.2f} m (+{pushed:.2f} to clear the body) "
          f"in {[a.name for a in acts]}", flush=True)


# build(again=) for an archer's arrow: the string hand stays EMPTY after the shot, through the second draw and the way
# down, and the next arrow is in it only when the arm hangs in the carry again (back in the hand as it came to the
# string, it read as the shot arrow that never left; held through the way down it pointed across the trunk)
NEXT_ARROW = (0.88, 0.98)
GONE = 0.001       # a thrown weapon's scale while it is in the air (zero would make a singular bone matrix)


def _thrown(arm, bone, again=None):
    """A weapon thrown by the attack clips, on its own prop bone: it leaves the hand ON the contact frame (the game
    starts the clip ahead of the sim's hit so that the contact falls on it, and launches the projectile there: a frame
    later the weapon was both in the hand and in the air) and grows back over the last quarter of the clip (a new one drawn), so the held
    last frame, the idle and the walk carry it again. `again` (gone until, whole at: shares of the clip after the hit):
    an archer's next arrow, in the hand only once the arm hangs in the carry again (NEXT_ARROW)."""
    pb = arm.pose.bones[bone]
    for act in (a for a in bpy.data.actions if a.name.startswith("attack")):
        first, last = (int(round(f)) for f in act.frame_range)
        hit = int(act.get("contact", 0)) or first + (last - first) // 4
        back = max(hit + 2, first + round((last - first) * 0.75))
        arm.animation_data.action = act
        whole = last
        if again:
            back, whole = (hit + max(2, round((last - hit) * share)) for share in again)
        left = hit
        for frame, size in ((first, 1.0), (left - 1, 1.0), (left, GONE), (back, GONE), (whole, 1.0), (last, 1.0)):
            pb.scale = (size, size, size)
            pb.keyframe_insert("scale", frame=frame)
    pb.scale = (1.0, 1.0, 1.0)
    arm.animation_data.action = None


def _animate(unit, arm, fit=False, hand=None, own_arm=False, dropped=None, faced=False, flat=False, limp=True):
    BU.ANIM = BU.sibling("rig_motions").unit_picks(unit, BU.FAMILY)
    BU.FIT = AR.fit(arm, BU.FAMILY) if fit else None
    BU.GRIP = AR.grips(arm)
    hand = hand or next((r[1] for r in (line.split("\t") for line in HANDS.read_text().splitlines()[1:]) if r[0] == unit), None)
    if hand:                # the table's word on which hand strikes and whether it is bare, where the measure misreads the pieces
        BU.GRIP = AR.held(arm, BU.GRIP, hand)
    own_grip = dict(BU.GRIP)        # in the unit's own forearm frames: what _hold measures the rest pose with
    BU.GRIP = _family_grip(arm, BU.GRIP, own_arm)
    if faced:       # the held weapon keeps its roll through the strikes (rig_strike.reach `face`)
        BU.GRIP.update({"face." + side: (1.0,) for side in "LR" if BU.GRIP.get(side) and any(BU.GRIP[side])})
    kept = AR.keyed(arm)
    turns = _turns(arm)
    for act in list(bpy.data.actions):      # all first: the death starts from the idle's arms (_limp)
        AR.to_quaternion(arm, act)
    for act in list(bpy.data.actions):
        cast = act.name == "spell" and BU.sibling("rig_motions").keyed_on_weapon(BU.FAMILY, (BU.ANIM or {}).get("spell", ""))
        if act.name.startswith(("attack", "spin", "swing")) or cast:     # the proc clips are keyed on the weapon too
            _as_family(arm, act, turns)
        if act.name == "death":
            _death(arm, act, own_grip, dropped, flat, limp)
    for pb in arm.pose.bones:
        pb.rotation_mode = "QUATERNION"
    HELD["miss"] = _hold(arm, own_grip, BU.ANIM)
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
    return kept, own_grip


def _death(arm, act, grip, dropped, flat, limp):
    """The family's death on the unit: laid flat (`flat`, first: the arm drops onto the ground beside the body as it
    finally lies), the arms lying as the family's (death_a and `limp`, the dropped weapon arm aside), the weapon arm
    dropped (the reference's rider dies, or build(dropped=); a death keyed by hand has its own arms), settled on the floor."""
    if flat:
        _flattened(arm, act)
    if limp and (BU.ANIM or {}).get("death") == "death_a":
        _limp(arm, act, grip, BU.sibling("rig_strike").hands({"hands": "one"}, grip)[1] if dropped else None)
    if (BU.ANIM or {}).get("death") == "death" or dropped:
        _dropped(arm, act, grip, dropped)
    AR.settle(arm, act)


def _fall_share(floor, drawing):
    """The share of the rest height kept on a drawing (rig_motions "floor" keys): eased between keys as a fall, slow off
    the last height and fastest at the floor."""
    keys = sorted(floor.items())
    if drawing <= keys[0][0]:
        return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if drawing <= b:
            t = (drawing - a) / (b - a)
            return va + (vb - va) * (t * t if vb < va else t * t * (3 - 2 * t))
    return keys[-1][1]


def _low_middle(meshes, skip):
    """(lowest height, mean x) of the skinned vertices in the current pose, those in `skip` ({mesh name: indices}) left out."""
    graph = bpy.context.evaluated_depsgraph_get()
    low, xs, n = float("inf"), 0.0, 0
    for o in meshes:
        ev = o.evaluated_get(graph)
        mesh = ev.to_mesh()
        out = skip.get(o.name, ())
        for v in mesh.vertices:
            if v.index not in out:
                p = ev.matrix_world @ v.co
                low, xs, n = min(low, p.z), xs + p.x, n + 1
        ev.to_mesh_clear()
    return low, xs / max(n, 1)


def _on_bone(meshes, bone):
    """{mesh name: indices of the vertices skinned mostly to `bone`}."""
    out = {}
    for o in meshes:
        group = o.vertex_groups.get(bone)
        if group is not None:
            out[o.name] = {v.index for v in o.data.vertices if any(g.group == group.index and g.weight > 0.5 for g in v.groups)}
    return out


def _grounded(arm, act, floor, bone="root"):
    """A family death keyed to fall ONTO the ground (rig_motions "floor"): on every frame `bone` is moved, up or down,
    so the lowest skinned vertex keeps `floor`'s share of its rest height over the floor (1 = where it rests, 0 = on the
    floor), and sideways so the body's middle stays over where it stood. A body toppled about its root neither sinks
    nor floats nor lands a body width aside (a roll about a point on the ground swings it out by its own height); a
    flyer modelled high over its origin comes down. Along the facing it goes where the keys take it (a column falls
    ahead, a wreck slides on). A `bone` under the root (rig_motions "grounds") moves only what hangs from it: what the
    root carries (a pool on the ground) stays where it lies and is not measured. Run last on the death (after the
    unit's own wings fold), on every frame: AR.settle only raises, on the keyed ones."""
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    moved = arm.pose.bones[bone]
    skip = _on_bone(meshes, "root") if bone != "root" else {}
    to_bone = (arm.matrix_world.to_3x3() @ moved.bone.matrix_local.to_3x3()).inverted()
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
    arm.animation_data.action = None
    bpy.context.view_layer.update()
    rest, middle = _low_middle(meshes, skip)
    ground = min(rest, 0.0)
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        want = ground + (rest - ground) * _fall_share(floor, 1 + (f - first) * 9 / max(last - first, 1))
        low, x = _low_middle(meshes, skip)
        moved.location = moved.location + to_bone @ Vector((middle - x, 0, want - low))
        moved.keyframe_insert("location", frame=f)
    arm.animation_data.action = None
    print(f"DEATH_GROUND bone={bone} rest_low={rest:.3f} floor={ground:.3f} last_share={_fall_share(floor, 10):.2f}", flush=True)


def _aim_track(aims, drawings, bone):
    """[(drawing, weight, direction)] of one bone over the death's keyed drawings: weight 0 where no aim holds it."""
    return [(d, 1.0, aims[d][bone]) if bone in aims.get(d, {}) else (d, 0.0, None) for d in drawings]


def _aim_at(track, drawing):
    """(weight, direction) of an aimed bone on a drawing, eased between the keyed drawings."""
    if drawing <= track[0][0]:
        return track[0][1], track[0][2]
    for (a, wa, da), (b, wb, db) in zip(track, track[1:]):
        if drawing <= b:
            t = (drawing - a) / (b - a)
            t = t * t * (3 - 2 * t)
            if da is None or db is None:
                return wa + (wb - wa) * t, da or db
            return 1.0, Vector(da).normalized().lerp(Vector(db).normalized(), t)
    return track[-1][1], track[-1][2]


def _aimed_death(arm, act, motion):
    """The death's "aims" (world directions a bone points on a drawing, rig_motions) solved on the UNIT's bones, frame by
    frame: the motion aims them on the family's skeleton and the unit gets those local turns on its own rest, so a wing
    modelled another way than the family's (every drake) pointed into the ground and propped the corpse up."""
    aims = motion.get("aims") or {}
    bones = sorted({b for pose in aims.values() for b in pose if b in arm.pose.bones}, key=lambda n: len(arm.pose.bones[n].parent_recursive))
    if not bones:
        return
    drawings = sorted(motion["keys"])
    tracks = {b: _aim_track(aims, drawings, b) for b in bones}
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    before = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        drawing = 1 + (f - first) * 9 / max(last - first, 1)
        for name in bones:
            pb = arm.pose.bones[name]
            w, want = _aim_at(tracks[name], drawing)
            if w > 0.0 and want is not None:
                have = (pb.tail - pb.head).normalized()
                turn = have.rotation_difference(have.slerp(Vector(want).normalized(), w))
                world = Matrix.Translation(pb.head) @ turn.to_matrix().to_4x4() @ Matrix.Translation(-pb.head) @ pb.matrix
                parent = pb.parent
                pb.matrix_basis = (parent.matrix @ rest[parent.name].inverted() @ rest[name]).inverted() @ world
                bpy.context.view_layer.update()
            q = pb.rotation_quaternion.copy()
            if name in before and before[name].dot(q) < 0:
                q.negate()
            before[name] = pb.rotation_quaternion = q
            pb.keyframe_insert("rotation_quaternion", frame=f)
    arm.animation_data.action = None


def _wing_z_span(meshes, bone_names):
    """Vertical Z span (max - min) of vertices skinned to any bone in `bone_names` in the current pose."""
    graph = bpy.context.evaluated_depsgraph_get()
    lo, hi = float("inf"), float("-inf")
    for o in meshes:
        groups = {o.vertex_groups[b].index for b in bone_names if b in o.vertex_groups}
        idxs = [v.index for v in o.data.vertices if any(g.group in groups and g.weight > 0.3 for g in v.groups)] if groups else []
        if not idxs:
            continue
        ev = o.evaluated_get(graph)
        mesh = ev.to_mesh()
        zs = [(ev.matrix_world @ mesh.vertices[i].co).z for i in idxs]
        lo, hi = min(lo, min(zs)), max(hi, max(zs))
        ev.to_mesh_clear()
    return (hi - lo) if hi >= lo else 0.0


def _best_wing_roll(arm, meshes, bone, group_names):
    """Roll in degrees (-180..180) around `bone`'s local Y axis that lays its wing membrane flattest on the ground."""
    pb = arm.pose.bones[bone]
    base = pb.rotation_quaternion.copy()
    best = (float("inf"), 0.0, 0.0)
    for k in range(24):
        deg = k * 15.0
        way = deg if deg <= 180.0 else deg - 360.0
        pb.rotation_quaternion = base @ Quaternion((0, 1, 0), math.radians(way))
        bpy.context.view_layer.update()
        span = _wing_z_span(meshes, group_names)
        best = min(best, (round(span, 4), abs(way), way), key=lambda c: (c[0], c[1]))
    pb.rotation_quaternion = base
    return best[2]


def _flat_wings(arm, act):
    """Roll aimed death wings about their leading-edge bones so wing membranes lie horizontal on the ground instead of
    hanging vertically underneath a floating drake/wyrm corpse."""
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    first, last = (round(v) for v in act.frame_range)
    arm.animation_data.action = act
    bpy.context.scene.frame_set(last)
    rolls = {}
    for n in (1, 2):
        up, lo = f"wing{n}.upper", f"wing{n}.lower"
        if up in arm.pose.bones and lo in arm.pose.bones:
            r_up = _best_wing_roll(arm, meshes, up, (up, lo))
            arm.pose.bones[up].rotation_quaternion = arm.pose.bones[up].rotation_quaternion @ Quaternion((0, 1, 0), math.radians(r_up))
            bpy.context.view_layer.update()
            rolls[up], rolls[lo] = r_up, _best_wing_roll(arm, meshes, lo, (lo,))
    before = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        t = min(max(((1 + (f - first) * 9 / max(last - first, 1)) - 3.0) / 2.0, 0.0), 1.0)
        w = t * t * (3 - 2 * t)
        for name, deg in rolls.items():
            pb = arm.pose.bones[name]
            q = pb.rotation_quaternion @ Quaternion((0, 1, 0), math.radians(deg * w))
            q.make_compatible(before.get(name, q))
            before[name] = pb.rotation_quaternion = q
            pb.keyframe_insert("rotation_quaternion", frame=f)
    arm.animation_data.action = None


def _death_motion():
    """The death the unit plays, when it is a keyed one that falls onto the ground (rig_motions "floor")."""
    name = (BU.ANIM or {}).get("death", "")
    if not name.startswith("keyed_"):
        return None
    motion = BU.sibling("rig_motions").MOTIONS.get(BU.FAMILY, {}).get(name[len("keyed_"):], {})
    return motion if motion.get("floor") else None


def _root_scaled(arm, k):
    """The root's travel in every clip scaled by k: the family's clips move the root in the family's own metres, and a
    figure half the family's height hops twice its size when it dies or steps."""
    for act in bpy.data.actions:
        for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
            for f in cb.fcurves:
                if f.data_path == 'pose.bones["root"].location':
                    for key in f.keyframe_points:
                        key.co.y, key.handle_left.y, key.handle_right.y = key.co.y * k, key.handle_left.y * k, key.handle_right.y * k


def build(unit, family, palette, make, joints=None, out=None, extras=None, fit=False, hand=None, decimate=None, thrown=None,
          rider=None, root=None, again=None, keyed=None, own_arm=False, dropped=None, faced=False, flat=False, limp=True):
    """Build the unit and export <out.glb> (default: the path after `--`). `extras` adds the unit's own prop
    bones to the family, [(name, parent, head, tail)]: a claw the pinch clip closes, a second head. `fit`: the
    strikes travel in proportion to the unit's own length (anim_refresh.fit) instead of the family's, for a
    body much longer than the one its family's lunges were drawn for. `hand`: the unit's own word on its grip, as
    a row of data/hand_grip.tsv gives it ("L:0,1.5,0.8"), for a unit that changed how it carries its weapon.
    `decimate`: ratio every piece of more than 12 faces is collapsed to before the join (model rich, then cut).
    `thrown`: the prop bone (one of `extras`) of a weapon the attack clips throw: gone from the hit until the last quarter
    of the clip (_thrown), or over `again` (gone until, whole at: shares of the clip after the hit; NEXT_ARROW for a
    bow); give its blade with `hand`, the grip measure only reads pieces on the forearms.
    `root`: the root's travel in every clip scaled by this (_root_scaled), for a figure much shorter than its family.
    `rider`: a mounted unit's rider scaled by this about its seat (_rider_grown), with the pieces made inside riding().
    `keyed`: the unit's own keying, keyed(arm), run on the finished actions just before the export: a crew on `extras`
    bones no family clip moves (hmtm), or a clip of the family the unit plays its own way.
    `own_arm`: the strikes are solved on the unit's own arms (_family_grip "own.L/R", as a rider's always are) instead
    of the family's re-keyed as turns: for a standing unit whose striking arm is modelled far from the family's rest.
    `faced`: the held weapon has a face (a crook, a sickle on a staff): it keeps its roll through the strikes and casts
    (rig_strike.reach `face`) instead of turning about its own line as the elbow finds its place.
    `dropped`: (out, behind, toward the head) where the weapon of a STANDING unit points once it lies dead: its weapon arm
    starts the death as carried and drops there (_dropped), instead of the family's dying arm keyed for one that hangs;
    "ground": the direction that lays the weapon lowest beside the fallen body is searched (_on_ground); an optional 4th
    number rolls the laid weapon that many degrees about its line (a crescent or crook head flat on the ground).
    `flat`: the family's death ends with the chest laid level on the ground (_flattened), not propped up.
    `limp`: False for a unit whose `keyed` lays its own arms in the death: they are settled as the reference keys them
    (_limp lays them as the family's for everyone else)."""
    out = pathlib.Path(out or sys.argv[sys.argv.index("--") + 1])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    PIECES.clear()
    WEIGHTS.clear()
    make()
    pieces = len(PIECES)
    arm = _armature(family, joints, extras, rider)
    body = _join(palette, out, decimate)
    tris = sum(len(p.vertices) - 2 for p in body.data.polygons)
    body.parent = arm
    body.modifiers.new("rig", "ARMATURE").object = arm
    kept, own_grip = _animate(unit, arm, fit, _rider_hand(hand, rider) if rider else hand, own_arm, dropped, faced, flat, limp)
    _flap(arm)
    _slid(arm, body, own_grip)
    if thrown:
        _thrown(arm, thrown, again)
    if root:
        _root_scaled(arm, root)
    _own_wings(arm, extras)
    fall = _death_motion()
    if fall:
        _aimed_death(arm, bpy.data.actions["death"], fall)
        if fall.get("flat_wings"):
            _flat_wings(arm, bpy.data.actions["death"])
        _grounded(arm, bpy.data.actions["death"], fall["floor"], fall.get("grounds", "root"))
    if keyed:
        keyed(arm)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", export_yup=True, export_animations=True,
                              export_animation_mode="ACTIONS", export_apply=False, export_skins=True,
                              export_morph=False, export_extras=True)
    held = "-" if HELD["miss"] is None else f"{HELD['miss']:.2f}"
    print(f"HAND_UNIT {unit}: family={BU.FAMILY} tris={tris} pieces={pieces} other_hand_miss={held} grip={BU.GRIP} strike_arc={kept:.2f} "
          f"actions={sorted(a.name for a in bpy.data.actions)}", flush=True)
    return out
