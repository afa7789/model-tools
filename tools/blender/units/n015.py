"""Ice Troll Shadow Priest (n015): medido em artifacts/model-sheets/refs/n015/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n015.py -- <out.glb>

Troll curvado de capuz indigo e orelhas enormes, casaco longo, bolsas pretas, tubos de osso no pescoco.
Cajado inclinado a frente na mao direita (x negativo), com o cristal de gelo no topo.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: manto índigo-sombra (o matiz dele; a irmã o00A é pele turquesa com gola dourada), capuz pontudo
    # um tom acima, orelhas turquesa-claras saindo do capuz, cristal de gelo ciano no topo do cajado
    "robe": 0x42306E, "robe_dk": 0x2E2450, "hood": 0x604A9E, "green": 0x4EB8A4, "green_dk": 0x2D6A62, "cream": 0xE8DCB8,
    "pouch": 0x4A2E3A, "leg": 0x2E2A44, "ice": 0x22C8E0, "ice_lt": 0xA0F0F8, "wood": 0x8A6A44, "eye": 0xBFE0F5,
    "hood_lt": 0x7A64B8, "sole": 0x1E4A46, "robe_lt": 0x54408A,
}

HIP, KNEE, ANKLE = 1.15, 0.62, 0.12
HIP_X, KNEE_X, ANK_X = 0.26, 0.36, 0.4
HZ = -0.08           # a pelve fica um pouco atras: conjurador quase ereto (p3b: menos curvado)
SH = (0.5, 1.85, 0.04)
R_EL, R_WR = (-0.68, 1.5, -0.04), (-0.6, 1.5, 0.52)      # cotovelo atrás, punho à frente, na haste
L_EL, L_WR = (0.64, 1.42, 0.0), (0.68, 1.04, 0.16)
HD = -0.1            # a cabeça recua: menos corcunda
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
    H.chain("head", "hood", [(0, 1.95, 0.35 + HD), (0, 2.2, 0.33 + HD), (0, 2.45, 0.32 + HD)],
            [(0.3, 0.32), (0.37, 0.37), (0.3, 0.3)], sides=6)                                          # capuz em gota
    H.frustum("head", "hood_lt", (0, 2.43, 0.32 + HD), (0, 2.66, 0.08 + HD), (0.3, 0.3), (0.07, 0.09), sides=6)   # ponta clara caída para trás
    H.chain("head", "green", [(0, 1.86, 0.5 + HD), (0, 2.02, 0.58 + HD), (0, 2.2, 0.6 + HD)],
            [(0.13, 0.14), (0.2, 0.19), (0.19, 0.17)], sides=6)                                        # rosto: queixo estreito
    H.frustum("head", "green", (0, 2.1, 0.66 + HD), (0, 1.98, 0.9 + HD), (0.06, 0.07), (0.04, 0.04), sides=4)   # nariz comprida
    H.frustum("head", "green_dk", (0, 1.82, 0.5 + HD), (0, 1.84, 0.72 + HD), (0.15, 0.12), (0.11, 0.08), sides=6)   # queixo
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.12, 0.74 + HD), (0.09, 0.04, 0.04))
        H.frustum("head", "cream", (s * 0.1, 1.9, 0.68 + HD), (s * 0.1, 2.0, 0.72 + HD), (0.03, 0.03), (0.005, 0.005), sides=4)
        H.frustum("head", "green", (s * 0.24, 2.26, 0.4 + HD), (s * 0.82, 2.56, 0.2 + HD), (0.16, 0.1), (0.06, 0.04), sides=4)    # orelha


def bag(bone, c, w, h, d):
    """Bolsa em cunha (mais larga embaixo) com aba clara."""
    x, y, z = c
    H.frustum(bone, "pouch", (x, y - h / 2, z), (x, y + h / 2, z), (w / 2, d / 2), (w * 0.38, d * 0.4), sides=4)
    H.frustum(bone, "cream", (x, y + h * 0.2, z), (x, y + h * 0.52, z), (w * 0.44, d * 0.46), (w * 0.36, d * 0.38), sides=4)


def body():
    H.chain("spine", "robe", [(0, 1.45, HZ), (0, 1.9, 0.05), (0, 2.02, 0.08), (0, 2.12, 0.12)],
            [(0.3, 0.27), (0.5, 0.34), (0.44, 0.3), (0.26, 0.24)], sides=8)                            # cintura fina, ombros caídos
    H.frustum("spine", "robe_lt", (0, 1.6, 0.26), (0, 1.9, 0.33), (0.14, 0.04), (0.3, 0.05), sides=4)   # peitilho em cunha
    H.frustum("spine", "cream", (0, 1.92, 0.1), (0, 2.04, 0.14), (0.32, 0.3), (0.28, 0.26), sides=8)    # gola de osso
    for s in (-1, 1):
        bag("spine", (s * 0.36, 1.3, -0.4), 0.3, 0.34, 0.2)                                           # bolsas das costas
        bag("pelvis", (s * 0.41, 1.12, -0.06), 0.15, 0.3, 0.26)                                       # bolsas do cinto
    H.frustum("pelvis", "pouch", (0, 1.38, HZ), (0, 1.5, HZ - 0.02), (0.33, 0.3), (0.31, 0.28), sides=8)   # cinto
    H.frustum("pelvis", "robe", (0, 0.98, HZ), (0, 1.42, HZ - 0.02), (0.4, 0.34), (0.3, 0.27), sides=8)
    low = H.frustum("pelvis", "robe", (0, 0.48, HZ), (0, 1.02, HZ), (0.54, 0.46), (0.4, 0.34), sides=8)
    H.soft(low, hem)
    for x, z in ((-0.22, 0.42), (0.22, 0.42), (-0.5, 0.0), (0.5, 0.0), (-0.22, -0.42), (0.22, -0.42)):  # dobras da barra
        H.soft(H.frustum("pelvis", "robe_lt", (x, 0.52, HZ + z), (x * 0.6, 1.2, HZ + z * 0.6), (0.06, 0.04), (0.02, 0.02), sides=4), hem)
    H.frustum("pelvis", "robe_dk", (0, 0.45, HZ), (0, 1.05, HZ), (0.34, 0.3), (0.34, 0.3), sides=8)         # forro escuro sob a barra


def leg(s, side):
    P.limb(f"thigh.{side}", "leg", (s * HIP_X, HIP + 0.05, HZ), (s * KNEE_X, KNEE, 0), (0.18, 0.19), (0.13, 0.14))
    P.cap(f"shin.{side}", "robe_lt", (s * KNEE_X, KNEE, 0.05), 0.13)
    P.limb(f"shin.{side}", "leg", (s * KNEE_X, KNEE + 0.03, 0), (s * ANK_X, 0.24, 0), (0.14, 0.15), (0.11, 0.12), swell=1.2, at=0.3)
    P.boot(f"foot.{side}", "green_dk", "sole", s * ANK_X, 0.24, w=0.18, length=0.42, cuff="green")


def arm(s, side, el, wr):
    a, f = f"arm.{side}", f"forearm.{side}"
    H.frustum("spine", "robe_lt", (s * 0.3, 2.04, 0.08), (s * 0.56, 1.84, 0.05), (0.12, 0.2), (0.15, 0.2), sides=6)   # ombro caído, sem vão
    P.limb(a, "robe", (s * SH[0], SH[1] + 0.05, SH[2]), el, (0.14, 0.15), (0.105, 0.11))
    P.cap(f, "robe_dk", el, 0.11, front=(0, 0, -1))
    P.limb(f, "robe", el, lerp(el, wr, 0.82), (0.105, 0.11), (0.12, 0.125), swell=1.05, at=0.4)        # manga que abre no punho
    H.frustum(f, "green", lerp(el, wr, 0.78), lerp(el, wr, 0.98), (0.07, 0.075), (0.065, 0.07), sides=6)   # pulso fino


def hands():
    d = tuple(h - b for h, b in zip(HEAD, BUTT))
    P.fist("forearm.R", "green", lerp(BUTT, HEAD, 0.616), d, 0.1, knuckles=(-1, 0, 0))                  # fechada na haste
    P.mitten("forearm.L", "green", L_WR, (L_WR[0], L_WR[1] - 0.26, L_WR[2] + 0.06), 0.095, thumb=(0, 0, 1), curl=0.05)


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
    hands()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, HZ), (0, 1.5, HZ)), "spine": ((0, 1.5, HZ), (0, 2.0, 0.1)),
           "head": ((0, 2.0, 0.3 + HD), (0, 2.62, 0.4 + HD)),
           "arm.L": (SH, L_EL), "forearm.L": (L_EL, L_WR),
           "arm.R": ((-SH[0], SH[1], SH[2]), R_EL), "forearm.R": (R_EL, R_WR)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, HZ), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.45))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("n015", "biped", PALETTE, make, joints(), dropped=DROPPED, flat=True)
