"""Ice Troll Shadow Priest (n015, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n015.py OUT_ID=n015-v2 tools/blender/hand_review.sh n015 biped

Same troll as tools/blender/units/n015.py (skeleton, pose constants, staff line and build keywords unchanged): a
stooped ice troll in an indigo-shadow coat, a lighter peaked hood with the huge turquoise ears standing out of it, a
bone collar, dark satchels on the hips, teal boots; the staff tilted forward in the right hand, a bone cup and one
cyan ice crystal on its top. What changed is the construction: one skin per mass, a joint on every pivot, a sculpted
head (jaw ahead of the brow, long drooping nose, tusks up from the jaw, eyes sunk under the brow) standing out of an
open hood, a pleated coat skirt, shaped hands.

Base of the chain n015 -> o00A (Feiticeiro Troll Glacial). The ice troll language the upgrade takes from here is in
the functions that take their anchor points and tones as arguments (the defaults are this unit's): troll_face, ear, open_hand, grip_hand, leg and staff_between (the kept end pieces
of the staff with a head designed between them). o00A is the same lean teal troll bare-headed: same face, ears,
hands and legs, its own gold collar and orb where this one has the hood, the bone collar and the crystal.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # câmera de partida: manto índigo-sombra (o matiz dele; a irmã o00A é pele turquesa com gola dourada), capuz pontudo
    # um tom acima, orelhas turquesa-claras saindo do capuz, cristal de gelo ciano no topo do cajado
    "robe": 0x42306E, "robe_dk": 0x2E2450, "hood": 0x604A9E, "green": 0x4EB8A4, "green_dk": 0x2D6A62, "cream": 0xE8DCB8,
    "pouch": 0x4A2E3A, "leg": 0x2E2A44, "ice": 0x22C8E0, "ice_lt": 0xA0F0F8, "wood": 0x8A6A44, "eye": 0xBFE0F5,
    "hood_lt": 0x7A64B8, "sole": 0x1E4A46, "robe_lt": 0x54408A,
    # v2: a light and a dark step of the masses
    "green_lt": 0x74D2BE, "green_md": 0x3E9486, "cream_dk": 0xBCAE88, "ice_dk": 0x1A9EBC, "wood_dk": 0x66492E,
    "pouch_lt": 0x5E3C4A, "socket": 0x1F4A48,
}
ROBE = ("robe_lt", "robe", "robe_dk")
HOOD = ("hood_lt", "hood", "robe_lt")
MANTLE = ("hood", "robe_lt", "robe")
SKIN = ("green_lt", "green", "green_md")
BONE = ("cream", "cream", "cream_dk")
ICE = ("ice_lt", "ice", "ice_dk")

HIP, KNEE, ANKLE = 1.15, 0.62, 0.12
HIP_X, KNEE_X, ANK_X = 0.26, 0.36, 0.4
HZ = -0.08           # a pelve fica um pouco atras: conjurador quase ereto (p3b: menos curvado)
SH = (0.5, 1.85, 0.04)
R_EL, R_WR = (-0.68, 1.5, -0.04), (-0.6, 1.5, 0.52)      # cotovelo atrás, punho à frente, na haste
L_EL, L_WR = (0.64, 1.42, 0.0), (0.68, 1.04, 0.16)
HD = -0.1            # a cabeça recua: menos corcunda
# pose do papel (caster): cajado inclinado à frente na mão direita, cristal de gelo no topo, acima do ombro
BUTT, HEAD = (-0.8, 0.25, -0.1), (-0.42, 2.28, 1.08)

# the stooped trunk: level sections whose centres walk forward with the height (t = height)
CHEST = S.body([(1.4, 0.29, 0.25, 0.25), (1.6, 0.33, 0.27, 0.28), (1.85, 0.47, 0.32, 0.37), (2.0, 0.44, 0.3, 0.4),
                (2.12, 0.27, 0.24, 0.3)], origin=(0, 0, -0.515), along=(0, 1, 0.3))
LEVEL = {"axis": Y, "side": X, "front": Z}
FACE = Vector((0, 2.05, 0.43 + HD))                 # the face's own origin: between the cheeks, at the back of the jaw
OPENING, OPEN_N = Vector((0, 2.2, 0.56 + HD)), Vector((0, 0.35, 1)).normalized()
SKIRT_MID = 1.0
SKIRT_TONES = (None, None, None, "robe_dk")
#        height, half width, front, back, pleat depth, hem zigzag
SKIRT = ((1.44, 0.31, 0.28, 0.28, 0.0, 0.0), (1.27, 0.41, 0.33, 0.34, 0.03, 0.0), (1.0, 0.43, 0.37, 0.38, 0.06, 0.0), (0.62, 0.55, 0.47, 0.5, 0.1, 0.0),
         (0.47, 0.58, 0.5, 0.53, 0.12, 0.035))


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    t = min(1.0, (1.0 - p[1]) / 0.5) * 0.5
    return {"pelvis": 1 - t, "thigh.L" if p[0] > 0 else "thigh.R": t}


# ---------------------------------------------------------------------------------------------------------------------
# the ice troll kit (anchors and tones are arguments: o00A builds on these)
# ---------------------------------------------------------------------------------------------------------------------
def troll_face(bone, o, skin=SKIN, dark="green_dk", tusk="cream", eye="eye", socket="socket"):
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


def leg(s, side, hip, knee, ankle, cloth="leg", boot=("green_md", "green_dk", "green_dk"), cuff="green", sole="sole"):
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


def staff_between(bone, butt, head, shaft, tip, design, wood=("wood", "wood", "wood_dk"), ferrule="wood_dk"):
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


# ---------------------------------------------------------------------------------------------------------------------
# the shadow priest
# ---------------------------------------------------------------------------------------------------------------------
def head():
    # the hood: a deep dome hanging to the nape, sliced open at the front, a dark lining in the opening
    dome = S.ball((0, 2.22, 0.3 + HD), (0.39, 0.3, 0.36), n=18)
    S.mass("head", HOOD, [*dome, (0, 2.56, 0.16 + HD), (0, 1.98, -0.1 + HD), (0.26, 1.97, 0.04 + HD), (-0.26, 1.97, 0.04 + HD),
                          (0.31, 2.47, 0.52 + HD), (-0.31, 2.47, 0.52 + HD), (0, 2.57, 0.5 + HD), (0.35, 2.02, 0.6 + HD),
                          (-0.35, 2.02, 0.6 + HD), (0.24, 1.9, 0.56 + HD), (-0.24, 1.9, 0.56 + HD)], cuts=[(OPENING, OPEN_N)])
    up = Vector((0, 1, -0.35)).normalized()
    lining = []
    for i in range(8):
        a = i * math.pi / 4
        p = OPENING + X * (0.27 * math.cos(a)) + up * (0.02 + 0.25 * math.sin(a))
        lining += [p + OPEN_N * 0.012, p - OPEN_N * 0.1]
    S.hull("head", "robe_dk", lining)
    # the limp peak falling back
    S.loft("head", ("hood_lt", "hood_lt", "hood"), [((0, 2.42, 0.24 + HD), 0.25, 0.23), ((0, 2.6, 0.1 + HD), 0.16, 0.15),
                                                    ((0, 2.68, -0.1 + HD), 0.08, 0.08), ((0, 2.6, -0.3 + HD), 0.0, 0.0)], sides=6)
    troll_face("head", FACE)
    for s in (-1, 1):
        ear("head", (s * 0.28, 2.24, 0.32 + HD), (s * 0.95, 2.6, 0.1 + HD))


def satchel(bone, c, out):
    """A satchel in a wedge (wider below) lying on the coat, its pale flap over the top half."""
    c, n = Vector(c), Vector(out).normalized()
    a = Y.cross(n)

    def ring(y, w, d0, d1):
        return [c + Y * y + a * (i * w) + n * d for i in (-1, 1) for d in (d0, d1)]

    S.hull(bone, ("pouch_lt", "pouch", "pouch"), ring(-0.2, 0.2, -0.12, 0.15) + ring(-0.12, 0.21, -0.12, 0.18) + ring(0.18, 0.16, -0.12, 0.11))
    S.hull(bone, "cream_dk", ring(0.08, 0.19, 0.0, 0.185) + ring(0.21, 0.175, -0.1, 0.135))


def body():
    S.loft("spine", ROBE, [CHEST(y) for y in (1.4, 1.6, 1.85, 2.0, 2.12)], sides=12, **LEVEL)
    # the mantle of the hood: one mass over both shoulder pivots and the hump, a bib in front, a point between the blades
    cape = S.ball((0, 1.9, -0.02), (0.66, 0.15, 0.42), n=20)
    S.mass("spine", MANTLE, [*cape, (0, 1.56, -0.42), (0.34, 1.74, -0.42), (-0.34, 1.74, -0.42), (0.28, 1.8, 0.4), (-0.28, 1.8, 0.4),
                             (0, 1.64, 0.38), (0.2, 2.02, 0.26), (-0.2, 2.02, 0.26), (0.2, 2.02, -0.3), (-0.2, 2.02, -0.3)])
    S.ring("spine", ("cream", "cream_dk", "cream_dk"), (0, 2.02, 0.05), (0, 1, 0.08), 0.39, 0.09, segments=10, sides=5, phase=0.5)     # bone collar
    S.lathe("pelvis", "pouch", (0, 1.36, HZ), (0, 1.52, HZ), [(0.3, 0.0), (0.345, 0.2), (0.345, 0.8), (0.3, 1.0)], sides=12)   # belt
    for s in (-1, 1):
        satchel("pelvis", (s * 0.34, 1.17, HZ - 0.27), (s * 0.75, 0.12, -0.65))
    # the coat below the belt: one pleated bell, its hem on the thighs, the dark lining closing it underneath
    rings = [[(u, y + (zig if i % 2 else -zig), v + HZ) for i, (u, v) in enumerate(S.pleated(w, f, b, folds=7, deep=deep))]
             for y, w, f, b, deep, zig in SKIRT]
    for part in S.skin("pelvis", ROBE, rings, paint=lambda k, i: SKIRT_TONES[k]):
        H.soft(part, hem)


def sleeve(s, side, el, wr):
    """Upper arm from under the mantle, an elbow on the pivot, a bell sleeve that opens over the thin wrist."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh = Vector((s * SH[0], SH[1] + 0.03, SH[2]))
    S.joint(up, "robe_lt", sh, 0.17, 0.17, grow=1.05)
    S.limb(up, ROBE, sh, el, (0.16, 0.17), (0.125, 0.13), swell=1.06, sides=7)
    S.joint(fore, "robe", el, 0.13, 0.13, grow=1.12)
    S.loft(fore, ROBE, [(lerp(el, wr, 0.0), 0.125), (lerp(el, wr, 0.4), 0.145), (lerp(el, wr, 0.78), 0.2), (lerp(el, wr, 0.84), 0.12)], sides=7)
    S.limb(fore, "green_md", lerp(el, wr, 0.7), lerp(el, wr, 1.0), 0.085, 0.08, sides=6)


def crystal(at):
    """Staff top: a bone cup and ONE ice crystal standing in it (its point is staff_between's kept tip)."""
    S.lathe("forearm.R", BONE, at(0.71), at(0.83), [(0.11, 0.0), (0.25, 0.3), (0.28, 0.72), (0.2, 1.0)], sides=6)
    parts = H.chain("forearm.R", "ice", [tuple(at(0.8)), tuple(at(0.9)), tuple(at(0.97))], [(0.13, 0.13), (0.3, 0.27), (0.21, 0.19)], sides=6)
    for part in parts:
        S.tritone(part, ICE)


def make():
    head()
    body()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side, (s * HIP_X, HIP + 0.05, HZ), (s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0))
    sleeve(1, "L", L_EL, L_WR)
    sleeve(-1, "R", R_EL, R_WR)
    axis = Vector(HEAD) - Vector(BUTT)
    grip_hand("forearm.R", "green", lerp(BUTT, HEAD, 0.616), axis, (-0.6, 0, 0.8), r=0.105, dark="green_md")
    open_hand("forearm.L", "green", Vector(L_WR) + Vector((0, -0.02, 0.005)), (0, -0.26, 0.06), (-1, 0, 0.1), (0, 0.2, 1),
              dark="green_md")
    staff_between("forearm.R", BUTT, HEAD, (0.1, 0.78), ("ice_lt", 0.97, (0.21, 0.19), 1.1, (0.04, 0.04)), crystal)


def joints():
    out = {"pelvis": ((0, HIP, HZ), (0, 1.5, HZ)), "spine": ((0, 1.5, HZ), (0, 2.0, 0.1)),
           "head": ((0, 2.0, 0.3 + HD), (0, 2.62, 0.4 + HD)),
           "arm.L": (SH, L_EL), "forearm.L": (L_EL, L_WR),
           "arm.R": ((-SH[0], SH[1], SH[2]), R_EL), "forearm.R": (R_EL, R_WR)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, HZ), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.45))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("n015", "biped", PALETTE, make, joints(), dropped=DROPPED, flat=True)
