"""Guarda do Bosque (e009), padrão de geometria v2: a forma sênior da Dríade (e006). Mesma gente-cervo da mata (pele
lavanda, pernas de cervo com jarrete e casco fendido, olhos verde-limão, verde vivo como acento, corda dourada), agora
ancião e de pé em duas pernas: crânio de cervo com galhada creme larga, poncho de pelo castanho de barra rasgada, cajado
de cogumelo aceso inclinado à frente na mão direita (papel caster).

    UNIT_SCRIPT=tools/v2/units/e009.py OUT_ID=e009-v2 tools/blender/hand_review.sh e009 biped

Esqueleto, pose e as duas pontas do cajado (de onde o grip é medido) são os de tools/blender/units/e009.py.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # os tons do original, mais os tons de topo e de meio de cada massa
    "skull": 0xEFE6CE, "skull_md": 0xD6CAAA, "bone_dk": 0x9A8E78, "socket": 0x4A3A4E, "eye": 0xCCE040,
    "antler": 0xE6D8B0, "antler_dk": 0xC4B288,
    "cloak_lt": 0x8E6840, "cloak": 0x7A5634, "cloak_dk": 0x54391F, "rope": 0xB9A24A,
    "skin_lt": 0xB08CCC, "skin": 0x9A78B8, "skin_dk": 0x7A5690, "leg": 0x6A4478, "hoof": 0x3A2440, "hoof_lt": 0x553660,
    "belt": 0x4E3322, "loin": 0x8C7A3C, "loin_dk": 0x6A5C2C, "jar": 0xC09A52, "jar_dk": 0x6A4A2A,
    "staff": 0x5E3D26, "staff_lt": 0x7A5230, "glow": 0x4FE85A, "glow_lt": 0xB6FFB0, "cap": 0x2FB84A, "cap_dk": 0x1E7A36,
}
BONE = ("skull", "skull_md", "bone_dk")
ANTLER = ("antler", "antler", "antler_dk")
CLOAK = ("cloak_lt", "cloak", "cloak_dk")
SKIN = ("skin_lt", "skin", "skin_dk")
HAUNCH = ("skin", "skin_dk", "leg")
WOOD = ("staff_lt", "staff", "staff")

HIP, KNEE, ANKLE, LEG_X = 1.15, 0.58, 0.24, 0.3
KNEE_Z, ANKLE_Z = -0.12, -0.02
WAIST, NECK, TOP = 1.5, 2.15, 2.7
SH_X, SH_Y = 0.5, 1.95
# pose do papel (caster): cajado inclinado à frente na mão direita, cogumelo aceso ACIMA do ombro e perto do centro
BUTT, TIP = (-0.62, 0.3, -0.2), (-0.22, 2.7, 1.0)
EL_R, WR_R = (-0.68, 1.5, -0.06), (-0.44, 1.5, 0.38)       # cotovelo atrás, punho à frente no cajado
EL_L, WR_L = (0.62, 1.45, -0.06), (0.64, 1.02, 0.1)

PELVIS = S.body([(0.96, 0.24, 0.2, 0.2), (1.1, 0.36, 0.27, 0.28), (1.34, 0.35, 0.26, 0.27), (1.56, 0.32, 0.24, 0.25)])
CHEST = S.body([(1.5, 0.32, 0.24, 0.25), (1.74, 0.42, 0.3, 0.29), (1.96, 0.5, 0.33, 0.31), (2.12, 0.28, 0.22, 0.22)])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def skull():
    """Crânio de cervo esculpido: caixa craniana, arcos das órbitas, focinho longo que desce para a frente; órbitas
    escuras nos lados com o brilho verde-limão dentro; mandíbula mais escura por baixo."""
    S.loft("head", SKIN, [((0, 2.06, 0), 0.17), ((0, 2.26, -0.02), 0.15), ((0, 2.44, -0.05), 0.14)], sides=7)       # pescoço
    pts = []
    for s in (-1, 1):
        pts += [(s * 0.11, 2.42, -0.24), (s * 0.14, 2.66, -0.22), (s * 0.2, 2.54, -0.1), (s * 0.06, 2.8, -0.06), (0, 2.56, -0.3), (s * 0.24, 2.68, 0.1),
                (s * 0.21, 2.42, 0.08), (s * 0.13, 2.73, 0.16), (s * 0.12, 2.54, 0.44), (s * 0.11, 2.36, 0.38),
                (s * 0.065, 2.32, 0.78), (s * 0.055, 2.22, 0.74)]
    S.mass("head", BONE, pts)
    S.loft("head", "bone_dk", [((0, 2.34, 0.02), 0.15, 0.07), ((0, 2.24, 0.34), 0.1, 0.06), ((0, 2.17, 0.64), 0.05, 0.04)], sides=5)   # mandíbula
    for s in (-1, 1):
        S.hull("head", "socket", S.ball((s * 0.185, 2.57, 0.2), (0.07, 0.085, 0.11), n=10))
        S.hull("head", "eye", S.ball((s * 0.225, 2.575, 0.22), (0.045, 0.05, 0.06), n=8))


def antlers():
    """Galhada creme, larga e aberta: viga grossa numa pele só e quatro esgalhos grossos por lado."""
    for s in (-1, 1):
        beam = [((0.1, 2.64, -0.05), 0.13), ((0.36, 2.8, -0.12), 0.12), ((0.66, 2.98, -0.2), 0.1), ((0.98, 3.22, -0.28), 0.045)]
        S.loft("head", ANTLER, [((s * p[0], p[1], p[2]), r) for p, r in beam], sides=5)
        tines = (((0.2, 2.7, -0.06), (0.22, 2.98, 0.38), 0.09),         # esgalho de testa, para a frente
                 ((0.38, 2.8, -0.12), (0.34, 3.26, 0.12), 0.09),
                 ((0.66, 2.96, -0.2), (0.6, 3.34, -0.3), 0.085),
                 ((0.8, 3.06, -0.24), (1.0, 3.02, -0.66), 0.08))        # esgalho de fora, para trás
        for a, b, r in tines:
            S.limb("head", "antler_dk", S.mirror(a, s), S.mirror(b, s), r, 0.035, sides=5)


def oval(y, w, f, b, n=12, tear=None, z0=0.0):
    """Um anel do poncho: oval de n pontos na altura y; `tear` desce cada ponto (barra rasgada)."""
    out = []
    for i in range(n):
        a = (i + 0.5) * 2 * math.pi / n
        drop = tear[i] if tear else 0.0
        out.append((w * math.sin(a), y - drop, z0 + (f if math.cos(a) > 0 else b) * math.cos(a)))
    return out


def poncho():
    """Poncho de pelo numa pele só: gola alta, ombros largos, uma faixa larga de corda e a barra rasgada (mais comprida
    atrás e nos lados); por baixo dele, a capa escura das costas até os joelhos."""
    hem = [1.46, 1.64, 1.74, 1.78, 1.52, 1.36, 1.44, 1.6, 1.78, 1.72, 1.58, 1.5]        # i = 0 e 11 à frente, 5 e 6 atrás; alto nos lados: os braços saem
    tear = [1.8 - y for y in hem]
    sag = [t * 0.25 for t in tear]                                                      # a corda cede com a barra
    rings = [oval(2.36, 0.2, 0.2, 0.2), oval(2.24, 0.36, 0.3, 0.32), oval(2.14, 0.6, 0.4, 0.42), oval(2.02, 0.68, 0.45, 0.47),
             oval(1.92, 0.7, 0.49, 0.51, tear=sag), oval(1.81, 0.7, 0.5, 0.53, tear=sag), oval(1.8, 0.68, 0.5, 0.55, tear=tear),
             oval(1.86, 0.46, 0.3, 0.32)]
    S.skin("spine", CLOAK, rings, paint=lambda k, i: "rope" if k == 4 else "cloak_dk" if k == 6 else None)
    S.ring("spine", "cloak_dk", (0, 2.3, -0.02), Y, 0.23, 0.1, segments=9, sides=5)                               # gola enrolada
    S.sheet("pelvis", "cloak_dk", [[(-0.46, 1.66, -0.34), (0, 1.66, -0.4), (0.46, 1.66, -0.34)],
                                   [(-0.44, 1.2, -0.42), (0, 1.16, -0.5), (0.44, 1.2, -0.42)],
                                   [(-0.3, 0.86, -0.46), (0, 0.62, -0.52), (0.3, 0.86, -0.46)]], thick=0.08)


def torso():
    S.loft("pelvis", SKIN, [PELVIS(y) for y in (0.96, 1.1, 1.34, 1.56)], sides=10, **PELVIS.frame)
    S.loft("spine", SKIN, [CHEST(y) for y in (1.5, 1.74, 1.96, 2.12)], sides=10, **CHEST.frame)
    S.belt("pelvis", "belt", PELVIS, 1.32, 1.5, lift=0.045, sides=10)
    # tanga oliva: cunha larga do cinto até os joelhos, ponta rasgada para um lado
    S.loft("pelvis", ("loin", "loin", "loin_dk"), [((0, 1.46, 0.3), 0.25, 0.05), ((0, 1.0, 0.35), 0.2, 0.045), ((0.05, 0.68, 0.35), 0.04, 0.03)],
           shape="rect", axis=Y)
    # jarro de barro no quadril esquerdo, com a faixa clara de corda
    S.lathe("pelvis", "jar_dk", (0.46, 1.0, 0.08), (0.46, 1.36, 0.08), [(0.1, 0.0), (0.17, 0.2), (0.18, 0.75), (0.13, 1.0)], sides=7)
    S.lathe("pelvis", "jar", (0.46, 1.1, 0.08), (0.46, 1.28, 0.08), [(0.15, 0.0), (0.2, 0.2), (0.2, 0.8), (0.15, 1.0)], sides=7)


def arm(side, sh, el, wrist):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wrist = Vector(sh), Vector(el), Vector(wrist)
    S.joint(up, "skin", sh, 0.16, 0.16, grow=1.0)
    S.limb(up, SKIN, sh, el, (0.16, 0.17), (0.125, 0.13), swell=1.06)
    S.joint(fore, "skin_dk", el, 0.13, 0.13, grow=1.12, n=12)
    S.limb(fore, ("skin", "skin_dk", "skin_dk"), el, wrist, 0.13, 0.105, swell=1.2)


def arm_hang():
    """Braço esquerdo (+x), pendurado: pulseira de corda e a mão grande aberta, em cunha."""
    wr = Vector(WR_L)
    arm("L", (SH_X, SH_Y, 0), EL_L, wr)
    S.loft("forearm.L", "rope", [(wr + Vector((0, 0.13, -0.04)), 0.12), (wr + Vector((0, 0.08, -0.02)), 0.14), (wr + Vector((0, 0.01, 0)), 0.12)], sides=7)
    tip = wr + Vector((0, -0.34, 0.08))
    S.loft("forearm.L", SKIN, [(wr + Vector((0, 0.02, 0)), 0.07, 0.1), (wr.lerp(tip, 0.45), 0.075, 0.15), (wr.lerp(tip, 0.8), 0.065, 0.13),
                               (tip, 0.03, 0.06)], sides=6)
    S.limb("forearm.L", "skin", wr + Vector((-0.02, -0.08, 0.1)), wr + Vector((-0.06, -0.22, 0.2)), 0.055, 0.03, sides=5)   # polegar


def arm_staff():
    """Braço direito (-x) dobrado à frente; o cajado de cogumelo passa pela mão, inclinado para a frente e para o centro."""
    arm("R", (-SH_X, SH_Y, 0), EL_R, lerp(EL_R, WR_R, 0.9))
    b, t = Vector(BUTT), Vector(TIP)
    haft = (t - b).normalized()
    side = haft.cross(Z).normalized()
    knuck = side.cross(haft).normalized()
    if knuck.z < 0:
        knuck = -knuck
    S.box("forearm.R", "skin", b.lerp(t, 0.5), (0.27, 0.27, 0.3), bevel=0.06, axes=(side, haft, knuck))       # punho fechado no cajado
    # cajado de galho: a ponta de baixo é a do original (o grip mede dali); acima dela, um galho torto que engrossa
    # num nó sob a mão e abre em forquilha sob o cogumelo
    H.frustum("forearm.R", "staff", BUTT, lerp(BUTT, TIP, 0.1), (0.1, 0.1), (0.1, 0.1), sides=6)
    bow = side * 0.05
    S.loft("forearm.R", WOOD, [(b.lerp(t, 0.09), 0.1), (b.lerp(t, 0.26) + bow, 0.115), (b.lerp(t, 0.42) - bow * 0.6, 0.1),
                               (b.lerp(t, 0.6) + bow * 0.5, 0.12), (b.lerp(t, 0.72), 0.13), (b.lerp(t, 0.8), 0.09)], sides=6)
    for k in (-1, 1):                                                                                           # forquilha
        S.limb("forearm.R", "staff", b.lerp(t, 0.7), b.lerp(t, 0.9) + side * (k * 0.27), 0.085, 0.04, bend=side * (k * 0.1), sides=5)
    # cogumelo: pé aceso em bulbo, chapéu em cúpula; o topo claro é a peça do original
    S.lathe("forearm.R", "glow", b.lerp(t, 0.74), b.lerp(t, 0.92), [(0.09, 0.0), (0.16, 0.3), (0.17, 0.6), (0.12, 1.0)], sides=7)
    S.lathe("forearm.R", ("cap", "cap_dk", "cap_dk"), b.lerp(t, 0.885), b.lerp(t, 0.98), [(0.2, 0.0), (0.3, 0.2), (0.3, 0.55), (0.28, 1.0)], sides=8)
    H.frustum("forearm.R", "glow_lt", lerp(BUTT, TIP, 0.98), lerp(BUTT, TIP, 1.05), (0.28, 0.28), (0.1, 0.1), sides=8)


def leg(s, side):
    """Perna de cervo: anca grossa, jarrete com a ponta para trás, canela fina, tufo e casco fendido."""
    th, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.05, 0)), Vector((x, KNEE, KNEE_Z)), Vector((x, ANKLE, ANKLE_Z))
    S.joint(th, "skin_dk", hip, 0.23, 0.23, grow=1.05)
    S.limb(th, HAUNCH, hip, knee, (0.22, 0.25, 0.25), (0.15, 0.16), bend=(0, 0, 0.05), swell=1.1)
    S.hull(sh, "leg", [*S.ball(knee, 0.17, n=12), knee + Vector((0, 0.1, -0.24))])                             # jarrete
    S.limb(sh, ("skin_dk", "leg", "leg"), knee, ankle + Vector((0, 0.08, 0)), (0.15, 0.16), (0.115, 0.12), swell=1.12)
    S.loft(f, "skin_dk", [((x, 0.5, ANKLE_Z), 0.12), ((x, 0.36, ANKLE_Z), 0.17), ((x, 0.26, ANKLE_Z + 0.02), 0.13)], sides=7, axis=Y)   # tufo
    pts = []
    for k in (-1, 1):
        pts += [(x + k * 0.12, 0.3, -0.13), (x + k * 0.15, 0.0, -0.14), (x + k * 0.17, 0.0, 0.1), (x + k * 0.13, 0.27, 0.06),
                (x + k * 0.11, 0.0, 0.32), (x + k * 0.08, 0.1, 0.31)]
    hoof = S.hull(f, "hoof", pts)
    for part in S.split(hoof, (x, 0.1, 0.12), (1, 0, 0), gap=0.06):                                            # casco fendido
        S.tritone(part, ("hoof_lt", "hoof", "hoof"))
    S.box(f, "hoof", (x, 0.11, -0.04), (0.14, 0.16, 0.16), bevel=0.04)                                           # fecha a fenda atrás


def make():
    skull()
    antlers()
    poncho()
    torso()
    arm_hang()
    arm_staff()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    out["arm.L"] = ((SH_X, SH_Y, 0), EL_L)
    out["forearm.L"] = (EL_L, WR_L)
    out["arm.R"] = ((-SH_X, SH_Y, 0), EL_R)
    out["forearm.R"] = (EL_R, WR_R)
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, ANKLE_Z))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, ANKLE_Z), (s * LEG_X, 0.08, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo
H.build("e009", "biped", PALETTE, make, joints(), dropped=DROPPED, flat=True)
