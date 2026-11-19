"""Ice Troll Shadow Priest (n015): medido em artifacts/model-sheets/refs/n015/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n015.py -- <out.glb>

Troll curvado de capuz indigo e orelhas enormes, casaco longo, bolsas pretas, tubos de osso no pescoco.
Cajado inclinado a frente na mao direita (x negativo), com o cristal de gelo no topo.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: manto índigo-sombra (o matiz dele; a irmã o00A é pele turquesa com gola dourada), capuz pontudo
    # um tom acima, orelhas turquesa-claras saindo do capuz, cristal de gelo ciano no topo do cajado
    "robe": 0x42306E, "robe_dk": 0x2E2450, "hood": 0x604A9E, "green": 0x4EB8A4, "green_dk": 0x2D6A62, "cream": 0xE8DCB8,
    "pouch": 0x4A2E3A, "leg": 0x2E2A44, "ice": 0x22C8E0, "ice_lt": 0xA0F0F8, "wood": 0x8A6A44, "eye": 0xBFE0F5,
}

HIP, KNEE, ANKLE = 1.15, 0.62, 0.12
HIP_X, KNEE_X, ANK_X = 0.26, 0.36, 0.4
HZ = -0.15           # a pelve fica atras: o tronco curva para a frente
SH = (0.5, 1.85, 0.08)
R_EL, R_WR = (-0.68, 1.55, 0.12), (-0.6, 1.5, 0.56)
L_EL, L_WR = (0.66, 1.42, 0.2), (0.7, 1.0, 0.32)
# pose do papel (caster): cajado inclinado à frente na mão direita, cristal de gelo no topo, acima do ombro
BUTT, HEAD = (-0.8, 0.25, -0.1), (-0.42, 2.28, 1.08)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > 1.0:
        return {"pelvis": 1.0}
    t = min(1.0, (1.0 - p[1]) / 0.5) * 0.5
    return {"pelvis": 1 - t, "thigh.L" if p[0] > 0 else "thigh.R": t}


def head():
    H.frustum("head", "hood", (0, 1.95, 0.35), (0, 2.45, 0.35), (0.36, 0.36), (0.3, 0.3), sides=6)          # capuz
    H.frustum("head", "hood", (0, 2.4, 0.35), (0, 2.63, 0.12), (0.3, 0.3), (0.08, 0.1), sides=6)
    H.frustum("head", "green", (0, 1.88, 0.45), (0, 2.18, 0.62), (0.2, 0.2), (0.2, 0.2), sides=6)          # rosto
    H.frustum("head", "green", (0, 2.1, 0.66), (0, 1.98, 0.9), (0.06, 0.07), (0.04, 0.04), sides=4)         # nariz comprida
    H.frustum("head", "green_dk", (0, 1.82, 0.5), (0, 1.84, 0.72), (0.17, 0.14), (0.14, 0.1), sides=6)      # queixo
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.12, 0.74), (0.09, 0.04, 0.04))
        H.frustum("head", "cream", (s * 0.1, 1.9, 0.68), (s * 0.1, 2.0, 0.72), (0.03, 0.03), (0.005, 0.005), sides=4)
        H.frustum("head", "green", (s * 0.24, 2.26, 0.4), (s * 0.82, 2.56, 0.2), (0.16, 0.1), (0.06, 0.04), sides=4)    # orelha


def body():
    H.frustum("spine", "robe", (0, 1.45, HZ), (0, 1.95, 0.1), (0.34, 0.3), (0.52, 0.36), sides=8)
    H.frustum("spine", "robe", (0, 1.9, 0.08), (0, 2.12, 0.2), (0.52, 0.36), (0.3, 0.26), sides=8)         # ombros caidos
    H.frustum("spine", "cream", (0, 1.9, 0.16), (0, 2.02, 0.22), (0.32, 0.3), (0.28, 0.26), sides=8)          # gola de osso
    for s in (-1, 1):
        H.box("spine", "pouch", (s * 0.4, 1.0, -0.45), (0.34, 0.36, 0.22))                                    # bolsas
    H.frustum("pelvis", "robe", (0, 0.98, HZ), (0, 1.5, -0.15), (0.4, 0.34), (0.32, 0.3), sides=8)
    low = H.frustum("pelvis", "robe", (0, 0.48, HZ), (0, 1.02, HZ), (0.54, 0.46), (0.4, 0.34), sides=8)
    H.soft(low, hem)
    H.frustum("pelvis", "robe_dk", (0, 0.45, HZ), (0, 1.05, HZ), (0.34, 0.3), (0.34, 0.3), sides=8)         # forro escuro sob a barra
    H.box("pelvis", "pouch", (0.4, 1.12, -0.12), (0.16, 0.3, 0.26))
    H.box("pelvis", "pouch", (-0.4, 1.12, -0.12), (0.16, 0.3, 0.26))


def leg(s, side):
    H.frustum(f"thigh.{side}", "leg", (s * KNEE_X, KNEE, 0), (s * HIP_X, HIP + 0.05, HZ), (0.14, 0.14), (0.2, 0.2), sides=6)
    H.frustum(f"shin.{side}", "leg", (s * ANK_X, 0.3, 0), (s * KNEE_X, KNEE + 0.05, 0), (0.15, 0.15), (0.14, 0.14), sides=6)
    H.frustum(f"shin.{side}", "green_dk", (s * ANK_X, 0.06, 0), (s * ANK_X, 0.42, 0), (0.2, 0.2), (0.22, 0.22), sides=6)   # cano da bota
    H.frustum(f"foot.{side}", "green_dk", (s * ANK_X, 0.1, -0.12), (s * ANK_X, 0.08, 0.38), (0.21, 0.16), (0.19, 0.11), sides=6)


def arm(s, side, el, wr):
    a, f = f"arm.{side}", f"forearm.{side}"
    H.frustum(a, "robe", (s * SH[0], SH[1] + 0.07, SH[2]), (el[0], el[1] + 0.03, el[2]), (0.17, 0.17), (0.14, 0.14), sides=6)
    H.frustum(f, "robe", (el[0], el[1] + 0.03, el[2]), lerp(el, wr, 0.8), (0.14, 0.14), (0.13, 0.13), sides=6)
    H.frustum(f, "green", lerp(el, wr, 0.75), lerp(el, wr, 1.22), (0.15, 0.15), (0.14, 0.14), sides=6)    # mao


def staff():
    f = "forearm.R"
    H.frustum(f, "wood", BUTT, lerp(BUTT, HEAD, 0.8), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum(f, "cream", lerp(BUTT, HEAD, 0.74), lerp(BUTT, HEAD, 0.8), (0.24, 0.24), (0.24, 0.24), sides=6)        # aro de osso
    H.frustum(f, "ice", lerp(BUTT, HEAD, 0.8), lerp(BUTT, HEAD, 0.93), (0.14, 0.14), (0.27, 0.27), sides=6)          # cristal de gelo no topo
    H.frustum(f, "ice_lt", lerp(BUTT, HEAD, 0.93), lerp(BUTT, HEAD, 1.1), (0.27, 0.27), (0.04, 0.04), sides=6)


def make():
    head()
    body()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, HZ), (0, 1.5, -0.15)), "spine": ((0, 1.5, -0.12), (0, 2.0, 0.15)),
           "head": ((0, 2.0, 0.3), (0, 2.62, 0.4)),
           "arm.L": (SH, L_EL), "forearm.L": (L_EL, L_WR),
           "arm.R": ((-SH[0], SH[1], SH[2]), R_EL), "forearm.R": (R_EL, R_WR)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, HZ), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.45))
    return out


H.build("n015", "biped", PALETTE, make, joints())
