"""Night Elf Wisp Builder (builder_nightelf): elfa de capuz e poncho, cajado de lua crescente na mao esquerda,
lanterna e bolsa no quadril.

    blender -b --factory-startup -P tools/blender/units/builder_nightelf.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "cloak": 0x5A4F8C, "cloak_dk": 0x443A6C, "trim": 0xA2A4AE, "legs": 0x3A3356, "boot": 0x4F446C, "boot_dk": 0x3B3253,
    "skin": 0x4C4568, "face": 0x2A2438, "ear": 0x7A56A4, "eye": 0xD060FF, "staff": 0x8A82B4, "silver": 0xB4B7BF,
    "lantern": 0x2E2A3C, "glow": 0xE6C8FF, "bag": 0x8E9098, "clasp": 0x9A58D0, "belt": 0x2F2A42,
    "hood": 0xB060C8, "hood_lt": 0xD08CE4, "moon": 0xDDE2EC,      # cor de topo: capuz orquídea (um tom acima do poncho), lua de prata-clara
    "cloak_lt": 0x7468A8,
}
HIP, KNEE, ANKLE, WAIST, NECK, TOP = 1.25, 0.7, 0.2, 1.58, 2.2, 2.72
LEG_X, KNEE_X, SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.18, 0.2, 0.36, 2.15, 0.42, 1.6, 1.3
HAND = (0.6, 1.76, 0.47)      # punho esquerdo medido na prancha
STAFF_A, STAFF_B = (0.6, 0.0, 0.3), (0.6, 2.72, 0.56)    # cajado quase a prumo, passa pelo punho: pe e topo
STAFF_DIR = tuple(STAFF_B[i] - STAFF_A[i] for i in range(3))


def head():
    H.chain("head", "skin", [(0, 2.16, 0.02), (0, 2.3, 0.03), (0, 2.5, 0.04)], [(0.11, 0.12), (0.17, 0.17), (0.19, 0.19)], sides=6)
    H.frustum("head", "face", (0, 2.3, 0.2), (0, 2.5, 0.2), (0.2, 0.1), (0.21, 0.1), sides=6)          # sombra do capuz
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.09, 2.42, 0.31), (0.07, 0.035, 0.03))
        H.frustum("head", "ear", (s * 0.2, 2.46, 0), (s * 0.4, 2.62, 0), (0.07, 0.04), (0.01, 0.01), sides=4)
    # capuz orquidea em gota: nuca estreita, bojo, topo claro em cunha
    H.chain("head", "hood", [(0, 2.16, -0.08), (0, 2.36, -0.08), (0, 2.5, -0.08)], [(0.23, 0.23), (0.31, 0.3), (0.29, 0.29)], sides=8)
    H.frustum("head", "hood_lt", (0, 2.5, -0.08), (0, 2.76, -0.14), (0.29, 0.29), (0.08, 0.09), sides=8)
    H.frustum("head", "hood", (0, 2.3, -0.2), (0, 2.6, -0.4), (0.22, 0.18), (0.11, 0.11), sides=6)    # ponta caida
    H.frustum("head", "hood", (0, 2.62, -0.4), (0, 2.4, -0.56), (0.11, 0.11), (0.02, 0.03), sides=6)
    H.frustum("head", "trim", (0, 2.36, 0.24), (0, 2.66, 0.2), (0.26, 0.05), (0.15, 0.05), sides=4)


def torso():
    H.chain("spine", "legs", [(0, WAIST - 0.05, 0), (0, 1.86, 0), (0, 2.1, 0)], [(0.22, 0.18), (0.3, 0.22), (0.32, 0.23)], sides=8)      # cintura fina
    H.frustum("pelvis", "belt", (0, WAIST - 0.14, 0), (0, WAIST + 0.04, 0), (0.25, 0.21), (0.23, 0.19), sides=8)
    H.chain("pelvis", "legs", [(0, HIP - 0.2, 0), (0, HIP + 0.04, 0), (0, WAIST - 0.1, 0)], [(0.24, 0.19), (0.28, 0.22), (0.24, 0.2)], sides=8)
    # poncho: pilha larga e aberta, ombros inclinados, barra com debrum prateado, ponta longa atras
    H.frustum("spine", "cloak", (0, 1.75, -0.03), (0, 2.05, 0), (0.5, 0.36), (0.42, 0.31), sides=8)
    H.frustum("spine", "cloak_lt", (0, 2.05, 0), (0, 2.3, 0), (0.42, 0.31), (0.24, 0.24), sides=8)      # ombros um tom acima
    H.frustum("spine", "trim", (0, 1.7, -0.03), (0, 1.8, -0.03), (0.53, 0.38), (0.5, 0.36), sides=8)
    for i in range(8):                                                                                 # barra do poncho em pontas
        a = (i + 0.5) * math.pi / 4
        cx, cz = math.sin(a), math.cos(a)
        H.frustum("spine", "cloak", (0.45 * cx, 1.72, -0.03 + 0.32 * cz), (0.5 * cx, 1.52, -0.03 + 0.36 * cz), (0.11, 0.08), (0.02, 0.02), sides=4)
    H.frustum("spine", "cloak_dk", (0, 1.3, -0.34), (0, 1.8, -0.1), (0.12, 0.05), (0.4, 0.26), sides=6)
    for s in (-1, 1):       # cintas cruzadas no peito
        H.frustum("spine", "trim", (s * 0.42, 2.0, 0.34), (-s * 0.3, 1.74, 0.36), (0.05, 0.02), (0.05, 0.02), sides=4)
    H.frustum("pelvis", "bag", (-0.26, 1.2, 0.02), (-0.26, 1.5, 0.02), (0.06, 0.2), (0.07, 0.18), sides=4)
    H.frustum("pelvis", "silver", (-0.3, 1.4, 0.02), (-0.3, 1.52, 0.02), (0.05, 0.2), (0.05, 0.17), sides=4)   # aba da bolsa
    H.box("pelvis", "clasp", (-0.32, 1.4, 0.02), (0.05, 0.08, 0.08))
    H.frustum("pelvis", "silver", (0.27, 1.3, 0.2), (0.27, 1.5, 0.2), (0.025, 0.025), (0.025, 0.025), sides=4)   # corrente da lanterna
    H.chain("pelvis", "lantern", [(0.27, 1.02, 0.2), (0.27, 1.1, 0.2), (0.27, 1.26, 0.2), (0.27, 1.34, 0.2)],
            [(0.07, 0.07), (0.13, 0.13), (0.14, 0.14), (0.04, 0.04)], sides=6)
    H.frustum("pelvis", "glow", (0.27, 1.13, 0.2), (0.27, 1.23, 0.2), (0.142, 0.142), (0.148, 0.148), sides=6)     # vidro aceso


def leg(s, side):
    x = s * KNEE_X
    P.limb(f"thigh.{side}", "legs", (s * LEG_X, HIP + 0.04, 0), (x, KNEE - 0.02, 0.02), (0.17, 0.18), (0.12, 0.13))
    P.cap(f"shin.{side}", "boot_dk", (x, KNEE, 0.06), 0.12)
    P.limb(f"shin.{side}", "boot", (x, KNEE - 0.04, 0.01), (x, ANKLE, 0), (0.135, 0.145), (0.1, 0.11), swell=1.16, at=0.3)     # cano alto da bota
    H.frustum(f"shin.{side}", "boot_dk", (x, KNEE - 0.1, 0.0), (x, KNEE - 0.02, 0.01), (0.15, 0.16), (0.16, 0.17), sides=6)   # dobra do cano
    P.boot(f"foot.{side}", "boot", "boot_dk", x, ANKLE, w=0.13, length=0.4)


def arm_free():
    el, wr = (-EL_X, EL_Y, -0.04), (-EL_X, WR_Y - 0.1, 0.04)
    P.limb("arm.R", "cloak_dk", (-SH_X, SH_Y + 0.02, 0), el, (0.1, 0.11), (0.08, 0.085))
    P.cap("forearm.R", "cloak", el, 0.085, front=(0, 0, -1))
    P.limb("forearm.R", "skin", el, wr, (0.08, 0.085), (0.065, 0.07), swell=1.2, at=0.3)
    H.frustum("forearm.R", "silver", (wr[0], wr[1] + 0.1, wr[2] - 0.02), (wr[0], wr[1] + 0.02, wr[2]), (0.08, 0.085), (0.075, 0.08), sides=6)    # bracelete
    P.mitten("forearm.R", "ear", wr, (wr[0], wr[1] - 0.24, wr[2] + 0.05), 0.08, thumb=(0, 0, 1), curl=0.04)


def arm_staff():
    hx, hy, hz = HAND
    el, wr = (EL_X, EL_Y, 0.04), (hx - 0.03, hy - 0.06, hz - 0.1)
    P.limb("arm.L", "cloak_dk", (SH_X, SH_Y + 0.02, 0), el, (0.1, 0.11), (0.08, 0.085))
    P.cap("forearm.L", "cloak", el, 0.085, front=(0, -0.7, -0.7))
    P.limb("forearm.L", "skin", el, wr, (0.08, 0.085), (0.065, 0.07), swell=1.2, at=0.3)
    H.frustum("forearm.L", "silver", tuple(el[i] + (wr[i] - el[i]) * 0.75 for i in range(3)), tuple(el[i] + (wr[i] - el[i]) * 0.95 for i in range(3)),
              (0.075, 0.08), (0.075, 0.08), sides=6)                                                    # bracelete
    P.fist("forearm.L", "ear", HAND, STAFF_DIR, 0.1, knuckles=(0.3, 0, 1))                              # punho fechado no cajado
    # cajado grosso (0,17 m) e lua crescente 2x de prata-clara no plano do perfil (a partida ve a unidade de lado),
    # grossa em x para ler tambem de frente; pontas para cima e a frente
    bx, by, bz = STAFF_B
    H.frustum("forearm.L", "staff", STAFF_A, STAFF_B, (0.085, 0.085), (0.075, 0.075), sides=6)
    H.frustum("forearm.L", "silver", (bx, by - 0.14, bz - 0.013), STAFF_B, (0.095, 0.095), (0.1, 0.1), sides=6)     # anel sob a lua
    cy, cz, r = by + 0.3, bz - 0.02, 0.4
    pts = [(bx, cy + r * math.sin(math.radians(a)), cz + r * math.cos(math.radians(a))) for a in (105, 150, 195, 240, 285, 330, 375)]
    H.chain("forearm.L", "moon", pts, [(0.05, 0.05), (0.09, 0.1), (0.11, 0.13), (0.12, 0.15), (0.11, 0.13), (0.09, 0.1), (0.05, 0.05)], sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_free()
    arm_staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0.04)), "forearm.L": ((EL_X, EL_Y, 0.04), HAND),
           "arm.R": ((-SH_X, SH_Y, 0), (-EL_X, EL_Y, 0)), "forearm.R": ((-EL_X, EL_Y, 0), (-EL_X, WR_Y - 0.1, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.07, 0.45))
    return out


def _hammer_arm(f, first, last, _hit):
    """Three builder staff-chops synced to tool_hammer's spine lean, keeping elbow.L bent naturally down/back."""
    t = (f - first) / max(last - first, 1)
    # (arm_pitch, arm_roll, fore_pitch, fore_roll): negative arm_pitch lifts upper arm forward-up;
    # fore_pitch stays <= +60 so the ~103 deg rest elbow always keeps >= 43 deg anatomical forward flexion.
    track = [
        (0.00, (-8, 6, 8, 0)),
        (0.03, (-52, 12, 18, -4)),      # wind-up 1: staff cocked high (-34 deg)
        (0.09, (-12, 6, 56, 0)),        # strike 1: staff chops crisp forward (+44 deg)
        (0.14, (-16, 6, 46, 0)),
        (0.22, (-30, 10, 22, -2)),
        (0.32, (-56, 12, 16, -4)),      # wind-up 2
        (0.41, (-12, 6, 58, 0)),        # strike 2
        (0.46, (-16, 6, 46, 0)),
        (0.55, (-30, 10, 22, -2)),
        (0.65, (-58, 12, 14, -4)),      # wind-up 3
        (0.74, (-12, 6, 58, 0)),        # strike 3
        (0.80, (-18, 8, 36, 0)),
        (0.90, (-12, 6, 16, 0)),
        (1.00, (-8, 6, 8, 0)),
    ]
    ap, ar, fp, fr = K.ease(track, t)
    return {"arm.L": (ap, 0, ar), "forearm.L": (fp, 0, fr)}, {}


def _cast_arm(f, first, last, _hit):
    """Staff lift in cast_staff: staff raised upright high ahead with anatomical elbow bend."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.30, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    return {"arm.L": (-62 * w, 0, 14 * w), "forearm.L": (56 * w, 0, -6 * w)}, {}


def animate(arm):
    K.overlay(arm, {"attack": (_hammer_arm, ("arm.L", "forearm.L")), "spell": (_cast_arm, ("arm.L", "forearm.L"))})


H.build("builder_nightelf", "biped", PALETTE, make, joints(), dropped="ground", flat=True, faced=True, keyed=animate)
