"""Mestre Arqueiro (n023), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n023.py OUT_ID=n023-v2 tools/blender/hand_review.sh n023 biped

Upgrade of the Archer (n022): the same slim masked elf with long ears, a hood, a long hemmed coat, the quiver
slanted across the back with three fletchings over the right shoulder, a flask, and the pale longbow carried in the
left hand with its front tip raised. The senior form: gold on top (hood, standing scarf collar, bow), the brass
scope on the bow, the tablet on the right forearm, gold bracers and the long tails of the skirt.
Same rig family, joints, pose constants, arrow bone, grip word, build call and base tones as
tools/blender/units/n023.py (the game lays its own tint over them). The bow keeps the original's line, its two end
pieces and the string's end points. Construction: one skin per mass, a joint on every pivot, three tones per mass.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {     # the original's tones, unchanged; below, one step up and one down of each mass
    "teal": 0x358F92, "scarf": 0xE0AE2C, "skirt": 0x2B4245, "pants": 0x5A6B66, "boot": 0x47575A,
    "sash": 0xB5BDB5, "wrap": 0xDDE3D8, "bow": 0xE8B830, "bow_dk": 0x8A5A22, "gold": 0xC49A3A,
    "skin": 0xB79088, "mask": 0xE6E8DA, "hood": 0xF0C23A, "neck": 0x2E4447, "lens": 0x35E0F0, "black": 0x2A3D40,
    "quiver": 0x33484A, "arrow": 0xC9A04A, "bottle": 0xDDE5D6, "cork": 0x8A6040, "tablet": 0xD0DBCB,
    "frame": 0x707B78, "string": 0xE6E8E2, "sleeve": 0x6CC4BE,
    "teal_lt": 0x46A6A8, "teal_dk": 0x2A7578, "hood_lt": 0xF8D662, "hood_dk": 0xC99A22, "scarf_dk": 0xBC8C1E,
    "skirt_lt": 0x3C5A5E, "skirt_dk": 0x223438, "sleeve_dk": 0x4FA39E, "mask_dk": 0xC0C6B6, "gold_lt": 0xDDB556,
    "gold_dk": 0x9A7626, "wrap_dk": 0xB4BCB0, "boot_lt": 0x5C6E71, "bow_lt": 0xF7D45E, "quiver_lt": 0x44595C,
}
JACKET = ("teal_lt", "teal", "teal_dk")
HOOD = ("hood_lt", "hood", "hood_dk")
SCARF = ("scarf", "scarf", "scarf_dk")
SKIRT = ("skirt_lt", "skirt", "skirt_dk")
SLEEVE = ("sleeve", "sleeve", "sleeve_dk")
GOLD = ("gold_lt", "gold", "gold_dk")
WRAP = ("wrap", "wrap", "wrap_dk")
BOOT = ("boot_lt", "boot", "boot")
BOW = ("bow_lt", "bow", "hood_dk")       # bow_dk only on the tips and the grip: a brown underside read as a plank
MASK = ("mask", "mask", "mask_dk")

SH_X, SH_Y, EL_X, EL_Y, WR_X, WR_Y = 0.4, 2.08, 0.53, 1.70, 0.56, 1.40     # cotovelo para fora: o braço colado sumia no tronco
GRIP_X, GRIP_Y, GRIP_Z = 0.56, 1.26, 0.06
WR_R = (-0.5, 1.5, 0.3)      # antebraço direito dobrado à frente com o tablet
LEG_X, HIP, KNEE, ANKLE = 0.18, 1.18, 0.56, 0.1

# trunk and hips: (height, half width, half depth front, back): chest forward, waist drawn in
CHEST = S.body([(1.46, 0.235, 0.185, 0.175), (1.62, 0.235, 0.19, 0.175), (1.84, 0.30, 0.235, 0.205),
                (2.02, 0.345, 0.235, 0.215), (2.13, 0.29, 0.20, 0.20), (2.22, 0.19, 0.16, 0.17)])
HIPS = S.body([(0.98, 0.2, 0.16, 0.16), (1.1, 0.28, 0.22, 0.22), (1.32, 0.285, 0.225, 0.225), (1.5, 0.255, 0.2, 0.195),
               (1.66, 0.24, 0.19, 0.18)])


def head():
    S.limb("spine", "neck", (0, 2.1, 0.0), (0, 2.32, 0.02), 0.15, 0.13, sides=7)
    # the pale oval mask: one skin with a narrow chin, cheekbones and a high brow; a nose ridge
    S.loft("head", MASK, [((0, 2.2, 0.05), 0.055, 0.08, 0.08), ((0, 2.27, 0.06), 0.105, 0.125, 0.1),
                          ((0, 2.4, 0.06), 0.165, 0.15, 0.12), ((0, 2.55, 0.05), 0.17, 0.145, 0.12),
                          ((0, 2.68, 0.03), 0.115, 0.1, 0.1)], sides=8, axis=Y)
    S.hull("head", "mask_dk", [(-0.035, 2.5, 0.18), (0.035, 2.5, 0.18), (0, 2.37, 0.255), (-0.04, 2.36, 0.18),
                               (0.04, 2.36, 0.18)])
    # the gold hood: a drop-shaped shell with its point at the back, sliced open so its rim frames the mask
    pts = S.ball((0, 2.47, -0.05), (0.23, 0.275, 0.235), n=20) + [(0, 2.76, -0.1), (0, 2.74, 0.04), (0, 2.6, -0.34), (0, 2.36, -0.33),
                                                                   (0, 2.2, -0.2)]
    hood = S.hull("head", "hood", pts)
    S.cut(hood, (0, 2.4, 0.115), (0, -0.2, 1))
    S.tritone(hood, HOOD, top=0.35)
    # monocle on the unit's left eye: a gold tube in the mask with the cyan lens (the accent); the other eye a slot
    c = Vector((0.085, 2.5, 0.15))
    S.loft("head", "gold", [(tuple(c), 0.092), ((c.x, c.y, 0.2), 0.092), ((c.x, c.y, 0.22), 0.075)], sides=8,
           axis=(0, 0, 1))
    S.loft("head", "lens", [((c.x, c.y, 0.2), 0.062), ((c.x, c.y, 0.237), 0.05)], sides=8, axis=(0, 0, 1))
    S.hull("head", "black", [(-0.13, 2.515, 0.15), (-0.03, 2.49, 0.19), (-0.13, 2.475, 0.15), (-0.035, 2.535, 0.19),
                             (-0.14, 2.495, 0.1), (-0.03, 2.51, 0.1)])
    for s in (-1, 1):       # long elf ears through the hood
        S.loft("head", "skin", [((s * 0.17, 2.45, -0.01), 0.05, 0.09), ((s * 0.3, 2.57, -0.03), 0.04, 0.065),
                                ((s * 0.43, 2.68, -0.05), 0.0, 0.0)], sides=4)


def torso():
    S.loft("spine", JACKET, [CHEST(y) for y in (1.46, 1.62, 1.84, 2.02, 2.13, 2.22)], sides=10, **CHEST.frame)
    S.plate("spine", "black", CHEST, [(-0.035, 1.6), (0.035, 1.6), (0.11, 2.1), (-0.11, 2.1)], lift=0.03)   # dark V of the jacket
    # the gold scarf: a standing collar open at the throat, flared at the back, and its tail down the back
    collar = [((0, 2.02, 0), S.pleated(0.3, 0.235, 0.24, folds=8, gap=26, apex=0.3)),
              ((0, 2.13, 0), S.pleated(0.29, 0.235, 0.27, folds=8, gap=30, apex=0.25)),
              ((0, 2.3, -0.01), S.pleated(0.275, 0.22, 0.3, folds=8, gap=36, apex=0.2))]
    S.loft("spine", SCARF, collar, sides=8)
    S.loft("spine", "scarf_dk", [((0.02, 2.3, -0.25), 0.16, 0.05), ((0.04, 1.95, -0.27), 0.13, 0.05),
                                 ((0.06, 1.7, -0.28), 0.0, 0.0)], sides=4)
    S.loft("pelvis", "pants", [HIPS(y) for y in (0.98, 1.1, 1.32, 1.5)], sides=10, **HIPS.frame)
    S.belt("pelvis", "sash", HIPS, 1.4, 1.66, lift=0.04, sides=10)


def hem(p):
    return {"pelvis": 1.0} if p[1] > 1.0 else {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def skirt():
    """One bell skin from the sash to a hem that falls to a long point behind and a short one in front."""
    n = 14

    def ring(y, w, f, b, off, drop=False):
        out = []
        for i in range(n):
            a = 2 * math.pi * (i + 0.5) / n
            c = math.cos(a)
            fall = (0.22 * max(0.0, -c) ** 2 + 0.1 * max(0.0, c) ** 3) if drop else 0.0
            out.append((w * math.sin(a), y - fall, off + (f if c > 0 else b) * c - (0.06 * fall / 0.22 if drop and c < 0 else 0)))
        return out

    rings = [ring(1.56, 0.265, 0.205, 0.2, 0.0), ring(1.12, 0.35, 0.275, 0.28, -0.03), ring(0.84, 0.425, 0.33, 0.35, -0.05),
             ring(0.6, 0.475, 0.37, 0.4, -0.08, drop=True), [(0, 0.82, -0.05)] * n]
    tones = ("skirt_lt", "skirt", "skirt", "skirt_dk")       # two values, as the coats of this faction
    for part in S.skin("pelvis", SKIRT, rings, paint=lambda k, i: tones[k]):
        H.soft(part, hem)


def legs():
    for s, side in S.SIDES:
        x = s * LEG_X
        th, sh, ft = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
        S.joint(th, "pants", (x, HIP + 0.02, 0), 0.15, 0.16, grow=1.05)
        S.limb(th, "pants", (x, HIP + 0.02, 0), (x, KNEE, 0.02), (0.15, 0.16), (0.12, 0.13), swell=1.05)
        S.joint(sh, "wrap_dk", (x, KNEE, 0.03), 0.12, 0.13, grow=1.08)
        S.limb(sh, WRAP, (x, KNEE + 0.02, 0.02), (x, 0.28, 0.0), (0.135, 0.145), (0.115, 0.125), swell=1.12)   # pale wraps
        S.loft(sh, BOOT, [((x, 0.37, 0.0), 0.13, 0.14), ((x, 0.33, 0.0), 0.155, 0.165), ((x, 0.25, 0.0), 0.13, 0.14),
                          ((x, ANKLE, 0.0), 0.115, 0.125)], sides=8)                                         # boot shaft, flared cuff
        S.joint(ft, "boot", (x, ANKLE + 0.04, 0.0), 0.12, 0.125, grow=1.12)
        boot = S.loft(ft, "boot", [((x, 0.1, -0.17), 0.09, 0.08, 0.1), ((x, 0.13, -0.06), 0.135, 0.13, 0.13),
                                   ((x, 0.11, 0.16), 0.15, 0.1, 0.11), ((x, 0.07, 0.34), 0.115, 0.06, 0.07),
                                   ((x, 0.04, 0.44), 0.05, 0.03, 0.04)], sides=8, side=(1, 0, 0), front=Y, axis=(0, 0, 1))
        S.cut(boot, (0, 0.0, 0), (0, -1, 0))
        S.split(boot, (0, 0.05, 0), (0, -1, 0), tone="skirt")


def arm(s, side):
    """Light teal sleeve (the jacket's teal fused the arm with the body), a long gold bracer flared at the elbow."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el = Vector((s * SH_X, SH_Y, 0)), Vector((s * EL_X, EL_Y, 0))
    wr = Vector((s * WR_X, WR_Y, 0)) if side == "L" else Vector(WR_R)
    S.joint(up, "sleeve", sh, 0.15, 0.16, grow=1.08)
    S.limb(up, SLEEVE, sh + Vector((0, 0.03, 0)), el, (0.145, 0.155), (0.12, 0.125), swell=1.05)
    S.joint(fore, "sleeve_dk", el, 0.125, 0.125, grow=1.1)
    S.loft(fore, GOLD, [(tuple(el.lerp(wr, 0.12)), 0.115, 0.12), (tuple(el.lerp(wr, 0.3)), 0.14, 0.145),
                        (tuple(el.lerp(wr, 0.66)), 0.115, 0.12), (tuple(wr), 0.1, 0.105)], sides=8)
    return wr


def hands():
    x, y, z = WR_R
    wr = Vector(WR_R)
    S.limb("forearm.R", "skin", wr, (x + 0.02, y - 0.05, z + 0.22), (0.085, 0.075), (0.06, 0.05), swell=1.2)
    # the tablet strapped on top of the right forearm: a chamfered frame and its pale screen
    along = Vector((0, 0.06, 0.44)).normalized()
    up = along.cross(X).normalized()
    c = Vector((x - 0.02, y + 0.135, z - 0.08))
    S.box("forearm.R", "frame", c, (0.4, 0.44, 0.07), bevel=0.02, axes=(X, along, up))
    S.box("forearm.R", "tablet", c + up * 0.03, (0.31, 0.35, 0.04), bevel=0.01, axes=(X, along, up))
    S.limb("forearm.L", "skin", (WR_X, WR_Y, 0.02), (GRIP_X, GRIP_Y + 0.06, GRIP_Z - 0.01), 0.085, 0.09)
    S.hull("forearm.L", "skin", S.ball((GRIP_X, GRIP_Y + 0.02, GRIP_Z), (0.105, 0.1, 0.115), n=12))     # fist on the grip


# o arco deitado e nivelado ao lado do quadril cruzava a silhueta do tronco no perfil (lia como atravessado no corpo):
# a ponta da frente sobe PITCH graus em torno do cabo. Abaixo de 30: acima disso rig_strike (UPRIGHT) le o arco como
# levado em pe ao longo do antebraco e troca o disparo pelo de antebraco pendurado.
PITCH = 22.0


def tilt(p):
    return H.lifted(p, (GRIP_Y, GRIP_Z), PITCH)


def bow():
    """The 2.5 m bow across the left fist, on the original's line: ONE thick gold skin between the original's two
    recurved end pieces (the grip is measured on those), a dark wrapped grip, a thin dark string; the brass scope
    one turned skin outside the grip."""
    x, y = GRIP_X, GRIP_Y
    f = "forearm.L"
    pts = [(x, y + 0.12, 1.3), (x, y + 0.24, 1.12), (x, y + 0.1, 0.8), (x, y + 0.02, 0.4), (x, y, GRIP_Z + 0.14),
           (x, y, GRIP_Z - 0.14), (x, y + 0.02, -0.3), (x, y + 0.1, -0.7), (x, y + 0.24, -1.02), (x, y + 0.12, -1.2)]
    rad = [(0.07, 0.06), (0.1, 0.085), (0.135, 0.1), (0.15, 0.115), (0.12, 0.11),
           (0.12, 0.11), (0.15, 0.115), (0.135, 0.1), (0.1, 0.085), (0.07, 0.06)]
    S.sweep(f, BOW, [(tilt(p), *r) for p, r in zip(pts[1:-1], rad[1:-1])], side=X, sides=6)
    for a, b, ra, rb in ((pts[0], pts[1], (0.07, 0.06), (0.09, 0.08)), (pts[-2], pts[-1], (0.09, 0.08), (0.07, 0.06))):
        H.frustum(f, "bow_dk", tilt(a), tilt(b), ra, rb, sides=4)          # the original's end pieces
    S.loft(f, "bow_dk", [(tilt((x, y, GRIP_Z + 0.2)), 0.12), (tilt((x, y, GRIP_Z + 0.14)), 0.145),
                         (tilt((x, y, GRIP_Z - 0.14)), 0.145), (tilt((x, y, GRIP_Z - 0.2)), 0.12)], sides=6)   # grip
    H.frustum(f, "black", tilt((x, y + 0.26, 1.12)), tilt((x, y + 0.26, -1.02)), (0.02, 0.02), (0.02, 0.02), sides=4)
    sx, z0 = x + 0.2, GRIP_Z - 0.38
    S.lathe(f, GOLD, tilt((sx, y, z0)), tilt((sx, y, z0 + 0.88)),
            [(0.06, 0.0), (0.09, 0.04), (0.09, 0.3), (0.065, 0.36), (0.065, 0.7), (0.088, 0.76), (0.088, 1.0)], sides=8)
    S.box(f, "frame", tilt((x + 0.1, y, GRIP_Z + 0.2)), (0.2, 0.07, 0.09), bevel=0.015)                # scope mount


def back_gear():
    z = -0.34
    # quiver slanted across the back, mouth over the right shoulder, with three thick fletchings
    S.loft("spine", ("quiver_lt", "quiver", "quiver"), [((0.24, 1.3, z), 0.08, 0.07), ((0.2, 1.37, z), 0.13, 0.11),
                                                        ((-0.34, 2.32, z), 0.18, 0.14)], sides=6)
    for i, x in enumerate((-0.3, -0.41, -0.52)):
        S.loft("spine", "arrow", [((x, 2.26, z), 0.03, 0.03), ((x - 0.03, 2.38, z), 0.065, 0.07),
                                  ((x - 0.07, 2.5 + 0.03 * i, z), 0.085, 0.09)], sides=4)
    # the pale flask beside it, cork up
    a, b = (0.25, 1.6, z + 0.02), (0.25, 2.06, z + 0.02)
    S.lathe("spine", "bottle", a, b, [(0.07, 0.0), (0.125, 0.06), (0.125, 0.5), (0.055, 0.72), (0.05, 1.0)], sides=8)
    S.lathe("spine", "cork", a, b, [(0.055, 0.98), (0.065, 1.18)], sides=6)


# a flecha na mao da corda (osso proprio): pende com o antebraco direito, deita no alvo quando ele puxa a corda, sai
# no disparo (hand_unit._thrown: o jogo larga o projetil nesse quadro) e so ha outra na mao quando o braco volta a pender (H.NEXT_ARROW)
ARROW = H.arrow_bone("forearm.R", WR_R, (WR_R[0] + EL_X, WR_R[1] - EL_Y, WR_R[2]))


def make():
    H.arrow(ARROW, "frame", "gold", "arrow")
    head()
    torso()
    skirt()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
    hands()
    bow()
    back_gear()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * WR_X, WR_Y, 0) if side == "L" else WR_R)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.55))
    return out


# a haste aponta para a ponta da FRENTE (fora, frente, cima): a medida da malha pode tomar a ponta de tras
H.build("n023", "biped", PALETTE, make, joints(), extras=[ARROW], thrown="arrow", again=H.NEXT_ARROW,
        hand=f"L:0,{1.24 * math.cos(math.radians(PITCH)):.2f},{1.24 * math.sin(math.radians(PITCH)):.2f}")
