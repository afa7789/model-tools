"""Visionário (e00G), padrão de geometria v2: o mesmo ex-mineiro cego da mata de tools/blender/units/e00G.py (venda de
linho, capacete de mina com musgo e galhinhos, musgo nos ombros e nas costas, macacão de lona, lanterna de mineiro
acesa na corrente sobre o ombro direito), com as massas refeitas como peles únicas: tronco e quadril em loft, juntas
sobre os pivôs, peitilho e musgo deitados na superfície do tronco, capacete e lanterna torneados.

    UNIT_SCRIPT=tools/v2/units/e00G.py OUT_ID=e00G-v2 tools/blender/hand_review.sh e00G biped

Esqueleto, pose, corrente e argola da lanterna (de onde o grip é medido) são os do original, sem mudança.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # os tons do original, mais um passo claro ou escuro das massas grandes
    "skin": 0xC8987A, "skin_dk": 0x9A6E56, "beard": 0xA8A294, "blind": 0xE2D6B8, "blind_dk": 0xA8987A,
    "helmet": 0x9A8A52, "helmet_dk": 0x5E5434, "lamp_dead": 0x3A3632, "moss": 0x6AA83E, "moss_dk": 0x3E6E2A,
    "twig": 0x6E4E30, "leaf": 0x9ACB4E, "canvas": 0x7A6444, "canvas_dk": 0x54452F, "shirt": 0x6E8290,
    "pants": 0x4E4636, "boot": 0x3E3028, "sole": 0x261E1A, "belt": 0x5A3E26, "buckle": 0xB89040, "pouch": 0x8A6A3C,
    "steel": 0x8A8A90, "steel_dk": 0x4E4A52, "frame": 0x3A3834, "brass": 0xC09A44, "glow": 0xFFCE3A,
    "glow_lt": 0xFFF2A8,
    "shirt_lt": 0x8296A2, "shirt_dk": 0x58697A, "helmet_lt": 0xB0A064, "pants_lt": 0x5E5644, "pants_dk": 0x3E382C,
    "brass_dk": 0x8E6E2C, "beard_dk": 0x86806F,
}
SHIRT = ("shirt_lt", "shirt", "shirt_dk")
PANTS = ("pants_lt", "pants", "pants_dk")
HELMET = ("helmet_lt", "helmet", "helmet_dk")
MOSS = ("moss", "moss", "moss_dk")
BRASS = ("brass", "brass", "brass_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.12, 0.56, 0.17, 0.26, 0.30
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.62, 2.0, 0.74, 1.5, 1.04
EL_Z, WR_Z = -0.06, 0.16                                # braço livre: cotovelo atrás, punho à frente
# papel shoulder: a mão direita segura a corrente à frente do ombro; a lanterna fica erguida atrás da cabeça,
# puxada para o centro (lê dos dois lados), no mesmo lugar e altura da antiga bola
ELBOW_R, HAND_R, LAMP = (-0.82, 1.56, 0.16), (-0.56, 1.98, 0.42), (-0.16, 2.74, -0.62)
LAMP_W, LAMP_LOW, LAMP_TOP = 0.3, 2.3, 3.2              # meia largura, pé e argola

# tronco: (altura, meia largura, meia profundidade à frente, atrás): cintura recolhida, peito à frente, ombro largo
CHEST = S.body([(1.12, 0.32, 0.27, 0.26), (1.5, 0.39, 0.32, 0.29), (1.82, 0.55, 0.43, 0.31), (2.0, 0.6, 0.45, 0.31),
                (2.1, 0.5, 0.39, 0.28), (2.2, 0.27, 0.31, 0.19)])
PELVIS = S.body([(0.8, 0.31, 0.25, 0.25), (0.92, 0.41, 0.32, 0.32), (1.2, 0.39, 0.31, 0.3), (1.3, 0.35, 0.28, 0.27)])
FACE = [(0.2, 0.0), (0.16, 0.16), (0.0, 0.21), (-0.16, 0.16), (-0.2, 0.0), (-0.14, -0.17), (0.14, -0.17)]     # metros
HEAD_Z = 0.16


def face_ring(y, k, z=HEAD_Z):
    return ((0, y, z), [(a * k, b * k) for a, b in FACE])


def patch(tone, outline, face=1, lift=0.04):
    """Peça deitada no tronco (peitilho, musgo das costas): casco dos pontos da superfície (x, altura)."""
    pts = []
    for x, t in outline:
        p, n = S.on(CHEST, x, t, face)
        pts += [p + n * lift, p - n * 0.08]
    return S.hull("spine", tone, pts)


def twig(bone, a, b, bend=(0, 0, 0)):
    """Galhinho que brota do musgo: haste afinada e curva, e uma folha em losango na ponta."""
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    S.limb(bone, "twig", a, b, 0.05, 0.022, bend=bend, sides=5)
    S.loft(bone, "leaf", [(b - d * 0.03, 0.02, 0.012), (b + d * 0.09, 0.085, 0.03), (b + d * 0.24, 0.0, 0.0)], sides=4, shape="point")


def clump(bone, centre, radii, seed, n=12, tone=MOSS):
    """Tufo de musgo: casco facetado e irregular."""
    return S.hull(bone, tone, S.ball(centre, radii, n=n), jitter=0.12, seed=seed)


def head():
    S.loft("head", "skin", [face_ring(1.98, 0.7), face_ring(2.08, 0.96), face_ring(2.3, 1.02), face_ring(2.42, 0.96)], axis=Y)
    S.loft("head", "skin_dk", [((0, 2.24, 0.35), 0.035, 0.03), ((0, 2.1, 0.42), 0.065, 0.05), ((0, 2.05, 0.37), 0.045, 0.02)],
           sides=4, shape="point")                                                                             # nariz
    # barba: uma cunha larga no queixo que afina até a ponta sobre o peito
    S.loft("head", ("beard", "beard", "beard_dk"),
           [((0, 2.13, 0.27), 0.2, 0.1), ((0, 2.02, 0.33), 0.2, 0.11), ((0, 1.86, 0.37), 0.12, 0.07), ((0, 1.72, 0.36), 0.035, 0.03)], sides=6)
    # venda: faixa de linho em volta do rosto, de bordas chanfradas, nó e duas pontas caídas na nuca
    S.loft("head", "blind", [face_ring(2.2, 1.07), face_ring(2.225, 1.15), face_ring(2.32, 1.15), face_ring(2.35, 1.07)], axis=Y)
    S.box("head", "blind_dk", (0, 2.27, -0.07), (0.16, 0.13, 0.1), bevel=0.03)
    S.limb("head", "blind_dk", (0.03, 2.25, -0.09), (0.1, 1.96, -0.3), (0.075, 0.028), (0.05, 0.02), bend=(0.03, 0, -0.06), shape="rect")
    S.limb("head", "blind_dk", (-0.03, 2.25, -0.09), (-0.12, 2.02, -0.25), (0.065, 0.028), (0.045, 0.02), bend=(-0.03, 0, -0.05), shape="rect")
    # capacete de mina: aba curta escura (a venda aparece), calota torneada e amassada (o topo sai do eixo)
    z = HEAD_Z - 0.02
    S.loft("head", "helmet_dk", [((0, 2.385, z), 0.25, 0.26), ((0, 2.41, z), 0.3, 0.32, 0.29), ((0, 2.45, z), 0.27, 0.28, 0.27)], sides=10, axis=Y)
    S.loft("head", HELMET, [((0, 2.43, z), 0.245, 0.25), ((0, 2.53, z), 0.235, 0.24), ((0.01, 2.62, z - 0.01), 0.18, 0.19),
                            ((0.03, 2.68, z - 0.02), 0.09, 0.1)], sides=10, axis=Y)
    S.box("head", "lamp_dead", (0, 2.52, 0.37), (0.15, 0.13, 0.09), bevel=0.03, taper=0.75)                   # lâmpada do capacete, apagada
    clump("head", (0.04, 2.67, 0.07), (0.21, 0.08, 0.19), seed=5, n=10)                                      # musgo no topo
    twig("head", (0.05, 2.66, 0.08), (0.2, 2.98, -0.06), bend=(0.04, 0, 0.03))
    twig("head", (-0.08, 2.62, 0.12), (-0.24, 2.86, 0.26), bend=(-0.03, 0.02, 0))


def torso():
    S.loft("spine", SHIRT, [CHEST(y) for y in (1.12, 1.5, 1.82, 2.0, 2.1, 2.2)], sides=12, **CHEST.frame)
    # peitilho do macacão: uma placa de lona deitada no peito, e o bolso
    patch("canvas", [(-0.27, 1.2), (0.27, 1.2), (-0.29, 1.5), (0.29, 1.5), (-0.27, 1.8), (0.27, 1.8), (-0.2, 1.88), (0.2, 1.88)])
    p, n = S.on(CHEST, 0.0, 1.56)
    S.box("spine", "canvas_dk", p + n * 0.05, (0.26, 0.2, 0.06), bevel=0.02, axes=(X, n.cross(X), n), taper=0.85)
    for s in (-1, 1):
        S.band("spine", "canvas_dk", CHEST, [(s * 0.2, 1.84), (s * 0.36, 2.07)], 0.12)                         # suspensórios
        S.band("spine", "canvas_dk", CHEST, [(s * 0.36, 2.07), (s * 0.28, 1.7), (s * 0.2, 1.36)], 0.12, face=-1)
        clump("spine", (s * 0.47, 2.15, 0.0), (0.25, 0.13, 0.28), seed=11 + s)                                 # musgo nos ombros
        clump("spine", (s * 0.42, 1.98, -0.27), (0.17, 0.14, 0.1), seed=21 + s, n=10, tone="moss_dk")
    twig("spine", (0.46, 2.1, -0.05), (0.66, 2.46, -0.2), bend=(0.04, 0, 0.03))
    twig("spine", (0.32, 2.08, -0.12), (0.36, 2.4, -0.34), bend=(-0.03, 0, -0.03))
    twig("spine", (-0.18, 1.9, -0.32), (-0.3, 2.2, -0.56), bend=(0.03, 0.03, 0))
    patch("moss", [(-0.22, 1.48), (0.24, 1.5), (-0.3, 1.7), (0.31, 1.66), (-0.27, 1.88), (0.3, 1.86), (0.02, 1.42)], face=-1, lift=0.06)
    S.loft("pelvis", PANTS, [PELVIS(y) for y in (0.8, 0.92, 1.2, 1.3)], sides=12, **PELVIS.frame)
    S.belt("pelvis", "belt", PELVIS, 1.13, 1.28, lift=0.035)
    p, n = S.on(PELVIS, 0.0, 1.205)
    S.box("pelvis", "buckle", p + n * 0.04, (0.17, 0.15, 0.06), bevel=0.02, axes=(X, Y, n))
    for x, size in ((0.3, 0.22), (-0.3, 0.2)):
        p, n = S.on(PELVIS, x, 1.05)
        across = Y.cross(n).normalized()
        S.box("pelvis", "pouch", p + n * 0.05, (size, size * 1.1, 0.13), bevel=0.03, axes=(across, Y, n), taper=0.85)
        S.box("pelvis", "belt", p + n * 0.06 + Y * size * 0.36, (size * 1.08, size * 0.42, 0.14), bevel=0.02, axes=(across, Y, n))


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    x = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.02, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.joint(t, "pants", hip, 0.23, 0.23, grow=1.0)
    S.limb(t, PANTS, hip, knee, (0.23, 0.26, 0.25), (0.17, 0.19), bend=(s * 0.02, 0, 0.03), swell=1.08)
    S.joint(sh, "pants", knee, 0.17, 0.18, grow=1.08)
    S.hull(sh, "canvas_dk", S.ball((x, KNEE + 0.01, 0.15), (0.14, 0.16, 0.08), n=10))                         # joelheira de lona
    S.limb(sh, "pants", knee, ankle + Vector((0, 0.04, 0)), (0.17, 0.19), (0.14, 0.15), bend=(0, 0, -0.02), swell=1.12)
    S.loft(sh, "canvas_dk", [((x, ANKLE + 0.02, -0.01), 0.165, 0.18), ((x, ANKLE + 0.13, -0.01), 0.2, 0.215),
                             ((x, ANKLE + 0.17, -0.01), 0.17, 0.185)], sides=8, axis=Y)                        # barra dobrada sobre a bota
    # bota de mina: cano, peito do pé que cai até a biqueira, sola sobre o chão (min_y 0)
    S.limb(f, "boot", (x, ANKLE + 0.07, -0.02), (x, 0.08, -0.03), (0.15, 0.16), (0.17, 0.19, 0.18))
    S.loft(f, "boot", [((x, 0.17, -0.2), 0.14, 0.1, 0.09), ((x, 0.2, 0.04), 0.17, 0.14, 0.12), ((x, 0.16, 0.3), 0.165, 0.09, 0.08),
                       ((x, 0.13, 0.47), 0.11, 0.06, 0.05)], sides=6, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.045, z), w, 0.045) for z, w in ((-0.25, 0.14), (-0.2, 0.18), (0.3, 0.18), (0.5, 0.12))],
           shape="rect", side=X, front=Y, axis=Z)


def arm(side, sh, el, wrist, back):
    """Ombro sobre o pivô, braço da camisa, cotoveleira de lona, manga dobrada e antebraço nu: igual nos dois braços."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wrist, back = Vector(sh), Vector(el), Vector(wrist), Vector(back)
    S.joint(up, SHIRT, sh, 0.2, 0.2, grow=1.12)
    S.limb(up, "shirt", sh, el, (0.19, 0.2), (0.145, 0.155), swell=1.06)
    S.joint(fore, "shirt_dk", el, 0.145, 0.15, grow=1.08, n=12)
    d = (wrist - el).normalized()
    out = (back - d * back.dot(d)).normalized()
    S.box(fore, "canvas_dk", el + out * 0.11, (0.21, 0.25, 0.11), bevel=0.04, axes=(d.cross(out), d, out), taper=0.7)   # cotoveleira de lona
    S.loft(fore, "shirt", [(el + d * 0.03, 0.15), (el + d * 0.17, 0.18), (el + d * 0.2, 0.15)], sides=8)        # manga dobrada
    S.limb(fore, "skin", el, wrist, 0.14, 0.115, swell=1.18)


def arm_left():
    wr = Vector((EL_X, WR_Y, WR_Z))
    arm("L", (SH_X, SH_Y + 0.03, 0), (EL_X, EL_Y, EL_Z), wr, (0, 0, -1))
    # mão aberta, tateando: palma que alarga até os nós, dedos juntos dobrados à frente, polegar
    S.loft("forearm.L", "skin", [(wr + Vector((0, 0.03, 0)), 0.07, 0.085), (wr + Vector((0, -0.14, 0.04)), 0.075, 0.125),
                                 (wr + Vector((0, -0.25, 0.1)), 0.06, 0.11), (wr + Vector((0, -0.31, 0.17)), 0.035, 0.07)], sides=6)
    S.limb("forearm.L", "skin_dk", wr + Vector((-0.02, -0.06, 0.08)), wr + Vector((-0.05, -0.17, 0.21)), 0.045, 0.028, sides=5)


def arm_right():
    el, hand = Vector(ELBOW_R), Vector(HAND_R)
    arm("R", (-SH_X, SH_Y + 0.03, 0), el, el.lerp(hand, 0.72), (-1, 0, 0))
    # punho fechado na corrente: bloco chanfrado, nós para a frente, polegar deitado ao longo dela
    haft = (chain_mid() - hand).normalized()
    side = haft.cross(Z).normalized()
    knuck = side.cross(haft).normalized()
    S.box("forearm.R", "skin", hand, (0.27, 0.29, 0.3), bevel=0.06, axes=(side, haft, knuck))
    S.limb("forearm.R", "skin_dk", hand + knuck * 0.14 - haft * 0.1, hand + knuck * 0.13 + haft * 0.13, 0.055, 0.04, sides=5)


def chain_mid():
    return Vector(HAND_R).lerp(Vector((LAMP[0], LAMP_TOP, LAMP[2])), 0.45) + Vector((0, 0.18, 0.06))


def lantern():
    """Lanterna de mineiro acesa (o acento quente): pé e chapéu de latão torneados, vidro amarelo vivo em barril
    entre quatro montantes de ferro. A corrente e a argola são as do original: o grip é medido nelas."""
    hand, (x, _, z), w = Vector(HAND_R), LAMP, LAMP_W
    ring = Vector((x, LAMP_TOP - 0.06, z))
    S.lathe("forearm.R", BRASS, (x, LAMP_LOW, z), (x, LAMP_LOW + 0.14, z), [(w * 0.62, 0.0), (w * 0.94, 0.3), (w, 0.7), (w * 0.86, 1.0)], sides=8)
    glass = S.lathe("forearm.R", "glow", (x, LAMP_LOW + 0.1, z), (x, 2.92, z), [(w * 0.8, 0.0), (w * 0.88, 0.45), (w * 0.8, 1.0)], sides=8)
    S.split(glass, (x, 2.62, z), (0, 1, 0), tone="glow_lt")
    for dx, dz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):                                                         # montantes
        c = Vector((x + dx * w * 0.68, 0, z + dz * w * 0.68))
        S.loft("forearm.R", "frame", [((c.x, LAMP_LOW + 0.1, c.z), 0.035), ((c.x + dx * 0.012, 2.6, c.z + dz * 0.012), 0.04),
                                      ((c.x, 2.93, c.z), 0.035)], sides=4, axis=Y)
    S.lathe("forearm.R", BRASS, (x, 2.88, z), (x, 3.07, z), [(w * 0.9, 0.0), (w * 1.02, 0.14), (w * 0.94, 0.3), (w * 0.5, 0.72), (w * 0.26, 1.0)],
            sides=8)                                                                                             # chapéu
    pts = [hand.lerp(chain_mid(), t / 4) for t in range(4)] + [chain_mid().lerp(ring, t / 4) for t in range(5)]
    for k in range(len(pts) - 1):                                                                                # corrente: elos alternados
        H.frustum("forearm.R", "steel" if k % 2 else "steel_dk", pts[k], pts[k + 1], (0.06, 0.03) if k % 2 else (0.03, 0.06),
                  (0.06, 0.03) if k % 2 else (0.03, 0.06), sides=4)
    H.frustum("forearm.R", "frame", (x, 3.06, z), (x, LAMP_TOP, z), (0.1, 0.04), (0.1, 0.04), sides=4)               # argola


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    lantern()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.4, 0)), "spine": ((0, 1.4, 0), (0, 2.1, 0)), "head": ((0, 2.1, 0), (0, 2.72, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), (EL_X, EL_Y, EL_Z))
    out["forearm.L"] = ((EL_X, EL_Y, EL_Z), (EL_X, WR_Y, WR_Z))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


H.build("e00G", "biped", PALETTE, make, joints())
