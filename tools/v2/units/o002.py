"""Brigao / Grunt (o002, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o002.py OUT_ID=o002-v2 tools/blender/hand_review.sh o002 biped

Mesmo orc do original (tools/blender/units/o002.py): capuz pontudo ferrugem com a gola larga rasgada sobre os ombros,
rosto na sombra com a fenda dos olhos acesa, mascara de focinho de ferro e presas creme, tronco verde nu, mochila com
o lampiao aceso no alto, cinto escuro, saiote vinho com abas de couro, chifre no quadril, botas escuras e o machado
de barba numa mao so, a direita, com o fio creme. E a forma mais simples da cadeia o002 -> o004 -> o005 (Brigao ->
Brigao Veterano -> Mestre do Machado, tools/v2/units/o005.py): a mesma construcao do o005 (uma pele por massa, junta
em cada pivo, focinho em cunha com presas, saiote em sino com abas em ponta, punho em casco, lamina em perfil), aqui
sem elmo, ombreiras nem escudo. Esqueleto, constantes de pose e a chamada H.build sao os do original.

As partes do corpo (trunk, kilt, leg, arm, fist, snout, tusks, axe_head) recebem pontos, secoes e tons: o o004 sera
refeito a partir delas com a sua pose, tronco e paleta. As pecas das pontas do machado (pomo, ponta do cabo, fio,
espigao) sao as do original: a pega e medida nelas.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0x4B5E48, "skin_dk": 0x3F503E, "hood": 0xA34E26, "hood_lt": 0xC2683A, "hood_dk": 0x7C3A20, "shade": 0x3A2C2A,
    "kilt": 0x5E2A22, "belt": 0x3A3432, "buckle": 0x74737C, "mask": 0x4C4648, "tusk": 0xD8CCA4, "wood": 0x6A4630,
    "axe": 0x7E7A84, "edge": 0xCFC49C, "boot": 0x2E2A2A, "axe_dk": 0x55525E, "pack": 0x6E5440, "rag": 0x75645F, "eye": 0xFFB020,
    "glow": 0xFF9A1E, "lamp": 0x4A3C30, "horn": 0xA89870,
    # v2: a light and a dark step of the masses
    "skin_lt": 0x5C7256, "skin_sh": 0x354434, "kilt_lt": 0x7A372A, "kilt_dk": 0x4A211C, "pack_lt": 0x86694F, "pack_dk": 0x574232,
    "boot_lt": 0x403A3A, "belt_lt": 0x4E4644, "mask_lt": 0x645E62, "wood_lt": 0x86593C, "horn_dk": 0x857650, "tusk_dk": 0xB4A67E,
    "iron_lt": 0xA4A2AC, "iron": 0x84808A, "iron_dk": 0x5C5964,
}
SKIN = ("skin_lt", "skin", "skin_dk")
LIMB = ("skin", "skin", "skin_dk")
LOW = ("skin", "skin_dk", "skin_sh")
KILT = ("kilt_lt", "kilt", "kilt_dk")
PACK = ("pack_lt", "pack", "pack_dk")
BOOT = ("boot_lt", "boot", "boot")
CUFF = ("belt_lt", "belt", "belt")
ORC = {"top": SKIN, "limb": LIMB, "low": LOW, "joint": "skin_dk", "fist": "skin", "knuckle": "skin_dk", "cuff": CUFF,
       "hips": ("skin_dk", "skin_dk", "skin_sh"), "belt": CUFF, "buckle": "buckle", "kilt": KILT, "flap": "pack",
       "boot": BOOT}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.52, 0.14, 0.33
WAIST, NECK, TOP = 1.3, 2.0, 2.78
SH_X, SH_Y = 0.78, 2.0
SKIRT_MID = 0.85


def hem(p):
    """A saia acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


# pose do papel (idle_shoulder / walk_shoulder: só o braço da arma fica parado): machado numa mão só (pedido 2026-11-20),
# os braços pendem quase como os da família (os golpes partem e voltam ao braço pendurado da família: com o antebraço
# deitado à frente, entre um golpe e outro o machado ia para trás; aqui o direito só avança ~40 graus); o punho direito ergue o cabo a ~50 graus para a
# frente, o fio virado para a frente; o esquerdo é punho fechado vazio. Machado de uma mão: cabeça a 0,8 da de duas
# mãos e cabo mais curto (a caixa fica em cima do disco)
ELBOW = {"L": (0.76, 1.44, 0.02), "R": (-0.98, 1.45, 0.02)}
WRIST = {"L": (0.72, 0.96, 0.10), "R": (-0.94, 1.08, 0.38)}
AIM = Vector((0.08, 0.8, 0.6)).normalized()             # o cabo, do punho para a cabeça do machado
GRIP = Vector(WRIST["R"]) + (Vector(WRIST["R"]) - Vector(ELBOW["R"])).normalized() * 0.1     # o punho, abaixo do pulso
BUTT, TIP = GRIP - AIM * 0.35, GRIP + AIM * 1.1
HEAD = 0.8

# sections (height, half width, half depth front, back)
CHEST = S.body([(1.22, 0.4, 0.43, 0.39), (1.5, 0.54, 0.51, 0.45), (1.84, 0.74, 0.59, 0.53), (2.04, 0.66, 0.5, 0.5),
                (2.2, 0.38, 0.34, 0.38)])
HIPS = S.body([(0.84, 0.4, 0.42, 0.42), (0.98, 0.46, 0.48, 0.48), (1.26, 0.46, 0.49, 0.46), (1.44, 0.5, 0.5, 0.45)])
SKIRT = S.body([(0.52, 0.67, 0.61, 0.59), (0.62, 0.68, 0.62, 0.6), (0.95, 0.56, 0.55, 0.53), (1.3, 0.48, 0.52, 0.49)])


def soft(parts):
    for part in parts if isinstance(parts, (list, tuple)) else [parts]:
        H.soft(part, hem)


# ---- parts shared down the chain: every one takes its points, sections and tones --------------------------------

def oval(y, w, front, back, n=12, z=0.0, drop=None):
    """A ring of n points round the trunk's axis at height y, the first one at the front; drop(i, angle) lowers a point."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        out.append((w * math.sin(a), y - (drop(i, a) if drop else 0.0), z + (front if math.cos(a) > 0 else back) * math.cos(a)))
    return out


def trunk(chest, hips, tones, chest_ys, hips_ys, belt_ys, buckle=(0.34, 0.26, 0.1)):
    """One skin for the chest (chest forward, waist drawn in), one for the hips, the belt right round them and a
    chamfered buckle on it."""
    S.loft("spine", tones["top"], [chest(y) for y in chest_ys], sides=12, **chest.frame)
    S.loft("pelvis", tones["hips"], [hips(y) for y in hips_ys], sides=12, **hips.frame)
    S.belt("pelvis", tones["belt"], hips, belt_ys[0], belt_ys[1], lift=0.045)
    p, n = S.on(hips, 0.0, sum(belt_ys) / 2)
    S.box("pelvis", tones["buckle"], p + n * 0.05, buckle, bevel=0.04, taper=0.7)


def kilt(skirt, tones, ys, flaps=((0.6, 0.14), (-0.58, -0.14)), flap_top=1.28):
    """The kilt in one bell and a pointed leather flap front and back; hem and flaps follow the thighs."""
    soft(S.loft("pelvis", tones["kilt"], [skirt(y) for y in ys], sides=12, **skirt.frame))
    for z, lean in flaps:
        soft(S.profile("pelvis", tones["flap"], [(0.27, 0.0), (-0.27, 0.0), (-0.24, -0.6), (0.0, -0.84), (0.24, -0.6)], 0.1,
                       origin=(0, flap_top, z * 0.88), u=X, v=(0, 1, -lean)))


def leg(s, side, tones, hip, knee, ankle, thigh=((0.25, 0.3), (0.21, 0.23)), shin=(0.22, 0.2), boot=(0.24, 0.25, 0.3, 0.27)):
    """Thigh that narrows to a knee ball, shin into a tall boot with a flared collar, a foot with a toe."""
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    x = knee.x
    S.limb(f"thigh.{side}", tones["limb"], hip, knee, *thigh, swell=1.06)
    S.joint(f"shin.{side}", tones["joint"], knee, shin[0], shin[0], grow=1.12)
    S.limb(f"shin.{side}", tones["low"], knee, ankle, shin[0], shin[1])
    S.lathe(f"shin.{side}", tones["boot"], (x, ankle.y - 0.06, 0.0), (x, knee.y - 0.1, 0.01),
            [(boot[0], 0.0), (boot[1], 0.5), (boot[2], 0.86), (boot[3], 1.0)], sides=8)
    S.loft(f"foot.{side}", tones["boot"], [((x, 0.03, -0.24), 0.22, 0.17, 0.03), ((x, 0.03, -0.04), 0.28, 0.25, 0.03),
                                           ((x, 0.03, 0.26), 0.27, 0.17, 0.03), ((x, 0.03, 0.48), 0.2, 0.08, 0.03)],
           sides=6, side=X, front=Y, axis=Z)


def arm(side, tones, sh, elbow, wrist, r=(0.27, 0.215, 0.23, 0.17), cuff=(0.5, 0.82)):
    """Built shoulder on the pivot, upper arm with a belly, elbow ball, forearm that tapers into a bracer."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector(sh), Vector(elbow), Vector(wrist)
    S.joint(up, tones["top"], sh, r[0], r[0], grow=1.06)
    S.limb(up, tones["top"], sh, elbow, (r[0], r[0]), (r[1], r[1] + 0.01), swell=1.1)
    S.joint(fore, tones["joint"], elbow, r[1], r[2], grow=1.08)
    S.limb(fore, tones["limb"], elbow, wrist, (r[2], r[2]), (r[3], r[3]), swell=1.08)
    a, b = elbow.lerp(wrist, cuff[0]), elbow.lerp(wrist, cuff[1])
    S.lathe(fore, tones["cuff"], a, b, [(r[2] * 0.96, 0.0), (r[2] * 1.06, 0.14), (r[3] * 1.2, 0.84), (r[3] * 1.08, 1.0)], sides=7)


def fist(side, tones, grip, along, r=0.21):
    """A closed hand round `along`: the back of the hand in one faceted mass, the knuckles a tone down on its outer
    face."""
    fore = f"forearm.{side}"
    grip, along = Vector(grip), Vector(along).normalized()
    out = along.cross(Y).normalized()
    front = out.cross(along).normalized()
    S.hull(fore, tones["fist"], S.ball(grip, (r, r * 0.95, r * 1.05), n=12, axis=along), jitter=0.05, seed=5)
    S.hull(fore, tones["knuckle"], S.ring_points([(grip - along * r * 0.7 + front * r * 0.55, r * 0.72, r * 0.5),
                                                  (grip + front * r * 0.7, r * 0.86, r * 0.55),
                                                  (grip + along * r * 0.7 + front * r * 0.55, r * 0.72, r * 0.5)],
                                                 sides=6, side=out, front=front))


def snout(bone, tones, y, z, w=0.25, drop=0.3, reach=0.3):
    """The iron snout mask: a wedge pushed ahead of the face, its top plane lighter."""
    S.mass(bone, tones, [Vector(p) for p in (
        (w, y, z), (-w, y, z), (w * 0.84, y - 0.05, z + reach * 0.68), (-w * 0.84, y - 0.05, z + reach * 0.68),
        (w * 0.66, y - drop * 0.86, z + reach), (-w * 0.66, y - drop * 0.86, z + reach), (w, y - drop, z), (-w, y - drop, z),
        (0.0, y - drop * 0.4, z + reach * 1.08))])


def tusks(bone, tones, base, mid, tip, r=0.11):
    """Two thick tusks out of the jaw, curving up beside the snout."""
    for s in (-1, 1):
        S.loft(bone, tones, [(S.mirror(base, s), r, r), (S.mirror(mid, s), r * 0.8, r * 0.8), (S.mirror(tip, s), 0.0, 0.0)], sides=5)


def axe_head(bone, tones, centre, out, aim, scale=1.0):
    """Bearded axe head between the eye and the bit: the dark eye round the haft and the grey cheek that fans out,
    the beard dropping toward the hand. The pale bit itself is the caller's (the grip is measured on it)."""
    side = out.cross(aim).normalized()
    k = scale
    S.loft(bone, tones["eye"], [(centre - aim * 0.3 * k, 0.14, 0.15), (centre - aim * 0.2 * k, 0.2, 0.19),
                                (centre + aim * 0.2 * k, 0.2, 0.19), (centre + aim * 0.3 * k, 0.14, 0.15)],
           sides=6, side=out, front=side)
    cheek = [(0.08, -0.16), (0.3, -0.26), (0.68, -0.72), (0.68, 0.46), (0.3, 0.2), (0.08, 0.16)]
    S.profile(bone, tones["cheek"], [(a * k, b * k) for a, b in cheek], 0.17, origin=centre, u=out, v=aim)


# ---- o002's own gear --------------------------------------------------------------------------------------------

def head():
    """Pointed rust hood in one skin (the rim opens over the brow, the crown leans to a tip fallen back), the face in
    its shadow with the lit eye slit, the iron snout pushed ahead of the rim and two thick tusks."""
    S.loft("head", LIMB, [((0, 1.98, 0.03), 0.25, 0.24, 0.26), ((0, 2.14, 0.08), 0.26, 0.28, 0.26), ((0, 2.3, 0.08), 0.26, 0.28, 0.26)],
           sides=8, axis=Y)
    S.loft("head", ("hood_lt", "hood_lt", "hood"),
           [((0, 2.1, 0.04), 0.3, 0.3, 0.33), ((0, 2.3, 0.1), 0.38, 0.4, 0.37), ((0, 2.5, 0.07), 0.3, 0.32, 0.32),
            ((0, 2.68, -0.03), 0.19, 0.2, 0.22), ((0, 2.8, -0.16), 0.07, 0.07, 0.08), ((0, 2.84, -0.26), 0.0, 0.0)], sides=8, axis=Y)
    # the face in the hood's shadow: a dark plate set in the opening
    S.hull("head", "shade", [(s * x, y, z) for s in (-1, 1) for x, y, z in
                             ((0.25, 2.5, 0.36), (0.3, 2.3, 0.38), (0.24, 2.12, 0.36), (0.14, 2.52, 0.43), (0.16, 2.14, 0.44),
                              (0.2, 2.3, 0.2))])
    for s in (-1, 1):       # the lit slit, one bar each side meeting in a shallow V
        S.box("head", "eye", (s * 0.125, 2.4, 0.46), (0.25, 0.115, 0.09), bevel=0.015, axes=(X + Y * (0.22 * s), Y, Z))
    snout("head", ("iron_lt", "iron", "iron_dk"), 2.34, 0.34, w=0.27, drop=0.32, reach=0.42)
    tusks("head", ("tusk", "tusk", "tusk_dk"), (0.19, 2.1, 0.54), (0.35, 2.18, 0.78), (0.39, 2.52, 0.88), r=0.135)


def mantle():
    """The hood's wide torn collar in rust, one value under the crown (hood_lt above, hood here), one skin that stays proud of the chest all round: a ramp from the neck over the
    traps, cut high on the traps (shoulders and arms stay bare) and falling to the breast and the nape, where the dark
    hem ends in large points."""
    def sag(i, a):
        return 0.2 * math.cos(a) ** 4

    def torn(i, a):
        return sag(i, a) + (0.14 * abs(math.cos(a)) if i % 2 else 0.08 + 0.34 * abs(math.cos(a)))

    rings = [oval(2.3, 0.26, 0.3, 0.3, z=0.06), oval(2.24, 0.34, 0.37, 0.36, z=0.06), oval(2.18, 0.48, 0.45, 0.47, z=0.04),
             oval(2.13, 0.55, 0.6, 0.6, z=0.03, drop=sag), oval(2.115, 0.58, 0.62, 0.62, z=0.03, drop=torn),
             oval(2.13, 0.44, 0.46, 0.46, z=0.03, drop=sag)]
    S.skin("spine", ("hood", "hood", "hood_dk"), rings, paint=lambda k, i: "hood_dk" if k >= 3 and abs(i - 5.5) < 3 else None)


def pack():
    """The pack on the back in one rounded skin with the trench lantern standing on it (the lit body between a dark
    foot and a dark cap) and the two rag ties."""
    S.loft("spine", PACK, [((0, 1.4, -0.58), 0.2, 0.13, 0.13), ((0, 1.52, -0.63), 0.31, 0.22, 0.22), ((0, 1.86, -0.66), 0.33, 0.24, 0.24),
                           ((0, 2.02, -0.62), 0.26, 0.19, 0.19), ((0, 2.08, -0.6), 0.18, 0.13, 0.13)], sides=8, axis=Y)
    S.lathe("spine", "lamp", (0, 2.02, -0.6), (0, 2.14, -0.6), [(0.2, 0.0), (0.26, 0.5), (0.24, 1.0)], sides=6)
    S.lathe("spine", "glow", (0, 2.1, -0.6), (0, 2.48, -0.6), [(0.23, 0.0), (0.26, 0.25), (0.25, 0.75), (0.21, 1.0)], sides=6)
    S.lathe("spine", "lamp", (0, 2.46, -0.6), (0, 2.58, -0.6), [(0.22, 0.0), (0.2, 0.4), (0.07, 0.9), (0.0, 1.0)], sides=6)
    for s in (-1, 1):
        S.loft("spine", "rag", [((s * 0.2, 1.62, -0.84), 0.1, 0.04), ((s * 0.22, 1.36, -0.87), 0.09, 0.04), ((s * 0.23, 1.12, -0.86), 0.03, 0.02)],
               shape="rect", side=X, front=Z)


def horn():
    """The drinking horn on the left hip: one curved skin, wide mouth up, tip turned back."""
    S.sweep("pelvis", ("horn", "horn", "horn_dk"), [((0.52, 1.24, -0.06), 0.13), ((0.6, 1.06, -0.12), 0.115), ((0.6, 0.9, -0.26), 0.08),
                                                    ((0.54, 0.84, -0.44), 0.0)], side=X, sides=6)


def axe(bone="forearm.R"):
    """One-handed bearded axe: a thick turned haft that runs past the head, the dark eye and the grey cheek
    (axe_head), the cream bit in an arc, a spike behind; the blade lies outward (the match camera sees it from
    above). Pommel, haft tip, bit and spike are the original's pieces."""
    aim = AIM
    face = Vector((-0.25, 0, 0.97))                              # o fio para a frente, um pouco para fora: a câmera de partida (de lado) vê a lâmina larga
    out = (face - aim * aim.dot(face)).normalized()
    top = TIP + aim * 0.16
    S.lathe(bone, ("wood_lt", "wood", "wood"), BUTT, top.lerp(BUTT, 0.12), [(0.11, 0.0), (0.135, 0.25), (0.12, 0.6), (0.125, 1.0)], sides=6)
    H.frustum(bone, "wood", top.lerp(BUTT, 0.14), top, (0.125, 0.125), (0.09, 0.09), sides=6)                # ponta do cabo
    H.frustum(bone, "axe", BUTT - aim * 0.1, BUTT + aim * 0.12, (0.15, 0.15), (0.12, 0.12), sides=6)       # pomo
    c = TIP - aim * 0.2

    def at(o, f):
        return c + (out * o + aim * f) * HEAD

    axe_head(bone, {"eye": ("axe_dk", "axe_dk", "axe_dk"), "cheek": "axe"}, c, out, aim, HEAD)
    H.panel(bone, "edge", [at(0.66, -0.65), at(0.74, -0.74), at(0.88, -0.56), at(0.95, -0.1), at(0.88, 0.34), at(0.74, 0.5), at(0.66, 0.44)],
            thickness=0.1)                                                                                       # fio em arco
    H.frustum(bone, "axe", at(-0.12, 0), at(-0.46, 0), (0.1, 0.15), (0.02, 0.03), sides=4)                 # espigão


def make():
    head()
    trunk(CHEST, HIPS, ORC, (1.22, 1.5, 1.84, 2.04, 2.2), (0.84, 0.98, 1.26, 1.44), (1.26, 1.43))
    mantle()
    pack()
    kilt(SKIRT, ORC, (0.52, 0.62, 0.95, 1.3))
    horn()
    for s, side in S.SIDES:
        x = s * LEG_X
        leg(s, side, ORC, (s * 0.29, HIP - 0.04, 0), (x, KNEE, 0), (x, ANKLE + 0.04, 0))
        arm(side, ORC, (s * 0.84, 1.99, 0.0), ELBOW[side], WRIST[side])
    fist("R", ORC, GRIP, AIM)
    down = (Vector(WRIST["L"]) - Vector(ELBOW["L"])).normalized()
    fist("L", ORC, Vector(WRIST["L"]) + down * 0.12, down)
    axe()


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


H.build("o002", "biped", PALETTE, make, joints(), hand="R", own_arm=True, faced=True)      # só a direita segura arma; a esquerda é punho vazio
