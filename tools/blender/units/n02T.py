"""Fire Gnoll (n02T): medido em artifacts/model-sheets/refs/n02T/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02T.py -- <out.glb>

Hiena curvada de capuz laranja-queimado e mascara de gas creme, barril escuro nas costas (enfeite, fica). Pose do
papel fwd (idle_fwd / walk_fwd): besta com virote em chamas nivelada a frente nas duas maos. Sem pa, balde ou forcado.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # capuz e manto laranja-queimado no lugar do areia; nada de preto chapado
    "tunic": 0x6E5E42, "tunic_dk": 0x54452F, "hood": 0xDE741A, "hood_dk": 0xB85A10, "mask": 0xECDDB6, "ear": 0x5A4032,
    "pants": 0x5A4A36, "boot": 0x3A2C26, "glove": 0x5A2A2A, "sleeve": 0x8A7450, "steel": 0xC6CAD2,
    "wood": 0x4A3020, "stock": 0xC09A5A, "flame": 0xFF8A1E, "flame_y": 0xFFD23A, "barrel": 0x38404A,
    "band": 0x8E929A, "strap": 0x5A3A26, "lens": 0xFFD23A,
}

HIP_Y = 0.98
SHOULDER = (0.55, 1.62, 0.08)
# besta: coronha atras das maos, arco no eixo do corpo, virote em chamas na ponta
BUTT, TIP = Vector((0.24, 1.42, -0.3)), Vector((0.0, 1.32, 1.85))       # a frente do tronco e mais alta: nao abraca o corpo
ELBOW = {"L": (0.72, 1.22, -0.05), "R": (-0.64, 1.22, 0.42)}
BOLT = ("bolt", "forearm.L", tuple(BUTT.lerp(TIP, 0.6)), tuple(TIP))
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.25) + Vector((0.04, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.5) + Vector((-0.06, 0.03, 0)))}


def head():
    H.frustum("head", "hood", (0, 1.7, 0.26), (0, 1.9, 0.7), (0.36, 0.36), (0.22, 0.25), sides=8)       # capuz afina para o focinho
    H.frustum("head", "hood", (0, 1.9, 0.25), (0, 2.12, 0.4), (0.25, 0.23), (0.15, 0.15), sides=8)
    H.frustum("head", "mask", (0, 1.86, 0.58), (0, 1.7, 1.06), (0.2, 0.2), (0.1, 0.1), sides=8)     # focinho em cunha
    H.frustum("head", "steel", (0, 1.7, 1.04), (0, 1.69, 1.14), (0.12, 0.12), (0.1, 0.1), sides=8)
    for s in (-1, 1):
        H.frustum("head", "lens", (s * 0.14, 1.92, 0.58), (s * 0.14, 1.92, 0.74), (0.12, 0.12), (0.1, 0.1), sides=6)
        H.frustum("head", "ear", (s * 0.2, 2.0, 0.34), (s * 0.3, 2.46, 0.26), (0.14, 0.08), (0.025, 0.02), sides=4)      # orelhas em ponta


def torso():
    H.frustum("spine", "tunic", (0, 1.0, -0.05), (0, 1.5, 0.08), (0.26, 0.24), (0.46, 0.35), sides=8)       # cintura fina
    H.frustum("spine", "tunic", (0, 1.45, 0.08), (0, 1.85, 0.25), (0.48, 0.36), (0.3, 0.28), sides=8)
    H.frustum("spine", "hood_dk", (0, 1.46, 0.08), (0, 1.66, 0.16), (0.56, 0.42), (0.44, 0.38), sides=8)      # manto: ombros caidos em duas quedas
    H.frustum("spine", "hood_dk", (0, 1.66, 0.16), (0, 1.94, 0.3), (0.44, 0.38), (0.2, 0.22), sides=8)
    for s in (-1, 1):       # queda do ombro: do pescoco ate por fora do braco, sem degrau de 90 graus
        H.frustum("spine", "hood_dk", (s * 0.16, 1.92, 0.22), (s * 0.78, 1.48, 0.08), (0.14, 0.22), (0.1, 0.24), sides=6)      # manto do capuz sobre os ombros
    for s in (-1, 1):       # correias do barril
        H.frustum("spine", "strap", (s * 0.3, 1.92, 0.2), (s * 0.3, 1.55, -0.38), (0.07, 0.03), (0.07, 0.03), sides=4)
    H.frustum("pelvis", "tunic_dk", (0, 1.04, 0), (0, 1.14, 0), (0.33, 0.3), (0.31, 0.29), sides=8)    # cinto
    H.frustum("pelvis", "tunic", (0, 0.72, 0), (0, 1.08, 0), (0.44, 0.35), (0.32, 0.28), sides=8)       # saia da tunica abre para baixo
    H.frustum("pelvis", "pants", (0, 0.8, 0), (0, 1.0, 0), (0.4, 0.32), (0.4, 0.32), sides=8)
    H.frustum("pelvis", "band", (0, 1.03, 0.3), (0, 1.15, 0.3), (0.09, 0.04), (0.08, 0.04), sides=4)     # fivela
    for s in (-1, 1):       # bolsas de couro no cinto
        H.frustum("pelvis", "strap", (s * 0.32, 0.86, 0.26), (s * 0.32, 1.1, 0.28), (0.11, 0.09), (0.13, 0.1), sides=4)
    H.frustum("spine", "strap", (-0.44, 1.78, 0.36), (0.4, 1.2, 0.34), (0.07, 0.03), (0.07, 0.03), sides=4)    # bandoleira sobre o manto


def pack():
    """Barril escuro deitado nas costas, com cintas claras (enfeite: decisao do usuario)."""
    H.frustum("spine", "barrel", (-0.5, 1.62, -0.46), (0.5, 1.62, -0.46), (0.3, 0.3), (0.3, 0.3), sides=8)
    for x in (-0.33, 0.33):
        H.frustum("spine", "band", (x - 0.06, 1.62, -0.46), (x + 0.06, 1.62, -0.46), (0.33, 0.33), (0.33, 0.33), sides=8)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "pants", (s * 0.27, 0.52, 0.1), (s * 0.22, 1.02, -0.02), (0.21, 0.21), (0.32, 0.32), sides=6)
        H.frustum(f"shin.{side}", "pants", (s * 0.27, 0.38, 0.07), (s * 0.27, 0.6, 0.1), (0.22, 0.22), (0.2, 0.2), sides=6)
        H.frustum(f"shin.{side}", "boot", (s * 0.28, 0.1, -0.05), (s * 0.27, 0.46, 0.08), (0.18, 0.19), (0.25, 0.25), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * 0.28, 0.1, -0.12), (s * 0.28, 0.1, 0.1), (0.17, 0.12), (0.17, 0.1), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * 0.28, 0.1, 0.05), (s * 0.28, 0.07, 0.55), (0.17, 0.1), (0.13, 0.06), sides=6)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh = (s * SHOULDER[0], SHOULDER[1], SHOULDER[2])
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum(f"arm.{side}", "sleeve", sh, elbow, (0.2, 0.2), (0.15, 0.15), sides=6)       # manga mais fina: atirador, nao bruto
        H.frustum(f"forearm.{side}", "sleeve", elbow, elbow.lerp(wrist, 0.62), (0.17, 0.17), (0.13, 0.13), sides=6)
        # luva: punho largo de couro, mitene fechada em volta da coronha e polegar por cima
        H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.56), elbow.lerp(wrist, 0.8), (0.16, 0.16), (0.14, 0.14), sides=6)
        H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.8), elbow.lerp(wrist, 1.14), (0.13, 0.12), (0.17, 0.14), sides=6)
        H.frustum(f"forearm.{side}", "glove", wrist + Vector((-s * 0.1, 0.12, -0.04)), wrist + Vector((-s * 0.2, 0.2, 0.12)), (0.065, 0.065), (0.05, 0.05), sides=4)


def crossbow():
    """Besta nivelada a frente (osso forearm.L, a mao de tras): um T lido de cima. Coronha fina de madeira clara
    apontada ao alvo, arco fino de aco atravessado na ponta, longe do tronco, corda clara fechando o D."""
    f = "forearm.L"

    def at(t):
        return BUTT.lerp(TIP, t)
    H.frustum(f, "stock", BUTT, at(0.35), (0.1, 0.15), (0.09, 0.1), sides=4)
    H.frustum(f, "stock", at(0.35), at(0.88), (0.09, 0.1), (0.08, 0.08), sides=4)
    mid = at(0.8)
    H.chain(f, "steel", [mid + Vector((-0.85, 0.03, -0.3)), mid + Vector((-0.36, 0.05, 0.02)), mid + Vector((0.36, 0.05, 0.02)),
                         mid + Vector((0.85, 0.03, -0.3))], [(0.07, 0.07), (0.1, 0.1), (0.1, 0.1), (0.07, 0.07)], sides=4)
    H.frustum(f, "mask", mid + Vector((-0.82, 0.04, -0.31)), mid + Vector((0.82, 0.04, -0.31)), (0.05, 0.05), (0.05, 0.05), sides=4)   # corda
    # o virote em chamas vai no seu proprio osso (BOLT): some no disparo (H.build thrown) e e a malha do projetil
    b, up = BOLT[0], Vector((0, 0.12, 0))
    H.frustum(b, "wood", at(0.45) + up, at(0.88) + up, (0.05, 0.05), (0.05, 0.05), sides=4)          # haste sobre a coronha
    H.frustum(b, "flame", at(0.86), TIP, (0.13, 0.13), (0.22, 0.22), sides=6)                       # virote em chamas
    H.frustum(b, "flame_y", TIP, TIP + Vector((0, 0.24, 0.16)), (0.22, 0.22), (0.04, 0.04), sides=6)
    H.frustum(b, "flame", at(0.9) + up, at(0.62) + up * 3, (0.17, 0.17), (0.03, 0.03), sides=6)       # lingua de fogo para tras: le como chama em voo
    H.frustum(b, "flame_y", at(0.9) + up, at(0.74) + up * 2, (0.1, 0.1), (0.03, 0.03), sides=4)


def make():
    head()
    torso()
    pack()
    legs()
    arms()
    crossbow()


def joints():
    out = {"pelvis": ((0, HIP_Y, 0), (0, 1.15, 0)), "spine": ((0, 1.15, -0.05), (0, 1.8, 0.2)),
           "head": ((0, 1.75, 0.3), (0, 1.9, 0.75))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SHOULDER[0], SHOULDER[1], SHOULDER[2]), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * 0.22, HIP_Y, -0.02), (s * 0.27, 0.52, 0.1))
        out[f"shin.{side}"] = ((s * 0.27, 0.52, 0.1), (s * 0.28, 0.17, -0.05))
        out[f"foot.{side}"] = ((s * 0.28, 0.17, -0.05), (s * 0.28, 0.07, 0.5))
    return out


RELOADED = (0.45, 0.55)     # o virote novo aparece quando a mao da frente acaba de armar a corda (rig_strike.cocked)
# a besta vai no antebraço esquerdo (mão de trás, na coronha): do pulso esquerdo à ponta do virote
_W = Vector(WRIST["L"])
H.build("n02T", "biped", PALETTE, make, joints(), extras=[BOLT], thrown="bolt", again=RELOADED,
        hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}", flat=True)
