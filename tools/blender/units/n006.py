"""Blademaster (n006): medido em artifacts/model-sheets/refs/n006/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n006.py -- <out.glb>

Espadachim atletico e esguio: ombros largos, cintura fina, bracos e pernas finos. Papel fwd: katana nivelada a frente
nas duas maos (punhos fechados no cabo), bainha vinho para tras.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # par com n00Y: aqui JADE no casaco, elmo-cúpula dourado, colete claro nos ombros e a katana clara à frente
    "teal": 0x2F7468, "teal_dk": 0x23544E, "apron": 0x2A3F40, "gold": 0xD0A438, "gold_dk": 0x8F6C28,
    "vest": 0xDDEBA5, "blue": 0x3AC4F0, "skin": 0x93774F, "steel": 0xDCE6E2, "steel_dk": 0x9AA8A8, "boot": 0x2E3D3E,
    "book": 0x3A4A3C, "pages": 0xCDBB8A, "face": 0x2A3A3E, "saya": 0x5A2F3A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.1, 0.55, 0.15, 0.2, 0.24
WAIST, NECK, TOP = 1.55, 2.15, 2.72
SH_X, SH_Y = 0.5, 2.05
# pose do papel fwd (idle_fwd / walk_fwd): katana 1,4x nivelada à frente nas duas mãos, do quadril esquerdo para a
# frente, passando do corpo; a bainha no quadril aponta para trás e equilibra a caixa em volta do disco
BUTT, TIP = Vector((0.36, 1.40, -0.15)), Vector((-0.06, 1.62, 1.9))
ELBOW = {"L": (0.64, 1.55, -0.18), "R": (-0.52, 1.55, 0.3)}
GRIP = {"L": 0.09, "R": 0.27}                     # onde cada punho fecha no cabo (fracao BUTT -> TIP)
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.09) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.27) + Vector((-0.05, 0.03, 0)))}


def head():
    H.frustum("head", "face", (0, 2.2, 0), (0, 2.5, 0), (0.17, 0.17), (0.18, 0.18), sides=6)
    H.frustum("head", "gold", (0, 2.1, 0), (0, 2.38, 0), (0.28, 0.25), (0.25, 0.24), sides=8)             # gola alta
    H.frustum("head", "gold", (0, 2.3, 0.03), (0, 2.5, 0.03), (0.24, 0.23), (0.28, 0.27), sides=8)      # elmo: bojo
    H.frustum("head", "gold", (0, 2.5, 0.03), (0, 2.66, 0.03), (0.28, 0.27), (0.18, 0.17), sides=8)
    H.frustum("head", "gold", (0, 2.66, 0.03), (0, 2.74, 0.03), (0.18, 0.17), (0.06, 0.06), sides=8)
    H.frustum("head", "gold_dk", (0, 2.3, -0.18), (0, 2.66, -0.18), (0.24, 0.06), (0.18, 0.06), sides=6)   # nuca
    H.frustum("head", "blue", (0, 2.42, 0.24), (0, 2.42, 0.34), (0.13, 0.12), (0.1, 0.1), sides=8)       # olho de vidro, no centro


def torso():
    H.frustum("spine", "teal", (0, WAIST - 0.05, 0), (0, 2.05, 0), (0.27, 0.21), (0.42, 0.26), sides=8)
    H.frustum("spine", "teal", (0, 2.05, 0), (0, 2.2, 0), (0.42, 0.26), (0.26, 0.2), sides=8)
    H.frustum("spine", "vest", (0, 1.72, 0.04), (0, 2.15, 0.05), (0.27, 0.24), (0.37, 0.27), sides=6)  # colete claro
    H.frustum("spine", "vest", (0, 1.72, -0.04), (0, 2.15, -0.05), (0.27, 0.24), (0.38, 0.27), sides=6)
    H.frustum("spine", "gold", (0, 1.86, 0.27), (0, 2.03, 0.29), (0.13, 0.035), (0.12, 0.035), sides=4)
    for s in (-1, 1):       # ombros em cunha clara, caídos
        H.frustum("spine", "vest", (s * 0.24, 2.2, 0), (s * 0.64, 1.93, 0), (0.11, 0.22), (0.08, 0.17), sides=6)
    H.frustum("pelvis", "apron", (0, 1.5, 0), (0, 1.62, 0), (0.3, 0.24), (0.285, 0.225), sides=8)         # cinto
    H.frustum("pelvis", "gold", (0, 1.53, 0.23), (0, 1.6, 0.23), (0.06, 0.03), (0.06, 0.03), sides=4)     # fivela
    H.frustum("pelvis", "gold", (0, 0.78, 0), (0, 1.22, 0), (0.42, 0.34), (0.3, 0.24), sides=8)          # saia pregueada
    H.frustum("pelvis", "teal", (0, 0.95, 0), (0, 1.55, 0), (0.35, 0.28), (0.28, 0.22), sides=8)
    H.frustum("pelvis", "apron", (0, 0.88, 0.2), (0, 1.5, 0.17), (0.18, 0.06), (0.14, 0.05), sides=4)    # avental
    H.frustum("pelvis", "book", (-0.37, 1.12, -0.1), (-0.37, 1.48, -0.1), (0.07, 0.2), (0.07, 0.18), sides=4)   # o livro vai para o cinto
    H.frustum("pelvis", "pages", (-0.42, 1.15, -0.1), (-0.42, 1.45, -0.1), (0.03, 0.17), (0.03, 0.15), sides=4)
    H.frustum("pelvis", "saya", (0.38, 1.36, 0.05), (0.46, 1.1, -0.95), (0.07, 0.1), (0.06, 0.08), sides=4)   # bainha
    H.frustum("pelvis", "gold", (0.455, 1.125, -0.85), (0.46, 1.1, -0.97), (0.075, 0.095), (0.05, 0.06), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        kx = s * KNEE_X
        P.limb(f"thigh.{side}", "teal_dk", (s * LEG_X, HIP + 0.05, 0), (kx, KNEE, 0.02), (0.16, 0.17), (0.125, 0.135))
        P.cap(f"thigh.{side}", "gold", (kx, KNEE + 0.03, 0.05), 0.15)                                    # joelheira
        P.limb(f"shin.{side}", "boot", (kx, KNEE + 0.02, 0.02), (kx, ANKLE, 0), (0.14, 0.15), (0.11, 0.12), at=0.3)
        H.frustum(f"shin.{side}", "gold", (kx, 0.2, 0.07), (kx, KNEE - 0.04, 0.09), (0.105, 0.09), (0.14, 0.11), sides=6)   # greva
        boot(f"foot.{side}", kx)


def boot(f, x):
    """Bota com sola, salto e bico em cunha, a sola no chao (y 0): a altura do modelo e a do portao nao mudam."""
    H.frustum(f, "face", (x, 0.045, -0.14), (x, 0.045, 0.44), (0.158, 0.045), (0.12, 0.035), sides=4)        # sola
    H.frustum(f, "boot", (x, 0.07, -0.03), (x, ANKLE + 0.05, -0.02), (0.15, 0.17), (0.13, 0.14), sides=6)    # salto e tornozelo
    H.chain(f, "boot", [(x, 0.18, 0.08), (x, 0.14, 0.27), (x, 0.13, 0.43)], [(0.14, 0.12), (0.138, 0.09), (0.09, 0.055)], sides=6)
    H.frustum(f, "gold", (x, 0.2, 0.24), (x, 0.16, 0.41), (0.11, 0.05), (0.09, 0.04), sides=4)               # biqueira


def arms():
    axis = (TIP - BUTT).normalized()
    for s, side in ((1, "L"), (-1, "R")):
        shoulder, elbow, wrist = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
        P.limb(f"arm.{side}", "teal", tuple(shoulder), tuple(elbow), (0.14, 0.15), (0.115, 0.12))
        H.frustum(f"arm.{side}", "blue", shoulder.lerp(elbow, 0.3), shoulder.lerp(elbow, 0.62),
                  (0.16, 0.17), (0.145, 0.155), sides=6)                                                    # braçadeira
        P.limb(f"forearm.{side}", "teal_dk", tuple(elbow), tuple(elbow.lerp(wrist, 0.8)), (0.12, 0.125), (0.1, 0.105))
        H.frustum(f"forearm.{side}", "skin", elbow.lerp(wrist, 0.76), wrist, (0.09, 0.095), (0.09, 0.09), sides=6)
        P.fist(f"forearm.{side}", "skin", tuple(BUTT.lerp(TIP, GRIP[side])), tuple(axis), 0.115, knuckles=(0, 1, 0))


def katana():
    """Katana 1,4x deitada: lâmina clara de um gume, levemente curva (o meio abaixo da corda cabo-ponta), o dorso um
    tom abaixo, guarda redonda dourada, cabo escuro."""
    f = "forearm.L"
    guard = BUTT.lerp(TIP, 0.36)
    H.frustum(f, "apron", BUTT, guard, (0.085, 0.085), (0.085, 0.085), sides=6)                              # cabo
    H.frustum(f, "gold", BUTT - (TIP - BUTT) * 0.03, BUTT.lerp(TIP, 0.04), (0.11, 0.11), (0.1, 0.1), sides=6)   # pomo
    H.frustum(f, "gold", guard, BUTT.lerp(TIP, 0.40), (0.22, 0.19), (0.22, 0.19), sides=8)                     # guarda (tsuba)
    sag = [Vector((0, d, 0)) for d in (0.0, -0.06, -0.05, 0.0)]
    pts = [BUTT.lerp(TIP, t) + sag[i] for i, t in enumerate((0.40, 0.62, 0.86, 1.0))]
    H.chain(f, "steel", [tuple(p) for p in pts], [(0.14, 0.085), (0.135, 0.08), (0.12, 0.07), (0.04, 0.03)], sides=4)
    up = Vector((0, 0.07, 0))
    H.chain(f, "steel_dk", [tuple(p + up) for p in pts[:3]], [(0.06, 0.05), (0.055, 0.045), (0.045, 0.04)], sides=4)   # dorso


def make():
    head()
    torso()
    legs()
    arms()
    katana()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("n006", "biped", PALETTE, make, joints())
