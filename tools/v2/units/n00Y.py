"""Elder Blademaster (n00Y), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n00Y.py OUT_ID=n00Y-v2 tools/blender/hand_review.sh n00Y biped

Same rig family, joints, pose constants, grip word and build call as tools/blender/units/n00Y.py. Construction: the
coat is one drawn bell (pleated sections, open V at the front, soft on the thighs) over a built torso with a brass
bib; the pauldrons are faceted shells with a turned brass rim; the hat is one swept oval brim (short at the front so
the mask reads from the match camera) with a gold band and five large crown spikes; the mask is a drawn wedge with a
socketed eye. Shoulders, elbows, wrists, knees and ankles carry joint masses, the sword is a diamond-section blade
with a pale edge on the original's line, and every piece keeps its own value.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # par com n006 (jade, elmo-cúpula dourado): aqui AMEIXA no casaco, aba larga creme com coroa, lâmina ciano
    "teal": 0x7C5186, "teal_dk": 0x593A62, "dark": 0x422F4B, "brass": 0xB48A40, "mask": 0x8B2A3A,
    "glove": 0xCDDC9E, "black": 0x2E3036, "blade": 0x6FD6F8, "blade_lt": 0xC4F0FA, "belt": 0x2C2A30,
    "brim": 0xEADCAA, "brim_dk": 0xC9B67E, "crown": 0xF0BE38,
    # v2: a lighter top plane and a darker under plane for each mass, so the facets read at match size
    "teal_lt": 0x9C70A6, "teal_sh": 0x3C2844, "brass_lt": 0xD5AC62, "brass_dk": 0x8A6529,
    "mask_lt": 0xA63C4C, "mask_dk": 0x641C2A, "glove_lt": 0xE3EEBD, "glove_dk": 0xA3B677,
    "black_lt": 0x3E424C, "black_dk": 0x23252A, "brim_lt": 0xF5EBC8, "crown_dk": 0xC3921F,
    "blade_dk": 0x3E9EC6, "boot_lt": 0x373A42,
    "plate": 0x3D414A, "plate_lt": 0x51565F, "plate_dk": 0x2C2E35,
}
COAT = ("teal_lt", "teal", "teal_sh")
SLEEVE = ("teal_lt", "teal", "teal_dk")
PANTS = ("teal", "teal_dk", "dark")
BRASS = ("brass_lt", "brass", "brass_dk")
MASK = ("mask_lt", "mask", "mask_dk")
GLOVE = ("glove_lt", "glove", "glove_dk")
BLACK = ("black_lt", "black", "black_dk")
PLATE = ("plate_lt", "plate", "plate_dk")
BRIM = ("brim_lt", "brim", "brim_dk")
CROWN = ("crown", "crown", "crown_dk")

# p3: elfo esguio mas de armadura: pernas mais longas (quadril 0,95 -> 1,2), tronco estreito, braços 0,17 -> 0,12
HIP, KNEE, ANKLE, LEG_X = 1.2, 0.7, 0.14, 0.15
WAIST, NECK, TOP = 1.5, 2.05, 2.7
SH_X, SH_Y = 0.42, 2.0
EL_L, WR_L = (0.46, 1.6, -0.03), (0.47, 1.25, 0.07)
SKIRT_MID = 1.15
# pose do papel shoulder (idle_shoulder / walk_shoulder): a direita segura o punho-motor à frente do peito, a lâmina
# deita na ombreira direita e aponta para trás e para cima (30 graus: deitada, a câmera de partida a lê inteira)
ELBOW_R, HAND_R = (-0.64, 1.52, 0.12), (-0.5, 1.8, 0.48)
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
    # the hood stays snug under the hat, so the head is not swallowed by a tall collar
    S.loft("head", "teal_dk", [((0, 2.24, 0.0), 0.26, 0.25), ((0, 2.33, 0.0), 0.29, 0.27),
                               ((0, 2.40, 0.0), 0.24, 0.22)], sides=8, axis=Y)
    # skull under the mask: the dark helmet the red face sits in, wide enough to close the mask's sides
    S.hull("head", "teal_dk", S.ball((0, 2.29, 0.03), (0.235, 0.22, 0.205), n=10))
    # mask: the sheet's beaked samurai faceplate, one big red wedge from the brow to the collar
    mask = [(0, 2.53, 0.08), (0, 2.52, 0.16), (0, 2.47, 0.30), (0, 2.34, 0.42),
            (0, 2.18, 0.48), (0, 2.09, 0.48), (0, 2.02, 0.22), (0, 2.08, 0.08)]
    for s in (-1, 1):
        mask += [(s * 0.17, 2.48, 0.12), (s * 0.18, 2.42, 0.22), (s * 0.15, 2.34, 0.33),
                 (s * 0.10, 2.21, 0.38), (s * 0.06, 2.09, 0.24), (s * 0.09, 2.09, 0.08)]
    S.hull("head", MASK, mask)
    # the sheet's asymmetric eyes, kept clear below the brim: dark on the unit's right, cyan on its left
    for s, tone in ((-1, "black"), (1, "blade")):
        c = Vector((s * 0.085, 2.385, 0.32))
        n = Vector((s * 0.25, 0.18, 0.95)).normalized()
        S.loft("head", "mask_dk", [(tuple(c - n * 0.008), 0.058, 0.068), (tuple(c + n * 0.004), 0.052, 0.06)],
               sides=8, axis=n)
        S.loft("head", tone, [(tuple(c + n * 0.002), 0.044, 0.052), (tuple(c + n * 0.018), 0.032, 0.038)],
               sides=8, axis=n)
    # the dark brow band across the top of the mask, under the brim
    H.box("head", "mask_dk", (0, 2.455, 0.305), (0.26, 0.03, 0.022))
    # the dark mouth at the beak tip
    H.box("head", "mask_dk", (0, 2.14, 0.47), (0.075, 0.045, 0.035))
    # hat: one round conical brim, same radius to front, back and sides; a gold band; five crown spikes
    hat = [(2.83, 0.0, 0.0, 0.0), (2.78, 0.12, 0.12, 0.12), (2.70, 0.21, 0.21, 0.21),
           (2.62, 0.28, 0.28, 0.28), (2.585, 0.36, 0.36, 0.36), (2.54, 0.47, 0.47, 0.47),
           (2.505, 0.53, 0.53, 0.53), (2.48, 0.52, 0.52, 0.52), (2.465, 0.44, 0.44, 0.44),
           (2.47, 0.30, 0.30, 0.30), (2.48, 0.18, 0.18, 0.18), (2.49, 0.0, 0.0, 0.0)]
    S.loft("head", BRIM, [((0, y, 0), rw, rf, rb) for y, rw, rf, rb in hat], sides=12, axis=Y)
    S.loft("head", CROWN, [((0, 2.59, 0), 0.315, 0.315, 0.315), ((0, 2.625, 0), 0.32, 0.32, 0.32),
                           ((0, 2.66, 0), 0.305, 0.305, 0.305)], sides=12, axis=Y)
    for i in range(5):
        a = math.radians(90 + i * 72)
        d = Vector((math.cos(a), 0, math.sin(a)))
        base = Vector((0, 2.60, 0)) + d * 0.29
        tip = Vector((0, 2.94, 0)) + d * 0.40
        mid = base.lerp(tip, 0.45) + d * 0.03
        S.loft("head", CROWN, [(tuple(base), 0.075, 0.045), (tuple(mid), 0.05, 0.03), (tuple(tip), 0.0, 0.0)],
               sides=4, axis=tip - base)


def torso():
    S.loft("spine", COAT, [CHEST(t) for t in (1.28, 1.45, 1.62, 1.84, 2.03, 2.16)], sides=10, **CHEST.frame)
    S.plate("spine", "brass", CHEST,
            [(-0.285, 2.02), (0.285, 2.02), (0.30, 1.90), (0.16, 1.74), (0, 1.68), (-0.16, 1.74), (-0.30, 1.90)],
            face=1, lift=0.03, sink=0.05)                                                     # brass bib
    S.plate("spine", "blade_dk", CHEST,
            [(-0.20, 2.04), (0.20, 2.04), (0.16, 1.88), (0, 1.84), (-0.16, 1.88)], face=-1, lift=0.03, sink=0.05)
    S.plate("spine", "brass_dk", CHEST,
            [(-0.25, 1.90), (0.25, 1.90), (0.23, 1.80), (0, 1.75), (-0.23, 1.80)], face=-1, lift=0.025, sink=0.05)
    # belt and buckle
    S.belt("pelvis", "belt", CHEST, 1.40, 1.545, lift=0.035, sides=10)
    S.box("pelvis", "brass", (0, 1.47, 0.215), (0.15, 0.10, 0.055), bevel=0.012)
    # inner robe seen through the coat's front V
    S.loft("pelvis", ("teal_dk", "teal_dk", "dark"),
           [((0, 1.42, 0.01), 0.17, 0.10, 0.06), ((0, 1.12, 0.015), 0.19, 0.11, 0.06),
            ((0, 0.80, 0.01), 0.16, 0.09, 0.05)], sides=8, axis=Y)


def coat():
    """Casaco com cintura e abas em sino até o joelho, aberto na frente."""
    secs = []
    for y, w, f, b in ((1.46, 0.235, 0.195, 0.19), (1.18, 0.285, 0.235, 0.245),
                       (0.94, 0.355, 0.285, 0.31), (0.82, 0.395, 0.305, 0.335)):
        secs.append(((0, y, 0), S.pleated(w, f, b, folds=8, deep=0.05, gap=26, apex=0.28)))
    soft_coat(S.loft("pelvis", COAT, secs, sides=8))
    # a darker hem band, one step below the coat's colour, so the bell keeps its edge at match size
    band = []
    for y, w, f, b in ((0.905, 0.352, 0.285, 0.308), (0.84, 0.385, 0.30, 0.33), (0.815, 0.40, 0.31, 0.34)):
        band.append(((0, y, 0), S.pleated(w, f, b, folds=8, deep=0.05, gap=26, apex=0.28)))
    soft_coat(S.loft("pelvis", ("teal_dk", "teal_dk", "dark"), band, sides=8))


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
        S.loft(sh, ("boot_lt", "black", "black_dk"),
               [((x, KNEE + 0.02, 0.0), 0.125, 0.135), ((x, KNEE - 0.055, 0.0), 0.145, 0.155),
                ((x, KNEE - 0.17, 0.0), 0.115, 0.125), ((x, ANKLE + 0.16, 0.005), 0.10, 0.11),
                ((x, ANKLE + 0.01, 0.0), 0.115, 0.125)], sides=8)
        S.joint(ft, BLACK, (x, ANKLE, 0.01), 0.115, 0.12, grow=1.15, axis=Y)
        S.sweep(ft, ("boot_lt", "black", "black_dk"),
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
    """A faceted shell over the shoulder (on the spine bone, as the original) with a turned brass rim."""
    d = Vector((s * 0.30, -0.30, 0.0)).normalized()
    top = Vector((s * 0.34, 2.19, 0.0))
    pts = S.ring_points([(tuple(top), 0.05, 0.05), (tuple(top + d * 0.13), 0.17, 0.19),
                         (tuple(top + d * 0.27), 0.25, 0.27), (tuple(top + d * 0.36), 0.255, 0.245)],
                        sides=8, side=X, front=Z, axis=d)
    S.hull("spine", PLATE, pts)
    rim = top + d * 0.36
    S.ring("spine", BRASS, tuple(rim), tuple(d), 0.252, 0.048, segments=8, sides=4, squash=0.9, phase=0.5)


def sword():
    """Espada 1,4x no ombro: cabo de latão, caixa escura, lâmina de seção losango com o fio claro em cima."""
    f, hand = "forearm.R", Vector(HAND_R)
    cross = AIM.cross(EDGE_UP).normalized()

    def at(d, up=0.0):
        return tuple(hand + AIM * d + EDGE_UP * up)

    S.hull(f, BRASS, S.ball(at(-0.36), (0.075, 0.095, 0.075), n=8, axis=AIM))                 # pomo
    S.loft(f, "belt", [(at(-0.33), 0.05, 0.05), (at(-0.20), 0.062, 0.062), (at(0.18), 0.058, 0.058)],
           sides=6, axis=AIM)
    S.loft(f, BRASS, [(at(-0.34), 0.058, 0.058), (at(-0.29), 0.062, 0.062)], sides=6, axis=AIM)
    S.loft(f, BRASS, [(at(0.15), 0.062, 0.062), (at(0.2), 0.058, 0.058)], sides=6, axis=AIM)
    S.box(f, "brass_dk", at(0.09), (0.34, 0.075, 0.09), bevel=0.015, axes=(EDGE_UP, AIM, cross))   # guarda
    S.box(f, "black", at(0.35), (0.21, 0.34, 0.17), bevel=0.03, axes=(EDGE_UP, AIM, cross))        # caixa do punho
    S.box(f, "brass", at(0.39, -0.11), (0.07, 0.16, 0.05), bevel=0.012, axes=(EDGE_UP, AIM, cross))  # escape
    blade = [(at(0.56), 0.185, 0.028), (at(1.35), 0.18, 0.025), (at(1.95), 0.165, 0.021),
             (at(2.16), 0.115, 0.016), (at(2.26), 0.06, 0.012), (at(2.32), 0.0, 0.0)]
    S.loft(f, "blade", blade, sides=4, side=EDGE_UP, front=cross, axis=AIM, shape="point")
    edge = [(at(0.60, 0.14), 0.042, 0.027), (at(1.4, 0.137), 0.038, 0.024), (at(2.02, 0.125), 0.03, 0.018),
            (at(2.18, 0.085), 0.022, 0.013), (at(2.29, 0.03), 0.0, 0.0)]
    S.loft(f, "blade_lt", edge, sides=4, side=EDGE_UP, front=cross, axis=AIM, shape="point")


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
