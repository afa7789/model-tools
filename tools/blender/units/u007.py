"""Plague Bearer (u007): refeito no playtest alpha-19 ("desproporcional, não parece mais um zumbi grande, roupa preta
demais"). Um zumbi grande e inchado, medido em artifacts/model-sheets/refs/u007/sheet.jpg: barriga enorme de pele
verde-pálida podre À MOSTRA (costura, manchas roxas, bolhas, a placa de metal da prancha), poucos trapos (tanga rasgada
oliva e uma tira no peito), sacos da peste e vidros de gosma verde no cinto de corda, respiro com fumaça verde no ombro
e a mangueira da prancha; braços compridos e magros, a mão direita ergue um saco da peste pela corda (o golpe por cima).
Tamanho: escala de data/models.tsv fixada para ele ficar entre o Suffocated Zombie e o Flesh Golem na partida.

    blender -b --factory-startup -P tools/blender/units/u007.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # pele verde-pálida podre (o tom dominante), manchas roxas e verde-escuras; trapos oliva, nada de preto
    "skin": 0xA9BC86, "skin_lt": 0xC8D6A4, "rot": 0x71844E, "bruise": 0x7E4058, "stitch": 0x5A463C, "pus": 0xDDE57A,
    "rag": 0x7E6E4A, "rag_dk": 0x625538, "rope": 0x9A7C50, "boot": 0x5A4636, "sole": 0x3A2E28, "mouth": 0x4A3036,
    "sack": 0xB49C6C, "sack_dk": 0x927C52, "glass": 0x7FCF96, "ooze": 0x3CF06A, "ooze_lt": 0x9CFFA0,
    "metal": 0x8C8E94, "metal_dk": 0x5E5E66, "hose": 0x2FA058,
}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.5, 0.16, 0.32
WAIST, NECK, TOP = 1.36, 2.08, 2.62
SH_X, SH_Y = 0.6, 1.98
# pose do papel (idle_brute / walk_brute): punho esquerdo pendendo à frente do joelho; o direito ergue o saco pela corda
L_EL, L_WR = (0.84, 1.48, 0.26), (0.8, 1.04, 0.6)
R_EL, R_WR = (-0.86, 1.82, 0.46), (-0.58, 2.28, 0.86)
SACK = Vector((-0.52, 1.6, 1.02))
# a barriga: (y, meia largura, meia profundidade, z do centro), dos quadris ao peito
BELLY = ((0.78, 0.36, 0.34, 0.06), (0.94, 0.6, 0.58, 0.14), (1.18, 0.76, 0.74, 0.2), (1.44, 0.76, 0.72, 0.2),
         (1.7, 0.66, 0.6, 0.14), (1.92, 0.52, 0.44, 0.06), (2.08, 0.36, 0.3, 0.02))


def head():
    """Cabeça pequena e careca afundada à frente entre os ombros, queixo mole caído; sem olhos (a prancha só sugere)."""
    H.frustum("head", "skin", (0, 1.98, 0.2), (0, 2.34, 0.26), (0.2, 0.2), (0.22, 0.22), sides=8)
    H.frustum("head", "skin_lt", (0, 2.34, 0.26), (0, 2.5, 0.22), (0.22, 0.22), (0.12, 0.13), sides=8)
    H.frustum("head", "rot", (0, 1.96, 0.36), (0, 2.12, 0.42), (0.13, 0.08), (0.16, 0.09), sides=6)           # queixo caído
    H.box("head", "mouth", (0, 2.13, 0.44), (0.18, 0.06, 0.03))
    H.frustum("head", "bruise", (0.12, 2.26, 0.36), (0.16, 2.3, 0.4), (0.06, 0.05), (0.04, 0.03), sides=5)    # mancha na testa


def belly():
    """A barriga inchada à mostra: anéis de pele no pelve e no tronco, manchas, bolhas, a costura em arco e a placa."""
    for (y0, w0, d0, z0), (y1, w1, d1, z1) in zip(BELLY, BELLY[1:]):
        H.frustum("pelvis" if y1 <= WAIST else "spine", "skin", (0, y0, z0), (0, y1, z1), (w0, d0), (w1, d1), sides=10)
    for x, y, z, r, tone in ((0.42, 1.5, 0.78, 0.18, "bruise"), (-0.5, 1.2, 0.68, 0.16, "rot"), (0.3, 1.0, 0.66, 0.13, "rot"),
                             (-0.24, 1.76, 0.6, 0.14, "bruise"), (0.62, 1.12, 0.42, 0.15, "bruise")):
        H.frustum("spine" if y > WAIST else "pelvis", tone, (x * 0.96, y, z * 0.97), (x, y, z + 0.06), (r, r * 0.8), (r * 0.8, r * 0.6), sides=6)
    for x, y, z in ((0.12, 1.62, 0.9), (-0.36, 1.46, 0.86), (0.5, 1.28, 0.72)):                             # bolhas
        H.frustum("spine", "pus", (x, y, z), (x * 1.04, y, z + 0.08), (0.07, 0.07), (0.03, 0.03), sides=6)
    for i in range(7):                                                                                       # costura em arco
        t = i / 6
        x, y = -0.46 + 0.92 * t, 1.3 - 0.12 * (1 - (2 * t - 1) ** 2)
        z = 0.9 - 0.2 * abs(2 * t - 1)
        H.box("spine" if y > WAIST else "pelvis", "stitch", (x, y, z), (0.03, 0.16, 0.05))
    H.box("spine", "bruise", (0, 1.52, 0.9), (0.4, 0.34, 0.04))                                              # placa da prancha
    H.box("spine", "metal", (0, 1.52, 0.93), (0.3, 0.26, 0.04))
    H.frustum("spine", "skin_lt", (0, 1.9, 0.0), (0, 2.18, 0.0), (0.56, 0.42), (0.3, 0.26), sides=8)          # ombros caídos


def rags():
    """Poucos trapos: tanga rasgada no quadril, uma tira oliva cruzando o peito, cinto de corda sob a barriga."""
    H.frustum("pelvis", "rag", (0, 0.74, 0.04), (0, 1.0, 0.08), (0.48, 0.42), (0.6, 0.56), sides=8)
    for x, z in ((0.34, 0.36), (-0.3, 0.4), (0.0, 0.48), (0.52, -0.1), (-0.5, -0.06), (0.1, -0.4)):           # farrapos da barra
        H.frustum("pelvis", "rag_dk", (x, 0.82, z), (x * 1.05, 0.52, z * 1.08), (0.11, 0.04), (0.04, 0.02), sides=4)
    H.frustum("pelvis", "rope", (0, 0.96, 0.1), (0, 1.04, 0.12), (0.64, 0.6), (0.64, 0.6), sides=10)
    strap = [(0.5, 2.06, 0.18), (0.3, 1.86, 0.64), (-0.1, 1.5, 0.86), (-0.46, 1.16, 0.76), (-0.64, 1.0, 0.4)]
    H.chain(["spine", "spine", "spine", "pelvis"], "rag_dk", strap, [(0.1, 0.03)] * 5, sides=4)


def plague_gear():
    """Sacos da peste e vidros de gosma no cinto (nunca um tanque nas costas); o respiro do ombro e a mangueira."""
    for x, z in ((0.6, 0.3), (-0.58, -0.32)):                                                                # sacos amarrados
        H.frustum("pelvis", "rope", (x, 1.0, z), (x * 1.04, 0.86, z * 1.04), (0.05, 0.05), (0.07, 0.07), sides=6)
        H.chain("pelvis", "sack", [(x * 1.05, 0.88, z * 1.05), (x * 1.1, 0.7, z * 1.1), (x * 1.08, 0.5, z * 1.06)],
                [(0.12, 0.1), (0.2, 0.18), (0.15, 0.13)], sides=7)
        H.frustum("pelvis", "ooze", (x * 1.08, 0.5, z * 1.06), (x * 1.08, 0.4, z * 1.06), (0.08, 0.07), (0.02, 0.02), sides=5)   # pinga
    for x, z in ((0.34, 0.6), (-0.2, 0.66)):                                                                 # vidros de gosma
        H.frustum("pelvis", "metal_dk", (x, 0.97, z), (x, 0.92, z + 0.02), (0.07, 0.07), (0.07, 0.07), sides=6)
        H.frustum("pelvis", "glass", (x, 0.92, z + 0.02), (x, 0.62, z + 0.05), (0.11, 0.11), (0.1, 0.1), sides=6)
        H.frustum("pelvis", "ooze", (x, 0.84, z + 0.03), (x, 0.66, z + 0.05), (0.115, 0.115), (0.105, 0.105), sides=6)
    H.frustum("spine", "metal_dk", (0.42, 2.1, -0.06), (0.44, 2.28, -0.08), (0.1, 0.1), (0.09, 0.09), sides=6)    # respiro
    H.frustum("spine", "ooze", (0.44, 2.28, -0.08), (0.46, 2.5, -0.1), (0.12, 0.12), (0.24, 0.24), sides=6)
    H.frustum("spine", "ooze_lt", (0.46, 2.5, -0.1), (0.48, 2.72, -0.12), (0.24, 0.24), (0.08, 0.08), sides=6)
    hose = [(0.44, 2.12, 0.08), (0.56, 1.96, 0.5), (0.4, 1.74, 0.82), (0.18, 1.6, 0.94)]
    H.chain("spine", "hose", hose, [(0.05, 0.05)] * 4, sides=6)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0.04), (x, HIP + 0.04, 0.02), (0.24, 0.25), (0.3, 0.31), sides=7)
    H.frustum(f"thigh.{side}", "rot", (x + s * 0.12, 0.78, 0.18), (x + s * 0.14, 0.7, 0.22), (0.08, 0.06), (0.06, 0.04), sides=5)
    H.frustum(f"shin.{side}", "skin", (x, ANKLE + 0.08, 0), (x, KNEE + 0.02, 0.02), (0.18, 0.19), (0.23, 0.24), sides=7)
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, 0.36, 0), (0.22, 0.23), (0.21, 0.22), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.13, 0.06), (x, 0.1, 0.44), (0.23, 0.13), (0.2, 0.08), sides=4)
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.18), (x, 0.02, 0.46), (0.24, 0.022), (0.21, 0.022), sides=4)


def arm(s, side, el, wr):
    """Braços compridos e magros de zumbi (nada de braço de brutamontes), manchas roxas, mão grande e mole."""
    el, wr = Vector(el), Vector(wr)
    hand = wr + (wr - el).normalized() * 0.26
    H.frustum(f"arm.{side}", "skin_lt", (s * SH_X, SH_Y + 0.04, 0), (s * SH_X, SH_Y - 0.12, 0), (0.18, 0.2), (0.2, 0.21), sides=7)
    H.frustum(f"arm.{side}", "skin", (s * SH_X, SH_Y - 0.06, 0), el, (0.17, 0.18), (0.14, 0.14), sides=7)
    H.frustum(f"forearm.{side}", "skin", el, wr, (0.14, 0.14), (0.12, 0.12), sides=7)
    H.frustum(f"forearm.{side}", "bruise", el.lerp(wr, 0.3), el.lerp(wr, 0.6), (0.15, 0.15), (0.14, 0.14), sides=7)
    H.frustum(f"forearm.{side}", "rot", wr, hand, (0.15, 0.14), (0.19, 0.17), sides=6)


def sack():
    """O saco da peste erguido pela corda na mão direita, à frente do peito, pingando gosma: o golpe o desce por cima."""
    f, c = "forearm.R", SACK
    grip = Vector(R_WR) + Vector((0.04, 0.05, 0.1))
    H.frustum(f, "rope", grip, c + Vector((0, 0.36, 0)), (0.05, 0.05), (0.05, 0.05), sides=4)
    H.chain(f, "sack", [c + Vector((0, y, 0)) for y in (0.36, 0.2, 0.0)], [(0.08, 0.08), (0.24, 0.22), (0.34, 0.3)], sides=8)
    H.chain(f, "sack_dk", [c + Vector((0, y, 0)) for y in (0.0, -0.22, -0.34)], [(0.34, 0.3), (0.28, 0.26), (0.1, 0.1)], sides=8)
    H.frustum(f, "rope", c + Vector((0, 0.3, 0)), c + Vector((0, 0.36, 0)), (0.12, 0.12), (0.1, 0.1), sides=6)         # boca amarrada
    for dx, dz in ((0.12, 0.2), (-0.16, 0.14), (0.04, -0.24)):                                              # manchas de gosma
        H.frustum(f, "ooze", c + Vector((dx, -0.02, dz)), c + Vector((dx * 1.2, -0.02, dz * 1.2)), (0.08, 0.08), (0.05, 0.05), sides=5)
    H.frustum(f, "ooze", c + Vector((0, -0.34, 0)), c + Vector((0, -0.5, 0.02)), (0.07, 0.07), (0.02, 0.02), sides=5)    # pinga


def make():
    head()
    belly()
    rags()
    plague_gear()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    sack()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"], out["forearm.L"] = ((SH_X, SH_Y, 0), L_EL), (L_EL, L_WR)
    out["arm.R"], out["forearm.R"] = ((-SH_X, SH_Y, 0), R_EL), (R_EL, R_WR)
    return out


H.build("u007", "biped", PALETTE, make, joints())
