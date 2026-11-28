"""Chaos Champion (n00Z, irmão maior do n009): medido em artifacts/model-sheets/refs/n009/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00Z.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # par com n009: aqui PETRÓLEO nas ombreiras, elmo e costas, chifres creme, fio verde; nada de preto chapado
    "petrol": 0x1F5F6C, "petrol_dk": 0x1A4650, "petrol_lt": 0x2F7E8E, "skin": 0xD8702C, "skin_dk": 0xB4561F,
    "gold": 0xD8AE50, "horn": 0xF2E8CA, "visor": 0x123038, "belt": 0x4A3A2E, "boot": 0x4A3528,
    "boot_mud": 0x3A2C24, "greave": 0x34444C, "steel": 0x8C96A2, "wood": 0x6A4E38, "eye": 0x30FF40, "edge": 0x38F048,
}

# juntas (metros do biped)
HIP, KNEE, ANKLE, LEG_X = 1.15, 0.66, 0.2, 0.31
WAIST, NECK, TOP = 1.38, 2.0, 2.7
SH_X, SH_Y, EL_Y, WR_Y = 0.66, 2.0, 1.47, 0.85
HAND_X = 0.7
# pose do papel shoulder (idle_shoulder / walk_shoulder): a direita segura o cabo à frente do peito, a lâmina deita na
# ombreira direita e aponta para trás e para cima (56 graus: mais deitada, a câmera de partida a lê como olhando para trás)
ELBOW_R, HAND_R = (-0.78, 1.5, 0.1), (-0.72, 1.55, 0.6)
AIM, EDGE_UP = Vector((0, 0.83, -0.56)), Vector((0, 0.56, 0.83))


def chain(bone, tone, pts, radii, sides=4):
    """Segmentos afunilados ligando pts[i] a pts[i+1]: uma curva feita de cunhas curtas."""
    for i in range(len(pts) - 1):
        H.frustum(bone, tone, pts[i], pts[i + 1], radii[i], radii[i + 1], sides=sides)


def head():
    """Elmo de ponta com olhos verdes e os chifres creme 1,6x abertos para os lados (largura em planta)."""
    H.frustum("head", "petrol_dk", (0, 1.7, 0.1), (0, 2.34, 0.18), (0.27, 0.25), (0.17, 0.15), sides=8)    # nuca em cunha
    H.frustum("head", "petrol", (0, 1.66, 0.45), (0, 2.2, 0.4), (0.22, 0.22), (0.31, 0.29), sides=8)      # rosto do elmo: queixo estreito
    H.frustum("head", "petrol_lt", (0, 2.2, 0.4), (0, 2.52, 0.3), (0.31, 0.29), (0.05, 0.08), sides=8)    # cone claro
    H.box("head", "visor", (0, 2.0, 0.68), (0.4, 0.16, 0.06))
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.11, 2.0, 0.72), (0.12, 0.09, 0.05))
        H.chain("head", "horn", [(s * 0.2, 2.18, 0.36), (s * 0.56, 2.36, 0.38), (s * 0.84, 2.64, 0.38), (s * 0.92, 2.98, 0.34)],
                [(0.19, 0.19), (0.18, 0.18), (0.13, 0.13), (0.03, 0.03)], sides=6)


def torso():
    H.frustum("spine", "skin", (0, 1.28, 0.0), (0, 1.5, 0.0), (0.36, 0.27), (0.43, 0.3), sides=8)
    H.frustum("spine", "skin", (0, 1.5, 0.05), (0, 1.82, 0.12), (0.43, 0.3), (0.56, 0.35), sides=8)
    H.frustum("spine", "skin", (0, 1.82, 0.12), (0, 2.12, 0.2), (0.56, 0.35), (0.5, 0.3), sides=8)
    for s in (-1, 1):
        H.frustum("spine", "skin_dk", (s * 0.2, 1.66, 0.3), (s * 0.2, 1.92, 0.33), (0.17, 0.06), (0.2, 0.06), sides=6)
    H.frustum("spine", "petrol_dk", (0, 1.3, -0.2), (0, 2.26, -0.24), (0.34, 0.17), (0.46, 0.19), sides=6)     # placa das costas
    H.frustum("spine", "gold", (0, 2.16, -0.24), (0, 2.3, -0.24), (0.48, 0.2), (0.44, 0.18), sides=6)


def pelvis():
    H.frustum("pelvis", "belt", (0, 1.2, 0), (0, WAIST, 0), (0.39, 0.31), (0.38, 0.3), sides=8)
    H.frustum("pelvis", "skin", (0, 0.95, 0), (0, 1.22, 0), (0.43, 0.3), (0.39, 0.28), sides=8)
    H.frustum("pelvis", "petrol_dk", (0, 0.88, 0.3), (0, 1.26, 0.3), (0.1, 0.05), (0.19, 0.05), sides=4)
    H.frustum("pelvis", "petrol_dk", (0, 0.95, -0.26), (0, 1.3, -0.25), (0.3, 0.08), (0.4, 0.08), sides=4)
    for s in (-1, 1):
        H.frustum("pelvis", "petrol_dk", (s * 0.43, 0.96, 0.0), (s * 0.43, 1.28, 0.0), (0.08, 0.15), (0.095, 0.15), sides=4)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0), (x, HIP + 0.06, 0), (0.2, 0.23), (0.25, 0.26), sides=6)
    H.frustum(f"shin.{side}", "boot_mud", (x, ANKLE - 0.02, 0.02), (x, 0.4, 0.03), (0.25, 0.22), (0.22, 0.2), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.4, 0.03), (x, 0.55, 0.03), (0.22, 0.2), (0.21, 0.2), sides=6)
    H.frustum(f"shin.{side}", "greave", (x, 0.55, 0.03), (x, KNEE + 0.08, 0.03), (0.21, 0.2), (0.225, 0.21), sides=6)
    PP.cap(f"shin.{side}", "gold", (x, KNEE + 0.02, 0.2), 0.16)                                              # joelheira
    H.frustum(f"foot.{side}", "boot", (x, 0.09, 0.0), (x, 0.08, 0.44), (0.24, 0.18), (0.2, 0.08), sides=4)
    H.frustum(f"foot.{side}", "greave", (x, 0.02, -0.2), (x, 0.02, 0.45), (0.25, 0.02), (0.21, 0.02), sides=4)


def left_arm():
    """Braço livre (balança): pendente, braçal petróleo."""
    x, hx = SH_X, HAND_X
    H.frustum("arm.L", "skin", (x, SH_Y + 0.02, 0.0), (x, 1.75, 0.02), (0.18, 0.2), (0.21, 0.22), sides=6)
    H.frustum("arm.L", "skin", (x, 1.75, 0.02), (hx, EL_Y + 0.02, 0.03), (0.21, 0.22), (0.14, 0.15), sides=6)
    H.frustum("forearm.L", "petrol", (hx, EL_Y - 0.04, 0.0), (hx, 1.0, 0.03), (0.18, 0.19), (0.215, 0.2), sides=6)
    PP.cap("forearm.L", "gold", (hx, EL_Y, -0.02), 0.17, front=(0, 0, -1))
    H.frustum("forearm.L", "gold", (hx, 1.12, 0.02), (hx, 1.0, 0.03), (0.23, 0.22), (0.23, 0.22), sides=6)
    PP.mitten("forearm.L", "greave", (hx, 1.04, 0.04), (hx, 0.62, 0.1), 0.22, thumb=(0, 0, 1), curl=0.08)      # manopla aberta com polegar


def right_arm_and_blade():
    """Braço direito dobrado: a mão segura o cabo à frente do peito; lâmina larga deitada na ombreira, o dorso de aço
    embaixo e o fio verde vivo em cima (o lado que a câmera de partida vê)."""
    f, sh, el, hand = "forearm.R", Vector((-SH_X, SH_Y, 0)), Vector(ELBOW_R), Vector(HAND_R)
    H.frustum("arm.R", "skin", sh + Vector((0, 0.02, 0)), el, (0.2, 0.22), (0.16, 0.17), sides=6)
    H.frustum(f, "petrol", el, el.lerp(hand, 0.75), (0.19, 0.2), (0.2, 0.2), sides=6)
    PP.fist(f, "greave", tuple(hand), tuple(AIM), 0.19, knuckles=(0, 0, 1))                                 # manopla fechada no cabo

    def at(d, up=0.0):
        return hand + AIM * d + EDGE_UP * up
    H.frustum(f, "wood", at(-0.42), at(0.5), (0.08, 0.08), (0.08, 0.08), sides=6)                            # cabo
    H.frustum(f, "gold", at(-0.52), at(-0.36), (0.13, 0.13), (0.1, 0.1), sides=6)                            # pomo
    H.frustum(f, "gold", at(0.44), at(0.58), (0.12, 0.3), (0.12, 0.3), sides=4)                              # guarda
    chain(f, "steel", [at(0.56, -0.1), at(1.5, -0.1), at(1.86, 0.0)], [(0.045, 0.12), (0.05, 0.17), (0.02, 0.02)])
    chain(f, "edge", [at(0.56, 0.17), at(1.5, 0.2), at(1.86, 0.06)], [(0.08, 0.11), (0.08, 0.12), (0.03, 0.03)])


def pauldron(s, side):
    """Ombreira lisa em petróleo com a borda dourada grossa."""
    bone = f"arm.{side}"
    H.frustum(bone, "petrol", (s * 0.34, 2.3, 0.05), (s * 0.78, 1.84, 0.05), (0.25, 0.38), (0.21, 0.36), sides=6)
    H.frustum(bone, "gold", (s * 0.74, 1.88, 0.05), (s * 0.86, 1.75, 0.05), (0.23, 0.38), (0.23, 0.38), sides=6)


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        pauldron(s, side)
    left_arm()
    right_arm_and_blade()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), (SH_X, EL_Y, 0))
    out["forearm.L"] = ((HAND_X, EL_Y, 0), (HAND_X, WR_Y, 0))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


def _warcry(f, first, last, _hit):
    """Grito de guerra (CastRoar): ergue a montante verde inclinada à frente e para fora (lâmina larga bem legível de
    cima, sem encurtar num ponto vertical) enquanto o braço esquerdo dobra forte em punho cerrado sem esticar."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-10, 18, 0), "head": sc(-16, -10, 0),
        "arm.R": sc(-95, -22, -38), "forearm.R": sc(162, 18, -16),
        "arm.L": sc(-28, 14, 38), "forearm.L": sc(-72, 0, 14),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_warcry, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})


H.build("n00Z", "biped", PALETTE, make, joints(), own_arm=True, faced=True, keyed=animate)
