"""Elemental do Vento Maior (o00E, family shard), geometry standard v2: the original's concept, skeleton, pose and
clips (tools/blender/units/o00E.py).

    UNIT_SCRIPT=tools/v2/units/o00E.py OUT_ID=o00E-v2 tools/blender/hand_review.sh o00E shard

The senior form of the Elemental do Vento (o00D: dark slabs with a pale edge, a cloud tuft, an ember core, teal wind
ribbons). Here the wind carries ONE tall vane: a blade thin from the front and broad in profile, dark at the keel and
pale at the top, pale chamfered edges (o00D's edge), an ember seam down its front and one ember bolt on each broad
face, the ember prow, a stepped crest of three pale-capped blades, three swept fins a side and flat-footed billows.
What must read first is the WIND: a funnel of four pairs of wide ribbons (gust.1-4, each bone one rigid pair, half-turn
symmetric so the clips' half turns close), each a strip lying on the funnel's cone, fat at the head and drawn out to a
point at the tail, deep teal at the foot of the funnel and near white at its top.
The clips are the original's, unchanged (animate, by hand_unit.build(keyed=)).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402
from mathutils import Matrix, Quaternion, Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones; the stone a little greyer (off the team disc), the wind in o00D's teal family
    "stone_lt": 0xA9B6C6, "stone": 0x8291A8, "stone_dk": 0x5A667E, "keel": 0x44485A, "ice": 0xD9F2F4,
    "amber": 0xF28A1C, "amber_lt": 0xFFD27A, "cloud_lt": 0xD4E6EA, "cloud": 0xA4B2BE, "cloud_sh": 0x76869A,
    "gust1": 0x1F7F86, "gust2": 0x3FB0B2, "gust3": 0x74D2D0, "gust4": 0xBDF3F0,
}

FIN_Z = -0.38                   # the fins' centre on the front axis
CROWN = [  # (bone, z, base, top, half depth): stepped blades, the front one the tallest
    ("plate.1", 0.72, 3.45, 4.6, 0.17), ("plate.1", 0.3, 3.35, 3.98, 0.15), ("plate.2", -0.1, 3.0, 3.42, 0.15),
]
# the vane in profile, keel tip to top: (y, z of the centre, half thickness, half depth) and the tones of the band above:
# (broad faces, chamfers, front seam, back face)
VANE = [(0.3, 0.2, 0.0, 0.0, ("keel", "keel", "keel", "keel")),
        (0.72, 0.06, 0.13, 0.34, ("keel", "stone_dk", "amber", "stone_dk")),
        (1.0, 0.0, 0.21, 0.64, ("stone_dk", "stone_dk", "amber", "stone_dk")),
        (1.7, 0.0, 0.26, 0.72, ("stone", "stone_lt", "amber", "stone_lt")),
        (2.6, 0.12, 0.27, 0.74, ("stone_lt", "ice", "amber", "ice")),
        (3.25, 0.36, 0.25, 0.5, ("stone_lt", "ice", "amber", "ice")),
        (3.72, 0.56, 0.2, 0.26, None)]
# its section: a flat seam face to the front and to the back, a chamfer each side of them, two broad faces
SECTION = [(0.42, 1.0), (1.0, 0.74), (1.0, -0.74), (0.42, -1.0), (-0.42, -1.0), (-1.0, -0.74), (-1.0, 0.74), (-0.42, 1.0)]
FACET = (1, 0, 1, 2, 1, 0, 1, 3)        # section edge -> which of the band's four tones (edge 3 looks to the front)
# the ember bolt on each broad face, top to foot: (y, z) of its centre line and its half width there
SLASH = [(2.95, -0.16, 0.0), (2.5, 0.06, 0.17), (2.12, 0.3, 0.2), (2.02, -0.02, 0.2), (1.6, 0.26, 0.15), (1.2, 0.5, 0.0)]
# a billow along its own axis: (position as a share of the up radius, share of the radius across); flat foot
DOME = [(-0.4, 0.0), (-0.4, 0.74), (-0.18, 0.97), (0.14, 1.0), (0.5, 0.86), (0.8, 0.58), (1.0, 0.0)]
MIST = ("cloud_lt", "cloud", "cloud_sh")


def vane():
    """The monolith as ONE skin from the keel's point to the shoulder under the crest: thin from the front, broad in
    profile, leaning forward at the top. Toned by height; the front face is the ember seam."""
    sections = [((0, y, z), w, d) for y, z, w, d, _ in VANE]
    S.sweep("body", "stone_dk", sections, side=X, outline=SECTION, paint=lambda k, i: VANE[k][4][FACET[i]])


def bolt(s):
    """One ember bolt down a broad face: a zigzag drawn in profile, wide in the middle, a point at each end."""
    left = [(z + w, y) for y, z, w in SLASH]
    right = [(z - w, y) for y, z, w in SLASH[-2:0:-1]]
    S.profile("body", "amber", left + right, 0.1, origin=(s * 0.25, 0, 0), u=Z, v=Y)


def prow():
    """The ember core at the front, high (o00D's eye): where the vane looks."""
    a, b = Vector((0, 2.98, 0.66)), Vector((0, 2.76, 1.3))
    S.lathe("body", "amber", a, b, [(0.0, 0.0), (0.26, 0.3), (0.2, 0.62), (0.0, 1.0)], sides=6)
    S.lathe("body", "amber_lt", a, b, [(0.13, 0.6), (0.11, 0.8), (0.0, 1.08)], sides=6)


def crest():
    """Three stepped blocks on the shoulder, broad across and thin front to back, blunt, each with a thick pale cap."""
    for bone, z, base, top, hz in CROWN:
        lean = 0.1 * (top - base)
        hz *= 1.0 if z > 0.5 else 1.5       # the two low steps thick enough to read down the back slope
        piece = S.loft(bone, "stone_dk", [((0, base - 0.12, z), 0.16, hz * 0.8), ((0, base + 0.12, z), 0.2, hz * 0.95),
                                          ((0, base + 0.5 * (top - base), z + lean * 0.2), 0.37, hz * 1.25),
                                          ((0, top - 0.2, z + lean * 0.6), 0.34, hz * 1.15), ((0, top + 0.12, z + lean), 0.27, hz * 0.95)],
                       sides=6, shape="point", axis=Y)
        S.cut(piece, (0, top - 0.06, z + lean), (0.35, 1, -0.3))       # a blunt top, slanted: a cut block, not a point
        S.split(piece, (0, base + 0.55 * (top - base), z), (0, 1, -0.3), tone="ice")


FINS = ((2.2, 0.85, 1.0, 16.0), (1.95, 0.74, 0.86, 9.0), (1.7, 0.6, 0.72, 3.0))    # y, reach, chord, tip lift in degrees


def fins():
    """Three swept fins a side, fanned: the inner half on the wing's upper bone, the outer, raked back to a tip and
    lifted, on the lower. Each lower fin is shorter in chord and flatter than the one above. The outer halves are
    pale on top (what the match camera sees), stone under."""
    for s, w in ((1, "wing1"), (-1, "wing2")):
        for y, reach, c, lift in FINS:
            mid = 0.25 + (reach - 0.25) * 0.5
            inner = [(0.14, -0.72 * c), (0.14, 0.74 * c), (mid, 0.56 * c), (mid, -0.68 * c)]
            outer = [(mid - 0.05, -0.68 * c), (mid - 0.05, 0.56 * c), (reach * 0.86, 0.2 * c), (reach, -0.3 * c - 0.1),
                     (reach * 0.94, -0.74 * c - 0.12)]
            back = FIN_Z - 0.3 * (1 - c)
            S.profile(f"{w}.upper", ("stone", "stone_dk", "keel"), inner, 0.12, origin=(0, y, back), u=X * s, v=Z, bevel=0.02)
            out = Vector((s * math.cos(math.radians(lift)), math.sin(math.radians(lift)), 0))
            hinge = Vector((s * (mid - 0.05), y + 0.02, back))
            S.profile(f"{w}.lower", ("ice", "stone", "stone_dk"), outer, 0.1, origin=hinge - out * (mid - 0.05), u=out, v=Z, bevel=0.02)


def puff(bone, centre, radii, lean=(0.0, 0.0), sides=8, turn=0.0, tones=MIST):
    """One billow: a round faceted dome with a flat foot, leaning out along its own axis (h03R's)."""
    c = Vector(centre)
    d = Vector((lean[0], 1.0, lean[1])).normalized()
    rx, ry, rz = radii
    side = Vector((math.cos(turn), 0, math.sin(turn)))
    return S.loft(bone, tones, [(c + d * (ry * h), rx * w, rz * w) for h, w in DOME], sides=sides, axis=d, side=side)


def clouds():
    """Few large billows: a collar of three round the keel (the vane rests on cloud, not on a block) and three trailing
    behind it on the bone `puffs` (they spread on the walk and are gone in the death)."""
    puff("body", (0.36, 0.84, 0.26), (0.36, 0.34, 0.36), (0.35, 0.25), turn=0.3)
    puff("body", (-0.36, 0.84, 0.26), (0.36, 0.34, 0.36), (-0.35, 0.25), turn=0.9)
    puff("body", (0.0, 0.84, -0.3), (0.44, 0.36, 0.36), (0.0, -0.35), turn=0.5)
    puff("puffs", (0.34, 1.54, -0.66), (0.4, 0.4, 0.4), (0.35, -0.2), turn=0.2)
    puff("puffs", (-0.34, 1.54, -0.66), (0.4, 0.4, 0.4), (-0.35, -0.2), turn=0.7)
    puff("puffs", (0.0, 1.66, -0.98), (0.38, 0.42, 0.4), (0.0, -0.45), turn=1.1)


# the funnel: (height of the bone and of the ribbon's tail, radius, half height of the strip, tone, tone of its lower
# half, degrees of arc, how much the radius grows tail to head: the upper arms open into a spiral seen from above). The HEIGHTS are the gust bones' (EXTRAS below): do not retune them. Each bone carries two opposite
# ribbons (half-turn symmetry: the clips' half turns close), head forward in the spin, tail to a point.
GUSTS = ((0.32, 0.46, 0.16, "gust2", "gust1", 165.0, 0.1), (0.74, 0.84, 0.25, "gust2", "gust1", 160.0, 0.2),
         (1.18, 1.1, 0.3, "gust3", "gust2", 140.0, 0.34), (1.62, 1.3, 0.32, "gust4", "gust3", 130.0, 0.36))
RISE, THICK, SLOPE = 0.26, 0.1, 1.0     # rise tail to head, half thickness, the cone's dr/dy


def ribbon(bone, y, radius, half, tone, low, arc, grow, start, n=10):
    """One ribbon of wind: a strip lying on the funnel's cone (tall along the slope, thin through it), rising along
    its arc, fat near the head and drawn out to a point at the tail; a point at each end. Its upper half takes `tone`,
    its lower half `low`, outside and inside: a ribbon with a lit edge, not a tube."""
    norm = math.hypot(SLOPE, 1.0)
    rings = []
    for i in range(n + 1):
        t = i / n
        a = math.radians(start + arc * t)
        out = Vector((math.sin(a), 0, math.cos(a)))
        w = t ** 0.6 * (1.0 if t < 0.8 else 1.0 - ((t - 0.8) / 0.2) ** 2)
        c = out * (radius * (1 + grow * (t - 0.7)) + SLOPE * RISE * (t - 0.5)) + Y * (y + RISE * t)
        up, face = (out * SLOPE + Y) / norm, (out - Y * SLOPE) / norm
        rings.append([c + up * (half * w), c + face * (THICK * w), c - up * (half * w), c - face * (THICK * w)])
    return S.skin(bone, low, rings, paint=lambda k, i: tone if i in (0, 3) else low)


def vortex():
    for i, (y, radius, half, tone, low, arc, grow) in enumerate(GUSTS, 1):
        for turn in (0.0, 180.0):
            ribbon(f"gust.{i}", y, radius, half, tone, low, arc, grow, 70.0 * i + turn)


def make():
    vane()
    for s in (1, -1):
        bolt(s)
    prow()
    crest()
    fins()
    clouds()
    vortex()


def joints():
    out = {}
    for s, w in ((1, "wing1"), (-1, "wing2")):
        out[f"{w}.upper"] = ((s * 0.2, 2.0, FIN_Z), (s * 0.7, 2.0, FIN_Z))
        out[f"{w}.lower"] = ((s * 0.7, 2.0, FIN_Z), (s * 1.15, 2.0, FIN_Z - 0.05))
    out["plate.1"] = ((0, 3.5, 0.5), (0, 4.3, 0.5))
    out["plate.2"] = ((0, 3.1, 0.02), (0, 3.55, 0.02))
    out["plate.3"] = ((0, 3.2, -0.55), (0, 3.5, -0.55))
    return out


GUST_BONES = tuple(f"gust.{i}" for i in range(1, len(GUSTS) + 1))
EXTRAS = [*((name, "body", (0, y, 0), (0, y + 0.3, 0)) for name, (y, *_) in zip(GUST_BONES, GUSTS)),
          ("puffs", "body", (0, 1.6, -0.9), (0, 1.9, -0.9))]


# ---------------------------------------------------------------- os clipes daqui (animate; poses e trilhas: unit_keys)
# Poses nos eixos da familia: (arfagem: o topo vai a frente, guinada: a frente vira para a esquerda (+x), rolagem: o
# lado esquerdo (+x) sobe, dx, dy, dz). As aletas: wing1 esta em +x, wing2 em -x (rolagem + sobe wing1, - sobe wing2).
IDLE_END, WALK_END, SPELL_END, DEATH_END = 48, 24, 24, 36
IDLE_SPIN = (720, 540, 540, 360)        # graus por laco do idle, de baixo para cima (meias voltas: o laco fecha)
WALK_SPIN = (720, 720, 540, 360)        # por laco do walk (metade do tempo: o dobro da velocidade)


def spins(rates, f, first, last, extra=0.0):
    return {name: rate * (f - first) / (last - first + 1) + extra for name, rate in zip(GUST_BONES, rates)}


def idle(f, first, last):
    """Flutua (sobe e desce 7 cm, balanca 2-3 graus), o funil gira e oscila para os lados, as aletas tremem."""
    a = 2 * math.pi * (f - first) / (last - first + 1)
    pose = {"root": (2 * math.sin(a), 0, 2.5 * math.sin(a + 1.0), 0, 0.07 * math.sin(a), 0),
            "wing1.lower": (0, 0, 5 * math.sin(2 * a)), "wing2.lower": (0, 0, -5 * math.sin(2 * a + 0.8))}
    for i, (name, yaw) in enumerate(spins(IDLE_SPIN, f, first, last).items(), 1):
        pose[name] = (0, yaw, 0, 0.05 * i * math.sin(a + 0.7 * i), 0, 0.05 * i * math.cos(a + 0.7 * i))
    return pose, {"sizes": {"puffs": 1 + 0.06 * math.sin(a)}}


def walk(f, first, last):
    """Inclina-se 13 graus para a frente, o funil gira o dobro e fica para tras e as nuvens arrastam."""
    a = 2 * math.pi * (f - first) / (last - first + 1)
    pose = {"root": (13 + 2 * math.sin(2 * a), 0, 3 * math.sin(a), 0, 0.06 * math.sin(2 * a), 0),
            "wing1.upper": (0, 14, 4 * math.sin(2 * a)), "wing2.upper": (0, -14, -4 * math.sin(2 * a + 0.6)),
            "puffs": (0, 0, 0, 0.05 * math.sin(a), -0.05, -0.25 + 0.05 * math.sin(2 * a))}
    for i, (name, yaw) in enumerate(spins(WALK_SPIN, f, first, last).items(), 1):
        pose[name] = (0, yaw, 0, 0.04 * i * math.sin(a + 0.7 * i), 0, -0.09 * i)
    return pose, {"sizes": {"puffs": 1.1}}


SPELL = {
    "root": [(1, (0, 0, 0, 0, 0, 0)), (7, (0, 0, 0, 0, 0.35, 0)), (18, (0, 0, 0, 0, 0.35, 0)), (24, (0, 0, 0, 0, 0, 0))],
    "turn": [(1, (0.0,)), (4, (0.0,)), (20, (360.0,))],
    "body": [(1, (0, 0, 0)), (6, (-10, 0, 0)), (18, (-10, 0, 0)), (24, (0, 0, 0))],
    "open": [(1, (1.0,)), (8, (1.45,)), (16, (1.45,)), (24, (1.0,))],
    "lift": [(1, (0.0,)), (7, (25.0,)), (18, (25.0,)), (24, (0.0,))],
}


def spell(f, first, last):
    """Sobe, da uma volta inteira no proprio eixo com o corpo para tras e as aletas erguidas, o redemoinho abre e volta."""
    v = {k: K.ease(t, f) for k, t in SPELL.items()}
    p, y, r, *move = v["root"]
    lift = v["lift"][0]
    pose = {"root": (p, v["turn"][0], r, *move), "body": v["body"], "wing1.upper": (0, 0, lift), "wing2.upper": (0, 0, -lift)}
    for i, (name, yaw) in enumerate(spins(IDLE_SPIN, f, first, last, v["turn"][0]).items(), 1):
        pose[name] = (0, yaw, 0, 0, 0.12 * i * (v["open"][0] - 1), 0)
    return pose, {"sizes": {**{name: v["open"][0] for name in GUST_BONES}, "puffs": 1 + 0.6 * (v["open"][0] - 1)}}


# a morte: o redemoinho acelera e incha (quadros 1-13), se desfaz (some ate 16) e as nuvens se espalham (somem ate 18);
# a laje treme, torce um pouco e tomba para TRAS (o vento que a sustinha a larga), descendo ate o chao (19), quica e
# assenta de costas, a face da frente (fenda ambar) para cima; a coroa se solta (9) e cai alem do topo; as aletas fecham
# contra as faces largas. Para tras e nao de lado: na camera do jogo a unidade olha para a pista, e uma laje deitada para o
# lado ficava em pe na tela (comprida para cima), lida como de pe; deitada ao longo da pista ela fica deitada na tela.
DEATH = {
    "root": [(1, (0, 0, 0)), (6, (-4, 10, 0)), (12, (-30, 20, 6)), (19, (-92, 20, 8)), (22, (-82, 20, 8)), (25, (-90, 20, 8))],
    "body": [(1, (0, 0, 0)), (3, (4, 0, 2)), (5, (-4, 0, -2)), (7, (3, 0, 2)), (9, (0, 0, 0))],
    "swirl": [(1, (0.0,)), (13, (540.0,))],
    "open": [(1, (1.0,)), (7, (1.5,)), (13, (1.7,)), (16, (H.GONE,))],
    "rise": [(1, (0.0,)), (13, (0.35,))],
    "cloud": [(1, (1.0,)), (8, (1.6,)), (14, (1.9,)), (18, (H.GONE,))],
    "drift": [(1, (0, 0, 0)), (18, (0, 0, 0, 0, 0.6, -0.5))],
    "fold": [(6, (0.0,)), (16, (82.0,))],
    "floor": [(1, (1.0,)), (8, (1.0,)), (19, (0.0,))],     # parte da altura de repouso que fica: chega ao chao no 19
    "loose": [(9, (0.0,)), (22, (1.0,))],
}


def death(f, first, last):
    v = {k: K.ease(t, f) for k, t in DEATH.items()}
    fold = v["fold"][0]
    pose = {"root": v["root"], "body": v["body"], "puffs": v["drift"], "wing1.upper": (0, 0, fold), "wing2.upper": (0, 0, -fold)}
    for i, (name, yaw) in enumerate(spins(IDLE_SPIN, f, first, last, v["swirl"][0]).items(), 1):
        pose[name] = (0, yaw, 0, 0, v["rise"][0] * i / len(GUSTS), 0)
    return pose, {"sizes": {**{name: v["open"][0] for name in GUST_BONES}, "puffs": v["cloud"][0]},
                  "floor": v["floor"][0], "loose": v["loose"][0]}


def attack(f, first, last):
    """O golpe e o da familia; aqui so o redemoinho continua girando."""
    return {name: (0, rate * (f - first) / IDLE_END, 0) for name, rate in zip(GUST_BONES, IDLE_SPIN)}, {}


# clipe -> (a pose do quadro, os ossos que ele toma (None = todos), o ultimo quadro quando o clipe e todo daqui)
CLIPS = {"idle": (idle, None, IDLE_END), "walk": (walk, None, WALK_END), "spell": (spell, None, SPELL_END),
         "death": (death, None, DEATH_END), "attack": (attack, GUST_BONES, None)}
CROWN_BONES = ("plate.1", "plate.2")
LANDED = {"plate.1": (1.4, 0.9, 35.0), "plate.2": (0.9, -1.2, -50.0)}    # (alem do topo, para o lado, giro) no chao


def depth(pb):
    return len(pb.parent_recursive)


def pose_frame(arm, rest, order, pose, ctl):
    bones = arm.pose.bones
    for name in order:
        bones[name].matrix_basis = K.basis(rest[name], pose.get(name, ()))
        size = ctl.get("sizes", {}).get(name, 1.0)
        bones[name].scale = (size, size, size)
    bpy.context.view_layer.update()


def grounded(arm, rest, meshes, rest_low, share):
    """Desce (ou sobe) a raiz para o vertice mais baixo ficar em share x a altura de repouso dele (0 = no chao)."""
    root = arm.pose.bones["root"]
    root.location = root.location + rest["root"].to_quaternion().inverted() @ Vector((0, 0, rest_low * share - H.AR._lowest(meshes)))
    bpy.context.view_layer.update()


def lowest_on(meshes, bone):
    """Altura do vertice mais baixo preso ao osso, na pose de agora."""
    graph = bpy.context.evaluated_depsgraph_get()
    low = float("inf")
    for o in meshes:
        group = o.vertex_groups.get(bone)
        if group is None:
            continue
        mine = {v.index for v in o.data.vertices if any(g.group == group.index and g.weight > 0.5 for g in v.groups)}
        ev = o.evaluated_get(graph)
        mesh = ev.to_mesh()
        low = min([low, *((ev.matrix_world @ v.co).z for v in mesh.vertices if v.index in mine)])
        ev.to_mesh_clear()
    return low


def landing(arm, rest, meshes, rest_low, order):
    """Onde cada bloco da coroa fica no chao: a partir de onde ele esta no fim da queda, mais alem do topo e para o lado,
    deitado como a laje, girado no chao, e assentado (o vertice mais baixo dele no chao)."""
    pose, ctl = death(DEATH_END, 1, DEATH_END)
    pose_frame(arm, rest, order, pose, ctl)
    grounded(arm, rest, meshes, rest_low, ctl["floor"])
    bones = arm.pose.bones
    centre = bones["body"].matrix.translation
    carried = {name: bones[name].matrix.copy() for name in CROWN_BONES}
    out = {}
    for name, (beyond, side, spin) in LANDED.items():
        m = carried[name]
        along = m.translation - centre
        along.z = 0
        along.normalize()
        place = m.translation + along * beyond + Vector((-along.y, along.x, 0)) * side
        place.z = 0.0
        out[name] = (Quaternion(Vector((0, 0, 1)), math.radians(spin)) @ m.to_quaternion(), place)
    loose(arm, rest, 1.0, carried, out)
    for name, (_, place) in out.items():
        place.z -= lowest_on(meshes, name)
    return out


def loose(arm, rest, w, carried, landed):
    """Os blocos da coroa soltos: de onde a laje os leva (w = 0) ao chao ao lado (w = 1), num arco."""
    bones = arm.pose.bones
    for name in CROWN_BONES:
        q1, place = landed[name]
        m = carried[name]
        world = m.to_quaternion().slerp(q1, w).to_matrix().to_4x4()
        world.translation = m.translation.lerp(place, w) + Vector((0, 0, 1.2 * math.sin(math.pi * w)))
        bones[name].matrix_basis = K.local(arm, rest, name, world)
        bpy.context.view_layer.update()


def bake(arm, act, rest, meshes, rest_low, landed):
    pose_at, taken, end = CLIPS[act.name]
    first, last = (1, end) if end else (int(round(v)) for v in act.frame_range)
    own = set(rest) if taken is None else set(taken)
    H._drop_keys(act, own)
    arm.animation_data.action = act
    bones, out = arm.pose.bones, {}
    order = sorted(own, key=lambda name: depth(bones[name]))
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        pose, ctl = pose_at(f, first, last)
        pose_frame(arm, rest, order, pose, ctl)
        if "floor" in ctl:
            grounded(arm, rest, meshes, rest_low, ctl["floor"])
        if ctl.get("loose", 0.0) > 0.0:
            loose(arm, rest, ctl["loose"], {name: bones[name].matrix.copy() for name in CROWN_BONES}, landed)
        out[f] = {name: bones[name].matrix_basis.copy() for name in own}
        if act.name == "death" and f in (first, 13, 19, last):
            print(f"O00E death f{f}: lowest={H.AR._lowest(meshes):.2f}", flush=True)
    return out


def animate(arm):
    """Chaveia os clipes daqui sobre os da familia."""
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    meshes = [o for o in bpy.data.objects if o.type == "MESH"]
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None
    bpy.context.view_layer.update()
    rest_low = H.AR._lowest(meshes)
    order = sorted(rest, key=lambda name: depth(arm.pose.bones[name]))
    landed = landing(arm, rest, meshes, rest_low, order)
    acts = [act for act in bpy.data.actions if act.name in CLIPS]
    baked = {act.name: bake(arm, act, rest, meshes, rest_low, landed) for act in acts}
    for act in acts:
        K.key(arm, act, baked[act.name])
        print(f"O00E {act.name}: frames={tuple(int(v) for v in act.frame_range)}", flush=True)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
        pb.scale = (1, 1, 1)
    arm.animation_data.action = None


H.build("o00E", "shard", PALETTE, make, joints(), extras=EXTRAS, keyed=animate)
