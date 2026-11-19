"""Warlock (n005): medido em artifacts/model-sheets/refs/n005/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n005.py -- <out.glb>

Brutamontes de sobretudo carvão com lapelas e forro vinho e máscara de gás; pose do papel fwd: revólver apontado à
frente na mão direita (antebraço R), frasco de líquido laranja erguido à frente na esquerda.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "coat": 0x45454F, "coat_lt": 0x72727E, "lapel": 0x8A2740, "lining": 0x641E32, "under": 0x2F2F37, "boot": 0x3A3A42,
    "sole": 0x26262C, "mask": 0x4A4A55, "mask_lt": 0x9494A2, "lens": 0xFF3344, "filter": 0x9A9AA6, "metal": 0xA4A4B0,
    "metal_dk": 0x5A5A64, "glass": 0xD8E0DC, "liquid": 0xFF7A10, "glove": 0x585862,
    "coat_dk": 0x393942, "metal_lt": 0xCDD1DA, "liquid_lt": 0xFFAE2E, "brass": 0xB9954F, "grip": 0x5A3A2A,
}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.52, 0.17, 0.3
KNEE_Z = 0.06                   # joelho um pouco à frente
WAIST, NECK, TOP = 1.3, 2.1, 2.72
SH_X, SH_Y = 0.72, 2.2
# pose do papel (idle_fwd / walk_fwd): antebraço direito nivelado à frente com o revólver; esquerdo erguido com o frasco
# (revólver curto e mãos perto do corpo: o jogo centra a caixa do modelo no disco de time)
ELBOW = {"R": (-0.84, 1.62, -0.06), "L": (0.88, 1.66, 0.1)}
WRIST = {"R": (-0.66, 1.56, 0.6), "L": (0.68, 1.9, 0.64)}
SKIRT_MID = 0.95
LEAN = 0.12                     # brutamontes curvado: ombros e cabeça à frente da cintura (as costas eram uma coluna reta)


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head_piece(tone, a, b, ra, rb, sides):
    H.frustum("head", tone, (a[0], a[1], a[2] + LEAN), (b[0], b[1], b[2] + LEAN), ra, rb, sides=sides)


def head():
    """Máscara de gás em planos: pescoço, crânio facetado, calota clara, testa em pala sobre as lentes, focinho em cunha
    com o filtro claro na ponta, lentes hexagonais vermelhas viradas um pouco para fora."""
    head_piece("mask", (0, 2.0, 0.04), (0, 2.22, 0.08), (0.2, 0.2), (0.26, 0.26), 6)
    head_piece("mask", (0, 2.22, 0.08), (0, 2.5, 0.06), (0.26, 0.26), (0.25, 0.25), 6)
    head_piece("mask_lt", (0, 2.5, 0.06), (0, 2.64, 0.03), (0.25, 0.25), (0.2, 0.21), 6)       # calota clara
    head_piece("mask_lt", (0, 2.64, 0.03), (0, 2.72, 0.0), (0.2, 0.21), (0.1, 0.11), 6)
    head_piece("mask_lt", (0, 2.54, 0.16), (0, 2.5, 0.38), (0.25, 0.05), (0.2, 0.03), 4)       # pala da testa
    head_piece("mask", (0, 2.26, 0.2), (0, 2.14, 0.46), (0.18, 0.15), (0.12, 0.11), 6)        # focinho
    head_piece("filter", (0, 2.14, 0.42), (0, 2.08, 0.62), (0.12, 0.12), (0.15, 0.15), 8)     # filtro
    head_piece("metal_dk", (0, 2.08, 0.62), (0, 2.07, 0.65), (0.11, 0.11), (0.09, 0.09), 8)
    for s in (-1, 1):       # lentes hexagonais vermelhas
        head_piece("lens", (s * 0.13, 2.4, 0.24), (s * 0.17, 2.41, 0.4), (0.14, 0.14), (0.13, 0.13), 6)
        head_piece("metal_dk", (s * 0.25, 2.26, 0.02), (s * 0.27, 2.44, 0.0), (0.04, 0.12), (0.04, 0.1), 4)    # fivela da correia


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 2.0, LEAN * 0.6), (0.46, 0.38), (0.64, 0.47), sides=8)   # ombro > cintura, tronco curvado
    H.frustum("spine", "coat_lt", (0, 2.0, LEAN * 0.6), (0, 2.28, LEAN), (0.64, 0.47), (0.36, 0.3), sides=8)      # ombros um tom acima, caídos
    H.frustum("spine", "coat_lt", (0, 1.7, -0.36), (0, 2.14, -0.3), (0.4, 0.1), (0.46, 0.14), sides=6)            # corcova das costas
    H.frustum("spine", "lining", (0, 1.4, 0.3), (0, 2.1, 0.38), (0.2, 0.12), (0.22, 0.12), sides=4)         # peito aberto: forro vinho
    for s in (-1, 1):   # lapelas largas em vinho
        H.frustum("spine", "lapel", (s * 0.2, 1.42, 0.42), (s * 0.44, 2.2, 0.48), (0.13, 0.06), (0.26, 0.09), sides=4)
    # gola alta vinho só atrás e nos lados do pescoço: as lentes ficam contra a máscara, não contra o vinho
    H.frustum("spine", "lapel", (0, 2.08, -0.1), (0, 2.38, -0.12), (0.44, 0.3), (0.48, 0.34), sides=8)
    H.frustum("spine", "coat_dk", (0, 1.36, -0.4), (0, 2.02, -0.45), (0.07, 0.04), (0.07, 0.04), sides=4)   # costura das costas
    H.frustum("pelvis", "under", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.47, 0.39), (0.47, 0.39), sides=8)    # cinto
    H.frustum("pelvis", "brass", (0, WAIST - 0.1, 0.39), (0, WAIST + 0.06, 0.39), (0.11, 0.03), (0.11, 0.03), sides=4)   # fivela
    H.frustum("pelvis", "metal_dk", (-0.36, WAIST - 0.24, 0.26), (-0.36, WAIST + 0.02, 0.24), (0.12, 0.09), (0.13, 0.1), sides=4)   # coldre vazio


def skirt():
    """Saia do sobretudo com dobras: abertura da frente com o forro vinho, duas abas da frente e a racha de trás um tom
    abaixo; a barra acompanha as coxas."""
    H.soft(H.frustum("pelvis", "coat", (0, 0.4, 0), (0, WAIST - 0.04, 0), (0.66, 0.46), (0.47, 0.39), sides=8), hem)
    H.frustum("pelvis", "lining", (0, 0.42, 0.42), (0, WAIST - 0.06, 0.37), (0.2, 0.05), (0.1, 0.05), sides=4)   # forro na abertura da saia
    for x, z, w in ((-0.36, 0.38, 0.13), (0.36, 0.38, 0.13), (0.0, -0.44, 0.1)):
        fold = H.frustum("pelvis", "coat_dk", (x * 1.2, 0.38, z * 1.05), (x * 0.8, WAIST - 0.14, z * 0.86), (w, 0.05), (w * 0.5, 0.04), sides=4)
        H.soft(fold, hem)
    H.frustum("pelvis", "under", (0, 0.8, 0), (0, 1.1, 0), (0.4, 0.34), (0.44, 0.36), sides=8)
    # frasco reserva pendurado atrás do quadril esquerdo (a folha o mostra no cinto): laranja também visto de trás
    H.frustum("pelvis", "liquid", (0.5, 0.92, -0.34), (0.5, 1.12, -0.34), (0.15, 0.15), (0.2, 0.2), sides=6)
    H.frustum("pelvis", "liquid", (0.5, 1.12, -0.34), (0.5, 1.24, -0.34), (0.2, 0.2), (0.08, 0.08), sides=6)
    H.frustum("pelvis", "glass", (0.5, 1.24, -0.34), (0.5, 1.32, -0.34), (0.08, 0.08), (0.07, 0.07), sides=6)


def arm(s, side):
    """Braço de brutamontes, mas com menos da metade da largura do tronco: ombro em cunha colado ao tronco, braço que
    afina, cotovelo marcado, antebraço, punho da luva, mão fechada com polegar."""
    shoulder, elbow, wrist = Vector((s * SH_X, SH_Y - 0.05, LEAN * 0.6)), Vector(ELBOW[side]), Vector(WRIST[side])
    fwd = (wrist - elbow).normalized()
    H.frustum(f"arm.{side}", "coat_lt", (s * (SH_X - 0.16), SH_Y + 0.1, LEAN * 0.6), (s * (SH_X + 0.04), SH_Y - 0.16, LEAN * 0.6), (0.24, 0.3), (0.27, 0.29), sides=6)   # ombro
    H.frustum(f"arm.{side}", "coat", shoulder, elbow, (0.26, 0.27), (0.21, 0.22), sides=6)
    H.frustum(f"forearm.{side}", "coat", elbow - fwd * 0.1, elbow.lerp(wrist, 0.3), (0.21, 0.22), (0.23, 0.23), sides=6)       # cotovelo
    H.frustum(f"forearm.{side}", "coat", elbow.lerp(wrist, 0.25), elbow.lerp(wrist, 0.8), (0.22, 0.22), (0.18, 0.18), sides=6)
    H.frustum(f"forearm.{side}", "coat_dk", elbow.lerp(wrist, 0.68), elbow.lerp(wrist, 0.84), (0.2, 0.2), (0.2, 0.2), sides=6)     # punho da manga
    H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.8), wrist + fwd * 0.14, (0.17, 0.18), (0.2, 0.21), sides=6)          # mão
    H.frustum(f"forearm.{side}", "glove", wrist + fwd * 0.12, wrist + fwd * 0.26, (0.2, 0.21), (0.15, 0.16), sides=6)              # nós dos dedos


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "under", (x, KNEE - 0.02, KNEE_Z), (x, HIP + 0.04, 0), (0.25, 0.27), (0.3, 0.3), sides=6)
    H.frustum(f"shin.{side}", "under", (x, KNEE - 0.08, KNEE_Z + 0.03), (x, KNEE + 0.1, KNEE_Z + 0.05), (0.26, 0.26), (0.22, 0.22), sides=6)    # joelho
    H.frustum(f"shin.{side}", "under", (x, 0.3, 0), (x, KNEE, KNEE_Z), (0.2, 0.22), (0.25, 0.25), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.06, 0), (x, 0.42, 0), (0.25, 0.27), (0.21, 0.23), sides=6)
    H.frustum(f"shin.{side}", "metal_dk", (x, 0.38, 0), (x, 0.46, 0), (0.23, 0.25), (0.24, 0.26), sides=6)          # dobra do cano da bota
    H.frustum(f"foot.{side}", "boot", (x, 0.14, 0.0), (x, 0.11, 0.48), (0.25, 0.14), (0.19, 0.08), sides=5)         # biqueira em cunha
    H.frustum(f"foot.{side}", "sole", (x, 0.03, -0.2), (x, 0.03, 0.52), (0.26, 0.045), (0.2, 0.045), sides=6)


def revolver():
    """Na mão direita (antebraço R), nivelado e apontado à frente: cabo de madeira que sai por baixo do punho, armação
    escura, tambor gordo facetado e cano grosso em aço CLARO com massa de mira (o cano claro é o que lê na partida)."""
    x, y, z = WRIST["R"]
    H.frustum("forearm.R", "grip", (x, y - 0.34, z - 0.02), (x, y - 0.02, z + 0.12), (0.1, 0.11), (0.11, 0.13), sides=4)       # cabo
    H.frustum("forearm.R", "metal_dk", (x, y + 0.03, z + 0.02), (x, y + 0.05, z + 0.4), (0.13, 0.2), (0.12, 0.19), sides=4)     # armação
    H.frustum("forearm.R", "metal", (x, y + 0.05, z + 0.08), (x, y + 0.05, z + 0.36), (0.23, 0.23), (0.23, 0.23), sides=6)      # tambor
    H.frustum("forearm.R", "metal_lt", (x, y + 0.08, z + 0.36), (x, y + 0.08, z + 0.66), (0.17, 0.17), (0.15, 0.15), sides=6)   # cano curto e grosso, claro
    H.frustum("forearm.R", "metal_dk", (x, y + 0.08, z + 0.63), (x, y + 0.08, z + 0.66), (0.1, 0.1), (0.09, 0.09), sides=6)     # boca
    H.frustum("forearm.R", "metal_lt", (x, y + 0.22, z + 0.5), (x, y + 0.3, z + 0.62), (0.04, 0.05), (0.04, 0.03), sides=4)     # massa de mira
    H.frustum("forearm.R", "metal_dk", (x, y + 0.2, z - 0.06), (x, y + 0.34, z - 0.14), (0.05, 0.06), (0.04, 0.03), sides=4)    # cão
    H.frustum("forearm.R", "glove", (x + 0.2, y + 0.06, z - 0.02), (x + 0.2, y + 0.1, z + 0.16), (0.06, 0.08), (0.05, 0.06), sides=4)   # polegar


def flask():
    """Na palma da mão esquerda, erguido à frente: maior que o antigo, líquido laranja vivo em dois tons (o acento no
    alto), gargalo de vidro e rolha."""
    x, y, z = WRIST["L"]
    y += 0.16
    z += 0.1
    H.frustum("forearm.L", "liquid", (x, y - 0.04, z), (x, y + 0.14, z), (0.24, 0.24), (0.35, 0.35), sides=8)
    H.frustum("forearm.L", "liquid", (x, y + 0.14, z), (x, y + 0.3, z), (0.35, 0.35), (0.33, 0.33), sides=8)
    H.frustum("forearm.L", "liquid_lt", (x, y + 0.3, z), (x, y + 0.46, z), (0.33, 0.33), (0.13, 0.13), sides=8)     # ombro do frasco, mais claro
    H.frustum("forearm.L", "glass", (x, y + 0.46, z), (x, y + 0.56, z), (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "metal_dk", (x, y + 0.56, z), (x, y + 0.62, z), (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "glove", (x - 0.24, y - 0.02, z + 0.04), (x - 0.3, y + 0.16, z + 0.06), (0.06, 0.08), (0.05, 0.06), sides=4)   # polegar


def make():
    head()
    torso()
    skirt()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    revolver()
    flask()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, LEAN), (0, TOP, LEAN))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, LEAN * 0.6), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


# só a direita atira (do pulso à boca do revólver); o frasco da esquerda não é arma
H.build("n005", "biped", PALETTE, make, joints(), hand="R:0,0.66,0.08")
