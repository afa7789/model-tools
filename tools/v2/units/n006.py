"""Blademaster (n006), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n006.py OUT_ID=n006-v2 tools/blender/hand_review.sh n006 biped

Same rig family, joints, pose constants, build call and base tones as tools/blender/units/n006.py (the game lays its
own tint over them: data/models.tsv). The junior form of n00Y (tools/v2/units/n00Y.py), in the same construction
language: high collar open at the throat, belted bell coat, knee cops on tall boots, a thick single-edged blade with
a darker back. Its own, from the original: the gold dome helm with one glass eye in the middle, the pale vest with
drooping shoulders, cyan arm bands, the dark apron and the gold pleated skirt under the coat, gold greaves, the book
on the right hip, the wine scabbard pointing back, and the katana level in both fists (role fwd).
Construction: one skin per mass, a joint on every pivot, drawn sections, three tones per mass.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons de base do original, sem mudança; embaixo, um degrau claro e um escuro de cada massa
    "teal": 0x2F7468, "teal_dk": 0x23544E, "apron": 0x2A3F40, "gold": 0xD0A438, "gold_dk": 0x8F6C28,
    "vest": 0xDDEBA5, "blue": 0x3AC4F0, "skin": 0x93774F, "steel": 0xDCE6E2, "steel_dk": 0x9AA8A8, "boot": 0x2E3D3E,
    "book": 0x3A4A3C, "pages": 0xCDBB8A, "face": 0x2A3A3E, "saya": 0x5A2F3A,
    "teal_lt": 0x3C8A7C, "teal_sh": 0x1B423E, "gold_lt": 0xE6C05A, "gold_sh": 0x6E5220, "vest_lt": 0xECF5C6,
    "vest_dk": 0xB7C984, "boot_lt": 0x3E5052, "boot_dk": 0x222E30, "apron_lt": 0x365052, "skin_dk": 0x735B3B,
    "blue_dk": 0x2A96BC, "steel_lt": 0xF3F7F5, "steel_md": 0xB8C4C4, "steel_sh": 0x74828A,
    "saya_lt": 0x74404C, "saya_dk": 0x43222B,
}
COAT = ("teal_lt", "teal", "teal_dk")
SLEEVE = ("teal_lt", "teal", "teal_dk")
FOREARM = ("teal", "teal_dk", "teal_sh")
PANTS = ("teal_dk", "teal_dk", "teal_sh")
GOLD = ("gold_lt", "gold", "gold_dk")
SKIRT = ("gold", "gold", "gold_dk")
VEST = ("vest_lt", "vest", "vest_dk")
BOOT = ("boot_lt", "boot", "boot_dk")
APRON = ("apron_lt", "apron", "boot_dk")
SKIN = ("skin", "skin", "skin_dk")
SAYA = ("saya_lt", "saya", "saya_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.1, 0.55, 0.15, 0.2, 0.24
WAIST, NECK, TOP = 1.55, 2.15, 2.72
SH_X, SH_Y = 0.5, 2.05
# pose do papel fwd (idle_fwd / walk_fwd): katana 1,4x nivelada à frente nas duas mãos, do quadril esquerdo para a
# frente, passando do corpo; a bainha no quadril aponta para trás e equilibra a caixa em volta do disco
BUTT, TIP = Vector((0.36, 1.40, -0.15)), Vector((-0.06, 1.62, 1.9))
ELBOW = {"L": (0.64, 1.55, -0.18), "R": (-0.52, 1.55, 0.3)}
GRIP = {"L": 0.09, "R": 0.27}                     # onde cada punho fecha no cabo (fracao BUTT -> TIP)
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.09) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.27) + Vector((-0.05, 0.03, 0)))}
SKIRT_MID = 1.12

# torso sections: waist in, chest out, shoulders sloping; front is +z
CHEST = S.body([(1.38, 0.255, 0.20, 0.19), (1.55, 0.245, 0.195, 0.185), (1.72, 0.285, 0.22, 0.20),
                (1.90, 0.37, 0.25, 0.225), (2.05, 0.40, 0.24, 0.22), (2.17, 0.24, 0.17, 0.165)])
# helm section: a keel down the front, round at the back
HELM = [(0.0, 1.08), (0.62, 0.74), (1.0, 0.1), (0.8, -0.62), (0.3, -1.0), (-0.3, -1.0), (-0.8, -0.62), (-1.0, 0.1),
        (-0.62, 0.74)]


def parts(made):
    return made if isinstance(made, list) else [made]


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    k = min(1.0, (SKIRT_MID - p[1]) / 0.3)
    return {"pelvis": 1.0 - 0.55 * k, "thigh.L" if p[0] > 0 else "thigh.R": 0.55 * k}


def soft_coat(made):
    for piece in parts(made):
        H.soft(piece, hem)


def head():
    S.limb("spine", "face", (0, 2.10, 0.0), (0, 2.30, 0.02), 0.145, 0.13, sides=7)             # neck
    # high gold collar, open at the throat, flared at the back: the helm's chin hangs in its V
    collar = [((0, 2.02, 0), S.pleated(0.25, 0.20, 0.22, folds=8, gap=44, apex=0.15)),
              ((0, 2.14, 0), S.pleated(0.29, 0.23, 0.28, folds=8, gap=44, apex=0.12)),
              ((0, 2.34, 0), S.pleated(0.32, 0.25, 0.35, folds=8, gap=46, apex=0.10))]
    S.loft("head", ("gold", "gold", "gold_dk"), collar, sides=8)
    # the dark hood the helm sits on (seen at the back and under the chin)
    S.hull("head", "face", S.ball((0, 2.40, -0.02), (0.215, 0.25, 0.215), n=12))
    # helm: one turned egg with a front keel, chin drawn down into the collar, crown closing in a low point
    helm = [((0, 2.17, 0.06), 0.09, 0.15, 0.06), ((0, 2.27, 0.05), 0.19, 0.24, 0.12), ((0, 2.42, 0.03), 0.255, 0.29, 0.23),
            ((0, 2.56, 0.02), 0.25, 0.27, 0.25), ((0, 2.67, 0.01), 0.185, 0.19, 0.19), ((0, 2.74, 0.0), 0.0, 0.0, 0.0)]
    S.loft("head", GOLD, helm, axis=Y, outline=HELM)
    # nape band: the darker gold strap round the back of the helm
    S.hull("head", "gold_dk", [(s * x, y, z) for s in (-1, 1)
                               for x, y, z in ((0.20, 2.50, -0.19), (0.20, 2.36, -0.20), (0.08, 2.52, -0.29),
                                               (0.08, 2.36, -0.29), (0.22, 2.44, -0.05))])
    # the glass eye, in the middle (it reads from both sides), in a dark gold socket
    S.loft("head", "gold_dk", [((0, 2.43, 0.24), 0.15), ((0, 2.43, 0.345), 0.15), ((0, 2.43, 0.375), 0.125)],
           sides=8, axis=Z)
    S.loft("head", ("blue", "blue", "blue_dk"), [((0, 2.43, 0.36), 0.115), ((0, 2.43, 0.40), 0.105),
                                                 ((0, 2.43, 0.43), 0.06)], sides=8, axis=Z)


def torso():
    S.loft("spine", COAT, [CHEST(t) for t in (1.38, 1.55, 1.72, 1.90, 2.05, 2.17)], sides=10, **CHEST.frame)
    # pale vest: front and back, each two plates meeting on the centre line with the points down at the sides
    for s in (-1, 1):
        S.plate("spine", "vest", CHEST, [(s * -0.02, 2.13), (s * 0.27, 2.13), (s * 0.345, 1.96), (s * 0.30, 1.72),
                                         (s * -0.02, 1.83)], face=1, lift=0.035, sink=0.05)
        S.plate("spine", "vest", CHEST, [(s * -0.02, 2.13), (s * 0.27, 2.13), (s * 0.345, 1.96), (s * 0.30, 1.74),
                                         (s * -0.02, 1.86)], face=-1, lift=0.035, sink=0.05)
        # the vest's shoulder: a wedge drooping over the arm's pivot
        S.hull("spine", VEST, [(s * 0.18, 2.22, 0.15), (s * 0.18, 2.22, -0.15), (s * 0.44, 2.19, 0.0),
                               (s * 0.66, 2.02, 0.19), (s * 0.66, 2.02, -0.19), (s * 0.72, 1.86, 0.18),
                               (s * 0.72, 1.86, -0.18), (s * 0.73, 1.95, 0.0), (s * 0.30, 1.98, 0.22),
                               (s * 0.30, 1.98, -0.21), (s * 0.48, 1.92, 0.0)])
    p, n = S.on(CHEST, 0, 1.97, 1)
    S.box("spine", "gold", tuple(p + n * 0.03), (0.27, 0.15, 0.07), bevel=0.015, axes=(X, n.cross(X), n))   # plaque
    # belt, buckle, book on the right hip
    S.belt("pelvis", "apron", CHEST, 1.46, 1.61, lift=0.035, sides=10)
    S.box("pelvis", "gold", (0, 1.535, 0.225), (0.16, 0.11, 0.06), bevel=0.012)
    S.box("pelvis", "book", (-0.385, 1.29, -0.07), (0.14, 0.40, 0.36), bevel=0.02)
    S.box("pelvis", "pages", (-0.39, 1.27, -0.085), (0.09, 0.39, 0.37), bevel=0.01)


def coat():
    """Casaco em sino com cintura, a saia pregueada dourada por baixo e o avental escuro à frente."""
    def sec(y, w, f, b, deep=0.05):
        return ((0, y, 0), S.pleated(w, f, b, folds=8, deep=deep))

    soft_coat(S.loft("pelvis", COAT, [sec(1.50, 0.25, 0.20, 0.19), sec(1.24, 0.31, 0.25, 0.255),
                                      sec(0.96, 0.42, 0.325, 0.345)], sides=8))
    soft_coat(S.loft("pelvis", SKIRT, [sec(1.04, 0.34, 0.265, 0.28, 0.09), sec(0.95, 0.40, 0.31, 0.325, 0.09),
                                       sec(0.72, 0.485, 0.365, 0.395, 0.11)], sides=8))
    apron = [(s * x, y, z - d) for s in (-1, 1) for d in (0.0, 0.14)
             for x, y, z in ((0.13, 1.50, 0.245), (0.16, 1.22, 0.315), (0.18, 0.86, 0.40))]
    soft_coat(S.hull("pelvis", APRON, apron))


def scabbard():
    """Bainha vinho no quadril esquerdo, para trás e para baixo, com a ponteira dourada."""
    a, b = Vector((0.38, 1.36, 0.05)), Vector((0.46, 1.1, -0.95))
    S.sweep("pelvis", SAYA, [(tuple(a), 0.075, 0.105), (tuple(a.lerp(b, 0.45) + Vector((0, -0.03, 0))), 0.08, 0.11),
                             (tuple(a.lerp(b, 0.86)), 0.065, 0.09)], side=X, sides=6)
    S.sweep("pelvis", GOLD, [(tuple(a.lerp(b, 0.80)), 0.08, 0.105), (tuple(a.lerp(b, 0.93)), 0.08, 0.10),
                             (tuple(a.lerp(b, 1.02)), 0.045, 0.055)], side=X, sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x, kx = s * LEG_X, s * KNEE_X
        th, sh, ft = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
        S.joint(th, PANTS, (x, HIP + 0.02, 0), (0.14, 0.145), (0.13, 0.135), grow=1.08)
        S.loft(th, PANTS, [((kx, KNEE, 0.01), 0.12, 0.125), ((s * 0.225, KNEE + 0.24, 0.012), 0.135, 0.14),
                           ((x, HIP + 0.05, 0), 0.14, 0.145)], sides=8)
        S.joint(sh, "gold_dk", (kx, KNEE, 0.02), 0.11, 0.125, grow=1.1)
        # tall boot: one shaft with a flared cuff under the knee
        S.loft(sh, BOOT, [((kx, KNEE + 0.02, 0.0), 0.13, 0.14), ((kx, KNEE - 0.06, 0.0), 0.138, 0.15),
                          ((kx, KNEE - 0.19, 0.0), 0.12, 0.135), ((kx, ANKLE + 0.12, 0.005), 0.105, 0.115),
                          ((kx, ANKLE + 0.0, 0.0), 0.12, 0.13)], sides=8)
        # greave and knee cop in one drawn gold plate: wide at the knee, pointed above it
        S.hull(sh, GOLD, [(kx + k * w, y, z) for k in (-1, 1)
                          for w, y, z in ((0.085, 0.19, 0.06), (0.055, 0.19, 0.145), (0.145, 0.42, 0.02),
                                          (0.075, 0.44, 0.185), (0.155, KNEE + 0.07, 0.02), (0.075, KNEE + 0.05, 0.215),
                                          (0.07, KNEE + 0.17, 0.05), (0.0, KNEE + 0.2, 0.15))])
        S.joint(ft, BOOT, (kx, ANKLE, 0.01), 0.12, 0.125, grow=1.15, axis=Y)
        S.sweep(ft, BOOT, [((kx, ANKLE + 0.01, 0.02), 0.12, 0.115), ((kx, 0.2, 0.10), 0.125, 0.13),
                           ((kx, 0.10, 0.28), 0.118, 0.105), ((kx, 0.065, 0.45), 0.085, 0.05)], side=X)
        S.hull(ft, "gold", [(kx + k * w, y, z) for k in (-1, 1)                                # toe cap
                            for w, y, z in ((0.11, 0.05, 0.27), (0.075, 0.05, 0.47), (0.09, 0.19, 0.29),
                                            (0.05, 0.125, 0.46))])
        S.box(ft, "boot_dk", (kx, 0.024, 0.16), (0.25, 0.046, 0.56), bevel=0.012, taper=0.82)   # sole


def arms():
    axis = (TIP - BUTT).normalized()
    for s, side in ((1, "L"), (-1, "R")):
        shoulder, elbow, wrist = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
        arm, fore = f"arm.{side}", f"forearm.{side}"
        S.joint(arm, "vest", tuple(shoulder), (0.14, 0.15), (0.13, 0.14), grow=1.02)      # under the vest's shoulder, its tone
        S.limb(arm, SLEEVE, tuple(shoulder), tuple(elbow), (0.14, 0.15), (0.115, 0.12), sides=8)
        run = (elbow - shoulder).normalized()
        S.loft(arm, ("blue", "blue", "blue_dk"),                                                # the cyan arm band
               [(tuple(shoulder.lerp(elbow, t)), r, r * 1.05) for t, r in ((0.34, 0.14), (0.38, 0.165), (0.66, 0.155),
                                                                           (0.70, 0.13))], sides=8, axis=run)
        S.joint(fore, "teal_dk", tuple(elbow), 0.12, 0.125, grow=1.1)
        hand = BUTT.lerp(TIP, GRIP[side])
        S.loft(fore, FOREARM, [(tuple(elbow), 0.115, 0.12), (tuple(elbow.lerp(wrist, 0.25)), 0.125, 0.13),
                               (tuple(elbow.lerp(wrist, 0.68)), 0.105, 0.11), (tuple(elbow.lerp(wrist, 0.8)), 0.125, 0.13),
                               (tuple(elbow.lerp(wrist, 0.86)), 0.10, 0.10)], sides=8)
        S.limb(fore, "skin_dk", tuple(elbow.lerp(wrist, 0.78)), tuple(hand), 0.085, 0.085, sides=6)
        S.hull(fore, SKIN, S.ball(tuple(hand), (0.125, 0.13, 0.125), n=10, axis=axis))


BLADE = [(-0.17, 0.0), (-0.03, 0.06), (0.07, 0.07), (0.13, 0.05), (0.13, -0.05), (0.07, -0.07), (-0.03, -0.06)]
BLADE_TONE = ("steel_lt", "steel_md", "steel_dk", "steel_dk", "steel_sh", "steel_sh", "steel")    # per section edge


def katana():
    """Katana 1,4x deitada: lâmina de aço grossa de um gume (o fio claro de um lado, a face de aço, o dorso largo um
    tom abaixo), levemente curva, guarda redonda dourada, cabo escuro, pomo dourado."""
    f = "forearm.L"
    axis = (TIP - BUTT).normalized()
    guard = BUTT.lerp(TIP, 0.36)
    S.loft(f, "apron", [(tuple(BUTT), 0.08), (tuple(BUTT.lerp(guard, 0.5)), 0.092), (tuple(guard), 0.085)],
           sides=6, axis=axis)                                                                   # cabo
    S.loft(f, GOLD, [(tuple(BUTT - (TIP - BUTT) * 0.03), 0.07), (tuple(BUTT - (TIP - BUTT) * 0.012), 0.115),
                     (tuple(BUTT.lerp(TIP, 0.04)), 0.10)], sides=6, axis=axis)                   # pomo
    # guarda (tsuba): o disco do original, vértice a vértice (a pega é medida dele), e o colar chanfrado da lâmina
    H.frustum(f, "gold", guard, BUTT.lerp(TIP, 0.40), (0.22, 0.19), (0.22, 0.19), sides=8)
    S.loft(f, "gold_dk", [(tuple(BUTT.lerp(TIP, 0.398)), 0.17, 0.12), (tuple(BUTT.lerp(TIP, 0.43)), 0.15, 0.085)],
           sides=6, axis=axis)
    rings = ((0.395, 0.9, 0.0), (0.62, 1.0, -0.06), (0.84, 0.95, -0.05), (0.94, 0.7, -0.025), (0.985, 0.36, -0.006))
    blade = [(tuple(BUTT.lerp(TIP, t) + Y * sag), [(u * k, v * min(1.0, k * 1.2)) for u, v in BLADE])
             for t, k, sag in rings]
    # a ponta é o vértice que o original deixa mais longe do punho (a pega é medida dele): no fio, um pouco abaixo
    blade.append((tuple(TIP + Vector((-0.0392, -0.031, 0.0007))), [(0.0, 0.0)] * len(BLADE)))
    S.sweep(f, "steel", blade, side=X, paint=lambda k, i: BLADE_TONE[i])


def make():
    head()
    torso()
    coat()
    scabbard()
    legs()
    arms()
    katana()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("n006", "biped", PALETTE, make, joints())
