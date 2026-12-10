"""Assassino Saltalodo (n00K, Murloc Assassin), biped family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n00K.py OUT_ID=n00K-v2 tools/blender/hand_review.sh n00K biped

Skeleton, joints, pose constants, grip word and the H.build line are the original's (tools/blender/units/n00K.py),
unchanged. The top form of the chain n00I -> n00J -> n00K, in the body construction of the approved n00J
(tools/v2/units/n00J.py): half-ring skull and jaw shells with an open maw, eye mounds with a lens under a slanted
brow, hunched hull trunk, masses on every pivot, webbed feet. Where the champion is heavy, the assassin is lean and
upright (the original's joints: narrow stance, long shins, high shoulders), and it wears its own gear and palette:
dark petrol skin, the bone skull mask as the head's own pale value, turquoise jewel eyes and cheek jewels, the ragged
teal mantle with three tall dorsal blades, teal belt and loincloth, the huge bandaged left fist and the gaff carried
forward in the right hand, its forged hook the palest piece of the unit.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a light and a dark step of each mass
    "black": 0x1F3E46, "black_lt": 0x2C535C, "bone": 0xD2B888, "bone_dk": 0x8E7650, "socket": 0x3A2A26, "tooth": 0xEDE0BC,
    "teal": 0x2FA898, "teal_dk": 0x1F7F74, "gem": 0x2BE0CC, "fin": 0x25D8C0, "pole": 0x8A6A3A, "hook": 0xB8C8C8,
    "black_top": 0x3B6A74, "black_sh": 0x17303A, "bone_lt": 0xE2CC9E, "bone_sh": 0x6E5A3C, "teal_lt": 0x46BEAC,
    "teal_sh": 0x17645C, "hook_lt": 0xD4E0E0, "hook_dk": 0x8C9EA2, "pole_dk": 0x66502A, "socket_dk": 0x2A1E1C,
}
SKIN = ("black_top", "black_lt", "black")
DEEP = ("black_lt", "black", "black_sh")
LIMB = ("black_top", "black_lt", "black")
MASK = ("bone_lt", "bone", "bone_dk")
JAW = ("bone", "bone_dk", "bone_sh")
WRAP = ("teal_lt", "teal", "teal_dk")
CLOTH = ("teal", "teal_dk", "teal_sh")
STEEL = ("hook_lt", "hook", "hook_dk")
CREAM = ("tooth", "bone_lt", "bone")

HIP, KNEE, ANKLE, TOE = (0.28, 0.98, -0.45), (0.36, 0.55, -0.05), (0.34, 0.12, -0.25), (0.42, 0.05, 0.35)
# pose do papel stealth (idle_stealth / walk_stealth: tronco 12 graus à frente, os dois braços parados): os dois punhos
# à frente do peito; a direita leva o gaff inclinado à frente (gancho claro adiante e acima, cabo para trás: equilíbrio
# no disco), a esquerda leva o punho enfaixado grande adiante. Sem agachar.
SH_L, EL_L, WR_L = (0.6, 1.9, -0.05), (0.82, 1.42, 0.12), (0.66, 1.32, 0.62)
SH_R, EL_R, WR_R = (-0.6, 1.9, -0.05), (-0.82, 1.42, 0.1), (-0.62, 1.5, 0.55)
AIM = Vector((0.1, 0.45, 1.0)).normalized()


def mx(s, p):
    return (s * p[0], p[1], p[2])


def hp(p):
    """A point of n00J's head, leaner, on this unit's neck (head bone at (0, 1.85, 0))."""
    return Vector((p[0] * 0.62, (p[1] - 1.9) * 0.66 + 2.02, p[2] * 0.68 + 0.14))


def arc(z, cy, rx, ry, a0, a1, n=7):
    """Points of part of an ellipse standing across the head at depth z: a skull or jaw section for S.hull."""
    turns = [math.radians(a0 + (a1 - a0) * i / (n - 1)) for i in range(n)]
    return [hp((rx * math.cos(t), cy + ry * math.sin(t), z)) for t in turns]


def blade(bone, tone, base, tip, half, deep, side=S.X):
    """One dorsal blade: a diamond-section spike, thick at its foot (sunk in the back), drawn to a point."""
    a, b = Vector(base), Vector(tip)
    return S.loft(bone, tone, [(a, half, deep), (a.lerp(b, 0.45), half * 0.72, deep * 0.7), (b, 0.0, 0.0)],
                  sides=4, shape="point", side=side)


def bar(line, halves):
    """The outline [(a, b)] of a flat bar that follows a centre line [(a, b)] with a half width at each point (0 at
    an end closes it in a point): the forged hook, for S.profile."""
    pts = [Vector(p) for p in line]
    left, right = [], []
    for i, (p, h) in enumerate(zip(pts, halves)):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        n = Vector((-d.y, d.x))
        if h:
            left.append(tuple(p + n * h))
            right.append(tuple(p - n * h))
        else:
            left.append(tuple(p))
    return left + right[::-1]


# ---------------------------------------------------------------------------------------------------------------------
# the creature (n00J's construction, lean) under its bone mask
# ---------------------------------------------------------------------------------------------------------------------
def head():
    # the skull mask: half rings above the lip line, widest behind the eyes, tapering into a blunt wedge snout
    skull = (arc(-0.36, 1.92, 0.42, 0.28, -25, 205) + arc(0.0, 1.9, 0.66, 0.46, -12, 192, n=9)
             + arc(0.42, 1.88, 0.62, 0.38, -6, 186, n=9) + arc(0.8, 1.86, 0.47, 0.23, -4, 184) + arc(1.04, 1.86, 0.31, 0.12, 0, 180, n=5))
    S.hull("head", MASK, skull)
    # lower jaw: hangs open from the hinge, a darker bone scoop
    jaw = (arc(-0.05, 1.72, 0.58, 0.24, 180, 360) + arc(0.4, 1.63, 0.58, 0.25, 180, 360)
           + arc(0.8, 1.53, 0.46, 0.18, 180, 360) + arc(1.03, 1.5, 0.3, 0.1, 180, 360, n=5))
    S.hull("head", JAW, jaw)
    S.hull("head", DEEP, S.ball(hp((0, 1.5, 0.1)), (0.3, 0.15, 0.27), n=12))                             # throat: the skin under the mask
    maw = arc(0.1, 1.8, 0.5, 0.1, 0, 315, n=8) + arc(0.8, 1.7, 0.38, 0.15, 0, 315, n=8) + arc(0.99, 1.68, 0.25, 0.16, 0, 315, n=8)
    S.hull("head", ("socket", "socket", "socket_dk"), maw)
    for s in (-1, 1):
        # two sabre fangs from the mask's lip, two tusks from the jaw: four teeth, each as thick as a finger
        S.loft("head", "tooth", [(hp((s * 0.2, 1.9, 0.98)), 0.1, 0.09), (hp((s * 0.2, 1.24, 1.14)), 0.0, 0.0)], sides=4)
        S.loft("head", "tooth", [(hp((s * 0.36, 1.52, 0.86)), 0.075, 0.065), (hp((s * 0.38, 1.84, 0.93)), 0.0, 0.0)], sides=4)
        # the eye: a mound on the skull's shoulder, a turquoise jewel lens facing up and ahead, a heavy slanted brow
        c = hp((s * 0.4, 2.2, 0.5))
        S.hull("head", MASK, S.ball(c, (0.17, 0.155, 0.19), n=12))
        look = Vector((s * 0.5, 0.62, 0.6)).normalized()
        across = Vector((1, 0, -s * 0.8))
        lens = c + look * 0.085
        S.loft("head", "gem", [(lens, 0.19, 0.15), (lens + look * 0.075, 0.13, 0.09)],
               sides=6, side=across)
        a, b = hp((s * 0.17, 2.3, 0.74)), hp((s * 0.62, 2.44, 0.44))
        S.loft("head", ("bone", "bone_dk", "bone_dk"), [(a, 0.07, 0.055), (a.lerp(b, 0.5), 0.11, 0.07), (b, 0.08, 0.055)],
               sides=5, side=(0, 0.5, 1))
        # the cheek jewel in its bone setting, on the jaw hinge
        hinge = hp((s * 0.5, 1.84, -0.02))
        S.lathe("head", "bone_dk", hinge, hinge + Vector((s * 0.1, 0, 0)), [(0.2, 0.0), (0.2, 0.6), (0.16, 1.0)], sides=8)
        S.lathe("head", "gem", hinge + Vector((s * 0.06, 0, 0)), hinge + Vector((s * 0.18, 0, 0)),
                [(0.145, 0.0), (0.12, 0.6), (0.0, 1.0)], sides=6)


def torso():
    hips = S.ring_points([((0, 0.82, -0.48), 0.28, 0.25), ((0, 1.05, -0.43), 0.38, 0.32), ((0, 1.32, -0.36), 0.35, 0.3)], sides=9)
    S.hull("pelvis", DEEP, hips, jitter=0.03, seed=8)
    chest = S.ring_points([((0, 1.24, -0.38), 0.33, 0.29), ((0, 1.6, -0.17), 0.47, 0.35), ((0, 1.86, -0.04), 0.54, 0.34),
                           ((0, 2.04, 0.03), 0.34, 0.25)], sides=9)
    chest += [(0, 1.84, -0.56), (0.25, 1.98, -0.42), (-0.25, 1.98, -0.42), (0.27, 1.52, -0.52), (-0.27, 1.52, -0.52)]   # the hump
    S.hull("spine", SKIN, chest, jitter=0.03, seed=5)
    S.hull("spine", SKIN, S.ball((0, 1.92, 0.02), (0.32, 0.26, 0.3), n=14))                             # neck mass on the head's pivot
    belly = S.ring_points([((0, 1.02, -0.22), 0.25, 0.2), ((0, 1.35, -0.14), 0.32, 0.25), ((0, 1.72, 0.04), 0.34, 0.22)], sides=8)
    S.hull("spine", ("black_top", "black_top", "black_lt"), belly)


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, ank, toe = (Vector(mx(s, p)) for p in (HIP, KNEE, ANKLE, TOE))
    S.hull(t, DEEP, S.ball((hip.x * 1.1, hip.y + 0.02, hip.z), (0.24, 0.27, 0.27), n=12))                 # haunch on the hip pivot
    S.hull(t, SKIN, S.ring_points([(hip, 0.22, 0.25), (hip.lerp(knee, 0.4), 0.22, 0.23), (knee, 0.16, 0.16)], sides=8),
           jitter=0.03, seed=20 + s)
    S.joint(sh, LIMB, knee, 0.16, 0.16, grow=1.15)
    S.limb(sh, DEEP, knee, ank, 0.15, 0.1, swell=1.25, sides=7)
    ball = Vector((toe.x, 0.1, 0.05))
    S.hull(f, DEEP, S.ball(ank, (0.14, 0.13, 0.15), n=10))                                              # ankle
    S.loft(f, DEEP, [((ank.x, 0.14, ank.z), 0.12, 0.1), (ball, 0.2, 0.07)], sides=6)                    # instep
    # the webbed foot: one thick plate with three blunt lobes and one middle toe ridge on it
    web = [(ball.x - s * 0.22, -0.05), (ball.x - s * 0.3, 0.42), (ball.x - s * 0.1, 0.38), (ball.x + s * 0.04, 0.62),
           (ball.x + s * 0.2, 0.4), (ball.x + s * 0.42, 0.44), (ball.x + s * 0.24, -0.05)]
    S.profile(f, "black_top", web, 0.07, origin=(0, 0.05, 0), u=S.X, v=S.Z)
    S.loft(f, "black", [((ball.x, 0.1, 0.02), 0.13, 0.1), ((ball.x + s * 0.04, 0.07, 0.6), 0.07, 0.05)], sides=4)


def arm(s, side, el, wr):
    """Shoulder ball, tapered upper arm, elbow knob on the pivot, swollen forearm: shared by both arms."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(mx(s, SH_L)), Vector(el), Vector(wr)
    S.hull(up, SKIN, S.ball((sh.x * 0.98, sh.y + 0.04, sh.z), (0.2, 0.19, 0.2), n=12))
    S.limb(up, SKIN, sh, el, 0.15, 0.12, swell=1.15, sides=7)
    S.joint(fore, DEEP, el, 0.13, 0.13, grow=1.3)
    S.limb(fore, LIMB, el, wr, 0.13, 0.11, swell=1.3, sides=7)


def fist(bone, tone, hand, aim, knuckles):
    """A fist closed round a haft that runs along `aim`: a knuckle mass deeper on the knuckle side, and a thumb wedge
    lying along the haft."""
    side = aim.cross(Vector(knuckles)).normalized()
    knuck = side.cross(aim).normalized()
    pts = S.ring_points([(hand - aim * 0.15, 0.13, 0.16, 0.12), (hand, 0.16, 0.21, 0.14), (hand + aim * 0.15, 0.13, 0.17, 0.12)],
                        sides=6, side=side, front=knuck, axis=aim)
    S.hull(bone, tone, pts)
    a, b = hand - aim * 0.1 + knuck * 0.18, hand + aim * 0.18 + knuck * 0.16
    S.loft(bone, tone[2], [(a, 0.08, 0.065), (b, 0.045, 0.035)], sides=4, side=side)


# ---------------------------------------------------------------------------------------------------------------------
# the assassin's gear
# ---------------------------------------------------------------------------------------------------------------------
def mantle():
    """The ragged teal mantle: over both shoulders, standing in two points beside the head, hanging down the hump in
    three torn tails; and the three tall dorsal blades that stand through it."""
    xs = (-0.62, -0.44, -0.22, 0.0, 0.22, 0.44, 0.62)
    rows = (
        ((2.0, 0.06), (2.1, 0.04), (2.1, -0.04), (2.08, -0.1), (2.1, -0.04), (2.1, 0.04), (2.0, 0.06)),           # front edge
        ((2.14, -0.12), (2.2, -0.16), (2.18, -0.3), (2.16, -0.38), (2.18, -0.3), (2.2, -0.16), (2.14, -0.12)),  # shoulder line
        ((1.88, -0.32), (1.92, -0.5), (1.86, -0.62), (1.84, -0.7), (1.86, -0.62), (1.92, -0.5), (1.88, -0.32)),
        ((1.76, -0.34), (1.54, -0.56), (1.68, -0.66), (1.3, -0.72), (1.68, -0.66), (1.54, -0.56), (1.76, -0.34)),  # torn hem
    )
    grid = [[(x, y, z) for x, (y, z) in zip(xs, row)] for row in rows]
    S.sheet("spine", "teal_dk", grid, thick=0.07)
    for bone, (by, bz), (ty, tz) in (("spine", (2.02, -0.36), (2.6, -1.0)), ("spine", (1.68, -0.6), (2.0, -1.36)),
                                     ("pelvis", (1.3, -0.6), (1.36, -1.22))):
        blade(bone, "fin", (0, by, bz), (0, ty, tz), 0.11, 0.28)


def belt():
    """Teal belt and the torn loincloth hanging from it."""
    S.loft("pelvis", CLOTH, [((0, 1.1, -0.42), 0.42, 0.36), ((0, 1.2, -0.4), 0.44, 0.38), ((0, 1.3, -0.37), 0.41, 0.35)], sides=10)
    cloth = [(-0.26, 0.0), (0.26, 0.0), (0.2, 0.4), (0.08, 0.34), (0.0, 0.56), (-0.1, 0.36), (-0.2, 0.44)]
    S.profile("pelvis", "teal", cloth, 0.07, origin=(0, 1.14, -0.02), u=S.X, v=(0, -1, 0.2))


def wrapped_fist():
    """The bandaged left fist: a closed fist of the creature's own size, the forearm and wrist bound in two wide turns
    of cream cloth and a third turn across the knuckles."""
    el, wr = Vector(EL_L), Vector(WR_L)
    d = (wr - el).normalized()
    up = (S.Y - d * d.y).normalized()
    across = d.cross(up)
    c = wr + d * 0.14
    S.hull("forearm.L", LIMB, S.ball(c, (0.2, 0.22, 0.19), n=14, axis=d), jitter=0.04, seed=3)
    S.loft("forearm.L", "black", [(wr + d * 0.02 - across * 0.17, 0.08, 0.07), (wr + d * 0.26 - across * 0.15, 0.05, 0.045)],
           sides=4, side=up)                                                                            # thumb
    S.lathe("forearm.L", CREAM, el.lerp(wr, 0.3), wr + d * 0.02,
            [(0.15, 0.0), (0.19, 0.08), (0.18, 0.46), (0.15, 0.52), (0.185, 0.6), (0.17, 0.94), (0.13, 1.0)], sides=8)
    S.lathe("forearm.L", CREAM, wr + d * 0.07, wr + d * 0.25, [(0.2, 0.0), (0.235, 0.2), (0.225, 0.8), (0.19, 1.0)], sides=8)


def gaff(hand):
    """The gaff on forearm.R along AIM, inside the original's spans: pole at(-1.4) -> at(0.88), iron butt spike
    at(-1.48) -> at(-1.34), iron socket at(0.7) -> at(0.9), and the hook forged flat from at(0.88) up, forward and
    down to the original's point (0.46 ahead, 0.28 below the socket)."""

    def at(d):
        return hand + AIM * d

    S.lathe("forearm.R", ("pole", "pole", "pole_dk"), at(-1.36), at(0.74), [(0.065, 0.0), (0.08, 0.45), (0.075, 1.0)], sides=6)
    S.lathe("forearm.R", STEEL, at(-1.48), at(-1.3), [(0.0, 0.0), (0.1, 0.55), (0.085, 1.0)], sides=6)
    S.lathe("forearm.R", STEEL, at(0.66), at(0.94), [(0.09, 0.0), (0.12, 0.25), (0.12, 0.7), (0.1, 1.0)], sides=6)
    line = [(-0.06, -0.03), (0.16, 0.3), (0.44, 0.4), (0.64, 0.2), (0.6, -0.06), (0.46, -0.28)]
    S.profile("forearm.R", STEEL, bar(line, (0.09, 0.11, 0.14, 0.16, 0.18, 0.0)), 0.1, origin=at(0.88), u=S.Z, v=S.Y)


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
    arm(1, "L", EL_L, WR_L)
    el, hand = Vector(EL_R), Vector(WR_R)
    arm(-1, "R", el, el.lerp(hand, 0.85))
    fist("forearm.R", WRAP, hand, AIM, (-1, 0, 0))
    mantle()
    belt()
    wrapped_fist()
    gaff(hand)


def joints():
    out = {"pelvis": ((0, 0.95, -0.45), (0, 1.3, -0.35)), "spine": ((0, 1.3, -0.35), (0, 1.85, 0.0)),
           "head": ((0, 1.85, 0.0), (0, 2.2, 0.45)),
           "arm.L": (SH_L, EL_L), "forearm.L": (EL_L, WR_L), "arm.R": (SH_R, EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        out[f"foot.{side}"] = ((s * ANKLE[0], ANKLE[1], ANKLE[2]), (s * TOE[0], TOE[1], TOE[2]))
    return out


# o gaff mudou de pegada (era em pé, gancho no alto: linha de data/hand_grip.tsv): agora aponta à frente e para cima
H.build("n00K", "biped", PALETTE, make, joints(), hand="R:-0.14,1.36,0.61", flat=True)
