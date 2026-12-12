# Arte da Library (alpha15, U2): livros low-poly renderizados no Blender e convertidos em sprites de pixel art.
#
#   CF_GAME=<castle_fight> blender -b -P tools/blender/library_books.py -- [--only spines|covers|book|plank|shelf|
#           emblems|icons|all] [--out <jogo>/assets/ui/library] [--icons-out <jogo>/artifacts/race-icons/png]
#           [--preview <pasta>]   (no jogo: make library-art)
#
# Saidas (todas PNG indexado, sem anti-alias, paleta curta, contorno de 1 px):
#   <out>/spine_<livro>[_pt].px.png   6 lombadas de pe (capa com espessura, nervuras em relevo, capitel, titulo
#                                     vertical, emblema e chancela da editora ao pe); _pt so quando o titulo muda.
#   <out>/cover_<livro>[_pt].px.png   capa da frente de cada livro (estante: o livro de frente; 1,4x a lombada, com
#                                     material e motivo proprios); coverbig_* = a mesma capa no tamanho do palco.
#   <out>/coverbigbare_<livro>.px.png a capa do palco lisa (a que gira ao abrir o livro).
#   <out>/book_open_<livro>.px.png    livro aberto visto de cima, para 9-slice (bordas: 8 px a esq./dir./topo, 12 em
#                                     baixo): capa de couro nas cores da lombada, quina de ouro, folhas em degraus.
#   <out>/plank.px.png                tabua de madeira da estante (3-slice horizontal, bordas de 8 px).
#   <out>/fill_*.px.png               livros de enchimento da estante (em pe), sem titulo.
#   <out>/prop_stack.px.png           pilha deitada amarrada com couro (o unico apoio da estante desde o r4).
#   <out>/emblem_<livro>.px.png       placa do emblema de cada livro, no centro da capa (animacao de abrir).
#   <icons-out>/training-512.png e library-512.png (+ -64): icones do Training Grounds e da Library, no estilo dos
#                                     emblemas de raca (contorno grosso, 6-9 cores chapadas, fundo quase preto);
#                                     entram no atlas por `make icons` (tools/icon_art/specs.mjs: ui.training/ui.library).
#
# Tecnica: o Blender (Cycles, ortografica, sem filtro de pixel) so da forma e luz; a cor final vem de uma paleta fixa
# por livro (ramp escuro/medio/claro + acento), pixel a pixel pelo vizinho mais proximo; titulo e emblema sao pintados
# numa textura 1:1 com a lombada (fonte bitmap 5x7 daqui), entao saem nitidos. Determinista: mesmo comando, mesmos bytes.
import argparse
import math
import os
import struct
import sys
import zlib

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game_paths  # noqa: E402

PX = 0.1  # 1 pixel do sprite = 0,1 unidade do Blender


# ---------------------------------------------------------------- PNG indexado (sem dependencia)
def write_png(path, rgba):
    h, w, _ = rgba.shape
    packed = (rgba[..., 0].astype(np.uint32) << 24 | rgba[..., 1].astype(np.uint32) << 16 |
              rgba[..., 2].astype(np.uint32) << 8 | rgba[..., 3].astype(np.uint32))
    uniq, inv = np.unique(packed, return_inverse=True)
    if len(uniq) > 256:
        raise SystemExit(f"{path}: {len(uniq)} cores (>256)")
    plte = b"".join(struct.pack("BBB", (u >> 24) & 255, (u >> 16) & 255, (u >> 8) & 255) for u in uniq)
    trns = bytes(int(u & 255) for u in uniq)
    raw = b"".join(b"\x00" + inv.reshape(h, w)[y].astype(np.uint8).tobytes() for y in range(h))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    out = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 3, 0, 0, 0))
    out += chunk(b"PLTE", plte)
    if any(a != 255 for a in trns):
        out += chunk(b"tRNS", trns)
    out += chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(out)


def hexrgb(s):
    return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))


# ---------------------------------------------------------------- cena
def reset_scene(w, h, ortho, tilt_deg=None, shift=(0.0, 0.0), samples=96):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = False
    sc.cycles.filter_width = 0.01  # sem anti-alias: cada pixel e uma amostra
    sc.render.film_transparent = True
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    bg = sc.world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.5, 0.5, 0.5, 1)
    bg.inputs["Strength"].default_value = 0.35
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = ortho
    t = math.radians(tilt_deg or 0.0)  # None = de frente (lombadas); numero = de cima, inclinado por t
    fwd = np.array([0.0, 1.0, 0.0]) if tilt_deg is None else np.array([0.0, math.sin(t), -math.cos(t)])
    cam.rotation_euler = (math.pi / 2, 0, 0) if tilt_deg is None else (t, 0, 0)
    cam.location = tuple(-fwd * 40 + np.array([shift[0], shift[1], 0.0]))
    sc.collection.objects.link(cam)
    sc.camera = cam
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    sun.data.energy = 3.2
    sun.data.angle = 0.05
    import mathutils  # luz de cima, da esquerda e de frente: o sol viaja para a direita, para dentro e para baixo
    sun.rotation_euler = mathutils.Vector((0.45, 0.75, -0.55)).to_track_quat('-Z', 'Y').to_euler()
    sc.collection.objects.link(sun)
    return sc


def mat(name, rgb, rough=0.75):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n = m.node_tree.nodes["Principled BSDF"]
    n.inputs["Base Color"].default_value = (*[(c / 255.0) ** 2.2 for c in rgb], 1)
    n.inputs["Roughness"].default_value = rough
    n.inputs["Specular IOR Level"].default_value = 0.1  # sem brilho: a cor sai da paleta, nao do reflexo
    return m


def box(name, size, loc, material, bevel=0.0, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    sx, sy, sz = (s / 2 for s in size)
    vs = [(x, y, z) for x in (-sx, sx) for y in (-sy, sy) for z in (-sz, sz)]
    fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me.from_pydata(vs, [], fs)
    me.update()
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    ob.rotation_euler = rot
    ob.data.materials.append(material)
    bpy.context.scene.collection.objects.link(ob)
    if bevel:
        mod = ob.modifiers.new("b", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    return ob


def cyl(name, r, depth, loc, material, rot=(0, 0, 0), verts=24):
    me = bpy.data.meshes.new(name)
    vs, fs = [], []
    for z in (-depth / 2, depth / 2):
        vs += [(r * math.cos(2 * math.pi * i / verts), r * math.sin(2 * math.pi * i / verts), z) for i in range(verts)]
    fs += [tuple(range(verts))[::-1], tuple(range(verts, 2 * verts))]
    fs += [(i, (i + 1) % verts, verts + (i + 1) % verts, verts + i) for i in range(verts)]
    me.from_pydata(vs, [], fs)
    me.update()
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    ob.rotation_euler = rot
    ob.data.materials.append(material)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def render_rgba(path_tmp):
    sc = bpy.context.scene
    sc.render.filepath = path_tmp
    bpy.ops.render.render(write_still=True)
    img = bpy.data.images.load(path_tmp)
    img.colorspace_settings.name = "Non-Color"
    img.alpha_mode = "STRAIGHT"
    w, h = img.size
    buf = np.empty(w * h * 4, np.float32)
    img.pixels.foreach_get(buf)
    bpy.data.images.remove(img)
    arr = np.flipud(buf.reshape(h, w, 4))
    return (np.clip(arr, 0, 1) * 255 + 0.5).astype(np.uint8)


def snap(rgb, palette):
    pal = np.array(palette, np.float32)
    flat = rgb.reshape(-1, 3).astype(np.float32)
    d = ((flat[:, None, :] - pal[None, :, :]) ** 2).sum(-1)
    return pal[d.argmin(1)].reshape(rgb.shape).astype(np.uint8)


def finish(render, palette, ink, outline=True):
    """Alfa duro, cores coladas na paleta e contorno de 1 px por dentro da silhueta."""
    mask = render[..., 3] > 127
    rgb = snap(render[..., :3], palette)
    if outline:
        pad = np.pad(mask, 1, constant_values=False)
        inner = pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:]
        rgb[mask & ~inner] = ink
    out = np.zeros(render.shape, np.uint8)
    out[..., :3] = rgb
    out[..., 3] = np.where(mask, 255, 0)
    out[~mask, :3] = 0
    return out


# ---------------------------------------------------------------- fonte bitmap 5x7
GLYPHS = {
    "A": "01110 10001 10001 11111 10001 10001 10001", "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11110 10001 10001 10001 10001 10001 11110", "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000", "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001", "I": "01110 00100 00100 00100 00100 00100 01110",
    "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
    "R": "11110 10001 10001 11110 10100 10010 10001", "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100", "U": "10001 10001 10001 10001 10001 10001 01110",
}
ACCENT = {"^": ("00100", "01010"), "'": ("00010", "00100")}
ACCENTED = {"Ô": ("O", "^"), "Ê": ("E", "^"), "Ó": ("O", "'")}


def glyph(ch):
    base, acc = ACCENTED.get(ch, (ch, None))
    rows = [r for r in GLYPHS[base].split()]
    top = list(ACCENT[acc]) if acc else ["00000", "00000"]
    return np.array([[c == "1" for c in r] for r in top + rows], bool)  # 9 x 5


def text_gap(scale, upright):
    return 0 if upright else (1 if scale <= 2 else 2)


def text_len(s, scale, upright):
    cell = (9 if upright else 5) * scale
    return len(s) * cell + (len(s) - 1) * text_gap(scale, upright)


def text_bits(s, scale, gap, upright=False):
    """Bitmap do texto na horizontal (reta); upright=True empilha as letras na vertical."""
    gs = [np.kron(glyph(c), np.ones((scale, scale), bool)) for c in s]
    if upright:
        pad = np.zeros((gap, gs[0].shape[1]), bool)
        return np.vstack([p for g in gs for p in (g, pad)][:-1])
    pad = np.zeros((gs[0].shape[0], gap), bool)
    return np.hstack([p for g in gs for p in (g, pad)][:-1])


def stamp(img, bits, x, y, color):
    h, w = bits.shape
    sub = img[y:y + h, x:x + w]
    sub[bits[:sub.shape[0], :sub.shape[1]]] = color


# ---------------------------------------------------------------- desenho 2D (emblemas, na textura da lombada)
class Canvas:
    def __init__(self, w, h, fill):
        self.img = np.zeros((h, w, 3), np.uint8)
        self.img[:] = fill
        self.yy, self.xx = np.mgrid[0:h, 0:w]

    def paint(self, mask, color):
        self.img[mask] = color

    def rect(self, x, y, w, h, color):
        self.paint((self.xx >= x) & (self.xx < x + w) & (self.yy >= y) & (self.yy < y + h), color)

    def disk(self, cx, cy, r, color, hole=0):
        d = (self.xx - cx + 0.5) ** 2 + (self.yy - cy + 0.5) ** 2
        self.paint((d <= r * r) & (d >= hole * hole), color)

    def line(self, x0, y0, x1, y1, width, color):
        px, py = self.xx + 0.5 - x0, self.yy + 0.5 - y0
        dx, dy = x1 - x0, y1 - y0
        t = np.clip((px * dx + py * dy) / (dx * dx + dy * dy), 0, 1)
        self.paint(np.hypot(px - t * dx, py - t * dy) <= width / 2, color)

    def poly(self, pts, color):
        inside = np.zeros(self.xx.shape, bool)
        px, py = self.xx + 0.5, self.yy + 0.5
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            cross = ((y0 > py) != (y1 > py)) & (px < (x1 - x0) * (py - y0) / (y1 - y0 + 1e-9) + x0)
            inside ^= cross
        self.paint(inside, color)


def emblem_tower(c, cx, cy, s, fg, bg):
    c.rect(cx - s // 3, cy - s // 3, 2 * s // 3, s * 2 // 3 + s // 6, fg)
    for k in (-1, 0, 1):
        c.rect(cx + k * (s // 3) - s // 11 - 1, cy - s // 2, s // 6 + 2, s // 6 + 1, fg)
    c.rect(cx - s // 3 - 2, cy + s // 2 - 2, 2 * s // 3 + 4, 3, fg)
    c.rect(cx - 2, cy + 2, 4, s // 2 - 3, bg)
    c.rect(cx - s // 9 - 3, cy - s // 5, 2, 4, bg)
    c.rect(cx + s // 9 + 1, cy - s // 5, 2, 4, bg)


def emblem_shield(c, cx, cy, s, fg, bg):
    h = s // 2
    c.poly([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy), (cx, cy + h + 2), (cx - h, cy)], fg)
    c.rect(cx - 1, cy - h + 3, 3, s - 6, bg)
    c.rect(cx - h + 4, cy - 3, s - 8, 3, bg)


def emblem_arcane(c, cx, cy, s, fg, bg):
    c.disk(cx, cy, s // 2 + 1, fg, hole=s // 2 - 2)
    pts = [(cx + (s // 2 - 3) * math.sin(2 * math.pi * k * 2 / 5), cy - (s // 2 - 3) * math.cos(2 * math.pi * k * 2 / 5))
           for k in range(5)]
    for k in range(5):
        c.line(*pts[k], *pts[(k + 1) % 5], 1.6, fg)
    c.disk(cx, cy, 2, fg)


def emblem_swords(c, cx, cy, s, fg, bg):
    h = s // 2
    c.line(cx - h, cy + h, cx + h, cy - h, 3, fg)
    c.line(cx - h, cy - h, cx + h, cy + h, 3, fg)
    c.line(cx - h * 0.45, cy + h * 0.45 - 3, cx - h * 0.45 + 6, cy + h * 0.45 + 3, 2, bg)
    c.line(cx + h * 0.45 - 6, cy + h * 0.45 + 3, cx + h * 0.45, cy + h * 0.45 - 3, 2, bg)
    c.disk(cx, cy, 4, bg)
    c.disk(cx, cy, 2.5, fg)


def emblem_column(c, cx, cy, s, fg, bg):
    h = s // 2
    c.rect(cx - h, cy - h, s, 3, fg)
    c.rect(cx - h + 3, cy - h + 3, s - 6, 2, fg)
    for k in range(4):
        c.rect(cx - h + 4 + k * 5, cy - h + 5, 3, s - 10, fg)
    c.rect(cx - h + 3, cy + h - 5, s - 6, 2, fg)
    c.rect(cx - h, cy + h - 3, s, 3, fg)


def emblem_fleuron(c, cx, cy, s, fg, bg):
    d = s // 4 + 1
    for ox, oy in ((0, -d - 1), (0, d + 1), (-d - 1, 0), (d + 1, 0)):
        c.poly([(cx + ox, cy + oy - d), (cx + ox + d, cy + oy), (cx + ox, cy + oy + d), (cx + ox - d, cy + oy)], fg)
    c.disk(cx, cy, 2.5, fg)


# ---------------------------------------------------------------- lombadas
def ramp(base, k=(0.45, 0.75, 1.0, 1.25)):
    return [tuple(int(min(255, c * f)) for c in base) for f in k]


# chave, (en, pt), largura, altura da faixa de ornamento, base, acento, emblema, tipografia (escala, empilhada).
# A altura sai do tamanho do titulo (o maior dos dois idiomas) + o ornamento: cada livro com sua largura e altura
# (124 a 146 px de arte). Chronicles e lona cinza-ferro (o Ledger), Compendium a pasta parda: nao se confundem.
BOOKS = [
    ("chronicles", ("CHRONICLES", "CRÔNICAS"), 44, 20, "#5b6064", "#c29a3e", emblem_tower, (1, False)),
    ("compendium", ("COMPENDIUM", "COMPÊNDIO"), 50, 24, "#8a5c34", "#e3d4a6", emblem_shield, (1, False)),
    ("grimoire", ("GRIMOIRE", "GRIMÓRIO"), 38, 24, "#241e1e", "#d07a40", emblem_arcane, (1, False)),
    ("strategikon", ("STRATEGIKON", "STRATEGIKON"), 46, 22, "#5c6632", "#d8b458", emblem_swords, (1, False)),
    ("academia", ("ACADEMIA", "ACADEMIA"), 42, 28, "#c4b184", "#a8302a", emblem_column, (1, False)),
    ("colophon", ("COLOPHON", "CÓLOFON"), 36, 18, "#2c3036", "#d8ac3c", emblem_fleuron, (1, False)),
]
CREAM = (238, 226, 192)
INK = (22, 16, 14)


def orn_ribs(c, w, y0, y1, b, a):  # nervuras duplas
    for y in (y0 + 3, y1 - 6):
        c.rect(3, y, w - 6, 2, a[2])
        c.rect(3, y + 2, w - 6, 1, a[0])


def orn_label(c, w, y0, y1, b, a):  # etiqueta datilografada
    c.rect(6, y0 + 3, w - 12, y1 - y0 - 6, CREAM)
    for y in range(y0 + 7, y1 - 6, 4):
        c.rect(9, y, w - 18 - (y % 8), 1, (58, 40, 28))


def orn_ring(c, w, y0, y1, b, a):  # anel de cobre entre dois fios
    c.rect(5, y0 + 2, w - 10, 1, a[1])
    c.disk(w // 2, (y0 + y1) // 2, 7, a[2], hole=5)
    c.disk(w // 2, (y0 + y1) // 2, 2, a[2])
    c.rect(5, y1 - 3, w - 10, 1, a[1])


def orn_rivets(c, w, y0, y1, b, a):  # cinta com rebites
    c.rect(0, y0 + 6, w, y1 - y0 - 12, (58, 42, 28))
    for x in (7, w - 10):
        c.rect(x, (y0 + y1) // 2 - 1, 3, 3, a[2])


def orn_ribbon(c, w, y0, y1, b, a):  # fita vermelha e o furo da ficha
    c.rect(0, y0 + 4, w, 6, a[2])
    c.rect(0, y0 + 9, w, 1, a[0])
    c.disk(w // 2, y1 - 8, 3, b[0])


def orn_diamonds(c, w, y0, y1, b, a):  # losangos de ouro
    cx, cy = w // 2, (y0 + y1) // 2
    for dx in (-8, 0, 8):
        c.poly([(cx + dx, cy - 4), (cx + dx + 4, cy), (cx + dx, cy + 4), (cx + dx - 4, cy)], a[2] if dx == 0 else a[1])


SPINE_ORN = {"chronicles": orn_ribs, "compendium": orn_label, "grimoire": orn_ring, "strategikon": orn_rivets,
             "academia": orn_ribbon, "colophon": orn_diamonds}


def design(key, w, h, base, accent, emb, typo, title, zone=0, bare=False):
    """A lombada: capitel, emblema, placa do titulo (altura `zone`) e a faixa de ornamento propria do livro.
    bare: sem emblema nem titulo (quadros do giro)."""
    base_r, acc_r = ramp(hexrgb(base)), ramp(hexrgb(accent))
    c = Canvas(w, h, base_r[2])
    dark, light = base_r[0], acc_r[2]
    c.rect(0, 0, w, 4, base_r[1])
    c.rect(0, h - 4, w, 4, base_r[1])
    c.rect(3, 6, w - 6, 2, acc_r[2])
    c.rect(3, 9, w - 6, 1, acc_r[1])
    if not bare:
        emb(c, w // 2, 20, 14, light, base_r[0])
    c.rect(3, 30, w - 6, 2, acc_r[2])
    zone_y0, zone_y1 = 34, 34 + zone
    c.rect(w // 2 - 9, zone_y0, 18, zone_y1 - zone_y0, dark)  # placa do titulo: uma tira no meio da lombada
    if title:
        scale, upright = typo
        bits = text_bits(title, scale, text_gap(scale, upright), upright)
        if not upright:
            bits = np.rot90(bits, -1)  # le de cima para baixo (a 1a letra no alto)
        bh, bw = bits.shape
        x = (w - bw) // 2
        y = zone_y0 + (zone_y1 - zone_y0 - bh) // 2
        stamp(c.img, bits, x, y, CREAM if key == "academia" else acc_r[3])  # dourado gravado (creme na manilha)
    SPINE_ORN[key](c, w, zone_y1 + 1, h - 13, base_r, acc_r)
    c.rect(3, h - 11, w - 6, 2, acc_r[2])
    c.rect(3, h - 8, w - 6, 1, acc_r[1])
    return c.img, base_r, acc_r


def spine_texture(arr):
    h, w, _ = arr.shape
    rgba = np.ones((h, w, 4), np.float32)
    rgba[..., :3] = (arr / 255.0) ** 2.2
    img = bpy.data.images.new("tex", w, h, alpha=False, float_buffer=True)
    img.colorspace_settings.name = "Non-Color"  # antes dos pixels: trocar o espaco depois zera a imagem
    img.pixels.foreach_set(np.flipud(rgba).reshape(-1))
    img.update()
    return img


def build_spine(arr, base_r, acc_r, ribs=None):
    h, w, _ = arr.shape
    W, H = w * PX, h * PX
    n = 40
    vs, fs, uvs = [], [], []
    bulge = 2.2 * PX
    for i in range(n + 1):
        u = i / n
        x = (u - 0.5) * W
        y = -bulge * (1 - (2 * u - 1) ** 2) ** 0.6
        for z, v in ((-H / 2, 0.0), (H / 2, 1.0)):
            vs.append((x, y, z))
            uvs.append((u, v))
    for i in range(n):
        a = 2 * i
        fs.append((a, a + 2, a + 3, a + 1))
    me = bpy.data.meshes.new("spine")
    me.from_pydata(vs, [], fs)
    uv = me.uv_layers.new(name="uv")
    for poly in me.polygons:
        for li, vi in zip(poly.loop_indices, poly.vertices):
            uv.data[li].uv = uvs[vi]
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new("spine", me)
    bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new("spine")
    m.use_nodes = True
    nt = m.node_tree
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = spine_texture(arr)
    tex.interpolation = "Closest"
    nt.links.new(tex.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    nt.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.8
    ob.data.materials.append(m)
    gold = mat("gold", acc_r[2], 0.45)
    leather = mat("cap", base_r[0], 0.8)
    top, bot = H / 2, -H / 2
    # capitel e pe: caixas mais largas que a lombada (a capa sobra) com chanfro
    for zc in (top - 3 * PX, bot + 3 * PX):
        box("cap", (W + 2 * PX, 5 * PX, 6 * PX), (0, -1.5 * PX, zc), leather, bevel=0.5 * PX)
    # nervuras em relevo (bandas de ouro) sobre as listras pintadas
    for y_px, thick in ribs or ((6, 2.4), (30, 2.4), (h - 11, 2.4)):
        zc = top - (y_px + 1) * PX
        box("rib", (W - 6 * PX, 2.2 * PX, thick * PX), (0, -(bulge + 0.7 * PX), zc), gold, bevel=0.45 * PX)
    return W, H


def spine_zone(entry):
    _, names, _, _, _, _, _, typo = entry
    return max(text_len(t, typo[0], typo[1]) for t in names) + 10


def spine_height(entry):
    return 34 + spine_zone(entry) + entry[3] + 14


def render_spine(key, titles, outdir, preview):
    entry = next(b for b in BOOKS if b[0] == key)
    _, names, w, _, base, accent, emb, typo = entry
    h = spine_height(entry)
    for lang, title in zip(("", "_pt"), names):
        if lang and title == names[0]:
            continue
        reset_scene(w, h, h * PX)
        arr, base_r, acc_r = design(key, w, h, base, accent, emb, typo, title, zone=spine_zone(entry))
        build_spine(arr, base_r, acc_r, ribs=((6, 2.4), (30, 2.4), (h - 11, 2.4)))
        render = render_rgba(os.path.join(preview, "tmp.png"))
        pal = base_r + acc_r + [CREAM, tuple(int(c * 0.75) for c in CREAM), INK, (58, 40, 28), (58, 42, 28)]
        pal += [tuple(int(c * 0.8) for c in p) for p in base_r[:3]]
        out = finish(render, pal, INK)
        write_png(os.path.join(outdir, f"spine_{key}{lang}.px.png"), out)
        print("spine", key, lang or "en", out.shape[1], "x", out.shape[0])


# ---------------------------------------------------------------- capa da frente (estante: livro de frente; palco: livro fechado)
COVER_GROW = 1.4  # o livro de frente esta mais perto de quem olha: a capa tem 1,4x a altura da lombada (mais pixels de
#                   arte, a MESMA escala de pixel), e a largura e 0,72 da altura
COVER_BIG = (200, 255)  # capa do palco do livro aberto a 1280x720 logicos (render/LibraryFlip: CoverSize / 2)


def cover_size(entry):
    h = int(round(spine_height(entry) * COVER_GROW))
    return int(round(h * 0.72)), h


def speck(c, w, h, color, mod, seed):
    """Graos esparsos e deterministas (textura do material)."""
    yy, xx = c.yy // 2, c.xx // 2  # graos de 2x2 px de arte: nada mais fino que o resto da interface
    c.paint(((xx * 73856093 ^ yy * 19349663 ^ seed * 83492791) % mod == 0) & (c.xx > 8) & (c.xx < w - 4), color)


def weave(c, w, h, color, step):
    # trama de fios de 2 px de arte a cada 2*step (nada mais fino que o resto da interface)
    c.paint(((c.xx % (2 * step) < 2) | (c.yy % (2 * step) < 2)) & (c.xx > 8), color)


def frame_rule(c, x0, y0, x1, y1, t, color):
    c.rect(x0, y0, x1 - x0, t, color)
    c.rect(x0, y1 - t, x1 - x0, t, color)
    c.rect(x0, y0, t, y1 - y0, color)
    c.rect(x1 - t, y0, t, y1 - y0, color)


def paste_emblem(c, emb, cx, cy, mag, fg, bg, cut):
    """O emblema da lombada ampliado em pixels inteiros, com fundo `bg` e recortes `cut`."""
    e = Canvas(22, 22, bg)
    emb(e, 11, 11, 16, fg, cut)
    big = np.kron(e.img, np.ones((mag, mag, 1), np.uint8))
    s = big.shape[0]
    c.img[cy - s // 2:cy - s // 2 + s, cx - s // 2:cx - s // 2 + s] = big
    return s


def title_at(c, title, z, cx, y, color, shadow):
    if not title:
        return
    bits = text_bits(title, z, 1)
    stamp(c.img, bits, cx - bits.shape[1] // 2 + 1, y + 1, shadow)
    stamp(c.img, bits, cx - bits.shape[1] // 2, y, color)


def cover_chronicles(c, w, h, z, b, a, emb, title, bare):
    """O Ledger: lona cinza-ferro, cantos de couro, medalhao de latao, placa de latao com o titulo gravado."""
    if not bare:
        weave(c, w, h, b[1], 4)
    leather = (66, 44, 32)
    for k in range(9 * z):  # cantos de couro em degraus
        c.rect(w - 9 * z + k, 0, 9 * z - k, 1 if k else 0, leather)
        c.rect(w - (9 * z - k), k, 9 * z - k, 1, leather)
        c.rect(w - (9 * z - k), h - 1 - k, 9 * z - k, 1, leather)
    cx, cy = (w + 3 * z) // 2, int(h * 0.34)
    c.disk(cx, cy, 18 * z, a[1])
    c.disk(cx, cy, 17 * z, a[2])
    c.disk(cx, cy, 16 * z, b[0])
    if not bare:
        paste_emblem(c, emb, cx, cy, z, a[2], b[0], b[0])
    py, ph, pw = int(h * 0.72), 9 * z + 4 * z, w - 9 * z
    c.rect(cx - pw // 2, py, pw, ph, a[0])
    c.rect(cx - pw // 2 + 1, py + 1, pw - 2, ph - 2, a[2])
    title_at(c, title, z, cx, py + 2 * z, b[0], a[1])


def cover_compendium(c, w, h, z, b, a, emb, title, bare):
    """Dossie de intendencia: pasta parda, etiqueta creme datilografada, carimbo, ilhos e cordao."""
    if not bare:
        speck(c, w, h, b[1], 23, 7)
    cx = (w + 3 * z) // 2
    stamp_c = (150, 58, 40)
    cy = int(h * 0.36)
    c.disk(cx, cy, 14 * z, stamp_c, hole=14 * z - z)
    c.disk(cx, cy, 12 * z, stamp_c, hole=12 * z - 1)
    if not bare:
        paste_emblem(c, emb, cx, cy, z, stamp_c, b[2], b[2])
    py, ph = int(h * 0.68), 9 * z + 6 * z
    lx = 3 * z + 4  # a etiqueta vai da dobra ate antes do cordao
    lw = w - 9 * z - lx
    c.rect(lx, py, lw, ph, CREAM)
    c.rect(lx, py + ph - 1, lw, 1, tuple(int(v * 0.75) for v in CREAM))
    title_at(c, title, z, lx + lw // 2, py + 3 * z, (58, 40, 28), tuple(int(v * 0.75) for v in CREAM))
    for ey in (int(h * 0.12), int(h * 0.9)):  # ilhos e o cordao que fecha a pasta
        c.disk(w - 6 * z, ey, 2 * z, a[1])
        c.disk(w - 6 * z, ey, z, b[0])
    c.rect(w - 6 * z - 1, int(h * 0.12), 1 + z // 2, int(h * 0.78), (70, 48, 34))


def cover_grimoire(c, w, h, z, b, a, emb, title, bare):
    """Caderno de rito: couro preto com brilho de oleo, pentaculo grande, cabo de cobre com bracadeiras."""
    for j in range(3):  # brilho do oleo: riscos diagonais em degraus
        for s in range(14 * z):
            c.rect(10 * z + j * 16 * z + 2 * s, 4 * z + s + 6 * z * j, 2, 1, b[3])
    cx, cy = (w + 3 * z) // 2, int(h * 0.38)
    c.disk(cx, cy, 17 * z, a[1], hole=17 * z - z)
    if not bare:
        paste_emblem(c, emb, cx, cy, z + 1, a[2], b[2], b[2])
    sy = int(h * 0.7)
    title_at(c, title, z, cx, sy, a[3], b[0])
    ky = sy + 9 * z + 4 * z  # o cabo de cobre
    c.rect(3 * z + 1, ky, w - 3 * z - 1, 2 * z, a[0])
    c.rect(3 * z + 1, ky, w - 3 * z - 1, 1, a[2])
    for kx in (8 * z, w - 12 * z):
        c.rect(kx, ky - z, 4 * z, 4 * z, a[2])
        c.rect(kx, ky + 3 * z - 1, 4 * z, 1, a[0])


def cover_strategikon(c, w, h, z, b, a, emb, title, bare):
    """Manual de campo: lona oliva, rebites na borda, cinta de couro com fivela levando o titulo."""
    if not bare:
        weave(c, w, h, b[1], 5)
    for x in range(6 * z, w - 3 * z, 9 * z):  # rebites de latao
        for y in (3 * z, h - 5 * z):
            c.rect(x, y, 2 * z, 2 * z, a[2])
            c.rect(x, y + 2 * z - 1, 2 * z, 1, a[0])
    cx, cy = (w + 3 * z) // 2, int(h * 0.34)
    if not bare:
        paste_emblem(c, emb, cx, cy, z + 1, a[2], b[2], b[0])
    strap = (58, 42, 28)
    sy, sh = int(h * 0.66), 9 * z + 6 * z
    c.rect(3 * z + 1, sy, w - 3 * z - 1, sh, strap)
    c.rect(3 * z + 1, sy, w - 3 * z - 1, 1, (92, 68, 46))
    c.rect(3 * z + 1, sy + sh - 1, w - 3 * z - 1, 1, (36, 26, 18))
    title_at(c, title, z, (3 * z + w - 6 * z) // 2, sy + 3 * z, a[3], (36, 26, 18))
    c.rect(w - 5 * z, sy - z, 4 * z, sh + 2 * z, a[2])  # fivela
    c.rect(w - 4 * z, sy + z, 2 * z, sh - 2 * z, strap)


def cover_academia(c, w, h, z, b, a, emb, title, bare):
    """Pasta de arquivo: papel manilha manchado, fita vermelha em cruz com no, etiqueta com o titulo."""
    if not bare:
        speck(c, w, h, b[1], 17, 3)
    cx = (w + 3 * z) // 2
    rib, rib_d = a[2], a[0]
    c.rect(cx - 2 * z, 0, 4 * z, h, rib)  # a fita amarrada em cruz
    c.rect(cx + 2 * z - 1, 0, 1, h, rib_d)
    ry = int(h * 0.56)
    c.rect(3 * z + 1, ry, w - 3 * z - 1, 4 * z, rib)
    c.rect(3 * z + 1, ry + 4 * z - 1, w - 3 * z - 1, 1, rib_d)
    c.rect(cx - 4 * z, ry - 2 * z, 8 * z, 8 * z, rib_d)
    c.rect(cx - 3 * z, ry - z, 6 * z, 6 * z, rib)
    cy = int(h * 0.27)
    c.rect(cx - 13 * z, cy - 13 * z, 26 * z, 26 * z, b[1])
    c.rect(cx - 12 * z, cy - 12 * z, 24 * z, 24 * z, b[3])
    if not bare:
        paste_emblem(c, emb, cx, cy, z, a[1], b[3], b[3])
    py, ph = int(h * 0.76), 9 * z + 4 * z
    c.rect(5 * z + 2, py, w - 9 * z - 2, ph, b[3])
    frame_rule(c, 5 * z + 2, py, w - 4 * z, py + ph, 1, b[0])
    title_at(c, title, z, cx, py + 2 * z, (70, 48, 34), b[1])


def cover_colophon(c, w, h, z, b, a, emb, title, bare):
    """Colofao de grafica: ferro liso rebitado, placa de ouro no centro com o florao, titulo entre dois fios."""
    cx, cy = (w + 3 * z) // 2, int(h * 0.36)
    for x, y in ((6 * z, 3 * z), (w - 5 * z, 3 * z), (6 * z, h - 5 * z), (w - 5 * z, h - 5 * z)):
        c.rect(x, y, 2 * z, 2 * z, b[3])
        c.rect(x, y + 2 * z - 1, 2 * z, 1, b[0])
    pw = 17 * z
    c.rect(cx - pw - z, cy - pw - z, 2 * pw + 2 * z, 2 * pw + 2 * z, a[0])
    c.rect(cx - pw, cy - pw, 2 * pw, 2 * pw, a[2])
    c.rect(cx - pw, cy - pw, 2 * pw, 1, a[3])
    if not bare:
        paste_emblem(c, emb, cx, cy, z + 1, b[0], a[2], a[2])
    ty = int(h * 0.74)
    c.rect(cx - 30 * z // 2 * 2 // 2, ty - 3 * z, 30 * z, 1, a[1])
    title_at(c, title, z, cx, ty, a[3], b[0])
    c.rect(cx - 30 * z // 2 * 2 // 2, ty + 9 * z + 2 * z, 30 * z, 1, a[1])


COVER_ART = {"chronicles": cover_chronicles, "compendium": cover_compendium, "grimoire": cover_grimoire,
             "strategikon": cover_strategikon, "academia": cover_academia, "colophon": cover_colophon}


def design_cover(key, w, h, base, accent, emb, title, zoom, bare=False):
    """Capa da frente: material, motivo e titulo proprios de cada livro (docs/library-design.md), nas cores da
    lombada. zoom: 2 (estante e palco: a mesma escala de pixel). bare: sem emblema nem titulo (quadros do giro: letra nao se espreme)."""
    base_r, acc_r = ramp(hexrgb(base)), ramp(hexrgb(accent))
    c = Canvas(w, h, base_r[2])
    COVER_ART[key](c, w, h, zoom, base_r, acc_r, emb, "" if bare else title, bare)
    hinge = 3 * zoom
    c.rect(0, 0, hinge, h, base_r[1])  # a dobra junto da lombada
    c.rect(hinge, 0, 1, h, base_r[0])
    return c.img, base_r, acc_r


def flat_quad(name, arr, corners, tone=1.0):
    """Um plano com a textura pintada em emissao (a cor sai exata; `tone` escurece a face que gira para longe)."""
    me = bpy.data.meshes.new(name)
    me.from_pydata(list(corners), [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="uv")
    for li, uvp in zip(me.polygons[0].loop_indices, ((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[li].uv = uvp
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    tex = m.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = spine_texture((arr * tone).astype(np.uint8))
    tex.interpolation = "Closest"
    emit = m.node_tree.nodes.new("ShaderNodeEmission")
    m.node_tree.links.new(tex.outputs["Color"], emit.inputs["Color"])
    m.node_tree.links.new(emit.outputs["Emission"], m.node_tree.nodes["Material Output"].inputs["Surface"])
    ob.data.materials.append(m)
    return ob


def build_cover(arr, acc_r, zoom):
    """A tabua de frente: a face pintada num plano e, em relevo, as cantoneiras de metal da borda livre."""
    h, w, _ = arr.shape
    W, H = w * PX, h * PX
    flat_quad("cover", arr, ((-W / 2, 0, -H / 2), (W / 2, 0, -H / 2), (W / 2, 0, H / 2), (-W / 2, 0, H / 2)))
    metal = mat("metal", acc_r[2], 0.45)
    s = 5 * zoom * PX
    for sz in (1, -1):  # cantoneiras de metal em relevo nos dois cantos da borda livre (a luz e do Blender)
        box("corner", (s, 2 * PX, s), (W / 2 - s / 2 - PX, -PX, sz * (H / 2 - s / 2 - PX)), metal, bevel=0.8 * PX)


def cover_palette(base_r, acc_r):
    pal = base_r + acc_r + [CREAM, tuple(int(c * 0.75) for c in CREAM), INK, (66, 44, 32), (150, 58, 40),
                            (58, 40, 28), (70, 48, 34), (58, 42, 28), (92, 68, 46), (36, 26, 18)]
    return pal + [tuple(int(c * 0.8) for c in p) for p in base_r[:3]]


def page_edge(out, back):
    """A espessura do livro de frente, colada na borda livre: o miolo (6 px de papel em degraus claros e escuros,
    recuado em cima e embaixo) e a contracapa (2 px na cor `back`), com contorno."""
    h = out.shape[0]
    cols = [(214, 198, 164), (233, 220, 190), (233, 220, 190), (214, 198, 164), (233, 220, 190), (200, 182, 144),
            back, back, INK]
    edge = np.zeros((h, len(cols), 4), np.uint8)
    for x, color in enumerate(cols):
        inset = 0 if x >= 6 else 3  # o miolo e mais curto que as capas
        edge[inset:h - inset, x, :3] = color
        edge[inset:h - inset, x, 3] = 255
    edge[3, :6, :3] = INK
    edge[h - 4, :6, :3] = INK
    edge[0, 6:, :3] = INK
    edge[h - 1, 6:, :3] = INK
    return np.concatenate([out, edge], axis=1)


def render_cover_art(entry, outdir, preview):
    key, names, _, _, base, accent, emb, _ = entry
    for prefix, (w, h), zoom in (("cover", cover_size(entry), 2), ("coverbig", COVER_BIG, 2)):
        for lang, title in zip(("", "_pt"), names):
            if lang and title == names[0]:
                continue
            reset_scene(w, h, max(w, h) * PX)
            arr, base_r, acc_r = design_cover(key, w, h, base, accent, emb, title, zoom)
            build_cover(arr, acc_r, zoom)
            render = render_rgba(os.path.join(preview, "tmp.png"))
            out = finish(render, cover_palette(base_r, acc_r), INK)
            if prefix == "cover":
                out = page_edge(out, base_r[1])
            write_png(os.path.join(outdir, f"{prefix}_{key}{lang}.px.png"), out)
            print(prefix, key, lang or "en", out.shape[1], "x", out.shape[0])
    # a capa do palco lisa (sem titulo nem emblema): a que gira ao abrir o livro (letra nao se espreme)
    w, h = COVER_BIG
    reset_scene(w, h, max(w, h) * PX)
    arr, base_r, acc_r = design_cover(key, w, h, base, accent, emb, "", 3, bare=True)
    build_cover(arr, acc_r, 3)
    out = finish(render_rgba(os.path.join(preview, "tmp.png")), cover_palette(base_r, acc_r), INK)
    write_png(os.path.join(outdir, f"coverbigbare_{key}.px.png"), out)
    print("coverbigbare", key)


# ---------------------------------------------------------------- livro aberto (9-slice) e tabua
PAPER = (233, 220, 190)
LEATHER = ramp((88, 44, 32), (0.5, 0.75, 1.0, 1.3))
GOLD = ramp((214, 170, 60), (0.55, 0.8, 1.0, 1.2))
PAGE_TONES = [(190, 172, 134), (214, 198, 164), (200, 182, 144), (233, 220, 190)]  # de fora para dentro; a ultima e o papel


def render_book(outdir, preview):
    """Quadrante superior esquerdo renderizado de cima e espelhado: moldura simetrica para o 9-slice."""
    w, h = 48, 44  # 12 px de arte de borda (tabua larga: 8 de couro por fora do filete) nos lados e em cima
    reset_scene(w // 2, h // 2, (w // 2) * PX, tilt_deg=0, shift=(-w // 4 * PX, h // 4 * PX), samples=256)
    bpy.data.objects["sun"].rotation_euler = (0, 0, 0)  # luz a pino: aneis das folhas sem sombra lateral
    bpy.data.objects["sun"].data.energy = 2.9
    bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.0
    leather, gold = mat("leather", LEATHER[2], 0.85), mat("gold", GOLD[2], 0.45)
    full = (w * PX, h * PX)
    box("cover", (*full, 4 * PX), (0, 0, 2 * PX), leather, bevel=0.4 * PX)  # couro: 4 px de borda
    box("inlay", (full[0] - 15 * PX, full[1] - 15 * PX, 4.3 * PX), (0, 0, 2.15 * PX), gold)  # filete de ouro (1 px)
    box("inlay2", (full[0] - 17 * PX, full[1] - 17 * PX, 4.6 * PX), (0, 0, 2.3 * PX), leather)
    for k, tone in enumerate(PAGE_TONES):
        inset = (8.5 + 1.0 * k) * PX
        box(f"leaf{k}", (full[0] - 2 * inset, full[1] - 2 * inset, 1.0 * PX), (0, 0, (4.6 + 0.9 * k) * PX), mat(f"p{k}", tone, 0.95))
    box("corner", (8 * PX, 8 * PX, 5.2 * PX), (-full[0] / 2 + 4 * PX, full[1] / 2 - 4 * PX, 2.6 * PX), gold, bevel=0.7 * PX)
    quad = render_rgba(os.path.join(preview, "tmp.png"))
    pal = LEATHER + GOLD + PAGE_TONES + [INK, (170, 150, 112)]
    quad = finish(normalize(quad, PAPER, quad.shape[0] - 3, quad.shape[1] - 3), pal, INK, outline=False)
    top = np.concatenate([quad, quad[:, ::-1]], axis=1)
    body = np.concatenate([top, top[::-1]], axis=0)
    # espessura visivel embaixo: lateral das folhas, capa e filete de ouro (4 linhas)
    edge = np.zeros((4, w, 4), np.uint8)
    for row, color in enumerate([PAGE_TONES[1], LEATHER[0], LEATHER[1], GOLD[1]]):
        edge[row, :, :3], edge[row, :, 3] = color, 255
    out = np.concatenate([body[:h - 2], edge, body[h - 2:]], axis=0)
    out = finish(out, pal, INK)
    for entry in BOOKS:  # um quadro por livro, nas cores da lombada
        write_png(os.path.join(outdir, f"book_open_{entry[0]}.px.png"), tint_frame(out, entry))


# Corpo da lombada = a cor que mais aparece na arte (ramp(base)[1]); o acento vira filete e cantoneiras.
# Excecoes (mesma tabela espelhada em src/render/LibraryCover.cpp): chave -> (corpo, ferragem).
FRAME_OVERRIDE = {
    "compendium": (None, "#eadbac"),  # creme das faixas da lombada (os protetores tem contorno escuro no 9-slice)
    "chronicles": ("#5b6064", None),  # a lona cinza-ferro da lombada (mais clara que o ardosia do Colophon)
    "academia": ("#6e6450", None),  # o cinza da etiqueta da lombada: o corpo creme sumia contra o papel
    "colophon": ("#2e3440", None),
    "grimoire": ("#2d2525", None),  # o corpo da lombada (era mais escuro que ela)  # o ardosia azulado da lombada
    "strategikon": ("#5c6632", "#c8b45a"),  # painel claro da lombada (nao some na grama) e latao amarelo
}


def frame_colors(entry):
    body_o, fit_o = FRAME_OVERRIDE.get(entry[0], (None, None))
    body = hexrgb(body_o) if body_o else ramp(hexrgb(entry[4]))[1]
    return body, hexrgb(fit_o or entry[5])


def tint_frame(img, entry):
    body, fit = frame_colors(entry)
    swap = dict(zip(LEATHER + GOLD, ramp(body, (0.5, 0.75, 1.0, 1.3)) + ramp(fit, (0.55, 0.8, 1.0, 1.2))))
    out = img.copy()
    for src, dst in swap.items():
        out[(img[..., :3] == src).all(axis=-1)] = (*dst, 255)
    rim = tuple(int(c + (225 - c) * (0.5 if sum(body) < 250 else 0.35)) for c in body)  # 1 px claro por dentro de um contorno escuro: o material le no fundo escuro
    edge = (INK, rim)
    if entry[0] == "academia":  # repete a lombada: borda e faixa de baixo cremes (capitel e faixas), corpo cinza, ferragem vermelha
        cream = hexrgb(entry[4])
        edge = (INK, cream, cream, cream)
        out[out.shape[0] - 9:out.shape[0] - 6, 3:out.shape[1] - 3, :3] = cream
    for k, color in enumerate(edge):
        n = k + 1
        out[k, k:out.shape[1] - k, :3] = color
        out[out.shape[0] - n, k:out.shape[1] - k, :3] = color
        out[k:out.shape[0] - k, k, :3] = color
        out[k:out.shape[0] - k, out.shape[1] - n, :3] = color
    metal = ramp(fit, (0.55, 0.8, 1.0, 1.25))
    w = out.shape[1]
    for y0 in (1, out.shape[0] - 14):  # protetores de metal 8x8: luz em cima/esquerda, sombra embaixo/direita, 1 ponto de brilho
        for x0 in (1, w - 9):
            out[y0:y0 + 8, x0:x0 + 8, :3] = tuple(int(c * 0.35) for c in fit)  # contorno escuro de 1 px: le como metal
            out[y0 + 1:y0 + 7, x0 + 1:x0 + 7, :3] = metal[2]
            out[y0 + 1, x0 + 1:x0 + 7, :3] = metal[3]
            out[y0 + 1:y0 + 7, x0 + 1, :3] = metal[3]
            out[y0 + 6, x0 + 1:x0 + 7, :3] = metal[0]
            out[y0 + 1:y0 + 7, x0 + 6, :3] = metal[0]
            out[y0 + 2, x0 + 2, :3] = (255, 246, 214)
    return out


def normalize(render, target, cy=None, cx=None):
    """Ganho por canal para um ponto de papel liso cair na cor do papel da pagina."""
    cy = render.shape[0] // 2 if cy is None else cy
    cx = render.shape[1] // 2 if cx is None else cx
    centre = render[cy - 1:cy + 2, cx - 1:cx + 2, :3].reshape(-1, 3).mean(0)
    gain = np.array(target) / np.maximum(centre, 1)
    print('ganho', gain.round(2))
    out = render.copy()
    out[..., :3] = np.clip(render[..., :3] * gain, 0, 255).astype(np.uint8)
    return out


def render_plank(outdir, preview):
    w, h = 48, 16
    reset_scene(w, h, w * PX, tilt_deg=30)
    m = bpy.data.materials.new("wood")
    m.use_nodes = True
    nt = m.node_tree
    coord, wave, cr = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeTexWave"), nt.nodes.new("ShaderNodeValToRGB")
    wave.wave_type = "BANDS"
    wave.bands_direction = "Z"
    wave.inputs["Scale"].default_value = 4.0
    wave.inputs["Distortion"].default_value = 6.0
    wave.inputs["Detail"].default_value = 2.0
    cr.color_ramp.elements[0].color = (*[(c / 255.0) ** 2.2 for c in (96, 62, 36)], 1)
    cr.color_ramp.elements[1].color = (*[(c / 255.0) ** 2.2 for c in (150, 100, 58)], 1)
    cr.color_ramp.elements.new(0.5).color = (*[(c / 255.0) ** 2.2 for c in (122, 80, 46)], 1)
    nt.links.new(coord.outputs["Object"], wave.inputs["Vector"])
    nt.links.new(wave.outputs["Fac"], cr.inputs["Fac"])
    nt.links.new(cr.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    box("plank", (w * PX, 7 * PX, 9 * PX), (0, 0, 0), m, bevel=0.5 * PX)
    render = render_rgba(os.path.join(preview, "tmp.png"))
    wood = [(66, 42, 24), (96, 62, 36), (122, 80, 46), (150, 100, 58), (176, 126, 76)]
    out = finish(render, wood + [INK], INK)
    write_png(os.path.join(outdir, "plank.px.png"), out)
    print("plank", out.shape)


# ---------------------------------------------------------------- icones 512 (estilo emblemas de raca)
ICON_BG = (17, 17, 16)
ICON_INK = (19, 18, 17)
ICON_PAL = [(81, 51, 32), (116, 72, 36), (170, 100, 52), (200, 151, 61), (224, 176, 82), (196, 55, 31), (150, 40, 26),
            (227, 210, 170), (188, 155, 97), (160, 144, 110), (138, 141, 144), (95, 100, 108), (170, 52, 46), (52, 86, 160), (76, 128, 78),
            (36, 60, 120), (44, 90, 56)]


def icon_finish(render, name, outdir, grow=11):
    mask = render[..., 3] > 127
    rgb = snap(render[..., :3], ICON_PAL)
    h, w = mask.shape
    ring = np.zeros_like(mask)
    pad = np.pad(mask, grow)
    for dy in range(-grow, grow + 1):
        for dx in range(-grow, grow + 1):
            if dx * dx + dy * dy <= grow * grow:
                ring |= pad[grow + dy:grow + dy + h, grow + dx:grow + dx + w]
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = ICON_BG
    out[..., 3] = 255
    out[ring] = (*ICON_INK, 255)
    out[mask, :3] = rgb[mask]
    # filete creme no canto superior esquerdo de cada forma (como nos emblemas de raca)
    edge = mask & ~np.roll(np.roll(mask, 3, 0), 3, 1)
    out[edge, :3] = (227, 210, 170)
    os.makedirs(outdir, exist_ok=True)
    write_png(os.path.join(outdir, f"{name}-512.png"), out)
    small = out[::8, ::8].copy()  # 64 px por vizinho (so conferencia visual; o atlas redimensiona o 512)
    write_png(os.path.join(outdir, f"{name}-64.png"), small)
    print("icon", name)


def icon_scene(ortho):
    import mathutils
    sc = reset_scene(512, 512, ortho, samples=32)
    cam = sc.camera
    cam.rotation_euler = (math.radians(62), 0, math.radians(24))  # vista 3/4 de cima
    cam.location = cam.rotation_euler.to_quaternion() @ mathutils.Vector((0, 0, 40)) + mathutils.Vector((0, 0, 0.8))
    return sc


def make_book(loc, size, rot_z, cover, pages, band=None, name="b"):
    w, d, h = size
    cm, pm = mat(name + "c", cover, 0.8), mat(name + "p", pages, 0.95)
    rz = (0, 0, math.radians(rot_z))
    import mathutils
    R = mathutils.Matrix.Rotation(math.radians(rot_z), 3, "Z")

    def at(off):
        return tuple(mathutils.Vector(loc) + R @ mathutils.Vector(off))

    t = 0.28
    box(name + "pg", (w - 0.1, d - 2 * t, h - 2 * t), at((0.05, 0, 0)), pm, rot=rz)
    box(name + "top", (w, d, t), at((0, 0, h / 2 - t / 2)), cm, bevel=0.05, rot=rz)
    box(name + "bot", (w, d, t), at((0, 0, -h / 2 + t / 2)), cm, bevel=0.05, rot=rz)
    box(name + "sp", (t, d, h), at((-w / 2 + t / 2, 0, 0)), cm, bevel=0.05, rot=rz)
    if band:
        box(name + "bd", (0.2, d + 0.12, 0.28), at((-w / 2 + 0.05, 0, 0)), mat(name + "g", band, 0.5), rot=rz)


def render_icon_library(outdir, preview):
    icon_scene(6.6)
    make_book((0.4, -0.4, 0.2), (4.6, 3.4, 1.1), -4, (160, 48, 40), (227, 210, 170), (224, 176, 82), "a")
    make_book((0.65, -0.3, 1.2), (4.0, 3.0, 0.9), 11, (52, 86, 160), (227, 210, 170), (224, 176, 82), "b")
    make_book((0.25, -0.4, 2.1), (3.4, 2.5, 0.8), -9, (76, 128, 78), (227, 210, 170), (224, 176, 82), "c")
    render_it("library", outdir, preview)


def render_it(name, outdir, preview):
    icon_finish(render_rgba(os.path.join(preview, "tmp.png")), name, outdir)


def render_icon_training(outdir, preview):
    import mathutils
    icon_scene(11.0)
    wood, wood2 = mat("w", (116, 72, 36), 0.8), mat("w2", (81, 51, 32), 0.8)
    cream, red = mat("cr", (227, 210, 170), 0.8), mat("rd", (196, 55, 31), 0.7)
    steel, gold = mat("st", (138, 141, 144), 0.4), mat("gd", (200, 151, 61), 0.5)
    centre = mathutils.Vector((0, 0.6, 0.6))
    for sgn in (-1, 1):  # espadas de treino cruzadas atras do alvo: lamina, guarda, cabo e pomo
        th = math.radians(sgn * 42)
        axis = mathutils.Vector((math.sin(th), 0, math.cos(th)))
        rot = (0, th, 0)
        box("blade", (0.55, 0.3, 5.6), centre + axis * 1.6, steel, rot=rot, bevel=0.06)
        box("guard", (1.9, 0.45, 0.4), centre - axis * 1.4, gold, rot=rot, bevel=0.06)
        box("grip", (0.4, 0.4, 1.9), centre - axis * 2.5, wood2, rot=rot, bevel=0.06)
        box("pommel", (0.7, 0.6, 0.6), centre - axis * 3.6, gold, rot=rot, bevel=0.1)
    rx = math.pi / 2  # alvo de frente: discos concentricos
    for i, (r, m) in enumerate(((2.3, wood2), (2.1, cream), (1.65, red), (1.2, cream), (0.75, red), (0.32, gold))):
        cyl(f"ring{i}", r, 0.25, (0, -0.1 - i * 0.07, 0.6), m, rot=(rx, 0, 0), verts=40)
    box("legL", (0.35, 0.35, 4.4), (-1.5, 0.9, -2.5), wood2, rot=(0, math.radians(-14), 0), bevel=0.05)
    box("legR", (0.35, 0.35, 4.4), (1.5, 0.9, -2.5), wood2, rot=(0, math.radians(14), 0), bevel=0.05)
    box("base", (4.6, 0.7, 0.35), (0, 0.9, -4.6), wood2, bevel=0.06)
    cyl("shaft", 0.09, 3.0, (0.9, -1.0, 1.5), wood, rot=(math.radians(-62), math.radians(24), 0), verts=10)
    box("fletch", (0.5, 0.05, 0.7), (1.6, -2.3, 2.6), red, rot=(math.radians(-62), math.radians(24), 0))
    render_it("training", outdir, preview)


# ---------------------------------------------------------------- estante cheia: enchimento, pilha, objetos, capa
FILLERS = [  # nome, largura, altura, base, acento, estilo, inclinacao (graus; 0 = em pe), titulo curto ("" = sem)
    ("red", 14, 96, "#8a2a2a", "#e0b050", 0, 0, ""), ("teal", 18, 84, "#1f6a6a", "#e8e0c0", 1, 0, ""),
    ("green", 12, 104, "#355c32", "#d8b04a", 2, 0, ""), ("navy", 16, 92, "#24366e", "#c8d0e8", 4, 0, ""),
    ("ochre", 20, 72, "#b0701c", "#3a2010", 6, 0, ""), ("plum", 14, 100, "#5a2a60", "#e0a040", 3, 0, ""),
    ("slate", 12, 86, "#3a4048", "#d0c090", 2, 0, ""),
    ("brown", 16, 108, "#6b4423", "#d8c070", 4, 0, ""), ("rose", 14, 88, "#a04060", "#f0d8b0", 6, 0, ""),
    ("moss", 18, 96, "#4a5a2a", "#e0c860", 3, 0, ""), ("ink", 16, 76, "#1c2a44", "#c0a050", 5, 0, ""),
    ("sand", 18, 100, "#a08a58", "#4a3018", 5, 0, ""),
    ("wine", 16, 82, "#5e1a2a", "#d8b060", 4, 0, ""), ("fern", 14, 110, "#2c5a44", "#e8d8a0", 6, 0, ""),
    ("coal", 20, 94, "#2a2a30", "#c8a050", 5, 0, ""), ("rust", 12, 78, "#9a4a22", "#f0d090", 7, 0, ""),
]


def wear(c, w, h, seed, dark):
    """Desgaste: arranhoes e cantos gastos, determinista pela semente."""
    rng = np.random.default_rng(seed)
    for _ in range(max(2, w * h // 160)):
        x, y, n = int(rng.integers(1, w - 1)), int(rng.integers(6, h - 6)), int(rng.integers(1, 4))
        c.rect(x, y, 1, n, dark)
    c.rect(0, 0, 2, 2, dark)
    c.rect(w - 2, h - 2, 2, 2, dark)


# os estilos de lombada do enchimento (FILLERS), cada um desenhado por cima da base: (canvas, w, h, base, acento, titulo)
def _double_rule(c, w, h, base_r, acc_r, title):
    c.rect(2, 15, w - 4, 1, acc_r[1])
    c.rect(2, h - 17, w - 4, 1, acc_r[1])


def _label(c, w, h, base_r, acc_r, title):
    c.rect(3, h // 2 - 9, w - 6, 18, CREAM)  # etiqueta
    for dy in (-6, -1, 4):
        c.rect(5, h // 2 + dy, w - 10, 2, base_r[0])


def _stud(c, w, h, base_r, acc_r, title):
    c.disk(w // 2, h // 2, 3.5, acc_r[2])
    c.disk(w // 2, h // 2, 1.5, base_r[0])


def _ironbound(c, w, h, base_r, acc_r, title):
    """Ferragens: cantoneiras de metal e tres nervuras."""
    for y in (0, h - 6):
        c.rect(0, y, w, 6, IRON_R[1])
        c.rect(w // 2 - 1, y + 2, 2, 2, acc_r[3])
    for k in (1, 2, 3):
        c.rect(2, h * k // 4 - 1, w - 4, 2, acc_r[1])


def _titled(c, w, h, base_r, acc_r, title):
    """Etiqueta com titulo curto."""
    c.rect(2, h // 2 - 20, w - 4, 40, CREAM)
    c.rect(2, h // 2 - 20, w - 4, 1, base_r[0])
    c.rect(2, h // 2 + 19, w - 4, 1, base_r[0])
    if title:
        bits = np.rot90(text_bits(title, 1, 1), -1)  # de cima para baixo, como as lombadas
        bh, bw = bits.shape
        stamp(c.img, bits, (w - bw) // 2, h // 2 - bh // 2, base_r[0])


def _diamonds(c, w, h, base_r, acc_r, title):
    """Losangos repetidos."""
    for y in range(14, h - 14, 12):
        c.poly([(w / 2, y - 4), (w / 2 + 4, y), (w / 2, y + 4), (w / 2 - 4, y)], acc_r[2])


def _ribbon(c, w, h, base_r, acc_r, title):
    """Couro liso, fita de leitura ao pe."""
    c.rect(w // 2 - 1, h - 16, 2, 16, RED_R[2])


FILLER_STYLES = {1: _double_rule, 2: _label, 3: _stud, 4: _ironbound, 5: _titled, 6: _diamonds, 7: _ribbon}   # 0: so os filetes


def design_filler(w, h, base, accent, style, title="", seed=0):
    base_r, acc_r = ramp(hexrgb(base)), ramp(hexrgb(accent))
    c = Canvas(w, h, base_r[2])
    c.rect(0, 0, w, 5, base_r[1])
    c.rect(0, h - 5, w, 5, base_r[1])
    if style != 6:
        c.rect(2, 9, w - 4, 2, acc_r[2])
        c.rect(2, h - 12, w - 4, 2, acc_r[2])
    if style in FILLER_STYLES:
        FILLER_STYLES[style](c, w, h, base_r, acc_r, title)
    wear(c, w, h, seed, base_r[0])
    return c.img, base_r, acc_r


def age(out, seed):
    """Enchimento e adereços da estante: 18% menos saturados, pontos de sujeira e pó escuro no pé (determinista)."""
    rng = np.random.default_rng(seed)
    rgb = out[..., :3].astype(np.float32)
    lum = (rgb @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    rgb = lum + (rgb - lum) * 0.82
    solid = out[..., 3] > 0
    h, w = solid.shape
    rgb[solid & (rng.random((h, w)) < 0.018)] *= 0.78
    rgb[:, :][solid & (np.arange(h)[:, None] >= h - 3)] *= 0.85
    out[..., :3] = np.where(solid[..., None], np.clip(rgb, 0, 255), 0).astype(np.uint8)
    return out


def tilt_scene(deg):
    """Gira tudo o que ja esta na cena em torno do eixo de visada (a camera olha ao longo de +y)."""
    pivot = bpy.data.objects.new("pivot", None)
    bpy.context.scene.collection.objects.link(pivot)
    for ob in [o for o in bpy.context.scene.objects if o.type == "MESH"]:
        ob.parent = pivot
    pivot.rotation_euler = (0, math.radians(deg), 0)
    bpy.context.view_layer.update()


def crop(out):
    ys, xs = np.nonzero(out[..., 3])
    return out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def render_filler(name, w, h, base, accent, style, tilt, title, outdir, preview):
    t = math.radians(abs(tilt))
    cw = int(w * math.cos(t) + h * math.sin(t)) + 6 if tilt else w
    ch = int(h * math.cos(t) + w * math.sin(t)) + 6 if tilt else h
    reset_scene(cw, ch, max(cw, ch) * PX)
    arr, base_r, acc_r = design_filler(w, h, base, accent, style, title, sum(map(ord, name)))
    build_spine(arr, base_r, acc_r, ribs=((9, 2.2), (h - 12, 2.2)))
    if tilt:
        tilt_scene(tilt)
    pal = base_r + acc_r + IRON_R + [RED_R[2], CREAM, INK] + [tuple(int(c * 0.8) for c in p) for p in base_r[:3]]
    out = age(crop(finish(render_rgba(os.path.join(preview, "tmp.png")), pal, INK)), sum(map(ord, name)))
    write_png(os.path.join(outdir, f"fill_{name}.px.png"), out)
    print("fill", name, out.shape[1], "x", out.shape[0])


def render_prop(name, w, h, build, pal, outdir, preview):
    reset_scene(w, h, max(w, h) * PX)
    build(-h * PX / 2)
    out = age(finish(render_rgba(os.path.join(preview, "tmp.png")), pal, INK), sum(map(ord, name)))
    write_png(os.path.join(outdir, f"prop_{name}.px.png"), out)
    print("prop", name, out.shape[1], "x", out.shape[0])


GOLD_R = ramp((214, 170, 60), (0.55, 0.8, 1.0, 1.2))
RED_R = ramp((190, 40, 40), (0.6, 0.85, 1.0, 1.2))
IRON_R = ramp((110, 114, 122), (0.5, 0.75, 1.0, 1.3))
STACKS = {  # nome: (largura, altura, livros (espessura, largura, cor, folhas-de-fora, deslocamento), cintas)
    "stack": (80, 46, [(15, 76, "#7a2a2a", False, -1), (13, 70, "#2a4a78", True, 3), (14, 74, "#3d6a3a", False, 0)], True),
}


def stack_builder(rows, strapped):
    def build(zb):
        """Livros deitados (lombada / folhas de fora), com tiras de couro e fivela de ouro quando amarrados."""
        z, gold = zb, mat("gd", GOLD_R[2], 0.45)
        for th, wd, color, pages, dx in rows:
            cov, zc = mat("cv", hexrgb(color), 0.8), z + th * PX / 2
            if pages:
                box("pg", (wd * PX, 18 * PX, (th - 4) * PX), (dx * PX, 0, zc), mat("pp", CREAM, 0.95))
                for sgn in (-1, 1):
                    box("cv", (wd * PX, 20 * PX, 2 * PX), (dx * PX, 0, zc + sgn * (th / 2 - 1) * PX), cov, bevel=0.3 * PX)
            else:
                box("sp", (wd * PX, 20 * PX, th * PX), (dx * PX, -1 * PX, zc), cov, bevel=0.6 * PX)
                for rx in (-wd * 0.3, 0, wd * 0.3):
                    box("rb", (1.6 * PX, 21 * PX, (th - 2) * PX), ((rx + dx) * PX, -1.6 * PX, zc), gold)
            z += th * PX
        if not strapped:
            return
        total, mid = z - zb, (z + zb) / 2
        strap = mat("st", (60, 34, 24), 0.8)
        for sx in (-20, 20):
            box("strap", (4 * PX, 24 * PX, total + 2 * PX), (sx * PX, -0.5 * PX, mid), strap, bevel=0.4 * PX)
        box("buckle", (5 * PX, 2 * PX, 6 * PX), (20 * PX, -13 * PX, mid), mat("bk", GOLD_R[3], 0.4), bevel=0.4 * PX)
    return build


def top_light():
    bpy.data.objects["sun"].rotation_euler = (0, 0, 0)  # luz a pino, como no livro aberto
    bpy.data.objects["sun"].data.energy = 2.9
    bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.0


def render_emblem(entry, outdir, preview):
    key, _, _, _, base, accent, emb, _ = entry
    s = 28
    reset_scene(s, s, s * PX, tilt_deg=0)
    top_light()
    base_r, acc_r = ramp(hexrgb(base)), ramp(hexrgb(accent))
    c = Canvas(s, s, base_r[2])
    emb(c, s // 2, s // 2, 16, acc_r[2], base_r[0])
    for x, y, rw, rh in ((0, 0, s, 2), (0, s - 2, s, 2), (0, 0, 2, s), (s - 2, 0, 2, s)):
        c.rect(x, y, rw, rh, GOLD_R[2])
    box("plate", (s * PX, s * PX, 2 * PX), (0, 0, PX), mat("pl", base_r[2], 0.8), bevel=0.3 * PX)
    me = bpy.data.meshes.new("face")
    h = s * PX / 2
    me.from_pydata([(-h, -h, 2.1 * PX), (h, -h, 2.1 * PX), (h, h, 2.1 * PX), (-h, h, 2.1 * PX)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="uv")
    for li, uvp in zip(me.polygons[0].loop_indices, ((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[li].uv = uvp
    ob = bpy.data.objects.new("face", me)
    bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new("face")
    m.use_nodes = True
    tex = m.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = spine_texture(c.img)
    tex.interpolation = "Closest"
    m.node_tree.links.new(tex.outputs["Color"], m.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    ob.data.materials.append(m)
    out = finish(render_rgba(os.path.join(preview, "tmp.png")), base_r + acc_r + GOLD_R + [INK], INK)
    write_png(os.path.join(outdir, f"emblem_{key}.px.png"), out)
    print("emblem", key)


def render_shelf(outdir, preview):
    for f in FILLERS:
        render_filler(*f, outdir, preview)
    for name, (w, h, rows, strapped) in STACKS.items():
        pal = sum((ramp(hexrgb(r[2])) for r in rows), []) + GOLD_R + [CREAM, (60, 34, 24), INK, tuple(int(c * 0.75) for c in CREAM)]
        render_prop(name, w, h, stack_builder(rows, strapped), pal, outdir, preview)
    render_emblems(outdir, preview)


def render_emblems(outdir, preview):
    for b in BOOKS:
        render_emblem(b, outdir, preview)


# ---------------------------------------------------------------- main
def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="all", choices=["all", "spines", "covers", "book", "plank", "shelf", "icons", "emblems"])
    game = game_paths.game()  # the outputs are the game's files
    ap.add_argument("--out", default=str(game / "assets/ui/library"))
    ap.add_argument("--icons-out", default=str(game / "artifacts/race-icons/png"))
    ap.add_argument("--preview", default=os.environ.get("TMPDIR", "/tmp"))
    a = ap.parse_args(argv)
    os.makedirs(a.preview, exist_ok=True)
    if a.only in ("all", "spines"):
        for b in BOOKS:
            render_spine(b[0], b[1], a.out, a.preview)
    if a.only in ("all", "covers"):
        for b in BOOKS:
            render_cover_art(b, a.out, a.preview)
    if a.only in ("all", "book"):
        render_book(a.out, a.preview)
    if a.only in ("all", "plank"):
        render_plank(a.out, a.preview)
    if a.only in ("all", "shelf"):
        render_shelf(a.out, a.preview)
    if a.only == "emblems":
        render_emblems(a.out, a.preview)
    if a.only in ("all", "icons"):
        render_icon_library(a.icons_out, a.preview)
        render_icon_training(a.icons_out, a.preview)


main()
