"""Skeletal Mage (u00A): measured on artifacts/model-sheets/refs/u00A/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/u00A.py -- <out.glb>

Hooded dark petrol-teal oilskin rain cape over a skeleton, gas-mask canister on the chest, staff tilted ahead with a
thick green lantern in the right hand (forearm.R): the caster role's pose.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # capa de chuva em oleado verde-petróleo (puxado para o azul: nem o carvão do u005 nem a grama), capuz um tom acima
    "bone": 0xECE4CC, "bone_dk": 0x8E8262, "robe": 0x1F5560, "robe_dk": 0x173E48, "hood": 0x56A2AC, "boot": 0x24343A, "void": 0x2A2630,
    "eye": 0x2BE35A, "brass": 0xB08A3C, "wood": 0x9A8466, "cap": 0x3A3430, "glow": 0x2FE06A, "glow_lt": 0xB4FFD0,
    "mask": 0xCFC4A4,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.2, 0.72, 0.12, 0.24, 0.24, 0.24
WAIST, NECK, TOP = 1.5, 2.16, 2.72
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.46, 2.0, 0.56, 1.5, 1.05
# pose do papel (caster): cajado inclinado à frente na mão direita, lanterna verde acima do capuz e perto do centro
# (rodada 3: conjurador de pé com o cajado plantado: ponteira no chão ao lado do pé direito, haste quase a prumo)
BUTT, HEAD = (-0.7, 0.03, 0.24), (-0.56, 3.05, 0.6)
EL_R, WR_R = (-0.64, 1.52, 0.04), (-0.63, 1.55, 0.42)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def hem(p):
    if p[1] > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def hood():
    H.frustum("head", "hood", (0, 2.0, -0.02), (0, 2.46, -0.04), (0.46, 0.42), (0.38, 0.36), sides=8)
    H.frustum("head", "hood", (0, 2.4, -0.04), (0, 2.76, -0.12), (0.38, 0.36), (0.06, 0.06), sides=8)       # peak
    H.frustum("head", "robe_dk", (0, 2.1, 0.0), (0, 2.5, 0.02), (0.36, 0.2), (0.28, 0.2), sides=8)
    H.frustum("head", "void", (0, 2.1, 0.14), (0, 2.52, 0.12), (0.26, 0.1), (0.22, 0.1), sides=8)         # dark face opening
    # (revisor r2: nada lia como esqueleto) caveira maior e clara, à frente na boca do capuz, com órbitas escuras
    H.chain("head", "bone", [(0, 2.12, 0.24), (0, 2.26, 0.23), (0, 2.5, 0.2)], [(0.15, 0.16), (0.23, 0.23), (0.24, 0.24)], sides=8)
    for s in (-1, 1):
        H.box("head", "void", (s * 0.11, 2.36, 0.44), (0.15, 0.15, 0.05))
        H.box("head", "eye", (s * 0.11, 2.36, 0.47), (0.08, 0.08, 0.04))
    H.box("head", "void", (0, 2.23, 0.45), (0.06, 0.08, 0.04))


def body():
    H.frustum("pelvis", "robe", (0, 0.56, 0), (0, 1.1, 0), (0.78, 0.6), (0.54, 0.44), sides=8)           # flared hem
    H.frustum("pelvis", "robe_dk", (0, 0.5, 0), (0, 0.82, 0), (0.8, 0.62), (0.7, 0.54), sides=8)       # ragged edge
    H.frustum("pelvis", "robe", (0, 1.05, 0), (0, WAIST, 0), (0.54, 0.44), (0.4, 0.34), sides=8)
    H.frustum("spine", "robe", (0, 1.45, 0), (0, 2.0, 0), (0.4, 0.34), (0.5, 0.38), sides=8)
    H.frustum("spine", "robe_dk", (0, 1.95, 0), (0, 2.2, 0), (0.6, 0.4), (0.3, 0.26), sides=8)           # shoulders / collar
    H.frustum("spine", "robe", (0, 1.5, -0.2), (0, 2.1, -0.24), (0.52, 0.12), (0.46, 0.1), sides=6)      # cape back fall
    H.frustum("spine", "mask", (0, 1.78, 0.2), (0, 1.78, 0.5), (0.26, 0.26), (0.22, 0.22), sides=8)       # gas mask canister (1,3x: lê de cima)
    H.frustum("spine", "bone_dk", (0, 1.78, 0.48), (0, 1.78, 0.55), (0.14, 0.14), (0.12, 0.12), sides=8)
    H.frustum("spine", "mask", (0, 1.9, 0.16), (0, 2.08, 0.2), (0.1, 0.1), (0.08, 0.08), sides=6)         # filter tube


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "bone", (x, KNEE, 0), (x, HIP, 0), (0.12, 0.12), (0.15, 0.15), sides=6)
    H.frustum(f"thigh.{side}", "bone_dk", (x, KNEE - 0.06, 0.02), (x, KNEE + 0.1, 0.02), (0.14, 0.14), (0.12, 0.12), sides=6)
    H.frustum(f"shin.{side}", "bone", (x, ANKLE + 0.04, 0), (x, KNEE, 0), (0.1, 0.1), (0.13, 0.13), sides=6)
    H.frustum(f"shin.{side}", "bone", (x, ANKLE, 0), (x, ANKLE + 0.3, 0), (0.12, 0.12), (0.09, 0.09), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.02, -0.1), (x, 0.14, -0.02), (0.14, 0.12), (0.12, 0.1), sides=6)      # (revisor r1) pés escuros
    H.frustum(f"foot.{side}", "boot", (x, 0.08, 0.0), (x, 0.08, 0.5), (0.15, 0.1), (0.14, 0.08), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, ANKLE, 0), (x, ANKLE + 0.34, 0), (0.13, 0.13), (0.11, 0.11), sides=6)


def left_arm():
    elbow = (EL_X, EL_Y, 0.05)
    H.frustum("arm.L", "robe", (0.3, 2.15, 0), (0.56, 1.9, 0), (0.22, 0.24), (0.2, 0.2), sides=6)        # poncho shoulder
    P.limb("arm.L", "robe", (0.56, 1.95, 0), (0.6, 1.52, 0), (0.16, 0.17), (0.18, 0.17))                 # short sleeve: the bone forearm shows
    H.chain("forearm.L", "bone", [(0.59, 1.56, 0.03), (0.58, 1.3, 0.06), (0.57, WR_Y, 0.08)],
            [(0.11, 0.11), (0.1, 0.1), (0.09, 0.09)])
    P.mitten("forearm.L", "bone_dk", (0.57, 1.12, 0.08), (0.57, 0.8, 0.1), 0.13, thumb=(0, 0, 1))             # hand
    return elbow


def right_arm():
    H.frustum("arm.R", "robe", (-0.34, 2.15, 0), (-0.54, 1.92, 0), (0.22, 0.24), (0.22, 0.22), sides=6)
    P.limb("arm.R", "robe", (-0.56, 1.95, 0.02), EL_R, (0.17, 0.18), (0.16, 0.16))
    H.frustum("forearm.R", "robe", EL_R, lerp(EL_R, WR_R, 0.3), (0.16, 0.16), (0.18, 0.17), sides=6)          # short sleeve cuff
    H.frustum("forearm.R", "bone", lerp(EL_R, WR_R, 0.2), lerp(EL_R, WR_R, 0.95), (0.11, 0.11), (0.09, 0.09), sides=6)
    P.fist("forearm.R", "bone", WR_R, tuple(HEAD[i] - BUTT[i] for i in range(3)), 0.16, knuckles=(-0.3, 0, 1))   # fist closed on the staff


def staff():
    H.frustum("forearm.R", "wood", BUTT, lerp(BUTT, HEAD, 0.74), (0.16, 0.16), (0.16, 0.16), sides=6)       # haste 1,45x e mais clara: a fina escura lia 2 px
    H.frustum("forearm.R", "brass", lerp(BUTT, HEAD, -0.03), lerp(BUTT, HEAD, 0.05), (0.12, 0.12), (0.13, 0.13), sides=6)   # ferrule
    # lanterna: corpo aceso grosso entre duas tampas, topo claro
    H.frustum("forearm.R", "cap", lerp(BUTT, HEAD, 0.72), lerp(BUTT, HEAD, 0.77), (0.3, 0.3), (0.3, 0.3), sides=6)
    H.frustum("forearm.R", "glow", lerp(BUTT, HEAD, 0.77), lerp(BUTT, HEAD, 0.96), (0.27, 0.27), (0.27, 0.27), sides=6)
    H.frustum("forearm.R", "glow_lt", lerp(BUTT, HEAD, 0.96), lerp(BUTT, HEAD, 1.04), (0.27, 0.27), (0.1, 0.1), sides=6)


def make():
    hood()
    body()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    left_arm()
    right_arm()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0)), "forearm.L": ((EL_X, EL_Y, 0), (EL_X, WR_Y, 0)),
           "arm.R": ((-SH_X, SH_Y, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("u00A", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
