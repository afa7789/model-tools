"""Greater Skeletal Mage (u003): measured on artifacts/model-sheets/refs/u003/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/u003.py -- <out.glb>

Hooded skeleton in a flared robe with big shoulder plates, forked staff with a green arc tilted ahead in the right hand
(forearm.R, the caster role's pose), drum pack on the back topped by two cream insulators with a green spark.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # manto marrom (separa do petróleo do u00A), capuz um tom acima, isoladores creme e arco verde no alto
    "robe": 0x6B4632, "robe_dk": 0x4A3022, "hood": 0x8A6046, "pad": 0x8E7E58, "pad_dk": 0x5E523B, "bone": 0xEEE7D0,
    "bone_dk": 0x8E8262, "staff": 0x9A8A62, "eye": 0x35E04A, "pack": 0x5A5F56, "ring": 0xEFE6C8, "cork": 0x5A4A36,
    "glow": 0x2FE06A, "glow_lt": 0xB4FFD0,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.2, 0.72, 0.18, 0.26, 0.28, 0.27
WAIST, NECK, TOP = 1.5, 2.16, 2.72
SH_X, SH_Y, EL_X, EL_Y = 0.5, 2.0, 0.48, 1.5
# pose do papel (caster): cajado bifurcado inclinado à frente na mão direita, forquilha com arco verde acima do capuz
# (rodada 3: conjurador de pé com o cajado plantado: ponteira no chão ao lado do pé direito, haste quase a prumo)
BUTT, FORK = (-0.7, 0.03, 0.24), (-0.56, 3.0, 0.6)
EL_R, WR_R = (-0.66, 1.6, 0.04), (-0.63, 1.58, 0.43)
PACK_Z = -0.44       # (revisor r1) mochila menor, colada às costas, em couro (a cinza lia como laje solta)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    # (revisor r1: sem caveira à vista) crânio maior e mais à frente na boca do capuz, órbitas escuras
    H.frustum("head", "bone", (0, 2.1, 0.2), (0, 2.46, 0.18), (0.2, 0.22), (0.25, 0.25), sides=8)           # skull
    H.frustum("head", "bone_dk", (0, 2.0, 0.24), (0, 2.14, 0.24), (0.1, 0.1), (0.17, 0.16), sides=6)       # jaw
    for s in (-1, 1):
        H.box("head", "robe_dk", (s * 0.11, 2.3, 0.41), (0.15, 0.14, 0.05))
        H.box("head", "eye", (s * 0.11, 2.3, 0.44), (0.08, 0.08, 0.04))
    H.chain("head", "hood", [(0, 2.0, -0.1), (0, 2.3, -0.12), (0, 2.55, -0.1), (0, 2.76, -0.06)],
            [(0.4, 0.36), (0.36, 0.36), (0.25, 0.26), (0.03, 0.03)])                                     # hood
    H.frustum("head", "robe_dk", (0, 2.46, 0.3), (0, 2.6, 0.16), (0.26, 0.1), (0.14, 0.08), sides=4)      # hood brow


def torso():
    H.frustum("spine", "robe", (0, 1.5, 0), (0, 2.08, 0), (0.42, 0.3), (0.5, 0.3), sides=8)
    H.frustum("spine", "robe_dk", (0, 2.04, 0), (0, 2.22, 0), (0.5, 0.3), (0.3, 0.24), sides=8)           # collar
    H.chain("pelvis", "robe", [(0, 0.34, 0), (0, 0.9, 0), (0, 1.5, 0)], [(0.5, 0.36), (0.42, 0.32), (0.36, 0.28)], sides=8)
    H.frustum("pelvis", "robe_dk", (0, 0.34, 0.2), (0, 1.1, 0.26), (0.06, 0.1), (0.05, 0.08), sides=4)    # front seam


def pack():
    """Mochila-tambor nas costas; no topo dois isoladores cerâmicos creme com a faísca verde entre eles."""
    z = PACK_Z
    H.frustum("spine", "pad_dk", (0, 1.55, z), (0, 2.1, z), (0.26, 0.14), (0.34, 0.17), sides=6)
    H.frustum("spine", "pad_dk", (0, 2.06, z), (0, 2.2, z), (0.34, 0.17), (0.3, 0.15), sides=6)
    for s in (-1, 1):
        x = s * 0.26
        H.frustum("spine", "ring", (x, 2.16, z), (x, 2.82, z), (0.15, 0.15), (0.11, 0.11), sides=6)
        for y in (2.3, 2.52):
            H.frustum("spine", "ring", (x, y, z), (x, y + 0.1, z), (0.2, 0.2), (0.17, 0.17), sides=6)
        H.frustum("spine", "cork", (x, 2.8, z), (x, 2.9, z), (0.08, 0.08), (0.06, 0.06), sides=6)
    H.frustum("spine", "glow", (-0.2, 2.72, z), (0.2, 2.72, z), (0.11, 0.11), (0.11, 0.11), sides=4)      # faísca
    H.frustum("spine", "glow_lt", (-0.08, 2.72, z), (0.08, 2.72, z), (0.15, 0.15), (0.15, 0.15), sides=4)


def leg(s, side):
    k, f = s * KNEE_X, s * FOOT_X
    H.chain(f"thigh.{side}", "bone", [(s * LEG_X, HIP, 0), (k, 0.9, 0), (k, KNEE, 0.01)], [(0.12, 0.12), (0.1, 0.1), (0.1, 0.1)], sides=6)
    H.chain(f"shin.{side}", "bone", [(k, KNEE + 0.02, 0.01), (s * 0.27, 0.45, 0), (f, ANKLE + 0.06, 0)], [(0.1, 0.1), (0.09, 0.09), (0.1, 0.1)], sides=6)
    H.frustum(f"foot.{side}", "bone_dk", (f, 0.03, -0.1), (f, 0.14, -0.04), (0.2, 0.2), (0.16, 0.16), sides=6)
    H.frustum(f"foot.{side}", "bone_dk", (f, 0.08, 0.0), (f, 0.07, 0.42), (0.2, 0.14), (0.19, 0.08), sides=6)


def sleeve(s, side, elbow):
    H.frustum(f"arm.{side}", "pad", (s * 0.3, 2.3, 0), (s * 0.62, 2.0, 0), (0.2, 0.28), (0.11, 0.2), sides=6)      # pauldron em cunha, caindo para o braço
    H.frustum(f"arm.{side}", "pad_dk", (s * 0.42, 2.14, 0), (s * 0.64, 1.86, 0), (0.16, 0.25), (0.1, 0.18), sides=6)
    H.frustum(f"arm.{side}", "robe", (s * 0.46, 2.0, 0), elbow, (0.15, 0.18), (0.19, 0.19), sides=6)


def arm_l():
    """Braço livre: pende ao lado (é o que balança no walk do papel)."""
    elbow = (EL_X, EL_Y, 0.08)
    sleeve(1, "L", elbow)
    H.frustum("forearm.L", "robe", elbow, (0.52, 1.2, 0.1), (0.19, 0.19), (0.2, 0.2), sides=6)             # bell sleeve
    P.mitten("forearm.L", "bone", (0.52, 1.24, 0.1), (0.52, 0.88, 0.13), 0.13, thumb=(0, 0, 1))


def arm_r():
    sleeve(-1, "R", EL_R)
    H.frustum("forearm.R", "robe", EL_R, lerp(EL_R, WR_R, 0.7), (0.2, 0.2), (0.18, 0.17), sides=6)
    H.frustum("forearm.R", "bone", lerp(EL_R, WR_R, 0.6), lerp(EL_R, WR_R, 0.95), (0.09, 0.09), (0.08, 0.08), sides=6)
    P.fist("forearm.R", "bone", WR_R, tuple(FORK[i] - BUTT[i] for i in range(3)), 0.16, knuckles=(-0.3, 0, 1))   # fist closed on the staff


def staff():
    H.frustum("forearm.R", "staff", BUTT, lerp(BUTT, FORK, 0.8), (0.1, 0.1), (0.11, 0.11), sides=6)
    H.frustum("forearm.R", "pad_dk", lerp(BUTT, FORK, -0.03), lerp(BUTT, FORK, 0.05), (0.12, 0.12), (0.12, 0.12), sides=6)
    base, tip = lerp(BUTT, FORK, 0.78), lerp(BUTT, FORK, 1.04)
    H.frustum("forearm.R", "staff", lerp(BUTT, FORK, 0.76), lerp(BUTT, FORK, 0.83), (0.34, 0.12), (0.4, 0.12), sides=4)   # crossbar
    for s in (-1, 1):
        H.frustum("forearm.R", "staff", (base[0] + s * 0.3, base[1], base[2]), (tip[0] + s * 0.56, tip[1], tip[2]),
                  (0.14, 0.14), (0.1, 0.1), sides=6)                                                           # prong: forquilha maior e aberta
    # arco verde entre os dentes da forquilha
    H.frustum("forearm.R", "glow", lerp(BUTT, FORK, 0.85), lerp(BUTT, FORK, 1.0), (0.22, 0.14), (0.34, 0.16), sides=6)
    H.frustum("forearm.R", "glow_lt", lerp(BUTT, FORK, 1.0), lerp(BUTT, FORK, 1.1), (0.34, 0.16), (0.08, 0.06), sides=6)     # chama alta


def make():
    head()
    torso()
    pack()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_l()
    arm_r()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0.08)), "forearm.L": ((EL_X, EL_Y, 0.08), (EL_X, 1.0, 0.08)),
           "arm.R": ((-SH_X, SH_Y, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("u003", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
