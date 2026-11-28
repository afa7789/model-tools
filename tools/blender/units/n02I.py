"""Angry Hrimthrusa (n02I): medido em artifacts/model-sheets/refs/n02I/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02I.py -- <out.glb>

Morsa barriguda lendária: coroa de gelo e chifres, máscara de gás com filtros, presas curvas com aros dourados,
manto de pele, ombreiras douradas em camadas com cristais de gelo, lança de cristal fina e afiada na mão esquerda,
aljava reforçada nas costas com três lanças de cristal finas em leque acima da cabeça.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # casaco vinho-ameixa lendário, cabeça salmão, ombreiras douradas, pele clara, cristais ciano
    "coat": 0x6A3454, "coat_dk": 0x4C2640, "skin": 0xC86C58, "skin_dk": 0x984B3F, "gold": 0xD8A82E, "gold_dk": 0xA07A20,
    "mask": 0x3A3C46, "iron": 0x565C6B, "goggle": 0xF0A020, "tusk": 0xE8DEC8, "boot": 0x6A3A2C, "fur": 0xA89878,
    "fur_lt": 0xCFC4AA, "beard": 0x8A745E, "wood": 0x4A3322, "crystal": 0x2FC4E8, "crystal_lt": 0x9AE6F8,
    "ice": 0x5AD8F4,
}

HIP, KNEE, ANKLE, LEG_X = 0.85, 0.45, 0.17, 0.37
WAIST, NECK, TOP = 1.1, 2.0, 2.45
SH_X, SH_Y = 0.78, 2.0
# pose do papel (idle_caster / walk_caster): lança de cristal fina na mão esquerda por fora do flanco do casaco
BUTT, TIP = Vector((1.08, 1.46, -0.95)), Vector((0.98, 1.84, 1.92))
GRIP_L = 0.36
ELBOW = {"L": (1.02, 1.56, -0.25), "R": (-0.94, 1.52, 0.08)}
WRIST = {"L": tuple(BUTT.lerp(TIP, GRIP_L)), "R": (-0.86, 1.08, 0.32)}


def _ring_tufts(bone, tone, cy, cz, rx, rz, n, h, r_base, r_tip, y_tilt=0.0):
    """Anel de tufos de pele ou pregas esculpidas ao redor do tronco."""
    for i in range(n):
        a = 2 * math.pi * i / n
        ca, sa = math.cos(a), math.sin(a)
        p0 = (rx * ca, cy + y_tilt * sa, cz + rz * sa)
        p1 = (rx * 1.16 * ca, cy + h + y_tilt * sa, cz + rz * 1.16 * sa)
        H.frustum(bone, tone, p0, p1, (r_base, r_base * 0.8), (r_tip, r_tip * 0.7), sides=6)


def head_crown():
    """Crânio esculpido com coroa de ferro/ouro, pequenos chifres curvos e cristais de gelo frontais."""
    H.chain("head", "skin", [(0, 1.96, 0.36), (0, 2.12, 0.38), (0, 2.30, 0.38), (0, 2.45, 0.34)],
            [(0.28, 0.26), (0.32, 0.30), (0.29, 0.28), (0.18, 0.18)], sides=14)
    H.frustum("head", "skin_dk", (0, 2.04, 0.44), (0, 2.20, 0.48), (0.31, 0.24), (0.30, 0.24), sides=12)   # bochechas
    # coroa nórdica de ferro e ouro na testa
    H.frustum("head", "iron", (0, 2.34, 0.37), (0, 2.44, 0.36), (0.30, 0.28), (0.28, 0.26), sides=14)
    H.frustum("head", "gold", (0, 2.36, 0.38), (0, 2.41, 0.37), (0.315, 0.295), (0.31, 0.29), sides=14)
    H.frustum("head", "crystal_lt", (0, 2.40, 0.62), (0, 2.66, 0.66), (0.06, 0.04), (0.012, 0.012), sides=6)  # cristal central
    for s in (-1, 1):
        # chifres curtos curvos de gelo/marfim nas têmporas
        pts = [(s * 0.26, 2.40, 0.38), (s * 0.40, 2.50, 0.42), (s * 0.47, 2.66, 0.48)]
        H.chain("head", "tusk", pts, [(0.055, 0.055), (0.04, 0.04), (0.012, 0.012)], sides=8)
        H.frustum("head", "gold", (s * 0.24, 2.38, 0.37), (s * 0.31, 2.43, 0.39), (0.068, 0.068), (0.062, 0.062), sides=8)
        H.frustum("head", "ice", (s * 0.12, 2.41, 0.56), (s * 0.20, 2.58, 0.60), (0.036, 0.028), (0.01, 0.01), sides=6)


def mask_tusks():
    """Máscara de gás com canisters laterais, óculos com aro metálico, barbas de morsa e presas curvas."""
    H.chain("head", "mask", [(0, 2.00, 0.54), (0, 2.10, 0.62), (0, 2.22, 0.60)],
            [(0.12, 0.08), (0.17, 0.12), (0.15, 0.09)], sides=10)
    H.frustum("head", "iron", (0, 2.06, 0.66), (0, 2.16, 0.71), (0.09, 0.06), (0.08, 0.05), sides=8)       # bocal frontal
    H.frustum("head", "mask", (0, 2.23, 0.46), (0, 2.35, 0.47), (0.30, 0.23), (0.29, 0.22), sides=12)      # faixa dos óculos
    for s in (-1, 1):
        # aro + lente dos óculos
        H.frustum("head", "iron", (s * 0.115, 2.29, 0.57), (s * 0.12, 2.29, 0.65), (0.082, 0.072), (0.078, 0.068), sides=12)
        H.frustum("head", "goggle", (s * 0.118, 2.29, 0.63), (s * 0.12, 2.29, 0.675), (0.062, 0.052), (0.052, 0.044), sides=12)
        # filtros laterais da máscara
        H.frustum("head", "iron", (s * 0.13, 2.08, 0.60), (s * 0.26, 2.04, 0.66), (0.055, 0.055), (0.068, 0.068), sides=8)
        H.frustum("head", "gold_dk", (s * 0.25, 2.04, 0.655), (s * 0.28, 2.03, 0.67), (0.072, 0.072), (0.062, 0.062), sides=8)
        # presas curvas de morsa com aro dourado
        tusk = [(s * 0.11, 2.02, 0.60), (s * 0.14, 1.82, 0.70), (s * 0.16, 1.60, 0.75), (s * 0.15, 1.38, 0.73)]
        H.chain("head", "tusk", tusk, [(0.062, 0.062), (0.052, 0.052), (0.038, 0.038), (0.012, 0.012)], sides=10)
        H.frustum("head", "gold", (s * 0.125, 1.88, 0.67), (s * 0.14, 1.78, 0.71), (0.062, 0.062), (0.058, 0.058), sides=8)
        # bigode/barba gelada de morsa
        H.chain("head", "beard", [(s * 0.22, 2.04, 0.54), (s * 0.28, 1.86, 0.58), (s * 0.25, 1.66, 0.54)],
                [(0.085, 0.07), (0.075, 0.06), (0.025, 0.02)], sides=8)
        H.frustum("head", "fur_lt", (s * 0.25, 1.92, 0.59), (s * 0.24, 1.72, 0.58), (0.048, 0.036), (0.018, 0.015), sides=6)


def torso():
    """Tronco barrigudo lendário com casaco esculpido, cinto dourado cravado, tassets, manto de pele e bandoleira."""
    H.chain("pelvis", "coat", [(0, 0.68, 0.08), (0, 0.90, 0.12), (0, 1.15, 0.14)],
            [(0.49, 0.50), (0.59, 0.61), (0.65, 0.67)], sides=16)
    H.chain("spine", "coat", [(0, 1.10, 0.14), (0, 1.42, 0.13), (0, 1.72, 0.07), (0, 1.98, 0.02)],
            [(0.65, 0.67), (0.71, 0.64), (0.73, 0.56), (0.75, 0.47)], sides=16)
    H.frustum("spine", "coat_dk", (0, 1.96, 0.02), (0, 2.22, 0.04), (0.75, 0.47), (0.37, 0.31), sides=16)
    # borda inferior peluda e pregas do casaco
    H.frustum("pelvis", "fur", (0, 0.64, 0.08), (0, 0.74, 0.09), (0.51, 0.52), (0.53, 0.54), sides=16)
    _ring_tufts("pelvis", "coat_dk", 0.72, 0.10, 0.50, 0.52, 8, 0.32, 0.075, 0.035)
    # cinto largo de guerra com tachas, fivela e gema de gelo
    H.frustum("pelvis", "gold_dk", (0, 1.03, 0.14), (0, 1.19, 0.14), (0.67, 0.69), (0.67, 0.68), sides=16)
    H.frustum("pelvis", "gold", (0, 1.06, 0.14), (0, 1.16, 0.14), (0.685, 0.70), (0.685, 0.695), sides=16)
    H.frustum("pelvis", "gold", (0, 1.01, 0.80), (0, 1.21, 0.80), (0.14, 0.055), (0.14, 0.055), sides=6)
    H.frustum("pelvis", "crystal", (0, 1.05, 0.84), (0, 1.17, 0.84), (0.075, 0.035), (0.075, 0.035), sides=6)
    _ring_tufts("pelvis", "iron", 1.08, 0.14, 0.62, 0.64, 8, 0.06, 0.035, 0.025)
    P.pouch("pelvis", "wood", "fur_lt", (-0.42, 0.98, 0.66), 0.14)
    P.pouch("pelvis", "wood", "gold", (0.42, 0.98, 0.64), 0.11)
    # lapelas e bandoleira dupla com tachas
    for s in (-1, 1):
        H.frustum("spine", "coat_dk", (s * 0.24, 1.24, 0.70), (s * 0.36, 2.02, 0.44), (0.08, 0.045), (0.10, 0.045), sides=6)
    P.strap("spine", "wood", (0.50, 2.12, 0.46), (-0.50, 1.20, 0.78), 0.075, 0.042)
    P.strap("spine", "gold_dk", (0.50, 2.12, 0.48), (-0.50, 1.20, 0.80), 0.032, 0.018)
    # manto/gola de pele esculpida ao redor do pescoço e peito alto
    H.frustum("spine", "fur", (0, 1.94, 0.05), (0, 2.18, 0.08), (0.64, 0.48), (0.48, 0.40), sides=14)
    _ring_tufts("spine", "fur_lt", 1.96, 0.06, 0.56, 0.42, 10, 0.20, 0.11, 0.045, y_tilt=-0.04)


def quiver():
    """Aljava reforçada nas costas com aros dourados, boca peluda e três lanças de cristal finas em leque."""
    H.chain("spine", "wood", [(0, 1.12, -0.58), (0, 1.66, -0.66), (0, 2.20, -0.73)],
            [(0.29, 0.19), (0.37, 0.22), (0.43, 0.25)], sides=12)
    for y, z, rx, rz in ((1.36, -0.61, 0.34, 0.21), (1.76, -0.67, 0.40, 0.24), (2.18, -0.73, 0.46, 0.28)):
        H.frustum("spine", "gold", (0, y - 0.05, z), (0, y + 0.05, z), (rx, rz), (rx + 0.01, rz + 0.01), sides=12)
    H.frustum("spine", "fur_lt", (0, 2.22, -0.73), (0, 2.33, -0.74), (0.46, 0.28), (0.43, 0.26), sides=12)
    mouth = Vector((0, 2.28, -0.74))
    for x, y in ((-0.70, 2.88), (0.0, 3.06), (0.70, 2.88)):
        base = mouth + Vector((x * 0.28, 0.0, 0.0))
        tip = Vector((x, y, -0.96))
        collar = base.lerp(tip, 0.46)
        barb = base.lerp(tip, 0.68)
        H.frustum("spine", "gold_dk", base, collar, (0.042, 0.042), (0.040, 0.040), sides=8)
        H.frustum("spine", "gold", base.lerp(tip, 0.42), base.lerp(tip, 0.50), (0.058, 0.054), (0.054, 0.050), sides=8)
        H.frustum("spine", "crystal", collar, barb, (0.050, 0.036), (0.125, 0.052), sides=6)
        H.frustum("spine", "crystal", barb, tip, (0.125, 0.052), (0.014, 0.012), sides=6)
        H.frustum("spine", "crystal_lt", collar, tip, (0.055, 0.062), (0.010, 0.010), sides=4)


def pauldrons():
    """Ombreiras douradas em camadas com bordas rebitadas e cristais de gelo nos ombros."""
    for s in (1, -1):
        # camada superior principal + aro dourado brilhante
        H.chain("spine", "gold", [(s * 0.46, 2.24, 0.02), (s * 0.78, 2.16, 0.01), (s * 1.06, 1.92, 0.0)],
                [(0.22, 0.40), (0.24, 0.45), (0.14, 0.36)], sides=12)
        H.frustum("spine", "gold_dk", (s * 0.56, 2.02, 0.0), (s * 1.08, 1.80, 0.0), (0.18, 0.42), (0.12, 0.35), sides=12)
        H.frustum("spine", "fur", (s * 0.52, 1.92, 0.0), (s * 0.98, 1.76, 0.0), (0.16, 0.38), (0.12, 0.32), sides=10)
        # crista metálica e 2 estilhaços de gelo por ombro
        H.frustum("spine", "iron", (s * 0.52, 2.26, 0.02), (s * 0.98, 2.04, 0.01), (0.06, 0.14), (0.05, 0.12), sides=6)
        H.frustum("spine", "crystal", (s * 0.76, 2.20, 0.04), (s * 1.04, 2.54, 0.02), (0.075, 0.055), (0.014, 0.012), sides=6)
        H.frustum("spine", "crystal_lt", (s * 0.92, 2.06, -0.06), (s * 1.22, 2.30, -0.10), (0.055, 0.042), (0.012, 0.010), sides=6)


def arms():
    """Braços musculosos com juntas arredondadas, braçadeiras blindadas, punhos de pele e mãos esculpidas."""
    aim = TIP - BUTT
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        P.shoulder(f"arm.{side}", "coat", (s * SH_X, SH_Y - 0.04, 0), 0.30, sides=12)
        P.limb(f"arm.{side}", "coat", (s * SH_X, SH_Y - 0.05, 0), elbow, (0.29, 0.28), (0.23, 0.22), sides=12)
        P.cap(f"forearm.{side}", "gold_dk", elbow, 0.22, front=(s * 0.6, 0, -0.8), sides=10)
        P.limb(f"forearm.{side}", "coat", elbow, elbow.lerp(wrist, 0.66), (0.23, 0.22), (0.21, 0.20), sides=12, swell=1.18, at=0.32)
        H.frustum(f"forearm.{side}", "iron", elbow.lerp(wrist, 0.34), elbow.lerp(wrist, 0.64), (0.24, 0.23), (0.23, 0.22), sides=12)
        H.frustum(f"forearm.{side}", "gold", elbow.lerp(wrist, 0.44), elbow.lerp(wrist, 0.54), (0.255, 0.245), (0.255, 0.245), sides=12)
        H.frustum(f"forearm.{side}", "fur", elbow.lerp(wrist, 0.62), elbow.lerp(wrist, 0.84), (0.24, 0.23), (0.27, 0.26), sides=12)
        H.frustum(f"forearm.{side}", "fur_lt", elbow.lerp(wrist, 0.72), elbow.lerp(wrist, 0.87), (0.26, 0.25), (0.25, 0.24), sides=12)
        if side == "L":
            P.fist("forearm.L", "skin", BUTT.lerp(TIP, GRIP_L), aim, 0.20, knuckles=(1, 0, 0))
        else:
            P.mitten("forearm.R", "skin", tuple(wrist), (wrist.x, wrist.y - 0.18, wrist.z + 0.14), 0.19, thumb=(1, 0, 0.3), curl=0.06)


def spear():
    """Lança de cristal fina e afiada no osso `spear` (compatível com projectiles.py `own`)."""
    neck, barb = BUTT.lerp(TIP, 0.72), BUTT.lerp(TIP, 0.82)
    grip0, grip1 = BUTT.lerp(TIP, 0.26), BUTT.lerp(TIP, 0.46)
    H.frustum("spear", "gold_dk", BUTT, neck, (0.052, 0.052), (0.048, 0.048), sides=10)
    H.frustum("spear", "wood", grip0, grip1, (0.062, 0.062), (0.062, 0.062), sides=10)
    # pomo cônico com ponta de cristal
    H.frustum("spear", "gold", BUTT.lerp(TIP, -0.02), BUTT.lerp(TIP, 0.05), (0.088, 0.088), (0.072, 0.072), sides=8)
    H.frustum("spear", "crystal", BUTT.lerp(TIP, -0.02), BUTT.lerp(TIP, -0.10), (0.065, 0.065), (0.012, 0.012), sides=6)
    # colar dourado + lâmina de cristal fina, facetada e muito pontiaguda
    H.frustum("spear", "gold", BUTT.lerp(TIP, 0.68), BUTT.lerp(TIP, 0.74), (0.076, 0.072), (0.064, 0.058), sides=8)
    H.frustum("spear", "crystal", neck, barb, (0.060, 0.038), (0.155, 0.054), sides=6)
    H.frustum("spear", "crystal", barb, TIP, (0.155, 0.054), (0.012, 0.010), sides=6)
    H.frustum("spear", "crystal_lt", BUTT.lerp(TIP, 0.74), TIP, (0.065, 0.062), (0.010, 0.010), sides=4)
    # duas farpas de gelo finas na base da lâmina
    side_axis = Vector((1, 0, 0))
    for s in (-1, 1):
        p0 = BUTT.lerp(TIP, 0.73) + side_axis * (s * 0.04)
        p1 = BUTT.lerp(TIP, 0.80) + side_axis * (s * 0.16)
        H.frustum("spear", "crystal_lt", tuple(p0), tuple(p1), (0.028, 0.022), (0.008, 0.008), sides=4)


def legs():
    """Pernas robustas arredondadas com joelheiras blindadas e botas pesadas com punho de pele."""
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        P.limb(f"thigh.{side}", "coat", (x, HIP + 0.06, 0.02), (x, KNEE - 0.02, 0.02), (0.34, 0.34), (0.25, 0.25), sides=12)
        P.cap(f"shin.{side}", "gold_dk", (x, KNEE, 0.12), 0.19, sides=10)
        H.frustum(f"shin.{side}", "ice", (x, KNEE - 0.04, 0.26), (x, KNEE + 0.04, 0.32), (0.045, 0.045), (0.015, 0.015), sides=6)
        P.limb(f"shin.{side}", "coat_dk", (x, KNEE + 0.05, 0), (x, 0.32, 0), (0.27, 0.27), (0.22, 0.22), sides=12, swell=1.15, at=0.3)
        P.boot(f"foot.{side}", "boot", "wood", x, 0.30, w=0.24, length=0.46, cuff="fur")
        H.frustum(f"foot.{side}", "iron", (x, 0.10, 0.34), (x, 0.08, 0.48), (0.19, 0.08), (0.13, 0.05), sides=8)      # biqueira de ferro
        H.frustum(f"shin.{side}", "fur_lt", (x, 0.35, -0.02), (x, 0.45, -0.02), (0.26, 0.27), (0.28, 0.29), sides=12)


def make():
    head_crown()
    mask_tusks()
    torso()
    quiver()
    pauldrons()
    legs()
    arms()
    spear()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.35), (0, TOP, 0.35))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


BLADE = TIP - Vector(WRIST["L"])
SPEAR = [("spear", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (TIP - BUTT).normalized() * 0.6))]
H.build("n02I", "biped", PALETTE, make, joints(), extras=SPEAR, thrown="spear",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f};R:-", own_arm=True, faced=True,
        dropped=(0.25, -0.15, -0.95))
