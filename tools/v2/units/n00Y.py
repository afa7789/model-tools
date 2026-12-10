"""Elder Blademaster (n00Y), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n00Y.py OUT_ID=n00Y-v2 tools/blender/hand_review.sh n00Y biped

Same rig family, joints, pose constants, grip word, build call and base tones as tools/blender/units/n00Y.py (the
game lays its own tint over them: data/models.tsv, column tint). Nothing the original does not have: high collar,
snout mask with one glass eye, kettle hat with a wide pale brim and a crown of five thick points, brass plates on
chest and back, dark pauldrons with a brass rim, belted bell coat open at the front with two pouches, pale bracers,
tall boots with knee cops, and the sword on the right shoulder: brass grip, dark engine housing with its exhaust,
a thick single-edged blade with the pale edge on top (kin to n006's katana: same swordsman, the elder form).
Construction: one skin per mass, a joint on every pivot, drawn sections, three tones per mass.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons de base do original, sem mudança; embaixo, um degrau claro e um escuro de cada massa
    "teal": 0x6A4470, "teal_dk": 0x4E3556, "dark": 0x3E2E46, "brass": 0xB48A40, "mask": 0x8B2A3A,
    "glove": 0xCDDC9E, "black": 0x2E3036, "blade": 0x6FD6F8, "blade_lt": 0xC4F0FA, "blue": 0x38A6F0, "belt": 0x2C2A30,
    "brim": 0xEADCAA, "brim_dk": 0xC9B67E, "crown": 0xF0BE38,
    "teal_lt": 0x815689, "dark_sh": 0x30233A, "brass_lt": 0xD0A65A, "brass_dk": 0x8A6529,
    "mask_lt": 0xA63C4C, "mask_dk": 0x641C2A, "glove_lt": 0xE0EBB8, "glove_dk": 0xA3B677,
    "black_lt": 0x3E424C, "black_dk": 0x23252A, "brim_lt": 0xF5EBC8, "crown_lt": 0xF8D260, "crown_dk": 0xC3921F,
    "blade_dk": 0x46A8D0,
}
COAT = ("teal_lt", "teal", "teal_dk")
SKIRT = ("teal", "teal_dk", "dark")
SLEEVE = ("teal_lt", "teal", "teal_dk")
PANTS = ("teal_dk", "teal_dk", "dark")
BRASS = ("brass_lt", "brass", "brass_dk")
MASK = ("mask_lt", "mask", "mask_dk")
GLOVE = ("glove_lt", "glove", "glove_dk")
BLACK = ("black_lt", "black", "black_dk")
PLATE = ("dark", "dark", "dark_sh")
BRIM = ("brim_lt", "brim", "brim_dk")
CROWN = ("crown_lt", "crown", "crown_dk")

# p3: elfo esguio mas de armadura: pernas mais longas (quadril 0,95 -> 1,2), tronco estreito, braços 0,17 -> 0,12
HIP, KNEE, ANKLE, LEG_X = 1.2, 0.7, 0.14, 0.15
WAIST, NECK, TOP = 1.5, 2.05, 2.7
SH_X, SH_Y = 0.42, 2.0
EL_L, WR_L = (0.46, 1.6, -0.03), (0.47, 1.25, 0.07)
SKIRT_MID = 1.15
# pose do papel shoulder (idle_shoulder / walk_shoulder): a direita segura o punho-motor à frente do peito, a lâmina
# deita na ombreira direita e aponta para trás e para cima (30 graus: deitada, a câmera de partida a lê inteira).
# V2 (playtest pós-beta-5): com a mão no peito (cotovelo -0.64, 1.52, 0.12) a linha da espada passava pelo ombro e o
# motor e a lâmina entravam na ombreira e na manga; a aba larga do chapéu tira o vão por cima do ombro. O braço sobe
# e abre (mesmo comprimento, antebraço na mesma direção: a pega R não muda) e a lâmina passa por fora da aba, ~0,1 m
# acima da ombreira
ELBOW_R, HAND_R = (-0.85, 1.9, 0.315), (-0.71, 2.18, 0.675)
AIM = Vector((-0.08, 0.5, -0.86)).normalized()
EDGE_UP = Vector((0, 0.86, 0.5))

# torso sections: waist in, chest out, shoulders sloping; front is +z
CHEST = S.body([(1.28, 0.225, 0.185, 0.175), (1.45, 0.215, 0.18, 0.17), (1.62, 0.245, 0.205, 0.185),
                (1.84, 0.31, 0.235, 0.21), (2.03, 0.32, 0.225, 0.205), (2.16, 0.22, 0.165, 0.16)])


def parts(made):
    return made if isinstance(made, list) else [made]


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    k = min(1.0, (SKIRT_MID - p[1]) / 0.28)
    return {"pelvis": 1.0 - 0.55 * k, "thigh.L" if p[0] > 0 else "thigh.R": 0.55 * k}


def soft_coat(made):
    for piece in parts(made):
        H.soft(piece, hem)


def head():
    # neck and standing collar: open at the throat, flared at the back, so the mask hangs in its V
    S.limb("spine", "teal_dk", (0, 2.10, 0.0), (0, 2.28, 0.02), 0.145, 0.13, sides=7)
    collar = [((0, 1.99, 0), S.pleated(0.27, 0.22, 0.24, folds=8, gap=44, apex=0.15)),
              ((0, 2.11, 0), S.pleated(0.31, 0.24, 0.30, folds=8, gap=44, apex=0.12)),
              ((0, 2.31, 0), S.pleated(0.34, 0.27, 0.38, folds=8, gap=46, apex=0.10))]
    S.loft("head", "teal", collar, sides=8)
    # the dark hood the mask sits in, snug under the hat
    S.hull("head", "teal_dk", S.ball((0, 2.31, 0.02), (0.235, 0.20, 0.21), n=10))
    # mask: the original's snout, one red wedge from the brow down and forward to a blunt muzzle
    mask = [(0, 2.50, 0.10), (0, 2.46, 0.27), (0, 2.31, 0.42), (0, 2.14, 0.44), (0, 2.04, 0.24), (0, 2.08, 0.08)]
    for s in (-1, 1):
        mask += [(s * 0.17, 2.46, 0.12), (s * 0.18, 2.40, 0.21), (s * 0.12, 2.29, 0.37),
                 (s * 0.09, 2.15, 0.40), (s * 0.07, 2.07, 0.24), (s * 0.10, 2.09, 0.08)]
    S.hull("head", MASK, mask)
    # the one glass eye, on the unit's left as in the original, in a dark socket
    c, n = Vector((0.095, 2.37, 0.285)), Vector((0.35, 0.2, 0.9)).normalized()
    S.loft("head", "mask_dk", [(tuple(c - n * 0.03), 0.075, 0.085), (tuple(c + n * 0.012), 0.066, 0.075)],
           sides=6, axis=n)
    S.loft("head", "blue", [(tuple(c), 0.05, 0.058), (tuple(c + n * 0.035), 0.036, 0.042)], sides=6, axis=n)
    # kettle hat: one turned skin, the wide pale brim a disc in plan, its under side a tone down
    hat = [(2.80, 0.0), (2.775, 0.10), (2.70, 0.21), (2.56, 0.29), (2.535, 0.35), (2.49, 0.50), (2.455, 0.565),
           (2.43, 0.555), (2.415, 0.46), (2.43, 0.30), (2.45, 0.0)]
    S.loft("head", BRIM, [((0, y, 0), r) for y, r in hat], sides=12, axis=Y)
    # the crown: a gold band round the dome and five thick points leaning out
    S.loft("head", CROWN, [((0, 2.54, 0), 0.32), ((0, 2.59, 0), 0.355), ((0, 2.68, 0), 0.33),
                           ((0, 2.715, 0), 0.24)], sides=10, axis=Y)
    for i in range(5):
        a = math.radians(90 + i * 72)
        d = Vector((math.cos(a), 0, math.sin(a)))
        base, tip = Vector((0, 2.64, 0)) + d * 0.265, Vector((0, 2.96, 0)) + d * 0.35
        S.loft("head", CROWN, [(tuple(base), 0.115, 0.085), (tuple(base.lerp(tip, 0.4) + d * 0.02), 0.085, 0.06),
                               (tuple(tip), 0.0, 0.0)], sides=4, axis=tip - base, side=Y.cross(d), front=d)


def torso():
    S.loft("spine", COAT, [CHEST(t) for t in (1.28, 1.45, 1.62, 1.84, 2.03, 2.16)], sides=10, **CHEST.frame)
    S.plate("spine", "brass", CHEST,
            [(-0.285, 2.02), (0.285, 2.02), (0.30, 1.90), (0.16, 1.74), (0, 1.68), (-0.16, 1.74), (-0.30, 1.90)],
            face=1, lift=0.03, sink=0.05)                                                     # brass bib
    S.plate("spine", "brass", CHEST,
            [(-0.27, 2.02), (0.27, 2.02), (0.28, 1.90), (0.15, 1.76), (-0.15, 1.76), (-0.28, 1.90)],
            face=-1, lift=0.03, sink=0.05)                                                    # brass back plate
    # belt and buckle
    S.belt("pelvis", "belt", CHEST, 1.40, 1.545, lift=0.035, sides=10)
    S.box("pelvis", "brass", (0, 1.47, 0.215), (0.15, 0.10, 0.055), bevel=0.012)
    for s in (-1, 1):               # the two belt pouches, hung on the hips
        S.box("pelvis", BRASS, (s * 0.285, 1.33, 0.05), (0.13, 0.24, 0.22), bevel=0.03, taper=0.8,
              axes=(Z, Y, Vector((s, 0.15, 0))))
    # inner robe seen through the coat's front V
    S.loft("pelvis", ("teal_dk", "teal_dk", "dark"),
           [((0, 1.42, 0.01), 0.17, 0.10, 0.06), ((0, 1.12, 0.015), 0.19, 0.11, 0.06),
            ((0, 0.72, 0.01), 0.17, 0.09, 0.05)], sides=8, axis=Y)


def coat():
    """Casaco com cintura e abas em sino até o joelho, aberto na frente, em dois valores como o original."""
    def sec(y, w, f, b):
        return ((0, y, 0), S.pleated(w, f, b, folds=8, deep=0.05, gap=26, apex=0.28))

    soft_coat(S.loft("pelvis", COAT, [sec(1.46, 0.235, 0.195, 0.19), sec(1.20, 0.285, 0.235, 0.245),
                                      sec(0.98, 0.345, 0.275, 0.295)], sides=8))
    soft_coat(S.loft("pelvis", SKIRT, [sec(0.99, 0.343, 0.274, 0.293), sec(0.84, 0.405, 0.31, 0.345),
                                       sec(0.72, 0.45, 0.335, 0.38)], sides=8))


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        th, sh, ft = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
        S.joint(th, PANTS, (x, HIP + 0.02, 0), (0.14, 0.145), (0.13, 0.135), grow=1.15)
        S.loft(th, PANTS, [((x, KNEE, 0), 0.115, 0.12), ((x, KNEE + 0.22, 0.004), 0.135, 0.14),
                           ((x, HIP + 0.03, 0), 0.15, 0.155)], sides=8)
        S.joint(sh, "brass_dk", (x, KNEE, 0.02), 0.10, 0.12, grow=1.12)
        S.hull(sh, BRASS, [  # knee cop: a drawn plate on the pivot, pointed at the front
            (x - 0.115, KNEE + 0.10, 0.02), (x + 0.115, KNEE + 0.10, 0.02),
            (x - 0.105, KNEE - 0.10, 0.02), (x + 0.105, KNEE - 0.10, 0.02),
            (x - 0.07, KNEE + 0.07, 0.14), (x + 0.07, KNEE + 0.07, 0.14),
            (x - 0.05, KNEE - 0.06, 0.16), (x + 0.05, KNEE - 0.06, 0.16), (x, KNEE + 0.02, 0.18)])
        # boot: one shaft with a flared cuff, an ankle on its pivot and a drawn toe
        S.loft(sh, ("black_lt", "black", "black_dk"),
               [((x, KNEE + 0.02, 0.0), 0.125, 0.135), ((x, KNEE - 0.055, 0.0), 0.145, 0.155),
                ((x, KNEE - 0.17, 0.0), 0.115, 0.125), ((x, ANKLE + 0.16, 0.005), 0.10, 0.11),
                ((x, ANKLE + 0.01, 0.0), 0.115, 0.125)], sides=8)
        S.joint(ft, BLACK, (x, ANKLE, 0.01), 0.115, 0.12, grow=1.15, axis=Y)
        S.sweep(ft, ("black_lt", "black", "black_dk"),
                [((x, ANKLE + 0.01, 0.02), 0.115, 0.11), ((x, 0.19, 0.10), 0.12, 0.125),
                 ((x, 0.09, 0.28), 0.112, 0.10), ((x, 0.06, 0.44), 0.08, 0.05)], side=X)
        S.box(ft, "belt", (x, 0.024, 0.18), (0.235, 0.042, 0.46), bevel=0.012, taper=0.82)   # sole


def arms():
    """Esquerdo pende e balança; direito dobrado, a mão fechada no cabo do punho-motor à frente do peito."""
    el, wr = Vector(EL_L), Vector(WR_L)
    S.joint("arm.L", "teal_dk", (SH_X, SH_Y, 0), (0.11, 0.115), (0.10, 0.105), grow=1.2)
    S.limb("arm.L", SLEEVE, (SH_X, SH_Y + 0.03, 0), tuple(el), (0.115, 0.12), (0.095, 0.10), sides=8)
    S.joint("forearm.L", "glove_dk", tuple(el), 0.10, 0.095, grow=1.12)
    S.loft("forearm.L", GLOVE, [((el.x, el.y + 0.01, el.z), 0.105, 0.11),
                                (tuple(el.lerp(wr, 0.14)), 0.12, 0.125),
                                (tuple(el.lerp(wr, 0.62)), 0.095, 0.10),
                                (tuple(el.lerp(wr, 1.0)), 0.08, 0.085)], sides=8)
    d = (wr - el).normalized()
    fist = tuple(wr + d * 0.13)
    S.hull("forearm.L", BLACK, S.ball(fist, (0.095, 0.115, 0.10), n=10, axis=d))
    S.hull("forearm.L", "black_dk", S.ball(tuple(wr + d * 0.02), (0.09, 0.055, 0.085), n=8, axis=d))

    el, hand = Vector(ELBOW_R), Vector(HAND_R)
    S.joint("arm.R", "teal_dk", (-SH_X, SH_Y, 0), (0.11, 0.115), (0.10, 0.105), grow=1.2)
    S.limb("arm.R", SLEEVE, (-SH_X, SH_Y + 0.03, 0), tuple(el), (0.115, 0.12), (0.095, 0.10), sides=8)
    S.joint("forearm.R", "glove_dk", tuple(el), 0.10, 0.095, grow=1.12)
    S.loft("forearm.R", GLOVE, [((el.x, el.y, el.z), 0.105, 0.11),
                                (tuple(el.lerp(hand, 0.16)), 0.12, 0.125),
                                (tuple(el.lerp(hand, 0.66)), 0.095, 0.10),
                                (tuple(el.lerp(hand, 1.0)), 0.085, 0.09)], sides=8)
    cross = AIM.cross(EDGE_UP).normalized()
    S.hull("forearm.R", BLACK, S.ball(tuple(hand), (0.095, 0.125, 0.10), n=10, axis=AIM))
    S.box("forearm.R", "black_dk", tuple(hand + cross * 0.07 + AIM * 0.02), (0.07, 0.12, 0.10),
          bevel=0.012, axes=(cross, AIM, EDGE_UP))


def pauldron(s):
    """A faceted shell falling over the shoulder (on the spine bone, as the original), dark, with a brass rim."""
    d = Vector((s * 0.30, -0.30, 0.0)).normalized()
    top = Vector((s * 0.30, 2.20, -0.01))
    pts = S.ring_points([(tuple(top), 0.05, 0.06), (tuple(top + d * 0.12), 0.15, 0.19),
                         (tuple(top + d * 0.27), 0.20, 0.245), (tuple(top + d * 0.37), 0.20, 0.235)],
                        sides=8, side=X, front=Z, axis=d)
    S.hull("spine", PLATE, pts)
    rim = top + d * 0.375
    S.loft("spine", "brass", [(tuple(rim - d * 0.02), 0.21, 0.245), (tuple(rim + d * 0.015), 0.222, 0.258),
                              (tuple(rim + d * 0.05), 0.20, 0.235)], sides=8, side=X, front=Z, axis=d)


BLADE = [(0.225, 0.0), (0.07, 0.08), (-0.13, 0.08), (-0.205, 0.035), (-0.205, -0.035), (-0.13, -0.08), (0.07, -0.08)]
BLADE_TONE = ("blade_lt", "blade", "blade_dk", "blade_dk", "blade_dk", "blade", "blade_lt")   # per section edge


def sword():
    """Espada 1,4x no ombro: cabo e pomo de latão, motor escuro no punho com o escape, lâmina grossa de um gume
    (seção desenhada: o fio claro em cima, as faces ciano, o dorso um tom abaixo)."""
    f, hand = "forearm.R", Vector(HAND_R)
    cross = AIM.cross(EDGE_UP).normalized()

    def at(d, up=0.0):
        return tuple(hand + AIM * d + EDGE_UP * up)

    S.hull(f, BRASS, S.ball(at(-0.37), (0.115, 0.09, 0.115), n=10, axis=AIM))                 # pomo
    S.loft(f, BRASS, [(at(-0.34), 0.07), (at(-0.16), 0.085), (at(0.05), 0.075), (at(0.22), 0.09)],
           sides=6, axis=AIM)                                                                 # cabo
    # motor no punho: um bloco desenhado, mais alto atrás, a frente chanfrada para a lâmina
    S.hull(f, BLACK, [hand + AIM * d + EDGE_UP * u + cross * (k * w)
                      for d, u, w in ((0.17, 0.16, 0.13), (0.17, -0.17, 0.13), (0.24, 0.215, 0.17), (0.24, -0.20, 0.17),
                                      (0.46, 0.225, 0.17), (0.46, -0.21, 0.17), (0.56, 0.17, 0.11), (0.56, -0.17, 0.11))
                      for k in (-1, 1)])
    S.loft(f, BRASS, [(at(0.33, 0.17), 0.07), (at(0.33, 0.30), 0.06), (at(0.33, 0.37), 0.08)],
           sides=6, axis=EDGE_UP, side=AIM)                                                   # escape
    rings = [(d, k, lift) for d, k, lift in ((0.50, 0.92, 0.0), (1.25, 1.0, 0.0), (1.85, 0.95, 0.0),
                                             (2.07, 0.68, -0.02), (2.18, 0.32, -0.035))]
    blade = [(at(d, lift), [(u * k, v * min(1.0, k * 1.15) * 1.15) for u, v in BLADE]) for d, k, lift in rings]
    blade.append((at(2.23, -0.04), [(0.0, 0.0)] * len(BLADE)))       # a ponta cai para o dorso, como a katana do n006
    S.sweep(f, "blade", blade, side=EDGE_UP, paint=lambda k, i: BLADE_TONE[i])


def make():
    head()
    torso()
    coat()
    legs()
    arms()
    for s in (-1, 1):
        pauldron(s)
    sword()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), EL_L)
    out["forearm.L"] = (EL_L, WR_L)
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


# a espada mudou de pegada (era ponta para baixo): a lâmina vai da mão para trás e para cima, sobre o ombro direito
H.build("n00Y", "biped", PALETTE, make, joints(), hand="R:0.17,-1.8,1.05",
        own_arm=True, faced=True, dropped=(0.85, -0.25, 0.35))
