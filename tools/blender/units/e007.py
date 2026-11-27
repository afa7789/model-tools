"""Druid (e007): medido em artifacts/model-sheets/refs/e007/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e007.py -- <out.glb>

Elfo de capuz, barba verde, gola de penas, casaco longo, cajado de lua crescente na mao esquerda (antebraco L).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "coat": 0x55325E, "coat_dk": 0x432848, "moss": 0x5F6A38, "trim": 0x9078D8, "gold": 0xC09530,
    "fur": 0xF2DCA0, "fur_tip": 0xB89858, "skin": 0x8F6AAE, "beard": 0x2F5A32, "tunic": 0x2F6B3A,
    "strap": 0x5A3A26, "band": 0x8C8A55, "breech": 0x3B2E3E, "boot": 0x3A2B3A, "sole": 0x1F1A20,
    "staff": 0x4A2E1E, "moon": 0xB57CFF, "hood": 0x74508A, "eye": 0xF0E040,
    "hood_lt": 0x8E68A6, "coat_lt": 0x6A4274,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.1, 0.6, 0.17, 0.19, 0.23       # pernas mais longas, tronco mais curto (altura igual)
WAIST, NECK, TOP = 1.45, 2.12, 2.70
SH_X, SH_Y = 0.46, 2.0
SKIRT_MID = 1.0
# pose do papel caster: cajado inclinado à frente na mão esquerda, pé do cajado atrás do corpo, crescente no alto à frente
BUTT, TIP = Vector((0.52, 0.3, -0.6)), Vector((0.3, 2.5, 0.85))
ELBOW = {"L": (0.68, 1.52, -0.02), "R": (-0.62, 1.5, 0.0)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.52) + Vector((0.05, 0, 0))), "R": (-0.66, 1.2, 0.08)}
GRIP = tuple(BUTT.lerp(TIP, 0.52))


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def head():
    H.chain("head", "skin", [(0, 2.16, 0.05), (0, 2.3, 0.05), (0, 2.52, 0.05)], [(0.11, 0.14), (0.16, 0.2), (0.18, 0.21)], sides=6)
    H.frustum("head", "skin", (0, 2.3, 0.2), (0, 2.38, 0.34), (0.04, 0.05), (0.03, 0.03), sides=4)         # nariz
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.08, 2.43, 0.27), (0.08, 0.04, 0.03))
        H.frustum("head", "skin", (s * 0.15, 2.44, -0.02), (s * 0.5, 2.58, -0.06), (0.05, 0.035), (0.008, 0.008), sides=4)
    H.chain("head", "beard", [(0, 2.3, 0.18), (0, 2.1, 0.3), (0, 1.9, 0.38)],
            [(0.17, 0.1), (0.15, 0.11), (0.03, 0.03)], sides=6)
    # capuz em gota: nuca estreita, bojo, topo claro em cunha
    H.chain("head", "hood", [(0, 2.14, -0.12), (0, 2.34, -0.12), (0, 2.5, -0.12)], [(0.22, 0.2), (0.3, 0.27), (0.27, 0.25)], sides=8)
    H.frustum("head", "hood_lt", (0, 2.5, -0.12), (0, 2.7, -0.02), (0.27, 0.25), (0.07, 0.1), sides=8)
    H.frustum("head", "hood", (0, 2.46, -0.32), (0, 2.22, -0.44), (0.16, 0.1), (0.04, 0.04), sides=4)      # ponta caída atrás
    H.frustum("head", "gold", (0, 2.24, 0.1), (0, 2.6, 0.08), (0.24, 0.05), (0.2, 0.05), sides=4)          # borda do capuz


def torso():
    H.chain("spine", "coat", [(0, WAIST - 0.04, 0), (0, 1.74, 0), (0, 2.0, 0)], [(0.33, 0.26), (0.4, 0.3), (0.44, 0.32)], sides=8)   # cintura mais fina
    H.frustum("spine", "tunic", (0, WAIST, 0.23), (0, 2.0, 0.26), (0.12, 0.05), (0.17, 0.06), sides=4)       # tunica verde aberta
    P.strap("spine", "strap", (0.32, 2.05, 0.28), (-0.26, WAIST + 0.06, 0.25), 0.06, 0.03)
    H.frustum("spine", "fur", (0, 1.84, 0), (0, 2.1, 0), (0.7, 0.52), (0.5, 0.4), sides=8)                  # gola de penas
    H.frustum("spine", "fur_tip", (0, 1.76, 0), (0, 1.85, 0), (0.7, 0.53), (0.72, 0.54), sides=8)
    for i in range(8):                                                                                     # pontas das penas
        a = (i + 0.5) * math.pi / 4
        cx, cz = math.sin(a), math.cos(a)
        H.frustum("spine", "fur_tip", (0.6 * cx, 1.78, 0.45 * cz), (0.7 * cx, 1.6, 0.52 * cz), (0.13, 0.1), (0.02, 0.02), sides=4)
    H.frustum("spine", "fur", (0, 2.1, 0), (0, 2.3, 0), (0.5, 0.4), (0.28, 0.28), sides=8)
    H.frustum("pelvis", "band", (0, WAIST - 0.14, 0), (0, WAIST + 0.04, 0), (0.36, 0.29), (0.33, 0.27), sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.12, 0.27), (0, WAIST + 0.02, 0.27), (0.07, 0.03), (0.07, 0.03), sides=4)       # fivela
    P.pouch("pelvis", "strap", "band", (-0.3, WAIST - 0.2, 0.2), 0.1)
    skirt = H.frustum("pelvis", "coat", (0, 0.98, 0), (0, WAIST - 0.05, 0), (0.5, 0.35), (0.35, 0.28), sides=8)
    H.soft(skirt, hem)
    mid = H.frustum("pelvis", "moss", (0, 0.66, 0), (0, 1.12, 0), (0.55, 0.38), (0.48, 0.34), sides=8)
    H.soft(mid, hem)
    low = H.frustum("pelvis", "trim", (0, 0.58, 0), (0, 0.68, 0), (0.56, 0.39), (0.55, 0.38), sides=8)
    H.soft(low, hem)
    for x in (-0.3, 0.3):                                                                                  # dobras do casaco
        H.soft(H.frustum("pelvis", "coat_lt", (x * 0.75, WAIST - 0.16, 0.25), (x, 0.72, 0.36), (0.04, 0.02), (0.06, 0.03), sides=4), hem)
        H.soft(H.frustum("pelvis", "coat_dk", (x * 0.75, WAIST - 0.16, -0.25), (x, 0.72, -0.36), (0.04, 0.02), (0.07, 0.03), sides=4), hem)
    H.frustum("pelvis", "breech", (0, HIP - 0.14, 0), (0, HIP + 0.14, 0), (0.3, 0.25), (0.33, 0.27), sides=8)


def arm_pieces(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    P.limb(a, "coat", (s * SH_X, SH_Y + 0.03, 0), tuple(elbow), (0.14, 0.15), (0.11, 0.12))                 # braços finos de conjurador
    P.cap(f, "coat_dk", tuple(elbow), 0.11, front=(0, 0, -1))
    H.frustum(f, "coat", tuple(elbow), tuple(elbow.lerp(wrist, 0.5)), (0.11, 0.12), (0.12, 0.13), sides=6)
    H.frustum(f, "moss", tuple(elbow.lerp(wrist, 0.5)), tuple(elbow.lerp(wrist, 0.92)), (0.12, 0.13), (0.15, 0.16), sides=6)   # punho da manga, abre em sino
    H.frustum(f, "trim", tuple(elbow.lerp(wrist, 0.86)), tuple(elbow.lerp(wrist, 0.94)), (0.155, 0.165), (0.16, 0.17), sides=6)


def hands():
    haft = tuple(TIP - BUTT)
    P.fist("forearm.L", "skin", GRIP, haft, 0.1, knuckles=(0.2, 0.2, 1))                                    # punho fechado no cajado
    wr = WRIST["R"]
    P.mitten("forearm.R", "skin", (wr[0], wr[1] + 0.03, wr[2]), (wr[0] - 0.02, wr[1] - 0.24, wr[2] + 0.07), 0.095, thumb=(0, 0, 1), curl=0.05)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * KNEE_X
        P.limb(f"thigh.{side}", "breech", (s * LEG_X, HIP + 0.04, 0), (x, KNEE - 0.02, 0.02), (0.19, 0.2), (0.14, 0.15))
        P.cap(f"shin.{side}", "breech", (x, KNEE, 0.06), 0.14)
        P.limb(f"shin.{side}", "band", (x, KNEE - 0.04, 0.01), (x, ANKLE, 0), (0.15, 0.16), (0.11, 0.12), swell=1.16, at=0.3)     # perneiras de pano
        P.boot(f"foot.{side}", "boot", "sole", x, ANKLE, w=0.15, length=0.42, cuff="strap")


def staff():
    H.chain("forearm.L", "staff", [BUTT, BUTT.lerp(TIP, 0.5), TIP], [(0.08, 0.08), (0.105, 0.105), (0.09, 0.09)], sides=6)
    H.frustum("forearm.L", "gold", BUTT.lerp(TIP, 0.93), TIP, (0.11, 0.11), (0.12, 0.12), sides=6)         # anel sob a lua
    # crescente lilás 2x no plano do perfil (a faixa mostra o perfil), grosso em x: lê dos dois lados e de cima
    x, cy, cz, r = TIP.x, TIP.y + 0.38, TIP.z + 0.16, 0.46
    pts = [Vector((x, cy + r * math.sin(math.radians(t)), cz + r * math.cos(math.radians(t)))) for t in range(-150, 131, 35)]
    widths = [0.05, 0.12, 0.16, 0.18, 0.18, 0.16, 0.12, 0.08, 0.05]
    H.chain("forearm.L", "moon", pts, [(0.13, w) for w in widths], sides=6)


def make():
    head()
    torso()
    legs()
    arm_pieces(1, "L")
    arm_pieces(-1, "R")
    hands()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# morte: o tronco deita reto (flat) e o cajado tomba para trás junto com o corpo, a lua além da cabeça e deitada (rolada 90°).
# "ground" escolhia o cajado invertido (giro de 178° do braço: a lua passava pelas pernas e parava no quadril).
DROPPED = (0.6, -0.3, 0.75, 90)
H.build("e007", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
