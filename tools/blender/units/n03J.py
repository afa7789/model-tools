"""Ironpaw Guardian (n03J): medido em artifacts/model-sheets/refs/n03J/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n03J.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "fur": 0xDDE1EC, "fur_dk": 0xC3C8D6, "patch": 0x3C4458, "ear": 0x4A5368, "navy": 0x4A5368, "navy_dk": 0x3A4256,
    "maroon": 0x6E2A58, "maroon_lt": 0x8A3A70, "brass": 0xF2B62A, "pauld": 0xE0A83A, "rim": 0x6B6560, "glove": 0x4E453F, "glove_lt": 0x5E534B,
    "boot": 0x2B2523, "sole": 0x2A2424, "pole": 0x9A7A52, "pole_dk": 0x5E4A3A, "paddle": 0xE9DDBE, "cream": 0xE7D2A0, "red": 0x8A3A70,
    "nose": 0x34343C, "eye": 0xF2F2F2,
}

HIP, WAIST, NECK, TOP = 0.85, 1.4, 2.12, 2.72
KNEE, ANKLE, LEG_X = 0.55, 0.17, 0.39
SH_X, SH_Y = 0.68, 2.02
# papel fwd (idle_fwd / walk_fwd): pá de mosto nas duas mãos, cabo atrás do quadril direito, cabeça em T clara 1,3x
# inclinada à frente e para cima, passando do corpo pelo centro
BUTT, TIP = Vector((-1.0, 1.05, -0.75)), Vector((0.0, 1.75, 1.4))
ELBOW = {"L": (0.6, 1.52, 0.5), "R": (-1.0, 1.55, -0.32)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.64) + Vector((0.08, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.3) + Vector((-0.05, 0.03, 0)))}


def head():
    H.frustum("head", "fur", (0, 2.0, 0.0), (0, 2.28, 0.02), (0.36, 0.32), (0.3, 0.28), sides=8)        # pescoço grosso
    H.frustum("head", "fur", (0, 2.2, 0.0), (0, 2.46, 0.0), (0.27, 0.27), (0.3, 0.29), sides=8)         # crânio
    H.frustum("head", "fur", (0, 2.46, 0.0), (0, 2.66, 0.0), (0.3, 0.29), (0.2, 0.2), sides=8)
    H.frustum("head", "fur_dk", (0, 2.32, 0.1), (0, 2.28, 0.4), (0.15, 0.12), (0.1, 0.08), sides=6)     # focinho
    H.box("head", "nose", (0, 2.33, 0.41), (0.1, 0.07, 0.05))
    for s in (-1, 1):
        H.frustum("head", "ear", (s * 0.22, 2.6, -0.02), (s * 0.27, 2.74, -0.02), (0.1, 0.07), (0.08, 0.06), sides=6)
        H.frustum("head", "patch", (s * 0.12, 2.5, 0.2), (s * 0.12, 2.38, 0.24), (0.1, 0.05), (0.075, 0.04), sides=4)
        H.box("head", "eye", (s * 0.1, 2.46, 0.26), (0.05, 0.025, 0.03))


def torso():
    H.frustum("pelvis", "navy", (0, 0.8, 0.0), (0, WAIST, 0.04), (0.5, 0.45), (0.58, 0.55), sides=8)     # barriga
    H.frustum("spine", "navy", (0, WAIST, 0.02), (0, 1.9, 0.0), (0.58, 0.52), (0.62, 0.46), sides=8)
    H.frustum("spine", "navy", (0, 1.9, 0.0), (0, 2.18, 0.0), (0.62, 0.46), (0.34, 0.3), sides=8)       # ombros em V
    H.frustum("spine", "maroon", (0, 2.14, 0.4), (0, 1.5, 0.52), (0.28, 0.08), (0.5, 0.09), sides=4)    # avental
    H.frustum("pelvis", "maroon", (0, 1.5, 0.52), (0, 0.62, 0.42), (0.5, 0.09), (0.54, 0.08), sides=4)
    H.frustum("pelvis", "brass", (0, 1.0, 0.54), (0, 0.98, 0.44), (0.17, 0.01), (0.17, 0.01), sides=4)
    for x in (-0.34, 0, 0.34):         # três tachas octogonais douradas na barra do avental
        H.frustum("pelvis", "brass", (x, 0.8, 0.45), (x, 0.8, 0.54), (0.15, 0.15), (0.13, 0.13), sides=8)
    H.frustum("spine", "brass", (0.03, 1.55, 0.6), (0.03, 1.78, 0.6), (0.08, 0.08), (0.13, 0.12), sides=6)   # cantil
    H.frustum("spine", "brass", (0.03, 1.78, 0.6), (0.03, 1.92, 0.6), (0.13, 0.12), (0.06, 0.06), sides=6)
    H.frustum("pelvis", "cream", (0, 1.1, 0), (0, 1.24, 0), (0.6, 0.58), (0.6, 0.58), sides=8)         # cinto
    H.frustum("spine", "red", (0, 1.28, -0.58), (0, 2.02, -0.58), (0.5, 0.08), (0.5, 0.08), sides=4)   # mochila
    H.frustum("spine", "cream", (0, 1.32, -0.66), (0, 1.98, -0.66), (0.43, 0.05), (0.43, 0.05), sides=4)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "navy_dk", (x, KNEE - 0.04, 0), (x, HIP + 0.08, 0), (0.22, 0.24), (0.3, 0.3), sides=6)
    H.frustum(f"shin.{side}", "navy_dk", (x, 0.4, -0.02), (x, KNEE + 0.04, -0.02), (0.2, 0.21), (0.23, 0.24), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.03, -0.06), (x, 0.4, -0.04), (0.22, 0.24), (0.27, 0.28), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.4, -0.04), (x, 0.58, -0.04), (0.27, 0.28), (0.3, 0.3), sides=6)  # cano alargado
    PP.cap(f"shin.{side}", "navy", (x, KNEE + 0.1, 0.2), 0.15)                                              # joelheira
    H.frustum(f"foot.{side}", "boot", (x, 0.13, 0.02), (x, 0.1, 0.24), (0.26, 0.16), (0.24, 0.12), sides=4)
    H.frustum(f"foot.{side}", "glove", (x, 0.1, 0.22), (x, 0.06, 0.42), (0.24, 0.12), (0.17, 0.05), sides=4)   # biqueira em cunha
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.34), (x, 0.02, 0.42), (0.26, 0.02), (0.19, 0.02), sides=4)


def pauldron(s, side):
    bone = f"arm.{side}"
    H.frustum(bone, "navy", (s * 0.4, 2.12, 0), (s * 0.58, 2.02, 0), (0.3, 0.3), (0.3, 0.3), sides=8)
    H.frustum(bone, "rim", (s * 0.5, 2.2, 0), (s * 0.72, 2.04, 0), (0.34, 0.34), (0.32, 0.32), sides=8)
    H.frustum(bone, "pauld", (s * 0.7, 2.06, 0), (s * 0.84, 1.96, 0), (0.29, 0.29), (0.2, 0.2), sides=8)


def arms():
    """Braços em cunha, cotoveleira, manopla pesada e as duas mãos fechadas no cabo da pá."""
    haft = tuple(TIP - BUTT)
    for s, side, t in ((1, "L", 0.64), (-1, "R", 0.3)):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        PP.limb(f"arm.{side}", "navy", (s * 0.62, 2.04, 0), tuple(elbow), (0.25, 0.27), (0.19, 0.2))
        PP.cap(f"forearm.{side}", "rim", tuple(elbow), 0.17, front=(s, 0, 0))
        H.frustum(f"forearm.{side}", "navy_dk", elbow, elbow.lerp(wrist, 0.55), (0.2, 0.21), (0.2, 0.21), sides=6)
        H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.45), elbow.lerp(wrist, 0.86), (0.21, 0.22), (0.28, 0.28), sides=6)   # manopla
        PP.fist(f"forearm.{side}", "glove_lt", tuple(BUTT.lerp(TIP, t)), haft, 0.21, knuckles=(0, 1, 0))


def pole():
    b = "forearm.R"
    neck = BUTT.lerp(TIP, 0.9)
    H.frustum(b, "pole", BUTT, neck, (0.12, 0.12), (0.12, 0.12), sides=6)
    H.frustum(b, "pole_dk", BUTT.lerp(TIP, 0.76), neck, (0.16, 0.16), (0.17, 0.17), sides=6)       # luva do cabo
    H.frustum(b, "paddle", neck, TIP + (TIP - neck) * 0.6, (0.62, 0.17), (0.72, 0.13), sides=4)       # travessa do T, clara e larga


def make():
    head()
    torso()
    pauldron(1, "L")
    pauldron(-1, "R")
    arms()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
    pole()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.04), (s * LEG_X, 0.06, 0.4))
    return out


_W = Vector(WRIST["R"])
H.build("n03J", "biped", PALETTE, make, joints(), hand=f"R:{_W.x - TIP.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
