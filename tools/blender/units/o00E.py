"""Greater Elemental Of Wind (o00E): medido em artifacts/model-sheets/refs/o00E/sheet.jpg (familia shard).

    blender -b --factory-startup -P tools/blender/units/o00E.py -- <out.glb>

Escala da prancha: 0.0041 m por pixel (figura de ~3.9 m). No perfil da prancha a frente e a ESQUERDA (o
topo mais alto da coroa). Um monolito de pedra (body) fino de frente e largo de perfil, com veio ambar nas
faces estreitas, coroa de pilares escalonados (plate.*), tres aletas planas de cada lado (wing1/wing2: a
parte de dentro no upper, a de fora no lower), nuvens em fileira embaixo e a quilha preta em ponta.

Em volta, um redemoinho (gust.1-4, ossos proprios): quatro faixas de vento em funil sob e ao redor da laje, cada uma
dois arcos opostos, que giram sem parar. Os clipes idle, walk, spell e death sao chaveados aqui (animate, por
hand_unit.build(keyed=)); o attack e o da familia (keyed_pulse) com o redemoinho girando por cima.
- idle: a laje flutua e balanca, o funil gira e oscila (2 s, em laco).
- walk: inclina-se para a frente, o funil gira o dobro e fica para tras, as aletas varridas, as nuvens arrastadas.
- spell (a unidade nao conjura: so aparece como fidget do idle): sobe, da uma volta inteira no proprio eixo e o
  redemoinho abre e volta.
- death: o redemoinho incha e se desfaz (as faixas abrem e somem, as nuvens se espalham e somem), a coroa se solta e
  cai alem do topo, as aletas fecham contra a laje e a laje tomba para tras, de costas no chao.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Quaternion, Vector  # noqa: E402

import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # cores lidas da prancha
    # camera de partida: laje em pedra media (era branca sobre nuvem branca), fenda laranja larga
    "stone": 0x93A8C2, "stone_dk": 0x586884, "ice": 0xCDEEF2, "keel": 0x3A3B41, "keel_lt": 0x55565E,
    "amber": 0xF28A1C, "cloud": 0xA9B5BE, "cloud_lt": 0xD4EDF2,
    # o redemoinho: vento quase branco e um ciano mais fundo, alternados (leem sobre o chao cinza e a pedra azulada)
    "gust": 0xE6FBFF, "gust_dk": 0x5EC4D4,
}

FIN_Y = (2.2, 1.95, 1.7)        # aleta de cima (mais longa) para a de baixo
FIN_REACH = (0.85, 0.74, 0.6)     # mais curtas: de cima nao tapam as faces largas da laje
FIN_Z = -0.38                   # centro das aletas no eixo da frente
CROWN = [  # (bone, z, base, topo, meia largura em z): blocos em degraus so na frente, o da frente com o dobro dos outros
    ("plate.1", 0.72, 3.45, 4.6, 0.17), ("plate.1", 0.3, 3.35, 3.98, 0.15), ("plate.2", -0.1, 3.0, 3.42, 0.15),
]
SLASH = [(2.95, -0.5), (2.2, 0.12), (2.0, -0.14), (1.25, 0.48)]     # (y, z) do rasgo laranja nas faces largas


def puff(c, r, tone="cloud", bone="body"):
    """Bola facetada de nuvem: dois troncos, cintura larga no meio."""
    x, y, z = c
    H.frustum(bone, tone, (x, y - r * 0.8, z), (x, y, z), (r * 0.62, r * 0.62), (r, r), sides=6)
    H.frustum(bone, tone, (x, y, z), (x, y + r * 0.8, z), (r, r), (r * 0.6, r * 0.6), sides=6)


def monolith():
    """A laje: base que estreita, corpo cheio, ombro chanfrado no topo."""
    H.frustum("body", "stone_dk", (0, 0.9, 0.0), (0, 1.7, 0.0), (0.2, 0.62), (0.25, 0.7), sides=4)
    H.frustum("body", "stone", (0, 1.65, 0.0), (0, 2.6, 0.12), (0.25, 0.7), (0.26, 0.72), sides=4)
    # topo em cunha: a laje tomba e sobe para a frente, cai para tras (da a frente e quebra a caixa)
    H.frustum("body", "stone", (0, 2.55, 0.12), (0, 3.7, 0.56), (0.26, 0.72), (0.2, 0.26), sides=4)
    xs = (0.0, 0.05, -0.04, 0.06)      # fenda laranja larga, torta, nas duas faces estreitas
    ys = (0.95, 1.5, 2.0, 2.6)
    H.chain("body", "amber", [(x, y, 0.72 + 0.1 * (y - 1.65) * (y > 1.65)) for x, y in zip(xs, ys)], [(0.15, 0.04)] * 4, sides=4)
    H.frustum("body", "amber", (0.06, 2.6, 0.84), (0, 3.6, 0.8), (0.15, 0.04), (0.15, 0.04), sides=4)
    H.chain("body", "amber", [(x, y, -0.74 + 0.1 * (y - 1.65) * (y > 1.65)) for x, y in zip(xs, ys)], [(0.15, 0.04)] * 4, sides=4)
    # a fenda continua na face de cima (o chanfro de tras da cunha), da coroa ate a face de tras
    H.frustum("body", "amber", (0, 3.72, 0.3), (0, 2.6, -0.63), (0.17, 0.05), (0.17, 0.05), sides=4)
    for s in (-1, 1):       # e rasga as duas faces largas em zigue-zague: a pista mostra a unidade de lado
        H.chain("body", "amber", [(s * 0.265, y, z) for y, z in SLASH], [(0.04, 0.18)] * 3 + [(0.04, 0.06)], sides=4)


def keel():
    # leva seq: o bloco escuro sob a laje lia PEDESTAL. A quilha vira uma ponta de pedra que afina logo (a mesma pedra
    # da laje, nao preta), envolta por um anel de nuvem clara: a laje pousa na nuvem, nao num bloco
    H.frustum("body", "stone_dk", (0, 1.0, 0.0), (0, 0.72, 0.06), (0.2, 0.66), (0.12, 0.34), sides=4)
    H.frustum("body", "stone_dk", (0, 0.74, 0.06), (0, 0.3, 0.2), (0.12, 0.34), (0.02, 0.05), sides=4)
    for x, z, r, tone in ((0.34, 0.3, 0.3, "cloud_lt"), (-0.34, 0.3, 0.3, "cloud_lt"), (0.0, 0.62, 0.28, "cloud"),
                          (0.36, -0.22, 0.3, "cloud"), (-0.36, -0.22, 0.3, "cloud")):
        puff((x, 0.86, z), r, tone)


def crown():
    for bone, z, base, top, hz in CROWN:
        # pilares mais largos que a laje, separados, cada um com um tampo claro grosso: os degraus leem de lado e de cima
        H.frustum(bone, "stone_dk", (0, base, z), (0, top - 0.3, z), (0.36, hz * 1.2), (0.32, hz), sides=4)
        H.frustum(bone, "ice", (0, top - 0.32, z), (0, top, z), (0.34, hz * 1.15), (0.2, hz * 0.7), sides=4)
    # proa de âmbar na frente, no alto: diz para onde ela olha (o rastro de nuvem fica atrás)
    H.frustum("body", "amber", (0, 2.95, 0.74), (0, 2.78, 1.24), (0.24, 0.24), (0.07, 0.07), sides=6)


def fins():
    for s, w in ((1, "wing1"), (-1, "wing2")):
        for y, reach in zip(FIN_Y, FIN_REACH):
            mid = 0.25 + (reach - 0.25) * 0.5
            H.frustum(f"{w}.upper", "stone_dk", (s * 0.2, y, FIN_Z), (s * mid, y, FIN_Z), (0.06, 0.72), (0.05, 0.6), sides=4)
            H.frustum(f"{w}.lower", "stone", (s * (mid - 0.05), y, FIN_Z), (s * reach, y, FIN_Z - 0.05),
                      (0.05, 0.6), (0.02, 0.3), sides=4)
            H.frustum(f"{w}.lower", "ice", (s * mid, y + 0.04, FIN_Z), (s * reach, y + 0.04, FIN_Z - 0.05),
                      (0.025, 0.5), (0.01, 0.22), sides=4)


def clouds():
    """Três tufos grandes fundidos ATRÁS da laje, cinza-azulados (o mais claro por cima), no alto: nada em fila na base.
    No osso `puffs`: se espalham ao andar e somem na morte."""
    for s in (-1, 1):
        puff((s * 0.36, 1.62, -0.62), 0.36, bone="puffs")
    puff((0, 1.56, -1.0), 0.32, bone="puffs")
    puff((0, 1.86, -0.78), 0.26, "cloud_lt", bone="puffs")
    puff((0, 1.5, -1.34), 0.2, bone="puffs")


# o redemoinho em funil: (altura, raio, meia largura radial, tom); cada faixa sao dois arcos opostos de ARC graus
# (simetria de meia volta: um laco de clipe fecha com meias voltas), cabeca grossa na frente do giro, cauda fina
GUSTS = ((0.32, 0.46, 0.10, "gust"), (0.74, 0.84, 0.13, "gust_dk"), (1.18, 1.1, 0.15, "gust"), (1.62, 1.3, 0.15, "gust_dk"))
ARC, RISE, THICK = 150.0, 0.2, 0.06       # graus de cada arco, quanto o arco sobe da cauda a cabeca, meia espessura


def band(bone, tone, y, radius, width, start):
    """Um arco de vento: tira chata (larga no plano, fina na vertical) que sobe RISE ao longo do arco; a cabeca
    (t = 1, adiante no sentido do giro de guinada positiva) e grossa, a cauda afina."""
    n = 12
    bm = bmesh.new()
    rings = []
    for i in range(n + 1):
        t = i / n
        a = math.radians(start + ARC * t)
        w = width * (0.2 + 0.8 * t ** 0.6)
        h = THICK * (0.4 + 0.6 * t ** 0.6)
        yy = y + RISE * t
        rings.append([bm.verts.new(H.to_blender((r * math.sin(a), yy + dy, r * math.cos(a))))
                      for r, dy in ((radius - w, -h), (radius + w, -h), (radius + w, h), (radius - w, h))])
    for lo, hi in zip(rings, rings[1:]):
        for k in range(4):
            bm.faces.new((lo[k], lo[(k + 1) % 4], hi[(k + 1) % 4], hi[k]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return H._piece(bm, bone, tone)


def vortex():
    for i, (y, radius, width, tone) in enumerate(GUSTS, 1):
        for half in (0.0, 180.0):
            band(f"gust.{i}", tone, y, radius, width, 40.0 * i + half)


def make():
    monolith()
    keel()
    crown()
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
