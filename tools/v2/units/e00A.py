"""Entidade da Aflição / Avatar of Vengeance (e00A), v3: the ghost of a night-elf assassin.

    UNIT_SCRIPT=tools/v2/units/e00A.py OUT_ID=e00A-v3 tools/blender/hand_review.sh e00A biped

User redesign (the crystal-winged v2 was rejected): the faction's assassin (n01Z / n020: slim elf, deep pointed hood
with the long ears through it, glowing eyes in its shadow, long cloak) as a spirit: a long torn cloak as the main mass,
a hair lock out of the hood, a few large smoke wisps and a low smoke skirt. Senior form of the Espírito Vingador
(e00B): smoke-violet and slate, lime eyes and brow gem, gold lozenge belt, silver trim, one-spike pauldrons.
The game draws it at about 60% opacity: mid values, a lighter hood and cowl, open shells.
Cloth (castle_fight tools/cloth_table.py): the cloak is ONE piece of tone "cloak" on spine / pelvis / thighs, its hem
tongues "cloak_md" touch it, the front tail is "loin"; no other tone carries a cloth word.
Skeleton, joints, pose constants, the claw hand and the ring's four long tooth tips are the installed model's
(tools/blender/units/e00A.py), unchanged: the grip is measured from them.
Posture (user 2026-12-11, "levemente curvado"): every clip is played slightly stooped, a wraith that stalks instead of
standing to attention: spine and head bent forward, knees a little flexed. It is an overlay laid over the family's
keys (hunch), not the rest pose: the game sizes the unit from the rest box, the grip is measured on it, and the
strikes keep their arcs and contact frames.
"""
import math
import pathlib
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # mid values: at 60% opacity over grass a dark tone is lost
    "cloak": 0x8474C8, "cloak_md": 0x9C8EDA, "cloak_lt": 0xA8A6B2, "loin": 0x5E5294,
    "hood": 0xB8ACEC, "hood_md": 0x9486D4, "hood_dk": 0x6E60AC, "face": 0x3C3560,
    "leather": 0x66729A, "leather_lt": 0x8490B8, "leather_dk": 0x4E5878,
    "skin": 0x8E78C6, "trim": 0xC0C4D2, "trim_dk": 0x8C90A8, "gold": 0xE8AC38, "eye": 0x8CFF2A,
    "hair": 0x2F7A5C, "hair_dk": 0x256048,
    "smoke": 0x9C9AA6, "smoke_lt": 0xBAB8C4, "smoke_dk": 0x7E7C8A,
    "blade": 0xE4E8F6, "blade_dk": 0x66709A, "claw": 0xD0C0F8, "sole": 0x3E3A5C,
}
HOOD = ("hood", "hood_md", "hood_dk")
HIDE = ("leather_lt", "leather", "leather_dk")
STEEL = ("trim", "trim", "trim_dk")
BLADE = ("blade", "blade", "blade_dk")
SMOKE = ("smoke_lt", "smoke", "smoke_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.22, 0.7, 0.18, 0.2, 0.32       # pernas abertas
WAIST, NECK, TOP = 1.5, 1.98, 2.42
SH = {"L": (0.34, 1.86, 0.0), "R": (-0.34, 1.86, 0.0)}
EL = {"L": (0.5, 1.42, -0.06), "R": (-0.5, 1.46, -0.04)}
WR = {"L": (0.56, 1.04, 0.2), "R": (-0.5, 1.4, 0.3)}
RING_C, RING_R = (-0.5, 1.4, 0.86), 0.54

# the trunk: (height, half width, half depth front, half depth back)
CHEST = S.body([(1.42, 0.2, 0.16, 0.15), (1.58, 0.16, 0.14, 0.13), (1.78, 0.27, 0.2, 0.17), (1.92, 0.25, 0.17, 0.16)])
HIPS = S.body([(1.02, 0.18, 0.14, 0.15), (1.12, 0.27, 0.19, 0.2), (1.3, 0.28, 0.19, 0.19), (1.48, 0.21, 0.16, 0.16)])


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


# ---------------------------------------------------------------- the ring blade (points of the installed model)
def ring_at(t, r, dy=0.0):
    """A point of the glaive ring's plane: turn t (0 at the hand, behind), radius r; the ring droops ahead."""
    cx, cy, cz = RING_C
    return Vector((cx + r * math.sin(t), cy + 0.04 - 0.1 * (1 - math.cos(t)) + dy, cz - r * math.cos(t)))


def glaive_ring(bone, tones, n=14):
    """The bladed hoop: a flat diamond section (thick inner rim, sharp outer edge) swept round the ring."""
    section = ((-0.17, 0.0), (-0.07, 0.085), (0.055, 0.0), (-0.07, -0.085))    # no wider outside: the grip's far end is a tooth tip
    bm = bmesh.new()
    rings = [[bm.verts.new(S.K(ring_at(2 * math.pi * i / n, RING_R + dr, dy))) for dr, dy in section] for i in range(n)]
    for i in range(n):
        a, b = rings[i], rings[(i + 1) % n]
        for j in range(4):
            bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]))
    return S._done(bm, bone, tones)


SLIM = ((-0.08, -0.05, 0.15, 0.075), (0.17, 0.17, 0.065, 0.05))       # the installed model's tooth
FAT = ((-0.1, -0.06, 0.24, 0.085), (0.12, 0.14, 0.17, 0.065))
SHORT = ((-0.08, -0.05, 0.16, 0.075), (0.12, 0.08, 0.1, 0.05))


def tooth(i, reach, shape, tone):
    """One hooked tooth sweeping round the hoop: shape = (turn, radius, half width, half thickness) of its base and
    its belly; reach 0.3 ends on the installed model's tip point."""
    t = 2 * math.pi * (i + 0.5) / 12
    tangent = Vector((math.cos(t), 0, math.sin(t)))
    level = ring_at(t, 0).y - ring_at(t + 0.25, 0).y
    S.loft("forearm.R", tone, [(ring_at(t + dt, RING_R + dr), w, d) for dt, dr, w, d in shape]
           + [(ring_at(t + 0.25, RING_R + reach, level), 0.0, 0.0)], sides=4, shape="point", side=tangent, front=Y)


def ring():
    """Toothed ring blade in the right hand: a dark steel hoop, three long fat pale hooked teeth ahead and shorter
    ones between them, so the saw reads at match size. The grip is measured between the far tooth's tip (i = 6) and
    the vertex farthest from it, the tip of tooth 2: that tooth keeps the installed model's slim shape, and nothing
    else may stand further from tooth 6 than it does."""
    glaive_ring("forearm.R", "blade_dk")
    tooth(2, 0.3, SLIM, BLADE)
    for i in (4, 6, 8):
        tooth(i, 0.3, FAT, BLADE)
    for i in (3, 5, 7):
        tooth(i, 0.17, SHORT, BLADE)
    grip = ring_at(0.0, RING_R)
    S.lathe("forearm.R", "leather_dk", grip - X * 0.2, grip + X * 0.2, [(0.05, 0.0), (0.085, 0.15), (0.085, 0.85), (0.05, 1.0)], sides=6)
    S.hull("forearm.R", "skin", S.ball(grip + Vector((0, 0.01, -0.02)), (0.13, 0.115, 0.13), n=12))      # the fist round the grip


def claw_hand():
    """The long left hand of the installed model: a broad palm, three thick claws and the thumb."""
    wx, wy, wz = WR["L"]
    S.hull("forearm.L", "skin", [*S.ball((wx, wy - 0.02, wz + 0.01), 0.085, n=8), (wx - 0.1, wy - 0.17, wz + 0.06), (wx + 0.13, wy - 0.17, wz + 0.06),
                                 (wx - 0.09, wy - 0.16, wz + 0.13), (wx + 0.12, wy - 0.16, wz + 0.13)])
    for dx, dz in ((-0.09, 0.0), (0.0, 0.03), (0.09, 0.0)):
        base = (wx + 0.02 + dx, wy - 0.13, wz + 0.09)
        knee = (wx + 0.03 + dx * 1.5, wy - 0.34, wz + 0.21 + dz)
        S.loft("forearm.L", "claw", [(base, 0.05, 0.045), (knee, 0.042, 0.04), ((wx + 0.03 + dx * 1.7, wy - 0.56, wz + 0.16), 0.0, 0.0)],
               sides=4, shape="point", side=X, front=Z)
    S.loft("forearm.L", "claw", [((wx - 0.08, wy - 0.05, wz + 0.06), 0.045, 0.04), ((wx - 0.19, wy - 0.2, wz + 0.16), 0.036, 0.034),
                                 ((wx - 0.16, wy - 0.36, wz + 0.18), 0.0, 0.0)], sides=4, shape="point", side=X, front=Z)


# ---------------------------------------------------------------- body
def leg(s, side):
    thigh, shin, foot = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    x = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.04, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.limb(thigh, HIDE, hip, knee, (0.15, 0.17, 0.16), (0.105, 0.115), bend=(s * 0.02, 0, 0.03), swell=1.06)
    S.hull(shin, "trim", [*S.ball((x, KNEE, 0.04), (0.125, 0.12, 0.135), n=10), Vector((x, KNEE + 0.22, 0.09))])   # knee cap, drawn up
    S.limb(shin, HIDE, (x, KNEE - 0.03, 0.0), ankle, (0.115, 0.13), (0.085, 0.095), swell=1.15)
    S.loft(foot, ("leather", "leather_dk", "sole"),
           [((x, 0.12, -0.14), 0.085, 0.1), ((x, 0.14, 0.0), 0.12, 0.14), ((x, 0.11, 0.24), 0.115, 0.1),
            ((x, 0.08, 0.42), 0.075, 0.07), ((x, 0.07, 0.54), 0.0, 0.0)], sides=6, side=X, front=Y, axis=Z)


def tail(p):
    side = "thigh.L" if p[0] > 0 else "thigh.R"
    return {"pelvis": 1.0} if p[1] > 1.0 else {"pelvis": 0.6, side: 0.4}


def hips():
    """Hips as one skin, silver belt with the large gold lozenge, one long front tail."""
    S.loft("pelvis", "leather_dk", [HIPS(t) for t in (1.02, 1.12, 1.3, 1.48)], sides=10, **HIPS.frame)
    S.belt("pelvis", "trim", HIPS, 1.36, 1.48, lift=0.035, sides=10)
    S.profile("pelvis", "gold", [(0, -0.2), (0.14, 0.0), (0, 0.17), (-0.14, 0.0)], 0.09, origin=(0, WAIST - 0.13, 0.2), u=X, v=Y,
              bevel=0.015)
    front = [(-0.15, 1.36), (0.15, 1.36), (0.17, 0.92), (0.1, 0.62), (0.03, 0.44), (-0.04, 0.7), (-0.15, 0.86)]
    H.soft(S.profile("pelvis", "loin", front, 0.06, origin=(0, 0, 0.21), u=X, v=Y), tail)


def torso():
    """One slim skin; a silver chevron over the chest."""
    S.loft("spine", HIDE, [CHEST(y) for y in (1.42, 1.58, 1.78, 1.92)], sides=10, **CHEST.frame)
    for s in (-1, 1):
        pts = []
        for xx, t in ((s * 0.2, 1.88), (s * 0.2, 1.76), (0.0, 1.72), (0.0, 1.58)):
            p, n = S.on(CHEST, xx, t)
            pts += [p - n * 0.05, p + n * 0.04]
        S.hull("spine", "trim", pts)


def head():
    """The hood IS the head volume: a deep teardrop with the peak fallen back, a shallow dark face plate in its
    opening, lime eyes, the brow point with the gem, the long ears out through its sides."""
    S.loft("head", HOOD, [((0, 1.98, -0.02), 0.14, 0.12, 0.16), ((0, 2.08, -0.02), 0.22, 0.18, 0.24), ((0, 2.22, -0.02), 0.275, 0.22, 0.3),
                          ((0, 2.38, -0.04), 0.255, 0.21, 0.3), ((0, 2.52, -0.1), 0.18, 0.16, 0.25), ((0, 2.63, -0.24), 0.09, 0.09, 0.14),
                          ((0, 2.64, -0.46), 0.0, 0.0, 0.0)], sides=10, axis=Y)
    S.hull("head", "face", [(0, 2.02, 0.18), (0.13, 2.07, 0.15), (-0.13, 2.07, 0.15), (0.175, 2.27, 0.16), (-0.175, 2.27, 0.16),
                            (0, 2.1, 0.24), (0, 2.27, 0.23), (0.11, 2.36, 0.16), (-0.11, 2.36, 0.16), (0, 2.36, 0.2)])
    S.profile("head", "hood", [(-0.2, 2.3), (0, 2.25), (0.2, 2.3), (0.1, 2.47), (0, 2.54), (-0.1, 2.47)], 0.07,
              origin=(0, 0, 0.195), u=X, v=Y, bevel=0.012)                                                # brow of the hood
    S.box("head", "eye", (0, 2.39, 0.235), (0.09, 0.13, 0.04), bevel=0.012)                               # brow gem
    for s in (-1, 1):
        S.profile("head", "eye", [(s * 0.02, 2.09), (s * 0.17, 2.16), (s * 0.19, 2.25), (s * 0.03, 2.2)], 0.05,
                  origin=(0, 0, 0.215), u=X, v=Y)                                                         # slanted lime eyes
        S.loft("head", "skin", [((s * 0.22, 2.22, -0.02), 0.08, 0.05), ((s * 0.45, 2.37, -0.08), 0.06, 0.035),
                                ((s * 0.7, 2.54, -0.16), 0.0, 0.0)], sides=4, shape="point", side=Y, front=Z)   # ears through the hood


def cowl():
    """The hood's collar spread over the shoulders: the light top tone the match camera sees."""
    S.loft("spine", HOOD, [((0, 1.86, -0.01), 0.36, 0.2, 0.22), ((0, 1.95, -0.01), 0.3, 0.19, 0.22), ((0, 2.04, -0.02), 0.17, 0.14, 0.18)],
           sides=10, axis=Y)


def hair():
    """One long green lock falling out of the hood over the left shoulder, to the waist."""
    S.sweep("spine", ("hair", "hair", "hair_dk"),
            [((0.13, 2.1, 0.17), 0.07, 0.05), ((0.19, 1.9, 0.24), 0.1, 0.06), ((0.2, 1.62, 0.22), 0.085, 0.055),
             ((0.17, 1.4, 0.2), 0.05, 0.04), ((0.2, 1.24, 0.21), 0.0, 0.0)], side=X, sides=6)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(SH[side]), Vector(EL[side]), Vector(WR[side])
    k = 1.0 if side == "L" else 1.25
    # pauldron: one leather shell over the shoulder, one silver spike up and out
    S.loft(up, HIDE, [((s * 0.2, 1.97, 0.0), 0.08, 0.11), ((s * 0.36, 2.0, 0.0), 0.12, 0.18), ((s * 0.52, 1.9, 0.0), 0.13, 0.2),
                      ((s * 0.6, 1.74, 0.0), 0.05, 0.11)], sides=8, side=Y, front=Z)
    S.loft(up, STEEL, [((s * 0.4, 1.98, 0.0), 0.1), ((s * 0.52, 2.08, -0.01), 0.075), ((s * 0.8, 2.3, -0.04), 0.0)], sides=5)
    S.limb(up, "skin", sh, el, (0.09 * k, 0.1 * k), (0.07 * k, 0.078 * k), swell=1.1)
    S.joint(fore, "trim", el, 0.07 * k, 0.078 * k, grow=1.15)                                            # couter
    S.limb(fore, HIDE, el, wr, (0.085 * k, 0.09 * k), (0.068 * k, 0.072 * k), swell=1.25)


# ---------------------------------------------------------------- cloak and smoke
def drape(p):
    if p[1] > 1.55:
        return {"spine": 1.0}
    return tail(p)


def cloak_row(y, w, zc, wrap, rip):
    """Nine points across the cloak at height y: half width w, its middle at zc, the sides `wrap` further forward,
    folds `rip` deep."""
    out = []
    for i in range(9):
        u = i / 4 - 1
        out.append(Vector((w * u, y, zc + wrap * u * u + rip * (1 if i % 2 else -1))))
    return out


CLOAK = [(2.0, 0.33, -0.21, 0.12, 0.0), (1.72, 0.43, -0.28, 0.1, 0.012), (1.3, 0.64, -0.38, 0.14, 0.03),
         (0.95, 0.8, -0.47, 0.14, 0.045), (0.64, 0.92, -0.55, 0.12, 0.055)]


def cloak():
    """The main mass: one open back shell from the shoulders, widening, its hem torn into four large tongues."""
    rings = []
    for row in CLOAK:
        front = cloak_row(*row)
        rings.append(front + [p - Z * 0.07 for p in reversed(front)])
    for part in S.skin("spine", "cloak", rings):
        H.soft(part, drape)
    hem = CLOAK[-1]
    for x, drop, half in ((-0.66, 0.48, 0.23), (-0.2, 0.3, 0.22), (0.24, 0.54, 0.23), (0.68, 0.36, 0.22)):
        z = hem[2] + hem[3] * (x / hem[1]) ** 2 - 0.035
        H.soft(S.loft("pelvis", "cloak_md", [((x, 0.7, z + 0.02), half, 0.05), ((x * 1.04, 0.66 - drop * 0.45, z - 0.04), half * 0.72, 0.045),
                                             ((x * 1.1, 0.66 - drop, z - 0.14), 0.0, 0.0)], sides=4, shape="point", side=X, front=Z), tail)


def wisp(bone, root, out, up, radius, turn=(-120, 170), fat=0.14, tone=SMOKE):
    """One large curl of smoke: a spiral in the plane of `out` and `up` that leaves `root`, swells and winds in on
    itself to a point (a comma, not a spike)."""
    out, up = Vector(out).normalized(), Vector(up).normalized()
    n, a0 = 7, math.radians(turn[0])
    centre = Vector(root) - (out * math.cos(a0) + up * math.sin(a0)) * radius
    sections = []
    for k in range(n):
        f = k / (n - 1)
        a = math.radians(turn[0] + (turn[1] - turn[0]) * f)
        w = fat * (0.55 + 0.45 * math.sin(math.pi * min(1.0, f * 1.6))) * (1.0 if f < 0.6 else (1 - f) / 0.4)
        sections.append((centre + (out * math.cos(a) + up * math.sin(a)) * radius * (1 - 0.6 * f), w, w * 0.8))
    return S.sweep(bone, tone, sections, side=out.cross(up), sides=6)


def smoke():
    """Few and large: a curl off each shoulder, one trailing from the left elbow, two off the cloak hem, and a low
    skirt of puffs round the feet (the legs stay visible above it)."""
    wisp("spine", (0.44, 1.76, -0.26), (0.55, 0, -0.85), Y, 0.32, fat=0.16)
    wisp("spine", (-0.44, 1.7, -0.26), (-0.6, 0, -0.8), Y, 0.25, turn=(-110, 150))
    wisp("arm.L", (0.56, 1.42, -0.14), (0.35, 0, -0.95), (0, 1, -0.2), 0.24, turn=(-100, 160), fat=0.12)
    # the two off the hem are part of the cloak's garment (tone cloak_lt, smoke grey): they swing with its hem
    for part in (wisp("pelvis", (0.42, 0.5, -0.62), (0.2, 0, -1), Y, 0.32, turn=(-140, 150), fat=0.16, tone="cloak_lt")
                 + wisp("pelvis", (-0.52, 0.46, -0.6), (-0.4, 0, -0.9), Y, 0.25, turn=(-130, 140), tone="cloak_lt")):
        H.soft(part, tail)
    for k, (x, z, r) in enumerate(((0.04, -0.5, 0.36), (0.7, 0.02, 0.32), (-0.72, 0.06, 0.33))):
        S.mass("pelvis", SMOKE, S.ball((x, 0.09, z), (r, 0.1, r), n=12, axis=Y), jitter=0.12, seed=k)


def make():
    for s, side in S.SIDES:
        leg(s, side)
    hips()
    torso()
    cowl()
    head()
    hair()
    for s, side in S.SIDES:
        arm(s, side)
    claw_hand()
    ring()
    cloak()
    smoke()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (SH[side], EL[side])
        out[f"forearm.{side}"] = (EL[side], WR[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# ---------------------------------------------------------------- posture (unit_keys.overlay, laid over the family)
HINGE, STOOP, NOD, FLEX = 10.0, 18.0, -22.0, 18.0    # degrees: hips and spine forward; head back up a little
# (it still looks ahead, low and forward, and the hood's swept peak does not stand up), knee bend
SINK = 2 * (KNEE - ANKLE) * (1 - math.cos(math.radians(FLEX)))       # the hips sink as the knees bend: feet stay put
HUNCH = {"root": (0.0, 0.0, 0.0, 0.0, -SINK, 0.0), "pelvis": (HINGE,), "spine": (STOOP,), "head": (NOD,)}
for _side in ("L", "R"):
    HUNCH.update({f"thigh.{_side}": (-FLEX - HINGE,), f"shin.{_side}": (2 * FLEX,), f"foot.{_side}": (-FLEX,)})
# strikes and casts: the arms turned back by the trunk's lean, so the ring sweeps the arc the family solved for it
# (only the shoulder comes forward with the stoop) instead of dipping to the feet
UPRIGHT_ARMS = {f"arm.{side}": (-HINGE - STOOP,) for side in ("L", "R")}


def stooped(pose, fade):
    """pose_at for one clip: `pose` at full weight, or eased out over the first `fade` share of it (the death falls
    from a stoop, then the family lays the body down as it does for everyone)."""
    def pose_at(f, first, last, contact):
        w = 1.0 if fade is None else K.ease([(0.0, (1.0,)), (fade, (0.0,))], (f - first) / max(last - first, 1))[0]
        return {bone: tuple(v * w for v in values) for bone, values in pose.items()}, {}
    return pose_at


def hunch(arm):
    clips = {}
    for act in bpy.data.actions:
        pose = {**HUNCH, **UPRIGHT_ARMS} if act.name.startswith(("attack", "spell")) else HUNCH
        clips[act.name] = (stooped(pose, 0.3 if act.name == "death" else None), tuple(pose), True)
    K.overlay(arm, clips)


H.build("e00A", "biped", PALETTE, make, joints(), keyed=hunch)
