"""Orthographic Blender stage with one fixed light rig."""

import os
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector

from . import projection as pj

# model-tools: the game checkout, its sprite folder and the run folder come from the profile (mt sprite sets them).
ROOT = Path(os.environ["MT_HOME"])
OUTPUT = Path(os.environ.get("MT_OUT") or ROOT / "assets/sprites")
RUNS = Path(os.environ.get("MT_RUNS") or ROOT / "artifacts/runs/art")
KINDS = ("lit", "metal", "glow", "holdout", "wet")
# Past this EEVEE hands back an empty picture and no error.
RENDER_LIMIT = 16384


class Stage:
    def __init__(self):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.scene = bpy.context.scene
        self.materials = {"lit": _worn("lit", 0.88, 0.0), "metal": _worn("metal", 0.38, 0.7), "glow": _glow(), "holdout": _holdout(), "wet": _wet(), "mask": _mask()}
        self._render_settings()
        self._lights()
        self._camera()
        self.objects, self.hairs = [], []
        # Subdivision level for the smooth parts of anything added; close-ups raise it.
        self.smooth = 0
        self.bloom = False
        RUNS.mkdir(parents=True, exist_ok=True)
        self.temp = RUNS / f"pass-{bpy.app.build_hash.decode()}-{os.getpid()}-{id(self)}.png"

    def _render_settings(self):
        s = self.scene
        s.render.engine = "BLENDER_EEVEE"
        s.render.film_transparent = True
        s.render.image_settings.file_format = "PNG"
        s.render.image_settings.color_mode = "RGBA"
        s.render.image_settings.color_depth = "8"
        s.render.image_settings.compression = 0
        s.render.dither_intensity = 0
        s.render.resolution_percentage = 100
        s.render.use_stamp = False
        s.display_settings.display_device = "sRGB"
        s.view_settings.view_transform = "Standard"
        s.view_settings.exposure = 0
        s.view_settings.gamma = 1
        s.eevee.taa_render_samples = 8
        s.eevee.shadow_pool_size = "1536"

    def _lights(self):
        world = bpy.data.worlds.new("sky")
        world.use_nodes = True
        back = world.node_tree.nodes["Background"]
        back.inputs[0].default_value = (0.36, 0.46, 0.58, 1)
        back.inputs[1].default_value = 0.58
        self.scene.world = world
        self.world = back
        self.sun = self.add_sun(pj.SUN, 4.0, (1.0, 0.86, 0.66), True)
        self.fill = self.add_sun(pj.TOWARD_CAMERA, 0.22, (0.62, 0.74, 1.0), False)
        # Moonlight from behind cuts the silhouette out of the dark.
        self.rim = self.add_sun(pj.RIGHT - pj.DOWN * 0.8 - pj.TOWARD_CAMERA * 0.25, 2.3, (0.5, 0.68, 1.0), False)

    def add_sun(self, direction, energy, colour, shadows):
        data = bpy.data.lights.new("sun", "SUN")
        data.energy, data.color, data.use_shadow, data.angle = energy, colour, shadows, 0.02
        obj = bpy.data.objects.new("sun", data)
        obj.rotation_euler = Vector(pj.to_blender(direction)).to_track_quat("Z", "Y").to_euler()
        self.scene.collection.objects.link(obj)
        return obj

    def _camera(self):
        data = bpy.data.cameras.new("camera")
        data.type = "ORTHO"
        data.sensor_fit = "HORIZONTAL"
        data.clip_start, data.clip_end = 0.1, 6000
        self.camera = bpy.data.objects.new("camera", data)
        self.scene.collection.objects.link(self.camera)
        self.scene.camera = self.camera
        axes = [pj.to_blender(pj.RIGHT), pj.to_blender(-pj.DOWN), pj.to_blender(pj.TOWARD_CAMERA)]
        self.rotation = Matrix(np.array(axes).T.tolist()).to_4x4()

    def frame(self, left, top, width, height, scale, ppu=pj.PPU):
        """Covers the plane rectangle that starts at left, top (pixels at `ppu`)."""
        across, down = (left + width / 2) / ppu, (top + height / 2) / ppu
        centre = pj.RIGHT * across + pj.DOWN * down + pj.TOWARD_CAMERA * 2500
        self.camera.matrix_world = Matrix.Translation(Vector(pj.to_blender(centre))) @ self.rotation
        self.camera.data.ortho_scale = width / ppu
        if max(width, height) * scale > RENDER_LIMIT:
            raise ValueError(f"render of {width * scale}x{height * scale} is past {RENDER_LIMIT}")
        self.scene.render.resolution_x = int(width * scale)
        self.scene.render.resolution_y = int(height * scale)

    def add(self, verts, mesh, mask=False, smooth=None):
        """Shadow masks and flat-shaded art stay faceted; with a smooth level, only the faces not marked crisp are subdivided."""
        level = 0 if mask else (self.smooth if smooth is None else smooth)
        flat = np.array(mesh.planes, bool) if level else np.zeros(len(mesh.faces), bool)
        crisp = np.array(mesh.crisp, bool) | flat if level else flat
        obj = self._object(verts, mesh, np.nonzero(~crisp)[0], mask, level)
        if (crisp & ~flat).any():
            # Teeth, claws and ear tips keep their points; they are only shaded smooth.
            self._object(verts, mesh, np.nonzero(crisp & ~flat)[0], mask, 0, True).parent = obj
        if flat.any():
            # Brow, cheekbone and jaw: neither subdivided nor smoothed.
            self._object(verts, mesh, np.nonzero(flat)[0], mask, 0).parent = obj
        if mesh.strands and not mask:
            self._hair(verts, mesh).parent = obj
        return obj

    def _object(self, verts, mesh, pick, mask, level, shaded=False):
        faces = [mesh.faces[i] for i in pick]
        data = bpy.data.meshes.new("mesh")
        data.from_pydata(pj.to_blender(verts).tolist(), [], faces)
        colours = data.color_attributes.new("col", "FLOAT_COLOR", "CORNER")
        colours.data.foreach_set("color", _corner_colours(mesh, pick))
        # Wear is mapped on the rest shape, so it rides the body instead of swimming between frames.
        rest = data.attributes.new("rest", "FLOAT_VECTOR", "POINT")
        rest.data.foreach_set("vector", mesh.array().astype(np.float32).ravel())
        for name in ["mask"] if mask else KINDS:
            data.materials.append(self.materials[name])
        if not mask:
            data.polygons.foreach_set("material_index", [KINDS.index(mesh.kinds[i]) for i in pick])
        if level or shaded:
            data.polygons.foreach_set("use_smooth", [True] * len(faces))
        obj = bpy.data.objects.new("mesh", data)
        if level:
            modifier = obj.modifiers.new("smooth", "SUBSURF")
            modifier.levels = modifier.render_levels = level
        self.scene.collection.objects.link(obj)
        self.objects.append(obj)
        return obj

    def _hair(self, verts, mesh):
        """Strands as real Blender curves, thick at the root and fine at the tip."""
        data = bpy.data.hair_curves.new("hair")
        data.add_curves([count for _, count in mesh.strands])
        points = np.concatenate([np.arange(first, first + count) for first, count in mesh.strands])
        flat = lambda a: np.asarray(a, dtype=np.float32).ravel()
        data.attributes["position"].data.foreach_set("vector", flat(pj.to_blender(verts[points])))
        data.attributes.new("radius", "FLOAT", "POINT").data.foreach_set("value", flat(mesh.strand_radius))
        data.attributes.new("col", "FLOAT_COLOR", "POINT").data.foreach_set("color", flat(np.c_[mesh.strand_colour, np.ones(len(points))]))
        data.attributes.new("rest", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", flat(mesh.array()[points]))
        data.materials.append(self.materials["lit"])
        obj = bpy.data.objects.new("hair", data)
        self.scene.collection.objects.link(obj)
        self.hairs.append(obj)
        return obj

    def clear(self):
        for obj in self.objects:
            data = obj.data
            bpy.data.objects.remove(obj)
            bpy.data.meshes.remove(data)
        for obj in self.hairs:
            data = obj.data
            bpy.data.objects.remove(obj)
            bpy.data.hair_curves.remove(data)
        self.objects, self.hairs = [], []

    def close_up(self, on=True):
        """Lightly smoothed masses (hard planes stay hard), room for their shadows, and a bloom: for portraits and the menu's howler."""
        self.smooth = 1 if on else 0
        self.scene.eevee.shadow_pool_size = "2048" if on else "1536"
        self.glow(on)

    def glow(self, on=True, size=0.6, threshold=0.35):
        """A soft bloom on whatever shines (the eyes), through the compositor's Glare. Close-ups only."""
        self.bloom = on
        if not on:
            self.scene.compositing_node_group = None
            return
        tree = bpy.data.node_groups.new("bloom", "CompositorNodeTree")
        tree.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        look = tree.nodes.new("CompositorNodeRLayers")
        look.scene, look.layer = self.scene, self.scene.view_layers[0].name
        glare = tree.nodes.new("CompositorNodeGlare")
        glare.inputs["Type"].default_value = "Fog Glow"
        glare.inputs["Threshold"].default_value = threshold
        glare.inputs["Size"].default_value = size
        # Blender may or may not have made the output node already.
        out = next((n for n in tree.nodes if n.bl_idname == "NodeGroupOutput"), None) or tree.nodes.new("NodeGroupOutput")
        tree.links.new(look.outputs["Image"], glare.inputs["Image"])
        tree.links.new(glare.outputs["Image"], out.inputs[0])
        self.scene.compositing_node_group = tree

    def render(self):
        """H x W x 4, sRGB, straight alpha, top row first."""
        self.scene.render.filepath = str(self.temp)
        bpy.ops.render.render(write_still=True)
        image = bpy.data.images.load(str(self.temp), check_existing=False)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        width, height = image.size
        pixels = np.empty(width * height * 4, dtype=np.float32)
        image.pixels.foreach_get(pixels)
        bpy.data.images.remove(image)
        self.temp.unlink()
        out = pixels.reshape(height, width, 4)[::-1].copy()
        return _glowing(out) if self.bloom else out


def _glowing(image):
    """The bloom comes back as colour with no alpha; give it the alpha of its own brightness."""
    light = image[..., :3].max(-1)
    halo = (image[..., 3] < 0.004) & (light > 0.004)
    image[halo, 3] = np.clip(image[halo, 3] + light[halo], 0, 1)
    image[halo, :3] = image[halo, :3] / np.maximum(light[halo], 1e-4)[:, None]
    return image


def _corner_colours(mesh, pick):
    sizes = np.array([len(mesh.faces[i]) for i in pick])
    rgba = np.ones((len(pick), 4), dtype=np.float32)
    rgba[:, :3] = np.array(mesh.colours, dtype=np.float32)[pick]
    return np.repeat(rgba, sizes, axis=0).ravel()


def _new_material(name):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    material.node_tree.nodes.clear()
    return material, material.node_tree.nodes, material.node_tree.links


def _output(nodes, links, shader):
    out = nodes.new("ShaderNodeOutputMaterial")
    links.new(shader.outputs[0], out.inputs["Surface"])


def _worn(name, roughness, metallic):
    """Colour, darkened by damp, dirt and wherever light cannot reach."""
    material, nodes, links = _new_material(name)
    colour = nodes.new("ShaderNodeAttribute")
    colour.attribute_name = "col"
    rest = nodes.new("ShaderNodeAttribute")
    rest.attribute_name = "rest"
    blotch = _noise(nodes, links, rest, 7.0)
    speck = _noise(nodes, links, rest, 34.0)
    occlusion = nodes.new("ShaderNodeAmbientOcclusion")
    occlusion.inputs["Distance"].default_value = 0.3
    stained = colour.outputs["Color"]
    layers = ((blotch, 0.32, 0.68, 0.42, 1.2), (speck, 0.3, 0.7, 0.72, 1.16), (occlusion.outputs["AO"], 0.15, 0.95, 0.3, 1.05))
    for source, low, high, dark, light in layers:
        stained = _times(nodes, links, stained, source, (low, high, dark, light))
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.45
    bump.inputs["Distance"].default_value = 0.03
    links.new(speck, bump.inputs["Height"])
    surface = nodes.new("ShaderNodeBsdfPrincipled")
    surface.inputs["Roughness"].default_value = roughness
    surface.inputs["Metallic"].default_value = metallic
    surface.inputs["Specular IOR Level"].default_value = 0.25
    links.new(stained, surface.inputs["Base Color"])
    links.new(bump.outputs["Normal"], surface.inputs["Normal"])
    _output(nodes, links, surface)
    return material


def _noise(nodes, links, where, scale):
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 5.0
    noise.inputs["Roughness"].default_value = 0.68
    links.new(where.outputs["Vector"], noise.inputs["Vector"])
    return noise.outputs["Fac"] if "Fac" in noise.outputs else noise.outputs[0]


def _times(nodes, links, colour, amount, limits):
    ranged = nodes.new("ShaderNodeMapRange")
    for socket, value in zip(("From Min", "From Max", "To Min", "To Max"), limits):
        ranged.inputs[socket].default_value = value
    links.new(amount, ranged.inputs["Value"])
    product = nodes.new("ShaderNodeVectorMath")
    product.operation = "SCALE"
    links.new(colour, product.inputs[0])
    links.new(ranged.outputs["Result"], product.inputs["Scale"])
    return product.outputs["Vector"]


def _glow():
    material, nodes, links = _new_material("glow")
    colour = nodes.new("ShaderNodeAttribute")
    colour.attribute_name = "col"
    emit = nodes.new("ShaderNodeEmission")
    links.new(colour.outputs["Color"], emit.inputs["Color"])
    _output(nodes, links, emit)
    return material


def _wet():
    """Glossy and dark: gums, lips, a nose, an eye: the sun leaves a bright point on it."""
    material = _worn("wet", 0.14, 0.0)
    surface = next(n for n in material.node_tree.nodes if n.bl_idname == "ShaderNodeBsdfPrincipled")
    surface.inputs["Specular IOR Level"].default_value = 0.9
    surface.inputs["Coat Weight"].default_value = 0.6
    surface.inputs["Coat Roughness"].default_value = 0.05
    # No speckle on a wet surface: it must read smooth, not glittering.
    for link in list(surface.inputs["Normal"].links):
        material.node_tree.links.remove(link)
    return material


def _holdout():
    material, nodes, links = _new_material("holdout")
    _output(nodes, links, nodes.new("ShaderNodeHoldout"))
    return material


def _mask():
    material, nodes, links = _new_material("mask")
    emit = nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (1, 1, 1, 1)
    _output(nodes, links, emit)
    return material
