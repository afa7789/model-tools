"""Espírito Vingador / Avenging Spirit (e00B, family wraith), geometry standard v2, user redesign of 2026-12-09.

    UNIT_SCRIPT=tools/v2/units/e00B.py OUT_ID=e00B-v3 tools/blender/hand_review.sh e00B wraith

The ghost of a night-elf assassin (n01Z / n020): a slim elf under a deep pointed hood, the long ears out through it,
eyes glowing in its shadow, and a long cloak from the shoulders as the main mass, widening and swept back into three
large torn tongues. No legs: the hips thin out into a trailing tail over a hover gap. One crescent blade in each hand
(the original's, same grip). Pale spectral teal and lilac with violet flame accents: the junior, lighter and colder
form of the Entidade da Aflição (e00A). The game draws the model at about 60% opacity and swings its cloth
(castle_fight tools/cloth_table.py): mid-to-light values, shells that do not bury each other, the cloak wholly behind
the back in `cloak*` tones (top on the spine, hem and tongues on the tail bone) and the body tails in `streamer*`.
Skeleton, joints, pose constants and every clip override are the original's (tools/blender/units/e00B.py), unchanged.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402
from mathutils import Quaternion, Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # hood and shoulder cowl: the light top tone (the sheet's teal headpiece)
    "hood_lt": 0xB4F6E6, "hood": 0x7FDCCB, "hood_dk": 0x55B4AC, "shade": 0x6A5CB0,
    # cloak: teal falling into pale lilac, violet flame at the torn tongues
    "cloak_lt": 0x84D6CE, "cloak": 0x5BB9BE, "cloak_dk": 0x94A2E2, "cloak_md": 0xB45CF2,
    # body
    "skin": 0xBBA6EC, "vest_lt": 0x8E98DC, "vest": 0x7480C8, "vest_dk": 0x5C66B0, "cuff": 0x5560A8,
    "streamer": 0x8C7ED4, "streamer_lt": 0xC2C8EA, "gold": 0xDDB95C, "hair": 0x3F9C84, "hair_dk": 0x2F7E6E,
    "paul": 0xA4B0DC, "trim": 0xE4FFF6, "eye": 0x9CFFEA,
    "blade": 0xD2CCF2, "blade_lt": 0xEEEAFF, "blade_dk": 0xA59ADC, "flame": 0xC47CF6, "flame_dk": 0xA85CE8,
}
VEST = ("vest_lt", "vest", "vest_dk")
COWL = ("hood_lt", "hood", "hood_dk")
FLAME = ("flame", "flame", "flame_dk")

SH = {"L": (0.24, 1.84, 0.0), "R": (-0.24, 1.84, 0.0)}
EL = {"L": (0.42, 1.42, 0.02), "R": (-0.42, 1.42, 0.02)}
WR = {"L": (0.52, 1.14, 0.14), "R": (-0.52, 1.14, 0.14)}

# the trunk: (height, half width, half depth front, half depth back)
CHEST = S.body([(1.26, 0.17, 0.13, 0.13), (1.42, 0.15, 0.12, 0.12), (1.6, 0.2, 0.17, 0.14), (1.76, 0.24, 0.19, 0.15),
                (1.86, 0.22, 0.15, 0.14)])


def lower():
    """Hips as a short rigid stub; under them the body thins out into one tail drawn back over the hover gap, and a
    pale tabard tongue hangs from the belt in front (both `streamer`: the game swings them)."""
    S.loft("base", "vest_dk", [((0, 1.44, 0), 0.16, 0.13), ((0, 1.28, 0), 0.215, 0.16, 0.17), ((0, 1.1, -0.01), 0.18, 0.14)],
           sides=10, axis=Y)
    S.sweep("base", "streamer", [((0, 1.14, 0.0), 0.17, 0.13), ((0, 0.92, -0.06), 0.16, 0.13), ((0, 0.68, -0.22), 0.11, 0.09),
                                 ((0, 0.46, -0.48), 0.0, 0.0)], sides=6)
    S.profile("base", "streamer_lt", [(-0.13, 1.3), (0.13, 1.3), (0.1, 0.98), (0.0, 0.7), (-0.1, 0.98)], 0.06,
              origin=(0, 0, 0.15), u=X, v=Y, bevel=0.012)


def torso():
    """One slim skin: narrow waist, the chest ahead; a gold band on the waist (the neck is
    inside the cowl: not built, it would show through as a dark core)."""
    S.loft("spine", VEST, [CHEST(y) for y in (1.26, 1.42, 1.6, 1.76, 1.86)], sides=10, **CHEST.frame)
    S.belt("spine", "gold", CHEST, 1.3, 1.42, lift=0.035, sides=10)                   # over the base/spine pivot


def cowl():
    """The hood's collar spread over the shoulders: the light top tone the match camera sees."""
    S.loft("spine", COWL, [((0, 1.8, 0.0), 0.33, 0.21, 0.17), ((0, 1.9, 0.0), 0.31, 0.2, 0.17), ((0, 1.99, 0.0), 0.2, 0.15, 0.15),
                           ((0, 2.05, 0.0), 0.12, 0.11, 0.12)], sides=10, axis=Y)


def hood():
    """Deep pointed hood: one skin from the rim round the face back to a drooping tip; the rim's cap is the shadow
    the face sits in. Lower face, large eyes pushed forward, long ears out through the sides, one long lock of hair
    falling out over the chest."""
    def ring(c, hw, hh, peak=0.0, lean=0.0):
        pts = []
        for i in range(8):
            a = math.pi * i / 4
            up = math.cos(a)
            pts.append(Vector((c[0] + hw * math.sin(a), c[1] + hh * up + (peak if i == 0 else 0.0), c[2] + lean * up)))
        return pts
    tip = Vector((0, 2.26, -0.5))
    tones = ("hood_lt", "hood", "hood", "hood_dk", "hood_dk", "hood", "hood", "hood_lt")
    S.skin("head", "shade", [ring((0, 2.19, 0.15), 0.175, 0.2, peak=0.06, lean=0.05), ring((0, 2.22, 0.0), 0.24, 0.26, peak=0.03),
                             ring((0, 2.26, -0.2), 0.2, 0.2), [tip] * 8], paint=lambda k, i: tones[i])
    S.hull("head", "skin", [(0, 2.03, 0.2), (0.085, 2.08, 0.17), (-0.085, 2.08, 0.17), (0.11, 2.27, 0.18), (-0.11, 2.27, 0.18),
                            (0, 2.14, 0.25), (0, 2.28, 0.2), (0.09, 2.06, 0.11), (-0.09, 2.06, 0.11), (0.11, 2.27, 0.11),
                            (-0.11, 2.27, 0.11)])
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.065, 2.21, 0.2), (0.085, 0.055, 0.06), bevel=0.012)
        S.loft("head", "skin", [((s * 0.2, 2.2, 0.02), 0.075, 0.05), ((s * 0.36, 2.3, -0.06), 0.06, 0.035),
                                ((s * 0.56, 2.44, -0.2), 0.0, 0.0)], sides=4, shape="point", side=Y, front=Z)    # ears
    S.sweep("spine", ("hair", "hair", "hair_dk"),
            [((0.1, 2.02, 0.16), 0.06, 0.05), ((0.15, 1.82, 0.24), 0.085, 0.06), ((0.17, 1.58, 0.23), 0.075, 0.055),
             ((0.15, 1.34, 0.2), 0.0, 0.0)], sides=6)


def pauldron(s, arm):
    """A small shell on the shoulder and one pale spike up and out."""
    S.loft(arm, ("paul", "paul", "cuff"), [((s * 0.24, 1.97, 0.0), 0.06, 0.1), ((s * 0.34, 1.95, 0.0), 0.1, 0.15),
                                             ((s * 0.43, 1.84, 0.0), 0.08, 0.14), ((s * 0.46, 1.74, 0.0), 0.0, 0.0)],
           sides=8, side=Y, front=Z)
    S.loft(arm, "trim", [((s * 0.34, 1.94, 0.0), 0.075), ((s * 0.43, 2.01, -0.01), 0.06), ((s * 0.55, 2.12, -0.03), 0.0)], sides=5)


def arm(s, side):
    """Bare slim spectral arm, a leather bracer from the elbow, the fist closed on the crescent's grip; one large
    violet wisp streams back from the elbow (on the upper arm's bone: the forearm's geometry is the measured grip)."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(SH[side]), Vector(EL[side]), Vector(WR[side])
    pauldron(s, up)
    S.limb(up, "skin", sh, el, (0.09, 0.095), (0.075, 0.08), swell=1.1)
    S.joint(fore, "cuff", el, 0.08, 0.085, grow=1.15)                                                    # elbow, on the pivot
    S.limb(fore, "cuff", el, el.lerp(wr, 0.8), (0.085, 0.09), (0.09, 0.095), swell=1.1)                  # bracer
    S.hull(fore, "skin", S.ball(wr + Vector((0, -0.01, 0.0)), (0.095, 0.095, 0.105), n=12))              # fist
    S.sweep(up, FLAME, [((s * 0.46, 1.44, -0.08), 0.07, 0.05), ((s * 0.59, 1.4, -0.3), 0.17, 0.055),
                        ((s * 0.67, 1.42, -0.52), 0.13, 0.05), ((s * 0.66, 1.56, -0.78), 0.0, 0.0)], sides=6)


# the cloak: (height, z of its two edges, half width, how far its middle bellies back, how far its middle sags, crease)
CLOAK = [(1.94, -0.13, 0.28, 0.12, 0.0, 0.0), (1.6, -0.17, 0.42, 0.17, 0.0, 0.02), (1.3, -0.22, 0.52, 0.22, 0.0, 0.05),
         (1.02, -0.34, 0.6, 0.26, 0.05, 0.08), (0.78, -0.52, 0.68, 0.28, 0.2, 0.1), (0.52, -0.96, 0.2, 0.03, 0.0, 0.0)]
# the lilac band is spine-led at its top ring: the cloth table takes it as part of the hanging cloak, and the shell
# runs on into the root of the middle tongue, so every tongue under it (tail bone) touches the box it is tested against
CLOAK_W = [{"spine": 1.0}, {"spine": 1.0}, {"spine": 1.0}, {"spine": 0.6, "tail": 0.4}, {"tail": 1.0}, {"tail": 1.0}]
CLOAK_TONE = ("cloak_lt", "cloak", "cloak", "cloak_dk", "cloak_dk")
CLOAK_THICK = 0.05
# (the row it hangs from, where on it, half width, the tip, tone per band)
TONGUES = [(4, -0.7, 0.2, (-0.7, 0.52, -1.0), ("cloak_dk", "cloak_md", "cloak_md")),
           (5, 0.0, 0.2, (0.0, 0.3, -1.4), ("cloak_md", "cloak_md", "cloak_md")),
           (4, 0.7, 0.2, (0.7, 0.52, -1.0), ("cloak_dk", "cloak_md", "cloak_md"))]


def _cloak_at(row, u, lift=0.0):
    y, ze, hw, belly, sag, crease = row
    k = 1 - u * u
    return Vector((u * hw, y - sag * k, ze - belly * k + lift + (crease if abs(u) == 0.5 else 0.0)))


def cloak():
    """The main mass: one shell hanging from the collar behind the back (never in front of z = -0.05), widening, bellied
    and creased, teal falling into pale lilac; its hem is swept back on the tail bone, drawn to a V and ends in three large
    tongues, violet flame at the tips."""
    rings = [[_cloak_at(row, u) for u in (-1, -0.5, 0, 0.5, 1)] + [_cloak_at(row, u, CLOAK_THICK) for u in (0.5, 0, -0.5)]
             for row in CLOAK]
    S.skin("spine", "cloak", rings, paint=lambda k, i: CLOAK_TONE[k], weights=CLOAK_W)
    for row, u, hw, tip, tones in TONGUES:
        root = _cloak_at(CLOAK[row], u, CLOAK_THICK / 2) + Y * 0.05
        tip = Vector(tip)
        n = X.cross(tip - root).normalized()
        spots = ((root, hw, 0.04), (root.lerp(tip, 0.28), hw * 1.05, 0.05), (root.lerp(tip, 0.62) - Y * 0.05, hw * 0.7, 0.045))
        section = [[c - X * w, c - n * t, c + X * w, c + n * t] for c, w, t in spots]
        S.skin("tail", "cloak_dk", [*section, [tip] * 4], paint=lambda k, i, tones=tones: tones[k])


LIFT = 0.06     # the original's: blades at hip height, clear of the trunk


OUTER = (0.0, 0.085, 0.12, 0.14, 0.14, 0.12, 0.075, 0.02)      # the original's half widths: the spine stands where its outer edge did
INNER = (0.0, 0.1, 0.16, 0.2, 0.2, 0.16, 0.1, 0.02)             # the cutting edge, drawn in toward the moon's centre
SPINE = {3: (0.6471, 0.3748), 7: (1.2962, 0.9436)}              # (y, z) of the original's two extreme corners: the measured grip
THICK = (0.0, 0.06, 0.075, 0.085, 0.085, 0.085, 0.085, 0.085)   # half thickness: slim out of the fist, the original's from the belly on
EDGE = ("blade", "blade_lt", "blade_lt", "blade", "blade_dk")   # flat, bevel, bevel, flat, spine


def crescent(bone, s, x, scale=1.0):
    """A crescent blade in the y-z plane beside the hip: out of the hand, down and curving forward. The original's
    centre line, thickness and outer edge (its far corners are what the grip is measured from); between them a real
    moon blade: a thick dark spine outside, two broad flats, pale bevels meeting in the cutting edge inside, widest in
    the belly and drawn to a chisel tip."""
    cz, cy, az, by = 0.50 * scale, 1.12 + LIFT, 0.36 * scale, 0.40 * scale
    angles = [math.pi + i * math.pi / 7 for i in range(8)]
    pts = [Vector((0, cy + by * math.sin(t), s * (cz + az * math.cos(t)))) for t in angles]
    pts[0], pts[-1] = Vector((0, 1.14, s * 0.14)), Vector((0, 1.24 + LIFT, s * 0.88 * scale))
    centre = Vector((0, cy + 0.12, s * cz))
    rings = []
    for k, p in enumerate(pts):
        r = (p - centre).normalized()
        out = Vector((0, SPINE[k][0], s * SPINE[k][1])) if k in SPINE else p + r * OUTER[k]
        edge = p - r * INNER[k]
        mid = p - r * INNER[k] * 0.5
        if k == 7:
            mid = edge = Vector((0, 1.3038, s * 0.9044))
        t = THICK[k]
        rings.append([Vector((x, 0, 0)) + q for q in (out + X * t, mid + X * t, edge, mid - X * t, out - X * t)])
    S.skin(bone, "blade", rings, paint=lambda k, i: EDGE[i])
    S.lathe(bone, "cuff", (x, 1.25, s * 0.14), (x, 1.03, s * 0.14), [(0.06, 0.0), (0.045, 0.2), (0.045, 0.8), (0.06, 1.0)], sides=6)


def make():
    cloak()
    lower()
    torso()
    cowl()
    hood()
    for s, side in S.SIDES:
        arm(s, side)
    crescent("forearm.L", 1, 0.54, 1.05)
    crescent("forearm.R", 1, -0.54, 1.05)       # both apart at the hips, curving forward


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * 0.24, 1.84, 0.0), (s * 0.42, 1.42, 0.02))
        out[f"forearm.{side}"] = ((s * 0.42, 1.42, 0.02), (s * 0.52, 1.14, 0.14))
    return out


EXTRAS = [("tail", "base", (0, 1.05, -0.1), (0, 0.42, -1.35))]

# morte (keyed_topple): cada antebraco gira ROLL graus PARA FORA (s * +90) para as duas laminas deitarem abertas
# sem se cruzar a frente da cabeca, e o rastro espectral (tail) dobra para tras rente ao chao em vez de apontar pro ceu.
ROLL, ROLLED = 90.0, (3.0, 5.0)


_W_BONES = ("base", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", "tail")


def hover_walk(f, first, last, hit):
    """Voo predatorio legivel da camera de partida: inclinacao a frente, flutuacao vertical, zig-zag lateral,
    laminas abertas nos flancos balancando alternadas e rastro espectral ondulando atras."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, s2 = math.sin(a), math.sin(2 * a)
    bob = 0.20 * (1 - math.cos(2 * a)) / 2
    return {
        "base": (18 + 5 * s2, 14 * s, 12 * s, 0.16 * s, bob, 0.10 * s2),
        "spine": (4 * math.sin(2 * a - 0.5), -12 * math.sin(a - 0.4), -10 * math.sin(a - 0.5)),
        "head": (-14 - 4 * math.sin(2 * a - 0.5), 4 * s, -2 * s),
        "arm.L": (-4 + 16 * s, -8 + 8 * s, 18 + 8 * s),
        "arm.R": (-4 - 16 * s, 8 + 8 * s, -18 + 8 * s),
        "forearm.L": (-8 + 14 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
        "forearm.R": (-8 - 14 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
        "tail": (12 * math.sin(2 * a - 0.6), 28 * math.sin(a - 0.7), 10 * math.sin(a - 0.7)),
    }, {}


def _dual_chop_pose(f, first, last, _hit):
    """Golpe duplo descendente (attack2, 1..24, contact=9): ergue as duas crescentes acima e a frente dos ombros
    (nunca atras do corpo), desce num talho estendido bem a frente do tronco e da cauda (f3-4) e recolhe suave."""
    tracks = {
        "root": [(1, (0, 0, 0, 0, 0, 0)), (24, (0, 0, 0, 0, 0, 0))],
        "base": [(1, (0, 0, 0, 0, 0, 0)), (4, (-3, 0, 0, 0, 0.05, -0.02)), (7, (-4, 0, 0, 0, 0.09, -0.03)),
                 (8, (-4, 0, 0, 0, 0.09, -0.03)), (9, (20, 0, 0, 0, 0.01, 0.34)), (11, (22, 0, 0, 0, -0.01, 0.36)),
                 (14, (24, 0, 0, 0, -0.04, 0.36)), (17, (12, 0, 0, 0, -0.01, 0.18)), (21, (4, 0, 0, 0, 0.0, 0.05)),
                 (24, (0, 0, 0, 0, 0, 0))],
        "spine": [(1, (0, 0, 0)), (4, (-3, 0, 0)), (7, (-4, 0, 0)), (8, (-4, 0, 0)),
                  (9, (14, 0, 0)), (11, (16, 0, 0)), (14, (18, 0, 0)),
                  (17, (8, 0, 0)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "head": [(1, (0, 0, 0)), (4, (4, 0, 0)), (7, (6, 0, 0)), (8, (6, 0, 0)),
                 (9, (-24, 0, 0)), (11, (-26, 0, 0)), (14, (-28, 0, 0)),
                 (17, (-12, 0, 0)), (21, (-4, 0, 0)), (24, (0, 0, 0))],
        "arm.L": [(1, (0, 0, 0)), (4, (-54, -8, 16)), (7, (-94, -10, 22)), (8, (-98, -10, 22)),
                  (9, (-86, -14, 8)), (11, (-82, -14, 8)), (14, (-72, -14, 10)),
                  (17, (-42, -8, 12)), (21, (-14, -3, 5)), (24, (0, 0, 0))],
        "arm.R": [(1, (0, 0, 0)), (4, (-54, 8, -16)), (7, (-94, 10, -22)), (8, (-98, 10, -22)),
                  (9, (-86, 14, -8)), (11, (-82, 14, -8)), (14, (-72, 14, -10)),
                  (17, (-42, 8, -12)), (21, (-14, 3, -5)), (24, (0, 0, 0))],
        "forearm.L": [(1, (0, 0, 0)), (4, (-10, -2, 4)), (7, (-14, -4, 4)), (8, (-16, -4, 4)),
                      (9, (18, -6, 0)), (11, (20, -6, 0)), (14, (24, -6, 2)),
                      (17, (10, -2, 2)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "forearm.R": [(1, (0, 0, 0)), (4, (-10, 2, -4)), (7, (-14, 4, -4)), (8, (-16, 4, -4)),
                      (9, (18, 6, 0)), (11, (20, 6, 0)), (14, (24, 6, -2)),
                      (17, (10, 2, -2)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "tail": [(1, (0, 0, 0)), (4, (6, 0, 0)), (7, (8, 0, 0)), (8, (8, 0, 0)),
                 (9, (-18, 0, 0)), (11, (-20, 0, 0)), (14, (-22, 0, 0)),
                 (17, (-10, 0, 0)), (21, (-3, 0, 0)), (24, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}, {}


def _dual_stab_pose(f, first, last, hit):
    """Estocada dupla simetrica (attack3, 1..21, contact=9): tronco alinhado reto a frente (zero torcao),
    prepara as duas crescentes paralelas a frente dos ombros (f1-2), crava ambas retas a frente no alvo (f3-4)
    e recolhe de forma continua e fluida ate o ultimo quadro (zero congelamento)."""
    tracks = {
        "root": [(1, (0, 0, 0, 0, 0, 0)), (21, (0, 0, 0, 0, 0, 0))],
        "base": [(1, (0, 0, 0, 0, 0, 0)), (4, (-8, 0, 0, 0, 0.03, -0.14)), (6, (-10, 0, 0, 0, 0.04, -0.16)),
                 (9, (18, 0, 0, 0, 0.04, 0.36)), (12, (16, 0, 0, 0, 0.04, 0.32)),
                 (16, (6, 0, 0, 0, 0.02, 0.12)), (19, (2, 0, 0, 0, 0.01, 0.03)), (21, (0, 0, 0, 0, 0, 0))],
        "spine": [(1, (0, 0, 0)), (5, (-6, 0, 0)), (9, (12, 0, 0)), (12, (10, 0, 0)),
                  (16, (4, 0, 0)), (21, (0, 0, 0))],
        "head": [(1, (0, 0, 0)), (5, (8, 0, 0)), (9, (-20, 0, 0)), (12, (-18, 0, 0)),
                 (16, (-6, 0, 0)), (21, (0, 0, 0))],
        "arm.L": [(1, (0, 0, 0)), (4, (-26, -6, 22)), (6, (-32, -8, 20)),
                  (9, (-86, -12, 4)), (12, (-82, -12, 4)),
                  (16, (-38, -6, 8)), (19, (-12, -2, 4)), (21, (0, 0, 0))],
        "arm.R": [(1, (0, 0, 0)), (4, (-26, 6, -22)), (6, (-32, 8, -20)),
                  (9, (-86, 12, -4)), (12, (-82, 12, -4)),
                  (16, (-38, 6, -8)), (19, (-12, 2, -4)), (21, (0, 0, 0))],
        "forearm.L": [(1, (0, 0, 0)), (4, (-16, 4, 0)), (6, (-20, 2, 0)),
                      (9, (-12, -4, 0)), (12, (-10, -4, 0)),
                      (16, (-8, 0, 0)), (21, (0, 0, 0))],
        "forearm.R": [(1, (0, 0, 0)), (4, (-16, -4, 0)), (6, (-20, -2, 0)),
                      (9, (-12, 4, 0)), (12, (-10, 4, 0)),
                      (16, (-8, 0, 0)), (21, (0, 0, 0))],
        "tail": [(1, (0, 0, 0)), (5, (12, 0, 0)), (9, (-18, 0, 0)), (12, (-16, 0, 0)),
                 (16, (-6, 0, 0)), (21, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}


def _build_attack3(arm):
    """Substitui attack3 (dual_stab, originalmente 1..37 congelado na metade final) por uma estocada dupla
    simetrica e continua em 1..21 mantendo contact=9."""
    from mathutils import Matrix

    act = bpy.data.actions.get("attack3")
    if act is None:
        return
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
        for fc in list(cb.fcurves):
            cb.fcurves.remove(fc)
    bones = ("root",) + _W_BONES
    frames = {f: {b: K.basis(rest[b], pose.get(b, ())) for b in bones}
              for f, pose in ((f, _dual_stab_pose(f, 1, 21, 9)) for f in range(1, 22))}
    K.key(arm, act, frames, contact=9)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def _spectral_cast(f, first, last, _hit):
    """Feitico espectral aberto: flutua para cima e abre os dois bracos e laminas em crescente largos para cima-fora,
    emoldurando o elmo sem nunca cruzar as laminas sobre o peito ou a cabeca."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "base": (-10.0 * w, 0.0, 0.0, 0.0, 0.24 * w, -0.06 * w),
        "spine": sc(-14.0, 0.0, 0.0),
        "head": sc(-10.0, 0.0, 0.0),
        "arm.L": sc(-112.0, -26.0, 56.0),
        "arm.R": sc(-112.0, 26.0, -56.0),
        "forearm.L": sc(-18.0, -22.0, 16.0),
        "forearm.R": sc(-18.0, 22.0, -16.0),
        "tail": sc(-18.0, 0.0, 0.0),
    }, {}


def _best_blade_roll(arm, meshes):
    """Encontra o giro simetrico (graus) nos antebracos que deita as duas crescentes horizontais na altura do tronco
    (sem pontas pendendo abaixo do corpo que fariam _grounded flutuar a espirito no ar)."""
    graph_fn = bpy.context.evaluated_depsgraph_get
    fore_groups = ("forearm.L", "forearm.R")
    body_groups = ("base", "spine", "head", "tail")
    q_l0 = arm.pose.bones["forearm.L"].rotation_quaternion.copy()
    q_r0 = arm.pose.bones["forearm.R"].rotation_quaternion.copy()
    best = (float("inf"), 0.0)
    for deg in range(-180, 180, 10):
        arm.pose.bones["forearm.L"].rotation_quaternion = q_l0 @ Quaternion((0, 1, 0), math.radians(deg))
        arm.pose.bones["forearm.R"].rotation_quaternion = q_r0 @ Quaternion((0, 1, 0), math.radians(-deg))
        bpy.context.view_layer.update()
        f_lo, f_hi, b_lo = float("inf"), float("-inf"), float("inf")
        graph = graph_fn()
        for o in meshes:
            fg = {o.vertex_groups[n].index for n in fore_groups if n in o.vertex_groups}
            bg = {o.vertex_groups[n].index for n in body_groups if n in o.vertex_groups}
            ev = o.evaluated_get(graph)
            mesh = ev.to_mesh()
            for v in mesh.vertices:
                z = (ev.matrix_world @ v.co).z
                top_g = max(v.groups, key=lambda g: g.weight).group
                if top_g in fg:
                    f_lo, f_hi = min(f_lo, z), max(f_hi, z)
                elif top_g in bg:
                    b_lo = min(b_lo, z)
            ev.to_mesh_clear()
        under = max(0.0, b_lo - f_lo)
        cost = under * 12.0 + (f_hi - f_lo)
        if cost < best[0]:
            best = (cost, float(deg))
    arm.pose.bones["forearm.L"].rotation_quaternion = q_l0
    arm.pose.bones["forearm.R"].rotation_quaternion = q_r0
    return best[1]


def blades_flat(arm):
    K.overlay(arm, {
        "walk": (hover_walk, _W_BONES),
        "attack2": (_dual_chop_pose, ("root",) + _W_BONES),
        "spell": (_spectral_cast, _W_BONES),
    })
    _build_attack3(arm)
    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["wraith"][H.BU.ANIM["death"][len("keyed_"):]]
    H._aimed_death(arm, act, {"keys": motion["keys"], "aims": {d: {"tail": (0.0, 1.0, -0.05)} for d in (5, 6, 7, 10)}})
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    bpy.context.scene.frame_set(last)
    roll = _best_blade_roll(arm, meshes)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        t = min(max((1 + (f - first) * 9 / max(last - first, 1) - ROLLED[0]) / (ROLLED[1] - ROLLED[0]), 0.0), 1.0)
        w = t * t * (3 - 2 * t)
        for side, s in (("L", 1), ("R", -1)):
            pb = arm.pose.bones[f"forearm.{side}"]
            pb.rotation_quaternion = pb.rotation_quaternion @ Quaternion((0, 1, 0), math.radians(s * roll * w))
            pb.keyframe_insert("rotation_quaternion", frame=f)
    arm.animation_data.action = None
    H._grounded(arm, act, motion["floor"], motion.get("grounds", "root"))


H.build("e00B", "wraith", PALETTE, make, joints(), extras=EXTRAS, own_arm=True, faced=True, keyed=blades_flat)
