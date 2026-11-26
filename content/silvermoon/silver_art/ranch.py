"""What a seat keeps: sheep, pig, mule, hound and hen. Working animals, scarred and weathered; nothing of a pet about them.

One quadruped rig serves four of them (the deer's bones, scaled to a body described by a `Spec`); the hen has a bird's.
r2-livestock: the sheep and the pig took the calf's and the cow's places.
Each is an `Animal`: a module-shaped object, so creatures.py and check.py treat it like rabbit.py and deer.py.
"""

import math
from dataclasses import dataclass

import numpy as np

from . import quad
from .geom import Mesh
from .motion import CYCLES, cycle, foot_path, limb
from .quad import Build, breath
from .rig import Pose, mirrored


@dataclass
class Spec:
    name: str
    scale: float
    half: float  # half the length of the body, metres
    high: float  # the back, off the ground
    girth: float  # radius of the barrel
    track: float  # half the distance between the left legs and the right ones
    neck: tuple  # forward and up from the shoulder to the base of the head
    head: float
    coat: str
    belly: str
    muzzle: str
    ear: float  # length; 0 for none
    horn: float = 0.0
    ear_up: float = 0.2
    ear_out: float = 1.0
    run_frames: int = 12
    stance: float = 0.25
    crouch: float = 0.04
    lift: float = 0.14
    run_lift: float = 0.2


class Animal:
    """The four-legged ones. `dress` adds what makes each its own."""

    def __init__(self, spec, dress):
        self.spec, self.dress = spec, dress
        s = spec
        L, H = s.half, s.high
        self.fx, self.hx = 0.62 * L, -0.68 * L
        self.SCALE, self.STANCE, self.RUN_FRAMES = s.scale, s.stance, s.run_frames
        sy = s.track
        neck_a = (0.8 * L, 0, H + 0.02)
        neck_b = (0.8 * L + s.neck[0], 0, H + s.neck[1])
        head_b = (neck_b[0] + s.head, 0, neck_b[2] - 0.12 * s.head)
        self.neck_b, self.head_b = neck_b, head_b
        self.knee = {"fore": (self.fx + 0.03, H * 0.5), "hind": (self.hx - 0.08, H * 0.5)}
        self.paw = {"fore": (self.fx - 0.01, 0.04), "hind": (self.hx + 0.04, 0.04)}
        self.BONES = mirrored([
            ("root", None, (0, 0, 0), (0, 0, 0.15)),
            ("body", "root", (-L, 0, H), (0.85 * L, 0, H + 0.02)),
            ("neck", "body", neck_a, neck_b),
            ("head", "neck", neck_b, head_b),
            ("jaw", "head", (neck_b[0] + s.head * 0.55, 0, head_b[2] - 0.03), (head_b[0], 0, head_b[2] - 0.06)),
            ("ear_R", "head", (neck_b[0] + 0.06, 0.07, neck_b[2] + 0.06), (neck_b[0] - 0.02, 0.07 + s.ear, neck_b[2] + 0.1)),
            ("fore_R", "body", (self.fx, sy, H), (*self.knee["fore"][:1], sy, self.knee["fore"][1])),
            ("wrist_R", "fore_R", (self.knee["fore"][0], sy, self.knee["fore"][1]), (self.paw["fore"][0], sy, 0.04)),
            ("hind_R", "body", (self.hx, sy, H), (self.knee["hind"][0], sy, self.knee["hind"][1])),
            ("hock_R", "hind_R", (self.knee["hind"][0], sy, self.knee["hind"][1]), (self.paw["hind"][0], sy, 0.04)),
            ("tail", "body", (-L - 0.03, 0, H), (-L - 0.1, 0, H - 0.12)),
        ])
        legs = {
            "fore": (np.array([self.fx, H]), np.array(self.knee["fore"]), np.array(self.paw["fore"]), 1),
            "hind": (np.array([self.hx, H]), np.array(self.knee["hind"]), np.array(self.paw["hind"]), -1),
        }
        self.build = Build(legs, crouch=s.crouch, scale=s.scale, stance=s.stance, high=s.lift)
        # One foot of each pair at rest, for the footing check.
        self.FEET = (("wrist_R", (self.paw["fore"][0], sy, 0.04), "fore"), ("hock_L", (self.paw["hind"][0], -sy, 0.04), "hind"))
        self.CLIPS = (("idle", 4, 4, self.idle), ("walk", 24, 30, self.walk), ("run", s.run_frames, 30, self.run), ("eat", 6, 6, self.eat), ("die", 5, 8, self.die))

    # -- the body --------------------------------------------------------------------------------

    def mesh(self):
        s = self.spec
        L, H, g = s.half, s.high, s.girth
        m = Mesh(s.name, grain=0.06)
        m.bone = "body"
        m.tube([(-L - 0.03, 0, H - 0.04), (-0.7 * L, 0, H), (0, 0, H + 0.01), (0.6 * L, 0, H + 0.02), (0.88 * L, 0, H)], [0.55 * g, 0.95 * g, g, 0.95 * g, 0.7 * g], s.coat, sides=10)
        m.ball((0.0, 0, H - 0.72 * g), (0.82 * L, 0.8 * g, 0.36 * g), s.belly, shade=0.82)
        # Ribs and hip bones show: these are working animals, not fattened ones.
        for i in range(5):
            x = -0.15 * L + 0.17 * L * i
            for side in (-1, 1):
                m.tube([(x, side * 0.8 * g, H + 0.4 * g), (x + 0.03, side * 0.98 * g, H - 0.1 * g), (x + 0.07, side * 0.85 * g, H - 0.5 * g)], [0.014, 0.016, 0.004], "soot", sides=4, shade=0.9)
        m.tube([(0.7 * L, 0, H + 0.02), (0.72 * L + self.spec.neck[0] * 0.45, 0, H + self.spec.neck[1] * 0.5), self.neck_b], [0.78 * g, 0.55 * g, 0.4 * g], s.coat, sides=8, bones=[{"body": 0.6, "neck": 0.4}, {"neck": 1}, {"neck": 1}])
        self.head(m)
        m.bone = "tail"
        self.tail(m)
        for side, sign in (("L", -1), ("R", 1)):
            self.leg(m, side, sign)
        m.bone = "body"
        self.dress(m, self)
        return m

    def head(self, m):
        s = self.spec
        nb, hb = self.neck_b, self.head_b
        r = 0.36 * s.girth + 0.02
        m.bone = "head"
        m.tube([nb, ((nb[0] + hb[0]) / 2, 0, (nb[2] + hb[2]) / 2), hb], [r, r * 0.8, r * 0.55], s.coat, sides=8)
        m.ball((hb[0] + 0.01, 0, hb[2] - 0.01), (r * 0.8, r * 0.62, r * 0.55), s.muzzle, detail=1, shade=0.95)
        for side in (-1, 1):
            m.ball((nb[0] + s.head * 0.38, side * r * 0.82, nb[2] + r * 0.28), (0.022, 0.014, 0.02), "soot", detail=0)
            m.ball((hb[0] + 0.03, side * r * 0.3, hb[2] + 0.005), (0.012, 0.012, 0.014), "soot", detail=0)
        m.bone = "jaw"
        m.box((hb[0] - s.head * 0.18, 0, hb[2] - 0.05), (s.head * 0.4, r * 0.8, 0.035), s.muzzle, bevel=0.01, shade=0.8)
        for side, sign in (("L", -1), ("R", 1)):
            m.bone = f"ear_{side}"
            e = s.ear
            base = (nb[0] + 0.06, sign * 0.07, nb[2] + 0.06)
            out, up = s.ear_out, s.ear_up
            m.tube([base, (base[0] - 0.03, sign * (0.07 + e * 0.6 * out), base[2] + e * up * 0.75), (base[0] - 0.05, sign * (0.07 + e * out), base[2] + e * up)], [0.03, 0.036, 0.012], s.coat, sides=5)

    def tail(self, m):
        s = self.spec
        L, H = s.half, s.high
        m.tube([(-L - 0.03, 0, H), (-L - 0.07, 0, H - 0.2), (-L - 0.09, 0, H - 0.42)], [0.04, 0.026, 0.016], s.coat, sides=5)

    def leg(self, m, side, sign):
        s = self.spec
        H, y = s.high, s.track
        thick = {"fore": (0.1, 0.05, 0.034), "hind": (0.12, 0.05, 0.034)}
        for upper, lower in (("fore", "wrist"), ("hind", "hock")):
            a, b = f"{upper}_{side}", f"{lower}_{side}"
            top, knee, paw = (self.fx, H - 0.05), self.knee[upper], self.paw[upper]
            if upper == "hind":
                top = (self.hx, H - 0.05)
            k = s.girth / 0.28
            radii = [thick[upper][0] * k, thick[upper][1] * k, thick[upper][2] * k]
            m.tube([(top[0], sign * y, top[1]), (knee[0], sign * y, knee[1]), (paw[0], sign * y, 0.08)], radii, s.coat, sides=6, shade=0.95, bones=[{a: 1}, {a: 0.4, b: 0.6}, {b: 1}])
            m.bone = b
            m.tube([(paw[0], sign * y, 0.09), (paw[0] + 0.012, sign * y, 0.02)], [thick[upper][2] * k * 1.15, thick[upper][2] * k * 1.05], "soot", sides=5)
        m.bone = "body"

    # -- the clips -------------------------------------------------------------------------------

    def idle(self, frame, frames=4):
        w = breath(frame, frames)
        p = Pose()
        p.turn("neck", y=-0.05 + 0.03 * w).turn("head", y=0.04 * w).turn("ear_R", y=0.12 * w).turn("ear_L", y=-0.1 * w).turn("tail", y=0.15 * w)
        p.swell("body", z=1 + 0.012 * w)
        return p

    def walk(self, frame, frames=24):
        a = cycle(frame, frames)
        p = quad.stride(self.build, CYCLES[self.spec.name], frame, frames)
        p.turn("neck", y=-0.08 + 0.06 * math.sin(a)).turn("head", y=0.06 - 0.04 * math.sin(a)).turn("tail", y=0.2 * math.sin(a))
        return p

    def run(self, frame, frames=None):
        frames = frames or self.spec.run_frames
        a = cycle(frame, frames)
        p = quad.stride(self.build, CYCLES[self.spec.name + "_run"], frame, frames, high=self.spec.run_lift)
        p.turn("neck", y=-0.3 + 0.05 * math.sin(2 * a)).turn("head", y=0.2).turn("ear_R", y=0.3).turn("ear_L", y=0.3).turn("tail", y=-0.4)
        return p

    def eat(self, frame, frames=6):
        a = cycle(frame, frames)
        p = Pose()
        p.turn("body", y=0.04).turn("neck", y=0.95 + 0.06 * math.sin(a)).turn("head", y=0.3).turn("jaw", y=0.3 * (0.5 + 0.5 * math.sin(2 * a)))
        p.turn("ear_R", y=0.1 * math.sin(a)).turn("ear_L", y=-0.12 * math.sin(a)).turn("tail", y=0.1)
        return p

    def die(self, frame, frames=5):
        return quad.lie(frame, frames)


# -- the four-legged kinds ------------------------------------------------------------------------


def halter(m, animal):
    """A rope halter: the mark of an animal that is handled."""
    nb, hb = animal.neck_b, animal.head_b
    m.bone = "head"
    m.tube([(nb[0] + 0.1, 0.1, nb[2] + 0.02), (hb[0] - 0.06, 0.08, hb[2] - 0.04), (hb[0] - 0.06, -0.08, hb[2] - 0.04), (nb[0] + 0.1, -0.1, nb[2] + 0.02)], 0.011, "leather_dark", sides=3)


def dress_sheep(m, animal):
    """r2-livestock: a fleece of tufts, greyed by the weather and matted with mud below, over a dark face."""
    s = animal.spec
    L, H, g = s.half, s.high, s.girth
    m.bone = "body"
    for i in range(6):
        x = -0.78 * L + 0.31 * L * i
        for side in (-1, 0, 1):
            lift = 0.55 if side == 0 else 0.2
            m.ball((x, side * 0.6 * g, H + lift * g), (0.4 * g, 0.38 * g, 0.36 * g), "linen", detail=1, shade=0.86 + 0.04 * (i % 2))
    m.ball((-0.1 * L, 0, H - 0.65 * g), (0.7 * L, 0.75 * g, 0.3 * g), "mud", detail=1, shade=0.85)
    nb = animal.neck_b
    m.bone = "neck"
    m.ball((nb[0] - 0.06, 0, nb[2] - 0.02), (0.13, 0.12, 0.12), "linen", detail=1, shade=0.82)
    m.bone = "head"
    m.ball((nb[0] + 0.04, 0, nb[2] + 0.08), (0.08, 0.07, 0.05), "linen", detail=1, shade=0.9)
    halter(m, animal)


def dress_pig(m, animal):
    """r2-livestock: a flat snout, bristles along the back and mud to the knees: kept in a yard, not a field."""
    s = animal.spec
    L, H, g = s.half, s.high, s.girth
    hb = animal.head_b
    m.bone = "head"
    m.tube([(hb[0] - 0.01, 0, hb[2] - 0.01), (hb[0] + 0.05, 0, hb[2] - 0.015)], [0.06, 0.056], s.muzzle, sides=8, shade=0.9)
    for side in (-1, 1):
        m.ball((hb[0] + 0.056, side * 0.022, hb[2] - 0.012), (0.008, 0.011, 0.013), "soot", detail=0)
    m.bone = "body"
    m.tube([(-0.6 * L, 0, H + 0.95 * g), (0.0, 0, H + 1.02 * g), (0.6 * L, 0, H + 0.95 * g)], [0.02, 0.026, 0.02], "bark", sides=4, shade=0.85)
    for x in (-0.55 * L, 0.45 * L):
        m.ball((x, 0, H - 0.78 * g), (0.26 * L, 0.92 * g, 0.22 * g), "mud", detail=1, shade=0.85)
    m.ball((0.15 * L, 0.9 * g, H + 0.15 * g), (0.22 * L, 0.2 * g, 0.18 * g), "mud", detail=1, shade=0.8)
    halter(m, animal)


def dress_mule(m, animal):
    s = animal.spec
    L, H, g = s.half, s.high, s.girth
    nb = animal.neck_b
    m.bone = "neck"
    m.tube([(0.75 * L, 0, H + 0.12 * g), (0.72 * L + s.neck[0] * 0.45, 0, H + s.neck[1] * 0.5 + 0.1), (nb[0], 0, nb[2] + 0.1)], [0.05, 0.04, 0.03], "soot", sides=4, shade=0.9)
    m.bone = "body"
    # A pack saddle, two sacks and the ropes that hold them.
    m.box((0.05 * L, 0, H + 0.86 * g), (0.7 * L, 0.7 * g, 0.07), "leather_dark", bevel=0.02)
    for side in (-1, 1):
        m.ball((0.05 * L, side * 1.15 * g, H + 0.1 * g), (0.34 * L, 0.3 * g, 0.5 * g), "linen", detail=1, shade=0.85)
        m.tube([(0.05 * L - 0.12, side * 0.4 * g, H + 0.9 * g), (0.05 * L - 0.1, side * 1.2 * g, H + 0.55 * g), (0.05 * L - 0.1, side * 0.95 * g, H - 0.55 * g)], 0.012, "leather", sides=3)
        m.ball((0.05 * L, side * 1.3 * g, H + 0.55 * g), (0.12 * L, 0.05, 0.05), "cloth_grey", detail=0)
    m.bone = "head"
    hb = animal.head_b
    m.tube([(nb[0] + 0.12, 0.09, nb[2] + 0.01), (hb[0] - 0.05, 0.075, hb[2] - 0.03), (hb[0] - 0.05, -0.075, hb[2] - 0.03), (nb[0] + 0.12, -0.09, nb[2] + 0.01)], 0.012, "leather", sides=3)
    m.ball((hb[0] - 0.05, 0.085, hb[2] - 0.03), (0.02, 0.012, 0.02), "iron_bright", detail=0)


def dress_hound(m, animal):
    s = animal.spec
    L, H, g = s.half, s.high, s.girth
    nb, hb = animal.neck_b, animal.head_b
    m.bone = "neck"
    # A collar of iron spikes against the beast, as on the village dog.
    for i in range(7):
        a = math.tau * i / 7
        at = np.array([nb[0] - 0.07, math.cos(a) * 0.09, nb[2] - 0.02 + math.sin(a) * 0.09])
        m.tube([at, at + (0, math.cos(a) * 0.04, math.sin(a) * 0.04)], [0.014, 0.003], "iron", sides=4)
    m.tube([(nb[0] - 0.07, 0.085, nb[2] - 0.03), (nb[0] - 0.07, 0, nb[2] - 0.11), (nb[0] - 0.07, -0.085, nb[2] - 0.03)], 0.014, "leather_dark", sides=4)
    m.bone = "body"
    m.tube([(-0.3 * L, 0, H + 0.82 * g), (0.1 * L, 0, H + 0.95 * g), (0.5 * L, 0, H + 0.85 * g)], [0.04, 0.045, 0.035], "weathered", sides=5, shade=0.8)
    m.tube([(-L * 0.3, 0.9 * g, H + 0.3 * g), (-L * 0.1, 0.95 * g, H - 0.2 * g)], [0.004, 0.012], "blood", sides=3)


def hound_tail(m, animal):
    s = animal.spec
    L, H = s.half, s.high
    m.tube([(-L - 0.03, 0, H), (-L - 0.12, 0, H + 0.12), (-L - 0.16, 0, H + 0.3)], [0.045, 0.035, 0.01], s.coat, sides=5)


# r2-livestock: the sheep and the pig, by config.gait's strides.
SHEEP = Spec("sheep", 1.2, 0.38, 0.5, 0.2, 0.09, (0.2, 0.14), 0.22, "linen", "weathered", "soot", 0.09, ear_up=0.1, ear_out=1.2)
PIG = Spec("pig", 1.1, 0.42, 0.42, 0.22, 0.1, (0.14, 0.03), 0.24, "skin_pale", "plaster", "skin_pale", 0.08, ear_up=0.45, ear_out=0.8, lift=0.1, run_lift=0.14)
MULE = Spec("pack_horse", 1.0, 0.68, 1.1, 0.27, 0.13, (0.46, 0.34), 0.52, "ash", "weathered", "plaster", 0.3, ear_up=1.0, ear_out=0.3)
HOUND = Spec("hound", 1.1, 0.4, 0.58, 0.15, 0.1, (0.26, 0.17), 0.36, "leather_dark", "weathered", "bone", 0.14, lift=0.1, run_lift=0.14)


class Hound(Animal):
    def tail(self, m):
        hound_tail(m, self)


class Pig(Animal):
    def tail(self, m):
        """A short curl, not the long switch of the rest."""
        s = self.spec
        L, H = s.half, s.high
        m.tube([(-L - 0.02, 0, H), (-L - 0.07, 0.03, H + 0.04), (-L - 0.06, -0.02, H + 0.08), (-L - 0.09, 0, H + 0.07)], [0.025, 0.02, 0.016, 0.01], s.coat, sides=5)


# -- the hen -----------------------------------------------------------------------------------------


class Hen:
    """A bird on two legs: wings are the 'fore' bones, so the shared fall works on it."""

    SCALE = 1.7
    STANCE = 0.4
    RUN_FRAMES = None
    LEG = {"top": (-0.01, 0.19), "knee": (0.015, 0.1), "foot": (-0.005, 0.015)}
    Y = 0.065

    def __init__(self):
        t, k, f, y = self.LEG["top"], self.LEG["knee"], self.LEG["foot"], self.Y
        self.BONES = mirrored([
            ("root", None, (0, 0, 0), (0, 0, 0.1)),
            ("body", "root", (-0.12, 0, 0.22), (0.1, 0, 0.25)),
            ("neck", "body", (0.1, 0, 0.26), (0.15, 0, 0.4)),
            ("head", "neck", (0.15, 0, 0.4), (0.22, 0, 0.42)),
            ("jaw", "head", (0.22, 0, 0.405), (0.265, 0, 0.4)),
            ("fore_R", "body", (-0.02, 0.1, 0.27), (-0.1, 0.12, 0.2)),
            ("wrist_R", "fore_R", (-0.1, 0.12, 0.2), (-0.17, 0.12, 0.17)),
            ("hind_R", "body", (t[0], y, t[1]), (k[0], y, k[1])),
            ("hock_R", "hind_R", (k[0], y, k[1]), (f[0], y, f[1])),
            ("tail", "body", (-0.13, 0, 0.25), (-0.22, 0, 0.32)),
        ])
        self.FEET = (("hock_R", (f[0], y, f[1]), "leg"),)
        self.CLIPS = (("idle", 4, 4, self.idle), ("walk", 24, 30, self.walk), ("eat", 6, 6, self.eat), ("die", 5, 8, self.die))

    def mesh(self):
        m = Mesh("hen", grain=0.05)
        m.bone = "body"
        m.tube([(-0.13, 0, 0.26), (-0.05, 0, 0.23), (0.05, 0, 0.23), (0.11, 0, 0.26)], [0.04, 0.085, 0.09, 0.055], "bark", sides=8)
        m.ball((0.0, 0, 0.17), (0.12, 0.07, 0.04), "plaster", shade=0.85)
        for i in range(4):
            x = -0.07 + 0.045 * i
            m.tube([(x, 0.085, 0.27), (x + 0.02, 0.095, 0.22), (x + 0.04, 0.07, 0.19)], [0.012, 0.014, 0.003], "oak_dark", sides=4, shade=0.9)
        m.bone = "neck"
        m.tube([(0.1, 0, 0.26), (0.13, 0, 0.33), (0.15, 0, 0.4)], [0.05, 0.034, 0.028], "oak", sides=6)
        m.bone = "head"
        m.ball((0.19, 0, 0.415), (0.045, 0.032, 0.036), "oak", detail=1)
        m.tube([(0.22, 0, 0.41), (0.265, 0, 0.402)], [0.016, 0.004], "brass", sides=4, shade=0.9)
        # The comb and the wattle are the one saturated mark on it.
        m.ball((0.185, 0, 0.455), (0.03, 0.008, 0.022), "blood", detail=0)
        m.ball((0.225, 0, 0.385), (0.01, 0.008, 0.02), "blood", detail=0)
        for s in (-1, 1):
            m.ball((0.2, s * 0.03, 0.422), (0.007, 0.007, 0.008), "soot", detail=0)
        m.bone = "jaw"
        m.tube([(0.22, 0, 0.4), (0.255, 0, 0.395)], [0.012, 0.004], "brass", sides=4, shade=0.85)
        for side, sign in (("L", -1), ("R", 1)):
            m.bone = f"fore_{side}"
            m.tube([(-0.02, sign * 0.1, 0.27), (-0.1, sign * 0.115, 0.2), (-0.17, sign * 0.12, 0.17)], [0.03, 0.04, 0.012], "oak_dark", sides=5, bones=[{f"fore_{side}": 1}, {f"fore_{side}": 0.4, f"wrist_{side}": 0.6}, {f"wrist_{side}": 1}])
            a, b = f"hind_{side}", f"hock_{side}"
            t, k, f = self.LEG["top"], self.LEG["knee"], self.LEG["foot"]
            y = sign * self.Y
            m.tube([(t[0], y, t[1] + 0.02), (k[0], y, k[1]), (f[0], y, f[1] + 0.015)], [0.03, 0.012, 0.01], "brass", sides=5, shade=0.8, bones=[{a: 1}, {a: 0.4, b: 0.6}, {b: 1}])
            m.bone = b
            for toe in (-0.025, 0.0, 0.03):
                m.tube([(f[0], y, f[1] + 0.012), (f[0] + 0.045, y + toe, 0.006)], [0.007, 0.004], "brass", sides=3, shade=0.8)
        m.bone = "tail"
        for i, lean in enumerate((-0.04, 0.0, 0.04)):
            m.tube([(-0.12, lean * 0.4, 0.26), (-0.19, lean, 0.31), (-0.23, lean * 1.4, 0.35)], [0.026, 0.02, 0.006], "oak_dark", sides=4, shade=0.9 + 0.05 * i)
        return m

    def idle(self, frame, frames=4):
        w = breath(frame, frames)
        p = Pose()
        p.turn("neck", y=-0.05 + 0.06 * w).turn("head", y=0.05 * w).turn("tail", y=0.1 * w)
        return p

    def walk(self, frame, frames=24):
        phase = frame / frames
        a = cycle(frame, frames)
        crouch = 0.01
        p = Pose(move=(0, 0, -crouch), planted=True)
        t, k, f = (np.array(self.LEG[n]) for n in ("top", "knee", "foot"))
        for side, offset in (("R", 0.0), ("L", 0.5)):
            x, lift = foot_path((phase + offset) % 1, CYCLES["hen"] * self.STANCE / self.SCALE, self.STANCE, 0.04)
            first, second = limb((t, k, f), f[0] - t[0] + x, t[1] - crouch - f[1] - lift, -1)
            p.turn(f"hind_{side}", y=first).turn(f"hock_{side}", y=second)
        p.turn("neck", y=-0.12 + 0.18 * math.sin(2 * a)).turn("head", y=0.1 - 0.12 * math.sin(2 * a)).turn("fore_R", x=0.1).turn("fore_L", x=-0.1)
        return p

    def eat(self, frame, frames=6):
        a = cycle(frame, frames)
        p = Pose()
        peck = max(0.0, math.sin(a))
        p.turn("body", y=0.3 * peck).turn("neck", y=0.5 + 0.5 * peck).turn("head", y=0.3).turn("jaw", y=0.4 * peck).turn("tail", y=0.2)
        return p

    def die(self, frame, frames=5):
        return quad.lie(frame, frames)


ANIMALS = {
    "sheep": Animal(SHEEP, lambda m, a: dress_sheep(m, a)),
    "pig": Pig(PIG, lambda m, a: dress_pig(m, a)),
    "pack_horse": Animal(MULE, lambda m, a: dress_mule(m, a)),
    "hound": Hound(HOUND, lambda m, a: dress_hound(m, a)),
    "hen": Hen(),
}
# Cell and anchor of each sheet, in logical pixels.
CELLS = {
    "sheep": ((152, 136), (76, 94)),
    "pig": ((160, 128), (80, 90)),
    "pack_horse": ((240, 216), (120, 150)),
    "hound": ((140, 120), (70, 82)),
    "hen": ((76, 72), (38, 50)),
}
