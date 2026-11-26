"""The werewolf: hunched, long-armed, digitigrade, maned. An original silhouette.

Body and clips live here; the head is beast_face and the strand fur is beast_fur.
"""

import math
import random
from contextlib import contextmanager

import numpy as np

from . import beast_face, beast_fur
from .geom import Mesh
from .motion import CYCLES, WALK_FRAMES, cycle, foot_path, limb
from .rig import Pose, mirrored

Face = beast_face.Face

# Larger than a man by this much on screen; render/stature.zig says the same.
SCALE = 1.3

BASE_BONES = [
    ("root", None, (0, 0, 0), (0, 0, 0.2)),
    ("hips", "root", (-0.4, 0, 1.12), (-0.15, 0, 1.32)),
    ("chest", "hips", (-0.1, 0, 1.36), (0.36, 0, 1.74)),
    ("neck", "chest", (0.38, 0, 1.76), (0.68, 0, 1.82)),
    ("head", "neck", (0.68, 0, 1.82), (1.1, 0, 1.78)),
    ("jaw", "head", (0.8, 0, 1.68), (1.22, 0, 1.56)),
    # The mane trails the shoulders by a beat: two links, each swinging later than the last.
    ("mane_a", "chest", (0.42, 0, 1.82), (0.2, 0, 1.95)),
    ("mane_b", "mane_a", (0.2, 0, 1.95), (-0.08, 0, 1.84)),
    ("arm_R", "chest", (0.34, 0.5, 1.7), (0.12, 0.82, 1.16)),
    ("fore_R", "arm_R", (0.12, 0.82, 1.16), (0.52, 0.86, 0.6)),
    ("hand_R", "fore_R", (0.52, 0.86, 0.6), (0.78, 0.84, 0.3)),
    ("thigh_R", "hips", (-0.4, 0.3, 1.1), (0.02, 0.38, 0.72)),
    ("shin_R", "thigh_R", (0.02, 0.38, 0.72), (-0.5, 0.4, 0.42)),
    ("foot_R", "shin_R", (-0.5, 0.4, 0.42), (-0.2, 0.4, 0.06)),
    ("tail_a", "hips", (-0.62, 0, 1.2), (-1.0, 0, 1.02)),
    ("tail_b", "tail_a", (-1.0, 0, 1.02), (-1.28, 0, 0.8)),
    ("tail_c", "tail_b", (-1.28, 0, 0.8), (-1.5, 0, 0.6)),
    ("tail_d", "tail_c", (-1.5, 0, 0.6), (-1.66, 0, 0.44)),
]
BONES = mirrored(BASE_BONES + beast_face.BONES)
SIDES = (("L", -1), ("R", 1))

SPINE = [(-0.68, 0, 1.1), (-0.4, 0, 1.22), (-0.1, 0, 1.35), (0.22, 0, 1.55), (0.45, 0, 1.7), (0.66, 0, 1.78)]
SPINE_BONES = [{"hips": 1}, {"hips": 1}, {"hips": 0.5, "chest": 0.5}, {"chest": 1}, {"chest": 0.7, "neck": 0.3}, {"neck": 1}]
TAIL = [(-0.58, 0, 1.22), (-0.85, 0, 1.12), (-1.05, 0, 0.98), (-1.28, 0, 0.8), (-1.5, 0, 0.6)]
TAIL_BONES = [{"tail_a": 1}, {"tail_a": 1}, {"tail_a": 0.4, "tail_b": 0.6}, {"tail_c": 1}, {"tail_d": 1}]
HEAD_PATH = [(0.62, 0, 1.86), (0.85, 0, 1.84), (1.1, 0, 1.77), (1.28, 0, 1.72)]


def arm_path(s):
    return [(0.3, s * 0.42, 1.72), (0.24, s * 0.66, 1.5), (0.12, s * 0.82, 1.16), (0.3, s * 0.85, 0.9), (0.52, s * 0.86, 0.58)]


def arm_bones(side):
    upper, fore = f"arm_{side}", f"fore_{side}"
    return [{upper: 1}, {upper: 1}, {upper: 0.5, fore: 0.5}, {fore: 1}, {fore: 1}]


def leg_path(s):
    return [(-0.42, s * 0.28, 1.14), (-0.18, s * 0.36, 0.95), (0.02, s * 0.38, 0.72), (-0.25, s * 0.39, 0.57), (-0.5, s * 0.4, 0.42)]


def leg_bones(side):
    thigh, shin = f"thigh_{side}", f"shin_{side}"
    return [{thigh: 1}, {thigh: 1}, {thigh: 0.5, shin: 0.5}, {shin: 1}, {shin: 1}]


SPINE_R = [0.16, 0.36, 0.34, 0.52, 0.4, 0.22]
ARM_R = [0.2, 0.24, 0.13, 0.19, 0.09]
LEG_R = [0.24, 0.26, 0.16, 0.125, 0.09]
TAIL_R = [0.14, 0.21, 0.19, 0.13, 0.01]


def sleeves():
    """The tubes the body and the fur are both built around."""
    out = {
        "spine": beast_fur.Sleeve(SPINE, SPINE_R, SPINE_BONES, 1.18),
        "tail": beast_fur.Sleeve(TAIL, TAIL_R, TAIL_BONES),
        "head": beast_fur.Sleeve(HEAD_PATH, [0.2, 0.26, 0.17, 0.09], [{"head": 1}] * 4),
    }
    for side, s in SIDES:
        out[f"arm_{side}"] = beast_fur.Sleeve(arm_path(s), ARM_R, arm_bones(side))
        out[f"leg_{side}"] = beast_fur.Sleeve(leg_path(s), LEG_R, leg_bones(side))
    return out


def mesh(fur=True):
    m = Mesh("beast", grain=0.06)
    trunk(m)
    muscles(m)
    coat(m)
    beast_face.head(m)
    for side, s in SIDES:
        arm(m, side, s)
        leg(m, side, s)
    tail(m)
    if fur:
        beast_fur.fur(m, sleeves(), random.Random(2166))
    return m


def trunk(m):
    m.tube(SPINE, SPINE_R, "fur", sides=11, bones=SPINE_BONES, squash=1.18)
    m.bone = "chest"
    m.ball((0.38, 0, 1.45), (0.22, 0.3, 0.26), "fur_light", rough=0.15)
    for s in (-1, 1):
        # Starved: ribs through the hide, old wounds across them.
        for i in range(4):
            x = -0.06 + 0.13 * i
            rib = [(x, s * 0.3, 1.62 + 0.04 * i), (x + 0.06, s * (0.48 + 0.03 * i), 1.45 + 0.04 * i), (x + 0.12, s * 0.2, 1.17 + 0.05 * i)]
            m.tube(rib, [0.03, 0.034, 0.008], "fur_light", sides=4, shade=0.5)
        for i in range(3):
            start = np.array([0.1 + 0.12 * i, s * 0.5, 1.68])
            m.tube([start, start + (0.06, s * 0.06, -0.16), start + (0.18, -s * 0.02, -0.34)], [0.006, 0.026, 0.004], "blood", sides=4)
    for i in range(9):
        k = i / 8
        at = np.array([-0.5 + 1.1 * k, 0, 1.45 + 0.52 * k - 0.1 * k * k])
        bone = "hips" if k < 0.4 else "chest"
        m.tube([at, at + (-0.2, 0, 0.2)], [0.075, 0.004], "soot", sides=4, shade=1.3, bones=[{bone: 1}, {bone: 1}])
    m.bone = "hips"
    for i in range(7):
        a = math.tau * i / 7
        top = np.array([-0.4 + math.cos(a) * 0.27, math.sin(a) * 0.4, 1.12])
        m.tube([top, top + (math.cos(a) * 0.1, math.sin(a) * 0.06, -0.32 - 0.1 * (i % 2))], [0.16, 0.01], "cloth_grey", sides=4)
    m.bone = "root"


def muscles(m):
    """Masses that read at game scale: a hunched trapezius, shoulders, forearms and haunches."""
    m.bone = "chest"
    m.ball((0.3, 0, 1.92), (0.3, 0.26, 0.17), "fur", detail=2, rough=0.08, shade=1.1)
    for side, s in SIDES:
        m.bone = f"arm_{side}"
        m.ball((0.3, s * 0.52, 1.74), (0.27, 0.21, 0.23), "fur", detail=2, rough=0.1, shade=1.15)
        m.bone = f"fore_{side}"
        m.ball((0.3, s * 0.87, 0.96), (0.14, 0.14, 0.24), "fur", detail=2, rough=0.1, shade=1.1)
        m.bone = f"thigh_{side}"
        m.ball((-0.24, s * 0.37, 1.0), (0.3, 0.24, 0.34), "fur", detail=2, rough=0.1, shade=1.1)
        m.bone = f"shin_{side}"
        m.ball((-0.12, s * 0.4, 0.62), (0.13, 0.12, 0.2), "fur", detail=2, rough=0.08)
    m.bone = "root"


# Spine of the body with its radius, and the bone that carries each stretch.
COAT = (((-0.62, 1.12), 0.2, "hips"), ((-0.3, 1.25), 0.34, "hips"), ((0.0, 1.4), 0.34, "chest"), ((0.25, 1.57), 0.44, "chest"), ((0.5, 1.72), 0.34, "chest"))


def coat(m):
    """Dark matted locks under the strands: the undercoat that keeps the hide from reading as a shell."""
    r = m.rng
    for _ in range(28):
        k = r.random() * (len(COAT) - 1)
        i = int(k)
        (x0, z0), w0, bone = COAT[i]
        (x1, z1), w1, _ = COAT[i + 1]
        t = k - i
        x, z, wide = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t, w0 + (w1 - w0) * t
        a = r.uniform(-math.pi * 0.95, math.pi * 0.95)
        root = np.array([x, math.sin(a) * wide * 1.18, z + math.cos(a) * wide * 0.92])
        out = np.array([0, math.sin(a), math.cos(a)])
        tip = root + out * r.uniform(0.04, 0.1) + (-r.uniform(0.12, 0.26), 0, -r.uniform(0.04, 0.14))
        tint = r.choice(("fur", "fur", "soot", "soot"))
        m.tube([root, tip], [r.uniform(0.035, 0.06), 0.004], tint, sides=3, shade=r.uniform(0.75, 1.1), bones=[{bone: 1}, {bone: 1}])


def arm(m, side, s):
    upper, fore, hand = f"arm_{side}", f"fore_{side}", f"hand_{side}"
    pts = arm_path(s)
    bones = arm_bones(side)
    m.tube(pts, ARM_R, "fur", sides=10, bones=bones)
    m.bone = fore
    for i in range(3):
        at = np.array([0.14 + 0.12 * i, s * 0.9, 1.05 - 0.17 * i])
        m.tube([at, at + (-0.3, s * 0.08, 0.02)], [0.1, 0.004], "fur_light", sides=4)
    m.bone = hand
    m.ball((0.62, s * 0.86, 0.46), (0.15, 0.14, 0.13), "soot", shade=1.3)
    for i in range(4):
        y = s * (0.86 + (i - 1.5) * 0.11)
        m.tube([(0.67, y, 0.45), (0.78, y, 0.37)], [0.05, 0.04], "soot", sides=4, shade=1.3)
        # Long, dark and hooked: the claws are what the silhouette says first.
        m.tube([(0.78, y, 0.37), (0.87, y, 0.28), (0.9, y, 0.14)], [0.035, 0.024, 0.003], "soot", sides=4, shade=0.8)
    m.bone = "root"


def leg(m, side, s):
    foot = f"foot_{side}"
    m.tube(leg_path(s), LEG_R, "fur", sides=8, bones=leg_bones(side))
    m.bone = foot
    m.tube([(-0.5, s * 0.4, 0.44), (-0.22, s * 0.4, 0.1)], [0.085, 0.08], "fur", sides=6)
    m.box((-0.1, s * 0.4, 0.07), (0.36, 0.26, 0.14), "soot", bevel=0.05, shade=1.3)
    for i in (-1, 0, 1):
        y = s * 0.4 + i * 0.09
        m.tube([(0.05, y, 0.08), (0.17, y + i * 0.015, 0.05)], [0.05, 0.04], "soot", sides=4, shade=1.3)
        m.tube([(0.17, y + i * 0.015, 0.05), (0.3, y + i * 0.03, 0.03), (0.36, y + i * 0.04, 0.006)], [0.04, 0.026, 0.003], "soot", sides=4, shade=0.8)
    m.bone = "root"


def tail(m):
    m.tube(TAIL, TAIL_R, "fur", sides=6, bones=TAIL_BONES)


# --- acting. Positive pitch (y) tips a part's front down; a lag is a phase taken off the sine.

def follow(p, a, lean=1.0):
    """Mane and tail trail the body: each link swings later than the one before it."""
    p.turn("mane_a", y=0.12 * lean * math.sin(a - 0.9)).turn("mane_b", y=0.2 * lean * math.sin(a - 1.8))
    p.turn("tail_c", z=0.3 * math.sin(a - 0.9)).turn("tail_d", z=0.4 * math.sin(a - 1.7))


def idle(frame, frames=4):
    a = cycle(frame, frames)
    w = math.sin(a)
    p = Pose()
    p.turn("chest", y=0.06 * w).turn("neck", y=-0.07 * w).turn("head", z=0.2 * math.sin(a + 1.2))
    p.turn("tail_a", z=0.2 * w).turn("tail_b", z=0.3 * w)
    # The ribcage fills and empties.
    p.swell("chest", 1.0, 1 + 0.035 * w, 1 + 0.04 * w)
    for side, s in SIDES:
        p.turn(f"arm_{side}", x=0.05 * s * w, y=-0.05 * w)
    follow(p, a)
    # An ear flicks on one frame, the nostrils work, the lips shiver.
    flick = -0.5 if frame == 2 else 0.0
    tremor = 0.08 + 0.06 * math.sin(3 * a + 0.5)
    Face(0.12 + 0.1 * w, snarl=(tremor, 0.05), ears=(flick, 0.05 * w), flare=0.5 + 0.5 * math.sin(2 * a), wrinkle=0.15 + 0.1 * w, brow=0.2, lid=0.1).apply(p)
    return p


HIP, KNEE, HOCK = np.array([-0.4, 1.1]), np.array([0.02, 0.72]), np.array([-0.5, 0.42])
STANCE = 0.3


def walk(frame, frames=WALK_FRAMES):
    phase = frame / frames
    a = cycle(frame, frames)
    s = math.sin(a)
    bob = 0.06 * abs(s)
    p = Pose(move=(0, 0, bob), planted=True)
    # Head low and thrust out, hunting, with the ears laid back.
    p.turn("chest", y=0.12 - 0.12 * math.sin(2 * a), z=-0.22 * s).turn("neck", y=0.1).turn("head", y=0.14, z=0.1 * s)
    for side, offset in (("R", 0.0), ("L", 0.5)):
        # The sheet is scaled after posing: in rig units the stride is the game's over that scale.
        x, lift = foot_path((phase + offset) % 1, CYCLES["beast"] / SCALE * STANCE, STANCE, 0.3)
        thigh, shin = limb((HIP, KNEE, HOCK), HOCK[0] - HIP[0] + x, HIP[1] + bob - HOCK[1] - lift)
        p.turn(f"thigh_{side}", y=thigh).turn(f"shin_{side}", y=shin).turn(f"foot_{side}", y=-(thigh + shin) + 0.7 * lift)
        swing = math.cos(math.tau * (phase + offset))
        p.turn(f"arm_{side}", y=0.7 * swing - 0.15).turn(f"fore_{side}", y=-0.3 * max(-swing, 0)).turn(f"hand_{side}", y=0.3 * swing)
    p.turn("tail_a", y=0.45 + 0.15 * math.sin(2 * a)).turn("tail_b", y=0.2 * math.sin(2 * a - 1))
    p.turn("tail_c", y=0.2 * math.sin(2 * a - 2.0)).turn("tail_d", y=0.26 * math.sin(2 * a - 2.8))
    # The mane bounces with each footfall, a beat late.
    p.turn("mane_a", y=0.16 * math.sin(2 * a - 1.1)).turn("mane_b", y=0.26 * math.sin(2 * a - 2.0))
    Face(0.2, snarl=(0.2, 0.15), ears=(-0.6, -0.6), splay=0.15, brow=0.3, lid=0.08, flare=0.5 + 0.5 * math.sin(2 * a), wrinkle=0.25).apply(p)
    return p


# lean, right arm, left arm, twist, elbows, head pitch
ATTACK = (
    (-0.2, -1.5, -0.4, 0.3, -0.2, -0.25),
    (-0.42, -2.3, -1.6, 0.5, -0.4, -0.4),
    (0.2, -1.15, -1.4, -0.35, -0.35, 0.35),
    (0.42, -0.2, -0.6, -0.6, 0.1, 0.4),
    (0.15, 0.0, -0.1, -0.15, 0.0, 0.1),
)
# Per frame: jaw, snarl, lower lip, ears, splay, wrinkle, brow, lid, tongue.
ATTACK_FACE = (
    (0.3, 0.6, 0.2, -0.3, 0.2, 0.5, 0.5, 0.2, 0.0),
    (0.6, 1.0, 0.5, -0.6, 0.4, 0.85, 0.8, 0.3, 0.0),
    (1.0, 1.0, 0.8, -0.95, 0.75, 1.0, 1.0, 0.35, 0.5),
    (0.3, 0.9, 0.5, -0.85, 0.7, 0.9, 0.9, 0.35, 0.2),
    (0.15, 0.3, 0.1, -0.4, 0.3, 0.3, 0.4, 0.2, 0.0),
)


def attack(frame, frames=5):
    lean, right, left, twist, elbow, nod = ATTACK[frame]
    p = Pose()
    p.turn("hips", y=lean * 0.4).turn("chest", y=lean * 0.8, z=twist).turn("neck", y=-lean * 0.6, z=-twist * 0.5).turn("head", y=nod * 0.5)
    p.turn("arm_R", x=0.25, y=right, z=-0.2).turn("fore_R", y=elbow)
    p.turn("arm_L", x=-0.25, y=left, z=0.2).turn("fore_L", y=elbow)
    p.turn("thigh_L", y=-0.35).turn("thigh_R", y=0.25).turn("tail_a", y=0.3)
    # Follow-through: the mane and tail answer the lunge one and two frames late.
    late, later = ATTACK[(frame - 1) % frames][0], ATTACK[(frame - 2) % frames][0]
    p.turn("mane_a", y=0.9 * late).turn("mane_b", y=1.1 * later).turn("tail_b", y=0.5 * late).turn("tail_c", y=0.6 * later).turn("tail_d", y=0.7 * later)
    jaw, snarl, lower, ears, splay, wrinkle, brow, lid, tongue = ATTACK_FACE[frame]
    Face(jaw, snarl=(snarl, snarl), lower=(lower, lower), ears=(ears, ears), splay=splay, wrinkle=wrinkle, brow=brow, lid=lid, flare=1.0, tongue=tongue).apply(p)
    return p


def down(frame, frames=1):
    p = Pose(move=(0.1, 0.5, 0.2))
    p.turn("root", x=1.35).turn("chest", y=0.3).turn("neck", y=0.3)
    p.turn("arm_R", y=-0.8).turn("arm_L", x=0.5, y=-0.3).turn("thigh_R", y=-0.5).turn("thigh_L", x=0.4, y=0.2)
    p.turn("mane_a", y=0.3).turn("mane_b", y=0.5).turn("tail_c", y=0.3).turn("tail_d", y=0.4)
    # Slack: the jaw hangs, the tongue lolls, the ears lie flat and the lids are shut.
    Face(0.45, snarl=(0.15, 0.0), ears=(-0.9, -0.8), splay=0.8, lid=1.0, tongue=0.9).apply(p)
    return p


def howl(k):
    """Head thrown up and back, jaw wide, the throat stretched, the mane flared and one arm braced on the rock.

    k is 0..1 round the loop."""
    breath = math.sin(math.tau * k)
    cry = max(math.sin(math.pi * min(k * 1.6, 1)), 0)
    p = Pose()
    p.turn("hips", y=0.12).turn("chest", y=-0.3 - 0.03 * breath - 0.05 * cry).turn("neck", y=-0.55 - 0.2 * cry).turn("head", y=-0.35 - 0.3 * cry)
    p.swell("neck", 1 + 0.16 * cry, 1 - 0.06 * cry, 1 - 0.06 * cry).swell("chest", 1.0, 1 + 0.03 * breath, 1 + 0.04 * breath)
    # The left hand, nearest the viewer, is planted on the crag; the right hangs loose and open.
    p.turn("arm_L", x=-0.45, y=0.05).turn("fore_L", y=0.65).turn("hand_L", y=-0.3)
    p.turn("arm_R", x=0.75, y=-0.55 + 0.05 * breath).turn("fore_R", y=-0.15).turn("hand_R", y=-0.2)
    p.turn("thigh_L", y=0.25).turn("shin_L", y=-0.25).turn("thigh_R", y=0.3).turn("shin_R", y=-0.3)
    lag = lambda delay: math.sin(math.tau * k - delay)
    p.turn("tail_a", z=0.15 * breath).turn("tail_b", z=0.25 * breath).turn("tail_c", z=0.3 * lag(0.9)).turn("tail_d", z=0.4 * lag(1.7))
    # The mane stands off the shoulders and the tips trail the head a beat late.
    p.turn("mane_a", y=0.12 * lag(0.9) - 0.4 * cry).turn("mane_b", y=0.2 * lag(1.8) - 0.7 * cry)
    Face(0.15 + 0.95 * cry, snarl=(0.45 * cry, 0.45 * cry), lower=(0.3 * cry, 0.3 * cry), ears=(-0.5 * cry, -0.5 * cry), splay=0.3 * cry, wrinkle=0.3 * cry, brow=0.3 + 0.4 * cry, lid=0.55 * cry, flare=cry, tongue=0.3 * cry).apply(p)
    return p


def snarl():
    """The portrait face: the head low and turned in, every lip peeled, the ears pinned."""
    p = idle(1)
    p.turn("head", y=0.12, z=0.15)
    Face(0.6, snarl=(1.0, 0.9), lower=(0.4, 0.4), ears=(-0.55, -0.5), splay=0.35, wrinkle=1.0, brow=0.85, lid=0.2, flare=1.0, tongue=0.2).apply(p)
    return p


def aim(light, toward, energy, colour):
    from mathutils import Vector

    from . import projection as pj

    light.rotation_euler = Vector(pj.to_blender(toward)).to_track_quat("Z", "Y").to_euler()
    light.data.energy, light.data.color = energy, colour


@contextmanager
def firelit(stage):
    """Portrait light, smooth forms and an eye bloom: a warm key from below the chin, a cold rim from behind and above. Restored after."""
    from . import projection as pj

    lights = (stage.sun, stage.fill, stage.rim)
    kept = [(l.rotation_euler.copy(), l.data.energy, tuple(l.data.color)) for l in lights]
    aim(stage.sun, pj.TOWARD_CAMERA * 0.7 + pj.DOWN * 0.7 - pj.RIGHT * 0.45, 7.0, (1.0, 0.68, 0.38))
    aim(stage.rim, pj.RIGHT * 0.7 - pj.DOWN * 0.5 - pj.TOWARD_CAMERA * 0.6, 4.6, (0.45, 0.65, 1.0))
    aim(stage.fill, pj.TOWARD_CAMERA, 0.4, (0.6, 0.72, 1.0))
    stage.close_up(True)
    try:
        yield
    finally:
        stage.close_up(False)
        for light, (rotation, energy, colour) in zip(lights, kept):
            light.rotation_euler, light.data.energy, light.data.color = rotation, energy, colour


CLIPS = (("idle", 4, 4, idle), ("walk", WALK_FRAMES, 30, walk), ("attack", 5, 14, attack), ("down", 1, 1, down))
