"""Mestre do Machado / Axemaster (o005, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o005.py OUT_ID=o005-v2 tools/blender/hand_review.sh o005 biped

Mesmo orc do original (tools/blender/units/o005.py): pele lima, elmo de aco com chifres creme e quilha dourada,
mascara de focinho com presas, ombreiras de aco, gibao de couro com bandoleira, cinto de latao, saiote ferrugem,
escudo redondo no braco esquerdo e o machado de duas laminas na mao direita. E a forma senior do Brigao Veterano
(o004): mesmo elmo de chifres com a faixa no topo, mesma mascara, mesmas correias cruzadas e saiote, agora com
ombreiras, escudo e o machado duplo. Esqueleto, constantes de pose, clipe proprio e a chamada H.build sao os do
original; muda a construcao: uma pele por massa, junta em cada pivo, ombreiras em casco, laminas em perfil
desenhado, escudo e cabo torneados.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0xBFD21C, "skin_dk": 0x9FB018, "helm": 0x8E9298, "helm_lt": 0xBEC2C8, "gold": 0xFFB41E, "horn": 0xF0DDB8,
    "mask": 0x5A2A28, "eye": 0xFFE040, "leather": 0x7A4A28, "leather_lt": 0x9A5E34, "strap": 0x4A3228, "kilt": 0x8A4426,
    "wood": 0x6A4028, "axe": 0x9498A4, "edge": 0xE4E6EA, "wrap": 0x4A3228, "brass": 0xB88A3A, "face": 0xB4683A,
    "axe_dk": 0x666A78, "socket": 0x474854,
    # v2: a light and a dark step of the masses
    "skin_lt": 0xD2E23C, "skin_sh": 0x849414, "helm_dk": 0x6C7078, "gold_dk": 0xD48E12, "horn_dk": 0xCDB78E,
    "leather_dk": 0x5E3820, "kilt_dk": 0x6C3420, "kilt_lt": 0xA2542E, "face_lt": 0xC87C48, "wood_lt": 0x86563A,
}
SKIN = ("skin_lt", "skin", "skin_dk")
LIMB = ("skin", "skin", "skin_dk")
LOW = ("skin", "skin_dk", "skin_sh")
IRON = ("helm_lt", "helm", "helm_dk")
HIDE = ("leather_lt", "leather", "leather_dk")
HORN = ("horn", "horn", "horn_dk")
GOLD = ("gold", "gold", "gold_dk")
KILT = ("kilt_lt", "kilt", "kilt_dk")

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.52, 0.14, 0.33
WAIST, NECK, TOP = 1.3, 2.0, 2.78
SH_X, SH_Y = 0.78, 2.0
# pose do papel (idle_shield / walk_shield): escudo redondo à frente do corpo no braço esquerdo; o machado de duas
# lâminas na mão direita, inclinado para a frente ao lado do escudo, com a cabeça por cima dele
ELBOW = {"L": (1.0, 1.55, 0.25), "R": (-1.05, 1.5, -0.15)}
WRIST = {"L": (0.62, 1.6, 0.8), "R": (-0.85, 1.18, 0.35)}
HAFT = Vector((-0.05, 0.7, 0.68)).normalized()
SKIRT_MID = 0.85

# sections (height, half width, half depth front, back)
CHEST = S.body([(1.22, 0.43, 0.45, 0.42), (1.5, 0.58, 0.54, 0.48), (1.84, 0.76, 0.62, 0.56), (2.04, 0.68, 0.52, 0.54),
                (2.2, 0.42, 0.36, 0.4)])
HIPS = S.body([(0.84, 0.4, 0.42, 0.42), (0.98, 0.46, 0.48, 0.48), (1.26, 0.47, 0.5, 0.47), (1.46, 0.55, 0.52, 0.47)])
SKIRT = S.body([(0.52, 0.7, 0.62, 0.6), (0.62, 0.71, 0.63, 0.61), (0.95, 0.6, 0.57, 0.55), (1.3, 0.5, 0.53, 0.5)])


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def soft(parts):
    for part in parts if isinstance(parts, (list, tuple)) else [parts]:
        H.soft(part, hem)


def head():
    """Steel helm in one skin (flared rim, crown) with the gold keel seated on it from brow to nape, the snout mask
    and its two tusks under the rim, thick cream horns."""
    S.loft("head", LIMB, [((0, 1.98, 0.03), 0.26, 0.24, 0.26), ((0, 2.14, 0.08), 0.27, 0.3, 0.26), ((0, 2.34, 0.08), 0.3, 0.31, 0.28)],
           sides=8, axis=Y)
    S.loft("head", IRON, [((0, 2.2, 0.0), 0.37, 0.24, 0.36), ((0, 2.3, 0.06), 0.4, 0.42, 0.4), ((0, 2.44, 0.08), 0.37, 0.39, 0.38),
                          ((0, 2.62, 0.07), 0.29, 0.3, 0.3), ((0, 2.74, 0.06), 0.15, 0.16, 0.16), ((0, 2.79, 0.06), 0.0, 0.0)],
           sides=8, axis=Y)
    # gold keel: a crescent drawn in the side plane, thick enough to read from above and from both flanks
    keel = [(0.5, 2.3), (0.47, 2.58), (0.3, 2.8), (0.06, 2.9), (-0.2, 2.82), (-0.38, 2.6), (-0.4, 2.34),
            (-0.26, 2.4), (-0.2, 2.6), (0.04, 2.72), (0.24, 2.6), (0.34, 2.36)]
    S.profile("head", "gold", keel, 0.24, origin=(0, 0, 0), u=Z, v=Y)
    # snout mask: a wedge pushed ahead of the rim
    S.hull("head", ("mask", "mask", "mask"), [Vector(p) for p in (
        (0.24, 2.32, 0.3), (-0.24, 2.32, 0.3), (0.2, 2.26, 0.5), (-0.2, 2.26, 0.5), (0.16, 2.06, 0.58), (-0.16, 2.06, 0.58),
        (0.24, 2.02, 0.3), (-0.24, 2.02, 0.3), (0.0, 2.2, 0.6))])
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.14, 2.36, 0.435), (0.14, 0.08, 0.06), bevel=0.012, axes=(X + Y * (0.3 * s), Y, Z))
        S.loft("head", HORN, [((s * 0.3, 2.5, 0.06), 0.14, 0.14), ((s * 0.56, 2.58, 0.06), 0.125, 0.12), ((s * 0.7, 2.8, 0.07), 0.085, 0.085),
                              ((s * 0.68, 3.04, 0.09), 0.0, 0.0)], sides=5)
        S.loft("head", "horn", [((s * 0.17, 2.12, 0.46), 0.08, 0.08), ((s * 0.31, 2.18, 0.63), 0.065, 0.065), ((s * 0.32, 2.42, 0.7), 0.0, 0.0)],
               sides=4)


def torso():
    S.loft("spine", HIDE, [CHEST(y) for y in (1.22, 1.5, 1.84, 2.04, 2.2)], sides=12, **CHEST.frame)
    # bandolier across the chest with two big pouches, an X of straps on the back
    S.band("spine", "strap", CHEST, [(0.44, 2.1), (0.06, 1.74), (-0.3, 1.4)], 0.2, lift=0.04)
    for t, tone in ((0.3, "leather_lt"), (0.64, "brass")):
        p, n = S.on(CHEST, 0.42 - 0.72 * t, 2.08 - 0.68 * t)
        S.box("spine", tone, p + n * 0.07, (0.26, 0.28, 0.14), bevel=0.035, axes=(X + Y, Y - X, n))
    for s in (-1, 1):
        S.band("spine", "strap", CHEST, [(s * 0.44, 2.1), (0.0, 1.76), (-s * 0.4, 1.4)], 0.2, face=-1, lift=0.04)
    S.loft("pelvis", ("skin_dk", "skin_dk", "skin_sh"), [HIPS(y) for y in (0.84, 0.98, 1.26, 1.46)], sides=12, **HIPS.frame)
    S.belt("pelvis", "brass", HIPS, 1.26, 1.45, lift=0.045)
    p, n = S.on(HIPS, 0.0, 1.36)
    S.box("pelvis", "helm_lt", p + n * 0.05, (0.34, 0.27, 0.1), bevel=0.04, taper=0.7)          # buckle
    soft(S.loft("pelvis", KILT, [SKIRT(y) for y in (0.52, 0.62, 0.95, 1.3)], sides=12, **SKIRT.frame))
    # leather flaps front and back, pointed: the kilt in panels
    for z, lean in ((0.6, 0.14), (-0.58, -0.14)):
        flap = S.profile("pelvis", "leather", [(0.27, 0.0), (-0.27, 0.0), (-0.24, -0.6), (0.0, -0.84), (0.24, -0.6)], 0.1,
                         origin=(0, 1.28, z * 0.88), u=X, v=(0, 1, -lean))
        soft(flap)


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((s * 0.29, HIP - 0.04, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE + 0.04, 0))
    S.limb(f"thigh.{side}", LIMB, hip, knee, (0.3, 0.33), (0.26, 0.28), swell=1.06)
    S.joint(f"shin.{side}", "skin_dk", knee, 0.27, 0.27, grow=1.12)
    S.limb(f"shin.{side}", LOW, knee, ankle, (0.27, 0.27), (0.24, 0.24), bend=(0, 0, -0.03), swell=1.2)
    S.joint(f"foot.{side}", "wrap", ankle, 0.26, 0.26, grow=1.1, squash=0.6)
    S.loft(f"foot.{side}", "wrap", [((x, 0.03, -0.24), 0.24, 0.16, 0.03), ((x, 0.03, -0.04), 0.31, 0.24, 0.03), ((x, 0.03, 0.26), 0.31, 0.15, 0.03),
                                    ((x, 0.03, 0.5), 0.24, 0.07, 0.03)], sides=6, side=X, front=Y, axis=Z)


def fist(side, grip, along, r=0.25):
    S.hull(f"forearm.{side}", "skin", S.ball(grip, (r, r * 0.85, r * 1.05), n=12, axis=along), jitter=0.06, seed=5)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * 0.8, 1.98, 0.0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up, LIMB, sh, 0.3, 0.3, grow=1.05)
    S.limb(up, SKIN, sh, elbow, (0.31, 0.31), (0.25, 0.26), swell=1.12)
    S.joint(fore, "skin_dk", elbow, 0.26, 0.27, grow=1.08)
    S.limb(fore, LIMB, elbow, wrist, (0.26, 0.26), (0.22, 0.22))
    S.lathe(fore, HIDE, elbow.lerp(wrist, 0.08), elbow.lerp(wrist, 0.56), [(0.27, 0.0), (0.33, 0.15), (0.3, 0.8), (0.25, 1.0)], sides=7)  # bracer
    # steel pauldron in two lames, each a bent plate with chamfered rims: the upper one light, from the neck over the
    # shoulder; the lower one darker, beaked outward. The upper arm stays in view under them
    S.loft(up, IRON, [((s * 0.4, 2.2, 0.0), 0.24, 0.07), ((s * 0.7, 2.37, 0.0), 0.35, 0.08), ((s * 0.98, 2.33, 0.0), 0.36, 0.08),
                      ((s * 1.15, 2.14, 0.0), 0.3, 0.07)], sides=6, side=Z)
    S.loft(up, ("helm", "helm", "helm_dk"), [((s * 0.96, 2.2, 0.0), 0.35, 0.08), ((s * 1.2, 2.1, 0.0), 0.34, 0.08),
                                             ((s * 1.33, 1.94, 0.0), 0.24, 0.07), ((s * 1.38, 1.8, 0.0), 0.0, 0.0)], sides=6, side=Z)


def blade(centre, out):
    """One crescent blade: a dark grey cheek out of the eye, then the broad light bit with its horns."""
    cheek = [(0.1, -0.2), (0.46, -0.54), (0.5, 0.0), (0.46, 0.54), (0.1, 0.2)]
    bit = [(0.4, -0.5), (0.62, -0.72), (0.76, -0.4), (0.8, 0.0), (0.76, 0.4), (0.62, 0.72), (0.4, 0.5), (0.46, 0.0)]
    S.profile("forearm.R", "axe", cheek, 0.2, origin=centre, u=out, v=HAFT)
    S.profile("forearm.R", "edge", bit, 0.14, origin=centre, u=out, v=HAFT)


def axe():
    """Double-bladed axe: a thick turned haft seen end to end, a dark eye block, two crescent blades with a broad
    light bit, held in the right fist leaning forward and outward, clear of the helm."""
    grip = Vector(WRIST["R"])
    butt, centre, top = grip - HAFT * 0.75, grip + HAFT * 1.15, grip + HAFT * 1.68
    S.lathe("forearm.R", ("wood_lt", "wood", "wood"), butt, top, [(0.13, 0.0), (0.15, 0.2), (0.13, 0.42), (0.14, 0.7), (0.12, 1.0)], sides=6)
    side = (Vector((1, 0, 0)) - HAFT * HAFT.x).normalized()
    S.loft("forearm.R", ("socket", "socket", "socket"), [(centre - HAFT * 0.34, 0.15, 0.17), (centre - HAFT * 0.24, 0.22, 0.21),
                                                         (centre + HAFT * 0.24, 0.22, 0.21), (centre + HAFT * 0.34, 0.15, 0.17)],
           sides=6, side=side, front=HAFT.cross(side))
    H.frustum("forearm.R", "gold", top - HAFT * 0.06, top + HAFT * 0.14, (0.14, 0.14), (0.03, 0.03), sides=6)
    H.frustum("forearm.R", "brass", butt - HAFT * 0.08, butt + HAFT * 0.1, (0.1, 0.1), (0.16, 0.16), sides=6)           # pommel
    for s in (-1, 1):
        blade(centre, side * s)
    fist("R", grip, HAFT)
    fist("L", Vector(WRIST["L"]) + Vector((0, 0, 0.04)), X)


def shield():
    """Round rust-leather shield, dark rim and a cream boss, in front of the body on the left forearm, tipped back
    (its face looks forward and up: the match camera sees it too)."""
    c, n = Vector((0.5, 1.62, 1.0)), Vector((0.2, 0.72, 0.66)).normalized()
    S.lathe("forearm.L", "socket", c - n * 0.12, c + n * 0.05, [(0.6, 0.0), (0.7, 0.3), (0.71, 0.75), (0.64, 1.0)], sides=10)
    S.lathe("forearm.L", "face", c, c + n * 0.15, [(0.6, 0.0), (0.58, 0.45), (0.34, 1.0)], sides=10)
    S.lathe("forearm.L", "horn", c + n * 0.1, c + n * 0.4, [(0.32, 0.0), (0.27, 0.4), (0.13, 0.85), (0.0, 1.0)], sides=6)


def make():
    head()
    torso()
    for s, side in S.SIDES:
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
