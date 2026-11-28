"""Zombie (n00B): medido em artifacts/model-sheets/refs/n00B/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00B.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # pele verde-acinzentada com faixas creme, túnica ferrugem (a cor do Zombie na raça); pá clara arrastada atrás
    "skin": 0x93A58C, "skin_lt": 0xB4C2A6, "skin_dk": 0x6F8070, "tunic": 0x9C5630, "tunic_dk": 0x7A4126, "strap": 0x5A3C2C,
    "glove": 0x5C4A3E, "boot": 0x4A3A32, "can": 0x8E9194, "can_dk": 0x4E4E52, "green": 0x4CF05A, "wood": 0x7A5236,
    "iron": 0xB9BEC4, "bandage": 0xE4D6A8, "socket": 0x3A3030, "rope": 0xD8C89A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.1, 0.6, 0.17, 0.2, 0.24
WAIST, NECK, TOP = 1.5, 2.15, 2.72
SH_X, SH_Y = 0.5, 2.0
# pose do papel (idle_brute / walk_brute): ombros largos, punhos pendendo à frente dos joelhos; a mão direita arrasta a pá
ELBOW, WRIST = (0.62, 1.5, 0.5), (0.58, 1.08, 0.82)
GRIP, SPADE = (-0.58, 1.0, 0.8), (-0.2, 0.14, -0.95)
HZ = 0.62       # a cabeça pende à frente do tronco curvado
SPZ = 0.3       # a coluna inteira avança: ombros à frente do quadril
ARMZ = 0.3      # os braços pendem à frente do peito curvado
DROP = 0.1      # o ombro esquerdo cai (o direito, que golpeia, fica onde estava)


LZ = 0.28       # pés à frente do quadril: as pernas inclinam-se sob o tronco curvado


def fz(y):
    """Avanço em z na altura y: 0 abaixo da cintura, cresce até a cabeça (corcunda)."""
    t = max(0.0, (y - 1.2) / 1.5)
    return 0.55 * t * t + 0.1 * t


def head():
    z = HZ
    H.frustum("head", "skin", (0, 2.2, z - 0.04), (0, 2.45, z), (0.17, 0.2), (0.22, 0.23), sides=8)
    H.frustum("head", "skin_lt", (0, 2.45, z), (0, 2.6, z - 0.03), (0.22, 0.23), (0.19, 0.2), sides=8)               # crânio
    H.frustum("head", "bandage", (0, 2.58, z - 0.03), (0, 2.74, z - 0.06), (0.2, 0.21), (0.12, 0.14), sides=8)        # faixa creme no topo
    H.frustum("head", "skin_dk", (0, 2.08, z - 0.06), (0, 2.26, z), (0.09, 0.1), (0.12, 0.12), sides=6)             # queixo magro
    H.frustum("head", "bandage", (0, 2.24, z), (0, 2.34, z), (0.2, 0.21), (0.21, 0.22), sides=8)                    # venda na boca
    for s in (-1, 1):
        H.frustum("head", "socket", (s * 0.09, 2.44, z + 0.19), (s * 0.09, 2.44, z + 0.235), (0.045, 0.045), (0.07, 0.07), sides=6)  # olhos: buracos


def torso():
    H.frustum("spine", "skin", (0, 1.85, fz(1.85)), (0, 2.2, fz(2.2) - 0.05), (0.52, 0.32), (0.26, 0.26), sides=8)    # ombros largos
    H.frustum("spine", "bandage", (0, 2.0, fz(2.0) - 0.02), (0, 2.1, fz(2.1) - 0.03), (0.46, 0.31), (0.38, 0.29), sides=8)   # faixa creme nos ombros
    H.frustum("spine", "tunic", (0, WAIST - 0.05, fz(1.45)), (0, 2.08, fz(2.08)), (0.27, 0.32), (0.36, 0.34), sides=8)
    H.frustum("pelvis", "tunic_dk", (0, 1.1, 0.0), (0, WAIST, 0.0), (0.28, 0.24), (0.27, 0.26), sides=8)         # barra rasgada
    H.frustum("pelvis", "strap", (0, WAIST - 0.1, 0.03), (0, WAIST + 0.02, 0.05), (0.3, 0.29), (0.29, 0.3), sides=8)          # cinto de couro
    H.frustum("pelvis", "can", (0, WAIST - 0.11, 0.33), (0, WAIST + 0.03, 0.35), (0.09, 0.03), (0.09, 0.03), sides=4)        # fivela
    H.frustum("pelvis", "skin", (0, 0.98, 0.02), (0, 1.2, 0.04), (0.22, 0.14), (0.24, 0.15), sides=6)
    for sx in (1, -1):
        H.frustum("spine", "strap", (sx * 0.24, 2.2, fz(2.2) + 0.1), (-sx * 0.24, 1.5, fz(1.5) + 0.2), (0.06, 0.03), (0.06, 0.03), sides=4)  # correia
    H.frustum("spine", "strap", (0.24, 2.2, fz(2.2) - 0.18), (-0.24, 1.5, fz(1.5) - 0.2), (0.06, 0.03), (0.06, 0.03), sides=4)
    H.frustum("spine", "strap", (-0.24, 2.2, fz(2.2) - 0.18), (0.24, 1.5, fz(1.5) - 0.2), (0.06, 0.03), (0.06, 0.03), sides=4)
    cz = fz(1.9) + 0.3
    H.frustum("spine", "can_dk", (0, 1.62, cz - 0.04), (0, 1.74, cz), (0.16, 0.14), (0.17, 0.15), sides=8)          # base do frasco
    H.frustum("spine", "green", (0, 1.74, cz), (0, 2.14, cz + 0.08), (0.16, 0.14), (0.15, 0.13), sides=8)            # frasco verde subido para o peito
    H.frustum("spine", "can", (0, 2.14, cz + 0.08), (0, 2.22, cz + 0.1), (0.1, 0.1), (0.08, 0.08), sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "tunic_dk", (s * KNEE_X, KNEE - 0.04, LZ), (s * LEG_X, HIP + 0.05, 0.08), (0.14, 0.15), (0.19, 0.19), sides=6)       # calça ferrugem rasgada
        H.frustum(f"thigh.{side}", "skin_dk", (s * KNEE_X, KNEE - 0.06, LZ), (s * KNEE_X, KNEE + 0.06, LZ), (0.12, 0.12), (0.1, 0.1), sides=6)
        H.frustum(f"shin.{side}", "skin", (s * KNEE_X, ANKLE - 0.02, LZ), (s * KNEE_X, KNEE + 0.02, LZ), (0.08, 0.08), (0.11, 0.12), sides=6)
    # perna direita: bota; esquerda: pé descalço com corda no tornozelo
    H.frustum("shin.R", "boot", (-KNEE_X, 0.14, LZ), (-KNEE_X, 0.42, LZ), (0.12, 0.13), (0.16, 0.16), sides=6)
    H.frustum("foot.R", "boot", (-KNEE_X, 0.03, LZ + -0.04), (-KNEE_X, 0.3, LZ + -0.04), (0.16, 0.18), (0.14, 0.15), sides=6)
    H.frustum("foot.R", "boot", (-KNEE_X, 0.1, LZ + 0.08), (-KNEE_X, 0.07, LZ + 0.42), (0.16, 0.12), (0.14, 0.06), sides=4)
    H.frustum("foot.L", "skin_dk", (KNEE_X, 0.05, LZ + -0.02), (KNEE_X, ANKLE + 0.02, LZ + -0.02), (0.09, 0.11), (0.08, 0.09), sides=6)
    H.frustum("foot.L", "skin", (KNEE_X, 0.08, LZ + 0.06), (KNEE_X, 0.05, LZ + 0.42), (0.1, 0.09), (0.09, 0.05), sides=4)
    H.frustum("shin.L", "rope", (KNEE_X, 0.14, LZ), (KNEE_X, 0.24, LZ), (0.12, 0.12), (0.13, 0.13), sides=6)


def arm(s, side):
    """Braço em duas cunhas com cotovelo marcado; o ombro esquerdo cai (zumbi torto); luva com dedos e polegar."""
    dy = DROP if side == "L" else 0.0
    sh, el, wr = (s * SH_X, SH_Y + 0.02 - dy, 0.3), (s * ELBOW[0], ELBOW[1] - dy, ELBOW[2]), (s * WRIST[0], WRIST[1] - dy, WRIST[2])
    fist = (wr[0], wr[1] - 0.3, wr[2] + 0.1)
    H.frustum(f"arm.{side}", "skin", (s * (SH_X - 0.16), SH_Y + 0.13 - dy, 0.27), (s * (SH_X + 0.02), SH_Y - 0.14 - dy, 0.32), (0.15, 0.2), (0.19, 0.2), sides=6)   # deltoide: o ombro fecha no tronco
    H.frustum(f"arm.{side}", "skin", sh, el, (0.16, 0.17), (0.115, 0.125), sides=6)
    H.frustum(f"forearm.{side}", "skin_dk", (el[0], el[1] + 0.07, el[2] - 0.05), (el[0], el[1] - 0.08, el[2] + 0.04), (0.125, 0.135), (0.14, 0.15), sides=6)   # cotovelo ossudo
    H.frustum(f"forearm.{side}", "skin", el, wr, (0.135, 0.145), (0.105, 0.115), sides=6)
    mid = tuple((a + b) / 2 for a, b in zip(el, wr))
    H.frustum(f"forearm.{side}", "bandage", mid, wr, (0.135, 0.145), (0.125, 0.135), sides=6)                   # faixa creme no antebraço
    H.frustum(f"forearm.{side}", "glove", wr, fist, (0.15, 0.16), (0.18, 0.2), sides=6)                         # luva: palma em cunha
    H.frustum(f"forearm.{side}", "glove", fist, (fist[0], fist[1] - 0.13, fist[2] - 0.03), (0.18, 0.2), (0.12, 0.13), sides=6)       # dedos fechados
    H.frustum(f"forearm.{side}", "glove", (fist[0] - s * 0.15, wr[1] - 0.14, wr[2] + 0.12), (fist[0] - s * 0.13, fist[1] - 0.05, fist[2] + 0.16),
              (0.06, 0.07), (0.045, 0.05), sides=5)                                                             # polegar


def spade():
    """Pá arrastada atrás do corpo: o cabo atravessa o punho direito fechado (sobra à frente da mão) e desce até o
    chão; lâmina clara apontando para trás."""
    fist, low = Vector((GRIP[0], GRIP[1] - 0.24, GRIP[2] + 0.12)), Vector((-0.28, 0.36, -0.55))
    front = fist + (fist - low).normalized() * 0.2
    H.frustum("forearm.R", "wood", front, low, (0.075, 0.075), (0.09, 0.09), sides=6)
    H.frustum("forearm.R", "strap", front, front.lerp(low, 0.04), (0.095, 0.095), (0.095, 0.095), sides=6)       # ponteira do cabo
    H.frustum("forearm.R", "can_dk", low.lerp(fist, 0.1), low, (0.1, 0.1), (0.12, 0.09), sides=6)                # encaixe da lâmina
    H.frustum("forearm.R", "iron", (-0.28, 0.36, -0.55), (-0.24, 0.22, -0.78), (0.14, 0.07), (0.3, 0.06), sides=4)
    H.frustum("forearm.R", "iron", (-0.24, 0.22, -0.78), (SPADE[0], SPADE[1], SPADE[2] - 0.3), (0.3, 0.06), (0.16, 0.04), sides=4)


def vial():
    """Frasco verde cravado no alto do crânio, deitado para trás (rolha de madeira): o acento que a câmera de partida
    vê dos dois lados e de cima (o frasco do peito fica sob a cabeça e entre os braços). Nada nas costas."""
    lo, hi = Vector((0, 2.58, HZ - 0.06)), Vector((0, 2.71, HZ - 0.5))
    H.frustum("head", "can_dk", lo, lo.lerp(hi, 0.14), (0.15, 0.15), (0.15, 0.15), sides=8)          # aro onde entra no crânio
    H.frustum("head", "green", lo.lerp(hi, 0.1), lo.lerp(hi, 0.86), (0.13, 0.13), (0.14, 0.14), sides=8)
    H.frustum("head", "wood", lo.lerp(hi, 0.86), hi, (0.1, 0.1), (0.08, 0.08), sides=6)               # rolha


def make():
    head()
    torso()
    legs()
    arm(1, "L")
    arm(-1, "R")
    spade()
    vial()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, SPZ), (0, NECK, SPZ)),
           "head": ((0, NECK, HZ), (0, TOP, HZ))}
    for s, side in ((1, "L"), (-1, "R")):
        dy = DROP if side == "L" else 0.0
        out[f"arm.{side}"] = ((s * SH_X, SH_Y - dy, ARMZ), (s * ELBOW[0], ELBOW[1] - dy, ELBOW[2]))
        out[f"forearm.{side}"] = ((s * ELBOW[0], ELBOW[1] - dy, ELBOW[2]), (s * WRIST[0], WRIST[1] - dy, WRIST[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, LZ), (s * LEG_X, KNEE, LZ))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, LZ), (s * KNEE_X, ANKLE, LZ))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, LZ), (s * KNEE_X, 0.06, LZ + 0.5))
    return out


def _shovel_chop(f, first, last, hit):
    """Golpe vertical da pa (attack): ergue a pa limpa por fora e acima do ombro direito, gira o punho para frente
    no impacto estendendo a lamina de ferro BEM A FRENTE da mao contra o alvo (nunca encolhida sob o braco nem
    afundada no chao), e recolhe suavemente pelo flanco direito."""
    hit = hit or first + 9
    t = f - hit
    tracks = {
        "root": [(-9, (0, 0, 0, 0, 0, 0)), (-4, (0, 0, 0, 0, 0.0, -0.06)), (0, (0, 0, 0, 0, 0.0, 0.16)),
                 (3, (0, 0, 0, 0, 0.0, 0.12)), (10, (0, 0, 0, 0, 0, 0))],
        "spine": [(-9, (0, 0, 0)), (-5, (-10, -12, 0)), (-2, (-12, -14, 0)),
                  (0, (22, 14, 0)), (3, (20, 12, 0)), (7, (8, 4, 0)), (11, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-5, (6, 8, 0)), (0, (-14, -10, 0)), (3, (-12, -8, 0)), (11, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-5, (-108, -10, -24)), (-2, (-122, -12, -26)),
                  (0, (-62, 14, -12)), (3, (-58, 12, -12)), (7, (-34, 4, -22)), (11, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-5, (-18, 0, -6)), (-2, (-22, 0, -8)),
                      (0, (-56, 6, -6)), (3, (-52, 6, -6)), (7, (-24, 2, -6)), (11, (0, 0, 0))],
        "arm.L": [(-9, (0, 0, 0)), (-4, (-14, 10, 12)), (0, (-22, -14, 16)), (3, (-18, -10, 14)), (11, (0, 0, 0))],
        "forearm.L": [(-9, (0, 0, 0)), (-4, (-10, 0, 0)), (0, (-14, 0, 0)), (11, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _ground_death(arm):
    """Re-assenta a raiz do zumbi em z=0 em cada quadro da morte (death_a salta ~0.65 m no ar nos quadros 2-3):
    pes e corpo nunca flutuam durante a queda para tras."""
    import bpy

    act = bpy.data.actions["death"]
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    moved = arm.pose.bones["root"]
    to_bone = (arm.matrix_world.to_3x3() @ moved.bone.matrix_local.to_3x3()).inverted()
    arm.animation_data.action = act
    first, last = (int(round(v)) for v in act.frame_range)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        low, _ = H._low_middle(meshes, {})
        moved.location = moved.location + to_bone @ Vector((0.0, 0.0, -low))
        moved.keyframe_insert("location", frame=f)
    moved.location = (0.0, 0.0, 0.0)
    arm.animation_data.action = None


def animate(arm):
    K.overlay(arm, {"attack": (_shovel_chop, ("root", "spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})
    _ground_death(arm)


H.build("n00B", "biped", PALETTE, make, joints(), own_arm=True, faced=True, dropped=(0.90, -0.15, 0.38), flat=True,
        keyed=animate)
