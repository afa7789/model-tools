"""Orc Peon Builder (builder_orc, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_orc.py OUT_ID=builder_orc-v2 tools/blender/hand_review.sh builder_orc biped

Mesmo peao do original (tools/blender/units/builder_orc.py): orc de pele carvao quente, gorro de couro claro com a
lampada de lente acesa na testa, mandibula prognata com presas creme, canga de couro em faixas com borda creme sobre
os dois ombros, bracadeiras de couro, cinto com fivela clara, saiote de pano, balde aceso no quadril esquerdo, pes
nus escuros e o malho de ferro claro apoiado no ombro direito (cabo grosso de madeira clara). Esqueleto, constantes
de pose e a chamada H.build sao os do original.

A pega e medida na geometria do antebraco direito (o osso pende, a malha sobe ate o cabo): o pomo e as duas faces
chanfradas da cabeca do malho sao as pecas do original, o desenho novo fica entre elas. Os dois vertices que a medida
le sao o anel do fim do corpo da cabeca (raio 0,37 em `hi`) e o anel de cima da bracadeira direita: ficam onde estavam.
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
    # pele em carvão quente (o preto chapado virava buraco na sombra); canga de couro em faixas com borda creme
    "skin": 0x4C4245, "skin_lt": 0x62565A, "foot": 0x352E31, "leather": 0x7A3E26, "leather_lt": 0xA9653F, "cloth": 0x6B4630,
    "edge": 0xE6C690, "eye": 0xFF5A1E, "tusk": 0xE8D2A0, "wood": 0xB98444, "iron": 0xDAD3CC, "iron_dk": 0x7A7074, "iron_md": 0xAFA7A4, "cap": 0xC8945E,
    "bucket": 0x7F5238, "glow": 0xFF7A1A,
    # v2: a dark step of the masses
    "skin_dk": 0x3F373A, "leather_dk": 0x5E2F1E, "cloth_dk": 0x54372A, "cloth_lt": 0x7E553B, "wood_dk": 0x9A6C36, "cap_dk": 0xA87A4A,
    "bucket_dk": 0x643F2B, "tusk_dk": 0xC4AE80, "foot_lt": 0x40383B,
}
SKIN = ("skin_lt", "skin", "skin_dk")
LIMB = ("skin", "skin", "skin_dk")
FOOT = ("foot_lt", "foot", "foot")
CLOTH = ("cloth_lt", "cloth", "cloth_dk")
WOOD = ("wood", "wood", "wood_dk")
IRON = ("iron", "iron", "iron_md")
CAP = ("cap", "cap", "cap_dk")
YOKE = ("leather_lt", "leather_lt", "edge")
BRACER = ("leather", "leather_lt", "leather")

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.5, 0.16, 0.28
WAIST, NECK, TOP = 1.32, 2.05, 2.72
SH_X, SH_Y = 0.55, 2.0
SKIRT_MID = 0.95

# sections (height, half width, half depth front, back)
CHEST = S.body([(1.2, 0.4, 0.37, 0.34), (1.48, 0.5, 0.43, 0.38), (1.78, 0.6, 0.47, 0.42), (2.02, 0.52, 0.4, 0.4),
                (2.2, 0.28, 0.27, 0.3)])
HIPS = S.body([(0.82, 0.38, 0.33, 0.34), (0.98, 0.45, 0.38, 0.38), (1.2, 0.46, 0.4, 0.38), (1.4, 0.44, 0.4, 0.36)])

# malho: cabo grosso e claro, da mão à frente do ombro direito, por cima do ombro e por trás da cabeça, até a
# cabeça de ferro claro atrás das costas (o cabo não atravessa a cabeça)
BUTT, END = Vector((-1.2, 2.112, 0.57)), Vector((0.45, 3.3, -0.75))
R_ELBOW, R_WRIST = Vector((-0.9, 1.44, 0.08)), Vector((-0.91, 2.06, 0.32))
L_ELBOW, L_WRIST = Vector((0.75, 1.4, 0.0)), Vector((0.75, 0.96, 0.03))


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def on(t):
    return BUTT.lerp(END, t)


def oval(y, w, front, back, n=12, drop=None):
    """A ring of n points round the trunk's axis at height y, the first one at the front; drop(a) lowers a point."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        out.append((w * math.sin(a), y - (drop(a) if drop else 0.0), (front if math.cos(a) > 0 else back) * math.cos(a)))
    return out


def head():
    """Sculpted orc head: a skull that narrows upward on a thick neck, the prognathous jaw one lighter wedge pushed
    ahead, a heavy brow over the lit eyes, a broad nose, two large cream tusks, pointed ears; the pale leather cap in
    one turned skin and the lens lamp bolted on its brow."""
    S.loft("head", LIMB, [((0, 1.98, 0.03), 0.22, 0.22), ((0, 2.1, 0.07), 0.27, 0.27, 0.26), ((0, 2.26, 0.1), 0.29, 0.29, 0.27),
                          ((0, 2.4, 0.1), 0.26, 0.27, 0.26), ((0, 2.5, 0.08), 0.2, 0.22)], sides=8, axis=Y)
    S.mass("head", ("skin_lt", "skin_lt", "skin"), [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.26, 2.04, 0.2), (0.27, 2.22, 0.2), (0.2, 2.25, 0.5), (0.17, 2.07, 0.5), (0.07, 2.16, 0.57))])            # jaw
    S.hull("head", "skin", [(0.11, 2.24, 0.34), (-0.11, 2.24, 0.34), (0.09, 2.27, 0.5), (-0.09, 2.27, 0.5),
                            (0.05, 2.4, 0.3), (-0.05, 2.4, 0.3), (0, 2.34, 0.47)])                                  # nose
    S.hull("head", "skin_lt", [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.27, 2.35, 0.18), (0.23, 2.36, 0.4), (0.27, 2.45, 0.18), (0.2, 2.45, 0.38))])                             # brow
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.13, 2.315, 0.375), (0.13, 0.07, 0.06), bevel=0.012, axes=(X + Y * (0.3 * s), Y, Z))
        S.loft("head", ("tusk", "tusk", "tusk_dk"), [((s * 0.17, 2.16, 0.47), 0.085, 0.085), ((s * 0.22, 2.28, 0.54), 0.07, 0.07),
                                                     ((s * 0.23, 2.46, 0.55), 0.0, 0.0)], sides=5)
        S.loft("head", "skin", [((s * 0.24, 2.3, 0.06), 0.1, 0.07), ((s * 0.38, 2.38, 0.03), 0.08, 0.05),
                                ((s * 0.5, 2.48, -0.02), 0.0, 0.0)], sides=4, side=Z, front=Y)                   # ear
    S.lathe("head", CAP, (0, 2.38, 0.05), (0, 2.64, 0.03),
            [(0.27, -0.1), (0.315, 0.0), (0.32, 0.22), (0.27, 0.55), (0.17, 0.85), (0.0, 1.0)], sides=8)
    S.loft("head", "iron_dk", [((0, 2.5, 0.16), 0.26, 0.17), ((0, 2.515, 0.3), 0.26, 0.17), ((0, 2.52, 0.35), 0.23, 0.15)],
           sides=6, side=X, front=Y, axis=Z)
    S.loft("head", "glow", [((0, 2.52, 0.33), 0.22, 0.14), ((0, 2.525, 0.44), 0.215, 0.135), ((0, 2.53, 0.48), 0.15, 0.09)],
           sides=6, side=X, front=Y, axis=Z)


def torso():
    S.loft("spine", SKIN, [CHEST(y) for y in (1.2, 1.48, 1.78, 2.02, 2.2)], sides=12, **CHEST.frame)
    S.loft("pelvis", ("skin", "skin", "skin_dk"), [HIPS(y) for y in (0.82, 0.98, 1.2, 1.4)], sides=12, **HIPS.frame)
    S.belt("pelvis", ("leather", "leather", "leather_dk"), HIPS, 1.16, 1.38, lift=0.06)
    p, n = S.on(HIPS, 0.0, 1.27)
    S.box("pelvis", "iron", p + n * 0.08, (0.3, 0.28, 0.1), bevel=0.04, taper=0.7)

    def torn(a):
        return 0.14 * math.cos(a) ** 2

    rings = [oval(1.2, 0.5, 0.44, 0.42), oval(0.94, 0.53, 0.46, 0.44), oval(0.78, 0.5, 0.44, 0.42, drop=torn),
             oval(0.8, 0.36, 0.3, 0.3, drop=torn)]
    for part in S.skin("pelvis", CLOTH, rings):
        H.soft(part, hem)


def yoke():
    """Canga de couro sobre os dois ombros: one skin per side shaped to the shoulder cap (it starts clear of the neck,
    so head and neck stand free in profile), two broad bands painted flat: light leather over the shoulder, the cream
    edge at its outer end."""
    for s in (-1, 1):
        S.sweep("spine", "leather_lt", [((s * 0.2, 2.2, 0.0), 0.24, 0.08), ((s * 0.52, 2.25, 0.0), 0.36, 0.14),
                                        ((s * 0.88, 2.03, 0.0), 0.37, 0.14), ((s * 1.0, 1.77, 0.0), 0.27, 0.07)],
                side=Z, sides=8, paint=lambda k, i: YOKE[k])


def bucket():
    """Bucket hung from the belt ahead of the left hip, clear of the thigh, hot contents: one large turned body with
    a rolled rim, the glow domed in its mouth (it faces the match camera), a thick bail over it."""
    c, k = Vector((0.62, 0.56, 0.5)), 1.45
    S.lathe("pelvis", ("bucket", "bucket", "bucket_dk"), c, c + Y * 0.34 * k,
            [(0.15 * k, 0.0), (0.19 * k, 0.12), (0.23 * k, 0.82), (0.25 * k, 0.9), (0.24 * k, 1.0)], sides=8)
    S.lathe("pelvis", "glow", c + Y * 0.3 * k, c + Y * 0.4 * k, [(0.235 * k, 0.0), (0.22 * k, 0.5), (0.13 * k, 1.0)], sides=8)
    arch = [(-0.22, 0.0), (-0.16, 0.2), (0.0, 0.29), (0.16, 0.2), (0.22, 0.0), (0.15, 0.0), (0.11, 0.15), (0.0, 0.21), (-0.11, 0.15),
            (-0.15, 0.0)]
    S.profile("pelvis", "iron_dk", [(u * k, v * k) for u, v in arch], 0.09, origin=c + Y * 0.3 * k, u=X, v=Y)


def leg(s, side):
    """Thigh that narrows to a knee ball, a shin that thins to the ankle, a broad bare foot with a toe wedge."""
    hip, knee, ankle = Vector((s * 0.26, HIP + 0.02, 0)), Vector((s * 0.3, KNEE, 0.03)), Vector((s * 0.3, ANKLE, -0.01))
    S.limb(f"thigh.{side}", SKIN, hip, knee, (0.32, 0.33), (0.25, 0.26), swell=1.06)
    S.joint(f"shin.{side}", "skin", knee, 0.25, 0.25, grow=1.1)
    S.limb(f"shin.{side}", LIMB, knee, ankle, (0.25, 0.26), (0.19, 0.21), swell=1.1)
    S.joint(f"foot.{side}", "foot", ankle + Y * 0.02, 0.2, 0.2, grow=1.1)
    x = s * 0.3
    S.loft(f"foot.{side}", FOOT, [((x, 0.03, -0.3), 0.19, 0.16, 0.03), ((x, 0.03, -0.08), 0.25, 0.25, 0.03),
                                  ((x, 0.03, 0.24), 0.27, 0.17, 0.03), ((x, 0.03, 0.52), 0.2, 0.07, 0.03)],
           sides=6, side=X, front=Y, axis=Z)


def arm(side, elbow, wrist, cuff=None):
    """Built shoulder cap tight on the pivot (the yoke lies over it), an upper arm with a belly, an elbow ball and a
    forearm that tapers into the leather bracer with its lighter band painted flat."""
    s = 1 if side == "L" else -1
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh = Vector((s * (SH_X + 0.03), SH_Y, 0.0))
    S.joint(up, "skin", sh, 0.27, 0.27, grow=1.04)
    S.limb(up, SKIN, sh, elbow, (0.27, 0.28), (0.235, 0.245), swell=1.15)
    S.joint(fore, "skin_lt", elbow, 0.245, 0.245, grow=1.06)
    S.limb(fore, LIMB, elbow, wrist, 0.22, 0.165, swell=1.04)
    a, b = cuff or (elbow.lerp(wrist, 0.14), elbow.lerp(wrist, 0.74))
    S.sweep(fore, "leather", [(a, 0.27), (a.lerp(b, 0.3), 0.275), (a.lerp(b, 0.66), 0.25), (b, 0.2)],
            side=X, sides=6, paint=lambda k, i: BRACER[k])


def fist(side, tone, grip, along, r=0.22):
    """A closed hand round `along`: the back of the hand one faceted mass, the knuckles a tone down on its outer face."""
    fore = f"forearm.{side}"
    along = along.normalized()
    out = along.cross(Y).normalized()
    front = out.cross(along).normalized()
    S.hull(fore, tone, S.ball(grip, (r, r * 0.95, r * 1.05), n=12, axis=along), jitter=0.05, seed=5)
    S.hull(fore, "skin", S.ring_points([(grip - along * r * 0.7 + front * r * 0.55, r * 0.72, r * 0.5),
                                        (grip + front * r * 0.7, r * 0.86, r * 0.55),
                                        (grip + along * r * 0.7 + front * r * 0.55, r * 0.72, r * 0.5)],
                                       sides=6, side=out, front=front))


def mallet(bone="forearm.R"):
    """The mallet: a thick turned haft of pale wood with a swell under the hand, an iron socket where it enters the
    head, and the big pale iron head, waisted between its two flared striking faces. The pommel and the two chamfered
    faces are the original's pieces; the grip's tip is the r 0.37 ring at `hi` (the upper face stops just short of it)."""
    S.lathe(bone, WOOD, BUTT, END, [(0.17, 0.0), (0.18, 0.2), (0.15, 0.5), (0.155, 0.8), (0.15, 1.0)], sides=6)
    S.lathe(bone, "iron_dk", on(0.63), on(0.76), [(0.19, 0.0), (0.23, 0.25), (0.25, 1.0)], sides=6)                   # socket
    c, up = on(0.9), Vector((-0.26, 0.94, 0.22))         # a cabeça do malho, grande e clara, atravessada no cabo
    lo, hi = c - up * 0.46, c + up * 0.46
    S.lathe(bone, IRON, lo, hi, [(0.4, 0.1), (0.385, 0.24), (0.34, 0.5), (0.385, 0.76), (0.4, 0.9)], sides=6)
    for t0, t1, ra, rb in ((0.0, 0.12, 0.36, 0.42), (0.88, 0.985, 0.42, 0.365)):      # faces do malho, chanfradas
        H.frustum(bone, "iron_md", tuple(lo.lerp(hi, t0)), tuple(lo.lerp(hi, t1)), (ra, ra), (rb, rb), sides=6)
    H.frustum(bone, "iron", tuple(lo.lerp(hi, 0.9)), tuple(hi), (0.37, 0.37), (0.37, 0.37), sides=6)     # the original body's end ring: the tip of the grip
    H.frustum(bone, "iron_dk", tuple(on(-0.02)), tuple(on(0.05)), (0.14, 0.14), (0.2, 0.2), sides=6)                     # pomo


def make():
    head()
    torso()
    yoke()
    bucket()
    for s, side in S.SIDES:
        leg(s, side)
    arm("L", L_ELBOW, L_WRIST)
    down = (L_WRIST - L_ELBOW).normalized()
    fist("L", "skin_lt", L_WRIST + down * 0.18, down, r=0.22)
    arm("R", R_ELBOW, R_WRIST, cuff=(Vector((-0.9, 1.42, 0.1)), Vector((-0.9, 1.8, 0.3))))      # the original's bracer ends: the grip reads its top ring
    fist("R", "skin_lt", on(0.155), END - BUTT, r=0.23)
    mallet()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        ex = 0.75 if s > 0 else 0.9
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * ex, 1.4, 0))
        out[f"forearm.{side}"] = ((s * ex, 1.4, 0), (s * ex, 0.9, 0))
        out[f"thigh.{side}"] = ((s * 0.26, HIP, 0), (s * 0.3, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.3, KNEE, 0), (s * 0.3, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.3, ANKLE, 0), (s * 0.3, 0.06, 0.5))
    return out


H.build("builder_orc", "biped", PALETTE, make, joints())
