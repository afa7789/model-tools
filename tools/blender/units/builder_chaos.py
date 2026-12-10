"""Chaos Imp Builder (builder_chaos, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_chaos.py OUT_ID=builder_chaos-v2 tools/blender/hand_review.sh builder_chaos biped

Mesmo diabrete do original (tools/blender/units/builder_chaos.py): corpo de barril em carvao, avental de ferro cinza
com a cruz de latao, elmo de ferro com mascara e olhos amarelos em fenda, dois chifres creme para fora e para tras,
gola de osso creme, bracos e pes em brasa, mao esquerda nua e aberta, e o ancinho erguido ao lado do ombro direito:
cabo grosso de madeira, pente de aco claro com tres dentes para a frente, roda de valvula de latao na base.
Esqueleto, constantes de pose e a chamada H.build (com a palavra `hand`) sao os do original.

A pega do braco direito vem da palavra `hand` (nao da malha); o antebraco esquerdo nao leva nada a mais de 0,5 m do
osso (mao nua). As pontas do ancinho (WHEEL, RAKE, barra de +-0,32, dentes de 0,34) ficam onde estavam.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's
    "red": 0xCC4A1A, "red_dk": 0x93340F, "black": 0x3B2B31, "apron": 0x807A7A, "helm": 0x6E686C,
    "horn": 0xE8D8A8, "bone": 0xDCCB9A, "iron": 0x4E4548, "wood": 0x7A4E2C, "steel": 0xB9BEC8, "brass": 0xE8A81C,
    "eye": 0xFFD23C, "claw": 0x4A2428, "cross": 0xE8A81C,
    # v2: one step up or down per mass
    "black_lt": 0x44333A, "black_dk": 0x30232A, "apron_dk": 0x6A6466, "helm_lt": 0x857E82, "helm_dk": 0x565054,
    "horn_dk": 0xC9B888, "bone_dk": 0xBDAC7E, "wood_dk": 0x643F24, "steel_dk": 0x969CA8, "brass_dk": 0xC2860F,
}
BODY = ("black_lt", "black", "black_dk")
LEG = ("black", "black", "black_dk")
RED = ("red", "red", "red_dk")
HELM = ("helm", "helm", "helm_dk")
HORN = ("horn", "horn", "horn_dk")
BONE = ("bone", "bone", "bone_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.84, 0.46, 0.17, 0.28, 0.34
WAIST, NECK, TOP = 1.05, 1.76, 2.52
WHEEL, RAKE = Vector((-0.82, 1.24, 0.30)), Vector((-0.68, 2.52, 0.82))
AXIS = (RAKE - WHEEL).normalized()

# the barrel: (height, half width, half depth front, back)
CHEST = S.body([(1.0, 0.4, 0.42, 0.36), (1.2, 0.45, 0.45, 0.38), (1.42, 0.49, 0.43, 0.4), (1.66, 0.56, 0.38, 0.36),
                (1.8, 0.3, 0.28, 0.26)], origin=(0, 0, 0.02))
HIPS = S.body([(0.64, 0.36, 0.31, 0.31), (0.8, 0.45, 0.38, 0.38), (0.96, 0.44, 0.42, 0.38), (1.1, 0.4, 0.42, 0.36)])


def both(pts):
    return [(s * x, y, z) for x, y, z in pts for s in (-1, 1)]


def head():
    """Iron helm in one skin that narrows to a blunt crown, a dark brow plate, a lighter cheek mask ending in a
    chin point, two slanted yellow eye slits between them, and the cream horns swept out and back from ferrules.
    The bone collar is one turned ring under it."""
    S.loft("head", HELM, [((0, 1.74, 0.1), 0.16, 0.16), ((0, 1.9, 0.09), 0.23, 0.23, 0.22), ((0, 2.08, 0.08), 0.245, 0.25, 0.24),
                          ((0, 2.21, 0.06), 0.21, 0.22, 0.21), ((0, 2.3, 0.05), 0.12, 0.13), ((0, 2.33, 0.04), 0.0, 0.0)],
           sides=8, axis=Y)
    S.hull("head", "helm_dk", both([(0.24, 2.09, 0.16), (0.22, 2.2, 0.14), (0.15, 2.09, 0.33), (0.11, 2.19, 0.3)])
           + [(0, 2.08, 0.36), (0, 2.22, 0.3)])                                                                    # brow
    S.hull("head", "helm_lt", both([(0.23, 1.98, 0.17), (0.2, 1.8, 0.16), (0.15, 1.97, 0.32), (0.1, 1.8, 0.34)])
           + [(0, 1.96, 0.38), (0, 1.76, 0.42)])                                                                   # cheek mask
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.115, 2.035, 0.31), (0.15, 0.09, 0.1), bevel=0.015, axes=(X + Y * (0.35 * s), Y, Z))
        S.loft("head", "helm_dk", [((s * 0.15, 2.1, 0.05), 0.16), ((s * 0.24, 2.17, 0.045), 0.155)], sides=6, side=Z, front=Y)
        S.sweep("head", HORN, [((s * 0.17, 2.14, 0.05), 0.135), ((s * 0.3, 2.2, 0.04), 0.13), ((s * 0.4, 2.3, 0.0), 0.105),
                               ((s * 0.48, 2.41, -0.06), 0.065), ((s * 0.52, 2.5, -0.1), 0.0)], side=Z, sides=6)
    S.lathe("head", BONE, (0, 1.64, 0.02), (0, 1.84, 0.02), [(0.3, 0.0), (0.375, 0.2), (0.365, 0.55), (0.3, 0.9), (0.26, 1.0)], sides=8)


def torso():
    """One barrel skin, the iron apron a plate that follows the belly, the brass cross on it, a strap over each
    shoulder."""
    S.loft("spine", BODY, [CHEST(y) for y in (1.0, 1.2, 1.42, 1.66, 1.8)], sides=12, **CHEST.frame)
    S.plate("spine", "apron", CHEST, [(-0.27, 1.03), (0.27, 1.03), (0.28, 1.3), (0.25, 1.6), (0.18, 1.75), (-0.18, 1.75), (-0.25, 1.6),
                                      (-0.28, 1.3)], lift=0.05)
    S.box("spine", "cross", (0, 1.39, 0.5), (0.085, 0.4, 0.06), bevel=0.015)
    S.box("spine", "cross", (0, 1.5, 0.5), (0.25, 0.08, 0.06), bevel=0.015)
    for s in (-1, 1):
        S.band("spine", "apron_dk", CHEST, [(s * 0.2, 1.74), (s * 0.23, 1.5), (s * 0.24, 1.3)], 0.09, face=-1, lift=0.025)
        S.band("spine", "apron_dk", CHEST, [(s * 0.2, 1.74), (s * 0.24, 1.58)], 0.09, lift=0.025)


def hem(p):
    """Saia do avental: o topo fica na pelve, a barra acompanha a coxa do seu lado."""
    if p[1] > 0.85:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def legs():
    S.loft("pelvis", LEG, [HIPS(y) for y in (0.64, 0.8, 0.96, 1.1)], sides=12, **HIPS.frame)
    skirt = S.loft("pelvis", "apron", [((0, 0.58, 0.37), 0.27, 0.04), ((0, 0.84, 0.39), 0.31, 0.05), ((0, 1.08, 0.4), 0.32, 0.06)],
                   shape="rect", sides=4, axis=Y)
    H.soft(skirt, hem)
    for s, side in S.SIDES:
        x = s * KNEE_X
        hip, knee, ankle = Vector((s * LEG_X, HIP + 0.1, 0)), Vector((x, KNEE, 0.02)), Vector((x, 0.2, 0))
        S.limb(f"thigh.{side}", LEG, hip, knee, 0.28, 0.235, swell=1.05)
        S.joint(f"shin.{side}", "black", knee, 0.235, 0.24, grow=1.08)
        S.limb(f"shin.{side}", LEG, knee, ankle, 0.24, 0.21, swell=1.08)
        S.joint(f"foot.{side}", "red_dk", ankle - Y * 0.02, 0.2, 0.2, grow=1.05, squash=0.7)          # torn cuff over the ankle
        S.loft(f"foot.{side}", RED, [((x, 0.03, -0.16), 0.16, 0.19, 0.03), ((x, 0.03, 0.06), 0.21, 0.22, 0.03),
                                     ((x, 0.03, 0.28), 0.22, 0.13, 0.03), ((x, 0.03, 0.42), 0.19, 0.08, 0.03)],
               sides=6, side=X, front=Y, axis=Z)
        for dx in (-0.12, 0.0, 0.12):
            S.loft(f"foot.{side}", "claw", [((x + dx, 0.07, 0.36), 0.055, 0.05), ((x + dx * 1.2, 0.03, 0.6), 0.0, 0.0)], sides=4)


def arm(side, elbow, wrist):
    """Short black sleeve flaring over a shoulder cap, a thick ember upper arm with a belly, an elbow ball and the
    heavy forearm."""
    s = 1 if side == "L" else -1
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh = Vector((s * 0.5, 1.74, 0.0))
    mid = sh.lerp(elbow, 0.42)
    S.joint(up, "black_lt", sh, 0.2, 0.2, grow=1.1)
    S.limb(up, BODY, sh, mid, (0.18, 0.17), (0.215, 0.2))
    S.limb(up, RED, sh.lerp(elbow, 0.3), elbow, (0.17, 0.16), (0.14, 0.14), swell=1.1)
    S.joint(fore, "red", elbow, 0.145, 0.145, grow=1.1)
    S.limb(fore, RED, elbow, wrist, 0.14, 0.14, swell=1.22)


def open_hand(bone, wrist, along, palm):
    """The bare left hand, hanging open: a wide palm in one hull, the fingers curled in, and a thumb."""
    d, n = along.normalized(), palm.normalized()
    w = d.cross(n).normalized()
    pts = [wrist + n * a * 0.11 + w * b * 0.12 for a in (-1, 1) for b in (-1, 1)]
    pts += [wrist + d * 0.2 + n * a + w * b for a in (-0.09, 0.08) for b in (-0.15, 0.15)]
    pts += [wrist + d * 0.31 + n * (a + 0.07) + w * b for a in (-0.03, 0.08) for b in (-0.12, 0.12)]
    S.hull(bone, "red_dk", pts)
    S.loft(bone, "red_dk", [(wrist + d * 0.05 + w * 0.1, 0.07), (wrist + d * 0.17 + w * 0.2 + n * 0.04, 0.06),
                            (wrist + d * 0.27 + w * 0.22 + n * 0.09, 0.0)], sides=5)


def fist(bone, grip, along, r):
    """A closed hand round the haft: one faceted mass, the knuckle row a tone up on its front."""
    along = along.normalized()
    out = along.cross(Z).normalized()
    front = out.cross(along).normalized()
    S.hull(bone, "red_dk", S.ball(grip, (r, r * 0.95, r * 1.05), n=12, axis=along), jitter=0.05, seed=5)
    S.hull(bone, "red", S.ring_points([(grip - along * r * 0.7 + front * r * 0.55, r * 0.72, r * 0.5),
                                       (grip + front * r * 0.7, r * 0.86, r * 0.55),
                                       (grip + along * r * 0.7 + front * r * 0.55, r * 0.72, r * 0.5)],
                                      sides=6, side=out, front=front))


def tool(bone="forearm.R"):
    """The rake, upright beside the right shoulder: a thick turned haft, an iron socket under the head, the pale
    steel comb (back bar and three fangs pointing forward, one drawn piece) and the brass valve wheel at the butt:
    a thick rim, four spokes and an iron hub."""
    hub = WHEEL - AXIS * 0.1          # the wheel a hand lower on the butt: clear of the fist and the elbow from the match camera
    S.lathe(bone, ("wood", "wood", "wood_dk"), hub, RAKE - AXIS * 0.06,
            [(0.07, 0.0), (0.08, 0.1), (0.125, 0.3), (0.11, 0.6), (0.115, 1.0)], sides=6)
    S.lathe(bone, "iron", RAKE - AXIS * 0.3, RAKE, [(0.13, 0.0), (0.155, 0.3), (0.165, 1.0)], sides=6)
    tooth = Vector((0.0, -0.16, 0.34)).normalized()
    comb = [(-0.395, -0.09), (0.395, -0.09), (0.395, 0.36), (0.315, 0.36), (0.315, 0.06), (0.175, 0.045), (0.04, 0.06),
            (0.04, 0.36), (-0.04, 0.36), (-0.04, 0.06), (-0.175, 0.045), (-0.315, 0.06), (-0.315, 0.36), (-0.395, 0.36)]
    S.profile(bone, ("steel", "steel", "steel_dk"), comb, 0.1, origin=RAKE, u=X, v=tooth)
    S.ring(bone, "brass", hub, AXIS, 0.27, 0.07, segments=8, sides=6)
    side = AXIS.cross(Z).normalized()
    fwd = side.cross(AXIS).normalized()
    for u, v in ((side, fwd), (fwd, side)):          # four spokes: two bars crossed on the hub
        S.box(bone, "brass", hub, (0.56, 0.105, 0.09), bevel=0.015, axes=(u, v, AXIS))
    S.lathe(bone, "iron", hub - AXIS * 0.11, hub + AXIS * 0.1, [(0.06, 0.0), (0.095, 0.25), (0.095, 0.75), (0.08, 1.0)], sides=6)


def make():
    head()
    torso()
    legs()
    l_elbow, l_wrist = Vector((0.72, 1.24, 0.04)), Vector((0.74, 0.84, 0.08))
    arm("L", l_elbow, l_wrist)
    open_hand("forearm.L", l_wrist, Vector((0.0, -1.0, 0.2)), Vector((-1.0, 0.0, 0.25)))
    arm("R", Vector((-0.82, 1.38, 0.1)), Vector((-0.775, 1.6, 0.42)))
    fist("forearm.R", WHEEL + AXIS * (0.42 / AXIS.y), AXIS, 0.17)
    tool()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((0.5, 1.74, 0), (0.5, 1.2, 0)), "forearm.L": ((0.72, 1.24, 0.04), (0.72, 0.7, 0.04)),
           "arm.R": ((-0.5, 1.74, 0), (-0.82, 1.38, 0.1)), "forearm.R": ((-0.82, 1.38, 0.1), (-0.77, 1.66, 0.48))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("builder_chaos", "biped", PALETTE, make, joints(), hand="R:-0.09,0.34,0.86", faced=True)
