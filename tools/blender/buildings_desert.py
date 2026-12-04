"""Prédios da raça Desert modelados por script (redesenho de reports/design/race-desert.md): um GLB por prédio.

Uso:
    blender -b --factory-startup --python tools/blender/buildings_desert.py -- <id|all> [--out DIR] [--render DIR]

O Poço a Céu Aberto: 1859 apodrecendo à luz do dia. Cunha larga de areia cozida e lona crua cortada por UM mastro
fino (torre de perfuração, chaminé, cano, biruta); a lama de piche engole a base. Todo prédio mostra um circuito de
fluido (jarra, mangueira, calha, poço) e esconde a boca atrás de lona, ferro ou válvula. Um só acento saturado, a
Chama de Poço, em cada prédio. Sem verde, sem latão, sem brilho. Pegada ~3,5 x 3,5 centrada na origem, a porta
virada para +x; o jogo normaliza o tamanho, põe o prédio no plinto do time e desenha a bandeira.
"""

import itertools
import math
import os
import sys

import bmesh
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game_paths  # noqa: E402
import map_castles as kit
from map_castles import beam, box, cyl, dome, mat, prism, ring
from map_scenery import wire_coil


def pal():
    """Paleta do doc com o valor suspenso: a luz do jogo escurece, então paredes médias-claras e topos claros."""
    return {
        "sand": mat("baked_sand", 0xDDBE84),
        "sand_lt": mat("sand_light", 0xEBD6A4),
        "sand_dk": mat("sand_dark", 0xB89862),
        "canvas": mat("raw_canvas", 0xD2C4A6),
        "canvas_dk": mat("canvas_dark", 0xA39577),
        "palm": mat("date_palm", 0x9A805B),
        "palm_dk": mat("date_palm_dark", 0x6F5C42),
        "iron": mat("tower_iron", 0x8A877E),
        "iron_dk": mat("tower_iron_dark", 0x57544C),
        "pitch": mat("well_pitch", 0x27221B),
        "mud": mat("pitch_mud", 0x7E6B4E),
        "flame": mat("well_flame", 0xE0602F, emit=3.0),
    }


# ---------------------------------------------------------------------------------------------------------
# Peças da raça
# ---------------------------------------------------------------------------------------------------------


def pad(p, size=(3.5, 3.5)):
    """Chão do posto, do tamanho do conteúdo: laje sobrando encolhe o prédio na tela."""
    box("pad", p["mud"], (0, 0, 0), (size[0], size[1], 0.1), bevel=0.03)


def dust(p, size, h=0.3, taper=0.85, center=(0.0, 0.0)):
    """Poeira de duna até o joelho: a base larga em que o prédio está enterrado."""
    box("dust", p["sand_dk"], (center[0], center[1], 0.1), (size[0], size[1], h), bevel=0.06, taper=taper, taper_y=taper)


def plate(name, material, a, b, width, thick, hint=(1.0, 0.0, 0.0)):
    """Placa achatada de a até b: largura no plano, espessura ao longo de `hint` (a normal da face)."""
    a, b = Vector(a), Vector(b)
    axis = b - a
    length = axis.length
    axis.normalize()
    h = Vector(hint)
    y = (h - axis * h.dot(axis)).normalized()
    x = y.cross(axis)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= width
        v.co.y *= thick
        v.co.z = (v.co.z + 0.5) * length
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix((x, y, axis)).transposed())
    bmesh.ops.translate(bm, verts=bm.verts, vec=a)
    return kit._finish(bm, name, material)


def jar(p, pos, r=0.15, h=0.32):
    """Jarra de piche com cinta de lona e tampa de ferro: o circuito de fluido em miniatura."""
    x, y, z = pos
    cyl("jar", p["pitch"], (x, y, z), r, h, sides=8, top_radius=r * 0.8, bevel=0.0)
    ring("jar_strap", p["canvas_dk"], (x, y, z + h * 0.5), r * 0.88, 0.06, thick=0.03, sides=8)
    cyl("jar_lid", p["iron"], (x, y, z + h), r * 0.55, 0.05, sides=8, bevel=0.0)


def hose(p, pts, thick=0.06):
    for a, b in itertools.pairwise(pts):
        beam("hose", p["pitch"], a, b, thick=thick)


def sump(p, pos, r=0.4):
    """Poço de piche raso, com a borda de areia."""
    x, y, z = pos
    cyl("sump_rim", p["sand_dk"], (x, y, z), r + 0.1, 0.05, sides=10, bevel=0.0)
    cyl("sump", p["pitch"], (x, y, z), r, 0.07, sides=10, bevel=0.0)


def drum(p, pos, tone="iron", h=0.5, r=0.22):
    """Tambor de trilho-tanque: o ferro cintado de sempre."""
    x, y, z = pos
    cyl("drum", p[tone], (x, y, z), r, h, sides=8, bevel=0.0)
    for f in (0.25, 0.7):
        ring("drum_band", p["iron_dk"], (x, y, z + h * f), r, 0.05, thick=0.02, sides=8)


def lying_drum(p, pos, length=0.8, r=0.24, tone="iron"):
    """Tambor deitado ao longo de x, a partir de pos (centro do eixo)."""
    x, y, z = pos
    cyl("drum", p[tone], (x, y, z), r, length, sides=8, bevel=0.0, rot=("Y", math.radians(90)))
    for f in (0.2, 0.75):
        cyl("drum_band", p["iron_dk"], (x + length * f, y, z), r + 0.025, 0.07, sides=8, bevel=0.0, rot=("Y", math.radians(90)))


def flame_lamp(p, pos, size=0.25, post=0.0):
    """A Chama de Poço: o único acento saturado. post > 0 põe a lâmpada num poste de palmeira."""
    x, y, z = pos
    if post > 0.0:
        box("lamp_post", p["palm_dk"], (x, y, z), (0.07, 0.07, post), bevel=0.0)
        z += post
    box("lamp_base", p["iron_dk"], (x, y, z), (0.2, 0.2, 0.05), bevel=0.0)
    kit.flame(p["flame"], p["flame"], (x, y, z + 0.05), size)


def grate(p, x, half_w, z0, z1, cy=0.0, bars=6):
    """Grade de ferro sobre a boca (virada para +x)."""
    for i in range(bars):
        y = cy - half_w + 2 * half_w * i / (bars - 1)
        box("grate_bar", p["iron_dk"], (x, y, z0), (0.05, 0.05, z1 - z0), bevel=0.0)
    for z in (z0, z1 - 0.06):
        box("grate_rail", p["iron_dk"], (x, cy, z), (0.07, 2 * half_w + 0.06, 0.06), bevel=0.0)


def curtain(p, x, cy, half_w, z_top, drop, n=5, tone="canvas"):
    """Cortina de lona em tiras de comprimentos desiguais, presa a uma vara de palmeira."""
    w = 2 * half_w / n
    for i in range(n):
        d = drop * (0.78 + 0.22 * ((i * 7) % 3) / 2)
        box("curtain", p[tone], (x, cy - half_w + w * (i + 0.5), z_top - d), (0.05, w * 0.92, d), bevel=0.0)
    box("curtain_rod", p["palm_dk"], (x, cy, z_top), (0.08, 2 * half_w + 0.1, 0.07), bevel=0.0)


def valve_wheel(p, pos, r=0.3, flat=False, tone="iron_dk"):
    """Volante de válvula: aro de 8 vigas, dois raios e cubo. flat deita o volante (visto de cima)."""
    x, y, z = pos

    def at(a, rad):
        if flat:
            return (x + rad * math.cos(a), y + rad * math.sin(a), z)
        return (x, y + rad * math.cos(a), z + rad * math.sin(a))

    for i in range(8):
        beam("wheel_rim", p[tone], at(i * math.tau / 8, r), at((i + 1) * math.tau / 8, r), thick=0.06)
    for a in (0.0, math.pi / 2):
        beam("wheel_spoke", p[tone], at(a, r), at(a + math.pi, r), thick=0.05)
    box("wheel_hub", p["iron"], (x, y, z - 0.05), (0.12, 0.12, 0.1), bevel=0.0)


def lying_reel(p, pos, r=0.45, length=1.0, tone="iron_dk"):
    """Carretel de arame deitado ao longo de y, a partir de pos: núcleo de arame e dois flanges."""
    x, y, z = pos
    cyl("reel_wire", p["iron"], (x, y, z), r * 0.8, length, sides=10, bevel=0.0, rot=("X", math.radians(-90)))
    for off in (0.0, length - 0.06):
        cyl("reel_flange", p[tone], (x, y + off, z), r, 0.06, sides=10, bevel=0.0, rot=("X", math.radians(-90)))


def tripod(p, base, apex, spread, tone="palm"):
    """Tripé de derrick de palmeira: três pernas de pontos no chão ao redor de base até o ápice."""
    for i in range(3):
        a = math.radians(90 + i * 120)
        beam("tripod_leg", p[tone], (base[0] + spread * math.cos(a), base[1] + spread * math.sin(a), base[2]), apex, thick=0.12)
    for z in (0.35, 0.65):
        pts = []
        for i in range(3):
            a = math.radians(90 + i * 120)
            f = 1 - z * (apex[2] - base[2]) / (apex[2] - base[2])
            pts.append((base[0] + spread * f * math.cos(a), base[1] + spread * f * math.sin(a), base[2] + z * (apex[2] - base[2])))
        for i in range(3):
            beam("tripod_tie", p["palm_dk"], pts[i], pts[(i + 1) % 3], thick=0.06)


# ---------------------------------------------------------------------------------------------------------
# Tenda -> Cabana de fogo (gnolls)
# ---------------------------------------------------------------------------------------------------------


def tent_body(p):
    """Tenda de lona em A com a cumeeira ao longo de x, a porta (triângulo de piche) na empena +x, e o fecho cosido."""
    prism("tent", p["canvas"], (-0.25, 0, 0.1), (2.7, 2.9, 1.6), ridge=0.5, rot_z=math.radians(90), bevel=0.03)
    prism("tent_hem", p["canvas_dk"], (-0.25, 0, 0.1), (2.78, 0.3, 0.22), ridge=0.5, rot_z=math.radians(90), bevel=0.0)
    prism("tent_door", p["pitch"], (1.22, 0, 0.1), (0.95, 0.06, 1.0), ridge=0.5, rot_z=math.radians(90), bevel=0.0)


def jar_rack(p, y=-1.5):
    """Estante de jarras de ombro: duas prateleiras de palmeira com jarras de piche."""
    for x in (-0.95, 0.35):
        box("rack_post", p["palm_dk"], (x, y, 0.1), (0.08, 0.08, 0.85), bevel=0.0)
    box("rack_shelf", p["palm"], (-0.3, y, 0.5), (1.5, 0.34, 0.06), bevel=0.0)
    for i in range(4):
        jar(p, (-0.85 + i * 0.35, y, 0.56), r=0.12, h=0.28)


def g_n02p_gnoll_tent():
    """Tenda larga de lona sobre um tripé de derrick de palmeira: o mastro único é o ápice do tripé, com cabo de ferro."""
    p = pal()
    pad(p)
    tent_body(p)
    tripod(p, (-0.3, 0, 0.1), (-0.3, 0, 3.0), 1.6)
    beam("mast_tip", p["iron_dk"], (-0.3, 0, 3.0), (-0.3, 0, 3.55), thick=0.07)
    beam("cable", p["iron"], (-0.3, 0, 3.0), (1.55, 1.15, 0.12), thick=0.035)
    jar_rack(p)
    sump(p, (1.5, -0.95, 0.1), r=0.3)
    hose(p, [(0.3, -1.4, 0.55), (0.8, -1.5, 0.2), (1.5, -1.2, 0.18), (1.5, -1.0, 0.18)])
    flame_lamp(p, (1.55, 0.7, 0.1), size=0.2, post=0.55)
    for s in (-1, 1):
        box("door_flap", p["canvas_dk"], (1.3, s * 0.34, 0.1), (0.05, 0.36, 0.78), bevel=0.0)


def g_n02n_fire_gnoll_hut():
    """A tenda do gnoll de fogo: a mesma tenda em A, maior e mais alta, de couro chamuscado (quase preto) cortado por
    três faixas cor de brasa; a chaminé de tocha alta no fundo com a chama na ponta, braseiro aceso na porta e a calha
    de imersão. Lê como a versão queimada e rica da tenda clara (n02P)."""
    p = pal()
    hide = mat("scorched_hide", 0x4A3B30)
    hide_dk = mat("scorched_hide_dark", 0x2F2620)
    ember = mat("ember_cloth", 0xC8531F)
    pad(p)
    prism("tent", hide, (-0.25, 0, 0.1), (3.2, 3.0, 2.25), ridge=0.5, rot_z=math.radians(90), bevel=0.03)
    prism("tent_hem", hide_dk, (-0.25, 0, 0.1), (3.28, 0.3, 0.26), ridge=0.5, rot_z=math.radians(90), bevel=0.0)
    for x in (-1.25, -0.25, 0.75):          # faixas de brasa de cumeeira a barra: o bloco de cor da cabana
        prism("ember_band", ember, (x, 0, 0.1), (3.3, 0.24, 2.32), ridge=0.5, rot_z=math.radians(90), bevel=0.0)
    prism("tent_door", p["pitch"], (1.27, 0, 0.1), (1.15, 0.06, 1.25), ridge=0.5, rot_z=math.radians(90), bevel=0.0)
    cyl("flare_base", p["iron_dk"], (-1.0, 0, 0.1), 0.26, 0.2, sides=8, bevel=0.0)
    cyl("flare", p["iron"], (-1.0, 0, 0.3), 0.14, 3.2, sides=8, bevel=0.0)
    for z in (2.6, 3.0):
        ring("flare_band", p["iron_dk"], (-1.0, 0, z), 0.14, 0.08, thick=0.03, sides=8)
    kit.flame(p["flame"], p["flame"], (-1.0, 0, 3.5), 0.38)
    for sy in (-1, 1):
        beam("flare_stay", p["palm_dk"], (-1.0, sy * 0.1, 3.0), (-0.3, sy * 1.66, 0.12), thick=0.06)
    # Braseiro aceso à porta: anel de pedra, grelha de ferro e a chama.
    cyl("brazier_ring", p["sand_dk"], (1.4, 0.95, 0.1), 0.32, 0.18, sides=8, bevel=0.0)
    cyl("brazier_coal", hide_dk, (1.4, 0.95, 0.28), 0.24, 0.03, sides=8, bevel=0.0)
    kit.flame(p["flame"], p["flame"], (1.4, 0.95, 0.31), 0.3)
    box("dip_trough", p["palm"], (1.5, -0.75, 0.1), (0.45, 0.95, 0.3), bevel=0.02)
    box("dip_pitch", p["pitch"], (1.5, -0.75, 0.38), (0.34, 0.8, 0.03), bevel=0.0)
    for x in (1.35, 1.62):
        jar(p, (x, -1.5, 0.1), r=0.12, h=0.28)
    hose(p, [(1.3, -0.75, 0.42), (1.3, -1.2, 0.3), (1.35, -1.5, 0.4)])


# ---------------------------------------------------------------------------------------------------------
# Ninhos das harpias: n02Q -> n03B | n031
# ---------------------------------------------------------------------------------------------------------


def nest_bowl(p, center, r_top, r_bot, z0, h, n=12, tone="palm", gap=True, stick=0.1, wire=0.05):
    """Tigela de gravetos e arame: n varas do aro de baixo ao de cima, duas cintas de arame, e fundo de lona com poço."""
    cx, cy = center
    for i in range(n):
        a = i * math.tau / n
        if gap and i == 0:
            continue
        b0 = (cx + r_bot * math.cos(a), cy + r_bot * math.sin(a), z0)
        b1 = (cx + r_top * math.cos(a + 0.12), cy + r_top * math.sin(a + 0.12), z0 + h)
        beam("nest_stick", p[tone], b0, b1, thick=stick)
    for f, tn in ((0.45, "iron_dk"), (1.0, "iron")):
        r = r_bot + (r_top - r_bot) * f
        z = z0 + h * f
        for i in range(n):
            if gap and i == 0:
                continue
            a0, a1 = i * math.tau / n + 0.12 * f, (i + 1) * math.tau / n + 0.12 * f
            beam("nest_wire", p[tn], (cx + r * math.cos(a0), cy + r * math.sin(a0), z), (cx + r * math.cos(a1), cy + r * math.sin(a1), z), thick=wire)
    cyl("nest_floor", p["canvas_dk"], (cx, cy, z0), r_bot, 0.08, sides=n, bevel=0.0)
    cyl("nest_lining", p["canvas"], (cx, cy, z0 + 0.05), r_bot * 0.82, 0.05, sides=n, bevel=0.0)


def wire_veil(p, x, cy, half_w, z0, z1, n=6):
    """Véu de arame pendurado sobre a boca do ninho."""
    for i in range(n):
        y = cy - half_w + 2 * half_w * i / (n - 1)
        box("veil_bar", p["iron_dk"], (x, y, z0), (0.04, 0.04, z1 - z0), bevel=0.0)
    box("veil_top", p["iron"], (x, cy, z1), (0.06, 2 * half_w + 0.08, 0.06), bevel=0.0)
    box("veil_rag", p["canvas_dk"], (x + 0.02, cy, z1 - 0.3), (0.04, half_w * 1.2, 0.3), bevel=0.0)


def g_n02q_harpy_nest():
    """Anel baixo de gravetos e arame pendurado num único espeto torto de derrick; farrapo de chama na ponta."""
    p = pal()
    pad(p)
    dust(p, (3.2, 3.2), h=0.32, taper=0.88)
    nest_bowl(p, (0.15, 0), 1.45, 1.0, 0.34, 0.7)
    sump(p, (0.15, 0, 0.4), r=0.35)
    veil_x = 0.15 + 1.45 * math.cos(0.12) * 0.98
    wire_veil(p, veil_x, 0.0, 0.5, 0.42, 1.0)
    # O espeto torto: três lances, o último dobrando para fora, com a jarra pendurada.
    pts = [(-1.05, -1.0, 0.25), (-0.95, -0.7, 1.4), (-0.5, -0.2, 2.5), (-0.3, 0.0, 3.4)]
    for a, b in itertools.pairwise(pts):
        beam("spar", p["palm_dk"], a, b, thick=0.14)
    beam("spar_arm", p["palm"], pts[2], (0.25, -0.05, 2.7), thick=0.09)
    beam("rope", p["canvas_dk"], (0.25, -0.05, 2.7), (0.25, -0.05, 2.2), thick=0.03)
    jar(p, (0.25, -0.05, 1.95), r=0.14, h=0.26)
    box("rag", p["flame"], (-0.3, 0.0, 3.2), (0.5, 0.05, 0.22), bevel=0.0, rot_z=0.4, taper=0.5)
    for a in (2.3, 3.4, 4.5):
        jar(p, (0.15 + 1.2 * math.cos(a) * 1.02, 1.2 * math.sin(a) * 1.02, 0.32), r=0.13, h=0.28)
    for a in (1.0, 1.9):
        box("theft", p["canvas"], (0.15 + 1.3 * math.cos(a), 1.3 * math.sin(a), 0.92), (0.3, 0.3, 0.05), bevel=0.0, rot_z=a)


def g_n03b_harpy_witch_nest():
    """Taça estreita de arame sobre pernas de ferro, sob UM poste alto com a lâmpada de piche; garrafas em tipoias."""
    p = pal()
    pad(p)
    dust(p, (3.0, 3.0), h=0.3, taper=0.88)
    for i in range(3):
        a = math.radians(30 + i * 120)
        beam("bowl_leg", p["iron_dk"], (0.1 + 1.05 * math.cos(a), 1.05 * math.sin(a), 0.2), (0.1 + 0.6 * math.cos(a), 0.6 * math.sin(a), 0.85), thick=0.09)
    nest_bowl(p, (0.1, 0), 0.95, 0.5, 0.85, 0.75, n=10, tone="iron_dk")
    sump(p, (0.1, 0, 0.93), r=0.25)
    wire_veil(p, 0.1 + 0.95 * math.cos(0.12) * 0.98, 0.0, 0.42, 0.95, 1.5, n=5)
    # Poste alto da lâmpada, ao fundo.
    box("pole_foot", p["sand_dk"], (-1.0, 0, 0.1), (0.5, 0.5, 0.3), bevel=0.03, taper=0.7, taper_y=0.7)
    box("pole", p["iron_dk"], (-1.0, 0, 0.4), (0.14, 0.14, 3.4), bevel=0.0)
    beam("pole_arm", p["iron_dk"], (-1.0, 0, 3.6), (-0.5, 0, 3.6), thick=0.07)
    flame_lamp(p, (-0.5, 0, 3.55), size=0.28)
    beam("pole_stay", p["palm_dk"], (-1.0, 0, 2.6), (-1.2, 1.2, 0.2), thick=0.05)
    # Garrafas em tipoias de lona e a calha encapuzada com as mangueiras de pressão.
    for i in range(4):
        a = math.radians(70 + i * 70)
        bx, by = 0.1 + 0.95 * math.cos(a), 0.95 * math.sin(a)
        beam("sling", p["canvas"], (bx, by, 1.6), (bx, by, 1.15), thick=0.03)
        cyl("bottle", p["pitch"], (bx, by, 0.85), 0.1, 0.32, sides=8, top_radius=0.06, bevel=0.0)
    box("trough", p["palm"], (1.3, 0.2, 0.1), (0.7, 1.3, 0.32), bevel=0.02)
    box("trough_pitch", p["pitch"], (1.3, 0.2, 0.4), (0.55, 1.1, 0.03), bevel=0.0)
    prism("trough_hood", p["canvas"], (1.1, 0.2, 0.55), (0.5, 1.4, 0.4), ridge=0.5, rot_z=0.0)
    hose(p, [(0.1, -0.7, 0.9), (0.7, -0.9, 0.5), (1.3, -0.5, 0.45)])
    hose(p, [(0.1, 0.9, 0.9), (0.8, 1.0, 0.5), (1.3, 0.8, 0.45)])


def flame_spike(base, h, lean=(0.0, 0.0), k=1.0):
    """Espeto em rampa de três lances (ferro escuro, laranja de poço, ponta clara com brilho)."""
    cols = (mat("spk_dk", 0x57544C), mat("spk_md", 0xC7502A), mat("spk_hi", 0xFFD890, emit=1.0))
    for i, (c, r) in enumerate(zip(cols, (0.1 * k, 0.075 * k, 0.05 * k))):
        z = base[2] + h * i / 3
        k = i / 3
        kit.spike(c, (base[0] + lean[0] * k, base[1] + lean[1] * k, z), height=h / 3 + 0.02, radius=r, lean=(lean[0] / 3, lean[1] / 3))


def bone_spike(base, h, lean=(0.0, 0.0), k=2.4):
    """Espeto grosso de ferro escuro em rampa de três lances (ferro, ferro claro, osso na ponta)."""
    cols = (mat("bspk_dk", 0x3A3834), mat("bspk_md", 0x57544C), mat("bspk_hi", 0x9A9488))
    for i, (c, r) in enumerate(zip(cols, (0.1 * k, 0.075 * k, 0.05 * k))):
        f = i / 3
        kit.spike(c, (base[0] + lean[0] * f, base[1] + lean[1] * f, base[2] + h * f), height=h / 3 + 0.02, radius=r, lean=(lean[0] / 3, lean[1] / 3))


def matriarch_crown(p, z):
    """Coroa na borda do ninho: cinco espetos grossos de ferro escuro em pé na boca da tigela (menos o lado do encosto)."""
    for i in range(5):
        a = math.radians(-80 + i * 160 / 4)
        bone_spike((1.38 * math.cos(a), 1.38 * math.sin(a), z), 1.05 + 0.15 * (i % 2), lean=(0.1 * math.cos(a), 0.1 * math.sin(a)))


def thick_mast(p):
    """Torre-pilar do ninho: quatro pernas grossas de palmeira que afinam para cima, duas cintas de ferro e a plataforma que sustenta a tigela."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            beam("tower_leg", p["palm_dk"], (sx * 0.6, sy * 0.6, 0.3), (sx * 0.28, sy * 0.28, 3.15), thick=0.24)
    for t in (0.3, 0.65):
        r, z = 0.6 - 0.32 * t, 0.3 + 2.85 * t
        for a, b in (((1, 1), (1, -1)), ((1, -1), (-1, -1)), ((-1, -1), (-1, 1)), ((-1, 1), (1, 1))):
            beam("tower_ring", p["iron_dk"], (a[0] * r, a[1] * r, z), (b[0] * r, b[1] * r, z), thick=0.16)
    box("tower_deck", p["iron_dk"], (0, 0, 3.05), (1.3, 1.3, 0.2), bevel=0.0)


def wing_panel(material, a, b, c, thick=0.07):
    """Gomo de lona: prisma triangular chapado entre três pontos (no plano da asa)."""
    pts = [Vector(a), Vector(b), Vector(c)]
    n = (pts[1] - pts[0]).cross(pts[2] - pts[0]).normalized() * (thick / 2)
    bm = bmesh.new()
    front = [bm.verts.new(v + n) for v in pts]
    back = [bm.verts.new(v - n) for v in pts]
    bm.faces.new(front)
    bm.faces.new(back[::-1])
    for i in range(3):
        j = (i + 1) % 3
        bm.faces.new((front[j], front[i], back[i], back[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return kit._finish(bm, "wing_panel", material)


def matriarch_wings(p):
    """Par de asas em leque: quatro varetas por asa a partir do ombro no encosto e gomos de lona entre elas (borda de fuga recortada pelas pontas das varetas)."""
    light, orange = mat("wing_light", 0xEBD9AE), mat("sail_flame", 0xCE5A2C)
    for s in (-1, 1):
        sh = Vector((-0.95, s * 0.45, 3.95))
        tips = [Vector((-1.65, s * (0.95 + 0.25 * k), 5.1 - 0.35 * k)) for k in range(4)]
        for t in tips:
            beam("wing_spar", p["palm_dk"], sh, t, thick=0.16)
        for k in range(3):
            a, b = sh + (tips[k] - sh) * 0.9, sh + (tips[k + 1] - sh) * 0.9
            wing_panel(light if k % 2 == 0 else orange, sh, a, b)


def nest_throne(p):
    """Encosto alto de galhos trançados do lado das asas e a borda trançada da tigela: o ninho vira trono."""
    for y in (-0.9, -0.45, 0.0, 0.45, 0.9):
        beam("back_stick", p["palm_dk"], (-1.3, y, 3.6), (-1.4, y, 4.7 - abs(y) * 0.35), thick=0.22)
    for z in (4.0, 4.4):
        beam("back_braid", p["palm"], (-1.35, -1.0, z), (-1.35, 1.0, z), thick=0.2)
    for i in range(8):
        a0, a1 = i * math.tau / 8, (i + 1) * math.tau / 8
        beam("rim_braid", p["palm"], (1.42 * math.cos(a0), 1.42 * math.sin(a0), 3.9), (1.42 * math.cos(a1), 1.42 * math.sin(a1), 3.9), thick=0.2)


def g_n031_harpy_matriarch_nest():
    """Ninho-trono largo sobre torre-pilar: encosto alto de galhos, borda trançada, coroa de espetos de ferro, brasa dentro e asas em leque."""
    p = pal()
    pad(p)
    dust(p, (3.4, 3.4), h=0.34, taper=0.9)
    thick_mast(p)
    nest_bowl(p, (0, 0), 1.45, 0.9, 3.15, 0.75, n=8, gap=False, stick=0.22, wire=0.14)
    nest_throne(p)
    kit.flame(p["flame"], p["flame"], (0.2, 0, 3.4), 0.55)
    kit.begin_part("anim_glow", unique=True)
    cyl("nest_embers", p["flame"], (0.2, 0, 3.28), 0.45, 0.12, sides=8, bevel=0.0)
    kit.end_part()
    matriarch_crown(p, 3.85)
    matriarch_wings(p)
    for a in (2.2, 3.1, 4.0, 5.0):
        jar(p, (1.3 * math.cos(a), 1.3 * math.sin(a), 0.34), r=0.14, h=0.3)
    sump(p, (1.2, 0.0, 0.1), r=0.3)


# ---------------------------------------------------------------------------------------------------------
# Tocas: Ogre Den -> Den of the Ogre Lord
# ---------------------------------------------------------------------------------------------------------


def ogre_cave(p):
    """Caverna escavada: fundo e flancos de rocha, teto só na metade de trás, boca de piche com grade e cortina."""
    box("back_rock", p["sand"], (-1.3, 0, 0.1), (1.0, 3.3, 1.7), bevel=0.12, taper=0.8, taper_y=0.9)
    for s in (-1, 1):
        box("side_rock", p["sand"], (-0.4, s * 1.3, 0.1), (2.4, 0.75, 1.3), bevel=0.1, taper=0.82, taper_y=0.7)
    box("roof_rock", p["sand_lt"], (-0.9, 0, 1.45), (1.9, 2.5, 0.32), bevel=0.08, taper=0.92, taper_y=0.92)
    box("floor_pitch", p["pitch"], (0.3, 0, 0.1), (2.0, 1.8, 0.03), bevel=0.0)
    # Boca: dois montantes de tubo de perfuração e a verga.
    for s in (-1, 1):
        cyl("drill_pipe", p["iron"], (1.05, s * 0.85, 0.1), 0.1, 1.45, sides=8, bevel=0.0)
        ring("pipe_joint", p["iron_dk"], (1.05, s * 0.85, 0.55), 0.1, 0.1, thick=0.03, sides=8)
    beam("lintel", p["iron_dk"], (1.05, -0.9, 1.55), (1.05, 0.9, 1.55), thick=0.16)
    grate(p, 1.12, 0.78, 0.15, 1.45, bars=7)
    curtain(p, 1.18, -0.3, 0.45, 1.45, 1.0, n=4)
    # Tambores amassados em pilha piramidal nos cantos da frente, e a calha de óleo.
    for s in (-1, 1):
        lying_drum(p, (1.15, s * 1.42 + 0.0, 0.34), length=0.55, r=0.24)
        lying_drum(p, (1.15, s * 1.0 + 0.0, 0.34), length=0.55, r=0.24, tone="iron_dk")
        lying_drum(p, (1.15, s * 1.21, 0.78), length=0.55, r=0.24)
    box("trough", p["palm"], (1.75, 0.2, 0.1), (0.4, 1.0, 0.26), bevel=0.02)
    box("trough_pitch", p["pitch"], (1.75, 0.2, 0.34), (0.3, 0.85, 0.03), bevel=0.0)
    hose(p, [(1.15, -1.3, 0.8), (1.6, -0.8, 0.5), (1.75, -0.2, 0.42)])


def g_n033_ogre_den():
    """Caverna de escavação sob UM tubo de perfuração alto; a lâmpada de contagem no topo é o mastro e o acento."""
    p = pal()
    pad(p)
    ogre_cave(p)
    cyl("mast_pipe", p["iron"], (1.05, 0.85, 1.55), 0.1, 2.0, sides=8, bevel=0.0)
    for z in (2.3, 3.0):
        ring("mast_joint", p["iron_dk"], (1.05, 0.85, z), 0.1, 0.1, thick=0.03, sides=8)
    beam("mast_stay", p["palm_dk"], (1.05, 0.85, 2.8), (0.2, 1.4, 1.55), thick=0.06)
    flame_lamp(p, (1.05, 0.85, 3.55), size=0.28)
    for z in (0.6, 1.2):
        box("rail_brace", p["canvas"], (-0.1, 1.72, z), (1.6, 0.05, 0.12), bevel=0.0)
    box("rivets", p["iron_dk"], (0.3, 0.0, 1.75), (0.9, 0.9, 0.05), bevel=0.0)


def g_n02o_ogre_lord_den():
    """A toca do Senhor: a mesma caverna, agora blindada com chapa de trilho-tanque (ferro, não areia) e a faixa
    riscada da companhia; caldeira deitada no teto, DUAS chaminés (as duas cabeças) e a fresta da fornalha."""
    p = pal()
    pad(p)
    ogre_cave(p)
    for s in (-1, 1):       # chapas de vagão-tanque por cima das rochas dos flancos e do fundo
        box("tank_plate", p["iron"], (-0.4, s * 1.3, 0.1), (2.46, 0.82, 1.36), bevel=0.04, taper=0.82, taper_y=0.7)
        box("plate_stripe", p["canvas"], (-0.4, s * 1.3, 0.6), (2.5, 0.86, 0.2), bevel=0.0, taper=0.97, taper_y=0.9)
    box("back_plate", p["iron_dk"], (-1.26, 0, 0.1), (1.06, 3.36, 1.84), bevel=0.06, taper=0.8, taper_y=0.9)
    box("roof_plate", p["iron_dk"], (-0.86, 0, 1.43), (1.96, 2.56, 0.38), bevel=0.04, taper=0.92, taper_y=0.92)
    lying_drum(p, (-1.55, 0, 2.05), length=2.0, r=0.5, tone="iron")
    for f in (0.2, 0.5, 0.8):
        cyl("boiler_band", p["iron_dk"], (-1.55 + 2.0 * f, 0, 2.05), 0.54, 0.09, sides=10, bevel=0.0, rot=("Y", math.radians(90)))
    box("firebox", p["iron_dk"], (0.4, 0, 1.78), (0.14, 0.7, 0.55), bevel=0.02)
    box("firebox_slit", p["flame"], (0.49, 0, 1.95), (0.04, 0.45, 0.12), bevel=0.0)
    for y in (-0.55, 0.55):
        kit.chimney(p["iron"], p["canvas_dk"], p["iron_dk"], (-1.1, y, 2.4), 1.5, radius=0.26)
    hose(p, [(0.4, 0.35, 1.7), (0.9, 0.5, 1.2), (1.15, 0.5, 0.9)])
    box("gauge", p["canvas"], (0.45, -0.35, 2.15), (0.05, 0.22, 0.22), bevel=0.0)


# ---------------------------------------------------------------------------------------------------------
# Tocas: Quillboar Yard -> Razormane Abode
# ---------------------------------------------------------------------------------------------------------


def pen_fence(p, pts, post_h=0.85):
    """Cerca de arame farpado: estacas de palmeira e uma serpentina baixa entre cada par."""
    for (x0, y0), (x1, y1) in itertools.pairwise(pts):
        wire_coil(p["iron"], (x0, y0, 0.12), (x1, y1, 0.12), radius=0.18, turns=3)
        box("fence_post", p["palm_dk"], (x0, y0, 0.1), (0.1, 0.1, post_h), bevel=0.0)
    x, y = pts[-1]
    box("fence_post", p["palm_dk"], (x, y, 0.1), (0.1, 0.1, post_h), bevel=0.0)


def g_n036_quillboar_yard():
    """Cercado baixo de arame farpado em volta de UM poste de bomba alto (balancim de bombeio); carretel de lado faz o portão."""
    p = pal()
    pad(p)
    box("yard_floor", p["sand_dk"], (0, 0, 0.1), (3.1, 3.1, 0.05), bevel=0.0)
    pen_fence(p, [(1.5, -1.5), (-1.5, -1.5), (-1.5, 1.5), (1.5, 1.5)])
    pen_fence(p, [(1.5, 1.5), (1.5, 0.75)])
    pen_fence(p, [(1.5, -0.75), (1.5, -1.5)])
    lying_reel(p, (1.5, -0.7, 0.55), r=0.5, length=1.4)
    # Bomba: poste de ferro alto com o balancim e o cabeçote; haste de polimento até o poço.
    box("well_base", p["sand"], (-0.9, 0, 0.1), (0.9, 0.9, 0.3), bevel=0.04, taper=0.8, taper_y=0.8)
    for s in (-1, 1):
        beam("pump_leg", p["iron_dk"], (-0.9, s * 0.4, 0.4), (-0.9, s * 0.07, 2.9), thick=0.1)
    beam("walking_beam", p["palm_dk"], (-1.6, 0, 2.7), (0.0, 0, 3.4), thick=0.17)
    box("horse_head", p["iron_dk"], (0.0, 0, 2.95), (0.2, 0.28, 0.65), bevel=0.02)
    box("counterweight", p["iron"], (-1.6, 0, 2.2), (0.35, 0.4, 0.55), bevel=0.03)
    beam("polish_rod", p["iron"], (0.0, 0, 2.95), (0.0, 0, 0.45), thick=0.05)
    box("rod_head", p["sand"], (0.0, 0, 0.1), (0.5, 0.5, 0.35), bevel=0.04, taper=0.7, taper_y=0.7)
    # Calha de ração de piche e a mangueira do poço.
    box("trough", p["palm"], (0.45, 0.5, 0.15), (0.55, 1.3, 0.28), bevel=0.02)
    box("trough_pitch", p["pitch"], (0.45, 0.5, 0.42), (0.42, 1.15, 0.03), bevel=0.0)
    hose(p, [(0.0, 0.2, 0.3), (0.3, 0.2, 0.2), (0.45, -0.1, 0.35)])
    jar(p, (-0.9, 1.2, 0.12), r=0.14, h=0.3)
    flame_lamp(p, (1.5, 1.5, 0.95), size=0.2)
    box("herd_rag", p["flame"], (1.5, 1.5, 1.0), (0.04, 0.35, 0.2), bevel=0.0)


def g_n037_razormane_abode():
    """Abóbada de carretéis de arame empilhados (3-2-1) em volta de UM mastro de carretel torto; malha densa na boca."""
    p = pal()
    pad(p)
    box("abode_floor", p["sand_dk"], (0, 0, 0.1), (3.2, 3.0, 0.05), bevel=0.0)
    # Carretéis deitados ao longo de x: duas fiadas de baixo, duas do meio e uma de cima, com o túnel no meio embaixo.
    for s in (-1, 1):
        cyl("coil_low", p["iron"], (-1.4, s * 1.0, 0.7), 0.6, 2.7, sides=10, bevel=0.0, rot=("Y", math.radians(90)))
        cyl("coil_mid", p["iron_dk"], (-1.4, s * 0.55, 1.6), 0.5, 2.7, sides=10, bevel=0.0, rot=("Y", math.radians(90)))
        for x in (-0.9, 0.3):
            cyl("coil_strap", p["canvas_dk"], (x, s * 1.0, 0.7), 0.64, 0.14, sides=10, bevel=0.0, rot=("Y", math.radians(90)))
    cyl("coil_top", p["iron"], (-1.4, 0, 2.15), 0.5, 2.7, sides=10, bevel=0.0, rot=("Y", math.radians(90)))
    for x in (-0.9, 0.3):
        cyl("coil_strap", p["canvas"], (x, 0, 2.15), 0.54, 0.14, sides=10, bevel=0.0, rot=("Y", math.radians(90)))
    box("mouth", p["pitch"], (1.1, 0, 0.1), (0.1, 0.9, 0.9), bevel=0.0)
    grate(p, 1.35, 0.5, 0.15, 1.0, bars=9)
    box("mesh_rail", p["iron"], (1.35, 0, 0.55), (0.07, 1.06, 0.05), bevel=0.0)
    for s in (-1, 1):
        box("seal", p["canvas"], (1.4, s * 0.7, 0.15), (0.05, 0.3, 0.9), bevel=0.0)
    # O mastro torto com o carretel no topo, ao fundo.
    pts = [(-1.2, 1.25, 0.2), (-1.2, 1.25, 1.5), (-1.45, 0.95, 2.3), (-1.55, 0.8, 3.0)]
    for a, b in itertools.pairwise(pts):
        beam("mast", p["palm_dk"], a, b, thick=0.14)
    lying_reel(p, (-1.55, 0.55, 3.05), r=0.4, length=0.5)
    beam("mast_stay", p["iron"], (-1.55, 0.8, 3.0), (-0.2, 1.4, 0.2), thick=0.035)
    # Lata de óleo e calha na frente, mangueira entre as duas, placa de aviso na chama.
    box("oil_can", p["iron_dk"], (1.5, 1.2, 0.1), (0.4, 0.4, 0.5), bevel=0.04)
    box("can_spout", p["iron"], (1.5, 1.2, 0.58), (0.2, 0.08, 0.16), bevel=0.0)
    box("trough", p["palm"], (1.55, -1.1, 0.1), (0.4, 0.9, 0.25), bevel=0.02)
    box("trough_pitch", p["pitch"], (1.55, -1.1, 0.33), (0.3, 0.75, 0.03), bevel=0.0)
    hose(p, [(1.5, 1.0, 0.45), (1.75, 0.2, 0.2), (1.6, -0.8, 0.3)])
    box("warn_post", p["palm_dk"], (1.55, 0.95, 0.1), (0.07, 0.07, 1.0), bevel=0.0)
    box("warn_plate", p["flame"], (1.55, 0.95, 0.75), (0.05, 0.55, 0.4), bevel=0.0)


# ---------------------------------------------------------------------------------------------------------
# Tocas: Sandkin Burrow -> Monstrous Sandkin Burrow
# ---------------------------------------------------------------------------------------------------------


def g_n039_sandkin_burrow():
    """Depressão longa e baixa de duna sob UMA biruta curta de lona; cortina-peneira na boca e calha de captura."""
    p = pal()
    pad(p)
    box("back_bank", p["sand"], (-1.0, 0, 0.1), (1.2, 3.3, 0.95), bevel=0.1, taper=0.55, taper_y=0.9)
    for s in (-1, 1):
        box("side_bank", p["sand"], (0.15, s * 1.35, 0.1), (2.0, 0.75, 0.7), bevel=0.1, taper=0.7, taper_y=0.6)
    box("hollow", p["pitch"], (0.3, 0, 0.1), (1.9, 1.9, 0.03), bevel=0.0)
    box("crust", p["pitch"], (1.5, 0, 0.1), (0.6, 1.5, 0.04), bevel=0.0)
    # Boca: peneira (barras finas e lona perfurada).
    grate(p, 1.7, 0.75, 0.15, 0.8, bars=11)
    curtain(p, 1.74, 0.0, 0.7, 0.8, 0.55, n=6, tone="canvas_dk")
    # Biruta curta e torta atrás: mastro de palmeira com meia de lona dobrada, e o trapo de chama no pescoço.
    beam("sock_mast", p["palm_dk"], (-1.35, -0.9, 0.2), (-1.3, -0.9, 2.9), thick=0.14)
    for i, (x, r) in enumerate(((-1.2, 0.3), (-0.9, 0.24), (-0.62, 0.18), (-0.38, 0.12))):
        cyl("windsock", p["canvas"] if i % 2 == 0 else p["canvas_dk"], (x, -0.9, 2.65 - i * 0.1), r, 0.3, sides=6, top_radius=r * 0.78, bevel=0.0, rot=("Y", math.radians(90)))
    ring("sock_ring", p["iron_dk"], (-1.3, -0.9, 2.65), 0.3, 0.07, thick=0.02, sides=8)
    box("collar_rag", p["flame"], (-1.36, -0.9, 2.1), (0.1, 0.1, 0.45), bevel=0.0, taper=0.4)
    # Cabrestos, estacas de ferro na soleira, jarras gêmeas seladas e a calha.
    for s in (-1, 1):
        kit.spike(p["iron_dk"], (1.55, s * 1.05, 0.1), height=0.55, radius=0.07, lean=(0.1, s * 0.05))
        jar(p, (0.5, s * 1.4, 0.55), r=0.18, h=0.38)
        hose(p, [(0.5, s * 1.3, 0.62), (0.9, s * 0.9, 0.3), (1.1, s * 0.4, 0.2)])
    box("trough", p["palm"], (1.15, 0, 0.1), (0.45, 0.9, 0.24), bevel=0.02)
    box("trough_pitch", p["pitch"], (1.15, 0, 0.32), (0.35, 0.75, 0.03), bevel=0.0)
    for y in (-0.5, 0.5):
        box("halter", p["palm_dk"], (-0.2, y, 0.1), (0.07, 0.07, 0.8), bevel=0.0)
        box("halter_knot", p["canvas"], (-0.2, y, 0.8), (0.14, 0.14, 0.1), bevel=0.0)


def g_n02r_monstrous_sandkin_burrow():
    """Cratera de ruptura sob UM leque alto de placas de vidro fundido (ferro fosco); grade-focinheira na boca."""
    p = pal()
    pad(p)
    box("back_bank", p["sand"], (-1.1, 0, 0.1), (1.1, 3.4, 1.15), bevel=0.1, taper=0.6, taper_y=0.9)
    for s in (-1, 1):
        box("side_bank", p["sand"], (0.1, s * 1.35, 0.1), (2.1, 0.8, 0.95), bevel=0.1, taper=0.7, taper_y=0.6)
    box("crater", p["pitch"], (0.35, 0, 0.1), (1.9, 1.9, 0.03), bevel=0.0)
    cyl("crater_core", p["pitch"], (0.35, 0, 0.12), 0.7, 0.08, sides=10, bevel=0.0)
    # Canais de sangria: filetes de piche que descem pela frente.
    for y in (-0.5, 0.5):
        box("bleed", p["pitch"], (1.5, y, 0.1), (0.8, 0.18, 0.03), bevel=0.0)
    grate(p, 1.75, 0.8, 0.15, 0.95, bars=8)
    for s in (-1, 1):
        box("grille_post", p["iron_dk"], (1.75, s * 0.82, 0.1), (0.1, 0.1, 1.0), bevel=0.0)
    # O leque: sete placas de ferro fosco, abertas em V amplo a partir do cubo atrás da cratera.
    hub = (-1.1, 0, 1.0)
    for i in range(7):
        a = math.radians(-60 + i * 20)
        tip = (hub[0] - 0.08 * abs(i - 3), hub[1] + 2.0 * math.sin(a), hub[2] + 2.2 * math.cos(a) * (1.0 if i != 3 else 1.15))
        plate("fan_plate", p["iron"] if i % 2 == 0 else p["iron_dk"], hub, tip, 0.42, 0.07)
    cyl("collar", p["iron_dk"], (-1.1, 0, 0.85), 0.35, 0.3, sides=10, bevel=0.0)
    cyl("collar_bleed", p["pitch"], (-1.1, 0, 0.82), 0.4, 0.1, sides=10, bevel=0.0)
    for y in (-1.0, 1.0):
        box("restraint", p["canvas"], (0.35, y * 0.6, 0.2), (1.9, 0.2, 0.05), bevel=0.0, rot_z=math.radians(25 * y))
    box("restraint", p["canvas"], (0.35, 0, 0.2), (0.2, 1.8, 0.05), bevel=0.0)
    flame_lamp(p, (1.7, 1.45, 0.1), size=0.22, post=0.5)


# ---------------------------------------------------------------------------------------------------------
# Choco de lagartos
# ---------------------------------------------------------------------------------------------------------


def g_n038_salamander_hatchery():
    """Poço quente de piche com ovos de ferro fosco, sob UMA bomba de balancim alta; grade-escotilha na boca."""
    p = pal()
    pad(p)
    cyl("crust", p["sand_dk"], (0.1, 0, 0.1), 1.65, 0.2, sides=14, top_radius=1.5, bevel=0.0)
    cyl("sump", p["pitch"], (0.1, 0, 0.3), 1.3, 0.05, sides=14, bevel=0.0)
    # Ovos de ferro semienterrados no piche, um deles rachado.
    for ex, ey, er in ((0.5, 0.35, 0.42), (0.1, -0.5, 0.38), (-0.3, 0.45, 0.34), (0.75, -0.55, 0.3)):
        dome("egg", p["iron"], (ex, ey, 0.3), er, squash=1.25, sides=8)
        ring("egg_band", p["iron_dk"], (ex, ey, 0.3), er * 0.97, 0.06, thick=0.0, sides=8)
    dome("egg_crack", p["iron_dk"], (0.05, 0.05, 0.3), 0.3, squash=0.8, sides=8)
    # Bomba de balancim: poste em A, viga, cabeça de cavalo para o poço e contrapeso atrás.
    box("pump_base", p["sand"], (-1.25, 0, 0.1), (0.9, 1.0, 0.25), bevel=0.04, taper=0.85, taper_y=0.85)
    for s in (-1, 1):
        beam("a_leg_f", p["palm_dk"], (-1.05, s * 0.4, 0.3), (-1.2, s * 0.06, 2.6), thick=0.1)
        beam("a_leg_b", p["palm_dk"], (-1.55, s * 0.4, 0.3), (-1.3, s * 0.06, 2.6), thick=0.1)
    beam("walking_beam", p["iron_dk"], (-2.0 + 0.4, 0, 2.45), (0.1, 0, 3.25), thick=0.17)
    box("horse_head", p["iron_dk"], (0.1, 0, 2.55), (0.22, 0.3, 0.75), bevel=0.02)
    box("counterweight", p["iron"], (-1.65, 0, 2.2), (0.4, 0.5, 0.5), bevel=0.03)
    beam("polish_rod", p["iron"], (0.1, 0, 2.6), (0.1, 0, 0.5), thick=0.05)
    # Escotilha de grade na boca (frente), mangueira sumindo na lama e o medidor da chama no poste.
    grate(p, 1.55, 0.7, 0.3, 0.75, cy=0.0, bars=6)
    box("hatch_rail", p["iron_dk"], (1.3, 0, 0.3), (0.7, 1.4, 0.05), bevel=0.0)
    hose(p, [(-1.0, 0.7, 0.4), (-0.6, 1.3, 0.2), (0.4, 1.35, 0.14)])
    hose(p, [(0.4, 1.35, 0.14), (1.2, 1.3, 0.1)])
    for s in (-1, 1):
        box("pipe_seal", p["canvas"], (-0.7, s * 0.3, 0.9), (0.18, 0.18, 0.12), bevel=0.0)
    box("gauge_mark", p["flame"], (-1.18, 0.0, 1.55), (0.06, 0.2, 0.2), bevel=0.0)
    jar(p, (1.3, -1.0, 0.1), r=0.15, h=0.3)


# ---------------------------------------------------------------------------------------------------------
# Especiais
# ---------------------------------------------------------------------------------------------------------


def _h07e_base_and_frame(p):
    """Duna enterrada, tripé de derrick com escada, boca gradeada, poço de piche e guincho (anim_wheel1)."""
    dust(p, (2.62, 2.62), h=0.22, taper=0.90)
    dust(p, (2.26, 2.26), h=0.38, taper=0.82)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("leg_shoe", p["iron_dk"], (sx * 1.0, sy * 1.0, 0.36), (0.28, 0.28, 0.14), bevel=0.0)
    kit.derrick(p["palm_dk"], p["iron_dk"], None, (0, 0, 0.4), base=2.0, top=0.9, height=2.3)
    for i in range(6):
        box("ladder_rung", p["palm"], (-0.98 + i * 0.08, 0.0, 0.65 + i * 0.34), (0.06, 0.40, 0.05), bevel=0.0)
    for sy in (-0.20, 0.20):
        beam("ladder_rail", p["palm_dk"], (-1.02, sy, 0.42), (-0.52, sy, 2.74), thick=0.055)
    box("mouth", p["pitch"], (0.7, 0, 0.4), (0.42, 1.12, 1.12), bevel=0.0)
    grate(p, 1.0, 0.56, 0.45, 1.52, bars=8)
    curtain(p, 1.07, -0.25, 0.30, 1.52, 0.82, n=4)
    sump(p, (-0.98, -1.04, 0.30), r=0.30)
    hose(p, [(-0.98, -1.04, 0.34), (-0.62, -0.58, 1.20), (-0.42, 0.25, 2.76)], thick=0.055)
    # Guincho de ferro na face -y do derrick (anim_wheel1).
    box("winch_mount", p["iron_dk"], (0.0, -0.74, 1.88), (0.16, 0.20, 0.14), bevel=0.0)
    beam("winch_cable", p["pitch"], (0.0, -0.86, 1.92), (0.0, -0.72, 2.74), thick=0.035)
    kit.begin_part("anim_wheel", unique=True)
    wc = (0.0, -0.86, 1.92)
    for i in range(10):
        a0, a1 = i * math.tau / 10, (i + 1) * math.tau / 10
        p0 = (wc[0] + 0.28 * math.cos(a0), wc[1], wc[2] + 0.28 * math.sin(a0))
        p1 = (wc[0] + 0.28 * math.cos(a1), wc[1], wc[2] + 0.28 * math.sin(a1))
        beam("winch_rim", p["iron"], p0, p1, thick=0.055)
    for k in range(3):
        a = k * math.pi / 3
        dx, dz = math.cos(a) * 0.26, math.sin(a) * 0.26
        beam("winch_spoke", p["iron_dk"], (wc[0] - dx, wc[1], wc[2] - dz), (wc[0] + dx, wc[1], wc[2] + dz), thick=0.038)
    cyl("winch_hub", p["iron_dk"], (wc[0], wc[1] + 0.05, wc[2]), 0.075, 0.10, sides=8, bevel=0.0, rot=("X", math.radians(90)))
    kit.end_part()


def _h07e_deck(p):
    """Plataforma superior com mísulas, canastra de piche, aríete, lâmpada de chama e estandarte de lona."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            beam("deck_corbel", p["palm_dk"], (sx * 0.48, sy * 0.48, 2.38), (sx * 0.78, sy * 0.78, 2.74), thick=0.07)
    box("deck", p["palm"], (0, 0, 2.72), (1.66, 1.66, 0.11), bevel=0.02)
    for dy in (-0.42, 0.0, 0.42):
        box("deck_seam", p["palm_dk"], (0, dy, 2.82), (1.62, 0.035, 0.018), bevel=0.0)
    for sy in (-0.78, 0.78):
        box("deck_curb", p["palm_dk"], (-0.12, sy, 2.83), (1.36, 0.08, 0.14), bevel=0.0)
    box("rear_rail", p["palm_dk"], (-0.78, 0, 2.83), (0.08, 1.62, 0.26), bevel=0.0)
    cyl("canister", p["pitch"], (-0.36, 0.46, 2.82), 0.27, 0.62, sides=14, bevel=0.0)
    for dz in (0.18, 0.44):
        ring("canister_band", p["iron_dk"], (-0.36, 0.46, 2.82 + dz), 0.27, 0.06, thick=0.03, sides=14)
    cyl("canister_cap", p["iron"], (-0.36, 0.46, 3.44), 0.14, 0.06, sides=10, bevel=0.0)
    cyl("ram", p["iron"], (-0.60, 0, 3.00), 0.135, 0.90, sides=12, bevel=0.0, rot=("Y", math.radians(90)))
    for dx in (-0.48, -0.05):
        cyl("ram_collar", p["iron_dk"], (dx, 0, 3.00), 0.165, 0.06, sides=12, bevel=0.0, rot=("Y", math.radians(90)))
    hose(p, [(-0.36, 0.46, 3.38), (-0.50, 0.25, 3.22), (-0.55, 0.05, 3.06)])
    flame_lamp(p, (-0.62, -0.62, 2.82), size=0.22, post=0.7)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("brazier_prong", p["iron_dk"], (-0.62 + sx * 0.09, -0.62 + sy * 0.09, 3.55), (0.03, 0.03, 0.16), bevel=0.0)
    jar(p, (-0.22, -0.52, 2.82), r=0.13, h=0.27)
    beam("banner_bar", p["palm_dk"], (0.50, -0.78, 2.76), (0.50, -1.14, 2.76), thick=0.05)
    kit.begin_part("anim_banner", unique=True)
    box("banner_top", p["canvas"], (0.50, -1.04, 2.34), (0.36, 0.045, 0.40), bevel=0.0)
    box("banner_band", p["pitch"], (0.50, -1.04, 2.52), (0.37, 0.052, 0.07), bevel=0.0)
    box("banner_tail", p["canvas_dk"], (0.50, -1.04, 2.04), (0.26, 0.04, 0.30), bevel=0.0, taper=0.45, taper_y=1.0)
    kit.end_part()


def _h07e_ballista(p):
    """Trilho giratório de arpão (anim_ballista) com arco laminado, corda armada e virote farpado."""

    def rz(x):
        return 3.2 + 0.78 * (x + 0.5)

    kit.begin_part("anim_ballista")
    cyl("swivel_post", p["iron_dk"], (0.0, 0.0, 2.83), 0.16, 0.54, sides=12, bevel=0.0)
    for s in (-1, 1):
        beam("rail", p["iron_dk"], (-0.62, s * 0.17, rz(-0.62)), (1.22, s * 0.17, rz(1.22)), thick=0.115)
        beam("rail_strut", p["palm_dk"], (0.48, s * 0.52, 2.84), (0.48, s * 0.16, rz(0.48) - 0.04), thick=0.075)
        # Braços do arco laminado e corda esticada até o gatilho.
        p_root = (0.86, s * 0.18, rz(0.86))
        p_mid = (0.82, s * 0.50, rz(0.86) + 0.04)
        p_tip = (0.56, s * 0.78, rz(0.86) - 0.02)
        beam("bow_inner", p["palm"], p_root, p_mid, thick=0.11)
        beam("bow_outer", p["iron"], p_mid, p_tip, thick=0.085)
        beam("bow_string", p["pitch"], p_tip, (-0.12, s * 0.04, rz(-0.12) + 0.08), thick=0.032)
    for x in (-0.35, 0.05, 0.50, 0.92):
        box("rail_tie", p["palm"], (x, 0, rz(x) - 0.03), (0.09, 0.42, 0.065), bevel=0.0)
    box("trigger_box", p["iron"], (-0.42, 0, rz(-0.42) - 0.02), (0.28, 0.34, 0.20), bevel=0.02)
    beam("harpoon", p["palm"], (-0.22, 0, rz(-0.22) + 0.10), (1.20, 0, rz(1.20) + 0.10), thick=0.115)
    beam("harpoon_head", p["iron"], (1.14, 0, rz(1.14) + 0.10), (1.56, 0, rz(1.56) + 0.10), thick=0.19)
    for s in (-1, 1):
        beam("harpoon_barb", p["iron_dk"], (1.36, 0, rz(1.36) + 0.10), (1.08, s * 0.18, rz(1.08) + 0.08), thick=0.06)
        beam("harpoon_fin", p["iron_dk"], (-0.12, 0, rz(-0.12) + 0.10), (-0.28, s * 0.16, rz(-0.28) + 0.10), thick=0.045)
    kit.end_part()


def g_h07e_ballista_tower():
    """Torre de defesa: tripé enterrado de derrick e UM trilho alto de arpão; mangueira da canastra ao aríete."""
    p = pal()
    pad(p, (2.8, 2.8))
    _h07e_base_and_frame(p)
    _h07e_deck(p)
    _h07e_ballista(p)


def g_h079_beacon_of_the_oasis():
    """Salina pálida sob UM mastro de palmeira torto com a luz de aviso; calhas de lona e a bomba de ferro."""
    p = pal()
    pad(p)
    cyl("rim", p["sand_dk"], (0, 0, 0.1), 1.75, 0.16, sides=14, bevel=0.0)
    cyl("salt", p["sand_lt"], (0, 0, 0.2), 1.55, 0.08, sides=14, bevel=0.0)
    cyl("film", p["pitch"], (0.35, -0.1, 0.28), 0.55, 0.02, sides=10, bevel=0.0)
    for s in (-1, 1):
        box("trough", p["canvas"], (0.5, s * 0.85, 0.28), (1.1, 0.42, 0.3), bevel=0.03)
        box("trough_water", p["pitch"], (0.5, s * 0.85, 0.55), (0.95, 0.3, 0.02), bevel=0.0)
    # Bomba: toma blindada de ferro, mangueira para as calhas.
    cyl("pump", p["iron"], (-0.9, 0.2, 0.28), 0.3, 0.9, sides=8, bevel=0.0)
    ring("pump_band", p["iron_dk"], (-0.9, 0.2, 0.7), 0.3, 0.07, thick=0.03, sides=8)
    dome("intake_guard", p["iron_dk"], (-0.9, 0.2, 1.18), 0.34, squash=0.7, sides=8)
    hose(p, [(-0.7, 0.2, 0.5), (-0.2, 0.2, 0.34), (0.3, 0.6, 0.34), (0.5, 0.85, 0.34)])
    hose(p, [(-0.2, 0.2, 0.34), (0.3, -0.5, 0.34), (0.5, -0.85, 0.34)])
    # Mastro de tamareira morta, dobrando, com a lâmpada-farol.
    pts = [(-1.0, -0.8, 0.25), (-1.0, -0.75, 1.6), (-0.7, -0.5, 2.8), (-0.35, -0.3, 3.7)]
    for a, b in itertools.pairwise(pts):
        beam("mast", p["palm_dk"], a, b, thick=0.16)
    box("lamp_cage", p["iron_dk"], (-0.35, -0.3, 3.7), (0.3, 0.3, 0.07), bevel=0.0)
    kit.flame(p["flame"], p["flame"], (-0.35, -0.3, 3.77), 0.36)
    beam("mast_stay", p["iron"], (-0.7, -0.5, 2.8), (0.6, -1.4, 0.2), thick=0.035)
    for a in (-0.4, 0.5):
        cyl("salt_heap", p["canvas"], (-1.3 * math.cos(a), 1.2 * math.sin(a), 0.28), 0.25, 0.14, sides=7, top_radius=0.12, bevel=0.0)


def g_h07a_sacred_peyote():
    """Destilaria do Miragem: alambique de barro espinhoso sob UM escape alto de ferro; capuz de lona na entrada."""
    p = pal()
    pad(p)
    box("base", p["sand_dk"], (-0.2, 0, 0.1), (3.0, 3.0, 0.25), bevel=0.05, taper=0.93, taper_y=0.93)
    cyl("pot", p["sand"], (-0.5, 0.2, 0.35), 1.0, 0.95, sides=12, top_radius=0.8, bevel=0.0)
    cyl("shoulder", p["sand_lt"], (-0.5, 0.2, 1.3), 0.8, 0.45, sides=12, top_radius=0.35, bevel=0.0)
    dome("head", p["sand_lt"], (-0.5, 0.2, 1.75), 0.35, squash=0.9, sides=10)
    for i in range(10):
        a = i * math.tau / 10
        r = 0.98 - 0.0 * i
        kit.spike(p["iron_dk"] if i % 2 else p["sand_dk"], (-0.5 + r * math.cos(a), 0.2 + r * math.sin(a), 0.8), height=0.38, radius=0.08, lean=(0.25 * math.cos(a), 0.25 * math.sin(a)))
    for i in range(5):
        a = i * math.tau / 5 + 0.3
        kit.spike(p["sand_dk"], (-0.5 + 0.55 * math.cos(a), 0.2 + 0.55 * math.sin(a), 1.55), height=0.3, radius=0.06, lean=(0.12 * math.cos(a), 0.12 * math.sin(a)))
    # O escape alto e as braçadeiras.
    cyl("exhaust", p["iron"], (-0.5, 0.2, 1.9), 0.13, 2.2, sides=8, bevel=0.0)
    for z in (2.6, 3.4):
        ring("exhaust_band", p["iron_dk"], (-0.5, 0.2, z), 0.13, 0.09, thick=0.03, sides=8)
    cyl("exhaust_cap", p["iron_dk"], (-0.5, 0.2, 4.0), 0.2, 0.12, sides=8, top_radius=0.1, bevel=0.0)
    # Tubulação de ferro enferrujado até o barril condensador (serpentina deitada).
    beam("lyne", p["iron_dk"], (-0.3, 0.2, 1.75), (0.35, 1.0, 1.1), thick=0.11)
    cyl("condenser", p["palm_dk"], (0.5, 1.1, 0.35), 0.45, 0.85, sides=10, bevel=0.0)
    wire_coil(p["iron_dk"], (0.2, 1.1, 0.45), (0.9, 1.1, 0.45), radius=0.18, turns=3)
    # Funil encapuzado na entrada, forno com a chama-piloto e jarras de reagente.
    box("hopper", p["iron"], (0.95, -0.55, 0.35), (0.6, 0.6, 0.55), bevel=0.04, taper=0.75, taper_y=0.75)
    box("hopper_pitch", p["pitch"], (0.95, -0.55, 0.9), (0.4, 0.4, 0.03), bevel=0.0)
    prism("hood", p["canvas"], (0.8, -0.55, 0.95), (0.7, 0.8, 0.4), ridge=0.5, rot_z=0.0)
    hose(p, [(0.8, -0.55, 0.5), (0.3, -0.35, 0.3), (0.1, -0.05, 0.35)])
    box("firebox", p["iron_dk"], (0.45, 0.2, 0.35), (0.35, 0.6, 0.45), bevel=0.03)
    box("pilot", p["flame"], (0.64, 0.2, 0.45), (0.04, 0.3, 0.14), bevel=0.0)
    for i in range(3):
        jar(p, (-1.4 + i * 0.3, -1.1, 0.35), r=0.13, h=0.3)
    for s in (-1, 1):
        beam("brace", p["palm"], (-1.4, s * 1.0 + 0.2, 0.35), (-1.0, s * 0.4 + 0.2, 1.3), thick=0.1)


def storm_rod(p):
    """Mastro para-raios grosso e alto sobre a chaminé, com o acento elétrico ciano e branco no topo (glow)."""
    box("rod", p["iron_dk"], (0, 0, 4.1), (0.2, 0.2, 0.9), bevel=0.0)
    for s in (-1, 1):
        beam("rod_fork", p["iron_dk"], (0, 0, 4.7), (0, s * 0.3, 5.0), thick=0.12)
    kit.begin_part("anim_glow", unique=True)
    cyl("bolt_cyan", mat("bolt_cyan", 0x2EE0FF, emit=3.0), (0, 0, 4.9), 0.28, 0.3, sides=6, top_radius=0.1, bevel=0.0)
    cyl("bolt_white", mat("bolt_white", 0xEFFFFF, emit=3.0), (0, 0, 5.1), 0.12, 0.1, sides=6, bevel=0.0)
    kit.end_part()


def storm_stack(p):
    """Chaminé de alívio central com cintas de bronze em rampa, flare e a chama grande ao lado do mastro."""
    ramp = (mat("bronze_dk", 0x5A3E1E), mat("bronze_md", 0x9A7438), mat("bronze_lt", 0xC9A45C))
    kit.chimney(p["sand"], p["canvas_dk"], p["iron_dk"], (0, 0, 0.7), 3.2, radius=0.4)
    for z, m in zip((1.6, 2.4, 3.2), ramp):
        ring("stack_band", m, (0, 0, z), 0.4, 0.16, thick=0.07, sides=8)
    cyl("stack_flare_dk", p["iron_dk"], (0, 0, 3.78), 0.58, 0.12, sides=8, top_radius=0.5, bevel=0.0)
    cyl("stack_flare", ramp[1], (0, 0, 3.9), 0.5, 0.15, sides=8, top_radius=0.62, bevel=0.0)
    cyl("stack_flare_lt", ramp[2], (0, 0, 4.05), 0.62, 0.06, sides=8, bevel=0.0)
    kit.flame(p["flame"], p["flame"], (0.3, 0.0, 4.1), 0.55)
    kit.begin_part("anim_glow", unique=True)
    cyl("stack_hot", p["flame"], (0, 0, 3.0), 0.43, 0.08, sides=8, bevel=0.0)
    kit.end_part()


def g_n03a_temple_of_storm():
    """Templo da tempestade: embasamento de três degraus, peristilo de oito colunas soltas sob um arquitrave em anel, chaminé central de bronze e mastro para-raios."""
    p = pal()
    pad(p)
    for i, (s, tone) in enumerate(((3.2, "sand_dk"), (2.8, "sand"), (2.4, "sand_lt"))):
        box("step", p[tone], (0, 0, 0.1 + i * 0.2), (s, s, 0.2), bevel=0.04)
    for i in range(8):
        a = i * math.tau / 8 + math.pi / 8
        x, y = 1.15 * math.cos(a), 1.15 * math.sin(a)
        cyl("column", p["sand_lt"], (x, y, 0.7), 0.24, 1.7, sides=8, top_radius=0.2, bevel=0.0)
        box("column_cap", p["iron_dk"], (x, y, 2.4), (0.55, 0.55, 0.12), bevel=0.0, rot_z=a)
    for i in range(8):
        a0, a1 = i * math.tau / 8 + math.pi / 8, (i + 1) * math.tau / 8 + math.pi / 8
        p0, p1 = (1.15 * math.cos(a0), 1.15 * math.sin(a0)), (1.15 * math.cos(a1), 1.15 * math.sin(a1))
        beam("architrave", p["iron_dk"], (*p0, 2.58), (*p1, 2.58), thick=0.34)
        beam("architrave_lt", p["sand_lt"], (*p0, 2.8), (*p1, 2.8), thick=0.22)
    storm_stack(p)
    storm_rod(p)


BUILDINGS = {
    "h07E": g_h07e_ballista_tower,
    "h079": g_h079_beacon_of_the_oasis,
    "n02O": g_n02o_ogre_lord_den,
    "n02N": g_n02n_fire_gnoll_hut,
    "n02P": g_n02p_gnoll_tent,
    "n02Q": g_n02q_harpy_nest,
    "n02R": g_n02r_monstrous_sandkin_burrow,
    "n031": g_n031_harpy_matriarch_nest,
    "n03B": g_n03b_harpy_witch_nest,
    "n033": g_n033_ogre_den,
    "n036": g_n036_quillboar_yard,
    "n037": g_n037_razormane_abode,
    "h07A": g_h07a_sacred_peyote,
    "n038": g_n038_salamander_hatchery,
    "n039": g_n039_sandkin_burrow,
    "n03A": g_n03a_temple_of_storm,
}


def main():
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else ["all"]
    names = list(BUILDINGS) if args[0] == "all" else [args[0]]
    out_dir = game_paths.out_arg(args, "--out", "buildings", "desert")
    render_dir = args[args.index("--render") + 1] if "--render" in args else ""
    for name in names:
        kit.build(name, out_dir, render_dir, make=BUILDINGS[name], views=(("front", -35.0),))


if __name__ == "__main__":
    main()
