"""Murloc Champion (n00J): medido em artifacts/model-sheets/refs/n00J/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00J.py -- <out.glb>

Sapo agachado e curvado, pernas abertas de rã, cabeça enorme de boca aberta, espinhos longos na cabeça e nas costas.
Papel shoulder (idle_shoulder / walk_shoulder): marreta grande de pedra deitada no ombro direito. Corpo violeta-índigo
(fora do azul de time), crânio violeta claro, espinhos aqua vivos.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # p3b r2: o violeta-índigo ainda derretia no disco azul: violeta-magenta mais claro em cima (crânio orquídea)
    "green": 0x9C48B4, "green_dk": 0x7A3696, "olive": 0xCC88E2, "lime": 0xAE5EC6, "pale": 0x9CE6D8,
    "fin": 0x3CF0B4, "teal": 0x1FB5B0, "eye": 0xF4E06A, "tooth": 0xF2DDA0, "mouth": 0x7A1228, "tongue": 0xD84A5A,
    "pink": 0xF4E06A, "rope": 0xD9A857, "stone": 0xA9ABAF, "wood": 0x6B4428, "web": 0xC9D3D8, "band": 0x4A3A30,
}

# juntas (família biped): quadril baixo e atrás, joelhos abertos à frente
HIP, KNEE, ANKLE, TOE = (0.3, 0.95, -0.45), (0.8, 0.68, 0.1), (0.55, 0.15, -0.35), (1.0, 0.07, 0.35)
SH, EL_L, WR_L = (0.62, 1.62, -0.05), (0.8, 1.05, 0.1), (0.4, 0.45, 0.35)
# pose do papel shoulder (idle_shoulder / walk_shoulder): cotovelo direito dobrado, punho à frente do ombro, a marreta
# deita no ombro e aponta para trás e para cima (a cabeça de pedra fica alta atrás da cabeça, ao lado dos espinhos)
EL_R, HAND_R = (0.98, 1.26, 0.22), (-0.92, 1.72, 0.48)
AIM = Vector((-0.14, 0.62, -0.96)).normalized()      # r3: marreta um pouco mais aberta para fora, livre da barbatana da cabeça


def mx(s, p):
    return (s * p[0], p[1], p[2])


def head():
    H.frustum("head", "olive", (0, 1.68, 0.1), (0, 2.3, 0.28), (0.6, 0.55), (0.5, 0.46), sides=8)            # crânio
    H.frustum("head", "olive", (0, 1.85, 0.45), (0, 1.84, 1.0), (0.5, 0.36), (0.34, 0.2), sides=8)           # focinho
    H.frustum("head", "pale", (0, 1.58, 0.3), (0, 1.62, 1.0), (0.48, 0.4), (0.33, 0.16), sides=8)             # mandíbula
    H.frustum("head", "mouth", (0, 1.76, 0.5), (0, 1.76, 0.97), (0.34, 0.1), (0.26, 0.07), sides=6)           # boca aberta
    H.box("head", "tongue", (0, 1.7, 0.7), (0.2, 0.06, 0.3))
    H.frustum("head", "pink", (0, 2.28, 0.15), (0, 2.38, 0.15), (0.12, 0.1), (0.08, 0.06), sides=6)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.36, 2.02, 0.68), (0.24, 0.13, 0.1))
        for x in (0.1, 0.25):                                       # presas de cima e de baixo
            H.frustum("head", "tooth", (s * x, 1.86, 0.93), (s * x, 1.7, 0.95), (0.045, 0.035), (0.005, 0.005), sides=4)
            H.frustum("head", "tooth", (s * x, 1.62, 0.9), (s * x, 1.78, 0.92), (0.04, 0.03), (0.005, 0.005), sides=4)
        H.frustum("head", "tooth", (s * 0.34, 1.62, 0.8), (s * 0.34, 1.8, 0.82), (0.05, 0.04), (0.005, 0.005), sides=4)
        H.panel("head", "fin", [(s * 0.46, 1.95, 0.1), (s * 0.9, 2.12, 0.0), (s * 0.85, 1.72, 0.05)], thickness=0.04)   # barbatana


def spikes():
    for s in (-1, 0, 1):          # três espinhos longos no alto da cabeça
        H.frustum("head", "fin", (s * 0.3, 2.25, 0.05), (s * 0.55 * (1 if s else 0), 2.95 - 0.1 * abs(s), 0.0), (0.15, 0.13), (0.03, 0.03), sides=4)
    for i in range(5):            # fileira de espinhos nas costas, deitados para trás
        y, z = 2.0 - 0.17 * i, -0.2 - 0.12 * i
        H.frustum("spine" if i < 3 else "pelvis", "fin", (0, y, z), (0, y + 0.35, z - 0.45 - 0.05 * i), (0.11, 0.1), (0.02, 0.02), sides=4)
    for s in (-1, 1):
        H.panel("spine", "web", [(s * 0.5, 1.4, -0.45), (s * 0.95, 1.75, -0.8), (s * 0.95, 1.2, -0.85), (s * 0.55, 1.0, -0.55)], thickness=0.04)


def torso():
    H.frustum("pelvis", "green", (0, 0.85, -0.5), (0, 1.25, -0.42), (0.58, 0.44), (0.62, 0.46), sides=8)
    H.frustum("spine", "green", (0, 1.25, -0.42), (0, 1.7, -0.12), (0.62, 0.46), (0.68, 0.44), sides=8)
    H.frustum("spine", "green", (0, 1.7, -0.12), (0, 1.9, 0.0), (0.68, 0.44), (0.44, 0.3), sides=8)             # ombros em V
    H.frustum("spine", "pale", (0, 1.0, -0.12), (0, 1.72, 0.14), (0.5, 0.36), (0.54, 0.3), sides=8)            # barriga clara
    for i, (y, z) in enumerate(((1.8, -0.35), (1.6, -0.5), (1.4, -0.62), (1.15, -0.7))):       # crista dorsal
        H.panel("spine", "fin", [(0.0, y + 0.1, z), (0, y + 0.3, z - 0.25 - 0.04 * i), (0, y - 0.15, z - 0.3)], thickness=0.06)
    H.frustum("pelvis", "rope", (0, 0.92, -0.5), (0, 1.06, -0.48), (0.55, 0.47), (0.56, 0.48), sides=8)
    for s in (-1, 1):
        H.frustum("pelvis", "stone", (s * 0.3, 1.0, -0.04), (s * 0.3, 0.76, -0.02), (0.07, 0.06), (0.12, 0.1), sides=6)
        H.frustum("pelvis", "stone", (s * 0.38, 1.0, -0.92), (s * 0.38, 0.76, -0.93), (0.07, 0.06), (0.12, 0.1), sides=6)


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, ank, toe = (mx(s, p) for p in (HIP, KNEE, ANKLE, TOE))
    mid = tuple((a + b) / 2 for a, b in zip(hip, knee))
    H.frustum(t, "green", (hip[0] * 0.8, hip[1] + 0.08, hip[2]), mid, (0.36, 0.36), (0.31, 0.31), sides=6)
    H.frustum(t, "lime", mid, knee, (0.31, 0.31), (0.21, 0.21), sides=6)
    H.frustum(sh, "lime", knee, (knee[0] * 0.9, 0.42, -0.1), (0.21, 0.21), (0.19, 0.18), sides=6)             # panturrilha
    H.frustum(sh, "lime", (knee[0] * 0.9, 0.42, -0.1), ank, (0.19, 0.18), (0.11, 0.11), sides=6)
    H.frustum(sh, "band", (ank[0], 0.17, ank[2] + 0.02), (ank[0] * 1.08, 0.3, ank[2] + 0.04), (0.14, 0.14), (0.16, 0.16), sides=6)
    H.frustum(f, "lime", (ank[0], 0.17, ank[2] - 0.05), (toe[0] * 0.8, 0.09, 0.0), (0.15, 0.1), (0.14, 0.05), sides=6)
    for k in (-1, 0, 1):          # dedos palmados em leque
        tip = (toe[0] + s * 0.2 * k * 0.5 + s * 0.1, 0.05, toe[2] + 0.25 - 0.1 * abs(k))
        H.frustum(f, "lime", (toe[0] * 0.8, 0.09, 0.0), tip, (0.09, 0.05), (0.04, 0.02), sides=4)
        H.frustum(f, "pale", (toe[0] * 0.8, 0.07, 0.0), tip, (0.12, 0.02), (0.07, 0.015), sides=4)


def arm_l():
    # p3b: braço fino de murloc (era 0,26 no ombro, quase meio tronco), cotovelo marcado, mão grande palmada
    H.frustum("arm.L", "green", (0.5, 1.75, -0.05), (0.68, 1.5, -0.02), (0.15, 0.17), (0.19, 0.18), sides=6)       # ombro
    P.limb("arm.L", "green", SH, EL_L, (0.17, 0.16), (0.115, 0.11))
    P.cap("forearm.L", "green_dk", EL_L, 0.12, front=(0.6, 0, -0.8))
    P.limb("forearm.L", "lime", EL_L, WR_L, (0.12, 0.115), (0.09, 0.085), swell=1.2, at=0.3)
    P.mitten("forearm.L", "lime", WR_L, (0.34, 0.14, 0.42), 0.17, thumb=(-0.8, 0, 0.6), curl=0.06)              # mão pendurada, palma aberta
    for dx in (-0.12, 0.0, 0.12):                                               # dedos palmados
        H.frustum("forearm.L", "teal", (0.36 + dx * 0.6, 0.3, 0.4), (0.34 + dx, 0.06, 0.46), (0.05, 0.035), (0.025, 0.02), sides=4)


def arm_r():
    """Papel shoulder: a mão direita sobe à frente do ombro, o cabo deita no ombro e a marreta 1,3x fica atrás da cabeça."""
    el, hand = Vector(mx(-1, EL_R)), Vector(HAND_R)

    def at(d):
        return hand + AIM * d
    H.frustum("arm.R", "green", (-0.5, 1.75, -0.05), (-0.68, 1.5, -0.02), (0.15, 0.17), (0.19, 0.18), sides=6)
    P.limb("arm.R", "green", mx(-1, SH), tuple(el), (0.17, 0.16), (0.115, 0.11))
    P.cap("forearm.R", "green_dk", tuple(el), 0.12, front=(-0.6, 0, -0.8))
    P.limb("forearm.R", "lime", tuple(el), tuple(el.lerp(hand, 0.9)), (0.12, 0.115), (0.09, 0.085), swell=1.2, at=0.3)
    P.fist("forearm.R", "lime", tuple(hand), tuple(AIM), 0.19, knuckles=(0, 0.45, 1))                             # punho grande fechado no cabo
    H.frustum("forearm.R", "wood", at(-0.4), at(1.3), (0.09, 0.09), (0.09, 0.09), sides=6)                        # cabo
    H.frustum("forearm.R", "band", at(1.14), at(1.3), (0.37, 0.31), (0.37, 0.31), sides=4)                         # cinta de ferro
    H.chain("forearm.R", "stone", [at(1.22), at(1.34), at(1.74), at(1.86)],
            [(0.26, 0.21), (0.34, 0.28), (0.33, 0.275), (0.25, 0.2)], sides=4)                                   # marreta 1,3x, faces chanfradas


def make():
    head()
    spikes()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_l()
    arm_r()


def joints():
    out = {"pelvis": ((0, 0.95, -0.5), (0, 1.25, -0.42)), "spine": ((0, 1.25, -0.42), (0, 1.65, -0.05)),
           "head": ((0, 1.65, -0.05), (0, 1.95, 0.55)),
           "arm.L": (SH, EL_L), "forearm.L": (EL_L, WR_L),
           "arm.R": (mx(-1, SH), mx(-1, EL_R)), "forearm.R": (mx(-1, EL_R), HAND_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = (mx(s, HIP), mx(s, KNEE))
        out[f"shin.{side}"] = (mx(s, KNEE), mx(s, ANKLE))
        out[f"foot.{side}"] = (mx(s, ANKLE), mx(s, TOE))
    return out


# a marreta mudou de pegada (era em pé na mão): do punho para trás e para cima, sobre o ombro direito
_G = AIM * 1.86
H.build("n00J", "biped", PALETTE, make, joints(), hand=f"R:{-_G.x:.2f},{_G.z:.2f},{_G.y:.2f}",
        own_arm=True, flat=True, dropped="ground")
