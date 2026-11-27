"""Defensive Kodo Rider (o006): orc de mascara com escudo redondo erguido e lanca, sobre rinoceronte blindado.

    blender -b --factory-startup -P tools/blender/units/o006.py -- <out.glb>

Cavaleiro aumentado alem da prancha (assento->cabeca ~46 % da altura, escudo incluso); lanca grande a frente, longe da montaria.
Os bracos sao modelados como na prancha (esq. erguido); as juntas dos ossos seguem o corpo modelado.
"""
import pathlib
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # kodo areia com placas de aço claro; escudo vinho com umbo creme (era vermelho de time); faixa âmbar na cabeça
    "hide": 0xB39A62, "hide_dk": 0x8F7A4B, "belly": 0x4E3A2A, "plate": 0xB6BAC2, "plate_dk": 0x8C9098,
    "leather": 0x7A3E34, "horn": 0xDCCCA2, "eye": 0xF0A020, "skin": 0x5BC13C, "skin_dk": 0x46A02C,
    "mask": 0x7A5238, "band": 0xF2A21E, "pants": 0x5A3A28, "shield": 0x6E1E3A, "rim": 0x4C1830, "umbo": 0xEFE2BC,
    "skin_lt": 0x86D866, "pot": 0x80483A, "wood": 0x5A4A40, "steel": 0xD0D4DA, "boot": 0x3E3028,
}

LEG_X, FORE_Z, HIND_Z = 0.42, 0.58, -0.58
SEAT = 1.3
HEAD_TOP = 2.75


def mount():
    H.frustum("spine.1", "hide", (0, 0.78, -0.95), (0, 0.78, -0.02), (0.38, 0.4), (0.52, 0.42), sides=8)
    H.frustum("spine.2", "hide", (0, 0.78, -0.04), (0, 0.8, 0.7), (0.52, 0.42), (0.5, 0.44), sides=8)
    H.frustum("spine.2", "hide_dk", (0, 0.4, -0.1), (0, 0.4, 0.6), (0.4, 0.3), (0.38, 0.3), sides=8)
    H.frustum("spine.2", "hide", (0, 0.82, 0.55), (0, 0.8, 0.95), (0.44, 0.42), (0.36, 0.34), sides=8)
    H.frustum("spine.1", "belly", (0, 0.36, -0.7), (0, 0.36, 0.0), (0.4, 0.3), (0.44, 0.3), sides=8)


def plates():
    for bone, z, w in (("spine.1", -0.85, 0.36), ("spine.1", -0.6, 0.46), ("spine.1", -0.35, 0.5),
                       ("spine.2", 0.4, 0.52), ("spine.2", 0.62, 0.5), ("spine.2", 0.84, 0.42)):
        H.frustum(bone, "plate", (0, 1.1, z), (0, 1.42, z), (w + 0.12, 0.13), (w - 0.06, 0.12), sides=4)
        H.frustum(bone, "plate_dk", (0, 1.38, z), (0, 1.46, z), (w - 0.06, 0.12), (w - 0.14, 0.11), sides=4)
    H.frustum("spine.2", "leather", (0, 1.14, 0.03), (0, 1.34, 0.03), (0.41, 0.33), (0.36, 0.28), sides=8)        # sela em cunha
    H.frustum("spine.2", "leather", (0, 1.28, -0.2), (0, 1.48, -0.24), (0.26, 0.1), (0.2, 0.07), sides=4)         # arção de trás


def head():
    H.frustum("head", "hide", (0, 0.88, 0.72), (0, 0.72, 1.32), (0.4, 0.38), (0.3, 0.26), sides=8)
    H.frustum("head", "hide_dk", (0, 0.58, 1.0), (0, 0.56, 1.34), (0.24, 0.12), (0.22, 0.1), sides=6)
    H.frustum("head", "hide", (0, 0.88, 1.2), (0, 0.9, 1.48), (0.2, 0.2), (0.15, 0.13), sides=6)
    H.frustum("head", "horn", (0, 0.92, 1.4), (0, 1.5, 1.82), (0.13, 0.15), (0.015, 0.015), sides=6)
    H.frustum("head", "horn", (0, 1.0, 1.1), (0, 1.12, 1.18), (0.07, 0.07), (0.03, 0.03), sides=4)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.22, 0.95, 1.2), (s * 0.27, 0.97, 1.28), (0.05, 0.04), (0.035, 0.03), sides=4)
        H.frustum("head", "horn", (s * 0.18, 0.6, 1.36), (s * 0.26, 0.74, 1.48), (0.04, 0.04), (0.012, 0.012), sides=4)
        H.frustum("head", "hide_dk", (s * 0.3, 1.16, 0.84), (s * 0.4, 1.38, 0.82), (0.07, 0.05), (0.03, 0.03), sides=4)


def tail():
    H.chain(("tail.1", "tail.2"), "hide", [(0, 0.82, -0.9), (0, 0.66, -1.35), (0, 0.5, -1.95)],
            [(0.2, 0.18), (0.14, 0.12), (0.02, 0.02)], sides=6)


def legs():
    for s, front, hind in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z in ((front, FORE_Z), (hind, HIND_Z)):
            x = s * LEG_X
            H.frustum(f"{tag}.upper", "hide", (x, 0.95, z), (x, 0.5, z), (0.28, 0.3), (0.19, 0.2), sides=8)
            H.frustum(f"{tag}.lower", "hide_dk", (x, 0.55, z), (x, 0.15, z), (0.2, 0.21), (0.19, 0.2), sides=8)
            H.frustum(f"{tag}.lower", "hide", (x, 0.18, z), (x, 0.06, z + 0.02), (0.21, 0.22), (0.26, 0.28), sides=8)
            H.frustum(f"{tag}.lower", "horn", (x, 0.1, z + 0.1), (x, 0.0, z + 0.2), (0.2, 0.05), (0.24, 0.05), sides=6)


def bags():
    for s, r in ((1, 0.3), (-1, 0.24)):
        H.frustum("spine.2", "pot", (s * 0.66, 0.5, -0.25), (s * 0.7, 0.95, -0.25), (r * 0.8, r), (r, r * 1.1), sides=8)
        H.frustum("spine.2", "belly", (s * 0.68, 0.93, -0.25), (s * 0.69, 1.03, -0.25), (r * 0.6, r * 0.6), (r * 0.3, r * 0.3), sides=6)


def rider_body():
    """Orc em cunha: quadril -> cintura fina -> peito largo -> ombros caídos; cinto com fivela, X de correias."""
    H.frustum("rider.spine", "pants", (0, 1.25, 0.02), (0, 1.6, 0.04), (0.37, 0.3), (0.31, 0.25), sides=8)
    H.frustum("rider.spine", "skin", (0, 1.58, 0.04), (0, 2.16, 0.12), (0.29, 0.23), (0.5, 0.3), sides=8)
    H.frustum("rider.spine", "skin", (0, 2.16, 0.12), (0, 2.36, 0.14), (0.5, 0.3), (0.25, 0.21), sides=8)        # ombros caídos
    H.frustum("rider.spine", "skin_dk", (0, 1.9, 0.33), (0, 2.2, 0.39), (0.25, 0.05), (0.36, 0.05), sides=4)       # peitoral
    H.frustum("rider.spine", "leather", (0, 1.56, 0.04), (0, 1.7, 0.05), (0.335, 0.27), (0.32, 0.255), sides=8)
    H.frustum("rider.spine", "band", (0, 1.56, 0.3), (0, 1.7, 0.3), (0.085, 0.03), (0.07, 0.025), sides=4)         # fivela
    H.frustum("rider.spine", "leather", (0.22, 2.3, 0.4), (-0.2, 1.72, 0.3), (0.06, 0.035), (0.06, 0.035), sides=4)
    H.frustum("rider.spine", "leather", (-0.22, 2.3, 0.4), (0.2, 1.72, 0.3), (0.06, 0.035), (0.06, 0.035), sides=4)
    for s in (-1, 1):
        H.frustum("rider.spine", "skin", (s * 0.3, 2.36, 0.1), (s * 0.54, 2.18, 0.1), (0.16, 0.2), (0.19, 0.21), sides=6)   # deltoide


def rider_head():
    """Cabeça em planos: queixo -> maçãs -> crânio que afina, topo um tom acima; máscara de couro, faixa âmbar, presas."""
    H.frustum("rider.head", "skin_dk", (0, 2.3, 0.12), (0, 2.44, 0.14), (0.19, 0.19), (0.17, 0.18), sides=6)       # pescoço
    H.frustum("rider.head", "skin", (0, 2.36, 0.15), (0, 2.52, 0.15), (0.2, 0.22), (0.28, 0.27), sides=8)
    H.frustum("rider.head", "skin", (0, 2.52, 0.15), (0, 2.62, 0.14), (0.28, 0.27), (0.27, 0.26), sides=8)
    H.frustum("rider.head", "mask", (0, 2.36, 0.32), (0, 2.52, 0.45), (0.15, 0.08), (0.2, 0.1), sides=6)
    H.frustum("rider.head", "band", (0, 2.56, 0.14), (0, 2.68, 0.14), (0.31, 0.3), (0.29, 0.28), sides=8)
    H.frustum("rider.head", "skin_lt", (0, 2.66, 0.14), (0, HEAD_TOP, 0.12), (0.27, 0.26), (0.15, 0.15), sides=8)
    H.frustum("rider.head", "band", (0.04, 2.6, -0.14), (0.1, 2.36, -0.28), (0.07, 0.04), (0.03, 0.02), sides=4)   # ponta da faixa
    for s in (-1, 1):
        H.frustum("rider.head", "skin", (s * 0.26, 2.5, 0.12), (s * 0.5, 2.68, 0.08), (0.07, 0.05), (0.012, 0.012), sides=4)
        H.frustum("rider.head", "eye", (s * 0.1, 2.52, 0.38), (s * 0.12, 2.53, 0.42), (0.045, 0.03), (0.035, 0.02), sides=4)
        H.frustum("rider.head", "horn", (s * 0.12, 2.36, 0.36), (s * 0.15, 2.5, 0.44), (0.04, 0.04), (0.012, 0.012), sides=4)


def rider_legs():
    """Coxa e canela em cunha com joelho, bota de cano dobrado com bico e sola (presas ao dorso do kodo)."""
    for s in (-1, 1):
        H.frustum("spine.2", "pants", (s * 0.2, 1.4, 0.0), (s * 0.55, 1.12, 0.2), (0.18, 0.21), (0.14, 0.15), sides=6)
        H.frustum("spine.2", "pants", (s * 0.55, 1.2, 0.2), (s * 0.57, 1.06, 0.24), (0.15, 0.16), (0.14, 0.14), sides=6)    # joelho
        H.frustum("spine.2", "pants", (s * 0.55, 1.14, 0.2), (s * 0.62, 0.86, 0.14), (0.14, 0.15), (0.11, 0.12), sides=6)
        H.frustum("spine.2", "leather", (s * 0.61, 0.94, 0.15), (s * 0.62, 0.84, 0.14), (0.145, 0.155), (0.13, 0.14), sides=6)  # cano dobrado
        H.frustum("spine.2", "boot", (s * 0.62, 0.88, 0.13), (s * 0.63, 0.66, 0.16), (0.12, 0.13), (0.13, 0.14), sides=6)
        H.frustum("spine.2", "boot", (s * 0.63, 0.7, 0.18), (s * 0.64, 0.64, 0.46), (0.13, 0.09), (0.1, 0.05), sides=4)      # bico
        H.frustum("spine.2", "belly", (s * 0.63, 0.61, 0.06), (s * 0.64, 0.6, 0.47), (0.13, 0.025), (0.1, 0.025), sides=4)   # sola


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def limb(bones, shoulder, elbow, wrist):
    """Braço de orc em duas cunhas (0,38 m no ombro contra 1,0 m de tronco), cotovelo marcado, braçadeira de couro."""
    upper, fore = bones
    H.frustum(upper, "skin", shoulder, elbow, (0.19, 0.19), (0.15, 0.15), sides=6)
    H.frustum(fore, "skin", lerp(elbow, wrist, -0.18), lerp(elbow, wrist, 0.3), (0.16, 0.16), (0.15, 0.15), sides=6)     # cotovelo
    H.frustum(fore, "leather", lerp(elbow, wrist, 0.25), lerp(elbow, wrist, 0.8), (0.165, 0.165), (0.14, 0.14), sides=6)
    H.frustum(fore, "skin", lerp(elbow, wrist, 0.78), wrist, (0.125, 0.125), (0.13, 0.13), sides=6)


# escudo à frente do peito, do lado esquerdo, de face para o inimigo e um pouco para cima (a câmera de partida vê a
# face; a cabeça do cavaleiro fica livre atrás dele). Erguido acima da cabeça ele não protegia nada e lia como um
# chapéu que escondia o cavaleiro em todo clipe.
SH_C, SH_N = Vector((0.6, 2.1, 0.78)), Vector((0.2, 0.4, 0.9)).normalized()
ELBOW_L, HAND_L = (0.76, 1.84, 0.3), (0.56, 2.04, 0.66)


def shield_arm():
    """Escudo redondo vinho com umbo creme, erguido à frente e acima da cabeça, deitado (a face olha para a frente e para
    cima): quase no eixo, a câmera de partida o vê inteiro dos dois lados. A mão fecha na alça atrás do escudo."""
    limb(("rider.arm.L", "rider.forearm.L"), (0.5, 2.2, 0.1), ELBOW_L, HAND_L)
    grip = Vector(HAND_L) + Vector((-0.06, 0.02, 0.0))
    H.frustum("rider.forearm.L", "leather", grip + Vector((-0.2, -0.02, -0.01)), grip + Vector((0.16, -0.02, -0.01)), (0.05, 0.05), (0.05, 0.05), sides=4)   # alça
    H.frustum("rider.forearm.L", "skin", grip + Vector((-0.13, -0.03, -0.03)), grip + Vector((0.1, -0.03, -0.03)), (0.15, 0.14), (0.14, 0.13), sides=6)       # punho
    H.frustum("rider.forearm.L", "skin_dk", grip + Vector((-0.1, 0.04, -0.14)), grip + Vector((0.08, 0.05, -0.13)), (0.05, 0.05), (0.04, 0.04), sides=4)     # polegar
    H.frustum("rider.forearm.L", "rim", SH_C - SH_N * 0.08, SH_C + SH_N * 0.04, (0.56, 0.56), (0.58, 0.58), sides=10)
    H.frustum("rider.forearm.L", "shield", SH_C + SH_N * 0.04, SH_C + SH_N * 0.12, (0.5, 0.5), (0.42, 0.42), sides=10)
    H.frustum("rider.forearm.L", "umbo", SH_C + SH_N * 0.12, SH_C + SH_N * 0.3, (0.24, 0.24), (0.08, 0.08), sides=6)


LANCE_A, LANCE_B = (-0.82, 1.28, -0.7), (-0.84, 1.6, 1.4)
# o conto fica curto atrás do punho (0,2 da linha): com 0,85 m para trás ele entrava no tronco do cavaleiro no corte
# e varria a sela ao cair na morte
LANCE_BUTT = tuple(a + (b - a) * 0.2 for a, b in zip(LANCE_A, LANCE_B))


def spear():
    """Lança grossa na mão direita, nivelada à frente ao lado da cabeça do kodo, ponta larga de aço claro; punho fechado
    em volta do cabo, polegar por cima."""
    limb(("rider.arm.R", "rider.forearm.R"), (-0.5, 2.2, 0.1), (-0.72, 1.82, 0.14), (-0.8, 1.55, 0.2))
    H.frustum("rider.forearm.R", "skin", lerp(LANCE_A, LANCE_B, 0.39), lerp(LANCE_A, LANCE_B, 0.52), (0.165, 0.17), (0.15, 0.155), sides=6)
    a, b = lerp(LANCE_A, LANCE_B, 0.4), lerp(LANCE_A, LANCE_B, 0.51)
    H.frustum("rider.forearm.R", "skin_dk", (a[0] + 0.1, a[1] + 0.13, a[2]), (b[0] + 0.1, b[1] + 0.13, b[2]), (0.055, 0.05), (0.04, 0.04), sides=4)
    H.frustum("rider.forearm.R", "wood", LANCE_BUTT, LANCE_B, (0.11, 0.11), (0.095, 0.095), sides=6)
    H.frustum("rider.forearm.R", "plate_dk", (-0.84, 1.58, 1.32), (-0.84, 1.62, 1.46), (0.13, 0.13), (0.16, 0.16), sides=6)
    H.frustum("rider.forearm.R", "steel", (-0.84, 1.6, 1.42), (-0.84, 1.7, 2.15), (0.24, 0.1), (0.02, 0.02), sides=4)


def make():
    mount()
    plates()
    head()
    tail()
    legs()
    bags()
    with H.riding():
        rider_body()
        rider_head()
        rider_legs()
        shield_arm()
        with H.held():
            spear()


def joints():
    out = {"head": ((0, 0.85, 0.7), (0, 0.8, 1.3)),
           "tail.1": ((0, 0.82, -0.9), (0, 0.66, -1.35)), "tail.2": ((0, 0.66, -1.35), (0, 0.5, -1.95)),
           "rider.spine": ((0, SEAT, 0.02), (0, 2.3, 0.12)), "rider.head": ((0, 2.3, 0.12), (0, HEAD_TOP, 0.14)),
           "rider.arm.L": ((0.5, 2.2, 0.1), ELBOW_L), "rider.forearm.L": (ELBOW_L, HAND_L),
           "rider.arm.R": ((-0.5, 2.2, 0.1), (-0.72, 1.82, 0.14)), "rider.forearm.R": ((-0.72, 1.82, 0.14), (-0.82, 1.4, 0.26))}
    for s, f, h in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z in ((f, FORE_Z), (h, HIND_Z)):
            out[f"{tag}.upper"] = ((s * LEG_X, 0.95, z), (s * LEG_X, 0.52, z))
            out[f"{tag}.lower"] = ((s * LEG_X, 0.52, z), (s * LEG_X, 0.06, z))
    return out


# o escudo era medido como arma da mão esquerda: no golpe de duas mãos (lance = stab_2h) o braço do escudo ia ao cabo
# da lança e a lança saía da mão; o escudo fica parado, só a mão direita golpeia
# playtest alpha-19 ("humanoide muito pequeno" na montaria): o cavaleiro cresce 1.12x em volta do assento, a montaria não
RIDER_K = 1.12
def shield_stays(arm):
    """Morte e magia: o braço do escudo fica como o cavaleiro o carrega. Na morte o braço da referência, feito para um
    braço pendente, atravessava a cabeça com o escudo (75 faces); na magia (cast_staff chaveia os dois braços) o
    escudo girava para trás das costas, por dentro do tronco."""
    names = ("rider.arm.L", "rider.forearm.L")
    for act in (bpy.data.actions[name] for name in ("death", "spell")):
        for cb in (cb for layer in act.layers for strip in layer.strips for cb in strip.channelbags):
            for curve in [f for f in cb.fcurves if f.data_path.startswith(tuple(f'pose.bones["{n}"]' for n in names))]:
                cb.fcurves.remove(curve)
        arm.animation_data.action = act
        for frame in (int(round(f)) for f in act.frame_range):
            for name in names:
                arm.pose.bones[name].rotation_quaternion = (1, 0, 0, 0)
                arm.pose.bones[name].keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


# morte: a lança tomba para fora e para o chão ao lado do kodo (ficava nivelada a 1,5 m, através da sela na queda)
H.build("o006", "mounted", PALETTE, make, joints(), hand="L:still;R", rider=RIDER_K, dropped=(0.8, -0.7, 0.3), keyed=shield_stays)
