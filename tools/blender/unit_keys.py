"""Keying by hand inside a unit script (hand_unit.build(keyed=)): tracks eased between keys, poses given in the
family's axes, baked one key per frame. Blender only.

A pose is {bone: (pitch, yaw, roll[, dx, dy, dz])}: degrees about x (the top tips forward), about y (the front turns
left) and about z (the left side rises), and metres (x, up, forward), all in the family's axes and in the parent's
frame; a track is [(frame, values)].
"""
import math

from mathutils import Quaternion, Vector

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
