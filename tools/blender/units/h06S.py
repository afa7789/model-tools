"""Heavy Tank (h06S): tanque pesado de quatro rodas com cara de leão na proa, refeito para a câmera de partida
(docs/MODEL-IMPROVE-METHOD.md).

    blender -b --factory-startup -P tools/blender/units/h06S.py -- <out.glb>

O que o separa dos outros tanques: chapas cor de osso (torre e convés), a juba do leão num colar dourado mais largo
que o casco, e o canhão longo, escuro e nivelado, passando da cara do leão. O dourado fica só na juba.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "bone": 0xD2C8A8, "bone_lt": 0xEDE5C8, "oxide": 0x6E4B3A, "under": 0x40372F, "tyre": 0x4A4540, "hub": 0x8A7F68,
    "mane": 0xF5B014, "mane_dk": 0xC47E10, "stone": 0xB4835A, "stone_dk": 0x7A5234, "gun": 0x3A3E48,
    "muzzle": 0x5C616C, "iron": 0x555962, "soot": 0x38322E, "eye": 0x40C8FF,
}

WHEEL_X0, WHEEL_X1 = 0.6, 0.92      # face interna / externa do pneu
WHEEL_R = 0.46
AXLES = (0.4, -0.6)                # z dos dois eixos
HULL_FRONT, HULL_REAR = 0.6, -0.9
HC = (HULL_FRONT + HULL_REAR) / 2
CANNON_Y = 1.5
TURRET_Z = -0.12
FACE_Y = 0.7


def wheel(bone, s, z):
    r = WHEEL_R
    a, b = s * WHEEL_X0, s * WHEEL_X1
    H.frustum(bone, "tyre", (a, r, z), (b, r, z), (r, r), (r, r), sides=10)
    H.frustum(bone, "hub", (b, r, z), (b + s * 0.05, r, z), (r * 0.62, r * 0.62), (r * 0.5, r * 0.5), sides=8)
    H.frustum(bone, "oxide", (b + s * 0.04, r, z), (b + s * 0.1, r, z), (r * 0.26, r * 0.26), (r * 0.2, r * 0.2), sides=6)
    H.wheel_marks(bone, "oxide", "bone_lt", (b + s * 0.06, r, z), r, s)         # raios e garras: o giro se ve


def chassis():
    H.box("hull", "under", (0, 0.42, HC), (1.0, 0.2, HULL_FRONT - HULL_REAR - 0.1))
    H.frustum("hull", "oxide", (0, 0.5, HC), (0, 1.0, HC), (0.62, 0.78), (0.56, 0.72), sides=4)       # casco
    H.frustum("hull", "bone", (0, 0.98, HC), (0, 1.14, HC - 0.02), (0.56, 0.72), (0.46, 0.6), sides=4)   # convés claro
    for s in (-1, 1):
        H.frustum("hull", "iron", (s * 0.76, 0.98, HULL_REAR + 0.1), (s * 0.76, 0.98, -0.1),
                  (0.2, 0.05), (0.2, 0.05), sides=4)                                                    # para-lamas
    for z in AXLES:
        H.frustum("hull", "under", (-0.62, WHEEL_R, z), (0.62, WHEEL_R, z), (0.06, 0.06), (0.06, 0.06), sides=6)


def engine():
    """Motor atrás (contrapeso do canhão sobre o disco) e duas chaminés curtas."""
    H.frustum("hull", "iron", (0, 0.62, HULL_REAR + 0.06), (0, 0.7, -1.08), (0.44, 0.3), (0.34, 0.2), sides=6)
    H.frustum("hull", "iron", (0, 1.1, -0.72), (0, 1.3, -0.72), (0.36, 0.2), (0.28, 0.14), sides=6)
    for s in (-1, 1):
        H.chain("hull", "soot", [(s * 0.34, 1.1, -0.8), (s * 0.4, 1.56, -0.9), (s * 0.44, 1.9, -0.96)],
                [(0.09, 0.09), (0.1, 0.1), (0.13, 0.13)], sides=6)


def mane():
    """Colar dourado em volta da cara, mais largo que o casco, com pontas: lê dos dois lados e de cima."""
    H.frustum("hull", "mane", (0, FACE_Y, 0.5), (0, FACE_Y, 0.9), (0.82, 0.62), (0.7, 0.52), sides=8)
    for deg in (0, 40, 140, 180):      # pontas da juba (a de cima fica fora: ali passa o canhão)
        ang = math.radians(deg)
        cx, sy = math.cos(ang), math.sin(ang)
        base = (cx * 0.66, FACE_Y + sy * 0.48, 0.6)
        tip = (cx * 1.02, FACE_Y + sy * 0.86, 0.5)
        H.frustum("hull", "mane_dk", base, tip, (0.15, 0.17), (0.03, 0.04), sides=4)
    for s in (-1, 1):      # mechas da juba correndo para trás por cima das rodas da frente: o dourado lê de perfil
        H.frustum("hull", "mane", (s * 0.8, 1.02, 0.74), (s * 0.8, 1.08, 0.1), (0.2, 0.09), (0.14, 0.04), sides=4)


def face():
    H.frustum("hull", "stone", (0, FACE_Y, 0.88), (0, FACE_Y - 0.02, 1.1), (0.5, 0.42), (0.4, 0.34), sides=8)
    H.frustum("hull", "stone_dk", (0, 0.98, 0.98), (0, 0.96, 1.14), (0.4, 0.08), (0.34, 0.05), sides=4)     # sobrancelha
    H.frustum("hull", "stone", (0, 0.66, 1.0), (0, 0.54, 1.28), (0.16, 0.16), (0.12, 0.09), sides=6)      # focinho
    for s in (-1, 1):
        H.box("hull", "eye", (s * 0.24, 0.84, 1.04), (0.16, 0.08, 0.06))
    H.frustum("hull", "stone_dk", (0, 0.36, 0.86), (0, 0.3, 1.16), (0.44, 0.1), (0.3, 0.07), sides=4)       # queixo


def turret():
    z = TURRET_Z
    H.frustum("head", "iron", (0, 1.1, z), (0, 1.2, z), (0.5, 0.54), (0.5, 0.54), sides=8)               # anel
    H.frustum("head", "bone", (0, 1.2, z), (0, 1.58, z), (0.48, 0.52), (0.36, 0.4), sides=8)
    H.frustum("head", "bone_lt", (0, 1.56, z), (0, 1.7, z - 0.02), (0.36, 0.4), (0.22, 0.26), sides=8)
    H.frustum("head", "mane", (0, 1.68, z - 0.04), (0, 1.78, z - 0.04), (0.16, 0.16), (0.11, 0.11), sides=6)   # escotilha
    H.frustum("head", "iron", (0, CANNON_Y, 0.16), (0, CANNON_Y, 0.52), (0.24, 0.24), (0.2, 0.2), sides=6)     # mantelete
    H.frustum("head", "gun", (0, CANNON_Y, 0.5), (0, CANNON_Y, 1.42), (0.15, 0.15), (0.13, 0.13), sides=8)    # cano longo
    H.frustum("head", "muzzle", (0, CANNON_Y, 1.38), (0, CANNON_Y, 1.62), (0.19, 0.19), (0.18, 0.18), sides=8)  # boca


def make():
    chassis()
    engine()
    mane()
    face()
    turret()
    for z, (bl, br) in zip(AXLES, (("wheel1", "wheel2"), ("wheel3", "wheel4"))):
        wheel(bl, 1, z)
        wheel(br, -1, z)


def joints():
    xm = (WHEEL_X0 + WHEEL_X1) / 2
    return {"head": ((0, 1.12, TURRET_Z), (0, 1.12, 0.4)),
            "hull": ((0, 0.65, HULL_REAR), (0, 0.7, HULL_FRONT)),
            "wheel1": ((xm, WHEEL_R, AXLES[0]), (xm + 0.1, WHEEL_R, AXLES[0])),
            "wheel2": ((-xm, WHEEL_R, AXLES[0]), (-xm - 0.1, WHEEL_R, AXLES[0])),
            "wheel3": ((xm, WHEEL_R, AXLES[1]), (xm + 0.1, WHEEL_R, AXLES[1])),
            "wheel4": ((-xm, WHEEL_R, AXLES[1]), (-xm - 0.1, WHEEL_R, AXLES[1]))}


H.build("h06S", "vehicle", PALETTE, make, joints())
