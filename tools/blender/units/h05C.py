"""Marksman (h05C): medido em artifacts/model-sheets/refs/h05C/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h05C.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "coat": 0x7A4A38, "coat_dk": 0x5E3A2C, "breech": 0x6E6C45, "breech_dk": 0x5A5838, "helmet": 0x7C7A4C,
    "helmet_dk": 0x63613B, "mask": 0x8E96A0, "lens": 0x3A3C42, "glove": 0x6E5441, "boot": 0x4A3326,
    "belt": 0x4A3228, "brass": 0xD0A24A, "pouch": 0x6B4A34, "wood": 0x6A3A28, "steel": 0xA2A8B2,
    "sole": 0x231B18, "glass": 0xFFE29A,
    "helmet_lt": 0xA9A76C, "coat_lt": 0x96604A, "amber": 0xFFAA1E, "steel_dk": 0x4C5058,
    "barrel": 0xBCC2CA, "pack": 0x8A8658,       # cano fino em aço bem claro (não some na pedra); mochila de lona nas costas
}

HIP, KNEE, ANKLE, LEG_X, FOOT_X, KNEE_Z = 1.0, 0.58, 0.17, 0.23, 0.27, 0.05       # pernas longas: atirador esguio
WAIST, NECK, TOP = 1.36, 1.90, 2.52
SH_X, SH_Y = 0.5, 1.82
# pose do papel (idle_fwd / walk_fwd): o fuzil mais longo da raça (1,5x o antigo: 4,26 m) NIVELADO à frente, mão
# direita atrás no punho, esquerda à frente; coronha recuada para trás do corpo
# (2026-11-19: encurtado para 3,06 m e equilibrado em volta do corpo: cabe em 0,8 x profundidade <= altura e fica no disco)
BUTT, TIP = Vector((-0.30, 1.42, -1.08)), Vector((0.0, 1.38, 1.98))
AXIS = (TIP - BUTT).normalized()
ELBOW = {"R": (-0.6, 1.4, -0.32), "L": (0.5, 1.38, 0.36)}
WRIST = {"R": tuple(BUTT.lerp(TIP, 0.35) + Vector((-0.05, 0.02, 0))), "L": tuple(BUTT.lerp(TIP, 0.58) + Vector((0.07, 0.0, 0)))}


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado."""
    if p[1] > 1.14:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.frustum("head", "mask", (0, 1.98, 0.02), (0, 2.28, 0.04), (0.19, 0.2), (0.21, 0.22), sides=6)
    H.frustum("head", "mask", (0, 2.0, 0.2), (0, 2.0, 0.4), (0.13, 0.13), (0.11, 0.11), sides=8)     # filtro
    H.frustum("head", "lens", (0, 2.0, 0.4), (0, 2.0, 0.44), (0.07, 0.07), (0.07, 0.07), sides=8)
    for s in (-1, 1):
        H.frustum("head", "lens", (s * 0.1, 2.2, 0.22), (s * 0.1, 2.2, 0.27), (0.075, 0.075), (0.075, 0.075), sides=8)
    H.frustum("head", "coat", (0, 1.88, 0), (0, 2.08, 0), (0.36, 0.3), (0.3, 0.25), sides=8)             # gola alta
    H.frustum("head", "helmet_dk", (0, 2.2, 0), (0, 2.3, 0), (0.33, 0.33), (0.3, 0.3), sides=8)        # aba
    H.frustum("head", "helmet_lt", (0, 2.3, 0), (0, 2.46, 0), (0.29, 0.29), (0.24, 0.25), sides=8)
    H.frustum("head", "helmet_lt", (0, 2.46, 0), (0, 2.54, 0), (0.24, 0.25), (0.1, 0.1), sides=8)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 1.74, 0), (0.35, 0.27), (0.5, 0.35), sides=8)        # tronco estreito que afina
    H.frustum("spine", "coat", (0, 1.74, 0), (0, 1.8, 0), (0.5, 0.35), (0.48, 0.34), sides=8)
    H.frustum("spine", "coat_lt", (0, 1.8, 0), (0, 2.0, 0), (0.48, 0.34), (0.28, 0.25), sides=8)       # ombros um tom acima
    for s in (-1, 1):       # ombro caído em cunha por cima do braço, com a platina âmbar: o acento no alto, dos dois lados
        H.frustum("spine", "coat_lt", (s * 0.26, 1.99, 0), (s * 0.64, 1.74, 0), (0.1, 0.24), (0.07, 0.19), sides=6)
        H.frustum("spine", "amber", (s * 0.27, 2.07, 0), (s * 0.66, 1.82, 0), (0.05, 0.2), (0.045, 0.17), sides=4)
    # mochila de lona no alto das costas, com aba e correia
    H.frustum("spine", "pack", (0, 1.44, -0.39), (0, 1.82, -0.38), (0.25, 0.12), (0.22, 0.09), sides=4)
    H.frustum("spine", "breech_dk", (0, 1.66, -0.4), (0, 1.86, -0.39), (0.24, 0.115), (0.23, 0.1), sides=4)
    H.frustum("spine", "belt", (0, 1.54, -0.51), (0, 1.72, -0.5), (0.045, 0.02), (0.045, 0.02), sides=4)
    H.frustum("spine", "coat_dk", (0.05, 1.56, 0.3), (0.05, 1.9, 0.28), (0.2, 0.03), (0.18, 0.03), sides=4)  # lapela
    H.frustum("pelvis", "belt", (0, WAIST - 0.12, 0), (0, WAIST + 0.04, 0), (0.4, 0.31), (0.38, 0.295), sides=8)
    for x in (-0.16, 0, 0.16):      # cartuchos no cinto
        H.frustum("pelvis", "pouch", (x, WAIST - 0.1, 0.33), (x, WAIST + 0.06, 0.33), (0.06, 0.06), (0.06, 0.06), sides=6)
        H.frustum("pelvis", "brass", (x, WAIST + 0.06, 0.33), (x, WAIST + 0.12, 0.33), (0.055, 0.055), (0.055, 0.055), sides=6)
    H.soft(H.frustum("pelvis", "coat", (0, 1.02, 0), (0, WAIST - 0.06, 0), (0.52, 0.42), (0.39, 0.3), sides=8), hem)
    for s in (-1, 1):       # panos da frente um tom acima, abertos sobre as coxas; prega escura atrás
        H.soft(H.frustum("pelvis", "coat_lt", (s * 0.29, 0.99, 0.3), (s * 0.2, WAIST - 0.14, 0.25), (0.21, 0.15), (0.16, 0.09), sides=4), hem)
    H.soft(H.frustum("pelvis", "coat_dk", (0, 1.0, -0.35), (0, WAIST - 0.1, -0.26), (0.18, 0.08), (0.07, 0.06), sides=4), hem)
    H.frustum("pelvis", "breech", (0, 0.94, 0), (0, 1.24, 0), (0.36, 0.3), (0.39, 0.32), sides=8)


def lantern():
    c = (-0.54, 0.96, 0.03)
    H.frustum("pelvis", "brass", (c[0], c[1] - 0.17, c[2]), (c[0], c[1] + 0.17, c[2]), (0.17, 0.17), (0.14, 0.14), sides=4)
    H.frustum("pelvis", "glass", (c[0], c[1] - 0.12, c[2]), (c[0], c[1] + 0.12, c[2]), (0.16, 0.12), (0.13, 0.1), sides=4)
    H.frustum("pelvis", "brass", (c[0], c[1] + 0.17, c[2]), (c[0], c[1] + 0.3, c[2]), (0.05, 0.05), (0.03, 0.03), sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "breech", (s * 0.25, KNEE - 0.05, KNEE_Z), (s * LEG_X, HIP + 0.05, 0), (0.185, 0.2), (0.2, 0.22), sides=6)
        H.frustum(f"thigh.{side}", "breech_dk", (s * 0.25, KNEE - 0.08, KNEE_Z), (s * 0.25, KNEE + 0.06, KNEE_Z), (0.205, 0.215), (0.195, 0.21), sides=6)
        H.frustum(f"shin.{side}", "boot", (s * FOOT_X, ANKLE - 0.02, 0), (s * 0.25, KNEE + 0.02, KNEE_Z), (0.14, 0.16), (0.19, 0.2), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * FOOT_X, 0.04, -0.05), (s * FOOT_X, ANKLE + 0.05, -0.05), (0.18, 0.21), (0.15, 0.17), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * FOOT_X, 0.11, 0.06), (s * FOOT_X, 0.09, 0.46), (0.18, 0.12), (0.15, 0.06), sides=4)
        H.frustum(f"foot.{side}", "sole", (s * FOOT_X, 0.02, -0.2), (s * FOOT_X, 0.02, 0.48), (0.19, 0.022), (0.16, 0.022), sides=4)


def glove(side, s):
    """Luva fechada no fuzil: palma por baixo e por fora, dedos por cima, polegar por dentro."""
    f, wrist = f"forearm.{side}", Vector(WRIST[side])
    on = BUTT + AXIS * (wrist - BUTT).dot(AXIS)
    palm = on + Vector((s * 0.04, -0.07, 0))
    H.frustum(f, "glove", palm - AXIS * 0.13, palm + AXIS * 0.13, (0.18, 0.12), (0.17, 0.11), sides=6)
    fingers = on + Vector((s * 0.1, 0.13, 0))
    H.frustum(f, "glove", fingers - AXIS * 0.12, fingers + AXIS * 0.11, (0.09, 0.045), (0.08, 0.04), sides=4)
    thumb = on + Vector((-s * 0.13, 0.09, 0))
    H.frustum(f, "glove", thumb - AXIS * 0.02, thumb + AXIS * 0.14, (0.045, 0.055), (0.04, 0.045), sides=4)


def arms():
    """Braços de atirador, finos (0,33 m contra 1,1 m de tronco), dobrados para o fuzil: duas cunhas, cotovelo
    marcado, punho de couro, luva fechada na arma."""
    for s, side in ((-1, "R"), (1, "L")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum(f"arm.{side}", "coat_lt", (s * (SH_X - 0.02), SH_Y + 0.02, 0), elbow, (0.135, 0.15), (0.115, 0.125), sides=6)
        H.frustum(f"forearm.{side}", "coat", elbow.lerp(wrist, -0.14), elbow.lerp(wrist, 0.24), (0.12, 0.13), (0.13, 0.14), sides=6)
        H.frustum(f"forearm.{side}", "coat", elbow.lerp(wrist, 0.24), elbow.lerp(wrist, 0.8), (0.13, 0.14), (0.1, 0.11), sides=6)
        H.frustum(f"forearm.{side}", "belt", elbow.lerp(wrist, 0.72), elbow.lerp(wrist, 0.86), (0.115, 0.125), (0.11, 0.12), sides=6)
        glove(side, s)


def scope(f):
    """Luneta âmbar fina, 0,5 m ACIMA do cano (folga de 0,25 m à vista), ocular e objetiva em latão, dois suportes."""
    up = Vector((0, 0.56, 0))
    a, b = BUTT.lerp(TIP, 0.5) + up, BUTT.lerp(TIP, 0.77) + up
    H.frustum(f, "brass", a, a + AXIS * 0.12, (0.13, 0.13), (0.13, 0.13), sides=8)             # ocular
    H.frustum(f, "amber", a + AXIS * 0.12, b - AXIS * 0.2, (0.105, 0.105), (0.105, 0.105), sides=8)
    H.frustum(f, "amber", b - AXIS * 0.2, b - AXIS * 0.1, (0.105, 0.105), (0.16, 0.16), sides=8)   # sino da objetiva
    H.frustum(f, "brass", b - AXIS * 0.1, b, (0.165, 0.165), (0.165, 0.165), sides=8)
    for t in (0.56, 0.69):      # suportes da luneta
        m = BUTT.lerp(TIP, t) + Vector((0, 0.12, 0))
        H.frustum(f, "steel_dk", m, m + up * 0.62, (0.05, 0.06), (0.04, 0.05), sides=4)


def rifle():
    """Fuzil de ferrolho com luneta, nivelado, no antebraço direito: coronha de madeira em cunha atrás do ombro
    direito, culatra escura com ferrolho, telha de madeira curta e cano LONGO e fino em aço claro, mira e boca escuras."""
    f = "forearm.R"

    def at(t, up=0.0):
        return BUTT.lerp(TIP, t) + Vector((0, up, 0))
    H.frustum(f, "wood", at(0, -0.1), at(0.24), (0.14, 0.26), (0.12, 0.14), sides=4)                 # coronha em cunha
    H.frustum(f, "steel_dk", at(-0.012, -0.1), at(0.008, -0.1), (0.15, 0.27), (0.15, 0.27), sides=4)   # soleira
    H.frustum(f, "wood", at(0.24), at(0.43), (0.12, 0.14), (0.14, 0.14), sides=6)                    # punho
    H.frustum(f, "wood", at(0.43, -0.02), at(0.66, -0.02), (0.15, 0.13), (0.14, 0.11), sides=6)      # telha
    H.frustum(f, "steel_dk", at(0.3, 0.11), at(0.46, 0.11), (0.13, 0.09), (0.125, 0.085), sides=6)          # culatra
    H.frustum(f, "steel_dk", at(0.38, 0.12) + Vector((-0.04, 0, 0)), at(0.4, 0.02) + Vector((-0.26, 0, 0)), (0.04, 0.04), (0.065, 0.065), sides=5)
    H.frustum(f, "barrel", at(0.46, 0.08), TIP + Vector((0, 0.04, 0)) - AXIS * 0.14, (0.16, 0.11), (0.15, 0.1), sides=6)          # cano largo (0,3 m): 3 px na câmera de partida
    H.frustum(f, "steel_dk", TIP + Vector((0, 0.04, 0)) - AXIS * 0.14, TIP + Vector((0, 0.04, 0)), (0.17, 0.12), (0.16, 0.11), sides=6)   # boca
    H.frustum(f, "steel_dk", TIP + Vector((0, 0.1, 0)) - AXIS * 0.12, TIP + Vector((0, 0.22, 0)) - AXIS * 0.02, (0.035, 0.05), (0.025, 0.03), sides=4)   # massa de mira
    scope(f)


def make():
    head()
    torso()
    lantern()
    legs()
    arms()
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((-1, "R"), (1, "L")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * 0.25, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * 0.25, KNEE, KNEE_Z), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.08, 0.5))
    return out


# o fuzil mudou de carregamento (era 50 graus para cima, linha antiga de data/hand_grip.tsv): do pulso direito à boca
_W = Vector(WRIST["R"])
H.build("h05C", "biped", PALETTE, make, joints(), hand=f"R:{_W.x - TIP.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
