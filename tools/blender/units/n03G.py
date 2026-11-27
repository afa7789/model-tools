"""Ironpaw Militia (n03G): medido em artifacts/model-sheets/refs/n03G/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n03G.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "fur": 0xDDDFE8, "fur_dk": 0xC4C7D2, "patch": 0x50566A, "ear": 0x4A4F5E, "nose": 0x34343E, "eye": 0x5CD25C,
    "hat": 0x2C6A5A, "hat_lt": 0x3F8872, "hat_rim": 0xE6DDB8, "brass": 0xF0B428, "vest": 0x6A3328, "cream": 0xE8D8B0, "belly": 0xA85A40,
    "arm": 0x434858, "arm_dk": 0x383D4B, "leg": 0x4F5565, "paw": 0x3F4452, "wood": 0xB0733E, "wood_dk": 0x4F3222,
    "steel": 0x6A6866, "blade": 0xCFD8D6, "barrel": 0x7B6A55, "band": 0x4A3E34, "flask": 0xB0A08A, "cap": 0x5A4A38,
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


def head():
    H.frustum("head", "fur", (0, 1.82, 0.0), (0, 2.1, 0.02), (0.34, 0.34), (0.42, 0.4), sides=8)
    H.frustum("head", "fur", (0, 2.1, 0.02), (0, 2.32, 0.0), (0.42, 0.4), (0.34, 0.32), sides=8)
    H.frustum("head", "fur_dk", (0, 1.98, 0.18), (0, 1.96, 0.42), (0.17, 0.12), (0.11, 0.08), sides=6)      # focinho
    H.box("head", "nose", (0, 2.02, 0.43), (0.1, 0.07, 0.05))
    for s in (-1, 1):
        H.box("head", "patch", (s * 0.14, 2.1, 0.3), (0.15, 0.12, 0.07))
        H.box("head", "eye", (s * 0.14, 2.1, 0.345), (0.06, 0.05, 0.02))
        H.frustum("head", "ear", (s * 0.3, 2.4, -0.04), (s * 0.34, 2.62, -0.04), (0.16, 0.12), (0.13, 0.1), sides=6)
    H.frustum("head", "hat_rim", (0, 2.17, 0.0), (0, 2.23, 0.0), (0.76, 0.76), (0.74, 0.74), sides=8)         # chapéu cônico
    H.frustum("head", "hat", (0, 2.22, 0.0), (0, 2.46, 0.0), (0.74, 0.74), (0.3, 0.3), sides=8)             # jade escuro
    H.frustum("head", "hat_lt", (0, 2.46, 0.0), (0, 2.56, 0.0), (0.3, 0.3), (0.12, 0.12), sides=8)
    H.frustum("head", "brass", (0, 2.54, 0.0), (0, 2.7, 0.0), (0.14, 0.14), (0.05, 0.05), sides=6)           # ponteira de latão: o acento no alto


def torso():
    H.frustum("pelvis", "belly", (0, 0.46, 0), (0, 0.66, 0), (0.36, 0.38), (0.56, 0.58), sides=8)          # barriga redonda
    H.frustum("pelvis", "belly", (0, 0.66, 0), (0, 0.86, 0), (0.56, 0.58), (0.64, 0.64), sides=8)
    H.frustum("pelvis", "cream", (0, 0.84, 0), (0, 1.14, 0), (0.65, 0.65), (0.62, 0.62), sides=8)         # faixa creme
    H.frustum("spine", "vest", (0, WAIST - 0.03, 0), (0, 1.6, 0), (0.62, 0.62), (0.58, 0.54), sides=8)
    H.frustum("spine", "vest", (0, 1.6, 0), (0, 1.84, 0), (0.58, 0.54), (0.5, 0.42), sides=8)
    H.frustum("spine", "vest", (0, 1.84, 0), (0, 1.98, 0), (0.5, 0.42), (0.3, 0.28), sides=8)             # ombros caídos
    H.frustum("spine", "cream", (0, 1.58, 0), (0, 1.66, 0), (0.59, 0.55), (0.58, 0.54), sides=8)
    # leva seq: coronha e barril liam como um bloco solto atras. Barril menor e encostado nas costas, preso por duas
    # alcas creme que passam por cima dos ombros; a coronha do fuzil agora acaba logo atras da mao (BUTT)
    H.frustum("spine", "barrel", (0, 1.16, -0.5), (0, 1.5, -0.5), (0.24, 0.15), (0.29, 0.18), sides=8)     # barril
    H.frustum("spine", "barrel", (0, 1.5, -0.5), (0, 1.82, -0.5), (0.29, 0.18), (0.24, 0.15), sides=8)
    for y in (1.3, 1.66):
        H.frustum("spine", "band", (0, y, -0.5), (0, y + 0.06, -0.5), (0.29, 0.19), (0.29, 0.19), sides=8)
    for s in (-1, 1):
        H.chain("spine", "cream", [(s * 0.3, 1.62, 0.5), (s * 0.3, 1.97, 0.1), (s * 0.24, 1.86, -0.44)],
                [(0.06, 0.03), (0.06, 0.03), (0.06, 0.03)], sides=4)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "leg", (x, KNEE - 0.04, 0), (x, HIP + 0.06, 0), (0.25, 0.26), (0.32, 0.32), sides=6)
    H.frustum(f"shin.{side}", "leg", (x, ANKLE - 0.02, 0), (x, KNEE + 0.04, 0), (0.24, 0.24), (0.27, 0.27), sides=6)
    H.frustum(f"foot.{side}", "paw", (x, 0.04, -0.04), (x, ANKLE + 0.04, -0.04), (0.26, 0.26), (0.24, 0.24), sides=6)
    H.frustum(f"foot.{side}", "paw", (x, 0.12, 0.04), (x, 0.09, 0.46), (0.26, 0.15), (0.22, 0.1), sides=4)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum(f"arm.{side}", "arm", (s * 0.48, SH_Y + 0.02, 0), elbow, (0.211, 0.234), (0.211, 0.218), sides=6)
        H.frustum(f"forearm.{side}", "arm_dk", elbow, elbow.lerp(wrist, 0.8), (0.211, 0.218), (0.195, 0.203), sides=6)
        H.frustum(f"forearm.{side}", "arm_dk", elbow.lerp(wrist, 0.75), elbow.lerp(wrist, 1.12), (0.211, 0.218), (0.172, 0.179), sides=6)   # punho
    H.frustum("pelvis", "flask", (0.66, 0.5, -0.3), (0.66, 0.74, -0.3), (0.12, 0.1), (0.22, 0.18), sides=8)    # cantil, agora no cinto
    H.frustum("pelvis", "flask", (0.66, 0.74, -0.3), (0.66, 0.9, -0.3), (0.22, 0.18), (0.08, 0.08), sides=8)


def rifle():
    b = "forearm.L"

    def at(d, up=0.0):
        return GRIP_L + AXIS * d + Vector((0, up, 0))
    H.frustum(b, "wood_dk", at(-0.55), at(-0.12), (0.13, 0.25), (0.12, 0.15), sides=4)       # coronha em cunha atrás da mão de trás
    H.frustum(b, "wood", at(-0.12), at(1.86), (0.14, 0.16), (0.13, 0.14), sides=6)           # telha de madeira clara até a boca
    H.frustum(b, "steel", at(0.18, 0.11), at(0.52, 0.11), (0.11, 0.08), (0.10, 0.07), sides=6)     # culatra
    H.frustum(b, "steel", at(0.52, 0.12), at(1.94, 0.10), (0.09, 0.07), (0.08, 0.06), sides=6)     # cano
    H.frustum(b, "brass", at(1.80), at(1.94), (0.18, 0.18), (0.17, 0.17), sides=6)           # braçadeira de latão na boca
    H.frustum(b, "blade", at(1.92), at(2.02), (0.09, 0.07), (0.16, 0.08), sides=6)           # baioneta longa em folha
    H.frustum(b, "blade", at(2.02), at(2.42), (0.16, 0.08), (0.14, 0.07), sides=6)
    H.frustum(b, "blade", at(2.42), at(2.60), (0.14, 0.07), (0.04, 0.03), sides=4)


def make():
    head()
    torso()
    arms()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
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
