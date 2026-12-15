"""Game-agnostic Blender 5.x UniRig retargeter + world-space procedural animator + multi-pass baker.

Runs headless inside Blender:
  blender -b --python-exit-code 1 -P tools/ai_rig_pipeline/retarget_unirig.py -- \
    <mesh.glb> <skel.fbx> <outdir> <name> [frames=8] [px=256] [yaw_deg=45] [item=-] [clip=walk]

Environment variables:
  GATE_JSON=<path>        dump rest mesh + bones for skel_gate.py
  ANIM_3D_JSON=<path>     dump per-frame 3D joint positions for anim_gate.py
  BAKE_PASSES=1           also render camera-space normal and world-Z height passes
  ARCHETYPE_MODE=...      biped (default) | pillar | floating
  GAME_H_OVERRIDE=<m>     target character height in meters (default: 1.8)
  ORTHO_WORLD_SCALE=<m>   camera ortho_scale in meters (default: max(2.2, game_h * 1.4))
"""

import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.kdtree import KDTree


def _parse_args() -> dict:
    argv = sys.argv[sys.argv.index("--") + 1:]
    game_h = float(os.environ.get("GAME_H_OVERRIDE", 1.8))
    return {
        "mesh": argv[0],
        "skel": argv[1],
        "outdir": os.path.abspath(argv[2]),
        "name": argv[3],
        "frames": int(argv[4]) if len(argv) > 4 else 8,
        "px": int(argv[5]) if len(argv) > 5 else 256,
        "yaw_deg": float(argv[6]) if len(argv) > 6 else 45.0,
        "clip": argv[8] if len(argv) > 8 else os.environ.get("CLIP", "walk"),
        "game_h": game_h,
        "archetype": os.environ.get("ARCHETYPE_MODE", "biped") or "biped",
        "ortho_scale": float(os.environ.get("ORTHO_WORLD_SCALE", max(2.2, game_h * 1.4))),
    }


def _span(pts: list[Vector], axis: int) -> tuple[float, float]:
    vals = [p[axis] for p in pts]
    return min(vals), max(vals)


def _import_and_fit(mesh_path: str, skel_path: str, game_h: float):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=mesh_path)
    mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")
    bpy.ops.import_scene.fbx(filepath=skel_path, ignore_leaf_bones=True)
    arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    fbx_meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and o is not mesh]
    if not fbx_meshes:
        sys.exit("FIT_FAIL: UniRig FBX missing reference character mesh")
    cbox = [fbx_meshes[0].matrix_world @ Vector(c) for c in fbx_meshes[0].bound_box]
    for o in fbx_meshes:
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.context.view_layer.update()

    mbox = [mesh.matrix_world @ Vector(c) for c in mesh.bound_box]
    scales = [(_span(mbox, i)[1] - _span(mbox, i)[0]) / max(_span(cbox, i)[1] - _span(cbox, i)[0], 1e-6) for i in range(3)]
    c_mid = [sum(_span(cbox, i)) * 0.5 for i in range(3)]
    m_mid = [sum(_span(mbox, i)) * 0.5 for i in range(3)]
    arm.scale = tuple(scales)
    arm.location = tuple(m_mid[i] - scales[i] * c_mid[i] for i in range(3))
    bpy.context.view_layer.update()

    cur_h = max(_span([mesh.matrix_world @ Vector(c) for c in mesh.bound_box], 2)[1]
                - _span([mesh.matrix_world @ Vector(c) for c in mesh.bound_box], 2)[0], 1e-6)
    f = game_h / cur_h
    arm.scale = tuple(v * f for v in arm.scale)
    arm.location = tuple(v * f for v in arm.location)
    mesh.scale = (f, f, f)
    bpy.ops.object.select_all(action="DESELECT")
    mesh.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.ops.object.select_all(action="DESELECT")
    return mesh, arm


def _connected_components(bm) -> list[list]:
    bm.verts.ensure_lookup_table()
    visited, islands = set(), []
    for v in bm.verts:
        if v.index in visited:
            continue
        stack, comp = [v], []
        visited.add(v.index)
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for e in cur.link_edges:
                nxt = e.other_vert(cur)
                if nxt.index not in visited:
                    visited.add(nxt.index)
                    stack.append(nxt)
        islands.append(comp)
    return islands


def _strip_floating_islands(mesh, arm, min_ratio: float = 0.02):
    bm = bmesh.new()
    bm.from_mesh(mesh.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.004)
    islands = _connected_components(bm)
    if len(islands) <= 1:
        bm.free()
        return
    biggest = max(len(c) for c in islands)
    mesh_w = mesh.matrix_world
    keep_co = [mesh_w @ v.co for comp in islands if len(comp) >= biggest * min_ratio for v in comp]
    bm.free()
    if not keep_co:
        return
    kd = KDTree(len(arm.data.bones) * 2)
    for i, b in enumerate(arm.data.bones):
        kd.insert(arm.matrix_world @ b.head_local, 2 * i)
        kd.insert(arm.matrix_world @ b.tail_local, 2 * i + 1)
    kd.balance()
    k_keep = KDTree(len(keep_co))
    for i, co in enumerate(keep_co):
        k_keep.insert(co, i)
    k_keep.balance()
    bm2 = bmesh.new()
    bm2.from_mesh(mesh.data)
    drop = [v for v in bm2.verts if k_keep.find(mesh_w @ v.co)[2] > 0.01 and kd.find(mesh_w @ v.co)[2] > 0.14]
    if drop:
        bmesh.ops.delete(bm2, geom=drop, context="VERTS")
        bm2.to_mesh(mesh.data)
        mesh.data.update()
    bm2.free()


def _bone_mid(arm, b) -> Vector:
    return (arm.matrix_world @ b.head_local + arm.matrix_world @ b.tail_local) * 0.5


def _chain(arm, start_name: str, length: int = 2) -> list[str]:
    out = [start_name]
    cur = arm.data.bones[start_name]
    while len(out) < length and cur.children:
        cur = max(cur.children, key=lambda c: c.length)
        out.append(cur.name)
    return out


def _classify_bones(arm) -> dict:
    bones = list(arm.data.bones)
    root = min((b for b in bones if b.parent is None), key=lambda b: _bone_mid(arm, b).z, default=bones[0])
    head = max(bones, key=lambda b: (arm.matrix_world @ b.tail_local).z)
    torso = sorted([b for b in bones if abs(_bone_mid(arm, b).x) < 0.08], key=lambda b: _bone_mid(arm, b).z)
    spine = torso[len(torso) // 3] if len(torso) >= 3 else root
    chest = torso[(2 * len(torso)) // 3] if len(torso) >= 3 else spine
    mid_z = _bone_mid(arm, spine).z
    rig = {"PELVIS": root.name, "SPINE": spine.name, "CHEST": chest.name, "HEAD": head.name}
    for side, sgn in (("R", 1), ("L", -1)):
        side_b = [b for b in bones if _bone_mid(arm, b).x * sgn > 0.04]
        up_arm = min([b for b in side_b if _bone_mid(arm, b).z >= mid_z],
                     key=lambda b: abs(_bone_mid(arm, b).x), default=None)
        up_leg = min([b for b in side_b if _bone_mid(arm, b).z < mid_z],
                     key=lambda b: -_bone_mid(arm, b).z, default=None)
        if up_arm:
            rig[f"ARM_{side}"] = _chain(arm, up_arm.name, 2)
        if up_leg:
            rig[f"LEG_{side}"] = _chain(arm, up_leg.name, 2)
    return rig


def _bind_inverse_distance(mesh, arm, rig: dict):
    mesh.vertex_groups.clear()
    bones = list(arm.data.bones)
    groups = {b.name: mesh.vertex_groups.new(name=b.name) for b in bones}
    segs = [(b.name, arm.matrix_world @ b.head_local, arm.matrix_world @ b.tail_local) for b in bones]
    head_z = (arm.matrix_world @ arm.data.bones[rig["HEAD"]].head_local).z - 0.03
    mw = mesh.matrix_world
    for v in mesh.data.vertices:
        p = mw @ v.co
        if p.z >= head_z:
            groups[rig["HEAD"]].add([v.index], 1.0, "REPLACE")
            continue
        dists = []
        for name, a, b in segs:
            ab = b - a
            t = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-8)))
            dists.append(((p - (a + ab * t)).length, name))
        dists.sort(key=lambda x: x[0])
        top = dists[:4]
        ws = [1.0 / (d * d + 1e-4) for d, _ in top]
        s = sum(ws)
        for (_, name), w in zip(top, ws):
            groups[name].add([v.index], w / s, "REPLACE")
    mod = mesh.modifiers.new("Armature", "ARMATURE")
    mod.object = arm


def _world_turn(arm, bone_name: str, rot3: Matrix):
    pb = arm.pose.bones.get(bone_name)
    if pb is None:
        return
    pb.rotation_mode = "QUATERNION"
    mw3 = arm.matrix_world.to_3x3()
    b3 = pb.matrix.to_3x3()
    delta = (mw3 @ b3).inverted() @ rot3 @ (mw3 @ b3)
    pb.rotation_quaternion = (pb.rotation_quaternion.to_matrix() @ delta).to_quaternion()


def _reset_pose(arm):
    for pb in arm.pose.bones:
        pb.rotation_mode = "QUATERNION"
        pb.location = (0.0, 0.0, 0.0)
        pb.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
        pb.scale = (1.0, 1.0, 1.0)


def _pose_limb_biped(arm, rig: dict, phase: float, clip: str):
    amp = {"idle": 0.03, "walk": 0.42, "run": 0.68, "attack": 0.15, "die": 0.0}.get(clip, 0.4)
    s = math.sin(phase)
    for side, sgn in (("R", 1.0), ("L", -1.0)):
        leg = rig.get(f"LEG_{side}", [])
        if len(leg) >= 2:
            thigh = sgn * s * amp
            knee = max(0.0, -sgn * s) * amp * 1.1
            _world_turn(arm, leg[0], Matrix.Rotation(thigh, 3, "X"))
            _world_turn(arm, leg[1], Matrix.Rotation(knee, 3, "X"))
        arm_c = rig.get(f"ARM_{side}", [])
        if len(arm_c) >= 2:
            swing = -sgn * s * amp * 0.75 if clip != "attack" else (-1.2 * max(0.0, math.sin(phase)) if side == "R" else 0.15)
            _world_turn(arm, arm_c[0], Matrix.Rotation(swing, 3, "X"))
            _world_turn(arm, arm_c[1], Matrix.Rotation(-0.35, 3, "X"))


def _set_pose(arm, mesh, rig: dict, floor_z: float, phase: float, clip: str, archetype: str):
    _reset_pose(arm)
    if clip == "die":
        t = min(1.0, phase / max(2 * math.pi * 0.85, 1e-6))
        _world_turn(arm, rig["PELVIS"], Matrix.Rotation(-1.45 * t * t, 3, "X"))
    elif archetype == "biped":
        _pose_limb_biped(arm, rig, phase, clip)
        _world_turn(arm, rig["SPINE"], Matrix.Rotation(0.05 if clip == "walk" else 0.16 if clip == "run" else 0.02, 3, "X"))
    else:
        sway = 0.08 * math.sin(phase)
        _world_turn(arm, rig["SPINE"], Matrix.Rotation(0.08 if clip == "run" else 0.03, 3, "X"))
        _world_turn(arm, rig["CHEST"], Matrix.Rotation(sway, 3, "Z"))
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    ev = mesh.evaluated_get(dg)
    min_z = min((ev.matrix_world @ v.co).z for v in ev.data.vertices)
    dz = (floor_z - min_z) + (0.18 + 0.06 * math.sin(phase) if archetype == "floating" and clip != "die" else 0.0)
    pb = arm.pose.bones[rig["PELVIS"]]
    pb.location = arm.matrix_world.to_3x3().inverted() @ Vector((0.0, 0.0, dz))
    bpy.context.view_layer.update()


def _setup_camera(px: int, yaw_deg: float, ortho_scale: float, center_z: float):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "FLAT"
    sc.display.shading.color_type = "TEXTURE"
    sc.render.film_transparent = True
    sc.render.resolution_x = px
    sc.render.resolution_y = px
    sc.render.image_settings.color_mode = "RGBA"
    cam_d = bpy.data.cameras.new("Cam")
    cam_d.type = "ORTHO"
    cam_d.ortho_scale = ortho_scale
    cam = bpy.data.objects.new("Cam", cam_d)
    bpy.context.collection.objects.link(cam)
    sc.camera = cam
    rad = math.radians(yaw_deg)
    elev = math.radians(55.0)
    dist = 8.0
    cam.location = (dist * math.cos(elev) * math.sin(rad), -dist * math.cos(elev) * math.cos(rad), center_z + dist * math.sin(elev))
    cam.rotation_euler = (Vector((0.0, 0.0, center_z)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    bpy.context.view_layer.update()
    return cam


def _make_normal_mat(cam):
    mat = bpy.data.materials.new("bake_normal")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    geom = nodes.new("ShaderNodeNewGeometry")
    comb = nodes.new("ShaderNodeCombineXYZ")
    axes = [cam.matrix_world.to_3x3() @ Vector(a) for a in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    for sock, ax in zip(comb.inputs, axes):
        dot = nodes.new("ShaderNodeVectorMath")
        dot.operation = "DOT_PRODUCT"
        dot.inputs[1].default_value = (ax.x, ax.y, ax.z)
        links.new(geom.outputs["Normal"], dot.inputs[0])
        mr = nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = -1.0, 1.0
        links.new(dot.outputs["Value"], mr.inputs["Value"])
        links.new(mr.outputs["Result"], sock)
    emit = nodes.new("ShaderNodeEmission")
    out = nodes.new("ShaderNodeOutputMaterial")
    links.new(comb.outputs["Vector"], emit.inputs["Color"])
    links.new(emit.outputs["Emission"], out.inputs["Surface"])
    return mat


def _make_height_mat(floor_z: float, hmax: float = 8.0):
    mat = bpy.data.materials.new("bake_height")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    geom = nodes.new("ShaderNodeNewGeometry")
    sep = nodes.new("ShaderNodeSeparateXYZ")
    mr = nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = floor_z, floor_z + hmax
    emit = nodes.new("ShaderNodeEmission")
    out = nodes.new("ShaderNodeOutputMaterial")
    links.new(geom.outputs["Position"], sep.inputs["Vector"])
    links.new(sep.outputs["Z"], mr.inputs["Value"])
    links.new(mr.outputs["Result"], emit.inputs["Color"])
    links.new(emit.outputs["Emission"], out.inputs["Surface"])
    return mat


def _snapshot_3d(arm, rig: dict) -> dict:
    def _bt(name):
        pb = arm.pose.bones[name]
        return {"head": list(arm.matrix_world @ pb.head), "tail": list(arm.matrix_world @ pb.tail)}
    snap = {"PELVIS": _bt(rig["PELVIS"]), "HEAD": _bt(rig["HEAD"])}
    for k in ("LEG_R", "LEG_L", "ARM_R", "ARM_L"):
        if k in rig:
            snap[k] = [_bt(bn) for bn in rig[k]]
    return snap


def _dump_gate_json(mesh, arm, game_h: float):
    path = os.environ.get("GATE_JSON")
    if not path:
        return
    mw = mesh.matrix_world
    verts = [[round((mw @ v.co).x, 4), round((mw @ v.co).y, 4), round((mw @ v.co).z, 4)] for v in mesh.data.vertices[::max(1, len(mesh.data.vertices) // 4000)]]
    bones = [{"name": b.name, "head": list(arm.matrix_world @ b.head_local), "tail": list(arm.matrix_world @ b.tail_local)} for b in arm.data.bones]
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"game_h": game_h, "mesh": verts, "bones": bones}, fh)


def _render_passes(cfg: dict, mesh, arm, rig: dict, cam, floor_z: float):
    sc = bpy.context.scene
    frames_3d = []
    for f in range(cfg["frames"]):
        _set_pose(arm, mesh, rig, floor_z, 2 * math.pi * f / cfg["frames"], cfg["clip"], cfg["archetype"])
        frames_3d.append(_snapshot_3d(arm, rig))
        sc.render.filepath = os.path.join(cfg["outdir"], f"{cfg['name']}_f{f:02d}.png")
        bpy.ops.render.render(write_still=True)
    if os.environ.get("ANIM_3D_JSON"):
        with open(os.environ["ANIM_3D_JSON"], "w", encoding="utf-8") as fh:
            json.dump({"game_h": cfg["game_h"], "floor_z": floor_z, "frames": frames_3d}, fh)
    if not os.environ.get("BAKE_PASSES"):
        return
    orig = list(mesh.data.materials)
    sc.render.engine = "BLENDER_EEVEE"
    sc.eevee.taa_render_samples = 1
    sc.view_settings.view_transform = "Standard"
    for pass_name, mat in (("normal", _make_normal_mat(cam)), ("height", _make_height_mat(floor_z))):
        mesh.data.materials.clear()
        mesh.data.materials.append(mat)
        for f in range(cfg["frames"]):
            _set_pose(arm, mesh, rig, floor_z, 2 * math.pi * f / cfg["frames"], cfg["clip"], cfg["archetype"])
            sc.render.filepath = os.path.join(cfg["outdir"], f"{cfg['name']}_{pass_name}_f{f:02d}.png")
            bpy.ops.render.render(write_still=True)
    mesh.data.materials.clear()
    for m in orig:
        mesh.data.materials.append(m)


def main():
    cfg = _parse_args()
    os.makedirs(cfg["outdir"], exist_ok=True)
    mesh, arm = _import_and_fit(cfg["mesh"], cfg["skel"], cfg["game_h"])
    _strip_floating_islands(mesh, arm)
    rig = _classify_bones(arm)
    _dump_gate_json(mesh, arm, cfg["game_h"])
    _bind_inverse_distance(mesh, arm, rig)
    z_lo, z_hi = _span([mesh.matrix_world @ Vector(c) for c in mesh.bound_box], 2)
    cam = _setup_camera(cfg["px"], cfg["yaw_deg"], cfg["ortho_scale"], (z_lo + z_hi) * 0.5)
    _render_passes(cfg, mesh, arm, rig, cam, z_lo)
    _reset_pose(arm)
    bpy.ops.export_scene.gltf(filepath=os.path.join(cfg["outdir"], f"{cfg['name']}_rigged.glb"),
                              export_format="GLB", use_active_scene=True, export_skins=True)
    print("RETARGET_OK", cfg["name"], cfg["clip"], cfg["frames"], flush=True)


if __name__ == "__main__":
    main()
