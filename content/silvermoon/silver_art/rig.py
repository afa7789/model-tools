"""Real Blender armatures: skinning and posing, driven from game-space rotations."""

from dataclasses import dataclass, field

import bpy
import numpy as np
from mathutils import Matrix, Vector

from . import projection as pj
from .geom import rot_x, rot_y, rot_z

MIRROR = np.diag([1.0, -1.0, 1.0])


@dataclass
class Pose:
    """Rotations are game-space, about each joint, inside the parent's posed frame."""

    turns: dict = field(default_factory=dict)
    move: tuple = (0.0, 0.0, 0.0)
    # The pose already stands on the ground; nothing should drop it there.
    planted: bool = False

    def turn(self, bone, x=0.0, y=0.0, z=0.0):
        self.turns[bone] = rot_z(z) @ rot_y(y) @ rot_x(x)
        return self

    def swell(self, bone, x=1.0, y=1.0, z=1.0):
        """Stretches a bone along game axes, after any turn: breath and stretched throats."""
        self.turns[bone] = self.turns.get(bone, np.eye(3)) @ np.diag([x, y, z])
        return self


def mirrored(bones):
    """Expands names ending in _R into a left and a right bone. The right hand is +y."""
    out = []
    for name, parent, head, tail in bones:
        if not name.endswith("_R"):
            out.append((name, parent, head, tail))
            continue
        out.append((name, parent, head, tail))
        left_parent = parent[:-1] + "L" if parent.endswith("_R") else parent
        flip = lambda p: (p[0], -p[1], p[2])
        out.append((name[:-1] + "L", left_parent, flip(head), flip(tail)))
    return out


class Rig:
    def __init__(self, stage, name, bones):
        self.scene = stage.scene
        self.object = bpy.data.objects.new(name, bpy.data.armatures.new(name))
        self.scene.collection.objects.link(self.object)
        self.object.hide_render = True
        bpy.context.view_layer.objects.active = self.object
        bpy.ops.object.mode_set(mode="EDIT")
        edit = self.object.data.edit_bones
        for bone, parent, head, tail in bones:
            made = edit.new(bone)
            made.head, made.tail = Vector(pj.to_blender(head)), Vector(pj.to_blender(tail))
            if parent:
                made.parent = edit[parent]
        bpy.ops.object.mode_set(mode="OBJECT")
        self.rest = {b.name: np.array(b.matrix_local.to_3x3()) for b in self.object.data.bones}

    def skin(self, mesh):
        data = bpy.data.meshes.new("skin")
        data.from_pydata(pj.to_blender(mesh.array()).tolist(), [], mesh.faces)
        obj = bpy.data.objects.new("skin", data)
        groups = {name: obj.vertex_groups.new(name=name) for name in self.rest}
        for index, weights in enumerate(mesh.weights):
            total = sum(weights.values())
            for bone, weight in weights.items():
                if bone not in groups:
                    raise ValueError(f"mesh weighted to unknown bone {bone}")
                groups[bone].add([index], weight / total, "REPLACE")
        modifier = obj.modifiers.new("armature", "ARMATURE")
        modifier.object = self.object
        obj.hide_render = True
        self.scene.collection.objects.link(obj)
        return obj

    def pose(self, pose):
        for bone in self.object.pose.bones:
            rest = self.rest[bone.name]
            turn = pose.turns.get(bone.name, np.eye(3))
            basis = Matrix((rest.T @ MIRROR @ turn @ MIRROR @ rest).tolist()).to_4x4()
            if bone.name == "root":
                basis.translation = Vector(rest.T @ pj.to_blender(pose.move))
            bone.matrix_basis = basis
        bpy.context.view_layer.update()

    def deformed(self, skinned):
        """Vertices of a skinned mesh in game space, at the current pose."""
        data = skinned.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
        out = np.empty(len(data.vertices) * 3, dtype=np.float32)
        data.vertices.foreach_get("co", out)
        return out.reshape(-1, 3).astype(np.float64) * np.array([1.0, -1.0, 1.0])
