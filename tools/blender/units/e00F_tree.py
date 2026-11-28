"""Gigante da Montanha com a arvore (e00F_tree): o corpo do e00F mais o tronco que a habilidade Grab Tree poe na
mao direita (skill.grab_tree; a sim zera Entity::treeHits depois de 10 golpes e o jogo volta ao modelo e00F nu).
Papel shoulder (idle_shoulder / walk_shoulder): o corpo e as juntas vem do e00F, menos o braco direito, que aqui
ergue o punho a frente do ombro. O tronco e uma peca rigida do antebraco R: sai do punho, deita no pedregulho do ombro
direito e aponta para tras e para cima, com a copa (verde mais claro que o musgo) atras da cabeca; o golpe do clipe
chop/slice sai desse tronco (data/hand_grip.tsv).

    blender -b --factory-startup -P tools/blender/units/e00F_tree.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import e00F as E  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {**E.PALETTE, "bark": 0x7A5230, "bark_dk": 0x4E3422,
           # copa mais clara que o musgo dos ombros (0x5C9A2C) e mais fria que o lima da cabeça
           "leaf": 0x7FD06A, "leaf_dk": 0x62B458, "leaf_lt": 0xA6E68C}

BONE = "forearm.R"
# pose do papel shoulder: cotovelo direito dobrado, punho erguido à frente do ombro; o tronco sai do punho, deita no
# pedregulho do ombro direito e aponta para trás, para cima e um pouco para o meio (a copa fica atrás da cabeça)
SH = E.mirror(E.SHOULDER, -1)
ELBOW, WRIST, FIST = (-1.02, 1.5, 0.4), (-1.0, 1.86, 0.7), (-0.98, 2.08, 0.82)
AIM = Vector((0.2, 0.62, -1.0)).normalized()
CROWN = (("leaf_dk", 1.45, 1.92, 0.5, 0.68), ("leaf", 1.9, 2.4, 0.7, 0.52), ("leaf_lt", 2.38, 2.75, 0.52, 0.2))


def at(t, dx=0.0, dy=0.0, dz=0.0):
    """Ponto do eixo do tronco a `t` metros do punho (negativo: o pé do tronco, à frente da mão)."""
    return (FIST[0] + AIM.x * t + dx, FIST[1] + AIM.y * t + dy, FIST[2] + AIM.z * t + dz)


def right_arm():
    E.stack("arm.R", "stone", [(*SH, 0.27, 0.27), (*ELBOW, 0.25, 0.25)], 6)
    E.stack("forearm.R", "stone_dk", [(*ELBOW, 0.25, 0.25), (*WRIST, 0.28, 0.27)], 6)
    E.stack("forearm.R", "stone_lt", [(WRIST[0], WRIST[1] - 0.06, WRIST[2] - 0.04, 0.3, 0.3), (*FIST, 0.36, 0.36),
                                      (FIST[0], FIST[1] + 0.26, FIST[2] + 0.06, 0.26, 0.24)], 6)


def tree():
    H.chain(BONE, "bark", [at(-0.5), at(0.3), at(1.0), at(1.6)], [(0.21, 0.21), (0.19, 0.19), (0.18, 0.18), (0.16, 0.16)], sides=6)
    H.frustum(BONE, "bark_dk", at(-0.62), at(-0.46), (0.17, 0.17), (0.25, 0.25), sides=6)             # pé arrancado
    for dx, dy in ((0.3, 0.1), (-0.3, 0.05), (0.0, -0.32)):                                           # tocos de raiz
        H.frustum(BONE, "bark_dk", at(-0.5), at(-0.74, dx, dy), (0.11, 0.11), (0.05, 0.05), sides=4)
    H.frustum(BONE, "bark_dk", at(1.1), at(1.35, 0.0, 0.42), (0.1, 0.1), (0.05, 0.05), sides=4)        # galho cortado
    for tone, ta, tb, ra, rb in CROWN:
        H.frustum(BONE, tone, at(ta), at(tb), (ra, ra), (rb, rb), sides=8)
    H.frustum(BONE, "leaf", at(1.75, -0.5, 0.2), at(2.2, -0.62, 0.3), (0.36, 0.36), (0.2, 0.2), sides=6)   # tufos fora do eixo
    H.frustum(BONE, "leaf_lt", at(1.8, 0.42, 0.3), at(2.2, 0.5, 0.42), (0.32, 0.32), (0.18, 0.18), sides=6)


def make():
    E.head()
    E.torso()
    for s, side in ((1, "L"), (-1, "R")):
        E.leg(s, side)
        E.shoulder_pad(s)
    E.arm(1, "L")
    right_arm()
    tree()


def joints():
    out = E.joints()
    out["arm.R"], out["forearm.R"] = (SH, ELBOW), (ELBOW, FIST)
    return out


def warcry_tree(arm):
    """No warcry (Taunt), o braço direito ergue a árvore alto e aberta para o lado direito (longe da cabeça e do quadril)."""
    arm_track = [(0.0, (0, 0, 0)), (0.28, (8, -6, 18)), (0.55, (14, -14, 38)), (0.78, (14, -14, 38)), (1.0, (0, 0, 0))]
    fore_track = [(0.0, (0, 0, 0)), (0.28, (12, -4, 10)), (0.55, (28, -10, 20)), (0.78, (28, -10, 20)), (1.0, (0, 0, 0))]

    def pose_at(f, first, last, _hit):
        t = (f - first) / max(last - first, 1)
        return {"arm.R": K.ease(arm_track, t), "forearm.R": K.ease(fore_track, t)}, {}

    K.overlay(arm, {"spell": (pose_at, ("arm.R", "forearm.R"))})


if __name__ == "__main__":
    # grip: a palavra não é a corda real do tronco (a real, "-0.47,-2.34,1.45", dava 0,42 H no slice_diagonal): dito mais
    # em pé, o antebraço estende e os dois golpes passam o attack_gate; parado e andando não mudam
    H.build("e00F_tree", "biped", PALETTE, make, joints(), hand="R:0,-1.2,1.2", own_arm=True, keyed=warcry_tree)
