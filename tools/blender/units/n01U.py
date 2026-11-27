"""Gobbo Machinist (n01U): goblin a pé, medido em artifacts/model-sheets/refs/n01U/sheet.jpg (600 px por metro, chão
em y=0). Família biped: pernas em thigh/shin/foot, braços em arm/forearm, tronco em pelvis/spine, cabeça em head.
Era a família crawler com o corpo inteiro num osso só: nenhum membro dobrava, o andar deslizava e a morte ficava de pé
(revisão 2026-11-26). Chave inglesa grande na luva esquerda (+x), cabeça em U para cima e à frente: é com ela que ele
aponta (a faísca sai da chave) e trabalha. Chave de corda dourada nas costas. Sem canhão: a prancha não tem arma de fogo.

    blender -b --factory-startup -P tools/blender/units/n01U.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "gray": 0x8E9AA6, "gray_dk": 0x707C88, "red": 0x822228, "brown": 0x553525, "brown_dk": 0x3A2418,
    "black": 0x4A4650, "gold": 0xC9A04A, "cyan": 0x40C8DC, "steel": 0x80858A, "steel_dk": 0x4E535A,
    "lamp": 0xF6CF68, "ember": 0xFF7A1C, "key": 0xE8B83A, "cream": 0xE9E0C2,
}
LEG_X, HIP, KNEE, ANKLE = 0.17, 0.42, 0.24, 0.1
SH, EL, HAND = (0.33, 0.94, -0.06), (0.4, 0.72, -0.02), (0.4, 0.5, 0.1)      # ombro, cotovelo, punho (lado +x)


def mx(p, s):
    return (s * p[0], p[1], p[2])


def torso():
    H.frustum("pelvis", "gray", (0, 0.36, -0.04), (0, 0.56, -0.06), (0.2, 0.15), (0.23, 0.18), sides=8)
    H.chain("spine", "gray", [(0, 0.54, -0.07), (0, 0.72, -0.1), (0, 0.9, -0.1), (0, 1.0, -0.08)],
            [(0.23, 0.18), (0.3, 0.2), (0.34, 0.2), (0.22, 0.14)], sides=8)
    H.frustum("spine", "brown", (0, 0.88, 0.1), (0, 0.5, 0.1), (0.21, 0.035), (0.23, 0.035), sides=4)           # avental (peito)
    H.frustum("pelvis", "brown", (0, 0.52, 0.1), (0, 0.24, 0.1), (0.23, 0.035), (0.24, 0.035), sides=4)         # avental (saia)
    for s in (-1, 1):
        H.frustum("spine", "brown", (s * 0.17, 1.0, 0.11), (s * 0.12, 0.84, 0.115), (0.04, 0.02), (0.05, 0.02), sides=4)   # alça
        H.frustum("spine", "brown", (s * 0.15, 1.0, -0.22), (s * 0.04, 0.72, -0.3), (0.04, 0.02), (0.04, 0.02), sides=4)    # X das costas


def key():
    """Chave de corda, 1,5x, uma peça dourada: haste grossa e laço borboleta largo nas costas (lido de cima)."""
    H.frustum("spine", "key", (0, 0.82, -0.2), (0, 0.82, -0.5), (0.05, 0.05), (0.06, 0.06))
    H.frustum("spine", "key", (0, 0.82, -0.46), (0, 0.82, -0.6), (0.1, 0.1), (0.1, 0.1), sides=6)
    for s in (-1, 1):
        H.frustum("spine", "key", (s * 0.06, 0.82, -0.53), (s * 0.36, 0.86, -0.53), (0.07, 0.07), (0.15, 0.08), sides=6)


def arm(side, s):
    """Ombreira, braço grosso, punho que alarga e luva grande, o antebraço um pouco à frente do corpo."""
    sh, el, hd = mx(SH, s), mx(EL, s), mx(HAND, s)
    H.frustum("spine", "gray_dk", (s * 0.18, 0.99, -0.1), (s * 0.34, 0.94, -0.07), (0.09, 0.15), (0.13, 0.16))        # ombreira no tronco: o ombro não abre
    H.frustum("arm." + side, "gray", (sh[0], sh[1] + 0.03, sh[2]), el, (0.12, 0.13), (0.09, 0.1))
    fore = "forearm." + side
    H.frustum(fore, "gray", el, (hd[0], hd[1] + 0.1, hd[2] - 0.05), (0.09, 0.1), (0.08, 0.085))
    H.frustum(fore, "black", (hd[0], hd[1] + 0.12, hd[2] - 0.06), hd, (0.1, 0.1), (0.13, 0.14))                    # punho da luva alarga
    H.frustum(fore, "black", hd, (hd[0], hd[1] - 0.14, hd[2] + 0.07), (0.13, 0.14), (0.1, 0.11))                    # luva
    H.frustum(fore, "black", (hd[0], hd[1] - 0.14, hd[2] + 0.07), (hd[0], hd[1] - 0.24, hd[2] + 0.12), (0.1, 0.11), (0.06, 0.08))   # dedos


GRIP = (HAND[0], HAND[1] - 0.12, HAND[2] + 0.06)      # onde a luva esquerda fecha na chave
AIM = (0.0, 0.5, 0.87)                                # a chave em repouso: 30 graus acima da horizontal, à frente


def wrench():
    """Chave grande na luva esquerda: cabo grosso, pomo atrás da luva, boca creme em U na ponta."""
    def at(d, up=0.0):       # ponto a d metros do punho ao longo da chave, `up` na perpendicular (no plano do perfil)
        return (GRIP[0], GRIP[1] + AIM[1] * d + AIM[2] * up, GRIP[2] + AIM[2] * d - AIM[1] * up)
    H.frustum("forearm.L", "steel", at(-0.1), at(0.44), (0.06, 0.055), (0.07, 0.065), sides=6)
    H.frustum("forearm.L", "steel", at(-0.17), at(-0.09), (0.085, 0.085), (0.07, 0.07), sides=6)
    H.frustum("forearm.L", "cream", at(0.4), at(0.52), (0.08, 0.17), (0.08, 0.18), sides=4)
    H.frustum("forearm.L", "cream", at(0.48, 0.12), at(0.76, 0.11), (0.08, 0.06), (0.07, 0.045), sides=4)
    H.frustum("forearm.L", "cream", at(0.48, -0.12), at(0.76, -0.11), (0.08, 0.06), (0.07, 0.045), sides=4)


def head():
    H.chain("head", "gray", [(0, 1.02, -0.1), (0, 1.03, 0.03), (0, 1.0, 0.14)], [(0.16, 0.15), (0.18, 0.16), (0.12, 0.12)], sides=8)
    H.chain("head", "gray", [(0, 0.99, 0.1), (0, 0.86, 0.3), (0, 0.74, 0.5)], [(0.09, 0.1), (0.06, 0.08), (0.008, 0.01)], sides=6)
    H.chain("head", "red", [(0, 1.18, -0.12), (0, 1.2, 0.05), (0, 1.17, 0.22)], [(0.17, 0.1), (0.2, 0.12), (0.17, 0.1)], sides=8)
    H.frustum("head", "red", (0, 1.1, 0.12), (0, 1.09, 0.42), (0.19, 0.025), (0.13, 0.015), sides=4)           # pala
    H.frustum("head", "gold", (0, 1.19, 0.2), (0, 1.19, 0.34), (0.085, 0.085), (0.08, 0.08))                  # lanterna
    H.frustum("head", "lamp", (0, 1.19, 0.33), (0, 1.19, 0.36), (0.065, 0.065), (0.06, 0.06))
    for s in (-1, 1):
        H.chain("head", "gray", [(s * 0.14, 1.07, -0.02), (s * 0.26, 1.12, -0.07), (s * 0.36, 1.15, -0.1)], [(0.07, 0.05), (0.06, 0.03), (0.008, 0.008)], sides=4)
        H.frustum("head", "gold", (s * 0.1, 1.04, 0.12), (s * 0.1, 1.04, 0.16), (0.075, 0.075), (0.075, 0.075))   # aro dos óculos
        H.frustum("head", "cyan", (s * 0.1, 1.04, 0.155), (s * 0.1, 1.04, 0.175), (0.055, 0.055), (0.055, 0.055))


def leg(side, s):
    x = s * LEG_X
    H.frustum("thigh." + side, "gray", (x, HIP + 0.02, 0.0), (x, KNEE - 0.02, 0.01), (0.11, 0.11), (0.09, 0.09))
    H.frustum("shin." + side, "gray", (x, KNEE + 0.03, 0.01), (x, ANKLE + 0.06, 0.0), (0.09, 0.09), (0.075, 0.075))
    H.frustum("shin." + side, "gray_dk", (x, ANKLE + 0.1, 0.0), (x, ANKLE, 0.0), (0.075, 0.075), (0.1, 0.09))      # cano da bota
    foot = "foot." + side
    H.frustum(foot, "gray", (x, 0.08, -0.14), (x, 0.08, 0.18), (0.11, 0.08), (0.12, 0.05), sides=6)                 # bota
    H.frustum(foot, "gray_dk", (x, 0.07, -0.15), (x, 0.05, 0.19), (0.12, 0.05), (0.12, 0.03), sides=4)


def make():
    torso()
    key()
    head()
    for side, s in (("L", 1), ("R", -1)):
        arm(side, s)
        leg(side, s)
    wrench()


def joints():
    out = {"pelvis": ((0, 0.4, -0.04), (0, 0.56, -0.06)), "spine": ((0, 0.56, -0.06), (0, 0.98, -0.08)),
           "head": ((0, 0.98, -0.06), (0, 1.25, -0.02))}
    for side, s in (("L", 1), ("R", -1)):
        x = s * LEG_X
        out["thigh." + side] = ((x, HIP, 0.0), (x, KNEE, 0.01))
        out["shin." + side] = ((x, KNEE, 0.01), (x, ANKLE, 0.0))
        out["foot." + side] = ((x, ANKLE, 0.0), (x, 0.07, 0.22))
        out["arm." + side] = (mx(SH, s), mx(EL, s))
        out["forearm." + side] = (mx(EL, s), mx(HAND, s))
    return out


# a pegada dita à mão (anim_refresh.held): a chave aponta 30 graus acima da horizontal, à frente; a direita é nua
# e o goblin tem 1,25 m contra os 2,72 da família: o passo e o salto da raiz na escala dele
H.build("n01U", "biped", PALETTE, make, joints(), hand=f"L:{AIM[0]:.2f},{0.76 * AIM[2]:.2f},{0.76 * AIM[1]:.2f}", root=0.46)
