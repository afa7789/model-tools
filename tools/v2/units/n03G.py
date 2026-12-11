"""Ironpaw Militia (n03G), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n03G.py OUT_ID=n03G-v2 tools/blender/hand_review.sh n03G biped

The junior form of the panda soldier (n03G -> n03J -> n03O), in n03O's construction: one skinned pear trunk whose
rust belly, cream sash and maroon vest are flat bands of the same skin, a hull skull with muzzle and wrapping eye
patches, a joint on every pivot, a turned jade hat pushed back so the white face shows from the match camera (the
dark ears stand through it), a turned back barrel and canteen. The pike-rifle is designed between the original's
butt wedge and blade tip. Constants, joints, the keyed clips and the build call are the original's
(tools/blender/units/n03G.py), unchanged.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a light step of vest and slate and a dark step of the hat
    "fur": 0xDDDFE8, "fur_dk": 0xC4C7D2, "patch": 0x50566A, "ear": 0x4A4F5E, "nose": 0x34343E, "eye": 0x5CD25C,
    "hat": 0x2C6A5A, "hat_dk": 0x1F4E42, "hat_lt": 0x3F8872, "hat_rim": 0xE6DDB8, "brass": 0xF0B428,
    "vest": 0x6A3328, "vest_lt": 0x824436, "cream": 0xE8D8B0, "belly": 0xA85A40,
    "arm": 0x434858, "arm_dk": 0x383D4B, "arm_lt": 0x666E82, "leg": 0x4F5565, "paw": 0x3F4452,
    "wood": 0xB0733E, "wood_dk": 0x4F3222, "steel": 0x6A6866, "blade": 0xCFD8D6,
    "barrel": 0x7B6A55, "barrel_lt": 0x94836C, "band": 0x4A3E34, "flask": 0xB0A08A, "cap": 0x5A4A38,
}

HIP, WAIST, NECK, TOP = 0.8, 1.15, 1.9, 2.6
KNEE, ANKLE, LEG_X = 0.42, 0.14, 0.35
SH_X, SH_Y = 0.55, 1.88
# papel fwd (idle_fwd / walk_fwd): fuzil-pique em guarda, atravessado à frente da barriga. O corpo é um barril de raio
# ~0,62: a linha antiga (coronha no quadril esquerdo, ponta à frente) passava POR DENTRO do tronco, e a madeira só
# aparecia quando um golpe tirava o fuzil dali. Agora a mão de trás (E) segura ao lado do quadril, a da frente (D) adiante
# da barriga, e a linha inteira passa por fora do colete (CLEAR); a ponta sobe até a altura do rosto.
GRIP_L, GRIP_R = Vector((0.84, 1.36, 0.10)), Vector((0.28, 1.50, 0.88))
AXIS = (GRIP_R - GRIP_L).normalized()
BUTT, TIP = GRIP_L - AXIS * 0.55, GRIP_L + AXIS * 2.60        # 3,15 m: madeira e aço passam da aba do chapéu (raio 0,76)
ELBOW = {"L": (0.96, 1.52, -0.38), "R": (-0.34, 1.60, 0.44)}
WRIST = {"L": tuple(GRIP_L + Vector((0.04, 0.05, 0))), "R": tuple(GRIP_R + Vector((-0.05, 0.05, 0)))}
CLEAR = min((BUTT.lerp(TIP, t / 40).x ** 2 + BUTT.lerp(TIP, t / 40).z ** 2) ** 0.5 for t in range(41))
assert CLEAR > 0.70, CLEAR     # colete 0,60 + meia coronha

# the trunk: (height, half width, half depth front, back): a pear, the belly ahead, never wider than the rifle allows
BODY = S.body([(0.46, 0.34, 0.32, 0.32), (0.66, 0.56, 0.56, 0.5), (0.86, 0.64, 0.64, 0.54), (1.14, 0.65, 0.63, 0.54),
               (1.5, 0.62, 0.58, 0.5), (1.78, 0.6, 0.46, 0.44), (1.96, 0.46, 0.36, 0.36), (2.06, 0.26, 0.24, 0.24)])
ROWS = (0.46, 0.66, 0.86, 1.14, 1.5, 1.78, 1.96, 2.06)
BANDS = ("belly", "belly", "cream", None, None, None, "cream")       # None: the vest, toned by facet
HAT_TILT = math.radians(26)
HAT_A = Vector((0, 2.257, 0.05))       # on the crown: the axis through the skull (middle z 0.17), the brim under its top
HAT_D = Vector((0, math.cos(HAT_TILT), -math.sin(HAT_TILT)))     # pushed back and tipped: the face shows
SLATE = ("arm_lt", "arm", "arm_dk")
ACROSS = Vector((AXIS.z, 0, -AXIS.x)).normalized()      # level, across the rifle


def torso():
    rings = [S.ring_points([BODY(t)], sides=12, **BODY.frame) for t in ROWS]
    weights = []
    for t in ROWS:
        k = min(max((t - 1.0) / 0.3, 0.0), 1.0)
        weights.append({b: w for b, w in (("pelvis", 1 - k), ("spine", k)) if w > 0})
    S.skin("spine", ("vest_lt", "vest", "belly"), rings, paint=lambda k, i: BANDS[k], weights=weights)
    # the back barrel: turned staves, two broad dark hoops, a pale lid
    a, b = (0, 1.12, -0.66), (0, 1.86, -0.66)
    S.lathe("spine", ("barrel_lt", "barrel", "band"), a, b,
            [(0.18, 0.0), (0.24, 0.03), (0.3, 0.3), (0.31, 0.5), (0.3, 0.7), (0.24, 0.97), (0.18, 1.0)], sides=8)
    for t in (0.2, 0.8):
        S.lathe("spine", "band", a, b, [(0.26, t - 0.09), (0.315, t - 0.07), (0.315, t + 0.07), (0.26, t + 0.09)], sides=8)
    S.box("spine", "band", (0, 1.5, -0.44), (0.4, 0.44, 0.2), bevel=0.05)        # the saddle that carries it
    # canteen on the belt, left hip
    S.lathe("pelvis", "flask", (0.68, 0.5, -0.3), (0.68, 0.92, -0.3), [(0.1, 0.0), (0.2, 0.2), (0.23, 0.5), (0.16, 0.8), (0.0, 0.82)], sides=8)
    S.lathe("pelvis", "cap", (0.68, 0.82, -0.3), (0.68, 0.98, -0.3), [(0.11, 0.0), (0.1, 0.7), (0.0, 1.0)], sides=6)


def head():
    f = 0.05        # the face stands ahead of the hat's front edge, so the match camera sees white under the brim
    skull = S.ball((0, 2.14, 0.12 + f), (0.45, 0.3, 0.38), n=20)
    skull += [Vector((s * 0.43, 2.02, 0.2 + f)) for s in (-1, 1)] + [Vector((s * 0.2, 1.9, z)) for s in (-1, 1) for z in (-0.1, 0.2)]
    S.hull("head", "fur", skull)
    S.loft("head", "fur_dk", [((0, 2.06, 0.4 + f), 0.22, 0.14), ((0, 2.04, 0.62 + f), 0.17, 0.11), ((0, 2.03, 0.69 + f), 0.1, 0.07)],
           sides=6, side=S.X, front=S.Y)
    S.box("head", "nose", (0, 2.08, 0.69 + f), (0.15, 0.1, 0.07), bevel=0.02)
    for s in (-1, 1):
        patch = S.ball((s * 0.21, 2.2, 0.42 + f), (0.15, 0.125, 0.09), n=12)
        S.hull("head", "patch", [*patch, Vector((s * 0.43, 2.08, 0.24 + f)), Vector((s * 0.41, 2.2, 0.26 + f))])
        S.box("head", "eye", (s * 0.2, 2.21, 0.495 + f), (0.09, 0.06, 0.04), bevel=0.012)
        ear = HAT_A + HAT_D * 0.27 + Vector((s * 0.34, 0, 0))
        S.hull("head", "ear", S.ball(ear, (0.15, 0.16, 0.1), n=12, axis=HAT_D))       # through the hat, as the sheet draws them
    a, b = HAT_A, HAT_A + HAT_D * 0.46
    S.lathe("head", "hat_dk", a, b, [(0.2, -0.1), (0.56, -0.03), (0.59, 0.04), (0.4, 0.1)], sides=10)        # jade underside
    S.lathe("head", "hat_rim", a, b, [(0.4, 0.03), (0.6, 0.035), (0.61, 0.1), (0.4, 0.14)], sides=10)        # cream edge only
    S.lathe("head", "hat", a, b, [(0.3, 0.08), (0.615, 0.085), (0.57, 0.2), (0.3, 0.62), (0.2, 0.62)], sides=10)
    S.lathe("head", "hat_lt", a, b, [(0.2, 0.5), (0.31, 0.56), (0.3, 0.64), (0.12, 0.82), (0.0, 0.84)], sides=10)
    S.lathe("head", "brass", a, b, [(0.15, 0.76), (0.12, 0.88), (0.0, 1.0)], sides=6)


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = (x, HIP, 0), (x, KNEE, 0.01), (x, ANKLE, 0)
    S.limb(f"thigh.{side}", "leg", hip, knee, (0.31, 0.32), (0.26, 0.27), swell=1.05)
    S.joint(f"shin.{side}", "leg", knee, 0.26, 0.26, grow=1.08)
    S.limb(f"shin.{side}", "leg", knee, ankle, (0.26, 0.27), (0.24, 0.25))
    foot = S.loft(f"foot.{side}", "paw", [((x, 0.13, zz), w, up, 0.13) for zz, w, up in
                                         ((-0.26, 0.17, 0.08), (-0.14, 0.26, 0.17), (0.2, 0.28, 0.15), (0.4, 0.23, 0.07), (0.47, 0.14, 0.02))],
                  sides=8, side=S.X, front=S.Y, axis=S.Z)
    S.cut(foot, (0, 0.015, 0), (0, -1, 0))


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up, "arm_lt", sh + Vector((-s * 0.04, -0.02, 0)), 0.23, 0.23, grow=1.04, squash=0.9)
    S.limb(up, SLATE, sh, el, (0.215, 0.23), (0.205, 0.215), swell=1.04)
    S.joint(fore, "arm", el, 0.21, 0.21, grow=1.05)
    S.limb(fore, "arm_dk", el, wr, (0.205, 0.215), (0.19, 0.2))
    S.hull(fore, "paw", S.ball(el.lerp(wr, 1.02), (0.22, 0.2, 0.22), n=12, axis=wr - el))


def rifle():
    b = "forearm.L"
    frame = {"side": ACROSS, "front": S.Y}

    def at(d, up=0.0):
        return GRIP_L + AXIS * d + Vector((0, up, 0))
    H.frustum(b, "wood_dk", at(-0.55), at(-0.12), (0.13, 0.25), (0.12, 0.15), sides=4)       # the original's butt wedge
    S.loft(b, "wood", [(at(-0.14), 0.12, 0.15), (at(0.3), 0.165, 0.17), (at(0.62), 0.16, 0.15), (at(1.2), 0.15, 0.14), (at(1.86), 0.14, 0.13)],
           sides=6, **frame)
    S.loft(b, "steel", [(at(0.14, 0.1), 0.06, 0.06), (at(0.2, 0.12), 0.11, 0.1), (at(0.52, 0.13), 0.1, 0.095), (at(0.62, 0.12), 0.07, 0.075),
                        (at(1.94, 0.10), 0.06, 0.065)], sides=6, **frame)
    S.lathe(b, "brass", at(1.76), at(1.96), [(0.14, 0.0), (0.19, 0.15), (0.19, 0.85), (0.14, 1.0)], sides=6)
    leaf = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    S.loft(b, "blade", [(at(1.9), 0.08, 0.06), (at(2.04), 0.17, 0.08), (at(2.42), 0.14, 0.07)], outline=leaf, **frame)
    H.frustum(b, "blade", at(2.42), at(2.60), (0.14, 0.07), (0.04, 0.03), sides=4)           # the original's tip


def make():
    head()
    torso()
    for s, side in S.SIDES:
        arm(s, side)
        leg(s, side)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.04), (s * LEG_X, 0.06, 0.46))
    return out


COIL = (-14.0, -10.0)       # graus: tronco para trás e ombro da coronha recuado na preparação da estocada
LUNGE = 34.0              # graus: na estocada o tronco gira para o outro lado e leva o fuzil atravessado até a linha do alvo
SLIDE = tuple(i / 20 for i in range(20, -11, -1) if abs(i) >= 6)      # onde a mão direita pode segurar: frações do caminho do punho esquerdo ao seu punho de repouso (negativo: na coronha)
REACH = 0.99
MISS = {}       # por clipe: o pior quadro, metros entre o punho direito e o ponto do fuzil que ele busca
ARMS = ("arm.L", "forearm.L", "arm.R", "forearm.R")


def _b(v):
    """(x, cima, frente) do script -> eixos da armadura."""
    return Vector((v[0], -v[2], v[1]))


def _local(arm, name, turn, parent=None):
    """A rotação própria do osso para que ele gire `turn` (no espaço de repouso do tronco), dado o giro do pai."""
    rest = arm.data.bones[name].matrix_local.to_3x3()
    turn = turn.to_matrix() if parent is None else parent.to_matrix().inverted() @ turn.to_matrix()
    return (rest.inverted() @ turn @ rest).to_quaternion()


def _thrust(arm):
    """Os dois ossos do braço esquerdo na estocada: o fuzil TRANSLADA sobre a própria linha (o antebraço, onde ele está
    preso, não gira) até o cotovelo, que estava atrás do ombro, passar para a frente dele."""
    from mathutils import Quaternion
    axis = _b(AXIS)
    elbow = _b(Vector(ELBOW["L"]) - Vector((SH_X, SH_Y, 0)))
    turn = elbow.rotation_difference(elbow - axis * 2 * elbow.dot(axis))
    return _local(arm, "arm.L", turn), _local(arm, "forearm.L", Quaternion(), turn)


def _in_trunk(arm, name):
    """A matriz do osso como se o tronco estivesse em repouso."""
    spine = arm.pose.bones["spine"]
    return spine.bone.matrix_local @ spine.matrix.inverted() @ arm.pose.bones[name].matrix


def _on_rifle(arm):
    """Punho direito sobre o fuzil: no ponto de repouso se o braço alcança, senão escorrega pela linha (SLIDE)."""
    bones = arm.data.bones
    fore = _in_trunk(arm, "forearm.L") @ bones["forearm.L"].matrix_local.inverted()
    here, rest = bones["forearm.L"].tail_local, bones["forearm.R"].tail_local
    shoulder = bones["arm.R"].head_local
    span = (bones["arm.R"].length + bones["forearm.R"].length) * REACH
    spots = [fore @ here.lerp(rest, s) for s in SLIDE]
    return next((p for p in spots if (p - shoulder).length <= span), min(spots, key=lambda p: (p - shoulder).length))


def _hold_right(arm):
    """Braço direito por dois ossos até o ponto do fuzil (_on_rifle), cotovelo para fora e para baixo."""
    bones = arm.data.bones
    upper, fore = bones["arm.R"], bones["forearm.R"]
    shoulder = upper.head_local
    to = _on_rifle(arm) - shoulder
    clip = arm.animation_data.action.name
    MISS[clip] = max(MISS.get(clip, 0.0), to.length - (upper.length + fore.length) * REACH)
    reach = min(to.length, (upper.length + fore.length) * REACH)
    line = to.normalized()
    along = (upper.length ** 2 - fore.length ** 2 + reach ** 2) / (2 * reach)
    out = Vector((-0.6, 0.2, -1.0))
    out = (out - line * out.dot(line)).normalized()
    elbow = line * along + out * math.sqrt(max(upper.length ** 2 - along ** 2, 0.0))
    turn = (upper.tail_local - upper.head_local).rotation_difference(elbow)
    bend = (fore.tail_local - fore.head_local).rotation_difference(line * reach - elbow)
    arm.pose.bones["arm.R"].rotation_quaternion = _local(arm, "arm.R", turn)
    arm.pose.bones["forearm.R"].rotation_quaternion = _local(arm, "forearm.R", bend, turn)


def _about(arm, name, x, z):
    """Giro próprio do osso: z graus em torno da vertical, x em torno do eixo dos ombros."""
    from mathutils import Quaternion
    frame = arm.data.bones[name].matrix_local.to_3x3().inverted()
    return Quaternion(frame @ Vector((0, 0, 1)), math.radians(z)) @ Quaternion(frame @ Vector((1, 0, 0)), math.radians(x))


def _track(keys, at):
    """O valor de uma trilha [(quadro, valor)] no quadro `at`, linear entre as chaves."""
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f0 <= at <= f1:
            return v0 + (v1 - v0) * (at - f0) / max(1, f1 - f0)
    return keys[0][1] if at < keys[0][0] else keys[-1][1]


# estocada, em quadros a partir do contato: a guarda recolhe (COIL), o golpe sai em quatro amostras que aceleram
# (era um quadro só: um salto), encosta, cede um pouco (o coice de quem bateu) e volta
STAB_COIL = [(-8, 0.0), (-4, 1.0), (-3, 0.85), (-2, 0.5), (-1, 0.15), (0, 0.0)]
STAB_GO = [(-4, 0.0), (-3, 0.08), (-2, 0.28), (-1, 0.6), (0, 1.0), (1, 1.0), (3, 0.9), (6, 0.86), (9, 0.6), (14, 0.0)]


def _stab(arm, act):
    """A estocada inteira, chaveada pela unidade. stab_2h arma com a mão ao lado do peito: nesta figura sem pescoço e de
    chapéu largo o fuzil subia à altura do rosto, por baixo da aba; e leva a mão de TRÁS ao alcance máximo, onde a da
    frente não chega ao fuzil (ficava 1,3 m fora dele). Aqui a preparação é a própria guarda, com o tronco recuado e
    torcido; no golpe o tronco gira para o outro lado, o fuzil corre sobre a própria linha e a mão direita escorrega até
    a coronha. `act["contact"]` é o quadro do golpe: fica como a família o marcou."""
    import bpy
    from mathutils import Quaternion
    pbs, scene = arm.pose.bones, bpy.context.scene
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    hit = int(act["contact"])
    was = {}
    for f in range(first, last + 1):        # como a família chaveou, antes de qualquer chave nova mexer nas curvas
        scene.frame_set(f)
        was[f] = {name: pbs[name].rotation_quaternion.copy() for name in ("spine", "head")}
    thrust = _thrust(arm)
    coil, lunge, face = _about(arm, "spine", *COIL), _about(arm, "spine", 0.0, LUNGE), _about(arm, "head", 0.0, -LUNGE)
    for f in range(first, last + 1):
        scene.frame_set(f)
        k, back = _track(STAB_GO, f - hit), _track(STAB_COIL, f - hit)
        for name, to in zip(ARMS[:2], thrust):
            pbs[name].rotation_quaternion = Quaternion().slerp(to, k)
        pbs["spine"].rotation_quaternion = was[f]["spine"] @ Quaternion().slerp(coil, back) @ Quaternion().slerp(lunge, k)
        pbs["head"].rotation_quaternion = was[f]["head"] @ Quaternion().slerp(face, k)
        bpy.context.view_layer.update()
        _hold_right(arm)
        for name in (*ARMS, "spine", "head"):
            pbs[name].keyframe_insert("rotation_quaternion", frame=f)


def _aim(arm, wrist, axis, near):
    """Os dois ossos do braço esquerdo com o fuzil ao longo de `axis` e o punho o mais perto de `wrist` que o braço deixa
    (espaço de repouso do tronco). O fuzil está preso ao antebraço: resta o giro em torno da própria linha, escolhido
    para o cotovelo cair à distância do braço (e perto de `near`, o do quadro anterior). Devolve também o cotovelo."""
    from mathutils import Quaternion
    bones = arm.data.bones
    upper, fore = bones["arm.L"], bones["forearm.L"]
    shoulder, reach = upper.head_local, upper.length
    base = _b(AXIS).rotation_difference(axis)
    best = None
    for step in range(72):
        turn = Quaternion(axis, math.radians(step * 5)) @ base
        elbow = wrist - turn @ (fore.tail_local - fore.head_local)
        cost = abs((elbow - shoulder).length - reach) * 4 + (elbow - near).length
        best = min(best, (cost, step, turn, elbow), key=lambda c: c[:2]) if best else (cost, step, turn, elbow)
    _, _, turn, elbow = best
    elbow = shoulder + (elbow - shoulder).normalized() * reach
    swing = (upper.tail_local - upper.head_local).rotation_difference(elbow - shoulder)
    return _local(arm, "arm.L", swing), _local(arm, "forearm.L", turn, swing), elbow


def _leaned(arm):
    """Quanto o tronco girou desde o repouso (com a bacia e a raiz): para mirar no mundo, não no tronco."""
    spine = arm.pose.bones["spine"]
    return (spine.matrix @ spine.bone.matrix_local.inverted()).to_3x3()


def _posed(arm, act, keys, world=()):
    """Chaveia o braço do fuzil por poses (linha do fuzil, punho) dadas no tronco, [(quadro a partir do contato, nome)],
    misturadas entre as chaves; as de `world` miram no mundo (o tronco inclinado da família não as leva ao chão). A mão
    direita segue no fuzil (_hold_right)."""
    import bpy
    pbs, scene = arm.pose.bones, bpy.context.scene
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    hit = int(act["contact"]) if "contact" in act else first
    near = arm.data.bones["forearm.L"].head_local.copy()
    for f in range(first, last + 1):
        scene.frame_set(f)
        lean = _leaned(arm).inverted()
        at = min(max(f - hit, keys[0][0]), keys[-1][0])
        (f0, a), (f1, b) = next((p, q) for p, q in zip(keys, keys[1:]) if p[0] <= at <= q[0])
        t = (at - f0) / max(1, f1 - f0)
        line = {n: (lean @ _b(POSES[n][0]) if n in world else _b(POSES[n][0])).normalized() for n in (a, b)}
        axis = line[a].slerp(line[b], t)
        wrist = _b(POSES[a][1]).lerp(_b(POSES[b][1]), t)
        if a == b == "guard":
            turns = ((1, 0, 0, 0), (1, 0, 0, 0))
            near = arm.data.bones["forearm.L"].head_local.copy()
        else:
            *turns, near = _aim(arm, wrist, axis, near)
        for name, turn in zip(ARMS[:2], turns):
            pbs[name].rotation_quaternion = turn
        bpy.context.view_layer.update()
        _hold_right(arm)
        for name in ARMS:
            pbs[name].keyframe_insert("rotation_quaternion", frame=f)


# poses do fuzil no tronco (x, cima, frente): (linha da coronha à ponta, punho esquerdo)
POSES = {
    "guard": (AXIS, Vector(WRIST["L"])),
    # erguido À FRENTE do rosto, a ponta para cima e um pouco adiante (chop_2h deitava o fuzil para trás da cabeça, os
    # braços por dentro da aba do chapéu)
    "raised": (Vector((-0.12, 0.93, 0.34)), Vector((0.45, 1.95, 0.80))),
    # o corte acaba com a baioneta à frente, na altura do peito do alvo (acabava cravada no chão diante dos pés)
    "down": (Vector((-0.04, -0.10, 0.99)), Vector((0.42, 1.45, 1.05))),
    "back": (Vector((-0.06, -0.02, 0.99)), Vector((0.44, 1.50, 0.92))),
    # trejeito (o clipe do spell: a unidade não lança nada): apresenta a arma, a ponta para cima, as mãos nela
    "present": (Vector((-0.30, 0.80, 0.52)), Vector((0.70, 1.52, 0.42))),
}
CHOP = [(-8, "guard"), (-7, "guard"), (-5, "raised"), (-3, "raised"), (0, "down"), (1, "down"), (3, "back"), (7, "back"), (14, "guard"), (15, "guard")]
SALUTE = [(-15, "guard"), (-11, "guard"), (-4, "present"), (14, "present"), (26, "guard"), (35, "guard")]      # a partir do contato do cast_raise (quadro 16 de 51): acaba na guarda antes do fim do clipe


def keyed(arm):
    import bpy
    _stab(arm, bpy.data.actions["attack"])
    _posed(arm, bpy.data.actions["attack2"], CHOP, world=("down", "back"))
    _posed(arm, bpy.data.actions["spell"], SALUTE)
    _death(arm, bpy.data.actions["death"])
    arm.animation_data.action = None
    print("N03G right hand off the rifle, worst frame (m):", {k: round(v, 2) for k, v in MISS.items()}, flush=True)


# morte: o braço do fuzil cai para fora e o fuzil deita ao lado do corpo, a ponta para o lado da cabeça (no tronco: y para
# cima, z à frente = o céu de quem caiu de costas). A morte da família começava com os braços pendentes (o fuzil saltava
# para a altura do chapéu no primeiro quadro) e acabava com o fuzil apontado para o céu.
LAID_HAND, LAID_AXIS, LAID_BY = Vector((0.8, -0.35, -0.5)), Vector((0.5, 0.85, -0.1)), 0.45


def _triad(a, b):
    from mathutils import Matrix
    a = a.normalized()
    b = (b - a * b.dot(a)).normalized()
    return Matrix((a, b, a.cross(b))).transposed()


def _death(arm, act):
    import bpy
    from mathutils import Quaternion
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    bone = arm.data.bones["arm.L"]

    def blender(v):         # (x, cima, frente) do script -> eixos da armadura
        return Vector((v.x, -v.z, v.y))
    hand = Vector(WRIST["L"]) - Vector((SH_X, SH_Y, 0))
    turn = _triad(blender(LAID_AXIS), blender(LAID_HAND)) @ _triad(blender(AXIS), blender(hand)).inverted()
    rest = bone.matrix_local.to_3x3()
    laid = (rest.inverted() @ turn @ rest).to_quaternion()
    pbs = arm.pose.bones
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        k = min(1.0, (f - first) / max(1.0, (last - first) * LAID_BY))
        k = k * k * (3 - 2 * k)
        pbs["arm.L"].rotation_quaternion = Quaternion().slerp(laid, k)
        pbs["forearm.L"].rotation_quaternion = (1, 0, 0, 0)
        for name in ("arm.R", "forearm.R"):     # o outro braço solta o fuzil aos poucos, em vez de saltar no primeiro quadro
            pbs[name].rotation_quaternion = Quaternion().slerp(pbs[name].rotation_quaternion, k)
        for name in ("arm.L", "forearm.L", "arm.R", "forearm.R"):
            pbs[name].keyframe_insert("rotation_quaternion", frame=f)


_W = Vector(WRIST["L"])
H.build("n03G", "biped", PALETTE, make, joints(), keyed=keyed, hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
