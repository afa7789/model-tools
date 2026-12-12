"""Campo de instrução do Training Grounds (docs/maps.md): um GLB por peça em assets/scenery/training/.

Uso:
    CF_GAME=<castle_fight> blender -b --factory-startup --python tools/blender/training_scenery.py -- <nome|all>
        [--out DIR] [--render DIR]   (--out padrão: <jogo>/assets/scenery/training)

Mesmo estilo dos mapas (cor chapada por peça, um mesh por cor, sem textura). Referencial do jogo: z é a altura;
a frente de cada peça olha para -y do Blender (= sul na tela). Tamanhos em unidades da sim (um soldado ~1 u).
Período 1859-1914: quartéis de tábua, lona, trincheira de sacos, casamata de concreto sob berma.
"""

import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game_paths  # noqa: E402

# ---------------------------------------------------------------------------------------------------------
# Kit de modelagem (o mesmo dos mapas: caixa, cilindro, prisma, viga; um material por cor)
# ---------------------------------------------------------------------------------------------------------

_mats = {}
_objs = []


def mat(name, hex_rgb):
    if name in _mats:
        return _mats[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    rgb = [((hex_rgb >> s) & 0xFF) / 255.0 for s in (16, 8, 0)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*lin, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.9
    bsdf.inputs["Metallic"].default_value = 0.0
    _mats[name] = m
    return m


def palette():
    return {
        "grass": mat("grass", 0x5E7440), "grass_dk": mat("grass_dk", 0x485C32), "grass_lt": mat("grass_lt", 0x6C8248), "net": mat("net", 0x4A5E36), "net_dk": mat("net_dk", 0x2E3D24), "net_sh": mat("net_sh", 0x232E1C),
        "sand": mat("sand", 0xCDB680), "sand_dk": mat("sand_dk", 0xB39C68), "dirt": mat("dirt", 0x8A6A44),
        "dirt_dk": mat("dirt_dk", 0x5E4630),
        "concrete": mat("concrete", 0xA9A598), "concrete_dk": mat("concrete_dk", 0x777367),
        "concrete_lt": mat("concrete_lt", 0xC2BEB0), "moss": mat("moss", 0x6F8A48), "moss_dk": mat("moss_dk", 0x4F6B38),
        "brick": mat("brick", 0x8C4C38), "brick_dk": mat("brick_dk", 0x6C3A2C), "lime": mat("lime", 0xE8E2CC),
        "wood": mat("wood", 0x8A6540), "wood_dk": mat("wood_dk", 0x5E4429), "wood_lt": mat("wood_lt", 0xA9835A),
        "plank": mat("plank", 0x9A7448), "plank_dk": mat("plank_dk", 0x7C5A38),
        "canvas": mat("canvas", 0xB9AE86), "canvas_sh": mat("canvas_sh", 0x9C9170), "tin": mat("tin", 0x8B908E), "tin_dk": mat("tin_dk", 0x6E7371),
        "hay": mat("hay", 0xBFA062), "hay_dk": mat("hay_dk", 0x9A7C44), "burlap": mat("burlap", 0xBFA874),
        "iron": mat("iron", 0x34363A), "steel": mat("steel", 0x5E6670), "rust": mat("rust", 0x8A4A28),
        "red": mat("red", 0xA03C30), "blue": mat("blue", 0x36579C), "white": mat("white", 0xEFE9D8),
        "roof": mat("roof", 0x7A4C3E), "slate": mat("slate", 0x4B5560), "dark": mat("dark", 0x1E1C1B),
        "pine": mat("pine", 0x2F5A36), "pine_dk": mat("pine_dk", 0x254A2D), "pine_lt": mat("pine_lt", 0x437148),
        "bark": mat("bark", 0x5A4030), "sack": mat("sack", 0xB6A474), "sack_dk": mat("sack_dk", 0x978760),
        "glass": mat("glass", 0x4C6070), "balloon": mat("balloon", 0xD9A63C), "balloon_dk": mat("balloon_dk", 0xB7842A),
    }


def _finish(bm, name, material, bevel=0.0):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    ob.data.materials.append(material)
    if bevel > 0.0:
        mod = ob.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 1
        mod.limit_method = "ANGLE"
        mod.angle_limit = math.radians(40)
    _objs.append(ob)
    return ob


def box(material, center, size, bevel=0.03, taper=1.0, taper_y=None, rot_z=0.0):
    """Caixa com a base em center.z; taper < 1 afina o topo."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    ty = taper if taper_y is None else taper_y
    for v in bm.verts:
        top = v.co.z > 0
        v.co.x *= size[0] * (taper if top else 1.0)
        v.co.y *= size[1] * (ty if top else 1.0)
        v.co.z = (v.co.z + 0.5) * size[2]
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(rot_z, 3, "Z"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=center)
    return _finish(bm, "box", material, bevel)


def cyl(material, center, radius, height, sides=10, top_radius=None, bevel=0.0, rot=None):
    bm = bmesh.new()
    r2 = radius if top_radius is None else top_radius
    bmesh.ops.create_cone(bm, cap_ends=True, segments=sides, radius1=radius, radius2=max(r2, 1e-4), depth=height)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, height / 2))
    if rot is not None:
        bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[1], 3, rot[0]))
    bmesh.ops.translate(bm, verts=bm.verts, vec=center)
    return _finish(bm, "cyl", material, bevel)


def prism(material, center, size, ridge=0.5, rot_z=0.0):
    """Duas águas (seção triangular em xz, extrudada em y); ridge = posição da cumeeira em x (0..1)."""
    sx, sy, sz = size
    bm = bmesh.new()
    pts = [(-sx / 2, 0.0), (sx / 2, 0.0), (-sx / 2 + ridge * sx, sz)]
    front = [bm.verts.new((x, -sy / 2, z)) for x, z in pts]
    back = [bm.verts.new((x, sy / 2, z)) for x, z in pts]
    bm.faces.new(front)
    bm.faces.new(reversed(back))
    for i in range(3):
        j = (i + 1) % 3
        bm.faces.new((front[j], front[i], back[i], back[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(rot_z, 3, "Z"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=center)
    return _finish(bm, "prism", material)


def beam(material, a, b, thick=0.06):
    a, b = Vector(a), Vector(b)
    d = b - a
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= thick
        v.co.y *= thick
        v.co.z = (v.co.z + 0.5) * d.length
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=d.to_track_quat("Z", "Y").to_matrix())
    bmesh.ops.translate(bm, verts=bm.verts, vec=a)
    return _finish(bm, "beam", material)


def cone(material, center, radius, height, sides=7, lean=(0.0, 0.0)):
    ob = cyl(material, center, radius, height, sides=sides, top_radius=0.0)
    if lean != (0.0, 0.0):
        for v in ob.data.vertices:
            k = v.co.z / max(height, 1e-6)
            v.co.x += lean[0] * k
            v.co.y += lean[1] * k
    return ob


def tri(material, a, b, c):
    """Triângulo de duas faces (bandeirola, pano): não depende do sentido."""
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in (a, b, c)])
    bm.faces.new([bm.verts.new(p) for p in (c, b, a)])
    return _finish(bm, "tri", material)


def mark():
    return len(_objs)


def move(start, dx=0.0, dy=0.0, rot=0.0, dz=0.0):
    """Gira (em z, em torno da origem) e depois desloca as peças criadas desde mark()."""
    rm = Matrix.Rotation(rot, 3, "Z")
    for ob in _objs[start:]:
        for v in ob.data.vertices:
            w = rm @ v.co
            v.co = (w.x + dx, w.y + dy, w.z + dz)


def hash01(i, j, salt=0):
    n = (i * 73856093) ^ (j * 19349663) ^ (salt * 83492791)
    n = (n << 13) ^ n
    return ((n * (n * n * 15731 + 789221) + 1376312589) & 0x7FFFFFFF) / 0x7FFFFFFF


# ---------------------------------------------------------------------------------------------------------
# Terreno: berma gramada de células chapadas (grama, grama escura, areia), contínua nos cantos
# ---------------------------------------------------------------------------------------------------------


def mound(p, rx, ry, h, step=0.5, cut=None):
    """Berma elíptica em células de `step`: platô + talude, manchas de grama clara/escura, borda de areia.
    cut(x, y) -> True apaga a célula (onde a peça de concreto atravessa)."""
    nx, ny = int(2 * rx / step), int(2 * ry / step)

    def height(x, y):
        d = math.hypot(x / rx, y / ry)
        t = max(0.0, min(1.0, (1.0 - d) / 0.5))
        ridge = 0.0
        dome = t * t * (3 - 2 * t) * 1.0  # centro mais alto, bordas caídas
        return h * (dome * (0.95 + 0.1 * hash01(round(x * 4), round(y * 4), 7)) + ridge * t)

    groups = {}
    for i in range(nx):
        for j in range(ny):
            x0, y0 = -rx + i * step, -ry + j * step
            cx, cy = x0 + step / 2, y0 + step / 2
            d = math.hypot(cx / rx, cy / ry)
            if d > 1.0 or (cut and cut(cx, cy)) or (d > 0.55 and hash01(i, j, 5) < 0.2):
                continue
            r = hash01(i, j, 3)
            rim = 0.84 + 0.1 * hash01(i // 2, j // 2, 9)  # borda de areia irregular
            if d > rim:
                key = "sand" if r > 0.35 else "sand_dk"
            elif d > 0.74:
                key = "net_sh" if r < 0.7 else "net_dk"  # sombra sob a borda caída
            elif d < 0.38:
                key = "net" if r < 0.7 else "net_dk"
            else:
                key = "net_dk" if r < 0.45 else "net"
            bm = groups.setdefault(key, bmesh.new())
            corners = ((x0, y0), (x0 + step, y0), (x0 + step, y0 + step), (x0, y0 + step))
            bm.faces.new([bm.verts.new((x, y, height(x, y))) for x, y in corners])
    for key, bm in groups.items():
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        _finish(bm, "mound", p[key])


def sandbag(p, pos, rot=0.0, size=(0.5, 0.3, 0.16), tone=0):
    box(p["sack"] if tone % 2 == 0 else p["sack_dk"], pos, size, bevel=0.0, taper=0.82, taper_y=0.7, rot_z=rot)


def sandbag_wall(p, a, b, rows=3, z0=0.0, thick=0.3):
    """Fileira de sacos de areia de a até b (x,y), `rows` fiadas deslocadas meio saco."""
    a, b = Vector((a[0], a[1], 0.0)), Vector((b[0], b[1], 0.0))
    d = b - a
    n = max(2, int(d.length / 0.48))
    rot = math.atan2(d.y, d.x)
    for r in range(rows):
        for i in range(n):
            t = (i + 0.5 + (0.5 if r % 2 else 0.0)) / n
            if t > 1.0:
                continue
            q = a.lerp(b, t)
            sandbag(p, (q.x, q.y, z0 + r * 0.15), rot, (d.length / n * 0.98, thick, 0.16), i + r)


# ---------------------------------------------------------------------------------------------------------
# Peças
# ---------------------------------------------------------------------------------------------------------


def bunker():
    """Casamata de concreto sob berma gramada: portal com alas em rampa, laje coberta de musgo, escotilha, respiro."""
    p = palette()
    rx, ry, h = 5.0, 3.1, 0.75
    mound(p, rx, ry, h, cut=lambda x, y: abs(x) < 1.0 and y < -1.5)
    box(p["sand"], (0, -2.1, 0), (3.4, 1.7, 0.05), bevel=0.0)  # areia na frente, piso de concreto no portal
    box(p["concrete_dk"], (0, -1.9, 0), (1.5, 1.2, 0.07), bevel=0.0)
    for s in (-1, 1):  # alas em triângulo: a altura cai para fora
        prism(p["concrete"], (s * 0.98, -1.9, 0), (2.2, 0.42, 1.35), ridge=1.0, rot_z=math.pi / 2 * s)
        prism(p["concrete_lt"], (s * 0.98, -1.9, 1.34), (2.2, 0.46, 0.03), ridge=1.0, rot_z=math.pi / 2 * s)
        for k in range(3):
            box(p["moss"], (s * (1.06 + 0.04 * k), -1.5 + k * 0.42, 0.3 + 0.12 * k), (0.2, 0.26, 0.12), bevel=0.0)
    box(p["concrete"], (0, -0.9, 0), (2.3, 0.5, 1.45), bevel=0.04)
    box(p["dark"], (0, -1.16, 0), (1.35, 0.1, 1.05), bevel=0.0)
    box(p["wood_dk"], (0, -1.18, 0.05), (1.2, 0.04, 0.9), bevel=0.0)
    box(p["steel"], (0, -1.22, 0.55), (0.08, 0.02, 0.5), bevel=0.0)
    box(p["concrete_lt"], (0, -1.05, 1.42), (2.6, 0.9, 0.22), bevel=0.04)  # laje de cobertura com musgo
    box(p["moss"], (0, -0.95, 1.62), (2.2, 0.6, 0.08), bevel=0.0, taper=0.9)
    box(p["moss_dk"], (-0.5, -1.15, 1.66), (0.7, 0.3, 0.06), bevel=0.0)
    box(p["steel"], (-1.5, 0.3, 1.7), (0.9, 0.7, 0.12), bevel=0.02, rot_z=0.2)  # escotilha e respiro no topo
    box(p["concrete_dk"], (-1.5, 0.3, 1.7), (0.6, 0.4, 0.2), bevel=0.0, rot_z=0.2)
    cyl(p["steel"], (1.5, 0.9, 1.5), 0.13, 0.9, sides=8)
    cyl(p["iron"], (1.5, 0.9, 2.35), 0.2, 0.1, sides=8, top_radius=0.12)
    sandbag_wall(p, (-1.6, 0.9), (1.6, 0.9), rows=3, z0=0.55)  # telhado de sacos sobre a berma
    sandbag_wall(p, (-2.6, 0.1), (-1.6, 0.9), rows=3, z0=0.5)
    sandbag_wall(p, (1.6, 0.9), (2.6, 0.1), rows=3, z0=0.5)
    sandbag_wall(p, (-3.6, -2.0), (-2.2, -2.3), rows=2)
    sandbag_wall(p, (2.2, -2.3), (3.6, -2.0), rows=2)


def trench():
    """Linha de trincheira em zigue-zague: pára-peito de terra e sacos, piso de pranchas, revestimento de estacas."""
    p = palette()
    n, seg, half = 3, 2.4, 0.5
    for k in range(n):
        m = mark()
        for s in (-1, 1):
            box(p["dirt"], (0, s * (half + 0.28), 0), (seg + 0.1, 0.62, 0.5), bevel=0.0, taper=0.8, taper_y=0.7)
            sandbag_wall(p, (-seg / 2, s * (half + 0.12)), (seg / 2, s * (half + 0.12)), rows=2, z0=0.4)
            for x in (-0.9, 0.0, 0.9):
                box(p["wood_dk"], (x, s * (half - 0.04), 0.0), (0.1, 0.07, 0.62), bevel=0.0)
            box(p["plank_dk"], (0, s * (half - 0.07), 0.05), (seg, 0.03, 0.4), bevel=0.0)
        box(p["dirt_dk"], (0, 0, 0), (seg + 0.1, 2 * half, 0.04), bevel=0.0)
        for x in (-0.9, -0.3, 0.3, 0.9):
            box(p["plank"], (x, 0, 0.04), (0.5, 0.78, 0.04), bevel=0.0)
        move(m, dx=(k - (n - 1) / 2) * 2.4, dy=(0.55 if k == 1 else 0.0))
    for k in range(n - 1):  # travessas de sacos entre os trechos (a quebra do zigue-zague)
        x = (k - 0.5) * 2.4
        sandbag_wall(p, (x + 0.1, -0.95), (x + 0.1, -0.1), rows=2, z0=0.4)
        sandbag_wall(p, (x - 0.1, 1.6), (x - 0.1, 0.75), rows=2, z0=0.4)


def corner_posts(material, w, d, z, side, height):
    """Os quatro pilares de canto de uma casa w x d: seção side x side, de z até z + height."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(material, (sx * w / 2, sy * d / 2, z), (side, side, height), bevel=0.0)


def side_windows(w, panes):
    """Duas janelas em cada lateral da casa de largura w (y = -0.6 e 0.6), cada uma de painéis empilhados de fora para
    dentro: panes = [(material, quanto sai de w / 2, z, tamanho)]."""
    for y in (-0.6, 0.6):
        for sx in (-1, 1):
            for material, out, z, size in panes:
                box(material, (sx * (w / 2 + out), y, z), size, bevel=0.0)


def shoothouse():
    """Casa de treino de concreto: painéis com juntas, janelas com moldura e grade, marquise, andar superior com
    guarda-corpo e escada, sacos de areia, caixote de munição e a placa numerada."""
    p = palette()
    w, d, h = 4.2, 3.0, 1.7
    fy = -d / 2
    box(p["concrete_dk"], (0, 0, 0), (w + 0.1, d + 0.1, 0.24), bevel=0.0)  # rodapé escuro
    box(p["concrete"], (0, 0, 0.2), (w, d, h - 0.2), bevel=0.05)
    box(p["concrete_lt"], (0, 0, h), (w + 0.16, d + 0.16, 0.12), bevel=0.02)  # laje de cobertura
    corner_posts(p["concrete_dk"], w, d, 0.2, 0.2, h - 0.2)  # pilares de canto
    for x in (-1.05, 0.0, 1.05):  # juntas dos painéis
        box(p["concrete_dk"], (x, fy - 0.01, 0.25), (0.03, 0.02, h - 0.3), bevel=0.0)
    for x in (-1.4, 1.4):  # janelas: moldura, vazio e grade
        box(p["concrete_dk"], (x, fy - 0.03, 0.72), (0.72, 0.06, 0.64), bevel=0.0)
        box(p["dark"], (x, fy - 0.06, 0.78), (0.52, 0.06, 0.48), bevel=0.0)
        for k in (-0.15, 0.0, 0.15):
            box(p["iron"], (x + k, fy - 0.1, 0.78), (0.03, 0.03, 0.48), bevel=0.0)
        box(p["concrete_lt"], (x, fy - 0.1, 0.68), (0.84, 0.1, 0.05), bevel=0.0)  # peitoril
    # janelas nas laterais (a câmera vê o lado)
    side_windows(w, [(p["concrete_dk"], 0.02, 0.72, (0.06, 0.7, 0.64)), (p["dark"], 0.05, 0.78, (0.06, 0.5, 0.48))])
    box(p["dark"], (0, fy - 0.02, 0.0), (0.84, 0.08, 1.3), bevel=0.0)  # porta
    box(p["wood_dk"], (0, fy - 0.05, 0.0), (0.68, 0.05, 1.2), bevel=0.0)
    box(p["wood"], (0, fy - 0.35, 1.32), (1.3, 0.7, 0.07), bevel=0.0)  # marquise
    for x in (-0.6, 0.6):
        box(p["wood_dk"], (x, fy - 0.62, 0.0), (0.07, 0.07, 1.34), bevel=0.0)
    box(p["white"], (0, fy - 0.03, 1.45), (0.34, 0.04, 0.2), bevel=0.0)  # placa
    box(p["dark"], (0, fy - 0.06, 1.49), (0.1, 0.03, 0.12), bevel=0.0)
    box(p["concrete"], (-1.0, 0.0, h + 0.12), (2.2, d - 0.2, 1.0), bevel=0.05)  # andar de cima sobre metade
    box(p["concrete_lt"], (-1.0, 0.0, h + 1.12), (2.36, d - 0.06, 0.12), bevel=0.02)
    box(p["dark"], (-1.0, fy + 0.08, h + 0.5), (0.56, 0.1, 0.46), bevel=0.0)
    for i in range(5):  # guarda-corpo do terraço
        x = 0.2 + i * 0.45
        box(p["wood_lt"], (x, fy + 0.1, h + 0.12), (0.07, 0.07, 0.62), bevel=0.0)
        box(p["wood_lt"], (x, d / 2 - 0.1, h + 0.12), (0.07, 0.07, 0.62), bevel=0.0)
    for z in (h + 0.45, h + 0.7):
        box(p["wood"], (1.3, fy + 0.1, z), (1.9, 0.05, 0.05), bevel=0.0)
        box(p["wood"], (1.3, d / 2 - 0.1, z), (1.9, 0.05, 0.05), bevel=0.0)
        box(p["wood"], (2.2, 0.0, z), (0.05, d - 0.2, 0.05), bevel=0.0)
    for i in range(5):  # escada de madeira até o terraço
        box(p["plank_dk"] if i % 2 else p["plank"], (w / 2 + 0.3 + i * 0.28, 0.9, 0.0), (0.28, 0.9, 0.2 + i * 0.28), bevel=0.0)
    cyl(p["steel"], (-1.4, 0.5, h + 1.22), 0.34, 0.5, sides=8)  # caixa d'água
    cyl(p["iron"], (-1.4, 0.5, h + 1.72), 0.36, 0.06, sides=8)
    sandbag_wall(p, (-1.9, fy - 0.55), (-0.9, fy - 0.55), rows=2)
    box(p["wood"], (1.5, fy - 0.5, 0.0), (0.55, 0.45, 0.42), bevel=0.0)  # caixote de munição
    box(p["rust"], (1.5, fy - 0.73, 0.2), (0.3, 0.02, 0.08), bevel=0.0)
    box(p["sand_dk"], (0, fy - 0.7, 0.0), (1.9, 1.1, 0.03), bevel=0.0)


def brickhouse():
    """Posto de instrução de tijolo: telhado de ardósia com beiral branco, chaminé, janelas com venezianas e floreira,
    varanda de entrada com degraus e lampião."""
    p = palette()
    w, d, h = 4.4, 3.0, 1.55
    fy = -d / 2
    box(p["concrete_dk"], (0, 0, 0), (w + 0.14, d + 0.14, 0.3), bevel=0.0)  # embasamento de pedra
    box(p["brick"], (0, 0, 0.28), (w, d, h - 0.28), bevel=0.03)
    for i in range(5):  # fiadas escuras: o tijolo lido a distância
        box(p["brick_dk"], (0, 0, 0.5 + i * 0.22), (w + 0.03, d + 0.03, 0.04), bevel=0.0)
    corner_posts(p["concrete_lt"], w, d, 0.28, 0.16, h - 0.28)  # cantoneiras
    box(p["white"], (0, 0, h - 0.06), (w + 0.2, d + 0.2, 0.12), bevel=0.0)  # friso branco do beiral
    prism(p["slate"], (0, 0, h + 0.06), (w + 0.7, d + 0.7, 1.2), ridge=0.5)
    for k in range(-3, 4):  # fiadas de papel alcatroado
        prism(p["iron"], (0, k * 0.4, h + 0.08), (w + 0.74, 0.06, 1.21), ridge=0.5)
    prism(p["concrete_dk"], (0, 0, h + 0.02), (w + 0.76, d + 0.76, 0.1), ridge=0.5)
    box(p["brick_dk"], (1.3, 0.2, h + 0.4), (0.44, 0.44, 1.05), bevel=0.02)  # chaminé
    box(p["concrete_lt"], (1.3, 0.2, h + 1.42), (0.56, 0.56, 0.08), bevel=0.0)
    box(p["dark"], (1.3, 0.2, h + 1.5), (0.3, 0.3, 0.04), bevel=0.0)
    cyl(p["iron"], (-1.6, 0.0, h + 1.05), 0.03, 0.55, sides=5)  # cata-vento
    box(p["iron"], (-1.6, 0.0, h + 1.5), (0.3, 0.03, 0.03), bevel=0.0)
    for x in (-1.5, 1.5):  # janelas com moldura branca, venezianas verdes e floreira
        box(p["white"], (x, fy - 0.01, 0.55), (0.78, 0.07, 0.78), bevel=0.0)
        box(p["glass"], (x, fy - 0.04, 0.64), (0.54, 0.05, 0.6), bevel=0.0)
        for s in (-1, 1):
            box(p["pine_dk"], (x + s * 0.5, fy - 0.05, 0.6), (0.2, 0.05, 0.7), bevel=0.0)
        box(p["wood_dk"], (x, fy - 0.12, 0.4), (0.7, 0.14, 0.1), bevel=0.0)
        box(p["moss"], (x, fy - 0.12, 0.5), (0.62, 0.12, 0.1), bevel=0.0)
    side_windows(w, [(p["white"], 0.01, 0.55, (0.07, 0.7, 0.74)), (p["glass"], 0.04, 0.62, (0.05, 0.5, 0.56))])  # janelas nas laterais
    box(p["dark"], (0, fy - 0.01, 0.0), (0.76, 0.08, 1.2), bevel=0.0)  # porta com verga e varanda
    box(p["wood_dk"], (0, fy - 0.03, 0.0), (0.6, 0.05, 1.1), bevel=0.0)
    box(p["concrete_lt"], (0, fy - 0.05, 1.2), (1.0, 0.14, 0.1), bevel=0.0)
    box(p["wood"], (0, fy - 0.55, 1.28), (1.5, 0.9, 0.07), bevel=0.0)
    for x in (-0.7, 0.7):
        box(p["white"], (x, fy - 0.95, 0.0), (0.09, 0.09, 1.3), bevel=0.0)
    for i in range(3):
        box(p["concrete"], (0, fy - 0.35 - i * 0.22, 0.0), (1.4, 0.24, 0.1 + 0.06 * (2 - i)), bevel=0.0)
    box(p["hay"], (-1.0, fy - 0.2, 0.9), (0.14, 0.14, 0.2), bevel=0.0)  # lampião


def barracks():
    """Quartel de madeira: tábuas horizontais, varanda de postes, telhado de duas águas e chaminé de tijolo."""
    p = palette()
    w, d, h = 7.4, 3.4, 1.6
    box(p["wood_dk"], (0, 0, 0), (w + 0.1, d + 0.1, 0.22), bevel=0.0)
    for i in range(5):
        box(p["plank"] if i % 2 == 0 else p["plank_dk"], (0, 0, 0.2 + i * 0.28), (w, d, 0.28), bevel=0.0)
    prism(p["tin"], (0, 0, h), (w + 0.8, d + 0.9, 1.5), ridge=0.5)
    for k in range(-3, 4):  # nervuras de chapa: o telhado deixa de ser um plano chapado
        prism(p["tin_dk"], (0, k * 0.98, h + 0.02), (w + 0.84, 0.07, 1.52), ridge=0.5)
    prism(p["wood_dk"], (0, 0, h - 0.06), (w + 0.86, d + 0.96, 0.12), ridge=0.5)
    box(p["brick"], (2.4, 0.4, h + 0.3), (0.5, 0.5, 1.4), bevel=0.02)
    box(p["iron"], (2.4, 0.4, h + 1.66), (0.6, 0.6, 0.08), bevel=0.0)
    fy = -d / 2 - 0.04
    for x in (-2.7, -0.9, 0.9, 2.7):
        box(p["white"], (x, fy, 0.62), (0.7, 0.06, 0.74), bevel=0.0)
        box(p["glass"], (x, fy - 0.03, 0.68), (0.52, 0.04, 0.58), bevel=0.0)
    box(p["wood_dk"], (0, fy - 0.03, 0.0), (0.8, 0.06, 1.2), bevel=0.0)
    box(p["plank_dk"], (0, -d / 2 - 0.55, 0), (w - 0.4, 1.0, 0.12), bevel=0.0)  # varanda
    for x in (-w / 2 + 0.4, -1.5, 1.5, w / 2 - 0.4):
        box(p["wood"], (x, -d / 2 - 0.95, 0.1), (0.14, 0.14, 1.3), bevel=0.0)
    box(p["wood_dk"], (0, -d / 2 - 0.95, 1.38), (w - 0.2, 0.2, 0.12), bevel=0.0)
    box(p["wood_lt"], (0, -d / 2 - 0.95, 0.65), (w - 0.9, 0.05, 0.05), bevel=0.0)
    cyl(p["wood_dk"], (-w / 2 - 0.3, 0.0, 0.0), 0.06, 3.6, sides=6)  # mastro com bandeira
    box(p["red"], (-w / 2 - 0.3, -0.36, 3.0), (0.04, 0.7, 0.5), bevel=0.0)


def shed():
    """Galpão de ferro corrugado: paredes ondulantes (tiras claras/escuras), telhado de uma água e porta de correr."""
    p = palette()
    w, d, h = 5.0, 3.2, 1.7
    box(p["wood_dk"], (0, 0, 0), (w + 0.1, d + 0.1, 0.12), bevel=0.0)
    for i in range(20):
        x = -w / 2 + (i + 0.5) * w / 20
        box(p["tin"] if i % 2 else p["tin_dk"], (x, -d / 2, 0.1), (w / 20 * 1.02, 0.08, h), bevel=0.0)
        box(p["tin"] if i % 2 else p["tin_dk"], (x, d / 2, 0.1), (w / 20 * 1.02, 0.08, h), bevel=0.0)
    for i in range(12):
        y = -d / 2 + (i + 0.5) * d / 12
        for sx in (-1, 1):
            box(p["tin"] if i % 2 else p["tin_dk"], (sx * w / 2, y, 0.1), (0.08, d / 12 * 1.02, h), bevel=0.0)
    prism(p["tin"], (0, 0, h + 0.1), (w + 0.5, d + 0.5, 0.7), ridge=0.15)
    box(p["wood_dk"], (0.7, -d / 2 - 0.06, 0.1), (1.2, 0.06, 1.3), bevel=0.0)
    box(p["rust"], (-1.4, -d / 2 - 0.06, 0.9), (0.5, 0.04, 0.5), bevel=0.0)


def tent(pennant):
    """Tenda de lona de duas águas com porta aberta, cordas, estacas e flâmula."""
    p = palette()
    w, d, h = 2.5, 3.2, 1.7
    box(p["canvas_sh"], (0, 0, 0), (w + 0.1, d + 0.1, 0.1), bevel=0.0)
    box(p["canvas"], (0, 0, 0.1), (w, d, 0.55), bevel=0.0, taper=0.98)
    prism(p["canvas"], (0, 0, 0.64), (w, d, h - 0.64), ridge=0.5, rot_z=0.0)
    prism(p["canvas_sh"], (0, 0, 0.64), (w * 0.62, d + 0.06, (h - 0.64) * 0.62), ridge=0.5)
    box(p["dark"], (0, -d / 2 - 0.03, 0.1), (0.8, 0.06, 1.0), bevel=0.0)
    for s in (-1, 1):
        beam(p["wood_dk"], (0.0, s * (d / 2 + 0.7), 0.0), (0.0, s * (d / 2 + 0.05), h * 0.7), thick=0.025)
        beam(p["wood_dk"], (s * (w / 2 + 0.7), 0.0, 0.0), (s * (w / 2 + 0.05), 0.0, 0.6), thick=0.025)
        box(p["wood_dk"], (s * (w / 2 + 0.7), 0.0, 0.0), (0.07, 0.07, 0.2), bevel=0.0)
        box(p["wood_dk"], (0.0, s * (d / 2 + 0.7), 0.0), (0.07, 0.07, 0.2), bevel=0.0)
    cyl(p["wood_dk"], (0, 0, h - 0.02), 0.035, 0.9, sides=6)
    tri(p[pennant], (0, 0.0, h + 0.85), (0, 0.0, h + 0.52), (0.0, 0.62, h + 0.7))
    tri(p["white"], (0, 0.62, h + 0.7), (0, 0.0, h + 0.52), (0.0, 0.3, h + 0.58))


def rail_zigzag():
    """Cerca de trilho em zigue-zague: quatro fiadas de toras apoiadas em estacas cruzadas."""
    p = palette()
    pts = [(-3.2, 0.0), (-1.6, 0.55), (0.0, -0.05), (1.6, 0.55), (3.2, 0.0)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for k in range(4):
            off = 0.04 * (k % 2)
            z = 0.2 + k * 0.17
            beam(p["wood"] if k % 2 else p["wood_lt"], (x0, y0 + off, z), (x1, y1 - off, z + 0.02), thick=0.12)
    for x, y in pts:
        for s in (-1, 1):
            beam(p["wood_dk"], (x - s * 0.18, y - 0.18, 0.0), (x + s * 0.12, y + 0.14, 0.95), thick=0.07)
        box(p["wood_dk"], (x, y, 0.82), (0.08, 0.08, 0.18), bevel=0.0)


def hay_stack():
    """Fardos de feno atados, um empilhado em cima (anteparo de tiro)."""
    p = palette()
    for i, (x, y, z, rz) in enumerate(((0, 0, 0, 0), (1.35, 0.05, 0, 0.06), (0.65, 0.02, 0.62, -0.04), (-1.4, 0.3, 0, 0.3))):
        box(p["hay"] if i % 2 == 0 else p["hay_dk"], (x, y, z), (1.25, 0.8, 0.62), bevel=0.06, rot_z=rz)
        for dx in (-0.3, 0.3):
            box(p["wood_dk"], (x + dx, y, z), (0.04, 0.84, 0.64), bevel=0.0, rot_z=rz)


def range_stand():
    """Estande de tiro: telheiro de tábuas sobre quatro postes, anteparo de pranchas com três alvos e balcão de sacos."""
    p = palette()
    w, d = 7.0, 3.6
    box(p["sand"], (0, 0, 0), (w, d, 0.04), bevel=0.0)
    for x in (-w / 2 + 0.15, w / 2 - 0.15):
        for y in (-d / 2 + 0.15, 0.15):
            box(p["wood"], (x, y, 0.0), (0.2, 0.2, 2.5), bevel=0.02)
    prism(p["wood_dk"], (0, -0.9, 2.4), (w + 0.8, 2.3, 0.9), ridge=0.5)
    prism(p["plank_dk"], (0, -0.9, 2.36), (w + 0.86, 2.36, 0.1), ridge=0.5)
    n = 14
    for i in range(n):  # anteparo ao fundo: pranchas verticais de alturas variadas
        x = -w / 2 + 0.25 + i * (w - 0.5) / (n - 1)
        box(p["plank"] if i % 2 else p["plank_dk"], (x, d / 2 - 0.1, 0.0), ((w - 0.5) / n * 1.05, 0.14, 1.9 + 0.2 * hash01(i, 1, 2)), bevel=0.0)
    for x in (-2.1, 0.0, 2.1):  # alvos redondos pregados no anteparo
        for k, c in enumerate(("white", "red", "white", "blue", "red")):
            cyl(p[c], (x, d / 2 - 0.2 - 0.01 * k, 1.15), 0.62 - 0.12 * k, 0.04, sides=14, rot=("X", math.pi / 2))
        for s in (-1, 1):
            beam(p["wood_dk"], (x + s * 0.4, d / 2 - 0.2, 0.0), (x + s * 0.1, d / 2 - 0.2, 0.55), thick=0.06)
    box(p["wood"], (0, -d / 2 + 0.3, 0.7), (w - 1.0, 0.5, 0.1), bevel=0.0)  # balcão de tiro
    for x in (-2.8, 0.0, 2.8):
        box(p["wood_dk"], (x, -d / 2 + 0.3, 0.0), (0.12, 0.4, 0.72), bevel=0.0)
    sandbag_wall(p, (-w / 2 + 0.5, -d / 2 - 0.35), (-1.0, -d / 2 - 0.35), rows=2)
    sandbag_wall(p, (1.0, -d / 2 - 0.35), (w / 2 - 0.5, -d / 2 - 0.35), rows=2)
    box(p["red"], (w / 2 + 0.1, -d / 2 - 0.1, 2.5), (0.04, 0.6, 0.4), bevel=0.0)


def dummy(armor="small"):
    """Espantalho de treino: saco de palha amarrado num poste com travessa (braços), cabeça de saco com nó e o alvo
    no peito (olha para -x). Cada armadura do campo veste o mesmo boneco (DUMMY_DRESS); a Pequena (trn_dummy) fica
    só na palha, sem chapéu nem corpo de barril."""
    p = palette()
    dress, dx, hat = DUMMY_DRESS[armor]
    cyl(p["wood_dk"], (0, 0, 0), 0.55, 0.1, sides=9, top_radius=0.5)
    for i in range(5):  # feno no pé do poste
        a = i * math.tau / 5
        box(p["hay"] if i % 2 else p["hay_dk"], (math.cos(a) * 0.42, math.sin(a) * 0.42, 0.08), (0.3, 0.18, 0.14), bevel=0.0, taper=0.85, rot_z=a)
    cyl(p["wood"], (0, 0, 0.08), 0.07, 1.8 if hat else 2.0, sides=6)  # poste (com chapéu, acaba dentro dele)
    box(p["wood"], (0, 0, 1.4), (0.09, 1.5, 0.09), bevel=0.0)  # travessa dos braços
    for sy in (-1, 1):  # braços de palha pendurados na travessa
        beam(p["burlap"], (0, sy * 0.1, 1.44), (0, sy * 0.72, 1.36), thick=0.15)
        cone(p["hay"], (0, sy * 0.72, 1.3), 0.11, 0.2, sides=5, lean=(0.0, sy * 0.05))
    cyl(p["burlap"], (0, 0, 0.7), 0.27, 0.78, sides=8, top_radius=0.2)  # tronco: saco fino amarrado
    cyl(p["rust"], (0, 0, 0.68), 0.28, 0.05, sides=8)  # corda
    cyl(p["rust"], (0, 0, 1.2), 0.22, 0.05, sides=8)
    cyl(p["burlap"], (0, 0, 1.46), 0.14, 0.12, sides=7, top_radius=0.1)  # pescoço
    cyl(p["burlap"], (0, 0, 1.55), 0.2, 0.3, sides=8, top_radius=0.15)  # cabeça de saco
    if not hat:
        cone(p["hay"], (0, 0, 1.84), 0.11, 0.18, sides=5)  # nó no alto
    for sy in (-1, 1):  # olhos e boca costurados
        box(p["dark"], (-0.19, sy * 0.08, 1.7), (0.03, 0.06, 0.05), bevel=0.0)
    box(p["dark"], (-0.2, 0.0, 1.6), (0.03, 0.14, 0.025), bevel=0.0)
    for k, c in enumerate(("red", "white", "red", "white")):  # alvo no peito (olha para -x), à frente da roupa
        cyl(p[c], (-0.27 - 0.012 * k + dx, 0, 0.95), 0.27 - 0.06 * k, 0.03, sides=12, rot=("Y", math.pi / 2))
    cyl(p["blue"], (-0.3 + dx, 0, 0.95), 0.04, 0.02, sides=6, rot=("Y", math.pi / 2))
    dress(p)


def shoulder_pads(material, z):
    for sy in (-1, 1):  # ombreiras por cima da raiz dos braços
        box(material, (0, sy * 0.27, z), (0.32, 0.24, 0.12), bevel=0.02, taper=0.8)


def dress_medium(p):
    """Média: cota de malha até o pé do saco, cinto e ombreiras de couro e chapéu de ferro (cinza claro: não se
    confunde com as tábuas da Fortificada)."""
    leather, leather_dk, mail = mat("leather", 0x7A4A2A), mat("leather_dk", 0x4E2E1A), mat("mail", 0x9AA2AC)
    cyl(mail, (0, 0, 0.58), 0.32, 0.84, sides=10, top_radius=0.25)  # cota de malha
    cyl(leather_dk, (0, 0, 0.84), 0.31, 0.06, sides=10)  # cinto
    shoulder_pads(leather, 1.42)
    cyl(mail, (0, 0, 1.76), 0.22, 0.05, sides=10)  # aba do chapéu de ferro
    cyl(mail, (0, 0, 1.8), 0.17, 0.12, sides=8, top_radius=0.1)  # copa


def dress_large(p):
    """Grande: manta grossa acolchoada (corpo largo e pesado), costuras em rolo, gola e ombreiras de rolo."""
    quilt, quilt_lt = mat("quilt", 0x45506A), mat("quilt_lt", 0x63718E)
    cyl(quilt, (0, 0, 0.5), 0.46, 0.95, sides=10, top_radius=0.34)  # manta: 1,7x a largura do saco
    for z in (0.52, 1.24):  # rolos do acolchoado, fora da altura do alvo
        cyl(quilt_lt, (0, 0, z), 0.48 - 0.12 * (z - 0.5) / 0.95, 0.08, sides=10)
    cyl(quilt_lt, (0, 0, 1.4), 0.3, 0.12, sides=10, top_radius=0.22)  # gola
    for sy in (-1, 1):  # ombreiras de rolo (eixo em y, para fora)
        cyl(quilt_lt, (0, sy * 0.2, 1.36), 0.13, 0.26, sides=8, rot=("X", -sy * math.pi / 2))


def dress_fortified(p):
    """Fortificada: tábuas pregadas em volta do saco com cintas de ferro, pedras no pé e o pavês (escudo de
    muralha) fincado na frente, com o alvo pintado nele."""
    for i in range(8):
        a = (i + 0.5) * math.tau / 8
        box(p["plank" if i % 2 else "plank_dk"], (math.cos(a) * 0.3, math.sin(a) * 0.3, 0.6), (0.06, 0.24, 0.86), bevel=0.0, rot_z=a)
    for z in (0.72, 1.3):
        cyl(p["iron"], (0, 0, z), 0.37, 0.06, sides=8)
    for i, a in enumerate((-0.9, 0.0, 0.9)):  # pedras atrás do pé
        box(p["concrete" if i % 2 else "concrete_dk"], (math.cos(a) * 0.52, math.sin(a) * 0.52, 0.0), (0.26, 0.24, 0.22), bevel=0.03, rot_z=a)
    box(p["lime"], (-0.5, 0, 0.04), (0.08, 0.76, 1.2), bevel=0.02)  # pavês caiado
    box(p["slate"], (-0.5, 0, 0.0), (0.1, 0.8, 0.12), bevel=0.0)  # pé do pavês
    box(p["iron"], (-0.5, 0, 1.2), (0.1, 0.8, 0.06), bevel=0.0)  # borda de ferro
    for sy in (-1, 1):
        box(p["iron"], (-0.5, sy * 0.38, 0.04), (0.1, 0.05, 1.2), bevel=0.0)


def dress_hero(p):
    """Herói: capa púrpura nas costas, gola, ombreiras e cinto dourados e o elmo dourado alado (o ícone da
    armadura Herói)."""
    gold, gold_dk, cape = mat("gold", 0xD8A838), mat("gold_dk", 0xA67A22), mat("cape", 0x6B3A8E)
    ob = box(cape, (0.27, 0, 0.36), (0.05, 0.9, 1.1), bevel=0.0, taper=1.0, taper_y=0.55)
    for v in ob.data.vertices:  # a capa cai para trás: longe do saco embaixo
        v.co.x += 0.14 * (1.46 - v.co.z) / 1.1
    cyl(gold, (0, 0, 1.4), 0.24, 0.07, sides=10)  # gola
    shoulder_pads(gold, 1.42)
    cyl(gold_dk, (0, 0, 0.74), 0.29, 0.07, sides=10)  # cinto
    cyl(gold, (0, 0, 1.75), 0.19, 0.1, sides=10)  # aro do elmo (acima dos olhos)
    cyl(gold, (0, 0, 1.85), 0.185, 0.13, sides=10, top_radius=0.07)  # cúpula
    for sy in (-1, 1):  # asas brancas
        tri(p["white"], (-0.06, sy * 0.17, 1.8), (0.16, sy * 0.17, 1.82), (0.12, sy * 0.4, 2.06))
        tri(p["white"], (0.02, sy * 0.17, 1.82), (0.2, sy * 0.17, 1.86), (0.22, sy * 0.34, 1.98))


# Armadura -> (roupa, quanto o alvo sai para -x à frente dela, chapéu que esconde o topo do poste e o nó).
DUMMY_DRESS = {
    "small": (lambda p: None, 0.0, False),
    "medium": (dress_medium, -0.05, True),
    "large": (dress_large, -0.17, False),
    "fortified": (dress_fortified, -0.28, False),
    "hero": (dress_hero, -0.03, True),
}


# Centro do invólucro do balão: kAirDummyLift + 1.0 (3.0 u, src/render/TrainingDummy.cpp) ÷ 1.4 (escala do jogo).
AIR_LIFT = (2.0 + 1.0) / 1.4


def envelope(p, center, r, lon=20, tilt=math.radians(25)):
    """Invólucro do balão em gota, com o alvo pintado na coroa. A malha é uma esfera cujo polo (o miolo do alvo)
    aponta para cima, inclinado `tilt` para -x (o azul): os anéis saem como círculos limpos e os gomos convergem
    na coroa. Depois o fundo afina até a boca. Um mesh por cor."""
    half = [0.0, 0.2, 0.42, 0.66, 0.86, 1.1, 1.34, math.pi / 2]
    lats = half + [math.pi - a for a in reversed(half[:-1])]
    rings = ("red", "white", "red", "white")  # do miolo para fora
    cb, sb = math.cos(math.pi / 2 - tilt), math.sin(math.pi / 2 - tilt)

    def at(phi, psi):
        x, y, z = -math.cos(phi) * r, math.sin(phi) * math.cos(psi) * r, math.sin(phi) * math.sin(psi) * r
        x, z = x * cb + z * sb, -x * sb + z * cb  # polo -x -> coroa
        t = max(0.0, (-z / r - 0.15) / 0.85)  # só a metade de baixo: a gota afina para a boca
        s = 1.0 - 0.6 * t ** 1.4
        return Vector((x * s, y * s, z * (1.12 + 0.3 * t)))

    polys = {}
    n = len(lats) - 1
    for j in range(n):
        for i in range(lon):
            a0, a1 = i * math.tau / lon, (i + 1) * math.tau / lon
            key = rings[j] if j < len(rings) else ("balloon" if i % 2 else "balloon_dk")
            q = [at(lats[j], a0), at(lats[j + 1], a0), at(lats[j + 1], a1), at(lats[j], a1)]
            polys.setdefault(key, []).append([v for k, v in enumerate(q) if (v - q[k - 1]).length > 1e-6])
    c = Vector(center)
    for key, faces in polys.items():
        bm = bmesh.new()
        for poly in faces:
            f = bm.faces.new([bm.verts.new(v + c) for v in poly])
            f.normal_update()
            if f.normal.dot(sum(poly, Vector()) / len(poly)) < 0.0:
                f.normal_flip()
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        _finish(bm, "envelope", p[key])


def air_dummy():
    """Balão cativo (alvo aéreo): invólucro de lona com o alvo pintado na coroa e o cesto de vime nas cordas. Só a
    parte que flutua: o jogo sobe e desce o modelo e desenha no chão a sombra, a estaca e o cabo até o fundo do
    cesto (src/render/TrainingDummy.cpp). O invólucro fica em AIR_LIFT."""
    p = palette()
    r = 0.5
    mouth = AIR_LIFT - 1.42 * r
    envelope(p, (0, 0, AIR_LIFT), r)
    cyl(p["canvas_sh"], (0, 0, mouth - 0.06), 0.05, 0.1, sides=6)  # boca do invólucro
    rim = AIR_LIFT - 0.95
    for sx in (-1, 1):  # cordas do invólucro ao cesto
        for sy in (-1, 1):
            beam(p["rust"], (sx * 0.13, sy * 0.13, rim), (sx * 0.27, sy * 0.27, AIR_LIFT - 0.2), thick=0.018)
    base = rim - 0.2
    box(p["wood_lt"], (0, 0, base), (0.27, 0.27, 0.2), bevel=0.02, taper=1.1)  # cesto de vime
    box(p["wood_dk"], (0, 0, rim - 0.03), (0.32, 0.32, 0.04), bevel=0.0)  # borda do cesto
    for sy in (-1, 1):  # lastro: sacos de areia pendurados
        box(p["sack"], (0, sy * 0.17, base + 0.03), (0.09, 0.05, 0.1), bevel=0.01)
    # Armadura Pequena (a do alvo aéreo): o invólucro veste o espantalho, com a corda na cintura e os braços de
    # palha para os lados (é o que a câmera da partida vê, de cima)...
    cyl(p["rust"], (0, 0, AIR_LIFT - 0.03), 0.51, 0.06, sides=20)
    for sy in (-1, 1):
        beam(p["burlap"], (0, sy * 0.4, AIR_LIFT), (0, sy * 0.84, AIR_LIFT - 0.1), thick=0.13)
        cone(p["hay"], (0, sy * 0.84, AIR_LIFT - 0.2), 0.09, 0.17, sides=5)
    # ...e leva um boneco de palha no cesto, cabeça acima da borda e os braços por cima dela, sob a boca do
    # invólucro.
    cyl(p["burlap"], (0, 0, base + 0.04), 0.09, rim - base + 0.02, sides=7, top_radius=0.08)  # tronco
    cyl(p["burlap"], (0, 0, rim + 0.03), 0.095, 0.12, sides=7, top_radius=0.07)  # cabeça de saco
    cone(p["hay"], (0, 0, rim + 0.14), 0.05, 0.07, sides=5)  # nó
    for sy in (-1, 1):
        box(p["dark"], (-0.085, sy * 0.035, rim + 0.09), (0.02, 0.03, 0.03), bevel=0.0)  # olhos costurados
        beam(p["burlap"], (0, sy * 0.05, rim + 0.02), (-0.02, sy * 0.2, rim + 0.04), thick=0.06)  # braço na borda
        cone(p["hay"], (-0.02, sy * 0.2, rim - 0.06), 0.04, 0.09, sides=5)  # mão de palha para fora


def duckboard():
    """Passadiço de pranchas (estrado) sobre a lama: duas longarinas e tábuas cruzadas."""
    p = palette()
    for i in range(14):
        box(p["plank"] if i % 3 else p["plank_dk"], (-3.1 + i * 0.48, 0, 0.0), (0.4, 1.0, 0.07), bevel=0.0, rot_z=0.02 * ((i % 3) - 1))
    for sy in (-0.38, 0.38):
        box(p["wood_dk"], (0, sy, 0.0), (6.8, 0.1, 0.05), bevel=0.0)


def sandpile():
    """Pilha de sacos de areia com pá fincada e um barril: canto de obra."""
    p = palette()
    sandbag_wall(p, (-1.0, 0.0), (1.0, 0.0), rows=3)
    sandbag_wall(p, (-0.5, 0.4), (0.5, 0.4), rows=2)
    cyl(p["wood"], (1.5, 0.2, 0.0), 0.3, 0.7, sides=8)
    cyl(p["iron"], (1.5, 0.2, 0.2), 0.32, 0.05, sides=8)
    cyl(p["iron"], (1.5, 0.2, 0.5), 0.32, 0.05, sides=8)
    beam(p["wood"], (-1.3, 0.3, 0.0), (-1.2, 0.2, 0.9), thick=0.05)
    box(p["steel"], (-1.2, 0.2, 0.85), (0.22, 0.04, 0.26), bevel=0.0)


def target_stand():
    """Alvo redondo em tripé de madeira (campo de instrução)."""
    p = palette()
    for a in (0.0, 2.1, 4.2):
        beam(p["wood_dk"], (math.cos(a) * 0.5, math.sin(a) * 0.5, 0.0), (0.0, 0.0, 1.0), thick=0.07)
    for k, c in enumerate(("white", "red", "white", "blue", "red")):
        cyl(p[c], (0, -0.1 - 0.012 * k, 0.65), 0.52 - 0.1 * k, 0.04, sides=14, rot=("X", math.pi / 2))
    box(p["wood"], (0, 0.08, 0.2), (0.1, 0.1, 1.1), bevel=0.0)


def flagline():
    """Varal de bandeirolas entre dois mastros: o campo de parada."""
    p = palette()
    span = 6.4
    for s in (-1, 1):
        cyl(p["wood_dk"], (s * span / 2, 0, 0), 0.08, 3.4, sides=6)
        cyl(p["iron"], (s * span / 2, 0, 3.36), 0.1, 0.08, sides=6)
    prev = Vector((-span / 2, 0.0, 3.3))
    cols = ("red", "white", "blue")
    for i in range(1, 25):
        t = i / 24
        pt = Vector((-span / 2 + span * t, 0.0, 3.3 - 0.55 * math.sin(math.pi * t)))
        beam(p["iron"], prev, pt, thick=0.025)
        if i % 3 == 0:
            tri(p[cols[(i // 3) % 3]], (pt.x - 0.3, 0, pt.z - 0.03), (pt.x, 0, pt.z - 0.03), (pt.x - 0.15, 0, pt.z - 0.5))
        prev = pt


def cloth_quad(material, a, b, c, d):
    """Quadrilátero de pano (duas faces, dois triângulos cada lado)."""
    tri(material, a, b, c)
    tri(material, a, c, d)


def team_flag(team):
    """Bandeira de time atrás do castelo: mastro de madeira com pomo de ferro, pano ondulado na cor do time com
    faixa branca no meio e dois sacos de areia no pé. O pano sai do mastro para +x (leste): de frente para a câmera
    da partida, que olha de sul; o do Kenney saía para o norte e a câmera só via o fio do pano."""
    p = palette()
    pole_h, z0, z1, length = 2.77, 1.92, 2.68, 1.36
    cyl(p["wood_dk"], (0, 0, -0.05), 0.055, pole_h - 0.05, sides=6, top_radius=0.04)
    cyl(p["iron"], (0, 0, pole_h - 0.06), 0.07, 0.07, sides=6, top_radius=0.02)
    for i, (dx, dy, rot) in enumerate(((0.14, -0.1, 0.4), (-0.15, 0.06, -0.5))):
        sandbag(p, (dx, dy, 0.0), rot=rot, size=(0.34, 0.22, 0.13), tone=i)
    cols, rows = 4, (z0, z0 + 0.3, z0 + 0.46, z1)
    tones = (p[team], p["white"], p[team])

    def point(i, z):
        x = 0.06 + length * i / cols
        return (x, 0.09 * math.sin(i * 1.7) * i / cols, z - 0.05 * i / cols)

    for i in range(cols):
        for r in range(3):
            cloth_quad(tones[r], point(i, rows[r]), point(i + 1, rows[r]), point(i + 1, rows[r + 1]), point(i, rows[r + 1]))


def climbwall():
    """Muro de escalada de pranchas com degraus de apoio e plataforma traseira (pista de obstáculos)."""
    p = palette()
    w = 3.2
    for i in range(8):
        box(p["plank"] if i % 2 else p["plank_dk"], (-w / 2 + (i + 0.5) * w / 8, 0, 0.0), (w / 8 * 1.02, 0.16, 2.3), bevel=0.0)
    for x in (-w / 2, 0.0, w / 2):
        box(p["wood_dk"], (x, 0.0, 0.0), (0.2, 0.28, 2.5), bevel=0.02)
    box(p["wood_dk"], (0, 0, 2.3), (w + 0.2, 0.3, 0.14), bevel=0.0)
    for z in (0.5, 0.95, 1.4):
        box(p["wood_lt"], (0, -0.14, z), (w - 0.3, 0.1, 0.07), bevel=0.0)
    for s in (-1, 1):
        beam(p["wood"], (s * (w / 2 - 0.1), 0.5, 0.0), (s * (w / 2 - 0.1), 0.0, 2.0), thick=0.1)
    box(p["plank_dk"], (0, 0.9, 0.0), (w, 1.0, 0.3), bevel=0.0)
    beam(p["rust"], (-0.7, -0.05, 2.28), (-0.7, -0.6, 1.0), thick=0.035)
    beam(p["rust"], (0.7, -0.05, 2.28), (0.7, -0.6, 1.0), thick=0.035)


def hurdle():
    """Barreira baixa de toras sobre cavaletes e uma trave de equilíbrio: pista de obstáculos."""
    p = palette()
    for x in (-1.4, 1.4):
        for dx, dy in ((-0.3, -0.2), (0.3, -0.2), (-0.3, 0.2), (0.3, 0.2)):
            beam(p["wood_dk"], (x + dx, dy, 0.0), (x, 0.0, 0.8), thick=0.1)
    cyl(p["wood"], (-1.7, 0.0, 0.8), 0.14, 3.4, sides=8, rot=("Y", math.pi / 2))
    cyl(p["wood_lt"], (-1.7, -0.9, 0.38), 0.12, 3.4, sides=8, rot=("Y", math.pi / 2))
    for x in (-1.2, 0.0, 1.2):
        box(p["wood_dk"], (x, -0.9, 0.0), (0.16, 0.2, 0.3), bevel=0.0)


def pine(h, lean, tiers):
    p = palette()
    cyl(p["bark"], (0, 0, 0), 0.12, h * 0.45, sides=6, top_radius=0.07)
    for i in range(tiers):
        t = i / tiers
        r = (0.95 - 0.7 * t) * h * 0.2
        z = h * 0.2 + t * h * 0.7
        cone(p[("pine_dk", "pine", "pine_lt")[i % 3]], (lean[0] * t, lean[1] * t, z), r, h * 0.28, sides=7, lean=(lean[0] * 0.02, lean[1] * 0.02))
    cone(p["pine_lt"], (lean[0], lean[1], h * 0.86), 0.12, h * 0.16, sides=6)


MODELS = {
    "trn_bunker": bunker, "trn_trench": trench, "trn_shoothouse": shoothouse, "trn_brickhouse": brickhouse,
    "trn_barracks": barracks, "trn_tent_a": lambda: tent("blue"), "trn_tent_b": lambda: tent("red"),
    "trn_rail": rail_zigzag, "trn_shed": shed, "trn_hay": hay_stack, "trn_range": range_stand, "trn_dummy": dummy, "trn_air_dummy": air_dummy,
    "trn_dummy_medium": lambda: dummy("medium"), "trn_dummy_large": lambda: dummy("large"),
    "trn_dummy_fortified": lambda: dummy("fortified"), "trn_dummy_hero": lambda: dummy("hero"),
    "trn_target": target_stand, "trn_duckboard": duckboard, "trn_sandpile": sandpile, "trn_flagline": flagline, "trn_climbwall": climbwall, "trn_hurdle": hurdle,
    "trn_pine_a": lambda: pine(3.4, (0.05, 0.0), 4), "trn_pine_b": lambda: pine(4.6, (-0.06, 0.04), 5),
    "trn_flag_blue": lambda: team_flag("blue"), "trn_flag_red": lambda: team_flag("red"),
}

# ---------------------------------------------------------------------------------------------------------
# Exportação (um mesh por cor, sombreado chapado) e prévia
# ---------------------------------------------------------------------------------------------------------


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    _objs.clear()


def bake():
    obs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    bpy.ops.object.select_all(action="DESELECT")
    for o in obs:
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
    bpy.ops.object.convert(target="MESH")
    by_mat = {}
    for o in obs:
        for poly in o.data.polygons:
            poly.use_smooth = False
        by_mat.setdefault(o.data.materials[0].name, []).append(o)
    for name, group in by_mat.items():
        bpy.ops.object.select_all(action="DESELECT")
        for o in group:
            o.select_set(True)
        bpy.context.view_layer.objects.active = group[0]
        if len(group) > 1:
            bpy.ops.object.join()
        bpy.context.view_layer.objects.active.name = name


def stats():
    tris = sum(len(p.vertices) - 2 for o in bpy.context.scene.objects if o.type == "MESH" for p in o.data.polygons)
    lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
    for o in bpy.context.scene.objects:
        if o.type == "MESH":
            for v in o.data.vertices:
                lo, hi = Vector(map(min, lo, v.co)), Vector(map(max, hi, v.co))
    return tris, lo, hi


def render(path, yaw_deg, span, top, tilt_deg=52.0):
    scene = bpy.context.scene
    extra = []
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=14.0)
    extra.append(_finish(bm, "ground", mat("ground", 0x6B7A45)))
    cam_data = bpy.data.cameras.new("cam")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = span * 1.4
    cam = bpy.data.objects.new("cam", cam_data)
    scene.collection.objects.link(cam)
    tilt, yaw = math.radians(tilt_deg), math.radians(yaw_deg)
    target = Vector((0, 0, top / 2))
    cam.location = target + Vector((math.cos(yaw) * math.cos(tilt), math.sin(yaw) * math.cos(tilt), math.sin(tilt))) * 30
    cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam
    sun_data = bpy.data.lights.new("sun", "SUN")
    sun_data.energy = 3.2
    sun_data.color = (1.0, 0.9, 0.75)
    sun = bpy.data.objects.new("sun", sun_data)
    sun.rotation_euler = (math.radians(58), 0, math.radians(yaw_deg + 55))
    scene.collection.objects.link(sun)
    world = bpy.data.worlds.new("w")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.44, 0.52, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.75
    scene.world = world
    for engine in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            scene.render.engine = engine
            break
        except TypeError:
            continue
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x, scene.render.resolution_y = 900, 700
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    for o in (*extra, cam, sun):
        bpy.data.objects.remove(o)


def build(name, out_dir, render_dir):
    reset()
    MODELS[name]()
    bake()
    tris, lo, hi = stats()
    print(f"MODEL {name}: tris={tris} min=({lo.x:.2f},{lo.y:.2f},{lo.z:.2f}) max=({hi.x:.2f},{hi.y:.2f},{hi.z:.2f})")
    if render_dir:
        os.makedirs(render_dir, exist_ok=True)
        span = max(hi.x - lo.x, hi.y - lo.y, hi.z - lo.z, 0.5)
        for tag, yaw in (("front", -60.0), ("game", -90.0)):
            render(os.path.join(render_dir, f"{name}_{tag}.png"), yaw, span, hi.z)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        bpy.ops.object.select_all(action="SELECT")
        bpy.ops.export_scene.gltf(filepath=os.path.join(out_dir, f"{name}.glb"), export_format="GLB", use_selection=True, export_yup=True, export_apply=True)


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["all"]
    names = list(MODELS) if args[0] == "all" else [args[0]]
    out_dir = game_paths.out_arg(args, "--out", "scenery", "training")
    render_dir = args[args.index("--render") + 1] if "--render" in args else ""
    for name in names:
        build(name, out_dir, render_dir)


if __name__ == "__main__":
    main()
