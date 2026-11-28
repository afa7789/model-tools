"""Murloc Assassin (n00K): medido em artifacts/model-sheets/refs/n00K/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00K.py -- <out.glb>

Papel stealth (idle_stealth / walk_stealth): corpo petróleo-escuro curvado, os dois punhos à frente, gaff grosso
inclinado à frente na direita (gancho claro adiante), punho esquerdo enorme enfaixado, máscara de crânio com joias
turquesa, capa e fileira de 4 barbatanas dorsais em teal vivo. Sem adagas.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # petróleo-escuro no lugar do preto (buraco na sombra); teal vivo na capa, barbatanas e punho: o matiz da unidade
    "black": 0x1F3E46, "black_lt": 0x2C535C, "bone": 0xD2B888, "bone_dk": 0x8E7650, "socket": 0x3A2A26, "tooth": 0xEDE0BC,
    "teal": 0x2FA898, "teal_dk": 0x1F7F74, "gem": 0x2BE0CC, "fin": 0x25D8C0, "pole": 0x8A6A3A, "hook": 0xB8C8C8,
}

HIP, KNEE, ANKLE, TOE = (0.28, 0.98, -0.45), (0.36, 0.55, -0.05), (0.34, 0.12, -0.25), (0.42, 0.05, 0.35)
# pose do papel stealth (idle_stealth / walk_stealth: tronco 12 graus à frente, os dois braços parados): os dois punhos
# à frente do peito; a direita leva o gaff inclinado à frente (gancho claro adiante e acima, cabo para trás: equilíbrio
# no disco), a esquerda leva o punho enfaixado grande adiante. Sem agachar.
SH_L, EL_L, WR_L = (0.6, 1.9, -0.05), (0.82, 1.42, 0.12), (0.66, 1.32, 0.62)
SH_R, EL_R, WR_R = (-0.6, 1.9, -0.05), (-0.82, 1.42, 0.1), (-0.62, 1.5, 0.55)
AIM = Vector((0.1, 0.45, 1.0)).normalized()

def head():
    H.frustum("head", "bone", (0, 1.95, 0.0), (0, 2.42, 0.18), (0.42, 0.44), (0.34, 0.36), sides=8)            # crânio
    H.frustum("head", "bone", (0, 2.0, 0.3), (0, 1.7, 1.05), (0.36, 0.3), (0.2, 0.12), sides=8)             # focinho
    H.frustum("head", "bone_dk", (0, 1.62, 0.3), (0, 1.52, 0.9), (0.26, 0.22), (0.12, 0.07), sides=6)        # mandíbula
    H.frustum("head", "socket", (0, 1.78, 0.98), (0, 1.76, 1.1), (0.09, 0.05), (0.07, 0.04), sides=4)         # nariz
    for s in (-1, 1):
        H.box("head", "socket", (s * 0.17, 2.13, 0.43), (0.16, 0.15, 0.12))                                  # órbitas
        H.frustum("head", "tooth", (s * 0.17, 1.8, 0.95), (s * 0.17, 1.2, 1.05), (0.06, 0.05), (0.008, 0.008), sides=4)   # presas
        H.frustum("head", "tooth", (s * 0.08, 1.74, 0.97), (s * 0.08, 1.5, 1.0), (0.04, 0.035), (0.005, 0.005), sides=4)
        H.frustum("head", "gem", (s * 0.34, 1.92, 0.15), (s * 0.5, 1.92, 0.15), (0.13, 0.13), (0.1, 0.1), sides=8)  # joias
        H.panel("head", "teal", [(s * 0.2, 2.0, -0.05), (s * 0.95, 2.3, -0.2), (s * 0.85, 1.7, -0.05)], thickness=0.04)    # gola


def torso():
    H.frustum("pelvis", "black", (0, 0.85, -0.45), (0, 1.3, -0.35), (0.44, 0.38), (0.38, 0.35), sides=8)
    H.frustum("spine", "black", (0, 1.3, -0.35), (0, 1.8, -0.02), (0.38, 0.34), (0.66, 0.46), sides=8)        # V
    H.frustum("spine", "black_lt", (0, 1.8, -0.02), (0, 2.04, 0.05), (0.66, 0.46), (0.4, 0.3), sides=8)     # ombros caídos
    H.frustum("spine", "teal", (0.4, 1.9, 0.38), (-0.32, 1.25, 0.3), (0.09, 0.03), (0.09, 0.03), sides=4)    # faixa no peito
    H.frustum("pelvis", "teal_dk", (0, 1.15, -0.4), (0, 1.3, -0.35), (0.37, 0.35), (0.36, 0.34), sides=8)    # cinto
    H.panel("pelvis", "teal", [(-0.22, 1.1, 0.0), (0.22, 1.1, 0.0), (0.12, 0.62, 0.02), (-0.1, 0.72, 0.03)], thickness=0.04)  # tanga
    H.panel("spine", "teal", [(-0.95, 2.05, -0.15), (0.95, 2.05, -0.15), (0.6, 1.4, -0.55), (0.0, 1.15, -0.6), (-0.5, 1.4, -0.55)], thickness=0.05)   # capa


def leg(s, side):
    hip, knee, ank, toe = ((s * p[0], p[1], p[2]) for p in (HIP, KNEE, ANKLE, TOE))
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    mid = (s * 0.33, 0.78, -0.25)
    H.frustum(t, "black", (hip[0], hip[1] + 0.1, hip[2]), mid, (0.32, 0.32), (0.26, 0.26), sides=6)
    H.frustum(t, "black_lt", mid, knee, (0.26, 0.26), (0.19, 0.19), sides=6)
    H.frustum(sh, "black", knee, (s * 0.34, 0.35, -0.15), (0.2, 0.2), (0.16, 0.16), sides=6)
    H.frustum(sh, "black", (s * 0.34, 0.35, -0.15), ank, (0.14, 0.14), (0.1, 0.1), sides=6)
    H.frustum(f, "black_lt", (ank[0], 0.14, ank[2] - 0.05), (toe[0], 0.07, 0.1), (0.14, 0.1), (0.15, 0.05), sides=6)
    for k in (-1, 0, 1):
        H.frustum(f, "black", (toe[0], 0.07, 0.1), (toe[0] + s * 0.09 * k + s * 0.04, 0.04, toe[2] + 0.2), (0.07, 0.04), (0.025, 0.02), sides=4)


def arm_l():
    # p3b: braços de murloc mais finos que o tronco (eram 0,31 no ombro: meio tronco); r2: um degrau mais grossos
    # (0,24 -> 0,18 -> 0,15: os de 0,20 -> 0,12 liam como macarrão contra o corpo pesado), cotovelo claro
    el, wr = Vector(EL_L), Vector(WR_L)
    fist = wr + (wr - el).normalized() * 0.36
    H.frustum("arm.L", "black", (0.48, 2.0, -0.05), (0.7, 1.72, -0.02), (0.18, 0.21), (0.23, 0.22), sides=6)   # ombro
    P.limb("arm.L", "black_lt", (0.66, 1.8, -0.03), EL_L, (0.24, 0.23), (0.18, 0.17))
    P.cap("forearm.L", "teal_dk", EL_L, 0.19, front=(0.6, 0, -0.8))
    P.limb("forearm.L", "black", EL_L, tuple(el.lerp(wr, 0.7)), (0.185, 0.18), (0.15, 0.145), swell=1.2, at=0.3)
    H.chain("forearm.L", "teal", [tuple(el.lerp(wr, 0.55)), tuple(wr), tuple(fist)], [(0.2, 0.2), (0.3, 0.29), (0.36, 0.35)], sides=8)   # punho enfaixado
    H.frustum("forearm.L", "teal_dk", fist, fist + (wr - el).normalized() * 0.14, (0.36, 0.35), (0.24, 0.23), sides=8)


def arm_r():
    el, hand = Vector(EL_R), Vector(WR_R)

    def at(d, up=0.0, fwd=0.0):
        return hand + AIM * d + Vector((0, up, fwd))
    H.frustum("arm.R", "black", (-0.48, 2.0, -0.05), (-0.7, 1.72, -0.02), (0.18, 0.21), (0.23, 0.22), sides=6)
    P.limb("arm.R", "black_lt", (-0.66, 1.8, -0.03), EL_R, (0.24, 0.23), (0.18, 0.17))
    P.cap("forearm.R", "teal_dk", EL_R, 0.19, front=(-0.6, 0, -0.8))
    P.limb("forearm.R", "black", EL_R, tuple(el.lerp(hand, 0.85)), (0.185, 0.18), (0.15, 0.145), swell=1.2, at=0.3)
    P.fist("forearm.R", "teal", WR_R, tuple(AIM), 0.24, knuckles=(-1, 0, 0))                                    # luva fechada no gaff
    # gaff: haste grossa inclinada à frente; r2: haste 0,12 (era 0,09) e gancho 1,4x (lia com menos de 3 pixels de jogo)
    H.frustum("forearm.R", "pole", at(-1.4), at(0.88), (0.11, 0.11), (0.12, 0.12), sides=6)
    H.frustum("forearm.R", "hook", at(-1.48), at(-1.34), (0.08, 0.08), (0.14, 0.14), sides=6)                   # ponteira
    H.frustum("forearm.R", "hook", at(0.7), at(0.9), (0.16, 0.16), (0.15, 0.15), sides=6)                    # soquete de ferro
    # o gancho cresce para cima e engrossa, não para a frente (à frente o meio da caixa saía do disco: off disc 0,21)
    pts = [at(0.88), at(0.88, 0.32, 0.2), at(0.88, 0.36, 0.5), at(0.88, 0.04, 0.62), at(0.88, -0.28, 0.46)]
    H.chain("forearm.R", "hook", pts[:3], [(0.14, 0.14), (0.15, 0.15), (0.15, 0.15)], sides=6)
    H.chain("forearm.R", "tooth", pts[2:], [(0.15, 0.15), (0.13, 0.13), (0.04, 0.04)], sides=6)                 # ponta clara


def fins():
    """Fileira dorsal: 4 barbatanas-espinho altas em teal vivo nas costas, deitadas para trás (o matiz visto de cima)."""
    for i, (y, z) in enumerate(((2.05, -0.28), (1.82, -0.46), (1.56, -0.6), (1.3, -0.68))):
        H.frustum("spine" if i < 3 else "pelvis", "fin", (0, y, z), (0, y + 0.42 - 0.03 * i, z - 0.5), (0.13, 0.24), (0.03, 0.04), sides=4)


def make():
    head()
    torso()
    fins()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_l()
    arm_r()


def joints():
    out = {"pelvis": ((0, 0.95, -0.45), (0, 1.3, -0.35)), "spine": ((0, 1.3, -0.35), (0, 1.85, 0.0)),
           "head": ((0, 1.85, 0.0), (0, 2.2, 0.45)),
           "arm.L": (SH_L, EL_L), "forearm.L": (EL_L, WR_L), "arm.R": (SH_R, EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        out[f"foot.{side}"] = ((s * ANKLE[0], ANKLE[1], ANKLE[2]), (s * TOE[0], TOE[1], TOE[2]))
    return out


# o gaff mudou de pegada (era em pé, gancho no alto: linha de data/hand_grip.tsv): agora aponta à frente e para cima
H.build("n00K", "biped", PALETTE, make, joints(), hand="R:-0.14,1.36,0.61", flat=True)
