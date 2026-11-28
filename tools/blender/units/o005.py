"""Axemaster (o005): lime orc in horned helm, steel pauldrons and bandolier, axe in the right hand, black
gold-edged shield on a pole in the left; measured on artifacts/model-sheets/refs/o005/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/o005.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # três matizes: pele lima, couro ferrugem, aço (sem o preto do escudo nem o laranja vivo do tronco)
    "skin": 0xBFD21C, "skin_dk": 0x9FB018, "helm": 0x8E9298, "helm_lt": 0xBEC2C8, "gold": 0xFFB41E, "horn": 0xF0DDB8,
    "mask": 0x5A2A28, "eye": 0xFFE040, "leather": 0x7A4A28, "leather_lt": 0x9A5E34, "strap": 0x4A3228, "kilt": 0x8A4426,
    "wood": 0x6A4028, "axe": 0x9498A4, "edge": 0xE4E6EA, "wrap": 0x4A3228, "brass": 0xB88A3A, "face": 0xB4683A,
    "axe_dk": 0x666A78, "socket": 0x474854,
}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.52, 0.14, 0.33
WAIST, NECK, TOP = 1.3, 2.0, 2.78
SH_X, SH_Y = 0.78, 2.0
# pose do papel (idle_shield / walk_shield): escudo redondo à frente do corpo no braço esquerdo; o machado de duas
# lâminas na mão direita, inclinado para a frente ao lado do escudo, com a cabeça por cima dele
ELBOW = {"L": (1.0, 1.55, 0.25), "R": (-1.05, 1.5, -0.15)}
WRIST = {"L": (0.62, 1.6, 0.8), "R": (-0.85, 1.18, 0.35)}
HAFT = Vector((-0.05, 0.7, 0.68)).normalized()
SKIRT_MID = 0.85


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    """Elmo de aço em três planos (aba, copa, calota clara) com a crista dourada assentada nele como uma quilha, da
    testa à nuca; máscara de focinho, chifres creme."""
    H.frustum("head", "skin", (0, 2.05, 0.05), (0, 2.3, 0.1), (0.22, 0.22), (0.28, 0.28), sides=6)
    H.frustum("head", "helm", (0, 2.28, 0.08), (0, 2.44, 0.08), (0.37, 0.38), (0.33, 0.34), sides=8)      # aba
    H.frustum("head", "helm", (0, 2.44, 0.08), (0, 2.62, 0.07), (0.33, 0.34), (0.25, 0.27), sides=8)      # copa
    H.frustum("head", "helm_lt", (0, 2.62, 0.07), (0, 2.76, 0.06), (0.25, 0.27), (0.1, 0.12), sides=8)    # calota clara
    # crista dourada: quilha larga que acompanha a curva do elmo (o acento no alto, lê de cima e dos dois lados)
    H.chain("head", "gold", [(0, 2.36, 0.44), (0, 2.6, 0.32), (0, 2.78, 0.08), (0, 2.68, -0.18), (0, 2.44, -0.32)],
            [(0.1, 0.07), (0.13, 0.09), (0.13, 0.1), (0.12, 0.09), (0.08, 0.06)], sides=4)
    H.frustum("head", "mask", (0, 2.28, 0.28), (0, 2.1, 0.5), (0.2, 0.17), (0.14, 0.12), sides=6)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.1, 2.35, 0.42), (s * 0.13, 2.41, 0.42), (0.06, 0.03), (0.04, 0.02), sides=4)
        H.chain("head", "horn", [(s * 0.3, 2.52, 0.06), (s * 0.5, 2.64, 0.06), (s * 0.56, 2.92, 0.06)],
                [(0.09, 0.09), (0.07, 0.07), (0.012, 0.012)], sides=6)
        H.chain("head", "horn", [(s * 0.16, 2.14, 0.46), (s * 0.3, 2.18, 0.64), (s * 0.3, 2.4, 0.7)],
                [(0.07, 0.07), (0.05, 0.05), (0.012, 0.012)], sides=4)


def torso():
    H.frustum("spine", "leather", (0, WAIST - 0.05, 0), (0, 1.85, 0.02), (0.4, 0.44), (0.74, 0.6), sides=8)
    H.frustum("spine", "leather_lt", (0, 1.85, 0.02), (0, 2.24, 0.06), (0.74, 0.6), (0.36, 0.36), sides=8)
    H.frustum("spine", "strap", (0.4, 2.1, 0.62), (-0.3, 1.4, 0.6), (0.11, 0.06), (0.1, 0.05), sides=4)      # bandoleira
    for t in (0.3, 0.62):       # duas bolsas grandes na bandoleira
        x, y = 0.4 - 0.7 * t, 2.1 - 0.7 * t
        H.frustum("spine", "leather_lt" if t < 0.5 else "brass", (x, y - 0.13, 0.64), (x, y + 0.1, 0.66), (0.13, 0.09), (0.11, 0.06), sides=4)
    for s in (-1, 1):           # X de correias nas costas
        H.frustum("spine", "strap", (s * 0.42, 2.1, -0.6), (-s * 0.4, 1.4, -0.56), (0.11, 0.06), (0.1, 0.05), sides=4)
    H.frustum("pelvis", "brass", (0, WAIST - 0.02, 0), (0, WAIST + 0.14, 0), (0.46, 0.5), (0.43, 0.47), sides=8)
    H.frustum("pelvis", "helm_lt", (0, WAIST - 0.06, 0.48), (0, WAIST + 0.18, 0.5), (0.13, 0.05), (0.17, 0.04), sides=6)   # fivela
    H.frustum("pelvis", "skin_dk", (0, 0.9, 0), (0, WAIST, 0), (0.44, 0.48), (0.46, 0.5), sides=8)
    kilt = H.frustum("pelvis", "kilt", (0, 0.55, 0), (0, WAIST - 0.02, 0), (0.68, 0.6), (0.47, 0.5), sides=8)
    H.soft(kilt, hem)
    for z in (0.57, -0.57):     # abas de couro à frente e atrás: o saiote em painéis
        flap = H.frustum("pelvis", "leather", (0, 0.46, z * 1.08), (0, WAIST - 0.04, z * 0.9), (0.17, 0.04), (0.26, 0.05), sides=4)
        H.soft(flap, hem)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0), (s * 0.27, HIP - 0.06, 0), (0.27, 0.29), (0.24, 0.32), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (x, KNEE - 0.1, 0), (x, KNEE + 0.04, 0), (0.32, 0.32), (0.3, 0.3), sides=6)
    H.frustum(f"shin.{side}", "skin", (x, ANKLE - 0.02, 0), (x, KNEE - 0.1, 0), (0.3, 0.3), (0.36, 0.36), sides=6)
    H.frustum(f"foot.{side}", "wrap", (x, 0.14, -0.06), (x, 0.09, 0.46), (0.34, 0.26), (0.3, 0.12), sides=6)
    H.frustum(f"foot.{side}", "wrap", (x, 0.03, -0.2), (x, 0.03, 0.44), (0.34, 0.04), (0.3, 0.04), sides=4)


def arm(s, side):
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(f"arm.{side}", "skin", (s * 0.68, 2.08, 0.0), (s * 0.96, 1.78, 0.02), (0.24, 0.26), (0.32, 0.32), sides=6)
    H.frustum(f"arm.{side}", "skin_dk", (s * 0.96, 1.8, 0.02), elbow, (0.32, 0.32), (0.26, 0.26), sides=6)
    # ombreira de aço em duas lâminas em cunha: a de cima clara e fina junto ao pescoço, a de baixo em bico para fora
    H.frustum(f"arm.{side}", "helm_lt", (s * 0.4, 2.3, 0.0), (s * 0.9, 2.14, 0.0), (0.05, 0.24), (0.13, 0.4), sides=6)
    H.frustum(f"arm.{side}", "helm", (s * 0.74, 2.16, 0.0), (s * 1.24, 1.82, 0.0), (0.17, 0.4), (0.04, 0.2), sides=6)
    H.frustum(f"forearm.{side}", "leather", elbow, elbow.lerp(wrist, 0.68), (0.31, 0.31), (0.27, 0.27), sides=6)           # braçadeira de couro
    H.frustum(f"forearm.{side}", "skin", elbow.lerp(wrist, 0.66), wrist, (0.25, 0.25), (0.2, 0.2), sides=6)                # punho


def fist(side, grip, along, tone="skin_dk"):
    """Mão fechada em volta do cabo (ou da alça): a palma em cunha ao longo do cabo e o polegar atravessado por cima."""
    across = along.cross(Vector((0, 1, 0)))
    across = across.normalized() if across.length > 0.2 else Vector((1, 0, 0))
    H.frustum(f"forearm.{side}", tone, grip - along * 0.19, grip + along * 0.19, (0.21, 0.23), (0.24, 0.25), sides=6)
    front = along.cross(across).normalized()
    H.frustum(f"forearm.{side}", "skin", grip + along * 0.22 - across * 0.2 + front * 0.14, grip + along * 0.3 + across * 0.2 + front * 0.14,
              (0.09, 0.1), (0.06, 0.07), sides=4)


def blade(centre, out):
    """Uma lâmina em crescente: pescoço estreito e escuro junto ao olho, corpo que abre, fio claro em arco."""
    neck0, neck1 = centre + out * 0.14 - HAFT * 0.17, centre + out * 0.14 + HAFT * 0.17
    mid0, mid1 = centre + out * 0.42 - HAFT * 0.46, centre + out * 0.42 + HAFT * 0.46
    far0, far1 = centre + out * 0.62 - HAFT * 0.72, centre + out * 0.62 + HAFT * 0.72
    H.panel("forearm.R", "axe_dk", [neck0, neck1, mid1, mid0], thickness=0.17)
    H.panel("forearm.R", "axe", [mid0, mid1, far1, far0], thickness=0.14)
    H.panel("forearm.R", "edge", [far0, far1, centre + out * 0.73 + HAFT * 0.5, centre + out * 0.8, centre + out * 0.73 - HAFT * 0.5], thickness=0.1)


def axe():
    """Machado de duas lâminas 1,6x: cabo grosso à vista de ponta a ponta, olho escuro no meio, duas lâminas em
    crescente com o fio claro (escuro no centro, claro nas pontas: lê como duas lâminas dos dois lados), empunhado
    no punho direito, inclinado para a frente e para fora, longe do elmo."""
    grip = Vector(WRIST["R"])
    butt, centre, top = grip - HAFT * 0.75, grip + HAFT * 1.15, grip + HAFT * 1.68
    H.frustum("forearm.R", "wood", butt, top, (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "socket", centre - HAFT * 0.3, centre + HAFT * 0.3, (0.2, 0.2), (0.17, 0.17), sides=6)     # olho do machado
    H.frustum("forearm.R", "gold", top - HAFT * 0.06, top + HAFT * 0.14, (0.13, 0.13), (0.03, 0.03), sides=6)
    H.frustum("forearm.R", "brass", butt - HAFT * 0.08, butt + HAFT * 0.1, (0.1, 0.1), (0.15, 0.15), sides=6)           # pomo
    side = (Vector((1, 0, 0)) - HAFT * HAFT.x).normalized()
    for s in (-1, 1):
        blade(centre, side * s)
    fist("R", grip, HAFT)
    fist("L", Vector(WRIST["L"]) + Vector((0, 0, 0.04)), Vector((1, 0, 0)))


def shield():
    """Escudo redondo de couro ferrugem com aro e umbo de aço, à frente do corpo no antebraço esquerdo, deitado para
    trás (a face olha para a frente e para cima: a câmera de partida a vê de perfil também)."""
    c, n = Vector((0.5, 1.62, 1.0)), Vector((0.2, 0.72, 0.66)).normalized()
    H.frustum("forearm.L", "socket", c - n * 0.1, c + n * 0.02, (0.63, 0.67), (0.67, 0.71), sides=10)        # aro
    H.frustum("forearm.L", "face", c + n * 0.02, c + n * 0.12, (0.56, 0.6), (0.46, 0.5), sides=10)
    H.frustum("forearm.L", "horn", c + n * 0.12, c + n * 0.34, (0.3, 0.3), (0.1, 0.1), sides=6)     # umbo


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    axe()
    shield()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _warcry(f, first, last, _hit):
    """Grito de guerra (spell): ergue o machado de duas laminas bem alto a frente-direita (longe do elmo) enquanto o
    escudo redondo firma a frente-esquerda, sem nunca cruzar escudo com machado."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-12, 10, 0), "head": sc(-14, -8, 0),
        "arm.R": sc(-56, -14, -22), "forearm.R": sc(-10, 0, -6),
        "arm.L": sc(-18, 12, 16), "forearm.L": sc(-10, 6, 4),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_warcry, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})


H.build("o005", "biped", PALETTE, make, joints(), hand="L:still;R", own_arm=True, faced=True, keyed=animate)
