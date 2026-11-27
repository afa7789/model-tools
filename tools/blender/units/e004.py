"""Amazon (e004): medido em artifacts/model-sheets/refs/e004/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e004.py -- <out.glb>

Grande arco lunar (2,55 m) na mao ESQUERDA, osso forearm.L, deitado ao longo de z como no perfil e na vista de cima.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "armor": 0x666A70, "armor_lt": 0x8B8F96, "armor_dk": 0x4E5058, "skin": 0x8A74C4, "cloak": 0x8E9094, "hood": 0x3B3550,
    "brown": 0x8E4A30, "belt": 0x4F2F22, "hair": 0x2F4FA8, "bow": 0xCFE2F4, "string": 0xE6E2EE, "bronze": 0xC08A40,
    "quiver": 0x6B4230, "arrow": 0xF2F2F6, "eye": 0xFF3030, "boot": 0x555961, "mask": 0x34363C, "glove": 0x4A4A66,
    "plume": 0xF4F2EC, "plume_tip": 0xD8344A, "bow_dk": 0x4A6FB0,      # topo da lendária: pluma branca de ponta vermelha, arco lunar claro
    "sole": 0x3A3C44, "pouch": 0x7A5238, "hood_lt": 0x564E72,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.2, 0.68, 0.18, 0.2, 0.24       # pernas mais longas, tronco mais curto (altura igual)
WAIST, NECK, TOP = 1.58, 2.12, 2.7
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.48, 2.1, 0.56, 1.56, 1.2
EL_Z, WR_Z = -0.05, 0.12                                            # cotovelo atrás, punho à frente: braço dobrado


def head():
    H.frustum("head", "skin", (0, 2.2, 0.03), (0, 2.55, 0.03), (0.14, 0.15), (0.15, 0.16), sides=6)
    H.chain("head", "hood", [(0, 2.14, -0.07), (0, 2.42, -0.07), (0, 2.6, -0.08)],
            [(0.17, 0.18), (0.22, 0.22), (0.2, 0.2)], sides=8)                                                 # capuz: gota, não cilindro
    H.frustum("head", "hood_lt", (0, 2.6, -0.08), (0, 2.74, -0.12), (0.2, 0.2), (0.07, 0.09), sides=8)           # topo claro do capuz
    H.frustum("head", "hood", (0, 2.5, -0.26), (0, 2.3, -0.36), (0.14, 0.1), (0.05, 0.04), sides=4)              # bico do capuz atrás
    H.frustum("head", "mask", (0, 2.2, 0.05), (0, 2.38, 0.05), (0.15, 0.16), (0.15, 0.16), sides=6)
    # pluma grande (3x): nasce no lado do elmo, sobe e cruza o centro para trás; os dois times a veem
    H.chain("head", "plume", [(-0.16, 2.6, -0.04), (-0.14, 2.95, -0.1), (-0.06, 3.22, -0.26), (0.0, 3.34, -0.5)],
            [(0.1, 0.1), (0.15, 0.17), (0.15, 0.19), (0.12, 0.15)], sides=6)
    H.frustum("head", "plume_tip", (0.0, 3.34, -0.5), (0.03, 3.3, -0.78), (0.12, 0.15), (0.03, 0.04), sides=6)
    H.frustum("head", "bronze", (0, 2.58, 0.12), (0, 2.62, 0.12), (0.16, 0.05), (0.14, 0.05), sides=4)
    H.frustum("head", "hair", (0, 2.5, 0.17), (0, 2.58, 0.15), (0.1, 0.03), (0.08, 0.03), sides=4)           # franja
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.07, 2.46, 0.2), (0.07, 0.035, 0.03))
        H.chain("head", "skin", [(s * 0.14, 2.45, 0.0), (s * 0.3, 2.55, -0.02), (s * 0.46, 2.64, -0.04)],
                [(0.07, 0.03), (0.05, 0.02), (0.008, 0.008)], sides=4)
    H.chain("head", "hair", [(0, 2.55, -0.2), (0, 2.5, -0.4), (0, 2.2, -0.52), (0, 1.85, -0.46), (0, 1.55, -0.4)],
            [(0.07, 0.07), (0.08, 0.08), (0.075, 0.075), (0.05, 0.05), (0.015, 0.015)], sides=6)


def torso():
    H.chain("spine", "armor", [(0, WAIST - 0.04, 0.01), (0, 1.84, 0.03), (0, 2.02, 0.03), (0, 2.2, 0.02)],
            [(0.27, 0.19), (0.36, 0.24), (0.4, 0.25), (0.24, 0.19)], sides=8)                                  # cintura fina, peito largo
    H.frustum("spine", "armor_lt", (0, 1.82, 0.2), (0, 2.08, 0.19), (0.2, 0.06), (0.3, 0.07), sides=4)           # placa do peito em cunha
    H.frustum("spine", "armor_dk", (0, 2.1, 0.0), (0, 2.34, 0.0), (0.3, 0.26), (0.2, 0.2), sides=8)             # gola
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.04, 0), (0.31, 0.24), (0.29, 0.22), sides=8)
    H.chain("pelvis", "brown", [(0, HIP - 0.2, 0), (0, HIP + 0.06, 0), (0, WAIST - 0.08, 0)],
            [(0.3, 0.22), (0.35, 0.26), (0.3, 0.23)], sides=8)                                                 # quadril
    H.frustum("pelvis", "belt", (0, WAIST - 0.14, 0.14), (0.04, HIP + 0.05, 0.22), (0.26, 0.06), (0.1, 0.06), sides=4)
    P.strap("spine", "belt", (0.3, 2.14, 0.2), (-0.26, WAIST + 0.02, 0.2), 0.05, 0.035)                        # bandoleira da aljava
    P.strap("spine", "bronze", (0.06, 1.9, 0.235), (0.0, 1.84, 0.235), 0.06, 0.03)                             # fivela
    P.pouch("pelvis", "pouch", "bronze", (-0.26, WAIST - 0.14, 0.16), 0.09)
    P.pouch("pelvis", "pouch", "belt", (0.3, WAIST - 0.14, 0.02), 0.085, out=(1, 0, 0))
    for s in (-1, 1):       # ombreiras em cunha caindo para fora, duas camadas
        H.frustum("spine", "armor_lt", (s * 0.24, 2.32, 0), (s * 0.6, 2.06, 0), (0.15, 0.24), (0.2, 0.27), sides=6)
        H.frustum("spine", "armor_lt", (s * 0.44, 2.3, 0), (s * 0.5, 2.55, -0.04), (0.06, 0.06), (0.01, 0.01), sides=4)
        H.frustum("spine", "armor", (s * 0.3, 2.2, 0), (s * 0.6, 1.92, 0), (0.17, 0.26), (0.2, 0.28), sides=6)
        H.frustum("spine", "bronze", (s * 0.58, 2.0, 0), (s * 0.63, 1.9, 0), (0.2, 0.28), (0.19, 0.27), sides=6)   # debrum


def hem(p):
    return {"pelvis": 1.0} if p[1] > 1.1 else {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def cloak():
    H.frustum("spine", "cloak", (0, WAIST, -0.27), (0, 2.28, -0.24), (0.44, 0.05), (0.36, 0.05), sides=4)
    low = H.frustum("pelvis", "cloak", (0, 0.62, -0.34), (0, WAIST, -0.27), (0.62, 0.05), (0.44, 0.05), sides=4)
    H.soft(low, hem)
    for x in (-0.3, 0.02, 0.32):                                                                               # dobras da capa
        H.soft(H.frustum("pelvis", "armor_lt", (x, 0.7, -0.38), (x * 0.7, WAIST - 0.05, -0.31), (0.05, 0.03), (0.03, 0.02), sides=4), hem)
    for x, d in ((-0.5, 0.2), (-0.25, 0.32), (0.0, 0.14), (0.28, 0.3), (0.5, 0.18)):      # barra rasgada
        H.soft(H.frustum("pelvis", "cloak", (x, 0.62, -0.34), (x, 0.62 - d, -0.34), (0.13, 0.05), (0.02, 0.04), sides=4), hem)
    H.frustum("spine", "quiver", (0.18, 1.55, -0.34), (-0.3, 2.28, -0.34), (0.1, 0.09), (0.12, 0.1), sides=4)
    for i, x in enumerate((-0.28, -0.4, -0.5)):
        H.frustum("spine", "arrow", (x, 2.25, -0.34), (x - 0.05, 2.6 + 0.04 * i, -0.34), (0.02, 0.02), (0.09, 0.07), sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * KNEE_X
        P.limb(f"thigh.{side}", "brown", (s * LEG_X, HIP + 0.04, 0), (x, KNEE - 0.02, 0.02), (0.2, 0.22), (0.14, 0.15))
        P.cap(f"shin.{side}", "armor_lt", (x, KNEE, 0.07), 0.15)                                             # joelheira
        P.limb(f"shin.{side}", "armor", (x, KNEE - 0.04, 0.01), (x, ANKLE, 0), (0.15, 0.17), (0.11, 0.12), swell=1.18, at=0.3)
        H.frustum(f"shin.{side}", "bronze", (x, KNEE - 0.3, 0.13), (x, ANKLE + 0.1, 0.1), (0.07, 0.03), (0.04, 0.03), sides=4)   # friso da greva
        P.boot(f"foot.{side}", "boot", "sole", x, ANKLE, w=0.15, length=0.42, cuff="armor_lt")


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh, el, wr = (s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, EL_Z), (s * EL_X, WR_Y, WR_Z)
        P.limb(f"arm.{side}", "armor_dk", sh, el, (0.14, 0.16), (0.1, 0.11))
        P.cap(f"forearm.{side}", "armor_lt", el, 0.12, front=(0, 0, -1))                                      # cotoveleira
        P.limb(f"forearm.{side}", "armor", el, wr, (0.1, 0.11), (0.085, 0.09), swell=1.3, at=0.3)
        H.frustum(f"forearm.{side}", "armor_lt", (s * (EL_X + 0.1), EL_Y - 0.08, EL_Z + 0.03), (s * (EL_X + 0.1), WR_Y + 0.06, WR_Z),
                  (0.035, 0.11), (0.03, 0.09), sides=4)                                                       # braçadeira
    P.fist("forearm.L", "glove", (EL_X, WR_Y - 0.08, WR_Z + 0.02), (0, 0, 1), 0.1, knuckles=(1, 0, 0))            # punho fechado no arco
    P.mitten("forearm.R", "glove", (-EL_X, WR_Y, WR_Z), (-EL_X, WR_Y - 0.26, WR_Z + 0.06), 0.095, thumb=(0, 0, 1), curl=0.05)


# o arco deitado e nivelado ao lado do quadril cruzava a silhueta da bacia no perfil (lia como atravessado no corpo):
# a ponta da frente sobe PITCH graus em torno do cabo. Abaixo de 30: acima disso rig_strike (UPRIGHT) le o arco como
# levado em pe ao longo do antebraco e troca o disparo pelo de antebraco pendurado.
PITCH = 22.0


# metade da frente do arco ao longo da haste: o arco inteiro tem 2,55 m (era 1,95: do alto as duas pontas que sobravam
# da bacia liam como um par de adagas claras)
FRONT = 1.3
OUT = 0.24


def bow():
    """Grande arco lunar: crescente funda e afilada, miolo escuro junto ao cabo, pontas de bronze e corda grossa o
    bastante para fechar o D na câmera da partida (cerca de 7 px por metro: a corda de 0,024 m sumia)."""
    x, y, z = EL_X, WR_Y - 0.08, WR_Z + 0.02

    def at(dx, dy, dz):
        return H.lifted((x + dx, y + dy, z + dz), (y, z), PITCH)
    # as pontas abrem OUT para fora: a corda passa por fora da cotoveleira (no plano do braço ela atravessava o cotovelo)
    lay = ((0, 0.03, 0.2), (0.03, 0.1, 0.42), (0.1, 0.24, 0.8), (0.17, 0.4, 1.1), (OUT, 0.5, FRONT))
    front = [at(*p) for p in lay]
    back = [at(dx, dy, -dz * 0.96) for dx, dy, dz in lay]
    rad = [(0.1, 0.14), (0.11, 0.16), (0.1, 0.14), (0.07, 0.1), (0.04, 0.05)]
    for limb in (front, back):
        H.chain("forearm.L", "bow_dk", limb[:2], rad[:2], sides=6)                                             # miolo
        H.chain("forearm.L", "bow", limb[1:], rad[1:], sides=6)
        tip = tuple(2 * a - b for a, b in zip(limb[-1], limb[-2]))
        tip = tuple(e + (t - e) * 0.7 for e, t in zip(limb[-1], tip))
        H.frustum("forearm.L", "bronze", limb[-1], tip, (0.055, 0.07), (0.015, 0.02), sides=6)                  # ponteira
    H.frustum("forearm.L", "bronze", front[0], back[0], (0.08, 0.1), (0.08, 0.1), sides=6)                     # empunhadura
    H.frustum("forearm.L", "string", front[-1], back[-1], (0.035, 0.035), (0.035, 0.035), sides=4)


# a flecha na mao da corda (osso proprio): pende com o antebraco direito, deita no alvo quando ele puxa a corda, sai
# no disparo (hand_unit._thrown: o jogo larga o projetil nesse quadro) e so ha outra na mao quando o braco volta a pender (H.NEXT_ARROW)
ARROW = H.arrow_bone("forearm.R", (-EL_X, WR_Y, WR_Z), (0, WR_Y - EL_Y, WR_Z - EL_Z))


def make():
    H.arrow(ARROW, "bow", "bronze", "arrow")          # haste clara como o arco: flecha encantada, lê contra a armadura cinza
    head()
    torso()
    cloak()
    legs()
    arms()
    bow()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, EL_Z))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, EL_Z), (s * EL_X, WR_Y, WR_Z))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# a haste aponta para a ponta da FRENTE (fora, frente, cima): a medida da malha pode tomar a ponta de tras
H.build("e004", "biped", PALETTE, make, joints(), extras=[ARROW], thrown="arrow", again=H.NEXT_ARROW,
        hand=f"L:0,{FRONT * math.cos(math.radians(PITCH)):.2f},{FRONT * math.sin(math.radians(PITCH)):.2f}")
