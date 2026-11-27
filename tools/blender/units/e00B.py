"""Avenging Spirit (e00B): medido em artifacts/model-sheets/refs/e00B/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/e00B.py -- <out.glb>

Escala da prancha: 0.00212 m por pixel (elmo a 2.42 m, botas no chao a 0); frente = direita no perfil.
Duas laminas em crescente, uma por mao: a da esquerda (x +) curva pra frente, a da direita (x -) pra tras.
As pernas sao pecas do corpo (wraith nao tem pernas); chamas roxas nas costas.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bpy  # noqa: E402
from mathutils import Quaternion  # noqa: E402

import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    # cor de topo: corpo espectral ciano-palido (com croma: nao e o branco/prata das irmas), elmo o mais claro
    "armor": 0x3FA8B0, "skin": 0x62D2C8, "trim": 0xD6FFF4, "hair": 0x2C6F78, "eye": 0xFFFFFF,
    # lâminas em aço lilás (a prata da prancha puxada para o violeta das chamas): em menta clara como o corpo, corpo e
    # lâminas viravam um borrão só na câmera de partida
    "gold": 0xB58A3C, "helm": 0xD4FFF2, "blade": 0xA898D8, "cloth": 0x5FC4C4, "paul": 0x58BCC0,
    "cuff": 0x358C9C, "flame": 0xB45CF2, "gem": 0xB45CF2, "boot": 0x49A8B4, "wisp": 0x2F7F92,
}


def flames():
    """Chamas roxas atras dos ombros e dos bracos: tres linguas finas e curvas de cada lado."""
    for s, x, y0, h in ((1, 0.4, 1.6, 0.7), (-1, 0.4, 1.6, 0.7), (1, 0.55, 1.0, 0.4), (-1, 0.55, 1.0, 0.4)):
        pts = [(s * x, y0, -0.12), (s * (x + 0.05), y0 + h * 0.5, -0.14), (s * (x - 0.02), y0 + h, -0.12)]
        H.chain("spine", "flame", pts, [(0.11, 0.09), (0.09, 0.08), (0.01, 0.01)], sides=4)       # acento violeta, grosso


def legs():
    """Sem base: as coxas desfazem em pontas espectrais (tres linguas que afinam ate o chao, a do meio para tras)."""
    for s in (-1, 1):
        H.frustum("base", "skin", (s * 0.12, 1.26, 0.0), (s * 0.13, 0.98, 0.02), (0.17, 0.17), (0.16, 0.16), sides=6)
        H.chain("base", "boot", [(s * 0.13, 1.0, 0.02), (s * 0.16, 0.62, 0.0), (s * 0.12, 0.3, -0.08)],
                [(0.16, 0.16), (0.11, 0.12), (0.05, 0.06)], sides=6)
        H.frustum("base", "wisp", (s * 0.12, 0.32, -0.08), (s * 0.06, 0.0, -0.2), (0.05, 0.06), (0.008, 0.008), sides=6)
    # rastro espectral para tras: diz para onde ela vai e equilibra as laminas sobre o disco
    H.chain("base", "wisp", [(0, 1.05, -0.1), (0, 0.7, -0.5), (0, 0.5, -0.95), (0, 0.42, -1.35)],
            [(0.2, 0.14), (0.17, 0.12), (0.11, 0.09), (0.01, 0.01)], sides=6)


def hips():
    H.frustum("base", "cloth", (0, 1.34, 0.0), (0, 1.24, 0.0), (0.2, 0.14), (0.24, 0.16), sides=6)
    H.frustum("base", "cloth", (0, 1.28, 0.14), (0, 0.9, 0.17), (0.16, 0.03), (0.03, 0.03), sides=4)


def torso():
    """Cintura fina, peito em V com bustiê, cinto com losango dourado."""
    H.frustum("spine", "armor", (0, 1.22, 0.0), (0, 1.5, 0.0), (0.21, 0.17), (0.17, 0.15), sides=6)
    H.frustum("spine", "armor", (0, 1.46, 0.0), (0, 1.74, 0.0), (0.17, 0.15), (0.28, 0.2), sides=8)
    H.frustum("spine", "armor", (0, 1.7, 0.0), (0, 1.92, 0.0), (0.28, 0.2), (0.22, 0.16), sides=8)
    H.frustum("spine", "trim", (0, 1.42, 0.0), (0, 1.5, 0.0), (0.2, 0.17), (0.19, 0.17), sides=6)
    H.frustum("spine", "gold", (0, 1.4, 0.15), (0, 1.47, 0.15), (0.2, 0.05), (0.2, 0.05), sides=4)
    H.frustum("spine", "trim", (0, 1.6, 0.1), (0, 1.78, 0.13), (0.1, 0.03), (0.15, 0.03), sides=4)


def hair():
    """Cabelo verde comprido, desce pelas costas ate a coxa."""
    H.frustum("spine", "hair", (0, 2.05, -0.12), (0, 1.5, -0.17), (0.2, 0.06), (0.24, 0.07), sides=6)
    H.frustum("spine", "hair", (0, 1.55, -0.17), (0, 1.05, -0.16), (0.24, 0.07), (0.22, 0.06), sides=6)
    H.frustum("spine", "hair", (0, 1.1, -0.16), (0, 0.9, -0.62), (0.18, 0.07), (0.04, 0.03), sides=6)


def head():
    H.frustum("head", "skin", (0, 1.88, 0.0), (0, 2.02, 0.0), (0.07, 0.07), (0.1, 0.1), sides=6)
    H.chain("head", "helm", [(0, 2.0, 0.0), (0, 2.14, 0.0), (0, 2.28, 0.0), (0, 2.42, -0.02)],
            [(0.11, 0.13), (0.165, 0.18), (0.16, 0.18), (0.07, 0.1)], sides=8)                               # elmo em gota, nunca cilindro
    H.frustum("head", "trim", (0, 2.28, -0.06), (0, 2.42, -0.17), (0.03, 0.1), (0.01, 0.02), sides=4)        # crista baixa do elmo
    H.frustum("head", "skin", (0, 2.02, 0.12), (0, 2.22, 0.12), (0.09, 0.05), (0.1, 0.05), sides=6)
    H.frustum("head", "trim", (0, 2.2, 0.15), (0, 2.34, 0.15), (0.1, 0.03), (0.08, 0.03), sides=4)
    H.frustum("head", "gem", (0, 2.27, 0.17), (0, 2.34, 0.17), (0.02, 0.02), (0.035, 0.02), sides=4)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.06, 2.15, 0.16), (s * 0.06, 2.18, 0.16), (0.04, 0.02), (0.04, 0.02), sides=4)
        H.frustum("head", "skin", (s * 0.12, 2.15, 0.0), (s * 0.3, 2.22, -0.02), (0.03, 0.05), (0.005, 0.01), sides=4)


def pauldron(s, arm):
    H.frustum(arm, "paul", (s * 0.18, 1.8, 0.0), (s * 0.27, 2.0, 0.0), (0.2, 0.18), (0.14, 0.14), sides=6)
    H.frustum(arm, "trim", (s * 0.2, 1.8, 0.0), (s * 0.26, 1.84, 0.0), (0.22, 0.2), (0.22, 0.2), sides=6)
    H.frustum(arm, "trim", (s * 0.28, 1.96, 0.0), (s * 0.52, 2.1, 0.0), (0.07, 0.06), (0.005, 0.005), sides=6)


def arms():
    """Bracos finos mas cheios no biceps, braçadeira escura, punho fechado no cabo da lamina."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        pauldron(s, arm)
        P.limb(arm, "skin", (s * 0.2, 1.84, 0.0), (s * 0.32, 1.42, 0.0), (0.11, 0.115), (0.085, 0.09), swell=1.2)
        P.cap(fore, "cuff", (s * 0.32, 1.43, 0.0), 0.09, front=(0, 0, -1))
        P.limb(fore, "cuff", (s * 0.32, 1.44, 0.02), (s * 0.4, 1.26, 0.08), (0.09, 0.095), (0.075, 0.08), swell=1.3, at=0.35)
        H.frustum(fore, "trim", (s * 0.37, 1.34, 0.05), (s * 0.4, 1.27, 0.08), (0.095, 0.1), (0.085, 0.09), sides=6)      # bracelete claro
        P.fist(fore, "skin", (s * 0.41, 1.2, 0.12), (0, 1, 0.12), 0.085, knuckles=(0, 0, 1))


LIFT = 0.42     # as laminas sobem a altura do peito sem remodelar os bracos (sem papel): a curva sobe a partir da mao


def crescent(bone, s, x, scale=1.0):
    """Lamina em crescente no plano y-z: sai da mao, desce e sobe de novo; s = +1 pra frente, -1 pra tras."""
    cz, cy, az, by = 0.5 * scale, 1.28 + LIFT, 0.4 * scale, 0.46 * scale
    angles = [math.pi + i * math.pi / 7 for i in range(8)]
    pts = [(x, cy + by * math.sin(t), s * (cz + az * math.cos(t))) for t in angles]
    pts[0], pts[-1] = (x, 1.2, s * 0.1), (x, 1.36 + LIFT, s * 0.95 * scale)
    widths = [0.03, 0.09, 0.13, 0.15, 0.15, 0.13, 0.08, 0.02]
    H.chain(bone, "blade", pts, [(0.09, w) for w in widths], sides=4)
    H.frustum(bone, "armor", (x, 1.28, s * 0.14), (x, 1.12, s * 0.12), (0.04, 0.04), (0.04, 0.04), sides=6)


def make():
    flames()
    legs()
    hips()
    torso()
    hair()
    head()
    arms()
    crescent("forearm.L", 1, 0.41, 1.3)
    crescent("forearm.R", 1, -0.41, 1.3)       # as duas curvam para a frente: a frente da unidade nao engana


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * 0.2, 1.86, 0.0), (s * 0.2, 1.44, 0.0))
        out[f"forearm.{side}"] = ((s * 0.32, 1.44, 0.02), (s * 0.32, 1.0, 0.02))
    return out


# morte (keyed_topple): a família deita os antebraços à frente no chão, mas o crescente fica no plano do braço e, com o
# braço deitado, ficava de pé sob o corpo (o corpo deitava em cima da lâmina, à altura do peito). Cada antebraço gira
# ROLL graus em torno de si entre os desenhos ROLLED: a lâmina deita no chão; e o corpo é assentado de novo (o ponto mais
# baixo no chão como a queda manda). Deitadas, as duas lâminas se cruzam à frente da cabeça (braços mais abertos não
# separam: as curvas se encontram).
ROLL, ROLLED = -90.0, (3.0, 5.0)       # medido: 0 deixava o corpo a 0,96 m do chão sobre a lâmina, -90 a 0,11 m


def blades_flat(arm):
    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["wraith"][H.BU.ANIM["death"][len("keyed_"):]]
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        t = min(max((1 + (f - first) * 9 / max(last - first, 1) - ROLLED[0]) / (ROLLED[1] - ROLLED[0]), 0.0), 1.0)
        for side, s in (("L", 1), ("R", -1)):
            pb = arm.pose.bones[f"forearm.{side}"]
            pb.rotation_quaternion = pb.rotation_quaternion @ Quaternion((0, 1, 0), math.radians(s * ROLL * t * t * (3 - 2 * t)))
            pb.keyframe_insert("rotation_quaternion", frame=f)
    arm.animation_data.action = None
    H._grounded(arm, act, motion["floor"], motion.get("grounds", "root"))


# grip: a palavra NÃO é a corda real da lâmina (a real, "0,1.13,0.7", media 0,47 H no dual_stab; "0,1,0" media 0,48):
# com a lâmina dita nivelada o antebraço fica travado na estocada. Dita "à frente e para baixo", o antebraço estende e
# os três golpes passam o attack_gate. Parado e andando não mudam (só os clipes de golpe usam o grip).
H.build("e00B", "wraith", PALETTE, make, joints(), hand="L:0,0.6,-0.8;R:0,0.6,-0.8", keyed=blades_flat)
