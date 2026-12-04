"""Jade Elder (n03M), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n03M.py OUT_ID=n03M-v2 tools/blender/hand_review.sh n03M biped

A stout elder built from shaped masses: the robe is one skin per bone on a shared body section (belly ahead, waist
drawn in under the belt, flared hem with a dark trim), toned by facet so the shoulders catch the light; the jade
breastplate is a chamfered slab in a darker setting and the tassets lie ON that body; the bead curtain is one flared drum cut longer at the front under a
concave lacquered hat with a turned finial; the urn is a turned jar on a chamfered carrying frame; sleeves flare to
a dark cuff over a shoulder cap and an elbow ball; the glaive is a tapered haft with a drawn, hooked jade blade.
Skeleton, joints, pose constants and the build keywords are the original's (tools/blender/units/n03M.py), unchanged.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's tones, plus a light / dark step of the big masses
    "navy": 0x3F4A62, "navy_dk": 0x2C2F3A, "jade": 0xC7D3C2, "jade_dk": 0x9FB19C, "bead": 0x2E9A6A, "bead_dk": 0x1F6F4C,
    "skin": 0xC09878, "skin_dk": 0xA37F62, "hat": 0x62D8A8, "hat_dk": 0x2E9A6A, "gold": 0xE8B430, "urn": 0x7A4332, "urn_dk": 0x5A2F23,
    "wood": 0x6A4028, "strap": 0x6B4830, "blade": 0x7CE4B8, "blade_dk": 0x2F9A6C, "black": 0x34323A, "pants": 0x303038, "tan": 0xD0A869,
    "navy_lt": 0x56637F, "urn_lt": 0x96553F, "wood_dk": 0x4A2B1A, "tan_dk": 0xA5834C, "hat_lt": 0x8AE8C0,
}
ROBE_T = ("navy_lt", "navy", "navy_dk")
URN_T = ("urn_lt", "urn", "urn_dk")

HIP, WAIST, NECK, TOP = 0.9, 1.4, 1.7, 2.5
KNEE, ANKLE, LEG_X = 0.5, 0.1, 0.34
# papel caster: glaive inclinada à frente na mão direita, a lâmina de jade passa à frente do chapéu, perto do eixo
# (usuário: a glaive passava por dentro do corpo: o cabo atravessava o barril do quadril) o pé da glaive vai para a
# FRENTE do barril e o cabo sobe por fora do tronco; mesma altura e mesmo comprimento
BOT, TIP = Vector((-1.0, 0.15, 0.3)), Vector((-0.45, 2.2, 1.15))
SH_R, ELBOW_R = (-0.5, 1.7, 0.0), (-0.8, 1.3, 0.25)
WRIST_R = tuple(BOT.lerp(TIP, 0.55))

# the robe: (height, half width, half depth front, half depth back)
ROBE = S.body([(0.40, 0.70, 0.60, 0.58), (0.56, 0.67, 0.58, 0.56), (0.98, 0.61, 0.56, 0.52), (1.13, 0.60, 0.57, 0.50),
               (1.30, 0.64, 0.61, 0.53), (1.50, 0.63, 0.57, 0.52), (1.66, 0.56, 0.47, 0.46), (1.80, 0.31, 0.28, 0.28)])
HAT_Z = -0.06


def hem(p):
    """A barra da túnica acompanha a coxa do seu lado; o topo fica na pelve."""
    k = max(0.0, min(0.65, (1.0 - p[1]) * 1.1))
    if k < 0.05:
        return {"pelvis": 1.0}
    return {"pelvis": 1 - k, "thigh.L" if p[0] > 0 else "thigh.R": k}


def head():
    # the face behind the beads: a tapered muzzle block, only its chin shows under the curtain
    S.loft("head", "skin", [((0, 1.5, 0.0), 0.17, 0.17), ((0, 1.66, 0.02), 0.23, 0.25, 0.21), ((0, 2.06, 0.0), 0.21, 0.21)],
           sides=7, axis=Y)
    # bead curtain: one flared drum, cut so it hangs longer over the face, split into two greens
    drum = S.lathe("head", "bead_dk", (0, 1.34, 0), (0, 2.12, 0),
                   [(0.36, 0.0), (0.4, 0.04), (0.385, 0.55), (0.35, 0.95), (0.3, 1.0)], sides=8)
    S.cut(drum, (0, 1.56, 0), (0, -1, -0.42))
    S.split(drum, (0, 1.84, 0), (0, 1, 0.12), tone="bead")
    # the lacquered hat: a thick brim edge, a concave cone, lighter on the facets the match camera sees
    S.lathe("head", "hat_dk", (0, 2.07, HAT_Z), (0, 2.16, HAT_Z), [(0.5, 0.0), (0.66, 0.35), (0.64, 1.0)], sides=8)
    cone = S.lathe("head", "hat", (0, 2.15, HAT_Z), (0, 2.54, HAT_Z), [(0.64, 0.0), (0.36, 0.42), (0.13, 0.9), (0.1, 1.0)], sides=8)
    S.split(cone, (0, 2.33, HAT_Z), (0, 1, 0), tone="hat_lt")                # a lighter crown: two clean rings of jade
    S.lathe("head", "gold", (0, 2.5, HAT_Z), (0, 2.68, HAT_Z), [(0.14, 0.0), (0.09, 0.3), (0.12, 0.6), (0.0, 1.0)], sides=6)


def torso():
    S.loft("spine", ROBE_T, [ROBE(y) for y in (1.36, 1.5, 1.66, 1.74, 1.8)], sides=12, **ROBE.frame)
    skirt = S.loft("pelvis", "navy", [ROBE(y) for y in (0.40, 0.56, 0.98, 1.13, 1.30, 1.42)], sides=12, **ROBE.frame)
    low, high = S.split(skirt, (0, 0.6, 0), (0, 1, 0))
    low["tone"] = "navy_dk"
    H.soft(low, hem)
    H.soft(high, hem)
    S.belt("pelvis", "strap", ROBE, 1.03, 1.23, lift=0.035)
    # jade breastplate: a flat slab in a darker setting, leaning back on the belly, every edge chamfered
    n = Vector((0, 0.22, 1)).normalized()
    axes = (X, n.cross(X), n)
    S.box("spine", "jade_dk", (0, 1.42, 0.5), (0.86, 0.58, 0.22), bevel=0.05, axes=axes, taper=0.94)
    S.box("spine", "jade", (0, 1.42, 0.56), (0.76, 0.48, 0.2), bevel=0.05, axes=axes, taper=0.88)
    for s in (-1, 1):      # tassets: one slab each, hung from the belt and swinging with the hem
        H.soft(S.band("pelvis", "jade", ROBE, [(s * 0.34, 1.08), (s * 0.37, 0.56)], 0.34, lift=0.11, sink=0.08), hem)


def urn():
    b, z = "spine", -0.68
    # carrying frame: a shelf and a backboard, chamfered
    S.box(b, "tan", (0, 1.12, z + 0.06), (0.92, 0.09, 0.84), bevel=0.03)
    S.box(b, "tan_dk", (0, 1.58, z + 0.4), (0.78, 0.94, 0.08), bevel=0.03, taper=0.9)
    S.lathe(b, URN_T, (0, 1.15, z), (0, 2.2, z),
            [(0.2, 0.0), (0.25, 0.03), (0.35, 0.3), (0.39, 0.55), (0.36, 0.72), (0.2, 0.9), (0.15, 0.94), (0.21, 1.0)], sides=10)
    S.lathe(b, "urn_dk", (0, 2.18, z), (0, 2.3, z), [(0.21, 0.0), (0.23, 0.5), (0.19, 1.0)], sides=10)
    S.lathe(b, "tan", (0, 2.28, z), (0, 2.38, z), [(0.17, 0.0), (0.15, 0.7), (0.1, 1.0)], sides=6)          # cork


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.04, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE + 0.04, 0))
    S.limb(f"thigh.{side}", "pants", hip, knee, (0.27, 0.27), (0.21, 0.23), swell=1.05)
    S.joint(f"shin.{side}", "pants", knee, 0.2, 0.2, grow=1.12)
    S.limb(f"shin.{side}", "skin", knee, ankle, (0.19, 0.2, 0.21), (0.15, 0.16), swell=1.1)
    S.loft(f"foot.{side}", "black", [((x, 0.1, -0.2), 0.13, 0.08), ((x, 0.11, -0.04), 0.2, 0.11), ((x, 0.1, 0.2), 0.21, 0.1),
                                     ((x, 0.07, 0.38), 0.13, 0.06)], sides=6, side=X, front=Y, axis=Z)


def sleeve(side, sh, elbow, wrist):
    """Shoulder cap on the pivot, upper sleeve, elbow ball, a sleeve that flares to a dark cuff."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector(sh), Vector(elbow), Vector(wrist)
    S.joint(up, ROBE_T, sh + Vector((0, 0.02, 0)), 0.21, 0.21, grow=1.2, squash=0.85)
    S.limb(up, "navy", sh, elbow, (0.2, 0.22), (0.19, 0.2), swell=1.06)
    S.joint(fore, "navy", elbow, 0.19, 0.19, grow=1.12)
    S.limb(fore, "navy", elbow, wrist, 0.19, 0.225, swell=1.0)
    d = (wrist - elbow).normalized()
    S.loft(fore, "navy_dk", [(wrist - d * 0.1, 0.235), (wrist + d * 0.04, 0.24), (wrist + d * 0.1, 0.17)], sides=8)
    return wrist, d


def arm_left():
    """Free hand: an open mitten hanging from the cuff, thumb ahead."""
    wrist, d = sleeve("L", (0.5, 1.7, 0), (0.78, 1.36, 0), (0.82, 0.98, 0.0))
    S.loft("forearm.L", "skin", [(wrist + d * 0.06, 0.1, 0.09), (wrist + d * 0.22, 0.13, 0.11), (wrist + d * 0.36, 0.09, 0.07)],
           sides=6, side=Z, front=X)
    S.loft("forearm.L", "skin_dk", [((0.8, 0.86, 0.1), 0.05), ((0.8, 0.7, 0.16), 0.035)], sides=4)             # thumb


def arm_right():
    elbow, wrist = Vector(ELBOW_R), Vector(WRIST_R)
    cuff, _ = sleeve("R", SH_R, ELBOW_R, tuple(elbow.lerp(wrist, 0.7)))
    # the fist: a chamfered block closed round the haft, knuckles outward
    d = (TIP - BOT).normalized()
    out = (Vector((-1, 0, 0)) - d * d.dot(Vector((-1, 0, 0)))).normalized()
    S.box("forearm.R", "skin", wrist + out * 0.04, (0.3, 0.34, 0.32), bevel=0.07, axes=(out, d, out.cross(d)))
    S.loft("forearm.R", "skin_dk", [(cuff, 0.13), (wrist, 0.12)], sides=6)                                      # wrist


def glaive():
    b = "forearm.R"
    d = (TIP - BOT).normalized()
    w = (X - d * d.dot(X)).normalized()             # across the blade: toward the body's midline
    # haft: a butt knob, a tapered pole, a dark socket under the blade
    S.loft(b, "wood", [(BOT, 0.12), (BOT + d * 0.04, 0.145), (BOT + d * 0.16, 0.145), (BOT + d * 0.24, 0.115), (TIP, 0.105)], sides=6)
    S.lathe(b, "blade_dk", TIP - d * 0.1, TIP + d * 0.16, [(0.14, 0.0), (0.2, 0.3), (0.2, 0.7), (0.15, 1.0)], sides=6)
    # jade blade: one drawn outline, straight back, bellied edge, the point on the haft's line (same reach as before)
    blade = [(0.1, 0.13), (0.34, 0.2), (0.74, 0.17), (1.035, 0.0), (0.8, -0.2), (0.48, -0.31), (0.24, -0.27), (0.1, -0.13)]
    S.profile(b, "blade", blade, 0.15, origin=TIP, u=d, v=w, bevel=0.04)
    hook = [(0.2, 0.1), (0.26, 0.42), (0.66, 0.52), (0.5, 0.3), (0.5, 0.1)]
    S.profile(b, "blade_dk", hook, 0.13, origin=TIP, u=d, v=w, bevel=0.03)


def barrel():
    b, c = "pelvis", Vector((-0.84, 0.76, 0))
    S.lathe(b, ("wood", "wood", "wood_dk"), c + Z * -0.47, c + Z * 0.27,
            [(0.17, 0.0), (0.21, 0.03), (0.28, 0.35), (0.28, 0.65), (0.21, 0.97), (0.17, 1.0)], sides=8)
    for z in (-0.3, 0.1):
        S.lathe(b, "strap", c + Z * (z - 0.06), c + Z * (z + 0.06), [(0.27, 0.0), (0.295, 0.2), (0.295, 0.8), (0.27, 1.0)], sides=8)


def make():
    head()
    torso()
    urn()
    arm_left()
    arm_right()
    glaive()
    barrel()
    for s, side in S.SIDES:
        leg(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((0.5, 1.7, 0), (0.78, 1.36, 0)), "forearm.L": ((0.78, 1.36, 0), (0.82, 0.9, 0)),
           "arm.R": (SH_R, ELBOW_R), "forearm.R": (ELBOW_R, WRIST_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.04), (s * LEG_X, 0.06, 0.4))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e a glaive cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("n03M", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
