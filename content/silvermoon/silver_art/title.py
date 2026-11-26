"""The menu is a place: inside the village gate on a night of eclipse. Each object is a button and has its
name burned into a plank on it. Through the gate lies the valley, where the play page is a notice board.

Exports the resting shot, one filmed camera move per destination, and where each button is on screen.
"""

import json
import math
import zlib

import bpy
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

from . import beast, dds, nature, palette, parts, pixel, png, records, village
from . import projection as pj
from .geom import Mesh, rot_x, rot_y, rot_z
from .rig import Rig
from .stage import KINDS, OUTPUT, ROOT, _new_material, _output

WIDTH, HEIGHT = 2880, 1620
ARRIVAL = 2240, 1260
# left, top, width, height of the part every screen shape from 4:3 to 21:9 shows whole.
SAFE = (0.14, 0.16, 0.72, 0.64)
FILM_WIDTH, FILM_HEIGHT = 1280, 720
# Frames per visit. The way through the gate is a walk; the others are a step.
FRAMES = {"play": 28, "manual": 18, "options": 14, "quit": 14}
LENS = 22
SHIFT = -0.045
HOME = ((0.0, 11.2, 2.55), (0.0, 0.0, 2.75))
# Every visit ends square on a surface the interface writes on: see facing_view().
FILMS = ("play", "manual", "options", "quit")
FOG = np.array([0.020, 0.030, 0.036])
MOON, MOON_RADIUS = (11.6, -40.0, 10.6), 3.8
PERCH = (6.6, -19.0, 4.3)
# Fur needs light to read: the moon behind it, the village fires below it.
HOWLER_SIZE = 1.25
# A breath and a howl, looped over the resting shot.
HOWL_FRAMES, HOWL_FPS = 12, 8
TITLE_FONT = ROOT / "assets/fonts/Almendra-Bold.ttf"
BOOK = (-2.6, 2.75, 0.0)
# The open book: its slope, and each page's size (width, depth, thickness), tilt toward the spine and bevel.
SLOPE = rot_z(0.2) @ rot_x(-0.5)
DESK = 1.14
LEAF = (0.4, 0.54, 0.07)
LEAF_TILT, LEAF_BEVEL = 0.14, 0.02
# How much of the arrival frame's width the two open pages take.
SPREAD = 0.70
# Where the pages' middle sits in that frame: a little high, the Voltar button hangs below.
SPREAD_MIDDLE = 0.47
ANVIL = (3.75, 1.7, 0.0)
# The way out stands at the far left, its arrow pointing off the picture.
SIGN = (-4.85, 1.0, 0.0)
GATE_SCALE, GATE_HINGE = 1.15, 1.75
# How far the leaves swing outward, into the valley.
OPEN_ANGLE = 1.5
# The ledger on its bench by the anvil: where it stands, how it leans, both its pages together, and the
# gutter between them.
LEDGER_AT, LEDGER_TOP = (2.75, 2.75), 0.95
LEDGER_TURN = rot_x(-0.62)
LEDGER_SHEET, GUTTER = (1.16, 0.66), 0.014
# The plank hung from the signpost. "Sair" is burned into its top; the question is written under it.
PLANK_AT, PLANK_SIZE = (SIGN[0] - 0.05, SIGN[1] + 0.17, 1.2), (1.3, 0.07, 0.66)
PLANK_WORD = 0.24
# The aged rim of every sheet; the interface writes inside it.
SHEET_EDGE = 0.02
# Pixels to the metre of every painted surface.
PX = 1100
# What share of the picture's width each surface takes at arrival.
SHARE = {"play": 0.8, "options": 0.56, "quit": 0.5}
TORCHES = ((-2.35, 0.45, 2.75), (2.35, 0.45, 2.75))
# Each button's name, burned into a plank: the word, where the plank's face is, the letters' height, and
# whether the plank is a new one (False: the word goes on a plank already there).
LABELS = {
    "play": ("Jogar", (0.0, 0.32, 2.74), 0.3, True),
    "manual": ("Caderno", (BOOK[0], BOOK[1] + 0.36, 0.6), 0.23, True),
    "options": ("Opções", (LEDGER_AT[0], LEDGER_AT[1] + 0.47, 0.62), 0.23, True),
    "quit": ("Sair", (PLANK_AT[0], PLANK_AT[1] + PLANK_SIZE[1] / 2, PLANK_AT[2] + 0.14), PLANK_WORD, False),
}
# Beyond the gate: the fork in the road where the notice board stands, and where the valley starts to fall.
FORK = (0.0, -6.4)
FALL = -7.6
# The board: its posts' spread, the panel's size and height, and the three notices pinned to it
# (left edge, bottom, width, height on the panel, in metres from its lower left).
STAND_POSTS, PANEL, PANEL_LOW = 2.62, (2.46, 1.34), 0.62
NOTICES = ((0.1, 0.12, 0.7, 1.1), (0.88, 0.1, 0.7, 1.14), (1.66, 0.12, 0.7, 1.1))
CASTLE = (-7.5, -40.0, 4.6)


def build(stage):
    props = scene(stage)
    light(stage)
    # The resting shot without the howler: it is laid over it alive. Its masks are cut without it too.
    hide(props["howler"], True)
    png.write(OUTPUT / "title.png", grade(shoot(stage, HOME, (WIDTH, HEIGHT))))
    (OUTPUT / "menu").mkdir(parents=True, exist_ok=True)
    png.write(OUTPUT / "menu/plank.png", plank_picture())
    found = {name: button(stage, props, name) for name in FILMS}
    embers = {name: ember(stage, props, name) for name in FILMS}
    hide(props["howler"], False)
    ends = end_views(stage)
    layout = {"safe": SAFE, "objects": found, "embers": embers, "flames": flames_on_screen(stage), "eyes": eyes_on_screen(stage)}
    layout["frames"] = FRAMES
    layout["pages"] = pages_on_screen(stage, ends["manual"])
    layout["board"] = quad_on_screen(stage, ends["play"], board_points())
    layout["notices"] = notice_spans()
    left, right = folio_points()
    layout["folio"] = {"left": quad_on_screen(stage, ends["options"], left), "right": quad_on_screen(stage, ends["options"], right)}
    layout["sign"] = quad_on_screen(stage, ends["quit"], plank_points())
    layout["howler"] = howl_loop(stage, props)
    framed({**found, "howler": layout["howler"]})
    (OUTPUT / "menu/menu.json").write_text(json.dumps(layout, indent=1) + "\n", encoding="utf-8")
    for name, end in ends.items():
        film(stage, props, name, end)
    records.save("title", {"file": "title.png"})


def end_views(stage):
    """Where each visit ends: square on the surface its page is written on."""
    up = np.array([0, 1.0, 0])
    folio = [p for page in folio_points() for p in page]
    return {
        "play": facing_view(stage, board_points(), up, SHARE["play"]),
        "manual": reading_view(stage),
        "options": facing_view(stage, folio, LEDGER_TURN @ np.array([0, 0, 1.0]), SHARE["options"]),
        "quit": facing_view(stage, plank_points(), up, SHARE["quit"]),
    }


def framed(found):
    """The gate that keeps every button, and the howler, on every screen."""
    left, top, width, height = SAFE
    out = []
    for name, spot in found.items():
        x, y, w, h = spot["box"]
        if x < left or y < top or x + w > left + width or y + h > top + height:
            out.append(f"{name} {spot['box']}")
    if out:
        raise SystemExit(f"menu objects outside the safe frame {SAFE}: {'; '.join(out)}")


# --- paper and timber: surfaces with a material of their own


class Piece(Mesh):
    """A mesh whose points also remember where they sit on a sheet, so a painted texture rides the sheet
    instead of the world: it stays put when the gate swings."""

    def __init__(self, name="mesh", grain=0.05):
        super().__init__(name, grain)
        self.sheet = []

    def add(self, verts, faces, colour, shade=1.0, kind="lit", weights=None):
        super().add(verts, faces, colour, shade, kind, weights)
        self.sheet.extend([(0.0, 0.0, 0.0)] * len(verts))

    def merge(self, other, move=(0, 0, 0), turn=None, scale=1.0):
        super().merge(other, move, turn, scale)
        self.sheet.extend(getattr(other, "sheet", [(0.0, 0.0, 0.0)] * len(other.verts)))


# Face kinds beyond the stage's own, each with its material.
SKINS = {}


def smooth(lo, hi, x):
    t = np.clip((x - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def blur(field, sy, sx):
    """Gaussian blur by FFT; it wraps, so a tile stays a tile."""
    h, w = field.shape
    reach = np.exp(-2 * np.pi**2 * ((np.fft.fftfreq(h)[:, None] * sy) ** 2 + (np.fft.rfftfreq(w)[None, :] * sx) ** 2))
    return np.fft.irfft2(np.fft.rfft2(field) * reach, s=(h, w)).astype(np.float32)


def noise(rng, shape, sy, sx=None):
    """Unit-variance noise with features about `sy` by `sx` pixels."""
    field = blur(rng.standard_normal(shape).astype(np.float32), sy, sy if sx is None else sx)
    return field / (field.std() + 1e-9)


def tint(tone, weight, colour):
    """Pull `tone` toward `tone * colour` by `weight`, pixel by pixel."""
    return tone * (1 + weight[..., None] * (np.asarray(colour, np.float32) - 1))


def hairs(rng, shape, count, length):
    """Loose fibres: short light and dark strokes in every direction."""
    h, w = shape
    layer = np.zeros(shape, np.float32)
    for _ in range(count):
        at, turn, run = rng.uniform(0, (w, h)), rng.uniform(0, math.pi), rng.uniform(0.3, 1.0) * length
        t = np.linspace(-0.5, 0.5, int(run) + 2) * run
        ix = np.clip((at[0] + np.cos(turn) * t).astype(int), 0, w - 1)
        iy = np.clip((at[1] + np.sin(turn) * t).astype(int), 0, h - 1)
        layer[iy, ix] += rng.choice([-1.0, 1.0])
    return blur(layer, 0.7, 0.7) * 5


def stroke(frame, a, b, width):
    """How much of each pixel a stroke from a to b (metres) covers."""
    xs, ys, px = frame
    top = np.maximum(a, b) + width * 2
    low = np.minimum(a, b) - width * 2
    x0, x1 = max(int(low[0] * px), 0), min(int(top[0] * px) + 1, xs.shape[1])
    y0, y1 = max(int(low[1] * px), 0), min(int(top[1] * px) + 1, xs.shape[0])
    out = np.zeros(xs.shape, np.float32)
    if x1 <= x0 or y1 <= y0:
        return out
    x, y = xs[y0:y1, x0:x1], ys[y0:y1, x0:x1]
    ab = np.asarray(b, float) - a
    along = np.clip(((x - a[0]) * ab[0] + (y - a[1]) * ab[1]) / max(ab @ ab, 1e-9), 0, 1)
    out[y0:y1, x0:x1] = smooth(width, width * 0.35, np.hypot(x - a[0] - along * ab[0], y - a[1] - along * ab[1]))
    return out


def marked(rng, frame, tone, relief, marks, scratch, wear):
    """Old nail holes with their rust streaks, tally scratches, a torn scrap: used, not new."""
    xs, ys, px = frame
    for mark in marks:
        if mark[0] == "hole":
            _, hx, hy, r = mark
            d = np.hypot(xs - hx, ys - hy)
            tone = tint(tone, 0.9 * smooth(r, r * 0.5, d), wear["hole"])
            tone = tint(tone, 0.4 * smooth(r * 3, r, d), wear["ring"])
            streak = np.exp(-(((xs - hx) / (r * 1.1)) ** 2)) * smooth(0, 1, (hy - ys) / (r * 9)) * smooth(r * 14, 0, hy - ys)
            tone = tint(tone, 0.5 * streak * smooth(0, r * 2, hy - ys), wear["rust"])
            relief = relief - 0.5 * smooth(r, r * 0.4, d)
        elif mark[0] == "tally":
            _, tx, ty, tall = mark
            cover = np.zeros(xs.shape, np.float32)
            for k in range(4):
                lean = rng.uniform(-0.01, 0.01)
                cover = np.maximum(cover, stroke(frame, (tx + k * tall * 0.22, ty), (tx + k * tall * 0.22 + lean, ty + tall), tall * 0.035))
            cover = np.maximum(cover, stroke(frame, (tx - tall * 0.12, ty + tall * 0.2), (tx + tall * 0.8, ty + tall * 0.78), tall * 0.035))
            cover = cover * (0.75 + 0.25 * noise(rng, xs.shape, 2.0))
            tone = tint(tone, scratch * np.clip(cover, 0, 1), wear["scratch"])
            relief = relief - 0.6 * cover
        elif mark[0] == "scrap":
            tone, relief = scrap(rng, frame, tone, relief, mark[1:], wear)
    return tone, relief


def scrap(rng, frame, tone, relief, box, wear):
    """What is left of an old notice: a ragged pale patch with a shadow under its torn edge and its own nail."""
    xs, ys, px = frame
    x0, y0, x1, y1 = box
    rag = 0.014 * noise(rng, xs.shape, 0.012 * px)
    inside = np.minimum.reduce([xs - x0, x1 - xs, ys - y0, y1 - ys]) + rag
    patch = smooth(0.0, 0.004, inside)
    tone = tint(tone, 0.55 * smooth(0.016, 0.0, -inside) * (1 - patch), wear["shadow"])
    tone = tint(tone, 0.6 * patch, wear["scrap"])
    for k in range(3):
        row = y1 - 0.045 * (k + 1)
        tone = tint(tone, 0.25 * patch * stroke(frame, (x0 + 0.04, row), (x1 - 0.05 - 0.03 * k, row), 0.004), wear["smudge"])
    relief = relief + 0.12 * patch
    return tone, relief


PAPER_WEAR = {
    "hole": (0.12, 0.09, 0.07), "ring": (0.62, 0.5, 0.38), "rust": (0.55, 0.36, 0.22), "scratch": (0.42, 0.37, 0.33),
    "shadow": (0.55, 0.47, 0.38), "scrap": (1.06, 1.05, 1.07), "smudge": (0.7, 0.66, 0.62),
}
WOOD_WEAR = {
    "hole": (0.08, 0.06, 0.05), "ring": (0.55, 0.48, 0.42), "rust": (0.45, 0.3, 0.2), "scratch": (1.9, 1.75, 1.55),
    "shadow": (0.5, 0.45, 0.4), "scrap": (1.0, 1.0, 1.0), "smudge": (1.0, 1.0, 1.0),
}


def paper_maps(name, size, marks, ruled=False, gutter=False):
    """Fibre, damp, tide lines, foxing, scorched edges: parchment that has been kept in a damp place. Linear colour and relief."""
    width, height = size
    w, h = int(width * PX), int(height * PX)
    rng = np.random.default_rng(zlib.crc32(name.encode()))
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    frame = ((xs + 0.5) / PX, (ys + 0.5) / PX, PX)
    x, y = frame[0], frame[1]
    shape = (h, w)
    tone = np.broadcast_to(palette.linear("paper", 1.08), (h, w, 3)).astype(np.float32).copy()
    tone = tint(tone, 0.55 * smooth(0.0, 1.7, noise(rng, shape, 0.1 * PX)), (0.72, 0.6, 0.45))
    tide = noise(rng, shape, 0.05 * PX)
    tone = tint(tone, 0.2 * np.exp(-(((tide - 0.9) / 0.14) ** 2)), (0.7, 0.55, 0.38))
    fox = smooth(2.5, 3.2, noise(rng, shape, 0.0025 * PX)) * smooth(0.0, 1.0, noise(rng, shape, 0.12 * PX))
    tone = tint(tone, 0.6 * fox, (0.6, 0.38, 0.2))
    tone = tint(tone, 0.6 * smooth(3.0, 3.8, noise(rng, shape, 1.0)), (0.45, 0.35, 0.25))
    fibre = 0.5 * (noise(rng, shape, 0.7, 10) + noise(rng, shape, 10, 0.7)) + 0.35 * hairs(rng, shape, int(width * height * 2600), 0.03 * PX)
    tone = tone * (1 + 0.04 * fibre + 0.03 * noise(rng, shape, 0.8))[..., None]
    if ruled:
        tone = tint(tone, 0.5 * ruling(frame, size), (0.62, 0.6, 0.6))
    edge = np.minimum.reduce([x, width - x, y, height - y]) + 0.004 * noise(rng, shape, 0.014 * PX)
    tone = tint(tone, 0.8 * smooth(0.07, 0.0, edge), (0.78, 0.6, 0.42))
    scorch = smooth(0.013, 0.003, edge)
    tone = tint(tone, 0.85 * scorch, (0.15, 0.1, 0.07))
    if gutter:
        tone = tint(tone, 0.6 * np.exp(-(((x - width / 2) / 0.085) ** 2)), (0.55, 0.45, 0.35))
    relief = 0.5 + 0.1 * fibre - 0.25 * scorch
    tone, relief = marked(rng, frame, tone, relief, marks, 0.55, PAPER_WEAR)
    return tone, relief


def ruling(frame, size):
    """A ledger's faint horizontal lines and the double rule down each page."""
    x, y, _ = frame
    width, height = size
    pitch = 0.0385
    phase = (height - y) % pitch
    lines = smooth(0.0014, 0.0004, np.minimum(phase, pitch - phase)) * smooth(0.08, 0.1, height - y) * 0.55
    page = np.abs(x - width / 2)
    double = smooth(0.0013, 0.0004, np.abs(page - 0.075)) + smooth(0.0013, 0.0004, np.abs(page - 0.082))
    return np.clip(lines + double, 0, 1)


def wood_maps(name, size, marks, rings, knots=()):
    """Weathered oak: grain along the plank, rings, a knot, a crack, silvering, dirt in the edges, bright worn arrises."""
    width, height = size
    w, h = int(width * PX), int(height * PX)
    rng = np.random.default_rng(zlib.crc32(name.encode()))
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    frame = ((xs + 0.5) / PX, (ys + 0.5) / PX, PX)
    x, y = frame[0], frame[1]
    shape = (h, w)
    base = palette.linear("oak") * 0.45 + palette.linear("weathered") * 0.35 + palette.linear("oak_pale") * 0.2
    streak, band = noise(rng, shape, 2.2, 0.2 * PX), noise(rng, shape, 0.014 * PX, 0.3 * PX)
    wave = 0.5 + 0.5 * np.sin(2 * np.pi * (rings * y / height + 0.5 * band + 0.12 * streak))
    tone = np.broadcast_to(base, (h, w, 3)).astype(np.float32) * (1 + 0.05 * streak + 0.1 * band)[..., None]
    tone = tint(tone, 0.5 * (1 - wave) ** 2, (0.66, 0.56, 0.46))
    tone = tint(tone, 0.45 * smooth(0.2, 1.6, noise(rng, shape, 0.15 * PX, 0.4 * PX)), (1.12, 1.12, 1.16))
    for kx, ky, r in knots:
        d = np.hypot(x - kx, (y - ky) * 1.7)
        tone = tint(tone, 0.8 * smooth(r, r * 0.25, d), (0.34, 0.27, 0.2))
        tone = tint(tone, 0.3 * (0.5 + 0.5 * np.sin(d * 2 * math.pi / (r * 0.55))) * smooth(r * 2.4, r, d), (0.7, 0.62, 0.55))
    wobble = np.convolve(rng.standard_normal(w), np.exp(-0.5 * (np.arange(-80, 81) / 30.0) ** 2), "same")
    crack_y = rng.uniform(0.8, 0.88) * height + 0.012 * wobble / (wobble.std() + 1e-9)
    crack = smooth(0.0016, 0.0003, np.abs(y - crack_y[None, :])) * smooth(0.4 * width, 0.45 * width, x) * smooth(0.62 * width, 0.55 * width, x)
    tone = tint(tone, 0.9 * crack, (0.12, 0.09, 0.07))
    edge = np.minimum.reduce([x, width - x, y, height - y])
    tone = tint(tone, 0.45 * smooth(0.05, 0.0, edge), (0.6, 0.55, 0.5))
    tone = tint(tone, 0.45 * smooth(0.007, 0.001, edge), (1.5, 1.42, 1.35))
    relief = 0.5 + 0.15 * streak + 0.08 * band - 0.35 * crack
    tone, relief = marked(rng, frame, tone, relief, marks, 0.6, WOOD_WEAR)
    return tone, relief


def image(name, field, colour):
    """A texture from numbers. Colour goes in as sRGB."""
    shown = palette.linear_to_srgb(field) if colour else np.clip(field, 0, 1)[..., None] * np.ones(3, np.float32)
    h, w = shown.shape[:2]
    made = bpy.data.images.new(name, w, h, alpha=False)
    made.colorspace_settings.name = "sRGB" if colour else "Non-Color"
    rgba = np.ones((h, w, 4), np.float32)
    rgba[..., :3] = shown
    made.pixels.foreach_set(rgba.ravel())
    made.update()
    return made


def skin(kind, tone, relief, rough, glow, bump, repeat=False):
    """The material for a face kind: a texture on the sheet's own coordinates, lit like anything else.
    `glow` is a little light of the paper's own, so ink on the dark side of a page can still be read."""
    material, nodes, links = _new_material(kind)
    where = nodes.new("ShaderNodeAttribute")
    where.attribute_name = "sheet"
    paint = nodes.new("ShaderNodeTexImage")
    paint.image = image(f"{kind} colour", tone, True)
    height = nodes.new("ShaderNodeTexImage")
    height.image = image(f"{kind} relief", relief, False)
    for texture in (paint, height):
        texture.extension = "REPEAT" if repeat else "EXTEND"
        links.new(where.outputs["Vector"], texture.inputs["Vector"])
    wear = nodes.new("ShaderNodeAttribute")
    wear.attribute_name = "col"
    lit = nodes.new("ShaderNodeVectorMath")
    lit.operation = "MULTIPLY"
    links.new(paint.outputs["Color"], lit.inputs[0])
    links.new(wear.outputs["Color"], lit.inputs[1])
    ridge = nodes.new("ShaderNodeBump")
    ridge.inputs["Strength"].default_value = bump
    ridge.inputs["Distance"].default_value = 0.004
    links.new(height.outputs["Color"], ridge.inputs["Height"])
    surface = nodes.new("ShaderNodeBsdfPrincipled")
    surface.inputs["Roughness"].default_value = rough
    surface.inputs["Specular IOR Level"].default_value = 0.2
    surface.inputs["Emission Strength"].default_value = glow
    links.new(lit.outputs["Vector"], surface.inputs["Base Color"])
    links.new(lit.outputs["Vector"], surface.inputs["Emission Color"])
    links.new(ridge.outputs["Normal"], surface.inputs["Normal"])
    _output(nodes, links, surface)
    SKINS[kind] = material
    return kind


def put(stage, mesh):
    """`stage.add`, then the sheets' own materials and their coordinates."""
    kinds = list(mesh.kinds)
    mesh.kinds = [k if k in KINDS else "lit" for k in kinds]
    obj = stage.add(mesh.array(), mesh)
    mesh.kinds = kinds
    own = sorted({k for k in kinds if k not in KINDS})
    if not own:
        return obj
    data = obj.data
    for k in own:
        data.materials.append(SKINS[k])
    data.polygons.foreach_set("material_index", [KINDS.index(k) if k in KINDS else len(KINDS) + own.index(k) for k in kinds])
    data.polygons.foreach_set("use_smooth", [k.startswith("paper") for k in kinds])
    where = data.attributes.new("sheet", "FLOAT_VECTOR", "POINT")
    where.data.foreach_set("vector", np.array(mesh.sheet, np.float32).ravel())
    return obj


def surface(m, point, nu, nv, kind, span=(0.0, 0.0, 1.0, 1.0), colour=None):
    """A sheet as a grid of quads. point(u, v) is where (u, v) in 0..1 lies in the world; the texture runs
    over `span` = left, bottom, right, top of the picture."""
    start = len(m.verts)
    for j in range(nv + 1):
        for i in range(nu + 1):
            u, v = i / nu, j / nv
            m.verts.append(np.asarray(point(u, v), float))
            m.weights.append({m.bone: 1.0})
            m.sheet.append((span[0] + u * (span[2] - span[0]), span[1] + v * (span[3] - span[1]), 0.0))
    for j in range(nv):
        for i in range(nu):
            a = start + j * (nu + 1) + i
            m.faces.append((a, a + 1, a + nu + 2, a + nu + 1))
            m.colours.append(np.ones(3) if colour is None else colour(j))
            m.kinds.append(kind)


def timber(m, centre, size, kind, grain_along=0, turn=None, bevel=0.02, shade=1.0, seed=0.0):
    """A box of oak whose texture runs along `grain_along` (0 = x, 2 = z), a different stretch of the tile for each."""
    n0 = len(m.verts)
    m.box(centre, size, np.ones(3), turn, bevel, shade=shade, kind=kind)
    across = 2 if grain_along == 0 else 0
    for i in range(n0, len(m.verts)):
        local = np.asarray(m.verts[i]) - centre
        m.sheet[i] = (local[grain_along] + seed, local[across] + seed * 0.37, 0.0)


def paper_skin(kind, size, marks, **kw):
    if kind not in SKINS:
        skin(kind, *paper_maps(kind, size, marks, **kw), rough=0.9, glow=0.1, bump=0.5)
    return kind


def wood_skin(kind, size, marks, rings=3, knots=()):
    if kind not in SKINS:
        skin(kind, *wood_maps(kind, size, marks, rings, knots), rough=0.85, glow=0.03, bump=0.6)
    return kind


def board_wood():
    """One metre of grain to cut the board's planks and rails from."""
    if "timber:tile" not in SKINS:
        tone, relief = wood_maps("timber:tile", (1.0, 1.0), [], 4)
        skin("timber:tile", tone, relief, rough=0.9, glow=0.0, bump=0.6, repeat=True)
    return "timber:tile"


# --- the place


def scene(stage):
    """name: the objects that make it up. A button's plank is `label_` and its burned word `letters_` + its name."""
    stage.clear()
    parts_of = {
        "play": [gate(), doors(0.0)],
        "manual": [lectern(), book(0.0)],
        "options": [smithy(), ledger(0.0), bench()],
        "quit": [signpost()],
        "howler": [howler(stage)],
        "beyond": [valley(), woods(), castle(), homesteads(), notice_stand(), road_torches()],
        "rest": [sky(), moon(), far_woods(), crag(), ground(), wall(), trees(), graves()],
    }
    for name, label in LABELS.items():
        word, plank = labelled(name, *label)
        parts_of[f"letters_{name}"] = [word]
        parts_of[f"label_{name}"] = [plank] if plank else []
    placed = {}
    for name, meshes in parts_of.items():
        placed[name] = [put(stage, mesh) for mesh in meshes]
    # Fog is not a surface: masks and the howler's strip are shot without it, or it would fill them.
    placed["mist"] = [mist(stage)]
    return placed


def owned(name):
    """Every part that lights up with a button: the object, its plank and the word on it."""
    return {name, f"label_{name}", f"letters_{name}"}


# --- names burned into planks


def lettering(text, height, depth=0.004):
    """The title face's letters as thin solids, centred: x along the word, z up, y out of the face, back at y = 0."""
    curve = bpy.data.curves.new("label", "FONT")
    curve.body, curve.size, curve.extrude = text, height, depth / 2
    curve.font = bpy.data.fonts.load(str(TITLE_FONT), check_existing=True)
    curve.align_x, curve.align_y = "CENTER", "CENTER"
    obj = bpy.data.objects.new("label", curve)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.update()
    shaped = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    made = shaped.to_mesh()
    # Blender's text lies in its x-y plane, extruded along z: here that plane stands up and faces +y.
    verts = np.array([(v.co.x, v.co.z + depth / 2, v.co.y) for v in made.vertices], float)
    faces = [tuple(p.vertices) for p in made.polygons]
    shaped.to_mesh_clear()
    bpy.data.objects.remove(obj)
    bpy.data.curves.remove(curve)
    return verts, faces


def labelled(name, text, face, height, own_plank):
    """The word, burned dark into the face of a plank whose middle is `face`; and the plank, if it is a new one."""
    verts, faces = lettering(text, height)
    word = Mesh(f"menu letters {name}", grain=0)
    word.add(verts + np.asarray(face) + (0, 0.001, 0), faces, "soot", 0.42)
    if not own_plank:
        return word, None
    span = verts[:, 0].max() - verts[:, 0].min()
    size = (span + height * 1.5, 0.06, height * 1.75)
    plank = Piece(f"menu plank {name}")
    centre = np.asarray(face) - (0, size[1] / 2, 0)
    kind = wood_skin(f"timber:{name}", (size[0], size[2]), [("hole", 0.06, size[2] * 0.7, 0.008), ("tally", size[0] - 0.16, 0.02, 0.06)], knots=((size[0] * 0.8, size[2] * 0.3, 0.02),))
    faced(plank, centre, size, kind)
    nails(plank, centre, size)
    hangers(plank, name, centre, size)
    return word, plank


def plank_picture():
    """The way back, drawn over every page: a short plank of the same oak as the names, lit from above left by a
    warm lamp, darker at its bevelled edges, with a nail at each end."""
    size = (0.62, 0.17)
    tone, _ = wood_maps("timber:back", size, [("hole", 0.035, 0.12, 0.006)], 3, knots=((0.47, 0.05, 0.011),))
    h, w = tone.shape[:2]
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    u, v = xs / w, 1 - ys / h
    lamp = 0.62 + 0.38 * np.exp(-(((u - 0.3) / 0.55) ** 2 + ((v - 0.9) / 0.9) ** 2))
    edge = np.minimum.reduce([xs, w - 1 - xs, ys, h - 1 - ys])
    lit = tone * lamp[..., None] * (0.55 + 0.45 * smooth(0, 9, edge))[..., None]
    for nx in (0.06, 0.94):
        d = np.hypot(xs - nx * w, ys - 0.5 * h)
        lit = tint(lit, smooth(9, 7, d), (0.25, 0.25, 0.27))
        lit = tint(lit, 0.6 * smooth(4, 1, np.hypot(xs - nx * w + 2, ys - 0.5 * h + 2)), (2.2, 2.2, 2.3))
    out = np.ones((h, w, 4), np.float32)
    out[..., :3] = palette.linear_to_srgb(lit)
    out[..., 3] = smooth(0, 1.5, edge)
    return out[::-1]


def faced(m, centre, size, kind, turn=None):
    """A plank whose painted texture runs over its front: (width, height) metres of the sheet, x along, z up."""
    n0 = len(m.verts)
    m.box(centre, size, np.ones(3), turn, bevel=0.018, shade=0.9, kind=kind)
    back = np.eye(3) if turn is None else turn.T
    for i in range(n0, len(m.verts)):
        local = back @ (np.asarray(m.verts[i]) - centre)
        m.sheet[i] = (0.5 + local[0] / size[0], 0.5 + local[2] / size[2], 0.0)


def nails(m, centre, size, turn=None):
    """Four iron heads near the corners of a plank's face."""
    face = np.eye(3) if turn is None else turn
    for sx in (-1, 1):
        for sz in (-1, 1):
            at = np.asarray(centre) + face @ np.array([sx * (size[0] / 2 - 0.045), size[1] / 2 + 0.006, sz * (size[2] / 2 - 0.04)])
            m.ball(at, (0.018, 0.009, 0.018), "iron_bright", detail=0)


def hangers(m, name, centre, size):
    """The gate's plank hangs from the lintel on two chains of links; the others are nailed where they are."""
    if name != "play":
        return
    top = centre[2] + size[2] / 2
    for sx in (-1, 1):
        x = centre[0] + sx * (size[0] / 2 - 0.12)
        for k in range(4):
            z = top + 0.04 + k * 0.07
            m.tube([(x, centre[1], z), (x, centre[1], z + 0.06)], 0.012, "iron", sides=5)


def misted(mesh, amount, flat=False):
    """Distance is mist: colours drown in it. Far things are pure silhouette."""
    mesh.colours = [np.asarray(c) * (1 - amount) + FOG * amount for c in mesh.colours]
    if flat:
        mesh.kinds = ["glow"] * len(mesh.kinds)
    return mesh


def sky():
    m = Mesh("menu sky", grain=0)
    high, low = np.array([0.002, 0.004, 0.008]), np.array([0.030, 0.040, 0.046])
    for i in range(48):
        k = i / 47
        z0, z1 = -4 + i * 0.8, -3.2 + i * 0.8
        tint = low + (high - low) * min(k * 1.5, 1)
        m.poly([(-50, -46, z0), (50, -46, z0), (50, -46, z1), (-50, -46, z1)], tint, kind="glow")
    return m


def disc(m, centre, radius, colour, sides=56):
    x, y, z = centre
    ring = [(x + math.cos(math.tau * i / sides) * radius, y, z + math.sin(math.tau * i / sides) * radius) for i in range(sides)]
    m.poly(ring, colour, kind="glow")


def moon():
    m = Mesh("menu moon", grain=0)
    centre = np.array(MOON)
    for i in range(40):
        k = i / 39
        tint = np.array([0.0135, 0.0185, 0.022]) * (1 - k**2.2) + np.array([0.085, 0.034, 0.032]) * k**2.2
        disc(m, centre + (0, 0.007 * i, 0), MOON_RADIUS * (1.7 - 0.66 * k), tint)
    disc(m, centre + (0, 0.3, 0), MOON_RADIUS, np.array([0.62, 0.56, 0.46]))
    umbra(m, centre + (0.42, 0.34, 0.22), MOON_RADIUS * 0.93)
    return m


def umbra(m, centre, radius):
    """Old blood over seas and scars: mottled, darker toward the bite."""
    r = m.rng
    seas = [(r.uniform(-0.7, 0.7), r.uniform(-0.7, 0.7), r.uniform(0.08, 0.3)) for _ in range(26)]
    rings, sides = 30, 96
    for i in range(rings):
        for j in range(sides):
            k0, k1 = i / rings, (i + 1) / rings
            a0, a1 = math.tau * j / sides, math.tau * (j + 1) / sides
            u, v = (k0 + k1) / 2 * math.cos((a0 + a1) / 2), (k0 + k1) / 2 * math.sin((a0 + a1) / 2)
            sea = sum(math.exp(-((u - sx) ** 2 + (v - sy) ** 2) / size**2) for sx, sy, size in seas)
            level = max(0.22, 1.0 - 0.3 * sea + r.uniform(-0.07, 0.07)) * (0.8 + 0.4 * max(-u, 0))
            corners = [(k0, a0), (k1, a0), (k1, a1), (k0, a1)]
            points = [centre + radius * np.array([k * math.cos(a), 0, k * math.sin(a)]) for k, a in corners]
            m.poly(points, np.array([0.165, 0.026, 0.02]) * level, kind="glow")


def far_woods():
    m = Mesh("menu woods", grain=0)
    r = m.rng
    for y, mist, base in ((-44, 0.86, 2.4), (-36, 0.74, -2.6), (-27, 0.6, -5.6)):
        tint = np.array([0.004, 0.006, 0.006]) * (1 - mist) + FOG * mist
        x = -26.0
        while x < 26:
            x += r.uniform(0.5, 1.1)
            tall, half = r.uniform(2.0, 5.0), r.uniform(0.6, 1.0)
            for k in range(3):
                low = base + tall * 0.22 * k
                m.poly([(x - half * (1 - 0.22 * k), y, low - 0.6), (x + half * (1 - 0.22 * k), y, low - 0.6), (x + r.uniform(-0.1, 0.1), y, low + tall * 0.5)], tint, kind="glow")
            m.poly([(x - 1.0, y, -3), (x + 1.0, y, -3), (x + 0.7, y, base), (x - 0.7, y, base)], tint, kind="glow")
    return m


def crag():
    """A spire of rock rising out of the fog where the howler stands against the moon."""
    m = Mesh("menu crag", grain=0.1)
    x, y, top = PERCH
    edge = [(x - 1.3, top - 0.1), (x + 0.8, top), (x + 1.3, top - 0.6), (x + 1.8, top - 2.4), (x + 2.6, top - 4.8), (x + 3.4, -9)]
    edge += [(x - 3.6, -9), (x - 2.6, top - 5.0), (x - 2.1, top - 3.0), (x - 1.6, top - 1.3)]
    m.poly([(ex, y - 0.1, ez) for ex, ez in edge], "soot", 0.3, kind="glow")
    for i in range(9):
        low = x - 1.9 + i * 0.42
        high = top - 0.6 - 0.35 * abs(i - 3) + m.rng.uniform(-0.2, 0.2)
        m.poly([(low - 0.45, y - 0.12, high - 1.6), (low + 0.45, y - 0.12, high - 1.6), (low + m.rng.uniform(-0.2, 0.2), y - 0.12, high)], "soot", 0.28, kind="glow")
    return misted(m, 0.25)


def howl_pose(frame):
    """Breathes in, throws the head back and howls, sinks back."""
    return beast.howl(frame / HOWL_FRAMES)


def howler(stage, frame=HOWL_FRAMES // 3):
    rig = Rig(stage, "howler", beast.BONES)
    body = beast.mesh()
    skinned = rig.skin(body)
    rig.pose(howl_pose(frame))
    verts = rig.deformed(skinned) * HOWLER_SIZE @ rot_z(math.pi * 0.9).T
    verts[:, 2] -= verts[:, 2].min()
    body.verts = list(verts + np.array(PERCH))
    bpy.data.objects.remove(skinned)
    return body


def hide(objects, hidden):
    for obj in objects:
        obj.hide_render = hidden
        # A beast's fur hangs off it as children.
        for hair in obj.children:
            hair.hide_render = hidden


def howl_loop(stage, props):
    """Each pose of the howler alone, with everything in front of it cutting it, on one strip."""
    kept = {}
    # Up close: the howler is subdivided smooth and its eyes bloom.
    stage.close_up(True)
    for owner, objects in props.items():
        if owner == "howler":
            continue
        for obj in objects:
            kept[obj] = list(obj.data.materials)
            for slot in range(len(obj.data.materials)):
                obj.data.materials[slot] = stage.materials["holdout"]
    shots = []
    hide(props["mist"], True)
    clear = stage.scene.render.film_transparent
    stage.scene.render.film_transparent = True
    for frame in range(HOWL_FRAMES):
        hide(props["howler"], True)
        mesh = howler(stage, frame)
        props["howler"] = [stage.add(mesh.array(), mesh)]
        silhouette(stage, props["howler"][0])
        shot = shoot(stage, HOME, (WIDTH, HEIGHT))
        # Graded like the picture under it, and cut where anything stands in front.
        shots.append(np.concatenate([grade(shot), shot[..., 3:4]], axis=2))
    stage.scene.render.film_transparent = clear
    hide(props["mist"], False)
    stage.close_up(False)
    for obj, materials in kept.items():
        for slot, material in enumerate(materials):
            obj.data.materials[slot] = material
    return strip(shots)


def silhouette(stage, obj):
    """Against the moon the howler is only a shape: everything but the burning eyes goes to near-black."""
    dark = stage.materials.get("silhouette")
    if dark is None:
        # Emission, not a lit surface: no lamp can lift the shape out of the dark.
        dark = bpy.data.materials.new("silhouette")
        dark.use_nodes = True
        nodes, links = dark.node_tree.nodes, dark.node_tree.links
        nodes.clear()
        emit = nodes.new("ShaderNodeEmission")
        emit.inputs["Color"].default_value = (0.006, 0.006, 0.008, 1.0)
        out = nodes.new("ShaderNodeOutputMaterial")
        links.new(emit.outputs["Emission"], out.inputs["Surface"])
        stage.materials["silhouette"] = dark
    glow = stage.materials["glow"]
    for part in [obj, *obj.children_recursive]:
        for slot, material in enumerate(part.data.materials):
            if material is not glow:
                part.data.materials[slot] = dark


def strip(shots):
    solid = np.zeros(shots[0].shape[:2], bool)
    for shot in shots:
        solid |= shot[..., 3] > 0.01
    ys, xs = np.nonzero(solid)
    pad = 6
    x0, y0 = max(int(xs.min()) - pad, 0), max(int(ys.min()) - pad, 0)
    x1, y1 = min(int(xs.max()) + pad, WIDTH), min(int(ys.max()) + pad, HEIGHT)
    png.write(OUTPUT / "menu/howler.png", np.concatenate([shot[y0:y1, x0:x1] for shot in shots], axis=1))
    box = [x0 / WIDTH, y0 / HEIGHT, (x1 - x0) / WIDTH, (y1 - y0) / HEIGHT]
    return {"box": [round(v, 5) for v in box], "frames": HOWL_FRAMES, "fps": HOWL_FPS}


def ground():
    """The yard inside the wall. Beyond it the valley takes over: see valley()."""
    m = Mesh("menu ground", grain=0.12)
    r = m.rng
    height = {}
    for i in range(37):
        for j in range(15):
            x, y = -18 + i, -2 + j
            path = abs(x - 0.25 * math.sin(y * 0.6)) < 1.7
            height[i, j] = (x, y, (-0.06 if path else 0.04) + r.uniform(-0.05, 0.05))
    for i in range(36):
        for j in range(14):
            x, y, _ = height[i, j]
            path = abs(x + 0.5 - 0.25 * math.sin(y * 0.6)) < 1.8
            m.poly([height[i, j], height[i + 1, j], height[i + 1, j + 1], height[i, j + 1]], "mud" if path else "forest", r.uniform(0.6, 0.9))
    for _ in range(420):
        x, y = r.uniform(-9, 9), r.uniform(-1, 9.5)
        if abs(x) < 1.5:
            continue
        for _ in range(4):
            at = np.array([x + r.uniform(-0.15, 0.15), y + r.uniform(-0.15, 0.15), 0])
            tip = at + (r.uniform(-0.12, 0.12), 0, r.uniform(0.15, 0.42))
            m.poly([at - (0.03, 0, 0), at + (0.03, 0, 0), tip], "grass_dry", r.uniform(0.35, 0.7))
    return m


def gate():
    m = Mesh("menu gate")
    posts = Mesh("menu gate posts")
    nature.gate_posts(posts)
    posts.ground_shade(0.5, 0.75)
    m.merge(posts, scale=GATE_SCALE)
    m.beam((-2.5, 0, 3.15), (2.5, 0, 3.3), 0.3, "oak_dark", 0.7)
    for x in (-2.2, 2.2):
        m.tube([(x, 0, 3.1), (x * 1.08, 0.05, 3.6), (x * 0.98, 0.1, 4.05)], [0.15, 0.08, 0.006], "soot", sides=6)
    for x, y, z in TORCHES:
        m.beam((x, y - 0.3, z - 0.7), (x, y, z), 0.11, "oak_dark")
        m.tube([(x, y, z - 0.05), (x, y, z + 0.15)], [0.12, 0.2], "iron", sides=8)
        parts.flames(m, x, y, z + 0.08, 0.34, phase=abs(x) * 0.3 + x * 0.1)
    return m


def doors(angle):
    """The two leaves, swung out into the valley by `angle`, each scored by claws."""
    out = Piece("menu gate leaves")
    whole = Piece("menu gate whole")
    for side in (-1, 1):
        leaf = Piece(f"menu leaf {side}")
        nature.gate_leaf(leaf, (0, 0, 0), (-side, 0, 0))
        claw_marks(leaf, 0.55 if side < 0 else -1.1, 0.2, 1.5 if side < 0 else 1.1)
        leaf.ground_shade(0.5, 0.75)
        whole.merge(leaf, move=(side * GATE_HINGE, 0, 0), turn=rot_z(side * angle))
    out.merge(whole, scale=GATE_SCALE)
    return out


def lift(u, v, size, corners):
    """How far the sheet stands off the boards, in metres: slack in the middle, curled corners."""
    bulge = 0.006 * (math.sin(math.pi * u) * math.sin(math.pi * v)) ** 0.6 + 0.0012 * math.sin(9 * u + 2) * math.sin(7 * v + 1)
    curl = sum(0.03 * float(smooth(0.17, 0.0, math.hypot((u - cu) * size[0], (v - cv) * size[1]))) ** 1.4 for cu, cv in corners)
    return bulge + curl


def claw_marks(m, x, y, z):
    for i in range(3):
        top = np.array([x + i * 0.16, y, z + 0.35 - i * 0.04])
        bend = [top, top + (-0.09, 0, -0.27), top + (-0.12, 0, -0.45), top + (-0.24, 0, -0.62), top + (-0.31, 0, -0.85)]
        m.tube(bend, [0.004, 0.03, 0.022, 0.028, 0.003], "soot", sides=4)
        m.tube([p + (0.028, -0.01, 0) for p in bend], [0.003, 0.016, 0.02, 0.012, 0.002], "oak_pale", sides=4, shade=0.6)
        m.tube([bend[2] + (0, 0.02, 0), bend[4] + (0.02, 0.02, -0.1)], [0.014, 0.002], "blood", sides=4, shade=0.6)


def wall():
    m = Mesh("menu wall", grain=0.08)
    r = m.rng
    for side in (-1, 1):
        x = 2.55
        while x < 13:
            x += 0.27
            tall = r.uniform(2.0, 2.8)
            lean = r.uniform(-0.1, 0.1)
            y = 0.12 * math.sin(x) - (x - 2.5) * 0.06
            pts = [(side * x, y, 0), (side * x + lean, y, tall - 0.35), (side * x + lean * 1.3, y, tall)]
            m.tube(pts, [0.15, 0.13, 0.01], "weathered", sides=6, shade=r.uniform(0.45, 0.75))
            if r.random() < 0.07:
                village.skull(m, side * x + lean, y + 0.1, tall + 0.05)
        m.beam((side * 2.5, 0.2, 0.9), (side * 13, -0.3, 1.1), 0.12, "oak_dark", 0.6)
    return m


def trees():
    m = Mesh("menu trees")
    dead = nature.dead_tree(1, 1)
    m.merge(dead, move=(-6.0, 2.4, 0), scale=1.9, turn=rot_z(0.6))
    m.merge(dead, move=(6.4, 3.0, 0), scale=2.1, turn=rot_z(2.9))
    m.merge(dead, move=(8.5, -3.5, 0), scale=2.4, turn=rot_z(1.7))
    m.merge(nature.pine_a(1, 1), move=(-8.4, -2.0, 0), scale=1.5)
    m.merge(nature.pine_b(1, 1), move=(-7.0, -3.5, 0), scale=1.7)
    return m


def graves():
    m = Mesh("menu graves")
    r = m.rng
    for x, y in ((-6.0, 3.2), (-3.3, 1.1), (3.5, 1.2), (5.7, 3.0), (6.5, 1.4)):
        tilt = r.uniform(-0.25, 0.25)
        parts.rock(m, (x, y + 0.35, 0.02), (0.4, 0.55, 0.13), "mud", shade=0.8)
        if r.random() < 0.5:
            m.box((x, y, 0.38), (0.5, 0.14, 0.76), "stone_cool", rot_y(tilt), bevel=0.06, shade=0.6)
        else:
            m.beam((x, y, 0), (x + tilt, y, 1.1), 0.13, "weathered", 0.6)
            m.beam((x - 0.3 + tilt, y + 0.07, 0.7), (x + 0.3 + tilt, y + 0.07, 0.8), 0.1, "weathered", 0.6)
    village.skull(m, -1.0, 5.9, 0.1)
    return m


# --- beyond the gate: the valley, the castle far off, fog, the road's torches and the notice board


def fall(x, y):
    """The valley floor's height: level out to the fork, then falling away from the wall into the fog."""
    drop = -min(max(FALL - y, 0.0) * 0.36, 7.0)
    return drop + 0.14 * math.sin(x * 0.7 + y * 0.3) + 0.003 * x * x


def on_road(x, y):
    """One road out of the gate, splitting round the notice board and winding down on either side."""
    if y > -2.6:
        return abs(x) < 1.5
    spread = (-2.6 - y) * 0.78
    return min(abs(x - spread), abs(x + spread)) < 1.15


def valley():
    """The ground outside the wall: the road, the fork, and the slope down into the fog."""
    m = Mesh("menu valley", grain=0.12)
    r = m.rng
    xs, ys = np.linspace(-34, 34, 55), np.linspace(-56, -2, 44)
    corner = {(i, j): (x, y, fall(x, y) + r.uniform(-0.05, 0.05)) for i, x in enumerate(xs) for j, y in enumerate(ys)}
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            road = on_road((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2)
            m.poly([corner[i, j], corner[i + 1, j], corner[i + 1, j + 1], corner[i, j + 1]], "mud" if road else "forest", r.uniform(0.5, 0.8))
    tufts(m)
    return m


def tufts(m):
    """Dry grass near the fork, off the road and clear of the board's feet."""
    r = m.rng
    for _ in range(260):
        x, y = r.uniform(-9, 9), r.uniform(-12, -2.2)
        if on_road(x, y) or abs(x) < 1.4 and abs(y - FORK[1]) < 0.9:
            continue
        at = np.array([x, y, fall(x, y)])
        for _ in range(3):
            root = at + (r.uniform(-0.15, 0.15), r.uniform(-0.15, 0.15), 0)
            m.poly([root - (0.03, 0, 0), root + (0.03, 0, 0), root + (r.uniform(-0.1, 0.1), 0, r.uniform(0.15, 0.4))], "grass_dry", r.uniform(0.35, 0.6))


def woods():
    """Dead trees and pines down the slopes, fading into the mist with distance; the road and the board kept clear."""
    m = Mesh("menu valley woods")
    r = m.rng
    dead, pines = nature.dead_tree(1, 1), (nature.pine_a(1, 1), nature.pine_b(1, 1))
    for _ in range(70):
        x, y = r.uniform(-26, 26), r.uniform(-34, -4)
        if on_road(x, y) or abs(x) < 5 + (-4 - y) * 0.2:
            continue
        tree = Mesh("menu one tree")
        tree.merge(dead if r.random() < 0.35 else pines[r.randrange(2)], scale=r.uniform(1.4, 2.4), turn=rot_z(r.uniform(0, math.tau)))
        m.merge(misted(tree, min(0.15 + (-y) * 0.022, 0.85)), move=(x, y, fall(x, y)))
    return m


def homestead(m, at, turn, shade):
    """A farm down the slope: walls, a steep roof, a chimney and two windows still lit."""
    x, y, z = at
    house = Mesh("menu farm")
    house.box((0, 0, 0.8), (2.6, 1.9, 1.6), "weathered", bevel=0.04, shade=0.5)
    for s in (-1, 1):
        house.poly([(-1.45, s * 1.15, 1.5), (1.45, s * 1.15, 1.5), (1.45, 0, 2.9), (-1.45, 0, 2.9)][:: -s], "thatch", 0.45)
    for s in (-1, 1):
        house.poly([(s * 1.3, -0.95, 1.6), (s * 1.3, 0.95, 1.6), (s * 1.3, 0, 2.8)][:: s], "weathered", 0.45)
    house.box((0.7, -0.3, 2.6), (0.3, 0.3, 1.0), "stone", bevel=0.03, shade=0.4)
    misted(house, shade)
    for wx in (-0.65, 0.55):
        house.poly([(wx - 0.17, 0.96, 0.7), (wx + 0.17, 0.96, 0.7), (wx + 0.17, 0.96, 1.1), (wx - 0.17, 0.96, 1.1)], "flame", 0.55, kind="glow")
    m.merge(house, move=(x, y, z), turn=rot_z(turn))


FARMS = ((-6.8, -14.0, 0.35), (8.2, -17.5, -0.4), (-12.0, -22.0, 0.6), (4.2, -27.0, 0.12), (13.5, -28.0, -0.3), (-4.5, -33.0, 0.2))


def homesteads():
    m = Mesh("menu farms", grain=0.04)
    for x, y, turn in FARMS:
        homestead(m, (x, y, fall(x, y)), turn, min(0.25 + (-y) * 0.015, 0.75))
    return m


def castle():
    """Far off on its crag, clear of the fog: a keep, towers with steep roofs, a spire and a few lit windows.
    Only a shape against the night; the windows are the only warm thing in it."""
    m = Mesh("menu castle", grain=0)
    x, y, z = CASTLE
    edge = [(-9.0, -6.0), (-6.5, z - 1.2), (-4.4, z - 0.2), (-2.0, z), (2.4, z), (4.2, z - 0.5), (6.2, z - 2.2), (9.5, -6.0)]
    m.poly([(x + ex, y, ez) for ex, ez in edge], "soot", 0.4, kind="glow")
    m.box((x, y, z + 3.0), (3.0, 2.6, 6.0), "soot", bevel=0.05)
    m.tube([(x, y, z + 6.0), (x, y, z + 9.6)], [1.3, 0.02], "soot", sides=8)
    for dx, tall, r in ((-3.4, 5.0, 0.85), (3.1, 6.6, 0.95), (-1.6, 7.6, 0.6), (1.9, 3.8, 1.05)):
        m.tube([(x + dx, y + 0.4, z - 0.5), (x + dx, y + 0.4, z + tall)], r, "soot", sides=9)
        m.tube([(x + dx, y + 0.4, z + tall), (x + dx, y + 0.4, z + tall + r * 2.6)], [r * 1.25, 0.02], "soot", sides=9)
    for a, b in ((-3.4, -1.6), (1.9, 3.1)):
        m.box((x + (a + b) / 2, y + 0.6, z + 1.4), (b - a, 0.6, 2.8), "soot", bevel=0.04)
    misted(m, 0.3, flat=True)
    for wx, wz in ((-0.5, 4.4), (0.6, 3.1), (3.1, 5.3), (-1.6, 6.2), (-3.4, 3.4)):
        m.poly([(x + wx - 0.09, y + 1.4, z + wz), (x + wx + 0.09, y + 1.4, z + wz), (x + wx + 0.09, y + 1.4, z + wz + 0.3), (x + wx - 0.09, y + 1.4, z + wz + 0.3)], "flame", 0.7, kind="glow")
    return m


ROAD_TORCHES = ((-1.75, -2.9), (1.75, -2.9), (-3.9, -8.6), (4.1, -9.2), (-7.3, -14.6), (7.9, -15.6))


def road_torches():
    """Torches on posts along the road, so the way down is marked even in the fog."""
    m = Mesh("menu road torches")
    for x, y in ROAD_TORCHES:
        z = fall(x, y)
        m.beam((x, y, z), (x, y, z + 1.9), 0.11, "oak_dark", 0.6)
        m.tube([(x, y, z + 1.86), (x, y, z + 2.05)], [0.07, 0.12], "iron", sides=7)
        parts.flames(m, x, y, z + 1.98, 0.26, count=4, phase=x * 0.37)
    return m


NOTICE_MARKS = (
    [("hole", 0.05, 1.02, 0.008), ("tally", 0.55, 0.03, 0.05)],
    [("hole", 0.64, 1.07, 0.008), ("hole", 0.06, 0.06, 0.008)],
    [("hole", 0.62, 0.05, 0.008), ("scrap", 0.42, 0.9, 0.66, 1.06)],
)
# Which corners of each notice have come loose and curl off the board.
LOOSE = (((1, 0),), ((0, 0),), ((1, 1),))
# Each notice's heading is printed at its head: the band it takes (src/ui/menu.zig leaves the same share), and the
# letters' size.
NOTICE_TITLES, NOTICE_HEAD, NOTICE_LETTERS = ("Treino", "Tutorial", "Rede local"), 0.13, 0.068


def panel_point(u, v, lift_by=0.0):
    """A point on the board's front, (u, v) metres from its lower left."""
    x, y = FORK
    return np.array([x - PANEL[0] / 2 + u, y + 0.06 + lift_by, fall(x, y) + PANEL_LOW + v])


def notice_stand():
    """The board at the fork: two posts, a little roof of boards, a panel of planks and three notices pinned to it,
    one for each way to play. A lantern hangs from the left post."""
    m = Piece("menu notice board")
    x, y = FORK
    z0 = fall(x, y)
    wide, tall = PANEL
    top = z0 + PANEL_LOW + tall
    wood = board_wood()
    for sx in (-1, 1):
        m.beam((x + sx * STAND_POSTS / 2, y, z0 - 0.1), (x + sx * STAND_POSTS / 2, y, top + 0.55), 0.17, "weathered", 0.6)
    for i in range(6):
        at = x - wide / 2 + wide / 6 * (i + 0.5)
        timber(m, (at, y, z0 + PANEL_LOW + tall / 2), (wide / 6 - 0.015, 0.07, tall), wood, 2, None, 0.015, 0.5 + 0.08 * (i % 3), i * 0.31)
    for z in (z0 + PANEL_LOW - 0.04, top + 0.04):
        timber(m, (x, y + 0.05, z), (wide + 0.3, 0.06, 0.1), wood, 0, None, 0.02, 0.6, z)
    for s in (-1, 1):
        m.box((x, y + s * 0.3, top + 0.42), (STAND_POSTS + 0.6, 0.72, 0.05), "oak_dark", rot_x(-s * 0.55), bevel=0.01, shade=0.55)
    for i, (u0, v0, w, h) in enumerate(NOTICES):
        kind = paper_skin(f"paper:notice{i}", (w, h), NOTICE_MARKS[i])
        surface(m, lambda u, v, u0=u0, v0=v0, w=w, h=h, i=i: panel_point(u0 + u * w, v0 + v * h, 0.012 + lift(u, v, (w, h), LOOSE[i]) * 0.5), 36, 52, kind)
        for cu, cv in ((0, 1), (1, 1), (0, 0), (1, 0)):
            if (cu, cv) not in LOOSE[i]:
                m.ball(panel_point(u0 + 0.025 + cu * (w - 0.05), v0 + 0.025 + cv * (h - 0.05), 0.02), 0.02, "iron_bright", detail=0)
    printed(m)
    lantern_at = (x - STAND_POSTS / 2 - 0.28, y + 0.12, top + 0.05)
    m.beam((x - STAND_POSTS / 2, y + 0.05, top + 0.38), (lantern_at[0], y + 0.12, top + 0.38), 0.06, "iron")
    m.tube([(lantern_at[0], y + 0.12, top + 0.36), (lantern_at[0], y + 0.12, top + 0.22)], 0.01, "iron", sides=4)
    village.lantern(m, *lantern_at)
    return m


def printed(m):
    """Each notice's heading, printed in the title face in the middle of its head band."""
    for (u0, v0, w, h), text in zip(NOTICES, NOTICE_TITLES):
        verts, faces = lettering(text, NOTICE_LETTERS)
        middle = panel_point(u0 + w / 2, v0 + h - SHEET_EDGE - (h - 2 * SHEET_EDGE) * NOTICE_HEAD * 0.55, 0.02)
        m.add(verts + middle, faces, "soot", 0.5)


def board_points():
    """The rectangle round the three notices on the board, inside their aged rims, in the world."""
    left = NOTICES[0][0] + SHEET_EDGE
    right = NOTICES[-1][0] + NOTICES[-1][2] - SHEET_EDGE
    low = min(n[1] for n in NOTICES) + SHEET_EDGE
    high = max(n[1] + n[3] for n in NOTICES) - SHEET_EDGE
    return [panel_point(u, v, 0.012) for u in (left, right) for v in (low, high)]


def notice_spans():
    """Each notice inside board_points(), as left, top, right, bottom fractions with the top at 0."""
    left = NOTICES[0][0] + SHEET_EDGE
    wide = NOTICES[-1][0] + NOTICES[-1][2] - SHEET_EDGE - left
    low = min(n[1] for n in NOTICES) + SHEET_EDGE
    tall = max(n[1] + n[3] for n in NOTICES) - SHEET_EDGE - low
    spans = []
    for u0, v0, w, h in NOTICES:
        box = ((u0 + SHEET_EDGE - left) / wide, (low + tall - (v0 + h - SHEET_EDGE)) / tall, (u0 + w - SHEET_EDGE - left) / wide, (low + tall - (v0 + SHEET_EDGE)) / tall)
        spans.append([round(v, 4) for v in box])
    return spans


def mist(stage):
    """Fog lying in the valley: thick low down and gone at the top, so the castle stands clear of it and the
    torches glow through it."""
    lo, hi = (-50.0, -64.0, -9.0), (50.0, -3.4, 3.6)
    corners = [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    data = bpy.data.meshes.new("mist")
    data.from_pydata(pj.to_blender(corners).tolist(), [], faces)
    material, nodes, links = _new_material("mist")
    where = nodes.new("ShaderNodeTexCoord")
    axes = nodes.new("ShaderNodeSeparateXYZ")
    links.new(where.outputs["Generated"], axes.inputs[0])
    thin = nodes.new("ShaderNodeMapRange")
    thin.inputs["From Min"].default_value, thin.inputs["From Max"].default_value = 0.3, 1.0
    thin.inputs["To Min"].default_value, thin.inputs["To Max"].default_value = 0.09, 0.0
    links.new(axes.outputs["Z"], thin.inputs["Value"])
    fog = nodes.new("ShaderNodeVolumePrincipled")
    fog.inputs["Color"].default_value = (0.5, 0.58, 0.64, 1.0)
    fog.inputs["Anisotropy"].default_value = 0.35
    links.new(thin.outputs["Result"], fog.inputs["Density"])
    out = nodes.new("ShaderNodeOutputMaterial")
    links.new(fog.outputs["Volume"], out.inputs["Volume"])
    data.materials.append(material)
    obj = bpy.data.objects.new("mist", data)
    stage.scene.collection.objects.link(obj)
    stage.scene.eevee.volumetric_end = 90.0
    stage.scene.eevee.volumetric_tile_size = "8"
    return obj


def lectern():
    m = Mesh("menu lectern")
    x, y, _ = BOOK
    for i in range(3):
        m.box((x, y, 0.16 + i * 0.3), (0.72 - 0.08 * i, 0.6 - 0.06 * i, 0.31), "stone", rot_z(0.1 * i), bevel=0.07, shade=0.7)
    m.box((x, y, DESK), (0.95, 0.68, 0.08), "oak_dark", SLOPE, bevel=0.02)
    for dx, tall in ((-0.56, 0.3), (-0.66, 0.18)):
        m.tube([(x + dx, y, 0.95), (x + dx, y, 0.95 + tall)], 0.055, "bone", sides=8, shade=0.8)
        parts.flames(m, x + dx, y, 0.95 + tall, 0.12, count=3)
    m.box((x - 0.61, y, 0.9), (0.4, 0.3, 0.1), "stone", bevel=0.03, shade=0.7)
    return m


# Where the spine is, in the desk's slope: the left half of the book turns over it.
SPINE = 0.09 + LEAF[2] / 2


def book(opened):
    """The notebook on the desk, `opened` from 0 (shut, cover up) to 1 (lying open). The pages are blank: the
    notebook page writes on them. The cover is old leather with brass corners and a moon worked into it."""
    m = Mesh("menu book")
    turn = math.pi * (1 - opened)
    for side in (-1, 1):
        half = Mesh(f"menu book half {side}")
        half.box((side * 0.2, 0, 0.09), LEAF, "paper", rot_y(-side * LEAF_TILT), bevel=LEAF_BEVEL, shade=0.85)
        half.box((side * 0.205, 0, 0.09 - LEAF[2] / 2 - 0.012), (LEAF[0] + 0.03, LEAF[1] + 0.05, 0.022), "leather_dark", bevel=0.008)
        for sy in (-1, 1):
            half.box((side * 0.37, sy * 0.26, 0.09 - LEAF[2] / 2 - 0.026), (0.07, 0.06, 0.008), "brass", bevel=0.003, shade=0.5)
        if side < 0:
            half.ball((-0.2, 0, 0.09 - LEAF[2] / 2 - 0.027), (0.07, 0.07, 0.006), "brass", detail=1, shade=0.55)
            half.ball((-0.18, 0, 0.09 - LEAF[2] / 2 - 0.031), (0.06, 0.06, 0.006), "leather_dark", detail=1)
        about = rot_y(turn if side < 0 else 0.0)
        verts = (half.array() - (0, 0, SPINE)) @ about.T + (0, 0, SPINE)
        half.verts = list(verts @ SLOPE.T + np.array([BOOK[0], BOOK[1], DESK]))
        m.merge(half)
    m.tube([np.array([BOOK[0], BOOK[1], DESK]) + SLOPE @ np.array([0, s * 0.28, 0.03]) for s in (-1, 1)], 0.03, "leather_dark", sides=6)
    return m


def leaf_pose(side):
    """Where a page lies when the book is open, its centre and its turn. Side is -1 for the left page, 1 for the right."""
    centre = np.array([BOOK[0], BOOK[1], DESK]) + SLOPE @ np.array([side * 0.2, 0, 0.09])
    return centre, SLOPE @ rot_y(-side * LEAF_TILT)


def leaf_corners(side):
    """The four corners of a page's flat top face, in no particular order."""
    centre, turn = leaf_pose(side)
    half_x, half_y, half_z = LEAF[0] / 2 - LEAF_BEVEL, LEAF[1] / 2 - LEAF_BEVEL, LEAF[2] / 2
    return [centre + turn @ np.array([sx * half_x, sy * half_y, half_z]) for sx in (-1, 1) for sy in (-1, 1)]


def smithy():
    m = Mesh("menu anvil")
    iron = Mesh("menu anvil iron")
    village.anvil(iron, 0, 0)
    m.merge(iron, move=ANVIL, scale=1.45, turn=rot_z(-0.2))
    x, y, _ = ANVIL
    m.beam((x - 0.2, y + 0.05, 1.2), (x + 0.4, y + 0.25, 1.26), 0.07, "oak")
    m.box((x - 0.22, y + 0.04, 1.27), (0.2, 0.36, 0.18), "iron", rot_z(0.3), bevel=0.03)
    m.tube([(x + 0.85, y - 0.1, 0), (x + 0.85, y - 0.1, 0.5)], [0.22, 0.34], "iron", sides=9)
    for i in range(12):
        a = i * 2.4
        m.ball((x + 0.85 + math.cos(a) * 0.17, y - 0.1 + math.sin(a) * 0.17, 0.5), 0.085, "ember", detail=0, kind="glow")
    return m


LEDGER_MARKS = [("hole", 0.03, 0.62, 0.007), ("hole", 1.13, 0.05, 0.007), ("tally", 0.82, 0.58, 0.05)]
# Where the pages lie on the book, above the cover, along the page's normal.
PAGE_Z = 0.05


def ledger_centre():
    return np.array([LEDGER_AT[0] + 0.1, LEDGER_AT[1] + 0.02, LEDGER_TOP + 0.3])


def page_point(side, u, v):
    """A point on one page, (u, v) in 0..1 from its outer top edge. Pages bow down into the gutter."""
    width, height = LEDGER_SHEET
    run = width / 2 - GUTTER / 2
    toward = u if side < 0 else 1 - u
    x = side * (GUTTER / 2 + run * (1 - toward))
    bow = -0.03 * toward**3 + 0.005 * math.sin(math.pi * v) * (1 - toward)
    return ledger_centre() + LEDGER_TURN @ np.array([x, (0.5 - v) * height, PAGE_Z + bow])


def page_edges(m, side):
    """The leaves seen from the side: the thickness of the paper along the outer edge, top and bottom, each leaf a little different."""
    paths = ((lambda t: page_point(side, 0, t), 44), (lambda t: page_point(side, t, 1), 36), (lambda t: page_point(side, t, 0), 36))
    for path, n in paths:
        down = lambda t, w, path=path: path(t) - LEDGER_TURN @ np.array([0, 0, w * (PAGE_Z - 0.003)])
        surface(m, down, n, 8, "lit", colour=lambda j: palette.linear("paper", 0.62 + 0.14 * (j % 2)))


def bench():
    """The bench by the anvil the ledger rests on, with its stand and two candles."""
    m = Mesh("menu bench")
    x, y = LEDGER_AT
    m.box((x, y, LEDGER_TOP - 0.05), (1.5, 0.82, 0.1), "oak_dark", rot_z(-0.06), bevel=0.02)
    for dx in (-0.62, 0.62):
        for dy in (-0.3, 0.3):
            m.beam((x + dx, y + dy, 0), (x + dx, y + dy, LEDGER_TOP - 0.08), 0.12, "weathered", 0.7)
    m.beam((x - 0.62, y, 0.35), (x + 0.62, y, 0.35), 0.08, "weathered", 0.6)
    m.box(ledger_centre() - (0, 0.1, 0.22), (1.1, 0.3, 0.3), "oak_dark", bevel=0.02, shade=0.6)
    # Off the end of the bench, out of the page when the camera leans over it.
    for dx, tall in ((-0.7, 0.26), (-0.6, 0.16)):
        m.tube([(x + dx, y + 0.3, LEDGER_TOP), (x + dx, y + 0.3, LEDGER_TOP + tall)], 0.05, "bone", sides=8, shade=0.8)
        parts.flames(m, x + dx, y + 0.3, LEDGER_TOP + tall, 0.1, count=3)
    return m


def ledger(opened):
    """The ledger on its stand, `opened` from 0 (shut, its leather cover up) to 1 (lying open): two ruled pages and
    the gutter between them. The options are written in it: the sections on the left page, the controls on the right."""
    m = Piece("menu ledger")
    width, height = LEDGER_SHEET
    centre = ledger_centre()
    kind = paper_skin("paper:ledger", LEDGER_SHEET, LEDGER_MARKS, ruled=True, gutter=True)
    for side, span in ((-1, (0.0, 0.0, 0.5 - GUTTER / 2 / width, 1.0)), (1, (0.5 + GUTTER / 2 / width, 0.0, 1.0, 1.0))):
        half = Piece(f"menu ledger half {side}")
        half.box(centre + LEDGER_TURN @ np.array([side * (width / 4 + 0.04), 0, -0.035]), (width / 2 + 0.08, height + 0.15, 0.07), "leather_dark", LEDGER_TURN, bevel=0.025)
        for sy in (-1, 1):
            half.box(centre + LEDGER_TURN @ np.array([side * (width / 2 + 0.065), sy * (height / 2 + 0.06), 0.0]), (0.07, 0.07, 0.025), "brass", LEDGER_TURN, bevel=0.008, shade=0.45)
        surface(half, lambda u, v, side=side: page_point(side, u, v), 36, 44, kind, span)
        page_edges(half, side)
        if side < 0:
            folded(half, math.pi * (1 - opened))
        m.merge(half)
    ribbon = [centre + LEDGER_TURN @ np.array(p) for p in ((0.0, height / 2 - 0.05, PAGE_Z + 0.004), (0.004, height / 2 + 0.02, PAGE_Z - 0.01), (0.02, height / 2 + 0.1, PAGE_Z - 0.06), (0.0, height / 2 + 0.2, PAGE_Z - 0.14))]
    m.tube(ribbon, 0.011, "blood", sides=4, squash=0.3, shade=0.8)
    return m


def folded(half, turn):
    """The ledger's left half turned over the gutter by `turn`, onto the right one when it is pi."""
    centre, hinge = ledger_centre(), np.array([0, 0, PAGE_Z + 0.006])
    local = (half.array() - centre) @ LEDGER_TURN - hinge
    half.verts = list((local @ rot_y(turn).T + hinge) @ LEDGER_TURN.T + centre)


def folio_points():
    """Each page's four corners, flat, in the world: the quads the interface is laid on."""
    width, height = LEDGER_SHEET
    c = ledger_centre() + LEDGER_TURN @ np.array([0, 0, PAGE_Z])
    out = []
    for side in (-1, 1):
        far, near = side * (width / 2 - SHEET_EDGE), side * (GUTTER / 2 + 0.012)
        out.append([c + LEDGER_TURN @ np.array([sx, sy * (height / 2 - SHEET_EDGE), 0]) for sx in (far, near) for sy in (-1, 1)])
    return out


def plank_points():
    """The face of the plank inside its nails, in the world."""
    x, y, z = PLANK_AT
    return [np.array([x + sx * (PLANK_SIZE[0] / 2 - 0.07), y + PLANK_SIZE[1] / 2, z + sz * (PLANK_SIZE[2] / 2 - 0.06)]) for sx in (-1, 1) for sz in (-1, 1)]


def signpost():
    """A post with an arrow pointing out of the picture, a skull on top, and a plank hung under the arrow."""
    m = Piece("menu sign")
    x, y, _ = SIGN
    m.beam((x, y, 0), (x - 0.12, y, 2.75), 0.19, "weathered", 0.7)
    board = [(-0.5, 2.45), (0.6, 2.5), (0.9, 2.22), (0.58, 1.98), (-0.45, 2.02)]
    m.poly([(x - dx, y + 0.14, z) for dx, z in reversed(board)], "oak", 0.65)
    arrow = ((-0.3, 2.28), (0.38, 2.3), (0.38, 2.39), (0.66, 2.23), (0.38, 2.08), (0.38, 2.19), (-0.3, 2.17))
    m.poly([(x - dx, y + 0.17, z) for dx, z in reversed(arrow)], "blood", 0.8)
    village.skull(m, x - 0.1, y + 0.05, 2.85)
    plank(m)
    for dx in (-0.3, 0.4):
        m.tube([(x - dx, y + 0.17, 2.02), (x - dx - 0.05, y + 0.17, PLANK_AT[2] + PLANK_SIZE[2] / 2)], [0.03, 0.005], "linen", sides=4, shade=0.6)
    return m


SIGN_MARKS = [
    ("hole", 0.1, 0.4, 0.01), ("hole", 1.37, 0.12, 0.01), ("hole", 0.93, 0.44, 0.008),
    ("tally", 0.12, 0.17, 0.12), ("tally", 1.2, 0.17, 0.12),
]


def plank(m):
    """Hung under the arrow by the same cords, nailed at the corners: the question is branded into its face."""
    x, y, z = PLANK_AT
    width, depth, height = PLANK_SIZE
    kind = wood_skin("timber:sign", (width, height), SIGN_MARKS, knots=((0.36, 0.43, 0.028), (1.12, 0.06, 0.022)))
    n0 = len(m.verts)
    m.box((x, y, z), PLANK_SIZE, np.ones(3), bevel=0.02, shade=0.9, kind=kind)
    for i in range(n0, len(m.verts)):
        local = np.asarray(m.verts[i]) - (x, y, z)
        m.sheet[i] = (0.5 + local[0] / width, 0.5 + local[2] / height, 0.0)
    front = y + depth / 2
    for sx in (-1, 1):
        for sz in (-1, 1):
            at = (x + sx * (width / 2 - 0.05), z + sz * (height / 2 - 0.045))
            m.tube([(at[0], front - 0.01, at[1]), (at[0], front + 0.01, at[1])], [0.016, 0.016], "iron", sides=8)
            m.ball((at[0], front + 0.012, at[1]), (0.022, 0.011, 0.022), "iron_bright", detail=0)


# --- light and lens


def light(stage):
    for old in (stage.sun, stage.fill, stage.rim):
        old.hide_render = True
    stage.world.inputs[0].default_value = (0.16, 0.24, 0.30, 1)
    stage.world.inputs[1].default_value = 0.15
    stage.scene.eevee.taa_render_samples = 24
    # Many small fires, each casting its own shadows.
    stage.scene.eevee.shadow_pool_size = "2048"
    stage.add_sun(np.array([0.45, -0.75, 0.48]), 1.1, (0.75, 0.42, 0.36), True)
    stage.add_sun(np.array([-0.7, 0.3, 0.6]), 0.35, (0.35, 0.55, 0.75), False)
    for x, y, z in TORCHES:
        lamp(stage, (x * 0.95, y + 0.5, z + 0.35), 120, (1.0, 0.42, 0.14))
    lamp(stage, (BOOK[0] - 0.45, BOOK[1] + 0.35, 1.65), 34, (1.0, 0.6, 0.3))
    lamp(stage, (ANVIL[0] + 0.85, ANVIL[1] + 0.25, 1.05), 38, (1.0, 0.25, 0.07))
    lamp(stage, (SIGN[0] + 0.3, SIGN[1] + 1.4, 2.7), 22, (0.45, 0.7, 0.85))
    lamp(stage, (SIGN[0] - 0.2, SIGN[1] + 1.0, 1.7), 20, (1.0, 0.55, 0.28))
    lamp(stage, (LEDGER_AT[0] - 0.2, LEDGER_AT[1] + 0.9, LEDGER_TOP + 1.0), 32, (1.0, 0.55, 0.25))
    surface_lights(stage)
    beyond_lights(stage)
    # Close behind the howler, so the moonlit edge falls on it and on nothing else.
    lamp(stage, (PERCH[0] + 0.9, PERCH[1] - 2.2, PERCH[2] + 3.4), 1500, (0.78, 0.82, 0.95), size=0.8)
    lamp(stage, (PERCH[0] - 0.6, PERCH[1] + 3.2, PERCH[2] + 0.8), 600, (1.0, 0.5, 0.2), size=0.6)


def surface_lights(stage):
    """Each surface the interface writes on has a warm lamp near one side and a cold one on the other, so light falls
    across it; each burned name has a warm lamp before it, so it reads in the dark."""
    warm, cold = (1.0, 0.5, 0.2), (0.5, 0.7, 1.0)
    lamp(stage, (LEDGER_AT[0] - 0.75, LEDGER_AT[1] + 0.5, LEDGER_TOP + 0.55), 9, warm, 0.2)
    lamp(stage, (LEDGER_AT[0] + 0.95, LEDGER_AT[1] + 0.8, LEDGER_TOP + 0.9), 7, cold, 0.3)
    lamp(stage, (SIGN[0] - 0.9, SIGN[1] + 0.8, 1.5), 12, warm, 0.2)
    lamp(stage, (SIGN[0] + 1.3, SIGN[1] + 0.9, 1.9), 10, cold, 0.3)
    for _, face, height, _ in LABELS.values():
        lamp(stage, np.asarray(face) + (-0.3, 0.9, height * 1.6), 5 + 40 * height**2, warm, 0.3)


def beyond_lights(stage):
    """The valley's own fires: each road torch, the board's lantern, and the moon on the board's face."""
    for x, y in ROAD_TORCHES:
        lamp(stage, (x, y + 0.3, fall(x, y) + 2.2), 70, (1.0, 0.45, 0.16), 0.2)
    x, y = FORK
    top = fall(x, y) + PANEL_LOW + PANEL[1]
    lamp(stage, (x - STAND_POSTS / 2 - 0.2, y + 0.45, top), 26, (1.0, 0.55, 0.22), 0.15)
    lamp(stage, (x + 1.6, y + 2.2, top + 1.2), 30, (0.55, 0.72, 1.0), 0.6)
    lamp(stage, (x - 0.6, y + 1.6, top - 0.3), 12, (1.0, 0.6, 0.3), 0.4)


def lamp(stage, at, energy, colour, size=0.12):
    data = bpy.data.lights.new("menu lamp", "POINT")
    data.energy, data.color, data.shadow_soft_size = energy, colour, size
    made = bpy.data.objects.new("menu lamp", data)
    made.location = Vector(pj.to_blender(at))
    stage.scene.collection.objects.link(made)
    return made


def look(stage, view):
    data = stage.camera.data
    data.type, data.lens, data.sensor_width, data.shift_y = "PERSP", LENS, 36, SHIFT
    eye, aim = (Vector(pj.to_blender(p)) for p in view)
    stage.camera.matrix_world = (aim - eye).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    stage.camera.location = eye
    bpy.context.view_layer.update()


def shoot(stage, view, size, factor=1):
    look(stage, view)
    stage.scene.render.resolution_x = size[0] * factor
    stage.scene.render.resolution_y = size[1] * factor
    return pixel.box_down(stage.render(), factor) if factor > 1 else stage.render()


def on_screen(stage, at):
    spot = world_to_camera_view(stage.scene, stage.camera, Vector(pj.to_blender(at)))
    return [round(spot.x, 4), round(1 - spot.y, 4)]


def flames_on_screen(stage):
    look(stage, HOME)
    fires = [(x, y, z + 0.3) for x, y, z in TORCHES]
    fires += [(BOOK[0] - 0.56, BOOK[1], 1.35), (ANVIL[0] + 0.85, ANVIL[1] - 0.1, 0.55)]
    return [on_screen(stage, at) for at in fires]


def box_on_screen(stage, points):
    """left, right, top, bottom of some world points on screen, with the camera where it is."""
    spots = [on_screen(stage, p) for p in points]
    xs, ys = [v[0] for v in spots], [v[1] for v in spots]
    return min(xs), max(xs), min(ys), max(ys)


def facing_view(stage, points, normal, share, middle=SPREAD_MIDDLE, aim=None):
    """Square on the surface the points outline, far enough back that it takes `share` of the width."""
    points = [np.asarray(p, dtype=float) for p in points]
    aim = np.mean(points, axis=0) if aim is None else np.asarray(aim, dtype=float)
    normal = np.asarray(normal, dtype=float)
    for _ in range(3):
        near, far = 0.2, 6.0
        for _ in range(24):
            mid = (near + far) / 2
            look(stage, (aim + normal * mid, aim))
            left, right, _, _ = box_on_screen(stage, points)
            near, far = (mid, far) if right - left > share else (near, mid)
        look(stage, (aim + normal * far, aim))
        _, _, top, bottom = box_on_screen(stage, points)
        # The lens is shifted: slide the aim along the camera's up until the surface sits where it should.
        up = stage.camera.matrix_world.to_3x3() @ Vector((0, 1, 0))
        height = far * 36 * 9 / 16 / LENS
        aim = aim - np.array([up.x, -up.y, up.z]) * ((top + bottom) / 2 - middle) * height
    return aim + normal * far, aim


def reading_view(stage):
    """Above the open book on the page's normal."""
    aim = np.array([BOOK[0], BOOK[1], DESK]) + SLOPE @ np.array([0, 0, 0.09 + LEAF[2] / 2])
    normal = SLOPE @ np.array([0, 0, 1.0])
    return facing_view(stage, [p for side in (-1, 1) for p in leaf_corners(side)], normal, SPREAD, aim=aim)


def quad_on_screen(stage, view, points):
    """A surface's corners at the arrival view: top left, top right, bottom right, bottom left."""
    look(stage, view)
    spots = sorted((on_screen(stage, p) for p in points), key=lambda v: v[1])
    top, bottom = sorted(spots[:2]), sorted(spots[2:])
    return [top[0], top[1], bottom[1], bottom[0]]


def pages_on_screen(stage, view):
    """Each page's corners at the arrival view: top left, top right, bottom right, bottom left."""
    look(stage, view)
    out = {}
    for name, side in (("left", -1), ("right", 1)):
        spots = sorted((on_screen(stage, p) for p in leaf_corners(side)), key=lambda v: v[1])
        top, bottom = sorted(spots[:2]), sorted(spots[2:])
        out[name] = [top[0], top[1], bottom[1], bottom[0]]
    return out


def eyes_on_screen(stage):
    """In the dark between the trees. They are not the howler's."""
    look(stage, HOME)
    return [on_screen(stage, (7.3, -1.2, 1.5)), on_screen(stage, (7.6, -1.2, 1.5))]


# --- export


def masked(stage, props, owners):
    """Which pixels of the resting shot the owners' objects cover, everything else cutting them."""
    kept = {}
    for owner, objects in props.items():
        paint = stage.materials["mask" if owner in owners else "holdout"]
        for obj in objects:
            kept[obj] = list(obj.data.materials)
            for slot in range(len(obj.data.materials)):
                obj.data.materials[slot] = paint
    hide(props["mist"], True)
    alpha = shoot(stage, HOME, (WIDTH, HEIGHT))[..., :3].max(-1) > 0.5
    hide(props["mist"], False)
    for obj, materials in kept.items():
        for slot, material in enumerate(materials):
            obj.data.materials[slot] = material
    return alpha


def cut(alpha, name, file, paint, pad):
    """The masked pixels' box, padded, painted into `file`; the box comes back in picture units."""
    ys, xs = np.nonzero(alpha)
    if not len(xs):
        raise SystemExit(f"menu object {name} is not in shot")
    x0, y0 = max(int(xs.min()) - pad, 0), max(int(ys.min()) - pad, 0)
    x1, y1 = min(int(xs.max()) + pad, WIDTH), min(int(ys.max()) + pad, HEIGHT)
    png.write(OUTPUT / file, paint(alpha[y0:y1, x0:x1]))
    box = [x0 / WIDTH, y0 / HEIGHT, (x1 - x0) / WIDTH, (y1 - y0) / HEIGHT]
    return {"file": file, "box": [round(v, 4) for v in box]}


def button(stage, props, name):
    """The silhouette the camera really sees of the object, its plank and its name, as a glow to lay over it, and its box."""
    return cut(masked(stage, props, owned(name)), name, f"menu/hover_{name}.png", halo, 16)


def ember(stage, props, name):
    """The burned name alone, as embers: laid over it when the object is in hand, the letters smoulder."""
    return cut(masked(stage, props, {f"letters_{name}"}), name, f"menu/ember_{name}.png", smoulder, 10)


def halo(solid):
    out = np.zeros((*solid.shape, 4), np.float32)
    grown = solid
    for step in range(1, 13):
        wider = grown.copy()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            wider |= pixel.shifted(grown, dy, dx)
        fresh = wider & ~grown
        out[fresh, :3] = (0.8, 0.36, 0.15)
        out[fresh, 3] = 0.3 * (1 - step / 13) ** 1.5
        grown = wider
    out[solid, :3] = (0.8, 0.34, 0.12)
    out[solid, 3] = 0.13
    return out


def smoulder(solid):
    """Hot letters: a bright core in the strokes and a short warm bloom round them."""
    glow = blur(solid.astype(np.float32), 3.0, 3.0)
    glow = np.clip(glow / max(float(glow.max()), 1e-6), 0, 1)
    out = np.zeros((*solid.shape, 4), np.float32)
    out[..., :3] = (1.0, 0.42, 0.12)
    out[..., 3] = np.clip(0.55 * glow + 0.9 * solid, 0, 1)
    out[solid, :3] = (1.0, 0.66, 0.3)
    return out


def eased(k):
    return k * k * (3 - 2 * k)


def film_view(name, end, k):
    """The camera k of the way from the resting shot to the end of a visit."""
    e = eased(k)
    return [np.array(a) * (1 - e) + np.array(b) * e for a, b in zip(HOME, end)]


def swap(stage, props, name, mesh):
    """The moving part is always an object's second one: the gate's leaves, the notebook, the ledger."""
    """A moving part takes a new pose: the old one is hidden, the new one stands in its place."""
    hide([props[name][1]], True)
    props[name][1] = put(stage, mesh)


def pose_for(stage, props, name, k):
    """The gate swings open ahead of the camera walking through it; the notebook's cover opens as it leans over."""
    e = eased(k)
    if name == "play":
        swap(stage, props, name, doors(OPEN_ANGLE * float(smooth(0.04, 0.62, e))))
    elif name == "manual":
        swap(stage, props, name, book(float(smooth(0.08, 0.9, e))))
    elif name == "options":
        swap(stage, props, name, ledger(float(smooth(0.05, 0.85, e))))


def film(stage, props, name, end):
    count = FRAMES[name]
    for frame in range(1, count + 1):
        k = frame / count
        pose_for(stage, props, name, k)
        size = ARRIVAL if frame == count else (FILM_WIDTH, FILM_HEIGHT)
        # Decoding a PNG takes longer than showing it: the GPU reads these as they are.
        dds.write(OUTPUT / f"menu/{name}_{frame:02d}.dds", grade(shoot(stage, film_view(name, end, k), size))[..., :3])
    pose_for(stage, props, name, 0.0)


def grade(image):
    """Cold crushed shadows, washed highlights, grain only in the dark."""
    rgb = image[..., :3]
    height, width = rgb.shape[:2]
    level = rgb.mean(-1, keepdims=True)
    toned = rgb * 0.82 + level * 0.18 + (1 - level) ** 4 * np.array([-0.006, 0.004, 0.009], np.float32)
    ys, xs = np.mgrid[0:height, 0:width].astype(np.float32)
    away = ((xs / width - 0.5) / 0.62) ** 2 + ((ys / height - 0.48) / 0.62) ** 2
    toned = toned * (1 - 0.6 * np.clip(away - 0.25, 0, 1))[..., None]
    grain = (np.random.RandomState(7).rand(height, width, 1).astype(np.float32) - 0.5) * 0.022 * (1 - level) ** 2
    return np.clip(toned + grain, 0, 1).astype(np.float32)
