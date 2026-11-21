"""Review renders of a unit GLB: the rest pose from five cameras, and frames of its clips.

    blender -b -P tools/blender/hand_views.py -- <unit.glb> <out prefix> [px=420] [clip,clip,...] [frames=6]

Writes <prefix>_{front,side,back,q,game,gside}.png (game = the match camera's tilt from the front quarter, gside = the
same tilt in profile: a lane runs across the screen, so this is how a unit is seen most of the time) and, per clip,
<prefix>_<clip>_{s,q}_NN.png (side and three-quarter views). With an idle and a walk clip it also writes the
review set tools/review_pack.py reads: <prefix>_pose_{idle,walk}_{f,s,hq,hp,hl,hf}.png on a transparent background
(the unit as it stands and as it walks: front, side, and from the match camera's height in three-quarter, profile and
front; hl = the profile from the other side) and <prefix>_pose.json (per view: where the ground under the root and
under the middle of the rest box fall in the picture; pixels per metre).
"""
import json
import math
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
GLB, OUT = args[0], args[1]
PX = int(args[2]) if len(args) > 2 else 420
CLIPS = args[3].split(",") if len(args) > 3 and args[3] else []
FRAMES = int(args[4]) if len(args) > 4 else 6
MATCH = 56          # degrees the match camera looks down from (castle_fight CameraMath.hpp)
REST = (("front", 0, 3), ("side", 90, 3), ("back", 180, 3), ("q", 35, 15), ("game", 30, 52), ("gside", 90, MATCH))
CLIP_VIEWS = (("s", 90, 4), ("q", 35, 12))
POSES = (("idle", 0.0), ("walk", 0.25))         # clip, share of the clip the picture is taken at
POSE_VIEWS = (("f", 0, 3), ("s", 90, 3), ("hq", 35, MATCH), ("hp", 90, MATCH), ("hl", -90, MATCH), ("hf", 20, MATCH))
POSE_PX = 400


def rest(arm):
    for pb in arm.pose.bones:
        pb.matrix_basis.identity()


def bounds():
    pts = [o.matrix_world @ v.co for o in bpy.data.objects if o.type == "MESH" for v in o.data.vertices]
    lo = Vector(min(p[i] for p in pts) for i in range(3))
    hi = Vector(max(p[i] for p in pts) for i in range(3))
    return (lo + hi) / 2, max(hi - lo)


def aim(cam, sun, centre, azimuth, elevation):
    az, el = math.radians(azimuth), math.radians(elevation)
    cam.location = centre + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * 30
    cam.rotation_euler = (centre - cam.location).to_track_quat("-Z", "Y").to_euler()
    sun.rotation_euler = (math.radians(50), 0, az + math.radians(35))


def shoot(scene, path):
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def poses(scene, arm, cam, sun, centre, size):
    """The review set: the unit in its idle and mid-stride, without a background."""
    if any(bpy.data.actions.get(clip) is None for clip, _ in POSES):
        return
    scene.render.film_transparent = True
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.resolution_x = scene.render.resolution_y = POSE_PX
    cam.data.ortho_scale = size * 1.6
    meta = {"px_per_m": POSE_PX / cam.data.ortho_scale, "views": {}, "centres": {}}
    middle = Vector((centre.x, centre.y, 0))        # the game stands a unit on the middle of its rest box, not on its root
    for clip, share in POSES:
        action = bpy.data.actions[clip]
        arm.animation_data.action = action
        first, last = (int(f) for f in action.frame_range)
        rest(arm)
        scene.frame_set(first + round(share * (last - first)))
        for tag, azimuth, elevation in POSE_VIEWS:
            aim(cam, sun, centre, azimuth, elevation)
            bpy.context.view_layer.update()
            ground = world_to_camera_view(scene, cam, Vector((0, 0, 0)))
            meta["views"][f"{clip}_{tag}"] = [ground.x * POSE_PX, (1 - ground.y) * POSE_PX]
            boxed = world_to_camera_view(scene, cam, middle)
            meta["centres"][f"{clip}_{tag}"] = [boxed.x * POSE_PX, (1 - boxed.y) * POSE_PX]
            shoot(scene, f"{OUT}_pose_{clip}_{tag}.png")
    with open(f"{OUT}_pose.json", "w") as f:
        json.dump(meta, f)
    scene.render.film_transparent = False
    scene.render.image_settings.color_mode = "RGB"


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=GLB)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    arm.animation_data_create()
    arm.animation_data.action = None
    for track in list(arm.animation_data.nla_tracks):
        arm.animation_data.nla_tracks.remove(track)
    rest(arm)
    bpy.context.view_layer.update()
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x = scene.render.resolution_y = PX
    scene.world = bpy.data.worlds.new("w")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.58, 0.55, 0.56, 1)
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    sun.data.energy = 2.6
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = "ORTHO"
    cam.data.clip_end = 200
    for obj in (sun, cam):
        scene.collection.objects.link(obj)
    scene.camera = cam
    centre, size = bounds()
    cam.data.ortho_scale = size * 1.3
    for tag, azimuth, elevation in REST:
        aim(cam, sun, centre, azimuth, elevation)
        shoot(scene, f"{OUT}_{tag}.png")
    poses(scene, arm, cam, sun, centre, size)
    cam.data.ortho_scale = size * 1.7           # room for a lunge or a fall
    scene.render.resolution_x = scene.render.resolution_y = min(PX, 300)     # 70+ frames: small is enough
    for clip in CLIPS:
        action = bpy.data.actions.get(clip)
        if action is None:
            print("hand_views: no clip", clip)
            continue
        arm.animation_data.action = action
        first, last = (int(f) for f in action.frame_range)
        for i in range(FRAMES):
            rest(arm)                           # a channel the clip omits stays at rest
            scene.frame_set(first + round(i * (last - first) / FRAMES))
            for tag, azimuth, elevation in CLIP_VIEWS:
                aim(cam, sun, centre, azimuth, elevation)
                shoot(scene, f"{OUT}_{clip}_{tag}_{i:02d}.png")


main()
