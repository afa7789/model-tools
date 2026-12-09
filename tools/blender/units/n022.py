"""Arqueiro (n022), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n022.py OUT_ID=n022-v2 tools/blender/hand_review.sh n022 biped

The junior form of the Mestre Arqueiro (tools/v2/units/n023.py), in the same construction language: a slim masked elf
with long ears, a hood cut open around a sculpted mask, a long hemmed coat as one bell skin, the quiver slanted across
the back with three fletchings over the right shoulder, and the pale longbow in the left hand with its front tip
raised. Its own differences stay: the pale teal peaked hood and shoulder cape with the lime hem (n023 is gold on top),
the dark gas mask with two lime lenses and a snout filter, the teal apron, the cream gaiters, a plain bow without
scope, no tablet, no bracers of gold.
Same rig family, joints, pose constants, arrow bone, grip word and build call as tools/blender/units/n022.py. The bow
keeps the original's line, its two brass end pieces and the string's end points; between them it is ONE thick pale
skin (the old thin one and n023's thin gold one read weak at true size), the string thin and dark.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import Y  # noqa: E402

PALETTE = {     # the original's tones; below, one step up and one down of each mass
    "slab": 0x4E7E86, "coat": 0x44727C, "coat_dk": 0x36586A, "teal": 0x6CA4A2, "grip": 0x7A5226, "belt": 0x1E7378,
    "cream": 0xE8DEC4, "brass": 0xA07840, "mask": 0x356470, "lens": 0xD4F23C, "bow": 0xE6D2A2, "helm": 0x9ADCCB,
    "band": 0xD4F23C, "sole": 0x263F4C,
    "helm_lt": 0xB4EBDC, "helm_dk": 0x78BEB0, "coat_lt": 0x528490, "slab_lt": 0x5E929A, "mask_dk": 0x2A505C,
    "mask_lt": 0x41757F, "brass_lt": 0xB88E52, "brass_dk": 0x80602F, "bow_lt": 0xF6E8C2, "bow_dk": 0xC9B07E,
    "cream_dk": 0xC4B99C, "teal_dk": 0x558A8A, "string": 0x2E4A58,
}
COAT = ("coat_lt", "coat", "coat_dk")
SLEEVE = ("slab_lt", "slab", "coat")
HOOD = ("helm_lt", "helm", "helm_dk")
MASK = ("mask_lt", "mask", "mask_dk")
BRASS = ("brass_lt", "brass", "brass_dk")
BOW = ("bow_lt", "bow", "bow_dk")
CREAM = ("cream", "cream", "cream_dk")
LEG = ("teal", "teal", "teal_dk")

HIP, KNEE, ANKLE, LEG_X = 1.12, 0.62, 0.14, 0.17
WAIST, NECK, TOP = 1.58, 2.14, 2.72
SH = {"L": (0.4, 2.06, 0.0), "R": (-0.4, 2.06, 0.0)}

# trunk: (height, half width, half depth front, back): chest forward, waist drawn in
CHEST = S.body([(1.38, 0.25, 0.2, 0.2), (1.5, 0.235, 0.185, 0.175), (1.62, 0.235, 0.19, 0.175), (1.84, 0.29, 0.23, 0.2),
                (2.02, 0.33, 0.23, 0.21), (2.13, 0.28, 0.2, 0.2), (2.22, 0.19, 0.16, 0.17)])


def head():
    S.limb("spine", "mask_dk", (0, 2.1, 0.0), (0, 2.32, 0.02), 0.15, 0.13, sides=7)
    # the gas mask: one dark skin with a narrow chin and a high brow, the snout filter one turned piece
    S.loft("head", MASK, [((0, 2.2, 0.05), 0.06, 0.08, 0.08), ((0, 2.27, 0.06), 0.11, 0.125, 0.1),
                          ((0, 2.4, 0.06), 0.165, 0.15, 0.12), ((0, 2.55, 0.05), 0.17, 0.145, 0.12),
                          ((0, 2.68, 0.03), 0.115, 0.1, 0.1)], sides=8, axis=Y)
    S.lathe("head", MASK, (0, 2.33, 0.14), (0, 2.25, 0.42), [(0.085, 0.0), (0.1, 0.45), (0.115, 0.6), (0.115, 0.88),
                                                             (0.07, 1.0)], sides=7)
    for x, r in ((-0.095, 0.085), (0.095, 0.075)):       # two lime lenses, the right one larger (the accent)
        S.loft("head", "lens", [((x, 2.44, 0.12), r), ((x, 2.44, 0.225), r), ((x, 2.44, 0.245), r * 0.7)], sides=8,
               axis=(0, 0, 1))
    # the pale teal hood: a pointed shell, sliced open so its rim frames the mask, with the peak over the brow
    pts = S.ball((0, 2.46, -0.04), (0.235, 0.27, 0.245), n=20) + [(0, 2.74, -0.06), (0, 2.7, 0.06), (0, 2.5, -0.33),
                                                                  (0, 2.3, -0.27), (0, 2.18, -0.16)]
    hood = S.hull("head", "helm", pts)
    S.cut(hood, (0, 2.4, 0.125), (0, -0.2, 1))
    S.tritone(hood, HOOD, top=0.35)
    S.mass("head", ("helm_lt", "helm", "helm_dk"),
           [(-0.21, 2.62, 0.08), (0.21, 2.62, 0.08), (-0.19, 2.55, 0.12), (0.19, 2.55, 0.12), (0, 2.72, 0.04),
            (-0.07, 2.55, 0.5), (0.07, 2.55, 0.5), (0, 2.58, 0.58), (0, 2.52, 0.54)])
    # the lime band round the hood over the brow: the accent the match camera sees
    S.loft("head", "band", [((0, 2.52, -0.04), 0.225, 0.24), ((0, 2.54, -0.04), 0.245, 0.26), ((0, 2.61, -0.04), 0.232, 0.247),
                            ((0, 2.63, -0.04), 0.2, 0.215)], sides=10, axis=Y)
    for s in (-1, 1):       # long elf ears through the hood
        S.loft("head", CREAM, [((s * 0.17, 2.43, -0.01), 0.055, 0.1), ((s * 0.34, 2.55, -0.03), 0.045, 0.075),
                               ((s * 0.54, 2.68, -0.05), 0.0, 0.0)], sides=4)


def cape():
    """The hood's shoulder cape: one scalloped bell from the throat over the shoulders, its hem the lime band."""
    rows = ((1.93, 0.47, 0.335, 0.35, -0.02), (2.07, 0.45, 0.32, 0.34, -0.02), (2.26, 0.3, 0.23, 0.26, -0.01),
            (2.4, 0.2, 0.185, 0.21, 0.0))
    rings = [[(u, y, z + v) for u, v in S.pleated(w, f, b, folds=8, deep=0.07 if k < 2 else 0.0)]
             for k, (y, w, f, b, z) in enumerate(rows)]
    S.skin("spine", HOOD, rings, paint=lambda k, i: "band" if k == 0 else None)


def torso():
    S.loft("spine", COAT, [CHEST(y) for y in (1.5, 1.62, 1.84, 2.02, 2.13, 2.22)], sides=10, **CHEST.frame)
    S.belt("pelvis", "belt", CHEST, 1.42, 1.6, lift=0.045, sides=10)


def hem(p):
    return {"pelvis": 1.0} if p[1] > 1.05 else {"pelvis": 0.35, "thigh.L" if p[0] > 0 else "thigh.R": 0.65}


def coat():
    """One bell skin from the belt to the dark hem; its three front facets are the teal apron."""
    n = 14

    def ring(y, w, f, b, off):
        out = []
        for i in range(n):
            a = 2 * math.pi * (i + 0.5) / n
            c = math.cos(a)
            out.append((w * math.sin(a), y, off + (f if c > 0 else b) * c))
        return out

    rings = [ring(1.5, 0.26, 0.205, 0.2, 0.0), ring(1.14, 0.335, 0.27, 0.27, -0.02), ring(0.8, 0.405, 0.325, 0.33, -0.04),
             ring(0.64, 0.445, 0.35, 0.36, -0.05), [(0, 0.82, -0.04)] * n]
    apron = (n - 2, n - 1, 0)

    def paint(k, i):
        if k < 2:
            return "teal" if i in apron else ("coat_lt", "coat")[k]
        return "coat_dk"

    for part in S.skin("pelvis", COAT, rings, paint=paint):
        H.soft(part, hem)


def legs():
    for s, side in S.SIDES:
        x = s * LEG_X
        th, sh, ft = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
        S.joint(th, "teal_dk", (x, HIP + 0.02, 0), 0.15, 0.16, grow=1.05)
        S.limb(th, LEG, (x, HIP + 0.02, 0), (x, KNEE, 0.03), (0.15, 0.16), (0.12, 0.13), swell=1.05)
        S.joint(sh, "teal_dk", (x, KNEE, 0.04), 0.12, 0.13, grow=1.08)
        S.limb(sh, "coat_dk", (x, KNEE + 0.02, 0.03), (x, 0.4, 0.01), (0.13, 0.14), (0.115, 0.125), swell=1.1)
        S.loft(sh, CREAM, [((x, 0.5, 0.01), 0.125, 0.135), ((x, 0.44, 0.01), 0.16, 0.17), ((x, 0.3, 0.0), 0.14, 0.15),
                           ((x, 0.24, 0.0), 0.12, 0.13)], sides=8)                                     # pale gaiter
        S.limb(sh, "coat_dk", (x, 0.3, 0.0), (x, ANKLE, 0.0), (0.125, 0.135), (0.115, 0.125))
        S.joint(ft, "coat_dk", (x, ANKLE + 0.04, 0.0), 0.12, 0.125, grow=1.12)
        boot = S.loft(ft, "coat_dk", [((x, 0.1, -0.17), 0.09, 0.08, 0.1), ((x, 0.13, -0.06), 0.135, 0.13, 0.13),
                                      ((x, 0.11, 0.16), 0.15, 0.1, 0.11), ((x, 0.07, 0.34), 0.115, 0.06, 0.07),
                                      ((x, 0.04, 0.44), 0.05, 0.03, 0.04)], sides=8, side=(1, 0, 0), front=Y, axis=(0, 0, 1))
        S.cut(boot, (0, 0.0, 0), (0, -1, 0))
        S.split(boot, (0, 0.05, 0), (0, -1, 0), tone="sole")


# pose do papel (idle_fwd / walk_fwd): arco levado na mao esquerda AO LADO do corpo, ponta da frente erguida (PITCH) e
# um pouco aberta para fora: deitado e nivelado a altura da cintura ele cruzava a silhueta do tronco no perfil e a
# frente da barriga de frente (lia como arco atravessado no peito). O punho fica EMBAIXO do ombro, fora da barra do
# casaco: os ataques giram o braco como o da familia (pendurado), so assim a mao vai para a frente do ombro no disparo.
# PITCH fica abaixo de 30 graus: acima disso rig_strike (UPRIGHT) le o arco como levado em pe ao longo do antebraco e
# troca o disparo pelo de antebraco pendurado (o arco subia acima da cabeca, colado ao corpo)
PITCH, OUT, HALF = math.radians(22), math.radians(5), 1.15
MID = (0.56, 1.3, 0.24)
AIM = (math.sin(OUT) * math.cos(PITCH), math.sin(PITCH), math.cos(OUT) * math.cos(PITCH))      # do cabo a ponta da frente
BELLY = (0.0, math.cos(PITCH), -math.sin(PITCH))                                                # para onde as pontas curvam (a corda)


def on_bow(t, lift=0.0):
    """Ponto do arco a t metros do meio (ponta da frente +), `lift` para o lado da corda."""
    return tuple(MID[i] + AIM[i] * t + BELLY[i] * lift for i in range(3))


# o braco direito (o da corda) pende solto, como o da familia: so assim ele vai ate o arco e recua ate o rosto no disparo
# (com a mao direita tambem no arco, atravessada a frente do corpo, ela caia para tras do quadril)
ELBOW = {"L": (0.6, 1.7, -0.1), "R": (-0.48, 1.6, -0.05)}
WRIST = {"L": on_bow(0.0), "R": (-0.47, 1.2, 0.08)}


def arms():
    """A lighter sleeve than the coat (the same tone fused the arm with the body), a dark bracer flared at the elbow,
    a brown glove."""
    for side in "LR":
        up, fore = f"arm.{side}", f"forearm.{side}"
        sh, el, wr = Vector(SH[side]), Vector(ELBOW[side]), Vector(WRIST[side])
        S.joint(up, "slab", sh, 0.14, 0.15, grow=1.05)
        S.limb(up, SLEEVE, sh + Vector((0, 0.03, 0)), el, (0.14, 0.15), (0.115, 0.12), swell=1.05)
        S.joint(fore, "coat", el, 0.12, 0.12, grow=1.1)
        S.loft(fore, ("coat", "coat_dk", "coat_dk"),
               [(tuple(el.lerp(wr, 0.1)), 0.11, 0.115), (tuple(el.lerp(wr, 0.3)), 0.135, 0.14),
                (tuple(el.lerp(wr, 0.7)), 0.11, 0.115), (tuple(wr), 0.095, 0.1)], sides=8)
    x, y, z = WRIST["L"]
    S.hull("forearm.L", "grip", S.ball((x, y + 0.01, z), (0.115, 0.11, 0.125), n=12))                   # fist on the bow
    x, y, z = WRIST["R"]
    S.limb("forearm.R", "grip", (x, y + 0.03, z), (x, y - 0.2, z + 0.04), (0.09, 0.1), (0.06, 0.07), swell=1.25)


def bow():
    """The 2.5 m longbow across the left fist, on the original's line: ONE thick pale skin between the original's
    two brass end pieces (the grip is measured on those), a brown wrapped grip, a thin dark string."""
    f = "forearm.L"
    path = [(-HALF, 0.34, 0.085, 0.075), (-0.98, 0.25, 0.115, 0.1), (-0.7, 0.1, 0.145, 0.125), (-0.32, 0.015, 0.16, 0.135),
            (-0.14, 0.0, 0.125, 0.115), (0.14, 0.0, 0.125, 0.115), (0.32, 0.015, 0.16, 0.135), (0.7, 0.1, 0.145, 0.125),
            (0.98, 0.25, 0.115, 0.1), (HALF, 0.34, 0.085, 0.075)]
    S.sweep(f, BOW, [(on_bow(t, lift), u, v) for t, lift, u, v in path], side=(1, 0, 0), sides=6)
    for t0, t1 in ((-HALF, -HALF - 0.09), (HALF, HALF + 0.09)):
        H.frustum(f, "brass", on_bow(t0, 0.34), on_bow(t1, 0.36), (0.08, 0.08), (0.06, 0.06), sides=6)   # the original's end pieces
    S.loft(f, "grip", [(on_bow(-0.2), 0.12), (on_bow(-0.14), 0.15), (on_bow(0.14), 0.15), (on_bow(0.2), 0.12)], sides=6)
    H.frustum(f, "string", on_bow(-HALF, 0.36), on_bow(HALF, 0.36), (0.02, 0.02), (0.02, 0.02), sides=4)


def quiver():
    """The brass quiver slanted across the back, its mouth over the right shoulder, three thick cream fletchings.
    Nothing else on the back."""
    z = -0.4
    S.loft("spine", BRASS, [((0.2, 1.42, z + 0.04), 0.07, 0.06), ((0.17, 1.5, z + 0.03), 0.125, 0.11),
                            ((-0.2, 2.3, z), 0.165, 0.13), ((-0.22, 2.35, z), 0.14, 0.11)], sides=6)
    for i, x in enumerate((-0.14, -0.25, -0.36)):
        S.loft("spine", "cream", [((x, 2.3, z), 0.035, 0.035), ((x - 0.03, 2.44, z), 0.07, 0.075),
                                  ((x - 0.06, 2.58 + 0.03 * i, z), 0.085, 0.09)], sides=4)


# a flecha na mao da corda (osso proprio): pende com o antebraco direito, deita no alvo quando ele puxa a corda, sai
# no disparo (hand_unit._thrown: o jogo larga o projetil nesse quadro) e so ha outra na mao quando o braco volta a pender (H.NEXT_ARROW)
ARROW = H.arrow_bone("forearm.R", WRIST["R"], tuple(WRIST["R"][i] - ELBOW["R"][i] for i in range(3)))


def make():
    H.arrow(ARROW, "grip", "brass", "cream")
    head()
    torso()
    cape()
    coat()
    legs()
    arms()
    bow()
    quiver()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (SH[side], ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


# a mao do arco e a esquerda e a haste aponta para a ponta da FRENTE (fora, frente, cima, em metros): a medida da malha
# tomava a ponta de tras e o arco subia de lado, acima da cabeca
H.build("n022", "biped", PALETTE, make, joints(), extras=[ARROW], thrown="arrow", again=H.NEXT_ARROW,
        hand=f"L:{AIM[0] * HALF:.2f},{AIM[2] * HALF:.2f},{AIM[1] * HALF:.2f}")
