"""Corrupted Annihilator (n027), lendária, geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/n027.py OUT_ID=n027-v2 tools/blender/hand_review.sh n027 biped

Arvore podre curvada, a mesma do original (tools/blender/units/n027.py): caveira de madeira clara com olhos verdes
inclinados, copa roxa recuada em dois tufos sobre galhos bifurcados, rasgo verde no topo, manto de folhas, bracos
longos com garras grandes (papel brute). O que muda e a construcao: tronco e bacia sao uma pele cada (peito a frente,
cintura recolhida), cada membro e um loft com barriga e uma junta modelada no pivo, a caveira e um casco desenhado
com sobrancelha e maxilar proprios, a copa sao blocos facetados de fundo cortado em tres tons, as folhas tem nervura.
Esqueleto, juntas e constantes de pose sao os do original, sem mudanca.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # a do original, mais um tom fundo de joia e de garra e a gola ferrugem do concept
    "wood": 0x7A5A3A, "wood_dk": 0x5C422E, "wood_lt": 0x9A7648, "purple": 0x9A4A8E, "purple_dk": 0x6A3466,
    "purple_lt": 0xB866A8, "claw": 0x8A4E7C, "claw_dk": 0x63345A, "green": 0x5CF030, "green_dp": 0x38B81E,
    "skull": 0xDCC47C, "skull_dk": 0xB09654, "mouth": 0x4A2430, "collar": 0x8E4A2C,
}
WOOD = ("wood_lt", "wood", "wood_dk")
DARK = ("wood", "wood_dk", "wood_dk")
PALE = ("wood_lt", "wood_lt", "wood")
LEAF = ("purple_lt", "purple", "purple_dk")
SHADE = ("purple", "purple", "purple_dk")
SH, EL, WR = (0.62, 2.05, 0.0), (0.98, 1.5, 0.3), (1.04, 1.0, 0.8)
HAT_Z = -0.5


def head():
    """Caveira de madeira: cranio largo em cima, macas do rosto, maxilar estreito; sobrancelha pesada que desce para o
    meio, olhos verdes inclinados embaixo dela, boca escura e barba em farpas."""
    pts = [(0, 2.82, 0.3)]
    for s in (-1, 1):
        pts += [(s * 0.2, 2.78, 0.18), (s * 0.22, 2.74, 0.46), (s * 0.37, 2.6, 0.5), (s * 0.37, 2.58, 0.14),
                (s * 0.15, 2.62, 0.62), (s * 0.34, 2.36, 0.56), (s * 0.33, 2.34, 0.16), (s * 0.2, 2.12, 0.6),
                (s * 0.22, 2.1, 0.22), (s * 0.12, 2.36, 0.66)]
    S.hull("head", ("skull", "skull", "skull_dk"), pts)
    for s in (-1, 1):
        S.hull("head", "skull_dk", [(s * 0.03, 2.5, 0.6), (s * 0.03, 2.6, 0.72), (s * 0.03, 2.66, 0.58), (s * 0.4, 2.64, 0.46),
                                    (s * 0.42, 2.76, 0.6), (s * 0.4, 2.78, 0.42)])                          # sobrancelha
        eye = [(s * 0.05, 2.42), (s * 0.33, 2.61), (s * 0.33, 2.49), (s * 0.1, 2.52)]                          # olho em fenda, sobe para fora
        S.hull("head", "green", [(x, y, z) for x, y in eye for z in (0.5, 0.66 - abs(x) * 0.2)])
    maw = [(-0.25, 2.35), (-0.12, 2.27), (0, 2.34), (0.12, 2.27), (0.25, 2.35), (0.2, 2.15), (-0.2, 2.15)]      # boca com presas
    S.profile("head", "mouth", maw, 0.16, origin=(0, 0, 0.59), u=S.X, v=S.Y)
    beard = [(-0.23, 2.19), (0.23, 2.19), (0.21, 2.0), (0.13, 2.07), (0.07, 1.9), (0, 2.03), (-0.07, 1.86), (-0.13, 2.07), (-0.21, 1.98)]
    S.profile("head", "skull_dk", beard, 0.18, origin=(0, 0, 0.56), u=S.X, v=S.Y)


def lump(c, radii, seed, n=20, tones=LEAF):
    """Um bloco da copa: casco facetado irregular, fundo cortado reto, topo claro / lado / fundo escuro."""
    obj = S.hull("spine", "purple", S.ball(c, radii, n), jitter=0.09, seed=seed)
    S.cut(obj, (c[0], c[1] - radii[1] * 0.45, c[2]), (0, -1, 0))
    return S.tritone(obj, tones)


def crown():
    """Copa roxa recuada em dois tufos sobre galhos bifurcados, unidos por um bloco baixo atras: a borda da frente
    fica atras do rosto. Rasgo verde no topo, entre os tufos (acento de lendaria). Poucos cipos, grossos."""
    z = HAT_Z
    for s in (-1, 1):
        S.loft("spine", WOOD, [((s * 0.26, 1.95, -0.16), 0.22), ((s * 0.4, 2.3, -0.2), 0.2), ((s * 0.56, 2.62, z + 0.14), 0.17),
                               ((s * 0.74, 3.0, z), 0.14)], sides=6)                                     # galho mestre
        S.loft("spine", PALE, [((s * 0.52, 2.5, z + 0.12), 0.13), ((s * 0.98, 2.72, z + 0.04), 0.11), ((s * 1.24, 2.98, z - 0.06), 0.09)],
               sides=5)                                                                                    # galho de fora
        lump((s * 0.8, 3.24, z), (0.64, 0.44, 0.62), 3 + s)
        lump((s * 1.3, 3.06, z - 0.12), (0.42, 0.32, 0.44), 7 + s, n=16, tones=SHADE)
        lump((s * 0.5, 3.12, z - 0.46), (0.48, 0.34, 0.46), 11 + s, n=16, tones=SHADE)
        for x, dz, low in ((1.5, -0.12, 2.36), (0.95, 0.42, 2.5)):                                         # cipos
            S.loft("spine", "purple_dk", [((s * x, 3.0, z + dz), 0.13), ((s * (x + 0.03), 2.7, z + dz + 0.03), 0.1),
                                          ((s * x, low, z + dz), 0.0)], sides=4)
    lump((0, 3.04, z - 0.2), (0.46, 0.28, 0.48), 5, n=16, tones=SHADE)
    S.hull("spine", ("green", "green", "green_dp"), [(0, 3.2, z + 0.34), (0.2, 3.24, z + 0.1), (-0.2, 3.24, z + 0.1),
                                                     (0.05, 3.5, z + 0.02), (-0.05, 3.44, z - 0.2), (0.14, 3.22, z - 0.5),
                                                     (-0.14, 3.22, z - 0.5), (0, 3.34, z - 0.56)])       # rasgo: crista verde
    for s in (-1, 1):       # labios do rasgo, levantados
        S.loft("spine", "green", [((s * 0.14, 3.24, z + 0.06), 0.1, 0.17), ((s * 0.3, 3.56, z - 0.1), 0.0)], sides=4)


def leaf(bone, tone, top, tip, w):
    """Folha do manto com nervura: secao em losango (aresta para fora), larga a 45% e fechando em ponta."""
    mid = tuple(top[i] * 0.55 + tip[i] * 0.45 for i in range(3))
    S.loft(bone, tone, [(top, w * 0.45, 0.05), (mid, w, 0.09), (tip, 0.0)], sides=4, shape="point")


def cape():
    """Manto de folhas grandes em fileiras sobrepostas, um tom por fileira."""
    rows = (("spine", 2.26, 1.62, -0.3, -0.62, (-0.4, 0.0, 0.4), "purple", 0.25),
            ("spine", 1.92, 1.22, -0.4, -0.76, (-0.56, -0.19, 0.19, 0.56), "purple_dk", 0.23),
            ("pelvis", 1.54, 0.86, -0.5, -0.86, (-0.38, 0.0, 0.38), "purple", 0.24),
            ("pelvis", 1.18, 0.56, -0.58, -0.9, (-0.2, 0.2), "purple_lt", 0.22))
    for bone, y0, y1, z0, z1, xs, tone, w in rows:
        for x in xs:
            leaf(bone, tone, (x, y0, z0), (x * 1.15, y1, z1), w)


def torso():
    S.loft("spine", WOOD, [((0, 1.36, -0.04), 0.33, 0.27, 0.26), ((0, 1.62, 0.0), 0.4, 0.33, 0.28), ((0, 1.92, 0.04), 0.58, 0.4, 0.34),
                           ((0, 2.12, 0.06), 0.57, 0.36, 0.36), ((0, 2.3, 0.04), 0.34, 0.26, 0.28)], sides=10, axis=S.Y)
    S.loft("pelvis", DARK, [((0, 0.96, 0.0), 0.28, 0.25), ((0, 1.14, 0.0), 0.43, 0.32, 0.3), ((0, 1.46, -0.02), 0.36, 0.29, 0.27)],
           sides=10, axis=S.Y)
    gem = [(0, 1.93, 0.3), (0, 1.44, 0.24), (0, 1.8, 0.53), (0, 1.56, 0.43)]
    for s in (-1, 1):
        gem += [(s * 0.18, 1.8, 0.3), (s * 0.12, 1.56, 0.24)]
    S.hull("spine", ("green", "green", "green_dp"), gem)                                                    # joia: cristal de aresta
    collar = S.loft("spine", "collar", [((0, 2.14, 0.0), 0.5, 0.36, 0.34), ((0, 2.34, -0.02), 0.5, 0.36, 0.36),
                                        ((0, 2.62, -0.06), 0.38, 0.3, 0.3)], sides=10, axis=S.Y)
    S.cut(collar, (0, 2.4, 0.0), (0, 1, 0.7))                                                               # gola: alta atras, baixa na frente
    S.loft("pelvis", "purple_dk", [((0, 1.34, 0.28), 0.22, 0.06), ((0, 1.1, 0.32), 0.17, 0.06), ((0, 0.8, 0.3), 0.0)], sides=4)
    cape()


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = S.mirror(SH, s), S.mirror(EL, s), S.mirror(WR, s)
    S.loft(a, WOOD, [((s * 0.56, 2.16, -0.02), 0.2), ((s * 0.8, 2.4, -0.04), 0.16), ((s * 0.98, 2.56, -0.06), 0.09)], sides=5)   # toco de galho no ombro
    S.joint(a, LEAF, sh, 0.36, 0.3, grow=1.12)                                                              # musgo no eixo do ombro
    S.limb(a, WOOD, sh, el, 0.27, 0.22, swell=1.12, bend=(s * 0.03, 0, -0.03))
    mid = tuple(p * 0.45 + q * 0.55 for p, q in zip(sh, el))
    S.limb(a, "purple_dk", sh, mid, 0.36, 0.3)                                                              # manga de musgo ate meio braco
    S.joint(a, DARK, el, 0.24, 0.24, grow=1.2, n=12)                                                        # no do cotovelo
    S.limb(f, PALE, el, wr, 0.22, (0.3, 0.27), swell=1.12, bend=(s * 0.04, 0, -0.02), sides=7)
    x = wr[0]
    palm = []
    for o in (-1, 1):
        palm += [(x + o * 0.28, 1.1, 0.68), (x + o * 0.29, 1.06, 0.98), (x + o * 0.37, 0.86, 0.76), (x + o * 0.379, 0.9, 1.004),
                 (x + o * 0.3, 0.76, 0.82), (x + o * 0.28, 0.78, 1.0)]
    S.hull(f, ("claw", "claw", "claw_dk"), palm)                                                            # mao
    for dx in (-0.25, 0.0, 0.25):       # tres garras em gancho, abrindo; a ponta fica onde o original a pos (a pega e medida aqui)
        tip = (x, 0.22, wr[2] + 0.52) if dx == 0 else (x + dx * 1.42, 0.212, wr[2] + 0.427)      # a do meio avanca mais
        S.loft(f, ("claw", "claw_dk", "claw_dk"), [((x + dx, 0.82, 0.9), 0.13), ((x + dx * 1.2, 0.48, 1.1), 0.12),
                                                   ((x + dx * 1.34, 0.33, 1.25), 0.075), (tip, 0.0)], sides=4)


def legs():
    for s, side in S.SIDES:
        hip, knee, ankle = (s * 0.3, 1.3, 0.0), (s * 0.45, 0.62, 0.0), (s * 0.56, 0.1, 0.0)
        S.limb(f"thigh.{side}", WOOD, hip, knee, (0.33, 0.32), 0.23, swell=1.1, bend=(s * 0.03, 0, 0.04))
        S.joint(f"shin.{side}", PALE, (knee[0], knee[1], 0.05), 0.23, 0.22, grow=1.15, n=12)                # no do joelho
        S.loft(f"shin.{side}", DARK, [(knee, 0.22), ((s * 0.5, 0.38, -0.02), 0.19), ((s * 0.55, 0.2, 0.0), 0.23), (ankle, 0.32, 0.3, 0.26)],
               sides=8)                                                                                     # canela que abre em raiz
        x = s * 0.57
        foot = []
        for o in (-1, 1):
            foot += [(x + o * 0.26, 0.0, -0.26), (x + o * 0.2, 0.22, -0.16), (x + o * 0.33, 0.0, 0.22), (x + o * 0.22, 0.26, 0.1),
                     (x + o * 0.22, 0.0, 0.46), (x + o * 0.14, 0.14, 0.44)]
        S.hull(f"foot.{side}", DARK, foot)
        for dx in (-0.2, 0.0, 0.2):     # raizes
            S.loft(f"foot.{side}", "wood_dk", [((x + dx * 0.6, 0.08, 0.3), 0.11, 0.09), ((x + dx * 1.3, 0.07, 0.52), 0.09, 0.07),
                                               ((x + dx * 1.8, 0.02, 0.74), 0.0)], sides=4)


def make():
    head()
    crown()
    torso()
    legs()
    for s, side in S.SIDES:
        arm(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * 0.3, 1.2, 0), (s * 0.45, 0.62, 0))
        out[f"shin.{side}"] = ((s * 0.45, 0.62, 0), (s * 0.56, 0.1, 0))
        out[f"foot.{side}"] = ((s * 0.56, 0.1, 0), (s * 0.58, 0.08, 0.5))
    return out


H.build("n027", "biped", PALETTE, make, joints())
