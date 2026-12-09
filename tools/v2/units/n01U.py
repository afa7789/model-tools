"""Gobbo Machinist (n01U), geometry standard v2: the skeleton, pose and build call of tools/blender/units/n01U.py.

    UNIT_SCRIPT=tools/v2/units/n01U.py OUT_ID=n01U-v2 tools/blender/hand_review.sh n01U biped

A small grey-skinned goblin mechanic (1.25 m): red peaked cap with a brass head lamp, brass goggles with cyan
lenses, long hooked nose, big ears, leather apron over bare grey limbs, heavy charcoal gauntlets. The big wrench in
the left gauntlet, jaw up and ahead (he points and works with it), the brass wind-up key on his back. Nothing else:
no gun, no pack, no tank (the sheet has none).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "gray": 0x8E9AA6, "gray_dk": 0x707C88, "gray_lt": 0xA9B5BF, "boot": 0x5A6470, "sole": 0x444A54,
    "red": 0x822228, "red_lt": 0x9E2E32, "red_dk": 0x661A20,
    "brown": 0x5E3A28, "brown_dk": 0x3F271A, "brown_lt": 0x74492F,
    "black": 0x4A4650, "black_lt": 0x5E5A66, "black_dk": 0x3A3640,
    "gold": 0xC9A04A, "key": 0xE8B83A, "key_dk": 0xB98A22, "cyan": 0x40C8DC,
    "steel": 0x80858A, "steel_dk": 0x5A5F66, "lamp": 0xF6CF68, "cream": 0xE9E0C2, "cream_dk": 0xC4B994,
}
GRAY = ("gray_lt", "gray", "gray_dk")
RED = ("red_lt", "red", "red_dk")
GLOVE = ("black_lt", "black", "black_dk")
KEY = ("key", "key", "key_dk")

LEG_X, HIP, KNEE, ANKLE = 0.17, 0.42, 0.24, 0.1
SH, EL, HAND = (0.33, 0.94, -0.06), (0.4, 0.72, -0.02), (0.4, 0.5, 0.1)      # ombro, cotovelo, punho (lado +x)
SIDES = (("L", 1), ("R", -1))

# the trunk and the hips: (height, half width, half depth front, half depth back), hunched a little to the back
CHEST = S.body([(0.5, 0.235, 0.19, 0.17), (0.68, 0.285, 0.225, 0.2), (0.86, 0.345, 0.225, 0.225), (0.96, 0.31, 0.19, 0.2),
                (1.03, 0.17, 0.13, 0.14)], origin=(0, 0, -0.08))
HIPS = S.body([(0.3, 0.15, 0.13, 0.13), (0.4, 0.225, 0.17, 0.17), (0.56, 0.245, 0.2, 0.18)], origin=(0, 0, -0.05))
SLAB = [(1, -1), (0.72, 0.55), (0, 1), (-0.72, 0.55), (-1, -1)]         # the apron skirt's section: bowed to the front


def mx(p, s):
    return (s * p[0], p[1], p[2])


def skirt(p):
    """The apron's hem follows the thigh of its side; its top stays on the pelvis."""
    if p[1] > 0.44:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def torso():
    """Trunk in one grey skin (wide sloped shoulders, narrow waist), the apron as a bib plate on the chest and one
    bowed slab that swings with the thighs, a dark belt, the apron's straps crossed on the back."""
    S.loft("spine", GRAY, [CHEST(y) for y in (0.5, 0.68, 0.86, 0.96, 1.03)], sides=10, **CHEST.frame)
    S.loft("pelvis", "gray_dk", [HIPS(y) for y in (0.3, 0.4, 0.56)], sides=10, **HIPS.frame)
    S.plate("spine", "brown", CHEST, [(-0.22, 0.54), (0.22, 0.54), (0.19, 0.9), (-0.19, 0.9)], lift=0.04)
    for s in (-1, 1):
        S.band("spine", "brown_dk", CHEST, [(s * 0.15, 0.86), (s * 0.19, 1.0)], 0.1, lift=0.04)
        S.band("spine", "brown_dk", CHEST, [(s * 0.21, 0.99), (-s * 0.14, 0.58)], 0.1, face=-1, lift=0.035)
    S.belt("spine", "brown_dk", CHEST, 0.51, 0.6, lift=0.045, sides=10)
    H.soft(S.loft("pelvis", "brown", [((0, y, z), w, 0.07, 0.06) for y, z, w in (
        (0.56, 0.1, 0.235), (0.42, 0.14, 0.26), (0.28, 0.15, 0.27), (0.22, 0.11, 0.25))], axis=-Y, side=X, front=Z, outline=SLAB), skirt)


def key():
    """The wind-up key: a boss on the back, a stout shaft, the bow as two brass rings leaning back so it reads from
    the match camera and from behind."""
    S.lathe("spine", "key_dk", (0, 0.8, -0.24), (0, 0.8, -0.33), [(0.13, 0.0), (0.13, 0.5), (0.085, 1.0)], sides=6)
    S.lathe("spine", "key_dk", (0, 0.8, -0.3), (0, 0.82, -0.54), [(0.055, 0.0), (0.05, 1.0)], sides=6)
    lean = Vector((0, 0.62, -0.78))
    S.box("spine", KEY, (0, 0.82, -0.55), (0.14, 0.13, 0.13), bevel=0.025, axes=(X, lean.cross(X), lean))
    for s in (-1, 1):
        S.ring("spine", KEY, (s * 0.2, 0.83, -0.56), lean, 0.115, 0.055, segments=8, sides=4, squash=0.8, phase=0.5)


def arm(side, s):
    """Round shoulder on the pivot, bare grey arm, elbow ball, and a heavy gauntlet: flared cuff, broad hand."""
    sh, el, hd = Vector(mx(SH, s)), Vector(mx(EL, s)), Vector(mx(HAND, s))
    up, fore = "arm." + side, "forearm." + side
    d = (hd - el).normalized()
    S.lathe(up, "gray", sh + (sh - el) * 0.5, sh.lerp(el, 0.3), [(0.0, 0.0), (0.1, 0.22), (0.15, 0.58), (0.135, 1.0)], sides=8)     # deltoid cap
    S.limb(up, "gray", sh, el, (0.125, 0.135), (0.095, 0.105), swell=1.08)
    S.joint(fore, "gray_dk", el, 0.1, 0.105, grow=1.12, n=10)
    S.limb(fore, "gray", el, hd - d * 0.08, (0.095, 0.1), (0.085, 0.09))
    # the gauntlet: one skin from the flared cuff to the finger tips (the original's tip point), thumb side fuller
    S.loft(fore, GLOVE, [(hd - d * 0.15, 0.1, 0.1), (hd - d * 0.11, 0.15, 0.15), (hd - d * 0.02, 0.125, 0.125),
                         (hd + d * 0.1, 0.14, 0.15, 0.12), (hd + d * 0.2, 0.125, 0.13, 0.1), (hd + d * 0.273, 0.07, 0.08, 0.06)], sides=8)


GRIP = (HAND[0], HAND[1] - 0.12, HAND[2] + 0.06)      # onde a luva esquerda fecha na chave
AIM = (0.0, 0.5, 0.87)                                # a chave em repouso: 30 graus acima da horizontal, à frente
UP = (0.0, 0.87, -0.5)


def wrench():
    """The big wrench in the left gauntlet, drawn in profile: a flat steel handle with a pommel behind the hand, and
    the open cream jaw as one U-shaped head."""
    handle = [(-0.2, -0.05), (-0.2, 0.05), (-0.15, 0.085), (-0.09, 0.085), (-0.04, 0.06), (0.44, 0.07), (0.44, -0.07),
              (-0.04, -0.06), (-0.09, -0.085), (-0.15, -0.085)]
    S.profile("forearm.L", "steel", handle, 0.1, origin=GRIP, u=AIM, v=UP, bevel=0.015)
    jaw = [(0.36, 0.09), (0.45, 0.2), (0.6, 0.21), (0.78, 0.15), (0.78, 0.075), (0.58, 0.075), (0.51, 0.0), (0.58, -0.075),
           (0.78, -0.075), (0.78, -0.15), (0.6, -0.21), (0.45, -0.2), (0.36, -0.09)]
    S.profile("forearm.L", "cream", jaw, 0.13, origin=GRIP, u=AIM, v=UP, bevel=0.02)


EAR = Vector((0, 0.6, 0.8))          # the ear blade stands half up, half forward: it reads from the front and from above


def head():
    """A sculpted goblin head: wedge skull with a jaw, a long hooked nose, big ears swept back and out; the red cap as
    a faceted crown with a short peak, the brass lamp on its front, brass goggles with cyan lenses under the peak."""
    S.mass("head", GRAY, [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.07, 0.88, 0.16), (0.13, 0.9, 0.04), (0.19, 1.0, 0.1), (0.19, 1.13, 0.07), (0.15, 1.12, -0.16), (0.1, 0.94, -0.13),
        (0.13, 1.2, -0.04), (0.13, 1.12, 0.15), (0.1, 0.96, 0.17))])
    S.mass("head", ("gray", "gray_dk", "gray_dk"), [(0, 1.07, 0.12), (0.095, 0.98, 0.12), (-0.095, 0.98, 0.12), (0, 0.89, 0.13),
                                                    (0, 0.97, 0.36), (0.06, 0.88, 0.3), (-0.06, 0.88, 0.3), (0, 0.82, 0.3), (0, 0.74, 0.5)])
    for s in (-1, 1):
        S.loft("head", "gray", [((s * 0.13, 1.04, -0.02), 0.14, 0.055), ((s * 0.3, 1.1, -0.07), 0.1, 0.04),
                                ((s * 0.48, 1.2, -0.14), 0.0, 0.0)], sides=4, side=EAR, front=EAR.cross(X))
        S.lathe("head", "gold", (s * 0.1, 1.035, 0.1), (s * 0.105, 1.035, 0.2), [(0.095, 0.0), (0.105, 0.7), (0.09, 1.0)], sides=8)
        S.lathe("head", "cyan", (s * 0.105, 1.035, 0.19), (s * 0.105, 1.035, 0.235), [(0.08, 0.0), (0.07, 0.6), (0.0, 1.0)], sides=8)
    S.mass("head", RED, [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.205, 1.14, 0.16), (0.215, 1.14, -0.03), (0.15, 1.13, -0.21), (0.15, 1.28, 0.14), (0.17, 1.31, -0.04), (0.1, 1.27, -0.18),
        (0.0, 1.33, 0.0))])
    S.hull("head", "red_dk", [(s * x, y - t, z) for s in (-1, 1) for t in (0, 0.04) for x, y, z in (
        (0.2, 1.17, 0.1), (0.15, 1.15, 0.29), (0.0, 1.145, 0.33))])
    S.lathe("head", "gold", (0, 1.235, 0.12), (0, 1.235, 0.32), [(0.06, 0.0), (0.105, 0.35), (0.105, 0.9), (0.09, 1.0)], sides=8)
    S.lathe("head", "lamp", (0, 1.235, 0.3), (0, 1.235, 0.355), [(0.08, 0.0), (0.07, 0.6), (0.0, 1.0)], sides=8)


def leg(side, s):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0.0)), Vector((x, KNEE, 0.01)), Vector((x, ANKLE, 0.0))
    S.joint("thigh." + side, "gray_dk", hip, 0.12, 0.12, grow=1.05)
    S.limb("thigh." + side, "gray", hip, knee, (0.12, 0.125), (0.095, 0.1), swell=1.06)
    S.joint("shin." + side, "gray_dk", knee, 0.1, 0.1, grow=1.1)
    S.limb("shin." + side, "gray", knee, ankle + Vector((0, 0.05, 0)), 0.095, 0.085)
    S.loft("shin." + side, "boot", [((x, 0.07, -0.01), 0.1, 0.1), ((x, 0.15, 0.0), 0.105, 0.105), ((x, 0.19, 0.0), 0.125, 0.125),
                                    ((x, 0.2, 0.0), 0.1, 0.1)], sides=8, axis=Y)
    foot = "foot." + side
    S.loft(foot, "boot", [((x, 0.07, -0.15), 0.08, 0.04), ((x, 0.08, -0.11), 0.115, 0.07), ((x, 0.09, 0.04), 0.13, 0.08, 0.06),
                          ((x, 0.08, 0.14), 0.13, 0.06, 0.05), ((x, 0.06, 0.21), 0.09, 0.035)], sides=8, side=X, front=Y, axis=Z)
    S.loft(foot, "sole", [((x, 0.02, -0.16), 0.09, 0.02), ((x, 0.02, -0.12), 0.125, 0.02), ((x, 0.02, 0.14), 0.14, 0.02),
                          ((x, 0.02, 0.23), 0.1, 0.02)], shape="rect", side=X, front=Y, axis=Z)


def make():
    torso()
    key()
    head()
    for side, s in SIDES:
        arm(side, s)
        leg(side, s)
    wrench()


def joints():
    out = {"pelvis": ((0, 0.4, -0.04), (0, 0.56, -0.06)), "spine": ((0, 0.56, -0.06), (0, 0.98, -0.08)),
           "head": ((0, 0.98, -0.06), (0, 1.25, -0.02))}
    for side, s in (("L", 1), ("R", -1)):
        x = s * LEG_X
        out["thigh." + side] = ((x, HIP, 0.0), (x, KNEE, 0.01))
        out["shin." + side] = ((x, KNEE, 0.01), (x, ANKLE, 0.0))
        out["foot." + side] = ((x, ANKLE, 0.0), (x, 0.07, 0.22))
        out["arm." + side] = (mx(SH, s), mx(EL, s))
        out["forearm." + side] = (mx(EL, s), mx(HAND, s))
    return out


# a pegada dita à mão (anim_refresh.held): a chave aponta 30 graus acima da horizontal, à frente; a direita é nua
# e o goblin tem 1,25 m contra os 2,72 da família: o passo e o salto da raiz na escala dele
H.build("n01U", "biped", PALETTE, make, joints(), hand=f"L:{AIM[0]:.2f},{0.76 * AIM[2]:.2f},{0.76 * AIM[1]:.2f}", root=0.46)
