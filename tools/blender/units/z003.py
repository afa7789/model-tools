"""Flamegunner Sergeant (z003): medido em artifacts/model-sheets/refs/z003/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/z003.py -- <out.glb>

Sargento: o mesmo orc do z002, mas o topo e CLARO (capacete cor de osso, gola alta e ombreiras de aco claro sobre
tunica petroleo) e o capacete leva a crista de cinco espigoes dourados em leque, sem chifres. Pose do papel fwd
(idle_fwd / walk_fwd): lanca-chamas de DOIS canos nivelado a frente nas duas maos, botijao atras da mao direita
(nada de tanque nas costas), duas chamas-piloto.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "skin": 0x6E9A4A, "skin_dk": 0x56803A, "tusk": 0xF0E6B8, "shade": 0x3A2A2E, "gold": 0xF2C230, "plate_lt": 0xCDD0D2,
    "bone": 0xE4DFCB, "bone_dk": 0xB9B39C, "tunic": 0x3C5861, "tunic_dk": 0x30474F, "plate": 0xA7ACB3, "apron": 0x6A452E,
    "strap": 0x45301F, "pants": 0x36373D, "boot": 0x3F2E2C, "sole": 0x2E2A2C, "brass": 0xC8A050, "hole": 0x4A3622,
    "steel": 0x8A8D92, "steel_dk": 0x5A5C60, "tank": 0xA9AEB4, "flame": 0xFF7A1A, "flame_lt": 0xFFE04A,
    "gren": 0x5E2E86, "gren_lt": 0xD07CFF,         # a granada da skill: violeta arcano (o estilo do A09D no jogo)
}

HIP_X, KNEE_X, ANK_X = 0.33, 0.38, 0.4
HIP, KNEE, ANKLE = 1.05, 0.58, 0.16
WAIST, NECK, TOP = 1.3, 2.05, 2.72
SH = (0.62, 2.0, -0.05)
# pose do papel: o lanca-chamas nivelado a frente; a mao direita (atras) leva o punho, a esquerda (a frente) o cano
BUTT, TIP = Vector((-0.36, 1.32, -0.6)), Vector((0.0, 1.24, 1.45))
ELBOW = {"L": (0.64, 1.46, 0.24), "R": (-0.74, 1.5, -0.36)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.56) + Vector((0.1, 0.06, 0))), "R": tuple(BUTT.lerp(TIP, 0.25) + Vector((-0.1, 0.05, 0)))}
SIDES = ((1, "L"), (-1, "R"))


def at(t):
    return BUTT.lerp(TIP, t)


def crest():
    """A coroa do sargento: cinco espigoes dourados grossos em leque (2x), da testa a nuca; sem chifres."""
    for z in (-0.26, -0.13, 0.0, 0.13, 0.26):
        H.frustum("head", "gold", (0, 2.58, z), (0, 3.0 - abs(z) * 0.7, z * 2.5), (0.1, 0.1), (0.02, 0.02), sides=4)
    H.frustum("head", "gold", (0, 2.6, -0.3), (0, 2.6, 0.3), (0.09, 0.07), (0.09, 0.07), sides=4)        # base da crista


def head():
    H.frustum("head", "skin", (0, 2.02, 0.0), (0, 2.42, 0.04), (0.22, 0.22), (0.25, 0.24), sides=6)       # rosto largo
    H.frustum("head", "skin_dk", (0, 2.2, 0.2), (0, 2.28, 0.3), (0.07, 0.05), (0.05, 0.04), sides=4)      # nariz
    for s in (-1, 1):
        H.frustum("head", "tusk", (s * 0.1, 2.1, 0.2), (s * 0.1, 2.24, 0.24), (0.03, 0.025), (0.012, 0.01), sides=4)
        H.frustum("head", "skin", (s * 0.22, 2.28, 0.0), (s * 0.36, 2.4, -0.02), (0.07, 0.05), (0.02, 0.02), sides=4)
    H.box("head", "shade", (0, 2.4, 0.2), (0.46, 0.1, 0.08))                                              # sombra dos olhos
    H.frustum("head", "bone_dk", (0, 2.42, 0), (0, 2.5, 0), (0.48, 0.46), (0.4, 0.38), sides=8)        # aba
    H.frustum("head", "bone", (0, 2.5, 0), (0, 2.64, 0), (0.34, 0.33), (0.27, 0.26), sides=8)       # copa cor de osso
    H.frustum("head", "bone", (0, 2.64, 0), (0, 2.72, 0), (0.27, 0.26), (0.12, 0.12), sides=8)      # topo claro
    crest()


def torso():
    H.frustum("spine", "tunic", (0, WAIST - 0.05, 0), (0, 1.95, 0), (0.46, 0.36), (0.58, 0.4), sides=8)
    H.frustum("spine", "tunic", (0, 1.95, 0), (0, 2.14, 0), (0.55, 0.36), (0.3, 0.26), sides=8)
    H.frustum("spine", "plate", (0, 1.42, 0.02), (0, 1.98, 0.04), (0.47, 0.4), (0.56, 0.42), sides=8)           # peitoral
    H.frustum("spine", "plate_lt", (0, 1.98, 0), (0, 2.24, 0), (0.36, 0.33), (0.42, 0.38), sides=8)               # gola alta
    H.frustum("pelvis", "apron", (0, 0.66, 0.4), (0, 1.3, 0.36), (0.36, 0.05), (0.34, 0.05), sides=4)
    for s in (-1, 1):       # alcas do avental e x das costas
        H.frustum("spine", "strap", (s * 0.22, 2.1, 0.28), (s * 0.22, 1.9, 0.33), (0.045, 0.03), (0.05, 0.03), sides=4)
        H.frustum("spine", "strap", (s * 0.34, 2.05, -0.36), (-s * 0.3, 1.4, -0.4), (0.07, 0.03), (0.07, 0.03), sides=4)
    H.frustum("pelvis", "strap", (0, WAIST - 0.12, 0), (0, WAIST + 0.04, 0), (0.46, 0.38), (0.46, 0.38), sides=8)   # cinto
    H.box("pelvis", "brass", (0, WAIST - 0.04, 0.4), (0.2, 0.17, 0.04))
    H.frustum("pelvis", "pants", (0, 0.8, 0), (0, 1.15, 0), (0.4, 0.32), (0.44, 0.36), sides=8)


def leg(s, side):
    H.frustum(f"thigh.{side}", "pants", (s * KNEE_X, KNEE + 0.04, 0.02), (s * HIP_X, HIP + 0.06, 0), (0.22, 0.24), (0.29, 0.3), sides=6)
    H.frustum(f"shin.{side}", "strap", (s * ANK_X, ANKLE, 0), (s * KNEE_X, KNEE + 0.02, 0.02), (0.2, 0.2), (0.22, 0.22), sides=6)
    H.frustum(f"shin.{side}", "plate", (s * ANK_X, 0.2, 0.15), (s * KNEE_X, 0.62, 0.17), (0.17, 0.07), (0.2, 0.07), sides=4)    # greva
    H.frustum(f"shin.{side}", "boot", (s * ANK_X, 0.1, 0), (s * ANK_X, 0.36, 0), (0.2, 0.21), (0.24, 0.24), sides=6)         # bota, boca larga
    H.frustum(f"foot.{side}", "boot", (s * ANK_X, 0.03, -0.05), (s * ANK_X, ANKLE + 0.04, -0.05), (0.2, 0.22), (0.19, 0.2), sides=6)
    H.frustum(f"foot.{side}", "boot", (s * ANK_X, 0.11, -0.02), (s * ANK_X, 0.07, 0.34), (0.2, 0.14), (0.18, 0.08), sides=4)
    H.frustum(f"foot.{side}", "sole", (s * ANK_X, 0.02, -0.26), (s * ANK_X, 0.02, 0.34), (0.21, 0.02), (0.19, 0.02), sides=4)


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum("spine", "plate_lt", (s * 0.34, 2.2, -0.03), (s * 0.9, 1.82, -0.03), (0.2, 0.33), (0.2, 0.31), sides=6)      # ombreira em cunha
    H.frustum("spine", "gold", (s * 0.86, 1.86, -0.03), (s * 0.94, 1.78, -0.03), (0.2, 0.33), (0.18, 0.31), sides=6)
    grip = wrist + Vector((s * 0.11, -0.06, 0))                                             # a mão fecha no flanco do cano
    PP.limb(a, "tunic", (s * SH[0], SH[1] - 0.05, SH[2]), tuple(elbow), (0.19, 0.2), (0.15, 0.16))      # braço fino de goblin
    PP.cap(f, "tunic", tuple(elbow), 0.15, front=(s * 0.5, 0, -0.85))                                  # cotovelo
    PP.limb(f, "tunic_dk", tuple(elbow), tuple(elbow.lerp(grip, 0.7)), (0.16, 0.17), (0.14, 0.15))
    H.frustum(f, "skin", elbow.lerp(grip, 0.66), elbow.lerp(grip, 0.92), (0.13, 0.14), (0.12, 0.13), sides=6)     # pulso
    PP.fist(f, "skin", tuple(grip), tuple(TIP - BUTT), 0.16, knuckles=(s, 0, 0))                         # punho fechado no cano


def flamethrower():
    """Nivelado a frente, no antebraco R (a mao de tras): botijao de contrapeso, cano, camisa furada, sino, chama-piloto."""
    f = "forearm.R"
    H.frustum(f, "tank", at(0.0), at(0.2), (0.2, 0.2), (0.22, 0.22), sides=8)             # botijao atras da mao
    H.frustum(f, "steel_dk", at(-0.04), at(0.0), (0.12, 0.12), (0.2, 0.2), sides=8)
    H.frustum(f, "steel_dk", at(0.2), at(0.24), (0.23, 0.23), (0.17, 0.17), sides=8)
    H.frustum(f, "brass", at(0.24), at(0.56), (0.2, 0.27), (0.2, 0.27), sides=8)          # caixa de latao furada
    for t in (0.32, 0.46):
        H.box(f, "hole", tuple(at(t) + Vector((0, 0.25, 0))), (0.16, 0.06, 0.12))
    for dy in (-0.15, 0.15):                # dois canos empilhados, cada um com a sua chama-piloto
        up = Vector((0, dy, 0))
        H.frustum(f, "brass", at(0.56) + up, at(0.84) + up, (0.14, 0.14), (0.14, 0.14), sides=6)
        H.frustum(f, "steel_dk", at(0.84) + up, at(0.92) + up, (0.13, 0.13), (0.2, 0.17), sides=6)
        H.frustum(f, "flame", at(0.92) + up, at(1.14) + up * 1.6, (0.17, 0.15), (0.03, 0.03), sides=6)
    H.frustum(f, "flame_lt", at(0.93), at(1.08), (0.1, 0.22), (0.03, 0.05), sides=4)


# a granada da skill (Mindscrambler Grenade): osso proprio no punho esquerdo, escondida DENTRO do punho fechado no cano
# (escala 1) em todo clipe; no spell (lob) a mao esquerda larga o cano, a granada cresce na palma enquanto o braco
# arma por cima do ombro, some no contato (o jogo solta o projetil do conjurador) e volta escondida no fim
GRENADE = tuple(Vector(WRIST["L"]) + Vector((0.11, -0.06, 0)))
SHOWN, GONE = 1.9, 0.001


def grenade():
    g = Vector(GRENADE)
    H.frustum("grenade", "gren", g - Vector((0, 0.08, 0)), g + Vector((0, 0.08, 0)), (0.09, 0.09), (0.09, 0.09), sides=8)
    H.frustum("grenade", "gren_lt", g - Vector((0, 0.025, 0)), g + Vector((0, 0.025, 0)), (0.095, 0.095), (0.095, 0.095), sides=8)
    H.frustum("grenade", "brass", g + Vector((0, 0.07, 0)), g + Vector((0, 0.1, 0)), (0.045, 0.045), (0.035, 0.035), sides=6)


def make():
    head()
    torso()
    for s, side in SIDES:
        leg(s, side)
        arm(s, side)
    flamethrower()
    grenade()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in SIDES:
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, 0.02))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0.02), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.4))
    return out


def lobbed(arm):
    """A granada do spell: cresce na mao que arma (metade do caminho ate o contato), fica ate o quadro antes do
    contato, some nele e volta escondida no punho no ultimo quadro. Os outros clipes nao a tocam (escala 1, no punho)."""
    import bpy
    act = bpy.data.actions["spell"]
    first, last = (int(round(f)) for f in act.frame_range)
    hit = int(act["contact"])
    pb = arm.pose.bones["grenade"]
    arm.animation_data.action = act
    for frame, size in ((first, 1.0), (first + (hit - first) // 2, SHOWN), (hit - 1, SHOWN), (hit, GONE),
                        (last - 1, GONE), (last, 1.0)):
        pb.scale = (size, size, size)
        pb.keyframe_insert("scale", frame=frame)
    pb.scale = (1.0, 1.0, 1.0)
    arm.animation_data.action = None


H.build("z003", "biped", PALETTE, make, joints(), hand="R:-0.36,1.54,-0.11",
        extras=[("grenade", "forearm.L", GRENADE, tuple(Vector(GRENADE) + Vector((0, 0.3, 0))))], keyed=lobbed)
