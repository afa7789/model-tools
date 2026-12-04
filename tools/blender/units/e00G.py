"""Visioneer (e00G): ex-mineiro cego da mata (pedido 2026-12-04, docs/lore.md "visionário = ex-mineiro cego que ainda
leva a lâmpada e sente o pulso"): venda de linho nos olhos, capacete de mina velho com musgo e galhinhos brotando,
musgo e galhos nos ombros, macacão de lona; a lanterna de mineiro acesa na corrente, erguida sobre o ombro direito
no lugar da antiga bola de demolição (papel shoulder: mesma corrente, mesmos ossos, mesmos clipes). Sem olhos.
A lanterna chega à mesma altura da bola (topo ~3,2): a caixa de repouso, e com ela a escala 0,8, não muda.

    blender -b --factory-startup -P tools/blender/units/e00G.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "skin": 0xC8987A, "skin_dk": 0x9A6E56, "beard": 0xA8A294, "blind": 0xE2D6B8, "blind_dk": 0xA8987A,
    "helmet": 0x9A8A52, "helmet_dk": 0x5E5434, "lamp_dead": 0x3A3632, "moss": 0x6AA83E, "moss_dk": 0x3E6E2A,
    "twig": 0x6E4E30, "leaf": 0x9ACB4E, "canvas": 0x7A6444, "canvas_dk": 0x54452F, "shirt": 0x6E8290,
    "pants": 0x4E4636, "boot": 0x3E3028, "sole": 0x261E1A, "belt": 0x5A3E26, "buckle": 0xB89040, "pouch": 0x8A6A3C,
    "steel": 0x8A8A90, "steel_dk": 0x4E4A52, "frame": 0x3A3834, "brass": 0xC09A44, "glow": 0xFFCE3A,
    "glow_lt": 0xFFF2A8,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.12, 0.56, 0.17, 0.26, 0.30
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.62, 2.0, 0.74, 1.5, 1.04
EL_Z, WR_Z = -0.06, 0.16                                # braço livre: cotovelo atrás, punho à frente
# papel shoulder: a mão direita segura a corrente à frente do ombro; a lanterna fica erguida atrás da cabeça,
# puxada para o centro (lê dos dois lados), no mesmo lugar e altura da antiga bola
ELBOW_R, HAND_R, LAMP = (-0.82, 1.56, 0.16), (-0.56, 1.98, 0.42), (-0.16, 2.74, -0.62)
LAMP_W, LAMP_LOW, LAMP_TOP = 0.3, 2.3, 3.2              # meia largura, pé e argola


def head():
    H.frustum("head", "skin", (0, 1.98, 0.16), (0, 2.4, 0.16), (0.18, 0.2), (0.2, 0.21), sides=6)            # cabeça
    H.frustum("head", "skin_dk", (0, 2.2, 0.36), (0, 2.08, 0.44), (0.05, 0.04), (0.04, 0.03), sides=4)         # nariz
    H.chain("head", "beard", [(0, 2.16, 0.3), (0, 1.98, 0.36), (0, 1.74, 0.34)], [(0.19, 0.08), (0.17, 0.08), (0.05, 0.04)], sides=6)
    H.frustum("head", "blind", (0, 2.2, 0.17), (0, 2.34, 0.17), (0.225, 0.235), (0.225, 0.235), sides=6)     # venda nos olhos
    H.frustum("head", "blind_dk", (0, 2.27, -0.08), (0.08, 1.98, -0.3), (0.07, 0.02), (0.05, 0.02), sides=4)  # pontas do nó
    H.frustum("head", "blind_dk", (0, 2.27, -0.08), (-0.1, 2.02, -0.26), (0.06, 0.02), (0.04, 0.02), sides=4)
    H.frustum("head", "helmet_dk", (0, 2.4, 0.14), (0, 2.44, 0.14), (0.27, 0.28), (0.26, 0.27), sides=8)     # aba curta: a venda aparece
    H.frustum("head", "helmet", (0, 2.44, 0.14), (0, 2.66, 0.13), (0.23, 0.24), (0.12, 0.13), sides=8)       # casco amassado
    H.box("head", "lamp_dead", (0, 2.52, 0.37), (0.12, 0.1, 0.06))                                          # lâmpada do capacete, apagada
    H.frustum("head", "moss", (0.04, 2.6, 0.1), (0.04, 2.7, 0.1), (0.17, 0.15), (0.08, 0.07), sides=6)       # musgo no topo
    twig("head", (0.05, 2.66, 0.08), (0.2, 2.98, -0.06))
    twig("head", (-0.08, 2.62, 0.12), (-0.24, 2.86, 0.26))


def twig(bone, a, b):
    """Galhinho que brota do musgo, com uma folha na ponta."""
    H.frustum(bone, "twig", a, b, (0.035, 0.035), (0.012, 0.012), sides=4)
    H.frustum(bone, "leaf", b, Vector(b) + (Vector(b) - Vector(a)) * 0.3 + Vector((0.06, 0, 0)), (0.06, 0.02), (0.01, 0.01), sides=4)


def torso():
    H.frustum("spine", "shirt", (0, 1.15, 0), (0, 1.55, 0), (0.3, 0.26), (0.4, 0.3), sides=8)
    H.frustum("spine", "shirt", (0, 1.55, 0.0), (0, 2.0, 0.08), (0.4, 0.3), (0.6, 0.38), sides=8)
    H.frustum("spine", "shirt", (0, 2.0, 0.08), (0, 2.16, 0.12), (0.6, 0.38), (0.28, 0.26), sides=8)
    H.frustum("spine", "canvas", (0, 1.2, 0.26), (0, 1.86, 0.34), (0.3, 0.05), (0.26, 0.05), sides=4)          # peito do macacão
    for s in (-1, 1):
        P.strap("spine", "canvas_dk", (s * 0.22, 1.84, 0.36), (s * 0.36, 2.06, 0.1), 0.05, 0.03)               # suspensórios
        P.strap("spine", "canvas_dk", (s * 0.36, 2.06, 0.1), (s * 0.2, 1.4, -0.36), 0.05, 0.03)
        H.frustum("spine", "moss", (s * 0.3, 2.06, 0.02), (s * 0.58, 1.98, 0.0), (0.18, 0.24), (0.14, 0.2), sides=6)   # musgo nos ombros
        H.frustum("spine", "moss_dk", (s * 0.3, 1.96, -0.2), (s * 0.5, 1.9, -0.26), (0.12, 0.08), (0.08, 0.06), sides=6)
    twig("spine", (0.46, 2.1, -0.05), (0.66, 2.46, -0.2))
    twig("spine", (0.32, 2.08, -0.12), (0.36, 2.4, -0.34))
    twig("spine", (-0.18, 1.9, -0.32), (-0.3, 2.2, -0.56))
    H.frustum("spine", "moss", (0, 1.5, -0.33), (0, 1.86, -0.36), (0.24, 0.05), (0.3, 0.05), sides=6)           # musgo nas costas
    H.frustum("pelvis", "pants", (0, 0.8, 0), (0, 1.22, 0), (0.4, 0.32), (0.38, 0.3), sides=8)
    H.frustum("pelvis", "belt", (0, 1.14, 0), (0, 1.28, 0), (0.42, 0.33), (0.41, 0.32), sides=8)
    H.box("pelvis", "buckle", (0, 1.21, 0.33), (0.14, 0.12, 0.04))
    P.pouch("pelvis", "pouch", "belt", (0.3, 1.12, 0.2), 0.1)
    P.pouch("pelvis", "pouch", "belt", (-0.32, 1.12, 0.16), 0.09)


def leg(s, side):
    x = s * KNEE_X
    P.limb(f"thigh.{side}", "pants", (s * LEG_X, HIP + 0.05, 0), (x, KNEE - 0.02, 0.03), (0.24, 0.26), (0.17, 0.19))
    P.cap(f"shin.{side}", "canvas_dk", (x, KNEE, 0.08), 0.13)
    P.limb(f"shin.{side}", "pants", (x, KNEE - 0.02, 0.02), (x, ANKLE, 0), (0.17, 0.19), (0.13, 0.14), swell=1.12, at=0.3)
    f = f"foot.{side}"          # bota de mina: sola sobre o chão (min_y 0), cano dobrado
    H.frustum(f, "sole", (x, 0.045, -0.14), (x, 0.045, 0.46), (0.18, 0.045), (0.14, 0.035), sides=4)
    H.frustum(f, "boot", (x, 0.07, -0.03), (x, ANKLE + 0.05, -0.02), (0.17, 0.19), (0.15, 0.16), sides=6)
    H.chain(f, "boot", [(x, 0.18, 0.08), (x, 0.14, 0.3), (x, 0.13, 0.46)], [(0.16, 0.13), (0.16, 0.09), (0.1, 0.055)], sides=6)
    H.frustum(f"shin.{side}", "canvas_dk", (x, ANKLE + 0.02, -0.02), (x, ANKLE + 0.14, -0.02), (0.16, 0.18), (0.19, 0.2), sides=6)


def arm_left():
    el, wr = (EL_X, EL_Y, EL_Z), (EL_X, WR_Y, WR_Z)
    P.limb("arm.L", "shirt", (SH_X, SH_Y + 0.03, 0), el, (0.19, 0.2), (0.14, 0.15))
    P.cap("forearm.L", "canvas_dk", el, 0.12, front=(0, 0, -1))
    P.limb("forearm.L", "skin", el, wr, (0.14, 0.15), (0.12, 0.13), swell=1.2, at=0.3)
    H.frustum("forearm.L", "shirt", (EL_X, EL_Y - 0.02, EL_Z + 0.02), (EL_X, EL_Y - 0.18, EL_Z + 0.06), (0.16, 0.17), (0.15, 0.16), sides=6)   # manga dobrada
    P.mitten("forearm.L", "skin", wr, (EL_X, WR_Y - 0.3, WR_Z + 0.08), 0.12, thumb=(0, 0, 1), curl=0.06)       # mão aberta, tateando


def arm_right():
    el, hand = Vector(ELBOW_R), Vector(HAND_R)
    P.limb("arm.R", "shirt", (-SH_X, SH_Y + 0.03, 0), tuple(el), (0.19, 0.2), (0.14, 0.15))
    P.cap("forearm.R", "canvas_dk", tuple(el), 0.12, front=(-1, 0, 0))
    P.limb("forearm.R", "skin", tuple(el), tuple(el.lerp(hand, 0.7)), (0.14, 0.15), (0.13, 0.14), swell=1.2, at=0.3)
    H.frustum("forearm.R", "shirt", el.lerp(hand, 0.05), el.lerp(hand, 0.3), (0.16, 0.17), (0.15, 0.16), sides=6)
    P.fist("forearm.R", "skin", tuple(hand), tuple(chain_mid() - hand), 0.14, knuckles=(0, 0, 1))               # punho na corrente


def chain_mid():
    return Vector(HAND_R).lerp(Vector((LAMP[0], LAMP_TOP, LAMP[2])), 0.45) + Vector((0, 0.18, 0.06))


def lantern():
    """Lanterna de mineiro acesa (o acento quente): pé e tampa de latão, vidro amarelo vivo entre quatro montantes
    finos de ferro, chapéu em pirâmide e a argola onde a corrente prende."""
    hand, (x, _, z), w = Vector(HAND_R), LAMP, LAMP_W
    ring = Vector((x, LAMP_TOP - 0.06, z))
    pts = [hand.lerp(chain_mid(), t / 4) for t in range(4)] + [chain_mid().lerp(ring, t / 4) for t in range(5)]
    for k in range(len(pts) - 1):                                                                                # corrente: elos alternados
        H.frustum("forearm.R", "steel" if k % 2 else "steel_dk", pts[k], pts[k + 1], (0.06, 0.03) if k % 2 else (0.03, 0.06),
                  (0.06, 0.03) if k % 2 else (0.03, 0.06), sides=4)
    H.frustum("forearm.R", "brass", (x, LAMP_LOW, z), (x, LAMP_LOW + 0.1, z), (w * 0.9, w * 0.9), (w, w), sides=8)      # pé
    H.frustum("forearm.R", "glow", (x, LAMP_LOW + 0.1, z), (x, 2.62, z), (w * 0.82, w * 0.82), (w * 0.86, w * 0.86), sides=8)
    H.frustum("forearm.R", "glow_lt", (x, 2.62, z), (x, 2.9, z), (w * 0.86, w * 0.86), (w * 0.78, w * 0.78), sides=8)
    for dx, dz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):                                                         # montantes
        c = Vector((x + dx * w * 0.72, 0, z + dz * w * 0.72))
        H.frustum("forearm.R", "frame", (c.x, LAMP_LOW + 0.08, c.z), (c.x, 2.92, c.z), (0.025, 0.025), (0.025, 0.025), sides=4)
    H.frustum("forearm.R", "brass", (x, 2.9, z), (x, 3.06, z), (w, w), (w * 0.3, w * 0.3), sides=8)                   # chapéu
    H.frustum("forearm.R", "frame", (x, 3.06, z), (x, LAMP_TOP, z), (0.1, 0.04), (0.1, 0.04), sides=4)               # argola


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    lantern()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.4, 0)), "spine": ((0, 1.4, 0), (0, 2.1, 0)), "head": ((0, 2.1, 0), (0, 2.72, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), (EL_X, EL_Y, EL_Z))
    out["forearm.L"] = ((EL_X, EL_Y, EL_Z), (EL_X, WR_Y, WR_Z))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


H.build("e00G", "biped", PALETTE, make, joints())
