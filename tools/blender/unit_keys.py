"""Keying by hand inside a unit script (hand_unit.build(keyed=)): tracks eased between keys, poses given in the
family's axes, baked one key per frame. Blender only.

A pose is {bone: (pitch, yaw, roll[, dx, dy, dz])}: degrees about x (the top tips forward), about y (the front turns
left) and about z (the left side rises), and metres (x, up, forward), all in the family's axes and in the parent's
frame; a track is [(frame, values)].
"""
import math

from mathutils import Matrix, Quaternion, Vector

BX, BY, BZ = Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, -1, 0))      # the family's axes in Blender


def ease(track, f):
    """The track's values on frame f, smoothed between its keys and held outside them."""
    if f <= track[0][0]:
        return track[0][1]
    for (a, va), (b, vb) in zip(track, track[1:]):
        if f <= b:
            t = (f - a) / (b - a)
            t = t * t * (3 - 2 * t)
            return tuple(x + (y - x) * t for x, y in zip(va, vb))
    return track[-1][1]


def pad(v):
    return (*v, *(0.0,) * (6 - len(v)))


def to_blender(p):
    return Vector((p[0], -p[2], p[1]))


def turn(p, y, r):
    return Quaternion(BY, math.radians(y)) @ Quaternion(BX, math.radians(p)) @ Quaternion(BZ, math.radians(r))


def basis(rest, values):
    """The bone's pose matrix for values given in the family's axes (`rest`: the bone's rest matrix)."""
    p, y, r, *move = pad(values)
    q = rest.to_quaternion()
    out = (q.inverted() @ turn(p, y, r) @ q).to_matrix().to_4x4()
    out.translation = q.inverted() @ to_blender(move)
    return out


def local(arm, rest, name, world):
    """The pose matrix that puts the bone at `world` (armature space) under its parent as it is posed now."""
    parent = arm.pose.bones[name].parent
    return (parent.matrix @ rest[parent.name].inverted() @ rest[name]).inverted() @ world


def key(arm, act, frames, contact=None):
    """Write baked poses {frame: {bone: pose matrix}} as the action's keys, one per frame, each quaternion kept on
    the side of the one before; `contact`: the frame the blow lands on (the game times the clip by it)."""
    arm.animation_data.action = act
    before = {}
    for f, frame in frames.items():
        for name, m in frame.items():
            pb = arm.pose.bones[name]
            pb.matrix_basis = m
            q = pb.rotation_quaternion.copy()
            if name in before and before[name].dot(q) < 0:
                q.negate()
            before[name] = pb.rotation_quaternion = q
            for path in ("rotation_quaternion", "location", "scale"):
                pb.keyframe_insert(path, frame=f)
    if contact:
        act["contact"] = contact


GONE = 0.001       # a thrown piece's scale while it is in the air (hand_unit.GONE)


def thrown(f, first, last, hit):
    """Scale of a piece the clip throws (hand_unit._thrown's timing): whole until the hit, gone from it, a new one
    grown back over the last quarter of the clip."""
    back = max(hit + 2, first + round((last - first) * 0.75))
    if f < hit:
        return 1.0
    if f <= back:
        return GONE
    return GONE + (1.0 - GONE) * (f - back) / max(last - back, 1)


def let_go(arm, bone, where, along, share=(0.12, 0.5), clip="death"):
    """A held prop let go in `clip` (a dying unit drops its spear): between `share` of the clip it leaves the hand in a
    low arc and lands lying with its bone along `along`, its head (the grip) at `where` (family axes, metres: on the
    ground beside the body); before it, it rides the hand. A weapon kept in a dead hand lay through the body."""
    import bpy
    act = bpy.data.actions[clip]
    first, last = (int(round(v)) for v in act.frame_range)
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    pb = arm.pose.bones[bone]
    line = rest[bone].to_3x3().col[1].normalized()
    laid = (line.rotation_difference(to_blender(along).normalized()) @ rest[bone].to_quaternion()).to_matrix().to_4x4()
    laid.translation = to_blender(where)
    arm.animation_data.action = act
    frames = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        carried = pb.parent.matrix @ rest[pb.parent.name].inverted() @ rest[bone]
        t = min(1.0, max(0.0, ((f - first) / max(last - first, 1) - share[0]) / (share[1] - share[0])))
        w = t * t * (3 - 2 * t)
        world = carried.to_quaternion().slerp(laid.to_quaternion(), w).to_matrix().to_4x4()
        world.translation = carried.translation.lerp(laid.translation, w) + Vector((0, 0, 0.5 * math.sin(math.pi * w)))
        frames[f] = {bone: local(arm, rest, bone, world)}
    key(arm, act, frames)
    pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def overlay(arm, clips):
    """The unit's own tracks over the family's clips: clips = {action: (pose_at, bones[, added])}, pose_at(f, first,
    last, contact) -> (pose, sizes {bone: scale}); only `bones` are re-keyed, one key per frame of the action's own range
    (their family curves dropped first), the rest of the clip stays the family's. Poses are in the parent's frame,
    so a prop bone moves with whatever the family does to its parent. `added` (True): the pose is laid OVER what the
    family keys on those bones (a sway on top of the reference's walk), not in its place."""
    import bpy
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    for act in [a for a in bpy.data.actions if a.name in clips]:
        pose_at, bones, *added = clips[act.name]
        first, last = (int(round(v)) for v in act.frame_range)
        under = {}
        if added and added[0]:
            arm.animation_data.action = act
            for f in range(first, last + 1):
                bpy.context.scene.frame_set(f)
                under[f] = {name: arm.pose.bones[name].matrix_basis.copy() for name in bones}
        for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
            for f in [f for f in cb.fcurves if f.data_path.startswith("pose.bones") and f.data_path.split('"')[1] in bones]:
                cb.fcurves.remove(f)
        contact = int(act.get("contact", 0)) or None
        frames = {}
        for f in range(first, last + 1):
            pose, sizes = pose_at(f, first, last, contact)
            frames[f] = {}
            for name in bones:
                m = basis(rest[name], pose.get(name, ()))
                s = sizes.get(name, 1.0)
                frames[f][name] = m @ under.get(f, {}).get(name, Matrix.Identity(4)) @ Matrix.Diagonal((s, s, s, 1.0))
        key(arm, act, frames)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None
