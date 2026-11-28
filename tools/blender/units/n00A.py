"""Satyr (n00A): medido em artifacts/model-sheets/refs/n00A/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00A.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # câmera de partida: pelo carvão-ameixa (saiu o preto), máscara e chifres em osso-creme, lenço laranja no alto
    "fur": 0x4A3D44, "fur_dk": 0x372C33, "mask": 0xE6D6A8, "glass": 0x26343C, "horn": 0xE6D6A8, "hoof": 0x8C7A62,
    "belt": 0x7A6650, "buckle": 0xC9A227, "case": 0x6E6155, "scarf": 0xE8861C, "steel": 0xD2DAE2, "shaft": 0x8A5A34,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.98, 0.52, 0.14, 0.26, 0.33
WAIST, NECK, TOP = 1.32, 1.98, 2.56
SH_X, SH_Y = 0.52, 1.95
# pose do papel (idle_caster / walk_caster): dardo carregado FORA do flanco esquerdo (cabo inteiro e ponta legiveis sem
# atravessar o peito); mao direita livre ao lado do flanco direito
JAV_BUTT, JAV_TIP = Vector((0.86, 1.16, -0.18)), Vector((0.76, 1.62, 1.38))
ELBOW = {"L": (0.76, 1.48, -0.06), "R": (-0.68, 1.44, 0.02)}
WRIST = {"L": tuple(JAV_BUTT.lerp(JAV_TIP, 0.46)), "R": (-0.64, 1.02, 0.24)}


def head():
    """Máscara de caveira de bode em osso-creme com duas lentes escuras; chifres creme 1,5x, curvados para trás."""
    z = 0.14        # cabeça projetada à frente do tronco curvado
    H.frustum("head", "fur", (0, 1.9, 0.05 + z), (0, 2.2, 0.08 + z), (0.26, 0.24), (0.3, 0.27), sides=8)                  # nuca
    H.frustum("head", "scarf", (0, 1.9, 0.08), (0, 2.06, 0.12), (0.38, 0.35), (0.31, 0.29), sides=8)                      # lenço laranja: o acento
    H.frustum("head", "mask", (0, 1.86, 0.24 + z), (0, 2.1, 0.24 + z), (0.13, 0.15), (0.23, 0.21), sides=6)               # focinho
    H.frustum("head", "mask", (0, 2.1, 0.2 + z), (0, 2.46, 0.12 + z), (0.26, 0.24), (0.29, 0.27), sides=6)                # testa
    for s in (-1, 1):
        H.frustum("head", "glass", (s * 0.13, 2.27, 0.3 + z), (s * 0.13, 2.27, 0.4 + z), (0.12, 0.12), (0.12, 0.12), sides=8)  # lentes
        H.chain("head", "horn", [(s * 0.2, 2.38, 0.06 + z), (s * 0.38, 2.635, z - 0.12), (s * 0.44, 2.635, z - 0.5)],
                [(0.14, 0.14), (0.11, 0.11), (0.03, 0.03)], sides=6)
        H.frustum("head", "fur", (s * 0.26, 2.26, z), (s * 0.62, 2.28, z - 0.04), (0.06, 0.12), (0.02, 0.03), sides=4)    # orelhas


def torso():
    H.frustum("spine", "fur", (0, WAIST - 0.05, 0), (0, 1.72, 0.05), (0.34, 0.34), (0.5, 0.4), sides=8)
    H.frustum("spine", "fur", (0, 1.72, 0.05), (0, 2.05, 0.12), (0.5, 0.4), (0.3, 0.3), sides=8)               # ombros caídos
    H.frustum("spine", "fur_dk", (0, 1.85, -0.12), (0, 2.1, -0.06), (0.38, 0.28), (0.22, 0.2), sides=6)           # corcunda
    H.frustum("pelvis", "belt", (0, 1.22, 0), (0, 1.38, 0), (0.37, 0.34), (0.36, 0.33), sides=8)
    H.box("pelvis", "buckle", (0, 1.3, 0.33), (0.16, 0.12, 0.04))
    H.frustum("pelvis", "fur_dk", (0, 0.88, 0), (0, 1.24, 0), (0.4, 0.36), (0.37, 0.34), sides=8)
    H.box("pelvis", "case", (-0.2, 1.12, -0.4), (0.44, 0.34, 0.2))                                               # estojo de munição, agora no quadril de trás


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        # coxa larga no quadril, joelho para a frente, canela para trás, casco aberto
        H.frustum(f"thigh.{side}", "fur", (s * KNEE_X, KNEE, 0.1), (s * LEG_X, HIP + 0.05, 0), (0.19, 0.2), (0.27, 0.28), sides=6)
        H.frustum(f"thigh.{side}", "fur_dk", (s * KNEE_X, KNEE - 0.04, 0.1), (s * KNEE_X, KNEE + 0.12, 0.1), (0.2, 0.2), (0.19, 0.19), sides=6)
        H.frustum(f"shin.{side}", "fur", (s * KNEE_X, ANKLE + 0.04, -0.1), (s * KNEE_X, KNEE, 0.1), (0.13, 0.13), (0.19, 0.2), sides=6)
        H.frustum(f"shin.{side}", "fur_dk", (s * KNEE_X, 0.3, -0.06), (s * KNEE_X, 0.5, 0.0), (0.12, 0.13), (0.17, 0.17), sides=6)
        H.frustum(f"foot.{side}", "hoof", (s * KNEE_X, 0.04, -0.12), (s * KNEE_X, ANKLE + 0.02, -0.1), (0.17, 0.18), (0.13, 0.14), sides=6)
        H.frustum(f"foot.{side}", "hoof", (s * KNEE_X, 0.08, 0.0), (s * KNEE_X, 0.05, 0.42), (0.17, 0.12), (0.17, 0.06), sides=4)
        H.box(f"foot.{side}", "hoof", (s * KNEE_X, 0.06, 0.38), (0.04, 0.06, 0.16))


def arms_javelin():
    """As duas mãos no dardo: esquerda atrás junto ao quadril, direita à frente; dardo no osso da mão esquerda."""
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        # p3c: bracos magros de arremessador (eram da largura do tronco), ombro em no, punho fechado no dardo
        H.frustum(f"arm.{side}", "fur_dk", (s * (SH_X - 0.06), SH_Y + 0.1, 0), (s * (SH_X + 0.08), SH_Y - 0.12, 0), (0.2, 0.21), (0.15, 0.16), sides=6)
        PP.limb(f"arm.{side}", "fur", (s * SH_X, SH_Y - 0.02, 0), tuple(elbow), (0.16, 0.17), (0.12, 0.13))
        PP.limb(f"forearm.{side}", "fur", tuple(elbow), tuple(elbow.lerp(wrist, 0.9)), (0.13, 0.14), (0.1, 0.105), swell=1.18, at=0.3)
        fist_dir = tuple(JAV_TIP - JAV_BUTT) if side == "L" else (0.0, -0.5, 0.85)
        PP.fist(f"forearm.{side}", "fur_dk", tuple(wrist), fist_dir, 0.13, knuckles=(-s, 0, 0))
    neck, barb = JAV_BUTT.lerp(JAV_TIP, 0.66), JAV_BUTT.lerp(JAV_TIP, 0.80)
    H.frustum("dart", "shaft", JAV_BUTT, neck, (0.065, 0.065), (0.065, 0.065), sides=6)
    H.frustum("dart", "scarf", JAV_BUTT.lerp(JAV_TIP, 0.56), neck, (0.10, 0.10), (0.10, 0.10), sides=6)      # amarra laranja
    H.frustum("dart", "steel", neck, barb, (0.07, 0.055), (0.17, 0.06), sides=4)                              # folha clara
    H.frustum("dart", "steel", barb, JAV_TIP, (0.17, 0.06), (0.02, 0.02), sides=4)


def make():
    head()
    torso()
    legs()
    arms_javelin()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


def _satyr_cast(f, first, last, _hit):
    """Feitico do satiro (spell): arqueia o peito para tras e ergue o braco direito vazio bem alto para cima-frente
    acima da mascara de chifres (enquanto a esquerda mantem o dardo firme fora do flanco esquerdo)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-16.0, -14.0, 0.0),
        "head": sc(-12.0, 10.0, 0.0),
        "arm.R": sc(-136.0, -16.0, -32.0),
        "forearm.R": sc(-14.0, 0.0, -10.0),
        "arm.L": sc(-14.0, 8.0, 10.0),
        "forearm.L": sc(-8.0, 0.0, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_satyr_cast, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})


# o dardo é arremessado: osso próprio na mão esquerda, some depois do golpe e volta no fim do clipe (hand_unit._thrown)
BLADE = JAV_TIP - Vector(WRIST["L"])
DART = [("dart", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (JAV_TIP - JAV_BUTT).normalized() * 0.5))]
H.build("n00A", "biped", PALETTE, make, joints(), extras=DART, thrown="dart",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f}", keyed=animate)
