"""Suffocated Zombie (n01K): zumbi curvado com saco na cabeça, poncho azul, bolsa de ar presa ao peito com mangueira
em laço, forcado na mão esquerda. Medido em artifacts/model-sheets/refs/n01K/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01K.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # corpo ardósia-esverdeado (oleado) no lugar do azul vivo; saco creme 1,2x; dentes do forcado claros
    "sack": 0xE2D8B2, "sack_dk": 0xBFB48E, "poncho": 0x3F5F5A, "poncho_lt": 0x547872, "band": 0x2C423F, "skin": 0xB9C6BA,
    "pants": 0x34504C, "glove": 0x4B6A64, "boot": 0x2E3836, "jug": 0x5CE0C8, "hose": 0x8A8F92, "wood": 0x7A4E30,
    "wood_dk": 0x5C3A24, "tine": 0xDAD8C4,
}
HIP, KNEE, ANKLE, WAIST, NECK, TOP = 1.0, 0.55, 0.2, 1.31, 1.95, 2.6
HIP_X, KNEE_X, FOOT_X = 0.24, 0.3, 0.36
SH_X, SH_Y, SH_Z = 0.44, 1.85, 0.4
# pose do papel (idle_fwd / walk_fwd): forcado 1,3x nivelado à frente nas duas mãos, dentes claros passando da cabeça
BUTT, TIP = Vector((0.34, 1.3, -0.85)), Vector((-0.04, 1.12, 1.72))
L_EL, R_EL = (0.68, 1.36, 0.0), (-0.6, 1.38, 0.62)
L_WR, R_WR = tuple(BUTT.lerp(TIP, 0.3) + Vector((0.04, 0.03, 0))), tuple(BUTT.lerp(TIP, 0.62) + Vector((-0.06, 0.03, 0)))
BLADE = TIP - Vector(L_WR)
SPZ, HZ = 0.25, 0.7     # coluna e cabeça avançam: corcunda


def fz(y):
    """Avanço em z na altura y: 0 no quadril, cresce até o capuz (corcunda)."""
    t = max(0.0, (y - 1.0) / 1.6)
    return 0.5 * t * t + 0.12 * t


def head():
    z = HZ
    H.frustum("head", "band", (0, 2.0, z - 0.1), (0, 2.1, z - 0.06), (0.3, 0.28), (0.27, 0.26), sides=8)
    H.frustum("head", "sack_dk", (0, 2.06, z - 0.06), (0, 2.32, z), (0.3, 0.3), (0.5, 0.48), sides=8)
    H.frustum("head", "sack", (0, 2.32, z), (0, 2.58, z + 0.04), (0.5, 0.48), (0.47, 0.45), sides=8)
    H.frustum("head", "sack", (0, 2.58, z + 0.04), (0, TOP + 0.12, z + 0.02), (0.47, 0.45), (0.22, 0.22), sides=8)
    H.frustum("head", "jug", (0, 2.3, z - 0.4), (0, 2.62, z - 0.56), (0.17, 0.17), (0.13, 0.13), sides=6)       # válvula do respirador na nuca do saco: o acento visto de cima


def torso():
    H.frustum("pelvis", "pants", (0, 0.92, -0.04), (0, WAIST + 0.02, 0.0), (0.4, 0.27), (0.35, 0.25), sides=8)
    H.frustum("spine", "skin", (0, WAIST - 0.03, fz(1.3)), (0, 1.62, fz(1.62)), (0.33, 0.24), (0.44, 0.28), sides=8)
    H.frustum("spine", "skin", (0, 1.62, fz(1.62)), (0, 1.82, fz(1.82)), (0.44, 0.28), (0.46, 0.3), sides=8)
    H.frustum("spine", "poncho", (0, 1.7, fz(1.7)), (0, 1.88, fz(1.88)), (0.52, 0.4), (0.5, 0.38), sides=8)
    H.frustum("spine", "poncho_lt", (0, 1.88, fz(1.88)), (0, 2.02, fz(2.02) + 0.04), (0.5, 0.38), (0.3, 0.26), sides=8)
    H.frustum("spine", "poncho", (0, 1.8, fz(1.8) - 0.36), (0, 1.36, fz(1.36) - 0.3), (0.42, 0.05), (0.07, 0.03), sides=4)        # bico do poncho nas costas
    H.frustum("pelvis", "band", (0, WAIST - 0.07, 0.0), (0, WAIST + 0.05, 0.02), (0.37, 0.27), (0.35, 0.265), sides=8)             # corda na cintura


def bag():
    z = fz(1.5) + 0.3
    H.frustum("spine", "jug", (0, 1.28, z), (0, 1.54, z + 0.04), (0.17, 0.14), (0.21, 0.16), sides=6)
    H.frustum("spine", "jug", (0, 1.54, z + 0.04), (0, 1.7, z + 0.04), (0.21, 0.16), (0.09, 0.08), sides=6)
    H.frustum("spine", "hose", (0, 1.7, z + 0.04), (0, 1.77, z + 0.04), (0.05, 0.05), (0.05, 0.05), sides=6)
    H.chain("spine", "hose", [(0, 1.76, z + 0.04), (0, 1.92, z - 0.04)], [(0.035, 0.035)] * 2, sides=6)
    for s in (-1, 1):       # alças da bolsa
        H.frustum("spine", "band", (s * 0.22, 1.82, fz(1.82) + 0.1), (s * 0.12, 1.52, z + 0.02), (0.035, 0.02), (0.035, 0.02), sides=4)
    H.chain("spine", "hose", [(-0.15, 1.45, z + 0.06), (-0.55, 1.35, z - 0.04), (-0.64, 1.7, z - 0.3), (-0.56, 2.1, z - 0.5), (-0.3, 2.3, z - 0.64), (0.0, 2.2, z - 0.7)],
            [(0.05, 0.05)] * 6, sides=6)


def tatters(kx, side):
    """Barra rasgada da bermuda: cunhas de tamanhos diferentes."""
    for i, (dx, dz, ln) in enumerate(((-0.14, 0.0, 0.2), (-0.07, 0.14, 0.1), (0.0, -0.14, 0.24), (0.08, 0.13, 0.14), (0.14, -0.02, 0.18))):
        y0 = KNEE - 0.18
        H.frustum(f"shin.{side}", "pants", (kx + dx, y0 + 0.02, 0.1 + dz), (kx + dx, y0 - ln, 0.1 + dz), (0.06, 0.04), (0.012, 0.008), sides=4)


def leg(s, side):
    kx, fx = s * KNEE_X, s * FOOT_X
    H.frustum(f"thigh.{side}", "pants", (kx, KNEE + 0.05, 0.1), (s * (HIP_X + 0.01), HIP + 0.08, 0), (0.21, 0.22), (0.29, 0.28), sides=6)
    H.frustum(f"shin.{side}", "pants", (kx, KNEE - 0.18, 0.08), (kx, KNEE + 0.1, 0.1), (0.17, 0.17), (0.22, 0.22), sides=6)
    tatters(kx, side)
    H.frustum(f"shin.{side}", "skin", (fx, ANKLE, 0), (kx, KNEE - 0.08, 0.1), (0.1, 0.1), (0.13, 0.13), sides=6)
    H.frustum(f"foot.{side}", "boot", (fx, 0.02, -0.04), (fx, 0.36, -0.02), (0.15, 0.2), (0.18, 0.2), sides=6)
    H.frustum(f"foot.{side}", "boot", (fx, 0.1, 0.1), (fx, 0.08, 0.5), (0.17, 0.12), (0.15, 0.07), sides=4)


def arm(s, side, el, wr):
    el, wr = Vector(el), Vector(wr)
    H.frustum(f"arm.{side}", "poncho_lt", (s * (SH_X - 0.14), SH_Y + 0.14, SH_Z - 0.04), (s * (SH_X + 0.03), SH_Y - 0.1, SH_Z), (0.16, 0.21), (0.2, 0.2), sides=6)   # ombro fecha no poncho
    H.frustum(f"arm.{side}", "poncho_lt", (s * SH_X, SH_Y + 0.05, SH_Z), el, (0.18, 0.18), (0.13, 0.13), sides=6)
    H.frustum(f"forearm.{side}", "poncho", el + Vector((0, 0.08, -0.03)), el + Vector((0, -0.08, 0.03)), (0.14, 0.15), (0.155, 0.16), sides=6)      # cotovelo
    H.frustum(f"forearm.{side}", "skin", el, el.lerp(wr, 0.7), (0.145, 0.145), (0.115, 0.115), sides=6)
    H.frustum(f"forearm.{side}", "glove", el.lerp(wr, 0.6), el.lerp(wr, 1.0), (0.14, 0.14), (0.17, 0.16), sides=6)       # punho da luva
    H.frustum(f"forearm.{side}", "glove", wr + Vector((0, 0.1, 0)), wr + Vector((0, -0.17, 0)), (0.17, 0.2), (0.13, 0.15), sides=6)     # mão fechada em volta do cabo
    H.frustum(f"forearm.{side}", "glove", wr + Vector((-s * 0.13, 0.06, 0.1)), wr + Vector((-s * 0.1, -0.12, 0.2)), (0.06, 0.07), (0.045, 0.05), sides=5)   # polegar


def fork():
    """Forcado grosso nivelado à frente; travessa e três dentes claros na ponta."""
    at = lambda t: BUTT.lerp(TIP, t)        # noqa: E731
    H.frustum("forearm.L", "wood", at(0.0), at(0.8), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "wood_dk", at(0.7), at(0.79), (0.125, 0.125), (0.14, 0.14), sides=6)     # encaixe
    H.frustum("forearm.L", "tine", at(0.78), at(0.835), (0.56, 0.1), (0.56, 0.1), sides=4)       # travessa
    for dx in (-0.47, 0.0, 0.47):       # três dentes grossos com vão maior que o dente: não fundem de perfil
        H.frustum("forearm.L", "tine", at(0.81) + Vector((dx, 0, 0)), at(1.0) + Vector((dx, 0, 0)), (0.1, 0.1), (0.045, 0.045), sides=4)


def make():
    head()
    torso()
    bag()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    fork()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, SPZ), (0, NECK, SPZ)), "head": ((0, NECK, HZ), (0, TOP, HZ)),
           "arm.R": ((-SH_X, SH_Y, SH_Z), R_EL), "forearm.R": (R_EL, R_WR), "arm.L": ((SH_X, SH_Y, SH_Z), L_EL), "forearm.L": (L_EL, L_WR)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, 0.1))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0.1), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


H.build("n01K", "biped", PALETTE, make, joints(), hand="L:%.2f,%.2f,%.2f" % (BLADE.x, BLADE.z, BLADE.y))
