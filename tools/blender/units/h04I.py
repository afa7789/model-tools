"""Incubus (h04I, familia harpy), padrao de geometria v2.

    UNIT_SCRIPT=tools/v2/units/h04I.py OUT_ID=h04I-v2 tools/blender/hand_review.sh h04I harpy

Mesma identidade do original (tools/blender/units/h04I.py): demonio violeta de mascara dourada, chifres em lira de
ponta creme, aro verde entre as pontas, orelhas longas, gola de pele, capa oliva e uma crescente creme em cada mao (a
direita e arremessada). Juntas, pose, extras e argumentos do H.build sao os do original.

Construcao: tronco em V numa pele unica (peito a frente, cintura recolhida) com tres tons por faceta; ombro, cotovelo,
joelho e tornozelo com massa sobre o pivo; mascara, casco e punho em casco convexo de pontos desenhados; chifre numa
pele curva cortada em dois tons; crescente desenhada em perfil (lamina creme chanfrada, dorso escuro mais grosso);
capa numa pele curva que abraca os ombros, com manto claro no topo (o que a camera de partida ve) e barra em pontas.
"""
import math
import pathlib
import sys

from mathutils import Matrix, Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0x7A52A0, "skin_dk": 0x573A7A, "skin_lt": 0x9068B4, "mask": 0xB09848, "mask_dk": 0x7A682E,
    "horn": 0x3C2C3E, "cloak": 0x5A5230, "fur": 0x3E3824, "blade": 0xECE0C2, "blade_dk": 0xB8A982,
    "gem": 0x44F03C, "cord": 0x40303A,
    "mask_lt": 0xD2BA60, "cloak_lt": 0x8C8048, "cloak_dk": 0x453F26, "horn_lt": 0x58445A, "leg": 0x452E64,
}
FLESH = ("skin_lt", "skin", "skin_dk")
LOWER = ("skin", "skin_dk", "leg")
GOLD = ("mask_lt", "mask", "mask_dk")
HORN = ("horn_lt", "horn", "horn")

# metros do biped; 0,0034 m por pixel na frente e no perfil da prancha
LEG_X, HIP, KNEE, ANKLE = 0.24, 1.18, 0.58, 0.14
WAIST, NECK, TOP = 1.4, 2.16, 2.72
SH = (0.5, 2.05, 0.0)
EL = (0.72, 1.62, 0.02)        # bracos finos caidos ao lado do corpo, cotovelo dobrado: as laminas vao a frente dos quadris
HAND = (0.84, 1.26, 0.3)
HALO_Y, HALO_Z, HALO_R, HALO_TUBE = 3.1, -0.04, 0.39, 0.07   # playtest 2026-11-24: aro fino com brilho (era octógono de blocos 0,15 m)


THROWN, THROWN_L = "crescent", "crescent.L"      # a direita e arremessada em attack/attack3, a esquerda em attack2/attack3

# tronco: (altura, meia largura, meia profundidade a frente, atras)
CHEST = S.body([(1.36, 0.25, 0.19, 0.18), (1.5, 0.26, 0.2, 0.18), (1.72, 0.37, 0.27, 0.22), (1.92, 0.5, 0.32, 0.25),
                (2.06, 0.52, 0.28, 0.26), (2.16, 0.36, 0.22, 0.22), (2.26, 0.15, 0.15, 0.15)])
HIPS = S.body([(0.94, 0.2, 0.17, 0.17), (1.04, 0.33, 0.24, 0.24), (1.22, 0.34, 0.24, 0.24), (1.36, 0.27, 0.2, 0.19),
               (1.46, 0.24, 0.18, 0.17)])
# capa: (altura, meia largura, z das costas, quanto as bordas avancam em volta do corpo)
CAPE = [(2.2, 0.4, -0.25, 0.2), (1.9, 0.52, -0.31, 0.22), (1.5, 0.56, -0.4, 0.16), (1.1, 0.64, -0.52, 0.14), (0.78, 0.72, -0.64, 0.12)]


def mx(p, s):
    return (p[0] * s, p[1], p[2])


def both(points):
    """Os pontos e os seus espelhos (os do plano do meio uma vez so)."""
    return [mx(p, s) for p in points for s in ((1, -1) if p[0] else (1,))]


def head():
    S.loft("head", FLESH, [((0, y, 0.02), w, d) for y, w, d in ((2.12, 0.13, 0.14), (2.28, 0.2, 0.21), (2.5, 0.215, 0.22),
                                                               (2.66, 0.18, 0.19), (2.74, 0.09, 0.1))], sides=8, axis=Y)
    # mascara: placa em quilha, testa larga, queixo em ponta, aresta do nariz a frente
    mask = [(0, 2.14, 0.25), (0.1, 2.26, 0.25), (0.21, 2.46, 0.2), (0.21, 2.66, 0.16), (0.11, 2.8, 0.1), (0, 2.84, 0.13),
            (0, 2.56, 0.34), (0, 2.3, 0.33), (0.2, 2.46, 0.06), (0.18, 2.7, 0.02), (0, 2.22, 0.12), (0.12, 2.6, 0.27)]
    S.hull("head", GOLD, both(mask))
    for s in (-1, 1):
        S.box("head", "horn", (s * 0.105, 2.5, 0.262), (0.11, 0.05, 0.05), bevel=0.012,
              axes=(Vector((1, s * 0.35, -s * 0.5)), Y, Z))                                         # fenda do olho
        ear = [((s * 0.15, 2.46, 0.0), 0.11, 0.05), ((s * 0.4, 2.57, -0.03), 0.09, 0.04), ((s * 0.7, 2.68, -0.07), 0.0, 0.0)]
        S.loft("head", "skin_lt", ear, sides=4, shape="point", side=Y, front=Z)                    # orelha longa
        horn = [((0.1, 2.6, 0.0), 0.15), ((0.36, 2.72, -0.03), 0.14), ((0.6, 2.84, -0.07), 0.125), ((0.73, 3.06, -0.12), 0.105),
                ((0.69, 3.28, -0.15), 0.07), ((0.6, 3.48, -0.18), 0.0)]
        piece = S.loft("head", "horn", [(mx(c, s), r) for c, r in horn], sides=5)
        low, _ = S.split(piece, (0, 3.08, 0), (-s * 0.25, 1, 0), tone="blade")                      # ponta creme
        S.tritone(low, HORN)
    # aro verde deitado entre os chifres, fino e redondo como o halo do Holy Warrior (h074: tubo de 0,14 m, o mais
    # fino que ainda lê no zoom de partida). Fica onde o jogo acende o aro de luz (ring: em assets/unit_juice.tsv):
    # na linha do pino head, a 28% do caminho do pino head ao top, com a borda de fora logo dentro do raio da luz
    # (14% da altura do modelo).
    ring = [(HALO_R * math.sin(i * math.pi / 8), HALO_Y, HALO_Z + HALO_R * math.cos(i * math.pi / 8)) for i in range(17)]
    H.chain("head", "gem", ring, [(HALO_TUBE, HALO_TUBE)] * 17, sides=6)


def cape_w(p):
    """Capa macia: ombros na spine, barra na pelvis para nao virar uma tabua rigida quando o tronco inclina no arremesso."""
    if p[1] >= 1.95:
        return {"spine": 1.0}
    if p[1] <= 1.45:
        return {"pelvis": 1.0}
    t = (p[1] - 1.45) / 0.5
    return {"spine": t, "pelvis": 1.0 - t}


def cape_row(y, w, z, wrap, thick=0.07):
    """Secao da capa em metros: um arco que abraca as costas, as duas bordas avancando `wrap`."""
    back = [(-w, wrap), (-w * 0.62, 0.03), (0, -0.03), (w * 0.62, 0.03), (w, wrap)]
    inner = [(a * 0.93, b + thick) for a, b in reversed(back)]
    return ((0, y, z), back + inner)


def cape():
    rows = [cape_row(*r) for r in CAPE]
    S.split(S.loft("spine", "cloak", rows, axis=Y, side=X, front=Z), (0, 1.78, 0), (0, 1, 0.3), tone="cloak_lt")
    for piece in [p for p, _ in H.PIECES if p["tone"] in ("cloak", "cloak_lt")]:
        H.soft(piece, cape_w)
    y, w, z, _ = CAPE[-1]
    for x, half, drop in ((-0.47, 0.24, 0.3), (0.0, 0.27, 0.42), (0.47, 0.24, 0.3)):                 # barra em tres pontas
        S.profile("pelvis", "cloak_dk", [(-half, 0.12), (half, 0.12), (half * 0.2, -drop)], 0.08,
                  origin=(x, y, z + 0.005 + abs(x) * 0.12), u=X, v=Vector((0, 1, 0.36)))
    # gola de pele: pedra irregular em volta do pescoco, com duas pontas caindo sobre os ombros
    S.hull("spine", "fur", S.ring_points([((0, 2.08, -0.02), 0.44, 0.3, 0.36), ((0, 2.2, -0.02), 0.5, 0.33, 0.4),
                                          ((0, 2.36, 0.0), 0.24, 0.2, 0.24)], sides=9, axis=Y), jitter=0.07, seed=4)
    for i in range(7):                                                                              # tufos largos, para tras e para os lados
        a = math.radians(-90 + (i - 3) * 38)
        out = Vector((math.cos(a), 0, math.sin(a) * 0.85))
        root = Vector((0, 2.2, -0.03)) + out * 0.36
        S.loft("spine", "fur", [(root, 0.13, 0.1), (root + out * (0.3 + 0.06 * (i % 2)) + Vector((0, -0.2, 0)), 0.0, 0.0)],
               sides=4, side=out.cross(Y), front=Y)


def torso():
    S.loft("spine", FLESH, [CHEST(y) for y in (1.36, 1.5, 1.72, 1.92, 2.06, 2.16, 2.26)], sides=10, **CHEST.frame)
    S.loft("pelvis", ("skin", "skin", "skin_dk"), [HIPS(y) for y in (0.94, 1.04, 1.22, 1.36, 1.46)], sides=10, **HIPS.frame)
    # peitoral: uma placa em escudo, larga em cima, em ponta no esterno
    plate = [(0.4, 1.99, 0.2), (0.38, 1.8, 0.21), (0, 1.68, 0.27), (0, 2.02, 0.3), (0.2, 1.9, 0.345), (0, 1.84, 0.36),
             (0.3, 1.9, 0.1), (0, 1.9, 0.1)]
    S.hull("spine", "skin_lt", both(plate))
    setting = S.box("spine", "cord", (0, 1.9, 0.34), (0.27, 0.31, 0.1), bevel=0.04)
    S.box("spine", "gem", (0, 1.9, 0.38), (0.17, 0.21, 0.08), bevel=0.03, taper=0.6)
    return setting


def legs(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x * 0.95, HIP + 0.04, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE + 0.04, 0))
    S.joint(f"thigh.{side}", "skin_dk", hip, 0.2, 0.2, grow=1.05)
    S.limb(f"thigh.{side}", ("skin", "skin", "skin_dk"), hip, knee, (0.19, 0.21), (0.125, 0.135), bend=(s * 0.02, 0, 0.035), swell=1.12)
    S.joint(f"shin.{side}", "leg", knee + Vector((0, 0, 0.02)), 0.13, 0.135, grow=1.12)
    S.limb(f"shin.{side}", "leg", knee, ankle, (0.125, 0.13, 0.15), (0.08, 0.09), bend=(0, 0, -0.045), swell=1.22)
    S.joint(f"foot.{side}", "leg", ankle, 0.09, 0.09, grow=1.2)
    hoof = [(-0.1, 0.0, -0.15), (0.1, 0.0, -0.15), (-0.085, 0.22, -0.1), (0.085, 0.22, -0.1), (-0.13, 0.0, 0.26), (0.13, 0.0, 0.26),
            (-0.07, 0.0, 0.38), (0.07, 0.0, 0.38), (-0.1, 0.25, 0.06), (0.1, 0.25, 0.06), (-0.06, 0.1, 0.38), (0.06, 0.1, 0.38)]
    S.hull(f"foot.{side}", HORN, [(x + a, b, c) for a, b, c in hoof])                                # casco em cunha


def arms(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, hd = Vector(mx(SH, s)), Vector(mx(EL, s)), Vector(mx(HAND, s))
    S.joint(up, FLESH, sh + Vector((s * 0.02, 0.02, 0)), 0.17, 0.17, grow=1.15)                      # ombro
    S.limb(up, "skin", sh, el, (0.15, 0.16), (0.1, 0.105), swell=1.12)
    S.joint(fore, "skin_dk", el, 0.105, 0.11, grow=1.12)                                             # cotovelo
    S.limb(fore, "skin", el, hd, 0.11, 0.085, swell=1.1)
    S.joint(fore, "cord", hd.lerp(el, 0.2), 0.105, 0.105, grow=1.15, axis=hd - el, squash=0.6)       # bracelete
    S.joint(fore, "skin_lt", hd + Vector((0, -0.04, 0.03)), 0.105, 0.105, grow=1.1, n=12)            # punho fechado no cabo


# crescente em perfil, (a frente, para cima) a partir do punho: dorso convexo por fora, fio concavo por dentro
EDGE_OUT = [(-0.07, -0.14), (-0.06, -0.42), (0.05, -0.7), (0.26, -0.9), (0.54, -0.96), (0.82, -0.87), (1.0, -0.68), (1.08, -0.42)]
EDGE_IN = [(0.92, -0.56), (0.76, -0.62), (0.57, -0.61), (0.42, -0.53), (0.31, -0.41), (0.23, -0.27), (0.17, -0.14)]
BACK_IN = [(0.98, -0.63), (0.81, -0.8), (0.55, -0.88), (0.29, -0.83), (0.11, -0.66), (0.01, -0.41), (0.0, -0.14)]


def blade(s, side):
    """Crescente na mao (creme): o cabo atravessa o punho, a lamina desce, curva para a frente e sobe em gancho."""
    bone, hd = THROWN if side == "R" else THROWN_L, mx(HAND, s)      # cada uma no seu osso: as duas sao arremessadas
    origin = Vector((hd[0], hd[1] - 0.05, hd[2] + 0.04))
    S.profile(bone, "blade", EDGE_OUT + EDGE_IN, 0.075, origin=origin, u=Z, v=Y, bevel=0.012)         # chapa fina: lâmina, não cauda
    S.profile(bone, "horn", EDGE_OUT + BACK_IN, 0.1, origin=origin, u=Z, v=Y, bevel=0.025)       # dorso por fora da curva
    S.lathe(bone, "cord", origin + Vector((0, 0.2, -0.12)), origin + Vector((0, -0.2, 0.02)),
            [(0.0, 0.0), (0.07, 0.06), (0.06, 0.5), (0.085, 0.86), (0.1, 1.0), (0.0, 1.06)], sides=6)  # cabo e guarda


def make():
    head()
    torso()
    cape()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
        blade(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(SH, s), mx(EL, s))
        out[f"forearm.{side}"] = (mx(EL, s), mx(HAND, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def calm_throw(arm):
    """Acalma o mergulho de 20 graus da spine no throw_side (na camera de partida fazia o corpo alto parecer encolher)."""
    import bpy
    from mathutils import Quaternion
    act = bpy.data.actions.get("attack")
    if not act:
        return
    arm.animation_data.action = act
    first, last = (int(round(v)) for v in act.frame_range)
    pb = arm.pose.bones["spine"]
    qs = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        qs[f] = Quaternion((1, 0, 0, 0)).slerp(pb.rotation_quaternion.copy(), 0.45)
    for f, q in qs.items():
        pb.rotation_quaternion = q
        pb.keyframe_insert("rotation_quaternion", frame=f)
    pb.rotation_quaternion = (1, 0, 0, 0)
    arm.animation_data.action = None


def _spell_seduction(f, first, last, _hit):
    """Abre os dois braços em leque assimétrico na sedução (cast_staff levantava ambos simétricos à frente, empilhando
    as crescentes de perfil e alinhando a direita de topo sobre o tronco na câmera de partida)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-12, 10, 0), "head": sc(10, -10, 0),
        "arm.L": sc(-48, 12, 48), "forearm.L": sc(-34, 10, 18),
        "arm.R": sc(-10, -28, -82), "forearm.R": sc(-14, -22, -26),
    }, {}


FLIP = Matrix.Diagonal((-1.0, 1.0, 1.0, 1.0))      # o espelho esquerda/direita (x da Blender)
SPIN = 360.0        # graus da pirueta do attack3, toda na armada: o corpo volta de frente antes de soltar


def _twin(name):
    """O osso do outro lado (a crescente da direita e a da esquerda tambem)."""
    if name in (THROWN, THROWN_L):
        return THROWN_L if name == THROWN else THROWN
    if name[-2:] in (".L", ".R"):
        return name[:-1] + ("R" if name[-1] == "L" else "L")
    return name


def _both_arms(right, left):
    """Pose do arremesso duplo: cada lado do seu golpe (a direita do attack, a esquerda do espelho), o meio no meio."""
    out = {}
    for name, m in right.items():
        if name == THROWN_L or name.endswith(".L"):
            out[name] = left[name]
        elif name == THROWN or name.endswith(".R"):
            out[name] = m
        else:
            out[name] = _blend(m, left[name])
    return out


def _deforms(arm, act):
    """{frame: {bone: deform}}: o que cada osso faz com a malha em repouso (pose . repouso^-1), quadro a quadro."""
    import bpy
    arm.animation_data.action = act
    first, last = (int(round(v)) for v in act.frame_range)
    rest = {pb.name: pb.bone.matrix_local for pb in arm.pose.bones}
    out = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        out[f] = {pb.name: pb.matrix @ rest[pb.name].inverted() for pb in arm.pose.bones}
    arm.animation_data.action = None
    return out


def _bases(arm, deform):
    """As poses locais (matrix_basis) que dao esses deforms: B = R^-1 . Dpai^-1 . D . R."""
    out = {}
    for pb in arm.pose.bones:
        r = pb.bone.matrix_local
        up = deform[pb.parent.name].inverted() if pb.parent else Matrix.Identity(4)
        out[pb.name] = r.inverted() @ up @ deform[pb.name] @ r
    return out


def _mirrored(deform):
    """O golpe espelhado: cada osso faz o espelho do que o seu gemeo fazia (a malha e simetrica)."""
    return {name: FLIP @ deform[_twin(name)] @ FLIP for name in deform}


def _blend(a, b):
    """Meio caminho entre duas poses locais (o tronco do arremesso duplo: as duas torcoes se anulam)."""
    la, qa, sa = a.decompose()
    lb, qb, sb = b.decompose()
    return Matrix.LocRotScale(la.lerp(lb, 0.5), qa.slerp(qb, 0.5), sa.lerp(sb, 0.5))


def _spun(arm, pose, f, first, hit):
    """A pirueta do attack3 nos ossos sem pai: uma volta inteira na vertical, suavizada, da partida ate 2 quadros antes
    do golpe (o corpo de frente quando as laminas saem)."""
    t = min(1.0, max(0.0, (f - first) / max(hit - 2 - first, 1)))
    turn = Matrix.Rotation(math.radians(SPIN * t * t * (3 - 2 * t)), 4, "Z")
    for pb in (pb for pb in arm.pose.bones if not pb.parent):
        r = pb.bone.matrix_local
        pivot = Matrix.Translation(r.translation)
        pose[pb.name] = r.inverted() @ pivot @ turn @ pivot.inverted() @ r @ pose[pb.name]


def _twin_throws(arm):
    """attack2 (a esquerda arremessada: o attack espelhado) e attack3 (as duas de uma vez numa pirueta: cada braco do
    seu lado, tronco no meio dos dois), copias do attack ja calmo: mesmo comprimento, mesmo contato, as laminas somem
    no golpe e voltam no ultimo quarto como no attack (hand_unit._thrown, levado pelo espelho)."""
    import bpy
    act = bpy.data.actions["attack"]
    hit = int(act["contact"])
    first = int(round(act.frame_range[0]))
    frames = _deforms(arm, act)
    lefty = {f: _bases(arm, _mirrored(d)) for f, d in frames.items()}
    righty = {f: _bases(arm, d) for f, d in frames.items()}
    both = {}
    for f, pose in righty.items():
        mixed = _both_arms(pose, lefty[f])
        _spun(arm, mixed, f, first, hit)
        both[f] = mixed
    for name, keys in (("attack2", lefty), ("attack3", both)):
        clip = act.copy()
        clip.name = name
        for cb in (cb for layer in clip.layers for st in layer.strips for cb in st.channelbags):
            for fc in list(cb.fcurves):
                cb.fcurves.remove(fc)
        K.key(arm, clip, keys, contact=hit)
        assert int(clip["contact"]) == hit, name
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def animate(arm):
    calm_throw(arm)
    _twin_throws(arm)
    K.overlay(arm, {"spell": (_spell_seduction, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


# ataca à distância (5,2) arremessando uma crescente: cada uma no seu osso, some no golpe e volta no fim do clipe
# (hand_unit._thrown na direita do attack; _twin_throws leva isso à esquerda no attack2 e às duas no attack3); fora
# do clipe que a arremessa a lâmina fica na mão (throw_side usa free=stance, spell abre ambas as lâminas)
THROW = [(bone, f"forearm.{side}", mx(HAND, sg), mx(tuple(c + d for c, d in zip(HAND, (0.0, -0.3, 0.52))), sg))
         for bone, side, sg in ((THROWN, "R", -1), (THROWN_L, "L", 1))]
H.build("h04I", "harpy", PALETTE, make, joints(), extras=THROW, thrown=THROWN,
        hand="R:0.00,1.08,-0.55;L:0.00,0.95,-0.48", keyed=animate)
