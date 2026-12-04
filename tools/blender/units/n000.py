"""Infernal (n000): medido em artifacts/model-sheets/refs/n000/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n000.py -- <out.glb>

Escória do alto-forno que anda (pedido 2026-12-04, só cor): corpo de escória preta, fendas de fogo laranja e algumas
verdes, como se o fogo falhasse de laranja para verde; ombros em bola com espigões de osso-creme 2x, punhos enormes à frente dos joelhos (papel brute).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # escória preta com topo um tom acima (facetas legíveis, nunca 0x000000), fendas de fogo laranja e o
    # "glitch" verde em algumas (ombro esquerdo, faixa do peito, pulso direito); espigões de escória esfriada
    "stone": 0x2C2724, "stone_lt": 0x433B35, "stone_dk": 0x1C1918, "glow": 0xFF7A1A, "glitch": 0x8CFF2A,
    "spike": 0x6E5E52, "eye": 0xFFC23A, "bone": 0x3A332E,
}

LEG_X, HIP, KNEE, ANKLE = 0.36, 1.0, 0.52, 0.2
# pose do papel brute (idle_brute / walk_brute): ombros largos, cotovelo à frente, punhos pendendo à frente dos joelhos
# (o clipe inclina o tronco 16 graus em torno da cintura: os punhos ficam altos e bem à frente aqui)
SHOULDER, ELBOW, WRIST, FIST = (0.8, 2.2, 0.05), (0.96, 1.62, 0.3), (0.93, 1.08, 0.72), (0.93, 0.72, 0.92)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def spike(bone, a, b, r=0.1):
    H.frustum(bone, "spike", a, b, (r, r), (0.015, 0.015), sides=4)


def head():
    H.frustum("head", "bone", (0, 2.18, 0.1), (0, 2.5, 0.12), (0.22, 0.22), (0.27, 0.25), sides=8)       # crânio
    H.frustum("head", "glow", (0, 2.5, 0.12), (0, 2.62, 0.1), (0.27, 0.25), (0.2, 0.19), sides=8)        # fenda em volta do topo
    H.frustum("head", "stone_lt", (0, 2.62, 0.1), (0, 2.72, 0.1), (0.17, 0.16), (0.1, 0.09), sides=8)
    H.frustum("head", "stone_dk", (0, 2.2, 0.3), (0, 2.34, 0.34), (0.14, 0.06), (0.16, 0.07), sides=4)    # boca
    H.frustum("head", "bone", (0, 2.1, 0.3), (0, 2.26, 0.34), (0.15, 0.1), (0.18, 0.12), sides=6)        # mandíbula
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.11, 2.42, 0.34), (0.13, 0.08, 0.05))


def torso():
    H.frustum("spine", "stone", (0, 1.62, 0), (0, 2.0, 0), (0.4, 0.34), (0.58, 0.4), sides=8)
    H.frustum("spine", "stone", (0, 2.0, 0), (0, 2.3, 0), (0.58, 0.4), (0.4, 0.3), sides=8)
    H.frustum("spine", "stone_lt", (0, 1.85, 0.3), (0, 2.1, 0.32), (0.4, 0.12), (0.46, 0.1), sides=6)    # peitoral
    H.frustum("pelvis", "stone_dk", (0, 0.9, 0), (0, 1.66, 0), (0.46, 0.34), (0.42, 0.34), sides=8)
    H.frustum("pelvis", "stone", (0, 1.2, 0.0), (0, 1.62, 0.0), (0.4, 0.38), (0.4, 0.36), sides=8)
    H.frustum("spine", "glow", (0, 1.72, 0.37), (0, 2.12, 0.38), (0.07, 0.03), (0.14, 0.03), sides=4)      # fendas no peito
    H.frustum("spine", "glitch", (-0.36, 1.7, 0.34), (0.36, 1.7, 0.34), (0.07, 0.03), (0.07, 0.03), sides=4)
    H.frustum("pelvis", "glow", (0, 1.3, 0.36), (0, 1.6, 0.36), (0.06, 0.03), (0.08, 0.03), sides=4)


def shoulder_arm(s, side):
    b = f"arm.{side}"
    sh, el = mirror(SHOULDER, s), mirror(ELBOW, s)
    H.frustum(b, "stone_dk", (s * 0.6, 2.1, 0), (s * 0.82, 2.2, 0), (0.3, 0.3), (0.3, 0.3), sides=8)    # base do ombro
    H.frustum(b, "stone", (s * 0.8, 1.96, 0), (s * 0.84, 2.25, 0), (0.26, 0.26), (0.47, 0.45), sides=8)      # bola
    H.frustum(b, "stone_lt", (s * 0.84, 2.25, 0), (s * 0.84, 2.34, 0), (0.47, 0.45), (0.44, 0.42), sides=8)
    H.frustum(b, "glitch" if s > 0 else "glow", (s * 0.84, 2.34, 0), (s * 0.83, 2.5, 0), (0.44, 0.42), (0.31, 0.3), sides=8)   # fenda no topo do ombro
    H.frustum(b, "stone_lt", (s * 0.83, 2.5, 0), (s * 0.83, 2.58, 0), (0.29, 0.28), (0.22, 0.21), sides=8)
    spike(b, (s * 0.86, 2.5, 0), (s * 1.28, 3.0, -0.1), 0.22)                # espigões 2x em osso-creme
    spike(b, (s * 1.02, 2.2, 0.18), (s * 1.46, 2.38, 0.5), 0.18)
    PP.limb(b, "stone_dk", sh, el, (0.27, 0.27), (0.22, 0.22))                                               # braço
    H.frustum(b, "glow", (el[0], el[1] + 0.2, el[2] - 0.07), (el[0], el[1] + 0.06, el[2] - 0.02), (0.27, 0.27), (0.27, 0.27), sides=6)


def forearm_fist(s, side):
    b = f"forearm.{side}"
    el, wr, fi = (Vector(mirror(p, s)) for p in (ELBOW, WRIST, FIST))
    H.frustum(b, "stone", el, wr, (0.28, 0.28), (0.36, 0.33), sides=6)
    H.frustum(b, "stone_lt", el.lerp(wr, 0.55), wr, (0.34, 0.33), (0.38, 0.35), sides=6)
    H.frustum(b, "glow" if s > 0 else "glitch", wr, wr.lerp(fi, 0.3), (0.4, 0.37), (0.4, 0.37), sides=6)     # fenda do pulso
    H.frustum(b, "stone", wr.lerp(fi, 0.3), fi, (0.34, 0.32), (0.42, 0.36), sides=6)                         # punho
    H.frustum(b, "stone_dk", fi, fi + Vector((0, -0.24, 0.1)), (0.42, 0.36), (0.32, 0.28), sides=6)
    H.box(b, "stone_lt", (fi.x, fi.y - 0.1, fi.z + 0.3), (0.62, 0.16, 0.1))                                # fileira dos nós dos dedos
    H.frustum(b, "stone_lt", fi + Vector((-s * 0.38, 0.12, 0.0)), fi + Vector((-s * 0.33, -0.2, 0.2)),
              (0.13, 0.14), (0.08, 0.08), sides=4)                                                           # polegar por dentro
    mid = el.lerp(wr, 0.5)
    spike(b, mid + Vector((s * 0.26, 0.04, 0)), mid + Vector((s * 0.62, 0.3, -0.05)), 0.16)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "stone_dk", (x, KNEE, 0), (x, HIP + 0.06, 0), (0.24, 0.26), (0.3, 0.3), sides=6)
        H.frustum(f"shin.{side}", "stone_dk", (x, 0.3, 0), (x, KNEE + 0.02, 0), (0.24, 0.26), (0.28, 0.28), sides=6)
        H.frustum(f"shin.{side}", "stone", (x, 0.04, 0), (x, 0.32, 0), (0.28, 0.28), (0.24, 0.24), sides=6)
        H.frustum(f"foot.{side}", "stone", (x, 0.12, -0.1), (x, 0.1, 0.46), (0.3, 0.12), (0.28, 0.09), sides=6)
        H.frustum(f"foot.{side}", "stone_dk", (x, 0.02, -0.12), (x, 0.03, 0.5), (0.3, 0.04), (0.3, 0.04), sides=6)
        H.frustum(f"foot.{side}", "stone_lt", (x, 0.12, 0.28), (x, 0.06, 0.58), (0.27, 0.1), (0.17, 0.03), sides=4)   # biqueira em cunha
        PP.cap(f"shin.{side}", "stone", (x, KNEE + 0.04, 0.2), 0.17)                                         # joelho


def make():
    head()
    torso()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        shoulder_arm(s, side)
        forearm_fist(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.5, 0)), "spine": ((0, 1.5, 0), (0, 2.2, 0)), "head": ((0, 2.2, 0), (0, 2.7, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.08, 0.5))
    return out


H.build("n000", "biped", PALETTE, make, joints())
