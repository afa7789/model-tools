"""Ghoul (u004): measured on artifacts/model-sheets/refs/u004/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/u004.py -- <out.glb>

Hunched knuckle-walker: long arms to the ground, big clawed hands, ragged pants, a steel plate strapped to the right forearm.
Papel brute (idle_brute / walk_brute). Peça de identidade: a fileira de vértebras escuras no dorso arqueado, sobre a
pele pálida esverdeada (o que a câmera de partida vê); sem focinheira (decisão do usuário).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "skin": 0xBCC29C, "skin_lt": 0xD2D6B4, "skin_dk": 0x929A78, "pants": 0x55563F, "pants_dk": 0x414234, "claw": 0xE6DCC2,
    "vert": 0x40322E, "vert_lt": 0x5C4A40, "plate": 0x7A7D86, "strap": 0x7A4A2E, "eye": 0x35F04A,
}

HIP = (0, 1.0, 0)
WAIST = (0, 1.28, 0.2)
NECK = (0, 1.7, 0.62)
SH_X = 0.5
SHOULDER_Z, SHOULDER_Y = 0.55, 1.68
ELBOW = (0.7, 0.92, 0.64)
WRIST = (0.76, 0.44, 0.72)
HAND = (0.77, 0.24, 0.76)
# dorso arqueado, da nuca ao cós: onde cada vértebra assenta (y, z) e a meia largura dela
VERTEBRAE = ((1.98, 0.6, 0.15), (2.03, 0.4, 0.17), (1.96, 0.2, 0.18), (1.8, 0.04, 0.17), (1.6, -0.08, 0.16), (1.4, -0.14, 0.14))
KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = (0.32, 0.62, 0.2), (0.36, 0.2, -0.25), 0.3, 0.32, 0.37


def head():
    H.frustum("head", "skin_lt", (0, 1.42, 0.8), (0, 1.9, 0.9), (0.24, 0.27), (0.2, 0.24), sides=8)        # skull
    H.frustum("head", "skin_dk", (0, 1.34, 0.88), (0, 1.56, 1.02), (0.17, 0.19), (0.21, 0.22), sides=6)    # jaw, bare
    H.chain("head", "skin", [(0, 1.66, 0.5), (0, 1.62, 0.66), (0, 1.62, 0.82)], [(0.25, 0.22), (0.22, 0.22), (0.2, 0.2)], sides=6)
    for s in (-1, 1):       # olhos nos cantos da frente: aparecem também de lado
        H.box("head", "eye", (s * 0.15, 1.7, 1.1), (0.14, 0.12, 0.14))


def spine_ridge():
    """A peça de identidade: uma faixa escura do cós à nuca e seis vértebras em cunha por cima dela."""
    pts = [(0, y - 0.04, z + 0.02) for y, z, _ in VERTEBRAE]
    H.chain("spine", "vert", pts, [(w * 0.8, 0.08) for _, _, w in VERTEBRAE], sides=4)
    for i, (y, z, w) in enumerate(VERTEBRAE):
        lean = -0.1 if i > 1 else 0.02
        H.frustum("spine", "vert_lt" if i % 2 else "vert", (0, y - 0.03, z + 0.02), (0, y + 0.15, z + lean), (w, 0.1), (w * 0.45, 0.04), sides=4)


def torso():
    H.frustum("spine", "skin", (0, 1.26, 0.2), (0, 1.74, 0.62), (0.34, 0.3), (0.5, 0.32), sides=8)         # V chest
    H.frustum("spine", "skin_dk", (0, 1.5, 0.3), (0, 1.74, 0.5), (0.4, 0.3), (0.3, 0.26), sides=6)         # belly shade
    H.frustum("spine", "skin_lt", (0, 1.58, 0.32), (0, 1.95, 0.5), (0.46, 0.3), (0.28, 0.24), sides=8)     # hump
    spine_ridge()
    H.frustum("pelvis", "pants", (0, 0.88, -0.02), (0, 1.3, 0.16), (0.4, 0.3), (0.34, 0.27), sides=8)
    H.frustum("pelvis", "pants_dk", (0, 0.9, -0.2), (0, 1.2, -0.1), (0.36, 0.14), (0.3, 0.14), sides=6)    # seat


def leg(s, side):
    k, a, f = (s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]), s * FOOT_X
    H.chain(f"thigh.{side}", "pants", [(s * LEG_X, 1.02, -0.02), (s * 0.34, 0.82, 0.08), k], [(0.22, 0.22), (0.2, 0.2), (0.16, 0.16)], sides=6)
    H.frustum(f"shin.{side}", "pants_dk", (k[0], 0.7, k[2]), (a[0], 0.34, a[2] + 0.04), (0.17, 0.17), (0.2, 0.2), sides=6)   # ragged cuff
    H.frustum(f"shin.{side}", "skin", (a[0], 0.4, a[2] + 0.02), (a[0], a[1], a[2]), (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum(f"foot.{side}", "skin", (f, 0.08, -0.29), (f, 0.2, -0.21), (0.17, 0.2), (0.14, 0.14), sides=6)
    H.frustum(f"foot.{side}", "skin_dk", (f, 0.1, -0.17), (f, 0.07, 0.19), (0.19, 0.15), (0.2, 0.08), sides=6)
    for dx in (-0.12, 0, 0.12):
        H.frustum(f"foot.{side}", "claw", (f + dx, 0.07, 0.15), (f + dx, 0.03, 0.35), (0.05, 0.05), (0.02, 0.02), sides=4)


def claws(s, side):
    x, y, z = s * HAND[0], HAND[1], HAND[2]
    H.frustum(f"forearm.{side}", "skin", (x, y + 0.02, z - 0.1), (x, y + 0.02, z + 0.12), (0.22, 0.2), (0.25, 0.18), sides=6)   # big hand
    for dx in (-0.17, 0.0, 0.17):
        H.frustum(f"forearm.{side}", "claw", (x + dx, y + 0.02, z + 0.06), (x + dx, y - 0.2, z + 0.5), (0.12, 0.12), (0.04, 0.04), sides=4)   # garras de osso claras e grossas: as escuras sumiam no chão


def arm(s, side):
    sh = (s * SH_X, SHOULDER_Y, SHOULDER_Z)
    el = (s * ELBOW[0], ELBOW[1], ELBOW[2])
    wr = (s * WRIST[0], WRIST[1], WRIST[2])
    H.frustum(f"arm.{side}", "skin", (s * 0.3, 1.78, 0.5), (s * 0.55, 1.62, 0.55), (0.2, 0.22), (0.2, 0.22), sides=6)      # shoulder cap
    H.chain(f"arm.{side}", "skin", [sh, (s * 0.6, 1.3, 0.58), el], [(0.21, 0.2), (0.19, 0.18), (0.15, 0.15)], sides=6)
    H.chain(f"forearm.{side}", "skin", [el, (s * 0.73, 0.68, 0.69), wr], [(0.17, 0.16), (0.17, 0.16), (0.13, 0.13)], sides=6)
    claws(s, side)


def shield():
    x = -0.95
    H.frustum("forearm.R", "plate", (x, 0.42, 0.7), (x, 1.12, 0.6), (0.07, 0.2), (0.07, 0.2), sides=4)
    for y in (0.68, 0.95):
        H.frustum("forearm.R", "strap", (-0.75, y, 0.67), (-0.75, y + 0.08, 0.67), (0.18, 0.17), (0.18, 0.17), sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    shield()


def joints():
    out = {"pelvis": (HIP, WAIST), "spine": (WAIST, NECK), "head": ((0, 1.5, 0.7), (0, 2.0, 0.85))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SHOULDER_Y, SHOULDER_Z), (s * ELBOW[0], ELBOW[1], ELBOW[2]))
        out[f"forearm.{side}"] = ((s * ELBOW[0], ELBOW[1], ELBOW[2]), (s * WRIST[0], WRIST[1], WRIST[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP[1], 0), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        out[f"foot.{side}"] = ((s * ANKLE[0], ANKLE[1], ANKLE[2]), (s * FOOT_X, 0.06, 0.25))
    return out


H.build("u004", "biped", PALETTE, make, joints())
