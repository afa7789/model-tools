"""Ice Troll Witch Doctor (o00A, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o00A.py OUT_ID=o00A-v2 tools/blender/hand_review.sh o00A biped

Same unit as tools/blender/units/o00A.py (arm joints, pose constants, staff line, hook and build keywords unchanged):
a lean teal ice troll, bare-headed, a cream crest swept back, big pale tusks, a wide gold winged collar with two gold
blades behind the shoulders, a wine V tabard and cape, wine bracers, charcoal trousers, slate boots; the hooked gold
staff tilted forward in the right hand, the amber orb hanging from the hook.

Upgrade of n015 (Sacerdote Troll Glacial): the same ice troll (troll_face, ear, open_hand, grip_hand, leg and
staff_between are copied from n015's script with this unit's tones), here the senior form: the hood is gone, the bone
collar became the gold winged collar, the ice crystal the amber orb on a gold crook.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones (they sit in the top slot of every mass), plus one darker step each
    "skin": 0x62B2AC, "skin_dk": 0x4C9692, "hair": 0xE6E4CE, "tusk": 0xEDE2C2, "eye": 0xFFFFFF, "gold": 0xC89E3C,
    "gold_hi": 0xF29A20, "black": 0x55283A, "pants": 0x3E3A44, "maroon": 0x703A3C, "boot": 0x2E4858,
    "orb": 0xF29A20, "sole": 0x1E2E3A, "skin_lt": 0x80CCC4,
    "skin_sh": 0x3A7C7A, "socket": 0x2A5456, "gold_dk": 0x9C7628, "hair_dk": 0xBEBCA4, "tusk_dk": 0xC6BA96,
    "black_dk": 0x3E1C2A, "maroon_dk": 0x54282C, "pants_dk": 0x2C2932, "boot_lt": 0x3E5C6E, "orb_dk": 0xC06C12,
}
SKIN = ("skin_lt", "skin", "skin_dk")
GOLD = ("gold", "gold", "gold_dk")
WINE = ("black", "black", "black_dk")
MAROON = ("maroon", "maroon", "maroon_dk")
HAIR = ("hair", "hair", "hair_dk")
TUSK = ("tusk", "tusk", "tusk_dk")
ORB = ("orb", "orb", "orb_dk")

SH_X = 0.55
# pose do papel (caster): cajado de gancho inclinado à frente na mão direita, orbe âmbar acima do ombro
# leva seq: cajado e orbe fundiam na coluna do corpo. O cajado vai mais para FORA e para a frente (o orbe fica ao lado
# e adiante da cabeca, nao sobre o ombro), com o braco direito estendido ate ele
BUTT, HEAD = (-1.15, 0.2, 0.2), (-0.95, 2.4, 1.25)
R_EL, R_WR = (-0.86, 1.5, 0.1), (-1.04, 1.42, 0.78)        # cotovelo ao lado, punho à frente e para fora, na haste
L_EL, L_WR = (0.68, 1.5, -0.06), (0.72, 1.08, 0.12)        # braço esquerdo fino, solto, levemente dobrado

LEG_X, HIP, KNEE, ANKLE = 0.28, 1.2, 0.56, 0.12            # on the family's own leg pivots
# the stooped trunk: level sections whose centres walk forward with the height (t = height)
CHEST = S.body([(1.42, 0.27, 0.24, 0.24), (1.65, 0.31, 0.27, 0.26), (1.88, 0.43, 0.33, 0.33), (2.02, 0.38, 0.29, 0.32),
                (2.14, 0.2, 0.2, 0.22)], origin=(0, 0, -0.426), along=(0, 1, 0.3))
LEVEL = {"axis": Y, "side": X, "front": Z}
FACE = Vector((0, 2.36, 0.2))


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


# the ice troll kit, as in n015 (the base of this upgrade chain), with this unit's tones as defaults
def troll_face(bone, o, skin=SKIN, dark="skin_dk", tusk="skin_dk", eye="eye", socket="socket"):
    """The ice troll's face on origin o (between the cheeks, at the back of the jaw): a long jaw pushed ahead of the
    brow, a heavy dark brow wedge with the eyes sunk under it, the long drooping nose, a tusk up from each corner of
    the jaw."""
    o = Vector(o)
    S.loft(bone, skin, [(o + Vector((0, y, z)), w, f, b) for y, z, w, f, b in (
        (-0.24, 0.1, 0.09, 0.13, 0.1), (-0.14, 0.08, 0.2, 0.22, 0.16), (-0.01, 0.04, 0.23, 0.19, 0.2),
        (0.12, 0.02, 0.215, 0.17, 0.2), (0.25, 0.0, 0.17, 0.12, 0.2))], sides=8, **LEVEL)
    S.hull(bone, dark, [o + Vector(p) for p in ((0.24, 0.2, 0.1), (-0.24, 0.2, 0.1), (0.2, 0.13, 0.25), (-0.2, 0.13, 0.25),
                                               (0, 0.24, 0.2), (0, 0.15, 0.3), (0.2, 0.27, 0.02), (-0.2, 0.27, 0.02))])    # brow
    S.loft(bone, skin, [(o + Vector((0, 0.16, 0.17)), 0.055, 0.05), (o + Vector((0, 0.07, 0.34)), 0.075, 0.075),
                        (o + Vector((0, -0.08, 0.43)), 0.06, 0.07), (o + Vector((0, -0.2, 0.39)), 0.0, 0.0)], sides=5)      # nose
    for s in (-1, 1):
        S.box(bone, socket, o + Vector((s * 0.125, 0.09, 0.15)), (0.17, 0.11, 0.06), bevel=0.012)
        S.box(bone, eye, o + Vector((s * 0.13, 0.085, 0.17)), (0.12, 0.06, 0.05), bevel=0.012, axes=(X + Y * (0.3 * s), Y, Z))
        S.loft(bone, tusk, [(o + Vector((s * 0.15, -0.14, 0.2)), 0.06, 0.06), (o + Vector((s * 0.2, 0.0, 0.3)), 0.05, 0.05),
                            (o + Vector((s * 0.21, 0.14, 0.31)), 0.0, 0.0)], sides=4)


def ear(bone, root, tip, skin=SKIN, tall=0.17, deep=0.11):
    """A huge troll ear: one blade from its root (inside the skull or hood) to the tip, tall and ridged, sagging a
    little in the middle."""
    root, tip = Vector(root), Vector(tip)
    mid = root.lerp(tip, 0.45) + Vector((0, -0.05, -0.03))
    S.loft(bone, skin, [(root, deep, tall * 0.8), (mid, deep * 0.9, tall), (tip, 0.0, 0.0)], sides=4, shape="point", side=Z, front=Y)


def open_hand(bone, tone, wrist, down, palm, across, size=1.0, dark=None):
    """A hanging three-fingered troll hand: a palm that widens to the knuckles, three thick fingers curling toward
    `palm`, a thumb standing off on the `across` side."""
    w, d, n, a = Vector(wrist), Vector(down).normalized(), Vector(palm).normalized(), Vector(across).normalized()
    k = size
    pts = [w + a * (i * 0.075 * k) + n * (j * 0.055 * k) for i in (-1, 1) for j in (-1, 1)]
    pts += [w + d * (0.17 * k) + a * (i * 0.125 * k) + n * (j * 0.05 * k) for i in (-1, 1) for j in (-1, 1)]
    pts += [w + d * (0.08 * k) - n * (0.075 * k)]                                                          # back of the hand
    S.hull(bone, tone, pts)
    for off, reach in ((-0.085, 0.17), (0.0, 0.2), (0.085, 0.16)):
        p = w + d * (0.16 * k) + a * (off * k)
        S.loft(bone, dark or tone, [(p, 0.042 * k, 0.045 * k), (p + d * (reach * 0.6 * k) + n * (0.015 * k), 0.038 * k, 0.04 * k),
                                    (p + d * (reach * k) + n * (0.08 * k), 0.02 * k, 0.022 * k)], sides=5, side=a, front=n)
    p = w + d * (0.06 * k) + a * (0.1 * k)
    S.loft(bone, dark or tone, [(p, 0.045 * k, 0.045 * k), (p + (d + a * 0.9 + n * 0.5).normalized() * (0.15 * k), 0.022 * k, 0.022 * k)],
           sides=5, side=d, front=n)


def grip_hand(bone, tone, at, axis, knuckles, r=0.11, dark=None):
    """A hand closed on a shaft at `at`: the back of the hand as one mass, three fingers stacked along the shaft on
    the `knuckles` side, the thumb crossing over them."""
    c, d = Vector(at), Vector(axis).normalized()
    k = Vector(knuckles)
    k = (k - d * k.dot(d)).normalized()
    t = d.cross(k)
    S.hull(bone, tone, S.ball(c - k * (r * 0.25), (r * 1.2, r * 1.25, r * 1.1), n=12, axis=d))
    for i in (-1, 0, 1):
        S.box(bone, dark or tone, c + d * (i * r * 0.72) + k * (r * 0.72), (r * 2.2, r * 0.62, r * 1.0), bevel=r * 0.18, axes=(t, d, k))
    S.loft(bone, dark or tone, [(c - d * (r * 0.9) + t * (r * 0.9), r * 0.4), (c + d * (r * 0.3) + k * (r * 1.25) + t * (r * 0.4), r * 0.36),
                                (c + d * (r * 0.9) + k * (r * 1.2) - t * (r * 0.3), r * 0.2)], sides=5)


def leg(s, side, hip, knee, ankle, cloth="pants", boot=("boot_lt", "boot", "boot"), cuff="boot_lt", sole="sole"):
    """A lanky troll leg in a slouched boot: thigh, a knee ball, the shin into a boot shaft with a wide turned cuff, a
    long foot on its own bone with an ankle joint and a sole. Every height is measured from the ankle."""
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)

    def at(dx, dy, dz):
        return ankle + Vector((dx, dy, dz))

    S.limb(f"thigh.{side}", cloth, hip, knee, (0.13, 0.16), (0.13, 0.14), sides=7)
    S.joint(f"shin.{side}", cloth, knee, 0.14, 0.14, grow=1.12, n=10)
    S.limb(f"shin.{side}", cloth, knee, at(0, 0.24, 0), (0.14, 0.15), (0.11, 0.12), swell=1.15, sides=7)
    S.loft(f"shin.{side}", cuff, [(at(0, 0.39, -0.01), 0.16), (at(0, 0.35, -0.01), 0.22, 0.215), (at(0, 0.25, 0), 0.15)], sides=8, axis=-Y)
    S.loft(f"shin.{side}", boot, [(at(0, 0.28, 0), 0.145), (at(0, 0.13, 0), 0.12), (at(0, 0.0, 0), 0.15, 0.19, 0.16)], sides=8, axis=-Y)
    S.joint(f"foot.{side}", boot[1], ankle, 0.16, 0.16, grow=1.08, n=10)
    foot = []
    for o in (-1, 1):
        foot += [at(o * 0.15, -0.07, -0.2), at(o * 0.11, 0.12, -0.14), at(o * 0.2, -0.07, 0.22), at(o * 0.13, 0.11, 0.12),
                 at(o * 0.14, -0.07, 0.47), at(o * 0.08, 0.02, 0.49), at(o * 0.17, 0.02, 0.26)]
    S.hull(f"foot.{side}", boot, foot)
    S.loft(f"foot.{side}", sole, [(at(0, -0.09, z), w, 0.03) for z, w in ((-0.22, 0.14), (-0.17, 0.18), (0.26, 0.21), (0.49, 0.14))],
           shape="rect", side=X, front=Y, axis=Z)


def staff_between(bone, butt, head, shaft, tip, design, wood=("gold", "gold", "gold_dk"), ferrule="gold_dk"):
    """The staff with the original's two end pieces kept (the grip is measured on their far vertices): an H.frustum
    ferrule on the butt ring `shaft` = (radius, share of butt -> head where the shaft ends), an H.frustum point
    `tip` = (tone, share where it starts, radii there, share of its end, radii there). `design(at)` builds what stands
    between them; at(t) is the point at share t."""
    def at(t):
        return lerp(butt, head, t)

    r, top = shaft
    H.frustum(bone, ferrule, butt, tuple(at(0.05)), (r, r), (r, r), sides=6)
    S.lathe(bone, wood, at(0.04), at(top), [(r * 0.85, 0.0), (r, 0.3), (r * 0.82, 0.62), (r * 1.05, 1.0)], sides=6)
    tone, t0, r0, t1, r1 = tip
    H.frustum(bone, tone, tuple(at(t0)), tuple(at(t1)), r0, r1, sides=6)
    design(at)


def head():
    def h(x, y, z):          # the head hangs forward of the shoulders and a little low: the stoop
        return Vector((x, y - 0.1, z + 0.18))

    S.limb("spine", SKIN, (0, 2.0, 0.16), h(0, 2.34, 0.14), 0.18, 0.15, sides=7)                        # neck
    skull = S.ball(h(0, 2.5, 0.06), (0.25, 0.19, 0.27), n=16)
    S.hull("head", SKIN, [*skull, h(0, 2.38, -0.24), h(0.2, 2.28, 0.04), h(-0.2, 2.28, 0.04)])
    troll_face("head", h(*FACE), skin=SKIN, dark="skin_dk", tusk="skin_dk", eye="eye", socket="socket")
    # the crest: ONE cream blade of hair from the brow, swept up and back
    S.sweep("head", HAIR, [(h(0, 2.58, 0.27), 0.1, 0.06), (h(0, 2.78, 0.1), 0.2, 0.13), (h(0, 2.86, -0.18), 0.2, 0.15),
                           (h(0, 2.8, -0.46), 0.14, 0.11), (h(0, 2.66, -0.7), 0.0, 0.0)], sides=6)
    for s in (-1, 1):
        ear("head", h(s * 0.2, 2.46, 0.0), h(s * 0.66, 2.56, -0.42), skin=SKIN, tall=0.14, deep=0.1)      # laid back
        # the big tusk: out of the corner of the jaw, down and forward, then curling up ahead of the nose
        S.sweep("head", TUSK, [(h(s * 0.15, 2.24, 0.36), 0.1), (h(s * 0.3, 2.1, 0.56), 0.115), (h(s * 0.4, 2.16, 0.78), 0.09),
                               (h(s * 0.42, 2.42, 0.92), 0.0)], sides=5)


def pennant(bone, rows, face):
    """A cloth that hangs to a point: one skin with a crease down its middle. rows = (height, half width, z)."""
    S.loft(bone, WINE, [((0, y, z), [(-w, -0.04 * face), (w, -0.04 * face), (w, 0.02 * face), (0, 0.065 * face), (-w, 0.02 * face)])
                        for y, w, z in rows], axis=-Y, side=X, front=Z)


def collar():
    """The winged collar: one gold slab round the neck, its wings out over both shoulder pivots, tips turned up."""
    for s in (-1, 1):
        S.mass("spine", GOLD, [(s * 0.12, 2.15, -0.26), (s * 0.3, 2.15, 0.02), (s * 0.3, 2.14, 0.2), (s * 0.97, 2.13, -0.02),
                               (s * 0.82, 2.03, 0.22), (s * 0.82, 2.03, -0.32), (s * 0.46, 2.0, 0.35), (s * 0.2, 1.9, 0.34),
                               (s * 0.3, 2.0, -0.48), (s * 0.1, 1.99, -0.5), (s * 0.74, 1.92, 0.0), (s * 0.42, 1.86, 0.26),
                               (s * 0.4, 1.86, -0.36), (s * 0.12, 1.84, -0.38), (s * 0.22, 1.9, 0.1)])
    S.mass("spine", GOLD, [(0.2, 2.16, -0.2), (-0.2, 2.16, -0.2), (0.3, 2.0, -0.49), (-0.3, 2.0, -0.49), (0, 1.98, -0.54),
                           (0.3, 1.86, -0.36), (-0.3, 1.86, -0.36), (0, 1.83, -0.4), (0, 2.1, -0.1)])                 # yoke
    S.box("spine", "gold_hi", (0, 1.87, 0.5), (0.26, 0.24, 0.12), bevel=0.035, taper=0.6)                  # brooch
    for s in (-1, 1):   # gold blades behind the shoulders
        root, tip = Vector((s * 0.4, 2.0, -0.28)), Vector((s * 0.62, 2.2, -0.8))        # laid back, clear of the head
        S.loft("spine", GOLD, [(root, 0.17, 0.07), (root.lerp(tip, 0.45) + Vector((s * 0.05, 0, 0)), 0.19, 0.08), (tip, 0.0, 0.0)],
               sides=4, shape="point", side=X, front=Y)


def body():
    S.loft("spine", SKIN, [CHEST(y) for y in (1.42, 1.65, 1.88, 2.02, 2.14)], sides=12, **LEVEL)
    collar()
    pennant("spine", ((1.99, 0.38, 0.43), (1.72, 0.34, 0.47), (1.45, 0.3, 0.33)), 1)                 # tabard, from the collar
    pennant("spine", ((2.0, 0.46, -0.3), (1.7, 0.44, -0.31), (1.45, 0.41, -0.32)), -1)              # cape
    pennant("pelvis", ((1.5, 0.3, 0.3), (1.1, 0.27, 0.34), (0.6, 0.15, 0.37), (0.2, 0.012, 0.37)), 1)
    pennant("pelvis", ((1.5, 0.4, -0.3), (1.0, 0.37, -0.42), (0.55, 0.21, -0.49), (0.25, 0.012, -0.5)), -1)
    S.loft("pelvis", ("pants", "pants", "pants_dk"), [((0, 0.9, 0), 0.17, 0.14), ((0, 1.04, 0), 0.31, 0.22), ((0, 1.22, 0), 0.345, 0.26), ((0, 1.4, 0), 0.3, 0.25)],
           sides=10, **LEVEL)
    S.loft("pelvis", MAROON, [((0, 1.33, 0), 0.3, 0.25), ((0, 1.37, 0), 0.335, 0.285), ((0, 1.48, 0), 0.32, 0.28),
                              ((0, 1.52, 0), 0.28, 0.25)], sides=12, **LEVEL)                                        # sash
    S.box("pelvis", "pants_dk", (0.38, 1.2, 0.08), (0.3, 0.32, 0.18), bevel=0.05, axes=(Z, Y, X), taper=0.75)                                   # pouch
    S.box("pelvis", "gold", (0.4, 1.29, 0.08), (0.3, 0.16, 0.2), bevel=0.05, axes=(Z, Y, X), taper=0.8)


def arm(s, side, el, wr):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh = Vector((s * SH_X, 2.0, 0))
    S.joint(up, "skin_lt", sh, 0.14, 0.14, grow=1.0)
    S.limb(up, SKIN, sh, el, (0.14, 0.15), (0.105, 0.11), swell=1.12, sides=7)
    S.joint(fore, "skin_dk", el, 0.11, 0.11, grow=1.12)
    S.limb(fore, SKIN, el, lerp(el, wr, 0.5), 0.105, 0.1, sides=7)
    S.loft(fore, MAROON, [(lerp(el, wr, 0.36), 0.11), (lerp(el, wr, 0.46), 0.175), (lerp(el, wr, 0.84), 0.14),
                          (lerp(el, wr, 0.9), 0.16), (lerp(el, wr, 0.96), 0.1)], sides=7)                           # bracer
    S.limb(fore, "skin", lerp(el, wr, 0.85), lerp(el, wr, 1.0), 0.09, 0.085, sides=6)


def staff_head(at):
    """Between the kept ends: the original's crook (the grip's tip is measured on it) and the orb hanging under it."""
    f = "forearm.R"
    x, y, z = HEAD
    for part in H.chain(f, "gold", [HEAD, (x, y + 0.14, z + 0.22), (x, y + 0.02, z + 0.42)], [(0.13, 0.13), (0.13, 0.13), (0.1, 0.1)], sides=6):
        S.tritone(part, GOLD)
    S.lathe(f, GOLD, at(0.84), at(0.93), [(0.13, 0.0), (0.2, 0.35), (0.2, 0.65), (0.13, 1.0)], sides=6)              # knop under the crook
    S.lathe(f, ORB, (x, y - 0.44, z + 0.42), (x, y - 0.02, z + 0.42), [(0.0, 0.0), (0.22, 0.2), (0.35, 0.52), (0.27, 0.8), (0.12, 1.0)], sides=6)
    S.lathe(f, "gold_dk", (x, y - 0.1, z + 0.42), (x, y + 0.03, z + 0.42), [(0.17, 0.0), (0.14, 0.5), (0.09, 1.0)], sides=6)   # cap


def make():
    head()
    body()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side, (s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0), cloth="pants",
              boot=("boot_lt", "boot", "boot"), cuff="boot_lt", sole="sole")
        S.hull(f"shin.{side}", "maroon", S.ball((s * LEG_X, KNEE + 0.01, 0.1), (0.14, 0.15, 0.09), n=10))            # joelheira
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    axis = Vector(HEAD) - Vector(BUTT)
    grip_hand("forearm.R", "skin_lt", lerp(BUTT, HEAD, 0.555), axis, (-1, 0, 0), r=0.105, dark="skin")
    open_hand("forearm.L", "skin_lt", Vector(L_WR) + Vector((0, -0.02, 0.005)), (0, -0.3, 0.07), (-1, 0, 0.1), (0, 0.2, 1), dark="skin")
    staff_between("forearm.R", BUTT, HEAD, (0.13, 0.9), ("gold", 0.9, (0.13, 0.13), 1.0, (0.13, 0.13)), staff_head,
                    wood=("gold", "gold", "gold_dk"), ferrule="gold_dk")


def joints():
    return {"arm.L": ((SH_X, 2.0, 0), L_EL), "forearm.L": (L_EL, L_WR),
            "arm.R": ((-SH_X, 2.0, 0), R_EL), "forearm.R": (R_EL, R_WR)}


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("o00A", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
