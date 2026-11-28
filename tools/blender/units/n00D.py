"""Skeleton Archer (n00D): measured on artifacts/model-sheets/refs/n00D/sheet.jpg. The sheet draws a bolt-action
rifle held in both hands, not a bow.

    blender -b --factory-startup -P tools/blender/units/n00D.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "bone": 0xD6CDB0, "bone_dk": 0xA89C78, "cap": 0x8A6444, "cap_lt": 0xAE8660, "boot": 0x4A3626, "cap_dk": 0x5A3E2A, "band": 0x35E04A, "strap": 0x5A3A26,
    "cart": 0xEDEBE3, "wood": 0x6A4228, "steel": 0x8A8E96, "eye": 0x35E04A, "black": 0x15151A,
}

HIP, KNEE, ANKLE, LEG_X = 1.3, 0.74, 0.16, 0.2
WAIST, NECK, TOP = 1.55, 2.12, 2.74
SH_X, SH_Y = 0.4, 2.06
# pose do papel (idle_fwd / walk_fwd): fuzil nivelado na altura do peito FORA da caixa torácica esquerda (sem atravessar
# os quadris nem encostar na costela atrás), duas mãos no fuzil
BUTT, MUZZLE = (0.46, 1.72, -0.14), (0.20, 1.70, 1.82)
ELBOW = {"L": (0.60, 1.66, -0.04), "R": (-0.46, 1.64, 0.34)}


def on_rifle(t):
    return tuple(BUTT[i] + (MUZZLE[i] - BUTT[i]) * t for i in range(3))


HAND_L, HAND_R = on_rifle(0.24), on_rifle(0.52)


def head():
    H.chain("head", "bone", [(0, 2.2, 0.05), (0, 2.34, 0.04), (0, 2.52, 0.03)], [(0.16, 0.18), (0.24, 0.25), (0.23, 0.24)], sides=8)   # crânio: queixo estreito, maçãs largas
    H.frustum("head", "bone_dk", (0, 2.1, 0.1), (0, 2.24, 0.08), (0.12, 0.12), (0.17, 0.16), sides=6)
    for s in (-1, 1):
        H.box("head", "black", (s * 0.1, 2.4, 0.27), (0.13, 0.13, 0.05))
        H.box("head", "eye", (s * 0.1, 2.4, 0.3), (0.08, 0.08, 0.03))
    H.box("head", "black", (0, 2.3, 0.28), (0.05, 0.08, 0.04))
    H.frustum("head", "band", (0, 2.48, 0), (0, 2.6, 0), (0.31, 0.31), (0.29, 0.3), sides=8)      # faixa verde: o acento no alto
    H.frustum("head", "cap", (0, 2.6, 0), (0, 2.74, 0.04), (0.29, 0.3), (0.37, 0.38), sides=8)    # copa que abre, erguida à frente
    H.frustum("head", "cap_lt", (0, 2.74, 0.04), (0, 2.8, 0.02), (0.37, 0.38), (0.24, 0.24), sides=8)     # tampo claro chanfrado
    H.frustum("head", "cap_dk", (0, 2.56, 0.24), (0, 2.47, 0.58), (0.25, 0.06), (0.17, 0.04), sides=4)    # aba caindo à frente
    H.chain("head", "bone", [(0, 2.0, 0), (0, 2.08, 0), (0, 2.16, 0)], [(0.1, 0.1), (0.085, 0.085), (0.1, 0.1)])


def ribs():
    H.frustum("spine", "bone", (0, 1.52, -0.02), (0, 2.12, -0.02), (0.08, 0.1), (0.09, 0.1), sides=6)
    for i, (y, w) in enumerate(((1.62, 0.29), (1.74, 0.33), (1.86, 0.35), (1.98, 0.33))):
        H.frustum("spine", "bone", (0, y, 0), (0, y + 0.07, 0), (w, 0.2), (w, 0.2), sides=8)
    H.frustum("spine", "bone_dk", (0, 1.6, 0.17), (0, 2.08, 0.17), (0.07, 0.04), (0.09, 0.04), sides=4)
    H.frustum("spine", "bone", (0, 2.04, 0), (0, 2.14, 0), (0.46, 0.2), (0.3, 0.16), sides=8)     # shoulder girdle


def strap():
    a, b = (0.2, 2.05, 0.24), (-0.3, 1.6, 0.26)
    H.frustum("spine", "strap", a, b, (0.07, 0.04), (0.07, 0.04), sides=4)
    for t in (0.2, 0.4, 0.6, 0.8):
        c = tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
        H.box("spine", "cart", (c[0], c[1], c[2] + 0.05), (0.07, 0.1, 0.04))


def pelvis():
    H.frustum("pelvis", "bone", (0, 1.28, 0), (0, 1.56, 0), (0.27, 0.17), (0.2, 0.15), sides=8)
    H.frustum("pelvis", "bone_dk", (0, 1.22, 0.05), (0, 1.3, 0.05), (0.14, 0.08), (0.22, 0.12), sides=6)


def leg(s, side):
    kx = s * LEG_X
    H.chain(f"thigh.{side}", "bone", [(kx, HIP + 0.06, 0), (kx, 1.0, 0), (kx, KNEE + 0.02, 0)],
            [(0.16, 0.16), (0.12, 0.12), (0.16, 0.16)])
    H.chain(f"shin.{side}", "bone", [(kx, KNEE, 0), (kx, 0.45, 0), (kx, ANKLE + 0.02, 0)],
            [(0.16, 0.16), (0.11, 0.11), (0.14, 0.14)])
    # (revisor r1: base clara) polainas e botinas de couro escuro: o valor desce de claro no topo a escuro nos pés
    H.frustum(f"shin.{side}", "boot", (kx, ANKLE - 0.02, 0), (kx, 0.46, 0), (0.16, 0.16), (0.14, 0.14), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.03, -0.1), (kx, ANKLE + 0.04, -0.02), (0.16, 0.17), (0.14, 0.14), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.1, 0.0), (kx, 0.07, 0.42), (0.15, 0.1), (0.12, 0.05), sides=6)


def arm(s, side, hand):
    elbow = ELBOW[side]
    H.chain(f"arm.{side}", "bone", [(s * SH_X, SH_Y, 0), tuple((s * SH_X, SH_Y, 0)[i] * 0.5 + elbow[i] * 0.5 for i in range(3)), elbow],
            [(0.13, 0.13), (0.1, 0.1), (0.12, 0.12)])
    mid = tuple((elbow[i] + hand[i]) / 2 for i in range(3))
    H.chain(f"forearm.{side}", "bone", [elbow, mid, hand], [(0.12, 0.12), (0.1, 0.1), (0.11, 0.11)])
    gun = tuple(MUZZLE[i] - BUTT[i] for i in range(3))
    P.fist(f"forearm.{side}", "bone_dk", hand, gun, 0.15, knuckles=(s, -0.4, 0))       # punho fechado no fuzil, dedos por baixo


def rifle():
    """Fuzil de ferrolho grosso o bastante para 19 pixels de jogo: coronha larga, cano em aço claro."""
    H.frustum("forearm.L", "wood", on_rifle(0.0), on_rifle(0.34), (0.13, 0.2), (0.12, 0.14), sides=4)
    H.frustum("forearm.L", "wood", on_rifle(0.34), on_rifle(0.7), (0.12, 0.14), (0.11, 0.12), sides=4)
    H.frustum("forearm.L", "steel", on_rifle(0.7), on_rifle(1.0), (0.1, 0.1), (0.09, 0.09), sides=6)
    c = on_rifle(0.42)
    H.box("forearm.L", "steel", (c[0], c[1] + 0.14, c[2]), (0.12, 0.1, 0.24))      # ferrolho


def make():
    head()
    ribs()
    strap()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", HAND_L)
    arm(-1, "R", HAND_R)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], {"L": HAND_L, "R": HAND_R}[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


_G = tuple(MUZZLE[i] - HAND_L[i] for i in range(3))
# flat=True + dropped=(0.15, -0.15, -0.98): deita o esqueleto plano e pousa o fuzil junto ao flanco/perna esquerda no
# chão com o braço esquerdo visivelmente ligado à coronha (antes _limp afastava o fuzil meio corpo para fora no ar)
H.build("n00D", "biped", PALETTE, make, joints(), hand=f"L:{_G[0]:.2f},{_G[2]:.2f},{_G[1]:.2f}",
        dropped=(0.15, -0.15, -0.98), flat=True)
