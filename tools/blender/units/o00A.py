"""Ice Troll Witch Doctor (o00A): lean teal troll, white tuft, big tusks, gold winged collar and back blades,
black V tabard and cape, hooked gold staff with an amber orb tilted forward in the right hand; measured on
artifacts/model-sheets/refs/o00A/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/o00A.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: pele turquesa e gola dourada larga (o matiz dele; a irmã n015 é manto índigo com capuz),
    # crista creme-gelo varrida para trás, tabardo e capa vinho (saiu o preto), orbe âmbar no gancho do cajado
    "skin": 0x62B2AC, "skin_dk": 0x4C9692, "hair": 0xE6E4CE, "tusk": 0xEDE2C2, "eye": 0xFFFFFF, "gold": 0xC89E3C,
    "gold_hi": 0xF29A20, "black": 0x55283A, "pants": 0x3E3A44, "maroon": 0x703A3C, "boot": 0x2E4858,
    "orb": 0xF29A20, "sole": 0x1E2E3A, "skin_lt": 0x80CCC4,
}

SH_X = 0.55
# pose do papel (caster): cajado de gancho inclinado à frente na mão direita, orbe âmbar acima do ombro
# leva seq: cajado e orbe fundiam na coluna do corpo. O cajado vai mais para FORA e para a frente (o orbe fica ao lado
# e adiante da cabeca, nao sobre o ombro), com o braco direito estendido ate ele
BUTT, HEAD = (-1.15, 0.2, 0.2), (-0.95, 2.4, 1.25)
R_EL, R_WR = (-0.86, 1.5, 0.1), (-1.04, 1.42, 0.78)        # cotovelo ao lado, punho à frente e para fora, na haste
L_EL, L_WR = (0.68, 1.5, -0.06), (0.72, 1.08, 0.12)        # braço esquerdo fino, solto, levemente dobrado


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.chain("head", "skin", [(0, 2.12, 0.0), (0, 2.3, 0.1), (0, 2.48, 0.1), (0, 2.64, 0.08)],
            [(0.13, 0.13), (0.2, 0.2), (0.23, 0.23), (0.15, 0.16)], sides=6)                            # crânio em gota
    H.frustum("head", "skin", (0, 2.2, 0.28), (0, 2.38, 0.3), (0.13, 0.1), (0.19, 0.1), sides=6)          # queixo estreito
    H.chain("head", "skin_dk", [(0, 2.44, 0.3), (0, 2.34, 0.44), (0, 2.26, 0.5)], [(0.06, 0.06), (0.045, 0.045), (0.03, 0.03)], sides=4)
    H.chain("head", "hair", [(0, 2.5, 0.12), (0, 2.7, -0.1), (0, 2.76, -0.62)], [(0.2, 0.2), (0.2, 0.26), (0.06, 0.08)], sides=6)   # crista 1,5x varrida para trás
    H.frustum("head", "hair", (0, 2.62, -0.1), (0, 2.2, -0.26), (0.17, 0.1), (0.1, 0.08), sides=6)         # mane down the back
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.46, 0.31), (0.09, 0.04, 0.03))
        H.chain("head", "tusk", [(s * 0.13, 2.22, 0.3), (s * 0.2, 2.08, 0.48), (s * 0.22, 2.22, 0.62)],
                [(0.07, 0.07), (0.05, 0.05), (0.02, 0.02)], sides=6)
        H.chain("head", "skin", [(s * 0.2, 2.46, 0.04), (s * 0.5, 2.55, 0.0), (s * 0.85, 2.85, -0.04)],
                [(0.12, 0.07), (0.1, 0.06), (0.03, 0.03)], sides=4)                                       # long ears


def torso():
    H.chain("spine", "skin", [(0, 1.45, 0), (0, 1.86, 0.02), (0, 2.0, 0.02)], [(0.27, 0.25), (0.42, 0.32), (0.36, 0.28)], sides=8)   # cintura fina, peito largo
    H.frustum("spine", "gold", (0, 1.92, 0), (0, 2.12, 0.02), (0.86, 0.5), (0.4, 0.3), sides=8)               # winged collar
    H.frustum("spine", "gold_hi", (0, 1.8, 0.33), (0, 1.96, 0.31), (0.06, 0.03), (0.12, 0.03), sides=4)        # broche em cunha
    H.frustum("spine", "black", (0, 1.98, 0.28), (0, 1.3, 0.3), (0.5, 0.06), (0.3, 0.05), sides=4)            # tabard top
    H.frustum("spine", "black", (0, 2.0, -0.24), (0, 1.3, -0.44), (0.52, 0.08), (0.34, 0.08), sides=4)        # cape top
    H.frustum("pelvis", "black", (0, 1.4, 0.3), (0, 0.15, 0.32), (0.3, 0.05), (0.03, 0.04), sides=4)          # tabard tip
    H.frustum("pelvis", "black", (0, 1.3, -0.44), (0, 0.25, -0.5), (0.34, 0.08), (0.04, 0.05), sides=4)       # cape tip
    H.frustum("pelvis", "pants", (0, 1.05, 0), (0, 1.35, 0), (0.34, 0.26), (0.3, 0.24), sides=8)
    H.frustum("pelvis", "maroon", (0, 1.32, 0), (0, 1.5, 0), (0.33, 0.27), (0.29, 0.26), sides=8)             # faixa da cintura
    P.pouch("pelvis", "pants", "gold", (0.3, 1.3, 0.12), 0.1, out=(1, 0, 0))
    for s in (-1, 1):   # gold blades behind the shoulders
        H.chain("spine", "gold", [(s * 0.22, 2.0, -0.2), (s * 0.4, 2.3, -0.2), (s * 0.58, 2.62, -0.2)],
                [(0.13, 0.07), (0.11, 0.07), (0.03, 0.03)], sides=4)


def leg(s, side):
    x = s * 0.3
    P.limb(f"thigh.{side}", "pants", (s * 0.27, 1.22, 0), (x, 0.62, 0.02), (0.22, 0.23), (0.15, 0.16))
    P.cap(f"shin.{side}", "maroon", (x, 0.62, 0.07), 0.16)                                               # joelheira
    P.limb(f"shin.{side}", "pants", (x, 0.64, 0.02), (x, 0.3, 0), (0.16, 0.17), (0.13, 0.14), swell=1.18, at=0.3)
    P.boot(f"foot.{side}", "boot", "sole", x, 0.3, w=0.19, length=0.42, cuff="boot")


def arm(s, side, el, wr):
    a, f = f"arm.{side}", f"forearm.{side}"
    H.frustum("spine", "skin_lt", (s * 0.34, 2.06, 0), (s * 0.58, 1.9, 0), (0.12, 0.17), (0.14, 0.17), sides=6)   # ombro, sem vão
    P.limb(a, "skin", (s * SH_X, 1.98, 0), el, (0.14, 0.15), (0.105, 0.11))
    P.cap(f, "skin_dk", el, 0.1, front=(0, 0, -1))
    P.limb(f, "skin", el, lerp(el, wr, 0.5), (0.105, 0.11), (0.095, 0.1), swell=1.12)
    P.limb(f, "maroon", lerp(el, wr, 0.42), wr, (0.13, 0.135), (0.105, 0.11), swell=1.1, at=0.3)                 # braçal vinho


def hands():
    d = tuple(h - b for h, b in zip(HEAD, BUTT))
    P.fist("forearm.R", "skin_lt", lerp(BUTT, HEAD, 0.555), d, 0.11, knuckles=(-1, 0, 0))                # fechada na haste
    P.mitten("forearm.L", "skin_lt", L_WR, (L_WR[0], L_WR[1] - 0.3, L_WR[2] + 0.07), 0.11, thumb=(0, 0, 1), curl=0.06)


def staff():
    f = "forearm.R"
    H.frustum(f, "gold", BUTT, HEAD, (0.13, 0.13), (0.13, 0.13), sides=6)     # 3 px na partida
    x, y, z = HEAD
    H.chain(f, "gold", [HEAD, (x, y + 0.14, z + 0.22), (x, y + 0.02, z + 0.42)], [(0.13, 0.13), (0.13, 0.13), (0.1, 0.1)], sides=6)   # gancho
    H.frustum(f, "orb", (x, y - 0.42, z + 0.42), (x, y - 0.2, z + 0.42), (0.18, 0.18), (0.31, 0.31), sides=6)          # orbe âmbar pendurado, maior
    H.frustum(f, "orb", (x, y - 0.2, z + 0.42), (x, y + 0.0, z + 0.42), (0.31, 0.31), (0.15, 0.15), sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    hands()
    staff()


def joints():
    return {"arm.L": ((SH_X, 2.0, 0), L_EL), "forearm.L": (L_EL, L_WR),
            "arm.R": ((-SH_X, 2.0, 0), R_EL), "forearm.R": (R_EL, R_WR)}


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("o00A", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
