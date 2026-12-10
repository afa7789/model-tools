"""Elemental Of Water (h02X), v2: passe leve de acabamento sobre tools/blender/units/h02X.py (familia wraith).

    blender -b --factory-startup -P tools/v2/units/h02X.py -- <out.glb>

SAIDA LATERAL: o usuario gosta do original e compara os dois antes de instalar. Mesma onda, mesmas medidas, mesma
paleta, mesmos enfeites nos mesmos lugares. So muda o acabamento:
- poca: os 6 discos empilhados viram UMA pele lobada com o mesmo contorno (S.skin);
- corpo: os mesmos aneis numa pele so, com o topo da crista no tom "pool" da propria paleta (massa grande
  ganha topo mais claro) e a ponta do gancho fechada redonda em vez de cortada reta;
- jorros: as duas peles de cada braco fecham em meia esfera sobre o cotovelo (junta sobre o pivo), sem o degrau
  que a sobra reta deixava quando o cotovelo dobra.
Texto do original:

Leva sequencial (2026-11-19): o do MEIO dos tres de agua, no kit hand_parts_water (uma pele continua por volume,
sombreada redonda). Uma arrebentacao: parede de onda mais alta e bem mais larga que a do h02W, que enrola a frente com uma linha
comprida de espuma por cima; bracos em jorro claros a frente. Um tom mais fundo que o
h02W (o h02Y e o vagalhao: mais alto, mais escuro, com cauda de onda e coroa).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

import hand_parts_water as W  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # agua-marinha um tom mais funda que a do h02W; poca ciano, espuma quase branca so nas cristas
    "deep": 0x0E4450, "body_dk": 0x146274, "body": 0x1A8498, "lt": 0x58C8D2, "foam": 0xEAF8F4, "pool": 0x2A98AE,
}
K_SCALE, HEIGHT = 0.99, 2.7
W.setup(K_SCALE, HEIGHT)

# (y, z) do centro de cada anel e (meia largura, meia espessura): base larga que afina na cintura e abre numa onda
# arqueada com crista afunilada (base em y=0.0 fundida na poca, sem fresta no perfil)
BODY = [((0.0, -0.20), (1.06, 0.92)), ((0.32, -0.24), (0.90, 0.84)), ((0.72, -0.24), (0.72, 0.72)),
        ((1.15, -0.16), (0.64, 0.62)), ((1.6, -0.02), (0.70, 0.56)), ((1.96, 0.16), (0.74, 0.48)),
        ((2.28, 0.38), (0.68, 0.38)), ((2.52, 0.68), (0.58, 0.28)), ((2.64, 1.02), (0.48, 0.22))]
HOOK = [((2.64, 1.02), (0.48, 0.22)), ((2.54, 1.32), (0.42, 0.17)), ((2.32, 1.46), (0.34, 0.13)), ((2.12, 1.4), (0.22, 0.08))]
# bracos em jorro saindo do flanco e abrindo ligeiramente a frente com espuma nas pontas
SH = {"L": (0.54, 1.44, 0.08), "R": (-0.54, 1.44, 0.08)}
EL = {"L": (0.82, 1.04, 0.38), "R": (-0.82, 1.04, 0.38)}
WR = {"L": (0.88, 0.72, 1.02), "R": (-0.88, 0.72, 1.02)}


TOP_FROM, TOP_TO = 5, 9      # aneis do corpo entre os quais o dorso leva o tom de topo (onde a pele vira para cima)


def wave(rings, sides=16, top="pool", tone="body"):
    """O corpo: os MESMOS aneis de W.mass (mesmos vertices), numa pele so, redonda e mole pela altura como a
    do kit de agua; as facetas viradas para cima (o dorso da crista, o que a camera de partida ve) no tom `top`. A
    ponta do gancho fecha num anel menor em vez de terminar cortada reta."""
    k = K_SCALE
    centres = [H.to_blender((0.0, y * k, z * k)) for (y, z), _ in rings]
    frames = W._frames(centres)
    pts = []
    for (u, v), c, (_, (ru, rv)) in zip(frames, centres, rings):
        pts.append([c + u * ru * k * math.cos(2 * math.pi * (j + 0.5) / sides)
                    + v * rv * k * math.sin(2 * math.pi * (j + 0.5) / sides) for j in range(sides)])
    (u, v), (_, (ru, rv)) = frames[-1], rings[-1]
    d = (centres[-1] - centres[-2]).normalized()
    for step, shrink in ((0.05, 0.72), (0.08, 0.34)):      # ponta arredondada
        c = centres[-1] + d * step * k
        pts.append([c + u * ru * k * shrink * math.cos(2 * math.pi * (j + 0.5) / sides)
                    + v * rv * k * shrink * math.sin(2 * math.pi * (j + 0.5) / sides) for j in range(sides)])
    bm = bmesh.new()
    vs = [[bm.verts.new(p) for p in ring] for ring in pts]
    quads = [bm.faces.new((a[j], a[(j + 1) % sides], b[(j + 1) % sides], b[j])) for a, b in zip(vs, vs[1:]) for j in range(sides)]
    caps = [bm.faces.new(vs[0][::-1]), bm.faces.new(vs[-1])]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.normal_update()
    back = sides // 4               # o ponto mais atras de cada anel fica entre back - 1 e back
    lit = set()         # dorso da crista: desce em V pelo meio das costas, sobe ate os flancos (a luz de cima numa onda)
    for ring_i in range(TOP_FROM, TOP_TO + 1):
        for j in range(sides // 2):
            if ring_i >= TOP_FROM + min(abs(j - (back - 1)), abs(j - back)):
                lit.add(vs[ring_i][j])
    light = []          # a divisa de tom corre por arestas e diagonais (nunca em degraus de faceta inteira)
    for face in quads:
        on = [vert in lit for vert in face.verts]
        if sum(on) == 3:            # um canto fora: corta a diagonal que o isola
            odd = on.index(False)
            new, _ = bmesh.utils.face_split(face, face.verts[(odd + 1) % 4], face.verts[(odd + 3) % 4])
            light.append(face if face.verts[odd] in new.verts else new)
        elif all(on):
            light.append(face)
    capped = set(caps)
    smooth = {}         # normal de cada vertice na pele INTEIRA: os dois tons sombreiam como uma superficie so
    for vert in bm.verts:
        n = sum((f.normal * f.calc_area() for f in vert.link_faces if f not in capped), Vector())
        smooth[tuple(round(c, 5) for c in vert.co)] = n.normalized()
    bmesh.ops.triangulate(bm, faces=caps, ngon_method="EAR_CLIP")
    bm.faces.index_update()
    chosen = {face.index for face in light}
    parts = S._parts(bm, "spine", [top if face.index in chosen else tone for face in bm.faces])
    for part in parts:
        H.soft(H.rounded(part), W.flow)
        for poly in part.data.polygons:
            poly.use_smooth = True
        part.data.normals_split_custom_set_from_vertices([smooth[tuple(round(c, 5) for c in v.co)] for v in part.data.vertices])
    return parts


def pool(radius, lobes, tone="pool", inner="body_dk", points=48):
    """A poca de W.puddle com o mesmo contorno (disco + lobos), numa pele lobada so em vez de seis discos
    empilhados; a mancha molhada de dentro fica como era."""
    k = K_SCALE
    discs = [(0.0, 0.0, radius)] + [(math.sin(math.radians(deg)) * dist, math.cos(math.radians(deg)) * dist, r) for deg, dist, r in lobes]

    def reach(angle, scale):
        dx, dz = math.sin(angle), math.cos(angle)
        best = 0.0
        for cx, cz, r in discs:
            along, r = cx * dx + cz * dz, r * scale
            off2 = cx * cx + cz * cz - along * along
            if off2 < r * r:
                best = max(best, along + math.sqrt(r * r - off2))
        return best

    def ring(y, scale):
        out = []
        for j in range(points):
            angle = 2 * math.pi * j / points
            r = reach(angle, scale) * k
            out.append((math.sin(angle) * r, y * k, math.cos(angle) * r))
        return out
    S.skin("root", tone, [ring(0.0, 1.0), ring(0.07, 0.86)])
    H.frustum("root", inner, (0.0, 0.0, 0.0), (0.0, 0.1 * k, 0.0), (radius * 0.7 * k,) * 2, (radius * 0.7 * 0.86 * k,) * 2, sides=12)


ROUND_END = (35, 62, 82)      # graus sobre a meia esfera do cotovelo


def _dome(centre, direction, r):
    """Aneis de meia esfera de raio r centrada em `centre`, abrindo para `direction`."""
    out = []
    for deg in ROUND_END:
        a = math.radians(deg)
        out.append((tuple(centre[i] + direction[i] * r * math.sin(a) for i in range(3)), (r * math.cos(a),) * 2))
    return out


def jet(side, shoulder, elbow, wrist, r, tone="body", foam=None):
    """W.jet com as mesmas medidas (ombro, meio, cotovelo, punho de respingo, bola de espuma); so as duas pontas que
    se cruzam no cotovelo passam de sobra reta a meia esfera sobre o pivo: dobrado, o cotovelo nao mostra degrau."""
    arm, fore = f"arm.{side}", f"forearm.{side}"
    down = (Vector(elbow) - Vector(shoulder)).normalized()
    ahead = (Vector(wrist) - Vector(elbow)).normalized()
    mid = tuple((shoulder[i] + elbow[i]) / 2 for i in range(3))
    W.loft(arm, tone, [(shoulder, (r * 1.2, r * 1.2)), (mid, (r * 1.08, r * 1.08)), (elbow, (r, r))] + _dome(elbow, down, r), 10, None)
    tip = (wrist[0], wrist[1] - r * 0.7, wrist[2] + r * 0.6)
    end = (wrist[0], wrist[1] - r * 1.5, wrist[2] + r * 1.0)
    W.loft(fore, tone, _dome(elbow, -ahead, r)[::-1] + [(elbow, (r, r)), (tuple((elbow[i] + wrist[i]) / 2 for i in range(3)), (r * 1.1, r * 1.1)),
                                                        (wrist, (r * 1.45, r * 1.45)), (tip, (r * 1.3, r * 1.3)), (end, (r * 0.5, r * 0.5))], 10, None)
    if foam:
        W.ball(fore, foam, (wrist[0], wrist[1] - r * 0.3, wrist[2] + r * 1.5), r * 0.8, weigh=None)


def make():
    pool(0.95, [(40, 0.82, 0.34), (140, 0.8, 0.34), (220, 0.78, 0.32), (305, 0.82, 0.34), (0, 1.02, 0.3)])
    wave(BODY + HOOK[1:])                  # onda afinada na cintura e arqueada na crista
    W.lip(2.62, 1.18, 0.50, 0.20, drops=3)  # espuma quebrando na crista com gotas
    for s in (-1, 1):                      # pequenos borrifos nos ombros da onda
        W.ball("spine", "lt", (s * 0.64, 1.88, 0.24), 0.22)
        W.ball("spine", "foam", (s * 0.68, 2.02, 0.34), 0.13)
    for side in "LR":
        jet(side, SH[side], EL[side], WR[side], 0.25, tone="lt", foam="foam")


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


def _clear_bones(act, bones):
    for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
        for fc in [fc for fc in cb.fcurves if fc.data_path.startswith("pose.bones") and fc.data_path.split('"')[1] in bones]:
            cb.fcurves.remove(fc)


def _wave_idle(f, first, last, hit):
    """Base plantada na poca (sem fresta no perfil); a onda respira e ondula pela coluna, crista e jorros."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    b = (1 - math.cos(2 * a)) / 2
    return {
        "base": (0.0, 4.0 * math.sin(a), 0.0),
        "spine": (5.0 * b + 3.0 * math.sin(a), 4.0 * math.sin(a - 0.5), 4.0 * math.sin(a)),
        "head": (8.0 * b, 0.0, 3.0 * math.sin(a - 0.6)),
        "arm.L": (-6.0 * b + 8.0 * math.sin(a), 0.0, 6.0 * b),
        "arm.R": (-6.0 * b - 8.0 * math.sin(a), 0.0, -6.0 * b),
        "forearm.L": (-8.0 * math.sin(2 * a - 0.6), 0.0, 0.0),
        "forearm.R": (-8.0 * math.sin(2 * a - 0.3), 0.0, 0.0),
    }, {}


def _wave_walk(f, first, last, hit):
    """Base escorregando rente a poca (sem fresta no perfil) enquanto a onda inclina a frente e os jorros varrem."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s2 = math.sin(2 * a)
    return {
        "base": (0.0, 10.0 * math.sin(a), 0.0, 0.12 * math.sin(a), 0.0, 0.08 * s2),
        "spine": (14.0 + 6.0 * s2, -6.0 * math.sin(a - 0.4), 8.0 * math.sin(a)),
        "head": (8.0 + 6.0 * s2, 0.0, -4.0 * math.sin(a)),
        "arm.L": (12.0 + 18.0 * math.sin(a), 8.0 * math.sin(a), 10.0 + 8.0 * math.sin(a)),
        "arm.R": (12.0 - 18.0 * math.sin(a), 8.0 * math.sin(a), -10.0 + 8.0 * math.sin(a)),
        "forearm.L": (10.0 + 12.0 * math.sin(a - 0.7), 0.0, 0.0),
        "forearm.R": (10.0 - 12.0 * math.sin(a - 0.7), 0.0, 0.0),
    }, {}


# morte: a onda ergue um instante e desaba verticalmente sobre a propria poca (base fica PLANA, nunca vira disco em pe
# nem mergulha abaixo do chao), achatando e esparramando o corpo, a crista de espuma e os jorros numa poca larga e rasa.
_SPILL_TRACKS = {
    "base": [(1.0, (0, 0, 0, 0, 0, 0)), (2.0, (0, 0, 0, 0, 0, -0.04)), (3.3, (0, 0, 0, 0, 0, 0.14)),
             (4.8, (0, 0, 0, 0, 0, 0.34)), (6.0, (0, 0, 0, 0, 0, 0.40)), (10.0, (0, 0, 0, 0, 0, 0.38))],
    "spine": [(1.0, (0, 0, 0)), (2.0, (-14, 0, 0)), (3.3, (18, 0, 0)), (4.8, (24, 0, 0)),
              (6.0, (26, 0, 0)), (10.0, (24, 0, 0))],
    "head": [(1.0, (0, 0, 0)), (2.0, (-12, 0, 0)), (3.3, (-14, 0, 0)), (4.8, (-26, 0, 0)),
             (6.0, (-30, 0, 0)), (10.0, (-28, 0, 0))],
    "arm.L": [(1.0, (0, 0, 0)), (2.0, (-24, -12, 18)), (3.3, (-8, -20, 38)), (4.8, (-4, -26, 52)),
              (10.0, (-4, -26, 52))],
    "arm.R": [(1.0, (0, 0, 0)), (2.0, (-24, 12, -18)), (3.3, (-8, 20, -38)), (4.8, (-4, 26, -52)),
              (10.0, (-4, 26, -52))],
    "forearm.L": [(1.0, (0, 0, 0)), (2.0, (-14, 0, 10)), (3.3, (-22, -10, 16)), (4.8, (-30, -14, 20)),
                  (10.0, (-30, -14, 20))],
    "forearm.R": [(1.0, (0, 0, 0)), (2.0, (-14, 0, -10)), (3.3, (-22, 10, -16)), (4.8, (-30, 14, -20)),
                  (10.0, (-30, 14, -20))],
}
_SPILL_SCALE = {
    "base": [(1.0, (1.0, 1.0, 1.0)), (2.0, (1.04, 1.03, 1.04)), (3.3, (1.28, 0.52, 1.32)),
             (4.8, (1.56, 0.15, 1.64)), (6.0, (1.60, 0.14, 1.68)), (10.0, (1.58, 0.145, 1.66))],
    "spine": [(1.0, (1.0, 1.0, 1.0)), (2.0, (1.02, 1.04, 1.02)), (3.3, (1.16, 0.66, 1.18)),
              (4.8, (1.24, 0.36, 1.28)), (6.0, (1.28, 0.34, 1.32)), (10.0, (1.26, 0.35, 1.30))],
    "head": [(1.0, (1.0, 1.0, 1.0)), (3.3, (1.12, 0.72, 1.12)), (4.8, (1.22, 0.42, 1.24)), (10.0, (1.22, 0.42, 1.24))],
    "arm.L": [(1.0, (1.0, 1.0, 1.0)), (3.3, (1.08, 0.90, 0.80)), (4.8, (1.18, 0.82, 0.42)), (10.0, (1.18, 0.82, 0.42))],
    "arm.R": [(1.0, (1.0, 1.0, 1.0)), (3.3, (1.08, 0.90, 0.80)), (4.8, (1.18, 0.82, 0.42)), (10.0, (1.18, 0.82, 0.42))],
}


def _wave_cast(f, first, last, _hit):
    """Feitico de onda simetrico e escultural: a onda estufa mantendo a base na poca enquanto OS DOIS jorros de espuma
    sobem bem altos e arqueados para cima-frente acima da crista (nunca haste reta de um lado so)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.26, (1.0,)), (0.70, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "base": (0.0, 0.0, 0.0),
        "spine": sc(-12.0, 0.0, 0.0),
        "head": sc(-14.0, 0.0, 0.0),
        "arm.L": sc(-86.0, -10.0, 24.0),
        "arm.R": sc(-86.0, 10.0, -24.0),
        "forearm.L": sc(-12.0, -8.0, 10.0),
        "forearm.R": sc(-12.0, 8.0, -10.0),
    }, {}


def spill_flat(arm):
    """Cola a base na poca no idle/walk, ergue os dois jorros no spell e derrete a onda inteira na morte."""
    w_bones = ("base", "spine", "head", "arm.L", "arm.R", "forearm.L", "forearm.R")
    K.overlay(arm, {"idle": (_wave_idle, w_bones), "walk": (_wave_walk, w_bones), "spell": (_wave_cast, w_bones)})
    act = bpy.data.actions["death"]
    first, last = (int(round(v)) for v in act.frame_range)
    _clear_bones(act, set(w_bones) | {"root"})
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    frames = {}
    for f in range(first, last + 1):
        d = 1.0 + (f - first) * 9.0 / max(last - first, 1)
        frames[f] = {}
        for name in w_bones:
            m = K.basis(rest[name], K.ease(_SPILL_TRACKS[name], d))
            sx, sy, sz = K.ease(_SPILL_SCALE[name], d) if name in _SPILL_SCALE else (1.0, 1.0, 1.0)
            frames[f][name] = m @ Matrix.Diagonal((sx, sy, sz, 1.0))
    K.key(arm, act, frames)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None
    H._grounded(arm, act, {1: 1.0, 2: 1.0, 3: 0.35, 4: 0.0, 5: 0.0}, "base")


H.build("h02X", "wraith", PALETTE, make, joints(), hand="L:-;R:-", keyed=spill_flat)
