"""Campeão Saltalodo (n00J, Murloc Champion), biped family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n00J.py OUT_ID=n00J-v2 tools/blender/hand_review.sh n00J biped

Skeleton, joints, pose constants, grip word and the H.build line are the original's (tools/blender/units/n00J.py),
unchanged. The upgrade of the Guerreiro Saltalodo (tools/blender/units/n00I.py, the approved v2) in the same
construction: half-ring skull and jaw shells with an open maw, eye mounds with a glowing lens under a slanted brow,
hunched hull trunk with a pale belly, haunch / knee / shoulder / elbow masses on the pivots, webbed feet and hands.
The senior form is heavier (deeper chest and hump, bigger shoulders and thighs, deeper jaw) and keeps its own gear and
palette: violet-magenta skin, orchid skull, aqua blades (three on the head, four down the back), pale grey flank
webs, yellow eyes, ankle wraps, and the big stone sledgehammer with its iron band on the right shoulder.

Body parts (head, torso, leg, arm, hand_open, fist) carry no gear; gear lives in crest, belt and hammer, so the next
form (n00K) can take the body and swap those.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a light and a dark step of each mass
    "green": 0x9C48B4, "green_dk": 0x7A3696, "olive": 0xCC88E2, "lime": 0xAE5EC6, "pale": 0x9CE6D8,
    "fin": 0x3CF0B4, "teal": 0x1FB5B0, "eye": 0xF4E06A, "tooth": 0xF2DDA0, "mouth": 0x7A1228, "tongue": 0xD84A5A,
    "pink": 0xF4E06A, "rope": 0xD9A857, "stone": 0xA9ABAF, "wood": 0x6B4428, "web": 0xC9D3D8, "band": 0x4A3A30,
    "green_lt": 0xB05ACA, "green_sh": 0x622A7C, "olive_lt": 0xDCA2EE, "olive_dk": 0xA868C0, "lime_dk": 0x8C46A4,
    "pale_dk": 0x74C2B4, "stone_lt": 0xC8CACE, "stone_dk": 0x7E8086, "wood_dk": 0x4E3019, "rope_dk": 0xB0843E,
    "eye_dk": 0x4A1E5A, "mouth_dk": 0x520A1A, "web_dk": 0x9AA6B0,
}
SKIN = ("green_lt", "green", "green_dk")
DEEP = ("green", "green_dk", "green_sh")
HEAD = ("olive_lt", "olive", "olive_dk")
LIMB = ("lime", "lime", "lime_dk")
THIGH = ("green_lt", "green", "lime")
BELLY = ("pale", "pale", "pale_dk")
STONE = ("stone_lt", "stone", "stone_dk")
WOOD = ("wood", "wood", "wood_dk")
ROPE = ("rope", "rope", "rope_dk")

# juntas (família biped): quadril baixo e atrás, joelhos abertos à frente
HIP, KNEE, ANKLE, TOE = (0.3, 0.95, -0.45), (0.8, 0.68, 0.1), (0.55, 0.15, -0.35), (1.0, 0.07, 0.35)
SH, EL_L, WR_L = (0.62, 1.62, -0.05), (0.8, 1.05, 0.1), (0.4, 0.45, 0.35)
# pose do papel shoulder (idle_shoulder / walk_shoulder): cotovelo direito dobrado, punho à frente do ombro, a marreta
# deita no ombro e aponta para trás e para cima (a cabeça de pedra fica alta atrás da cabeça, ao lado dos espinhos)
EL_R, HAND_R = (0.98, 1.26, 0.22), (-0.92, 1.72, 0.48)
AIM = Vector((-0.14, 0.62, -0.96)).normalized()      # r3: marreta um pouco mais aberta para fora, livre da barbatana da cabeça


def mx(s, p):
    return (s * p[0], p[1], p[2])


def arc(z, cy, rx, ry, a0, a1, n=7):
    """Points of part of an ellipse standing across the body at depth z: a skull or jaw section for S.hull."""
    turns = [math.radians(a0 + (a1 - a0) * i / (n - 1)) for i in range(n)]
    return [(rx * math.cos(t), cy + ry * math.sin(t), z) for t in turns]


def blade(bone, tone, base, tip, half, deep, side=S.X):
    """One spine blade: a diamond-section spike, thick at its foot (sunk in the skin), drawn to a point."""
    a, b = Vector(base), Vector(tip)
    return S.loft(bone, tone, [(a, half, deep), (a.lerp(b, 0.45), half * 0.72, deep * 0.66), (b, 0.0, 0.0)],
                  sides=4, shape="point", side=side)


def fang(base, tip, r):
    S.loft("head", "tooth", [(Vector(base), r, r * 0.8), (Vector(tip), 0.0, 0.0)], sides=4)


# ---------------------------------------------------------------------------------------------------------------------
# the creature (no gear)
# ---------------------------------------------------------------------------------------------------------------------
def head():
    # skull: half rings above the lip line, widest behind the eyes, tapering into a blunt wedge snout
    skull = (arc(-0.36, 1.92, 0.42, 0.28, -25, 205) + arc(0.0, 1.9, 0.66, 0.46, -12, 192, n=9)
             + arc(0.42, 1.88, 0.62, 0.38, -6, 186, n=9) + arc(0.8, 1.86, 0.47, 0.23, -4, 184) + arc(1.04, 1.86, 0.31, 0.12, 0, 180, n=5))
    S.hull("head", HEAD, skull)
    # lower jaw: hangs open from the hinge, a deep pale scoop (deeper than the junior's)
    jaw = (arc(-0.05, 1.72, 0.58, 0.24, 180, 360) + arc(0.4, 1.63, 0.58, 0.25, 180, 360)
           + arc(0.8, 1.53, 0.46, 0.18, 180, 360) + arc(1.03, 1.5, 0.3, 0.1, 180, 360, n=5))
    S.hull("head", BELLY, jaw)
    S.hull("head", BELLY, S.ball((0, 1.5, 0.1), (0.44, 0.22, 0.38), n=12))                              # throat sac
    maw = arc(0.1, 1.8, 0.5, 0.1, 0, 315, n=8) + arc(0.8, 1.7, 0.38, 0.15, 0, 315, n=8) + arc(0.99, 1.68, 0.25, 0.16, 0, 315, n=8)
    S.hull("head", ("mouth", "mouth", "mouth_dk"), maw)
    S.hull("head", "tongue", [(-0.18, 1.58, 0.55), (0.18, 1.58, 0.55), (-0.14, 1.56, 1.0), (0.14, 1.56, 1.0),
                              (-0.1, 1.67, 0.6), (0.1, 1.67, 0.6), (0, 1.65, 1.02)])
    for s in (-1, 1):
        fang((s * 0.12, 1.89, 1.0), (s * 0.11, 1.6, 1.06), 0.09)                                        # big front fangs
        fang((s * 0.36, 1.88, 0.82), (s * 0.37, 1.62, 0.87), 0.085)                                     # upper side fangs
        fang((s * 0.24, 1.53, 0.95), (s * 0.26, 1.81, 1.0), 0.08)                                       # lower tusks
        # bulging eye: a mound on the skull's shoulder, a glowing lens facing up and ahead, a heavy slanted brow
        c = Vector((s * 0.4, 2.2, 0.5))
        S.hull("head", HEAD, S.ball(c, (0.24, 0.21, 0.26), n=12))
        look = Vector((s * 0.5, 0.62, 0.6)).normalized()
        across = Vector((1, 0, -s * 0.8))
        lens = c + look * 0.12
        S.loft("head", "eye", [(lens, 0.25, 0.2), (lens + look * 0.08, 0.2, 0.15), (lens + look * 0.11, 0.0, 0.0)],
               sides=6, side=across)
        S.loft("head", "eye_dk", [(lens + look * 0.07, 0.06, 0.13), (lens + look * 0.125, 0.04, 0.08)], sides=4, side=across)
        a, b = Vector((s * 0.17, 2.3, 0.74)), Vector((s * 0.62, 2.44, 0.44))
        S.loft("head", ("olive", "olive_dk", "olive_dk"), [(a, 0.1, 0.08), (a.lerp(b, 0.5), 0.15, 0.1), (b, 0.11, 0.08)],
               sides=5, side=(0, 0.5, 1))
        # cheek fin: one scalloped plate standing off the jaw hinge, short of the hammer's haft
        fin = [(0.0, 0.16), (0.4, 0.2), (0.33, 0.05), (0.46, -0.05), (0.36, -0.15), (0.36, -0.3), (0.0, -0.22)]
        S.profile("head", "fin", fin, 0.06, origin=(s * 0.5, 1.86, -0.06), u=(s * 0.92, 0, -0.38), v=S.Y)


def torso():
    hips = S.ring_points([((0, 0.78, -0.53), 0.42, 0.35), ((0, 1.0, -0.48), 0.63, 0.49), ((0, 1.32, -0.4), 0.68, 0.5)], sides=9)
    S.hull("pelvis", DEEP, hips, jitter=0.03, seed=8)
    chest = S.ring_points([((0, 1.18, -0.44), 0.64, 0.48), ((0, 1.56, -0.21), 0.78, 0.54), ((0, 1.8, -0.06), 0.68, 0.45),
                           ((0, 1.96, 0.02), 0.42, 0.3)], sides=9)
    chest += [(0, 1.66, -0.96), (0.34, 1.84, -0.7), (-0.34, 1.84, -0.7), (0.42, 1.4, -0.86), (-0.42, 1.4, -0.86)]   # the hump
    S.hull("spine", SKIN, chest, jitter=0.03, seed=5)
    S.hull("spine", SKIN, S.ball((0, 1.74, -0.02), (0.52, 0.36, 0.42), n=14))                           # neck mass on the head's pivot
    belly = S.ring_points([((0, 0.98, -0.24), 0.38, 0.26), ((0, 1.31, -0.07), 0.56, 0.4), ((0, 1.72, 0.14), 0.46, 0.28)], sides=8)
    S.hull("spine", BELLY, belly)


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, ank, toe = (Vector(mx(s, p)) for p in (HIP, KNEE, ANKLE, TOE))
    S.hull(t, DEEP, S.ball((hip.x * 1.1, hip.y + 0.02, hip.z), (0.38, 0.38, 0.4), n=12))                 # haunch on the hip pivot
    S.hull(t, THIGH, S.ring_points([(hip, 0.35, 0.37), (hip.lerp(knee, 0.4), 0.37, 0.36), (knee, 0.22, 0.22)], sides=8),
           jitter=0.03, seed=20 + s)
    S.joint(sh, LIMB, knee, 0.21, 0.21, grow=1.15)
    S.limb(sh, LIMB, knee, ank, 0.2, 0.12, swell=1.3, sides=7)
    ball = Vector((toe.x * 0.8, 0.1, 0.0))
    S.hull(f, ("lime", "lime_dk", "lime_dk"), S.ball(ank, (0.15, 0.14, 0.16), n=10))                    # ankle
    S.loft(f, LIMB, [((ank.x, 0.14, ank.z), 0.12, 0.1), (ball, 0.21, 0.07)], sides=6)                   # instep
    tips = [(s * 0.62, 0.05, 0.66), (s * 1.04, 0.05, 0.78), (s * 1.42, 0.05, 0.52)]                     # three long toes, webbed
    web = [(ball.x - s * 0.2, 0.02), tips[0][::2], (s * 0.84, 0.5), tips[1][::2], (s * 1.2, 0.48), tips[2][::2], (ball.x + s * 0.2, -0.02)]
    S.profile(f, "pale", web, 0.05, origin=(0, 0.05, 0), u=S.X, v=S.Z)
    for tip in tips:
        S.loft(f, "lime", [((ball.x, 0.1, 0.02), 0.12, 0.1), (Vector(tip), 0.07, 0.06)], sides=4)


def arm(s, side, el, wr):
    """Shoulder ball, tapered upper arm, elbow knob on the pivot, swollen forearm: shared by both arms."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(mx(s, SH)), Vector(el), Vector(wr)
    S.hull(up, SKIN, S.ball((sh.x * 0.98, sh.y + 0.06, sh.z), (0.29, 0.27, 0.29), n=12))
    S.limb(up, SKIN, sh, el, 0.2, 0.13, swell=1.15, sides=7)
    S.joint(fore, ("green", "green_dk", "green_dk"), el, 0.13, 0.13, grow=1.25)
    S.limb(fore, LIMB, el, wr, 0.125, 0.1, swell=1.35, sides=7)


def hand_open(bone, wrist, toward, across):
    """An open webbed hand hanging from the wrist: palm wedge, three fingers fanned in one plane, the web between
    them in its own tone, a thumb."""
    w = Vector(wrist)
    down = (Vector(toward) - w).normalized()
    across = Vector(across)
    across = (across - down * across.dot(down)).normalized()

    def at(d, a):
        return w + down * d + across * a

    S.loft(bone, LIMB, [(w, 0.1, 0.07), (at(0.2, 0), 0.19, 0.06)], sides=6, side=across)
    web = [(-0.17, 0.12), (-0.29, 0.46), (-0.14, 0.38), (0.0, 0.54), (0.14, 0.38), (0.29, 0.46), (0.17, 0.12)]
    S.profile(bone, "teal", web, 0.05, origin=w, u=across, v=down)
    for a, d in ((-0.29, 0.46), (0.0, 0.54), (0.29, 0.46)):
        S.loft(bone, "lime", [(at(0.14, a * 0.3), 0.065, 0.065), (at(d, a), 0.035, 0.035)], sides=4, side=across)
    S.loft(bone, "lime", [(at(0.06, -0.08), 0.06, 0.06), (at(0.2, -0.32), 0.03, 0.03)], sides=4, side=across)      # thumb


def fist(bone, hand, aim, knuckles):
    """A fist closed round a haft that runs along `aim`: a knuckle mass deeper on the knuckle side, and a thumb wedge
    lying along the haft."""
    side = aim.cross(Vector(knuckles)).normalized()
    knuck = side.cross(aim).normalized()
    pts = S.ring_points([(hand - aim * 0.18, 0.16, 0.2, 0.15), (hand, 0.2, 0.26, 0.17), (hand + aim * 0.18, 0.16, 0.21, 0.15)],
                        sides=6, side=side, front=knuck, axis=aim)
    S.hull(bone, LIMB, pts)
    a, b = hand - aim * 0.12 + knuck * 0.22, hand + aim * 0.22 + knuck * 0.2
    S.loft(bone, "lime_dk", [(a, 0.1, 0.08), (b, 0.05, 0.04)], sides=4, side=side)


# ---------------------------------------------------------------------------------------------------------------------
# the champion's gear
# ---------------------------------------------------------------------------------------------------------------------
def crest():
    """Aqua blades: three on the skull, swept back, and four down the hunched back; the pale grey flank webs."""
    for s in (-1, 0, 1):
        tip = (s * 0.62, 2.84, -0.3) if s else (0, 2.95, -0.26)
        blade("head", "fin", (s * 0.3, 2.18, 0.0), tip, 0.15, 0.2)
    rows = (("spine", (1.95, -0.3), (2.3, -0.98)), ("spine", (1.72, -0.72), (1.96, -1.42)),
            ("spine", (1.42, -0.8), (1.5, -1.56)), ("pelvis", (1.12, -0.8), (1.04, -1.4)))
    for bone, (by, bz), (ty, tz) in rows:
        blade(bone, "teal", (0, by, bz), (0, ty, tz), 0.12, 0.26)      # darker than the head's: the aqua stays an accent
    web = [(0.0, 0.1), (0.66, 0.46), (0.52, 0.14), (0.72, 0.02), (0.54, -0.18), (0.64, -0.44), (0.05, -0.44)]
    for s in (-1, 1):
        S.profile("spine", "web", web, 0.06, origin=(s * 0.5, 1.4, -0.42), u=(s * 0.6, 0, -0.8), v=S.Y)
    # the yellow crown mark, the original's size and place: a low plate at the central blade's foot
    S.hull("head", "pink", [(x, y, z) for x, z in ((0.12, 0.12), (-0.12, 0.12), (0.09, 0.36), (-0.09, 0.36))
                            for y in (2.1, 2.37 - 0.25 * (z - 0.12))])


def belt():
    """Rope belt with four hung stone weights."""
    S.loft("pelvis", ROPE, [((0, 0.92, -0.5), 0.64, 0.51), ((0, 1.08, -0.47), 0.69, 0.53)], sides=10)
    for s in (-1, 1):
        for x, z in ((0.3, 0.02), (0.36, -0.98)):
            S.box("pelvis", STONE, (s * x, 0.85, z), (0.28, 0.36, 0.22), bevel=0.06)


def ankle_wraps():
    for s in (-1, 1):
        ank = Vector(mx(s, ANKLE))
        S.lathe(f"shin.{'L' if s > 0 else 'R'}", "band", (ank.x, 0.15, ank.z + 0.02), (ank.x * 1.08, 0.35, ank.z + 0.05),
                [(0.15, 0.0), (0.185, 0.3), (0.185, 0.8), (0.15, 1.0)], sides=6)


def hammer(hand):
    """The stone sledgehammer on forearm.R along AIM, inside the original's spans: haft at(-0.4) -> at(1.3), dark
    iron collar at(1.14) -> at(1.3), stone head at(1.22) -> at(1.86) with the original's section (0.68 x 0.56, in
    H.frustum's own frame), chamfered and toned by facet."""

    def at(d):
        return hand + AIM * d

    S.lathe("forearm.R", WOOD, at(-0.4), at(1.3), [(0.085, 0.0), (0.095, 0.3), (0.1, 1.0)], sides=6)
    u = (S.X - AIM * AIM.x).normalized()
    axes = (AIM, u, AIM.cross(u))
    S.box("forearm.R", "band", at(1.22), (0.16, 0.74, 0.62), bevel=0.03, axes=axes)
    S.box("forearm.R", STONE, at(1.54), (0.64, 0.68, 0.56), bevel=0.09, axes=axes)


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
    arm(1, "L", EL_L, WR_L)
    hand_open("forearm.L", WR_L, (0.34, 0.06, 0.5), (1, 0, 0.25))
    # papel shoulder: a mão direita sobe à frente do ombro, o cabo deita no ombro e a marreta fica atrás da cabeça
    el, hand = Vector(mx(-1, EL_R)), Vector(HAND_R)
    arm(-1, "R", el, el.lerp(hand, 0.9))
    fist("forearm.R", hand, AIM, (0, 0.45, 1))
    crest()
    belt()
    ankle_wraps()
    hammer(hand)


def joints():
    out = {"pelvis": ((0, 0.95, -0.5), (0, 1.25, -0.42)), "spine": ((0, 1.25, -0.42), (0, 1.65, -0.05)),
           "head": ((0, 1.65, -0.05), (0, 1.95, 0.55)),
           "arm.L": (SH, EL_L), "forearm.L": (EL_L, WR_L),
           "arm.R": (mx(-1, SH), mx(-1, EL_R)), "forearm.R": (mx(-1, EL_R), HAND_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = (mx(s, HIP), mx(s, KNEE))
        out[f"shin.{side}"] = (mx(s, KNEE), mx(s, ANKLE))
        out[f"foot.{side}"] = (mx(s, ANKLE), mx(s, TOE))
    return out


# a marreta mudou de pegada (era em pé na mão): do punho para trás e para cima, sobre o ombro direito
_G = AIM * 1.86
H.build("n00J", "biped", PALETTE, make, joints(), hand=f"R:{-_G.x:.2f},{_G.z:.2f},{_G.y:.2f}",
        own_arm=True, flat=True, dropped="ground")
