"""Key poses of every rig family's motions, drawn as storyboards before they are keyed.

A motion is ten drawings, frame 1 to 10, from rest to rest. Poses are written in
readable terms and converted to the clip format the builder keys (rig_poses):

  bone: (pitch, side, twist[, fwd, up])
    pitch  degrees, counter-clockwise in the side view (forward to the right, up up):
           a hanging arm swings forward/up, an upright spine leans BACK, a forward
           neck lifts the head
    side   degrees, the bone's tip toward +x (the figure's left, the .L side)
    twist  degrees around the bone itself (an upright spine: yaw)
    fwd    metres along the bone's local Z (on the root: forward)
    up     metres along the bone (on the root: up)

Frames left out between two keys are eased in; a bone a key leaves out is at rest.
Then every frame not listed in the motion's "air" is planted: the root moves up or
down until the lowest joint sits where it sits at rest, so feet neither sink nor float.
`existing` motions are the clips the builder makes today, sampled to ten drawings
(not planted: they are drawn as the builder keys them).
"""
import functools
import math
import pathlib

import rig_families as RF
import rig_poses as P
import rig_retarget as RT
import rig_strike as RS

FRAMES = 10


def _probe(family, bone, axis):
    """+1 when a positive rotation on `axis` (0 = x, 2 = z) turns the bone's tip the
    readable way: counter-clockwise in the side view for pitch, toward +x for side."""
    rest = P.joints(family)[bone]
    turn = [0, 0, 0, 0]
    turn[axis] = 10
    tip = P.joints(family, {bone: tuple(turn)})[bone][1]
    d = [tip[i] - rest[1][i] for i in range(3)]
    if axis == 2:
        return 1 if d[0] >= 0 else -1
    r = [rest[1][i] - rest[0][i] for i in range(3)]
    # side view: forward is -y, up is z
    cross = (-r[1]) * d[2] - r[2] * (-d[1])
    if abs(cross) < 1e-6:
        return 1 if d[2] >= 0 else -1
    return 1 if cross > 0 else -1


def _signs(family, bone):
    """(pitch, side) signs of a bone's readable turns. A prop bone the family's table lacks (a
    lobster's claw, a motion's "props") is keyed as written: about its own x and z."""
    if bone not in RF.bones(family):
        return (1, 1)
    return (_probe(family, bone, 0), _probe(family, bone, 2))


def raw(family, keys):
    """Readable keys {frame: {bone: (pitch, side, twist[, fwd, up])}} -> clip keys."""
    signs = {}
    out = {}
    for frame, pose in keys.items():
        out[frame] = {}
        for bone, value in pose.items():
            if bone not in signs:
                signs[bone] = _signs(family, bone)
            pitch, side, twist, *move = tuple(value) + (0.0,) * (5 - len(value))
            out[frame][bone] = (pitch * signs[bone][0], twist, side * signs[bone][1], *move)
    return out


def _frames(clip):
    """Clip keys on any frame range -> FRAMES poses, frame 1..FRAMES."""
    return dict(enumerate(P.strip(clip, FRAMES), start=1))


def lowest(family, pose):
    """Height of the lowest joint (the root itself is a ground anchor, not a body part)."""
    js = P.joints(family, pose)
    return min(min(h[2], t[2]) for bone, (h, t) in js.items() if bone != "root")


def plant(family, poses, air=()):
    """Raise or lower the root on every grounded frame so the lowest joint sits at its
    rest height; a positive authored root `up` (a hop) is added on top, a negative one
    would sink the feet and is not used. Flying families (rig_families.HOVER) are left
    as keyed: their lowest point is a wing tip or a tail, not a foot."""
    if family in RF.HOVER:
        return {frame: {bone: P.pad(v) for bone, v in pose.items()} for frame, pose in poses.items()}
    floor = lowest(family, {})
    out = {}
    for frame, pose in poses.items():
        pose = {bone: P.pad(v) for bone, v in pose.items()}
        if frame not in air:
            rx, ry, rz, lift, up = pose.get("root", (0, 0, 0, 0, 0))
            grounded = {**pose, "root": (rx, ry, rz, lift, 0.0)}
            pose["root"] = (rx, ry, rz, lift, floor - lowest(family, grounded) + max(up, 0.0))
        out[frame] = pose
    return out


# ---------------------------------------------------------------- shared pieces
REST = {}


def crouch(depth):
    """Biped knees bent by `depth` (0..1): thighs forward, shins back (plant lowers the body)."""
    return {"thigh.L": (35 * depth, 0, 0), "shin.L": (-60 * depth, 0, 0), "foot.L": (25 * depth, 0, 0),
            "thigh.R": (35 * depth, 0, 0), "shin.R": (-60 * depth, 0, 0), "foot.R": (25 * depth, 0, 0)}


def _with(*parts):
    pose = {}
    for part in parts:
        pose.update(part)
    return pose


# ---------------------------------------------------------------- biped
BIPED = {
    "overhead": {
        "kind": "attack", "impact": 6,
        "note": "two-handed chop: both arms up and back, body arches, then slams down and forward",
        "keys": {
            1: REST,
            3: _with(crouch(0.3), {"spine": (8, 0, 0), "head": (8, 0, 0),
                                   "arm.L": (150, 10, 0), "forearm.L": (20, 0, 0),
                                   "arm.R": (150, -10, 0), "forearm.R": (20, 0, 0)}),
            5: _with(crouch(0.2), {"spine": (12, 0, 0), "head": (12, 0, 0),
                                   "arm.L": (175, 8, 0), "forearm.L": (35, 0, 0),
                                   "arm.R": (175, -8, 0), "forearm.R": (35, 0, 0)}),
            6: _with(crouch(0.6), {"spine": (-18, 0, 0), "head": (-10, 0, 0),
                                   "arm.L": (55, 6, 0), "forearm.L": (10, 0, 0),
                                   "arm.R": (55, -6, 0), "forearm.R": (10, 0, 0)}),
            7: _with(crouch(0.6), {"spine": (-19, 0, 0), "head": (-10, 0, 0),
                                   "arm.L": (45, 6, 0), "forearm.L": (8, 0, 0),
                                   "arm.R": (45, -6, 0), "forearm.R": (8, 0, 0)}),
            10: REST,
        },
    },
    "sweep": {
        "kind": "attack", "impact": 6,
        "note": "horizontal swing: torso winds back, weapon arm out to the side, then whips it across the front",
        "keys": {
            1: REST,
            3: _with(crouch(0.2), {"spine": (0, 0, -40), "head": (0, 0, 25),
                                   "arm.R": (70, 0, 35), "forearm.R": (15, 0, 0), "arm.L": (35, 0, 0)}),
            6: _with(crouch(0.35), {"spine": (-10, 0, 40), "head": (0, 0, -25),
                                    "arm.R": (70, 0, -40), "forearm.R": (5, 0, 0), "arm.L": (-25, 0, 0)}),
            7: _with(crouch(0.35), {"spine": (-12, 0, 50), "head": (0, 0, -30),
                                    "arm.R": (70, 0, -55), "forearm.R": (5, 0, 0), "arm.L": (-25, 0, 0)}),
            10: REST,
        },
    },
    "bow": {
        "kind": "attack", "impact": 7,
        "note": "bow shot: bow arm straight forward, string hand draws back to the cheek, holds, releases with a snap",
        "keys": {
            1: REST,
            3: {"spine": (0, 0, -20), "head": (0, 0, 15),
                "arm.L": (88, 0, 0), "arm.R": (88, 0, 0), "forearm.R": (40, 0, 0)},
            5: {"spine": (4, 0, -30), "head": (0, 0, 25),
                "arm.L": (90, 0, 0), "arm.R": (95, -10, 0), "forearm.R": (150, 0, 0)},
            6: {"spine": (4, 0, -30), "head": (0, 0, 25),
                "arm.L": (90, 0, 0), "arm.R": (95, -10, 0), "forearm.R": (155, 0, 0)},
            7: {"spine": (6, 0, -30), "head": (0, 0, 25),
                "arm.L": (92, 0, 0), "arm.R": (110, -50, 0), "forearm.R": (60, 0, 0)},
            8: {"spine": (4, 0, -25), "head": (0, 0, 20),
                "arm.L": (85, 0, 0), "arm.R": (90, -45, 0), "forearm.R": (30, 0, 0)},
            10: REST,
        },
    },
    "cast_raise": {
        "kind": "spell", "impact": 6,
        "note": "spell gesture: gathers low, both arms sweep up overhead, chest open, head back, then settles",
        "keys": {
            1: REST,
            3: _with(crouch(0.3), {"spine": (-12, 0, 0), "head": (-10, 0, 0),
                                   "arm.L": (30, -10, 0), "forearm.L": (40, 0, 0),
                                   "arm.R": (30, 10, 0), "forearm.R": (40, 0, 0)}),
            6: {"spine": (10, 0, 0), "head": (20, 0, 0), "root": (0, 0, 0, 0, 0.08),
                "arm.L": (165, 25, 0), "forearm.L": (10, 0, 0),
                "arm.R": (165, -25, 0), "forearm.R": (10, 0, 0)},
            8: {"spine": (10, 0, 0), "head": (20, 0, 0), "root": (0, 0, 0, 0, 0.08),
                "arm.L": (165, 25, 0), "forearm.L": (10, 0, 0),
                "arm.R": (165, -25, 0), "forearm.R": (10, 0, 0)},
            10: REST,
        },
    },
    "warcry": {
        "kind": "spell", "impact": 6,
        "note": "war cry: crouches, then rises with arms flung wide, fists up, chest out and head thrown back",
        "keys": {
            1: REST,
            3: _with(crouch(0.4), {"spine": (-20, 0, 0), "head": (-10, 0, 0),
                                   "arm.L": (20, -15, 0), "forearm.L": (60, 0, 0),
                                   "arm.R": (20, 15, 0), "forearm.R": (60, 0, 0)}),
            6: {"spine": (14, 0, 0), "head": (28, 0, 0),
                "arm.L": (10, 85, 0), "forearm.L": (0, 70, 0),
                "arm.R": (10, -85, 0), "forearm.R": (0, -70, 0)},
            8: {"spine": (14, 0, 0), "head": (28, 0, 0),
                "arm.L": (10, 90, 0), "forearm.L": (0, 70, 0),
                "arm.R": (10, -90, 0), "forearm.R": (0, -70, 0)},
            10: REST,
        },
    },
    "aim_rifle": {
        "kind": "attack", "impact": 4,
        "note": "long rifle carried on the left forearm (hrif): the left arm folds so the barrel levels "
                "forward at chest height, the right hand steadies it, the shot rocks the torso back",
        # left-arm angles searched on hrif's own armature against the rifle's rest line (muzzle up and
        # left of the head): barrel 2 degrees off dead ahead, its middle in front of the chest. The
        # KayKit two-hand shot, made for a rifle in the right hand, swung this one out to the side
        "keys": {
            1: REST,
            3: {"spine": (4, 0, 0), "head": (-4, 0, 0),
                "arm.L": (100, 10, -15), "forearm.L": (-180, -60, -10),
                "arm.R": (-70, 25, 0), "forearm.R": (-50, 0, 0)},
            4: {"spine": (16, 0, 0), "head": (-10, 0, 0), "root": (0, 0, 0, -0.24),
                "arm.L": (118, 10, -15), "forearm.L": (-180, -60, -10),
                "arm.R": (-70, 25, 0), "forearm.R": (-50, 0, 0)},
            5: {"spine": (10, 0, 0), "head": (-8, 0, 0), "root": (0, 0, 0, -0.16),
                "arm.L": (108, 10, -15), "forearm.L": (-180, -60, -10),
                "arm.R": (-70, 25, 0), "forearm.R": (-50, 0, 0)},
            7: {"spine": (4, 0, 0), "head": (-4, 0, 0),
                "arm.L": (100, 10, -15), "forearm.L": (-180, -60, -10),
                "arm.R": (-70, 25, 0), "forearm.R": (-50, 0, 0)},
            10: REST,
        },
    },
    "spike_gore": {
        "kind": "attack", "impact": 4,
        "note": "helmet spike: gathers back with clawed arms braced forward-out, then pitches the torso boldly forward "
                "to drive the dorsal bone spike straight at the target",
        "keys": {
            1: REST,
            2: _with(crouch(0.5), {"spine": (14, 0, 0), "head": (12, 0, 0), "root": (0, 0, 0, -0.22),
                                   "arm.L": (32, 22, 0), "forearm.L": (20, 0, 0),
                                   "arm.R": (32, -22, 0), "forearm.R": (20, 0, 0)}),
            4: _with(crouch(0.45), {"spine": (-62, 0, 0), "head": (-24, 0, 0), "root": (0, 0, 0, 0.55),
                                    "arm.L": (56, 36, 0), "forearm.L": (18, 0, 0),
                                    "arm.R": (56, -36, 0), "forearm.R": (18, 0, 0)}),
            5: _with(crouch(0.45), {"spine": (-58, 0, 0), "head": (-22, 0, 0), "root": (0, 0, 0, 0.52),
                                    "arm.L": (52, 34, 0), "forearm.L": (16, 0, 0),
                                    "arm.R": (52, -34, 0), "forearm.R": (16, 0, 0)}),
            8: REST,
            10: REST,
        },
    },
    "ram": {
        "kind": "attack", "impact": 4,
        "note": "body ram: what the chest carries (a barrel hugged in both arms) is the weapon; the body rocks back, "
                "then drives it forward and down from the hips, and holds",
        "keys": {
            1: REST,
            2: _with(crouch(0.5), {"spine": (22, 0, 0), "head": (6, 0, 0), "root": (0, 0, 0, -0.30)}),
            4: _with(crouch(0.4), {"spine": (-58, 0, 0), "head": (30, 0, 0), "root": (0, 0, 0, 0.35)}),
            5: _with(crouch(0.4), {"spine": (-54, 0, 0), "head": (28, 0, 0), "root": (0, 0, 0, 0.32)}),
            7: REST,
            10: REST,
        },
    },
    "back_tube_fire": {
        "kind": "attack", "impact": 4,
        "note": "a tube on the back: bows from the hips until it levels over the head, the shot kicks the hips back",
        "keys": {
            1: REST,
            3: _with(crouch(0.3), {"spine": (-78, 0, 0), "head": (45, 0, 0), "arm.L": (25, 0, 0), "arm.R": (25, 0, 0)}),
            4: _with(crouch(0.5), {"spine": (-84, 0, 0), "head": (45, 0, 0), "arm.L": (25, 0, 0), "arm.R": (25, 0, 0),
                                   "root": (0, 0, 0, -0.12)}),
            6: _with(crouch(0.3), {"spine": (-70, 0, 0), "head": (40, 0, 0), "arm.L": (25, 0, 0), "arm.R": (25, 0, 0),
                                   "root": (0, 0, 0, -0.06)}),
            10: REST,
        },
    },
}


# ---------------------------------------------------------------- quadruped
def _quad_legs(front, hind):
    """Front legs (leg1/leg2) and hind legs (leg3/leg4) pitched together."""
    return {"leg1.upper": (front, 0, 0), "leg2.upper": (front, 0, 0),
            "leg3.upper": (hind, 0, 0), "leg4.upper": (hind, 0, 0)}


_HIND = ("leg3", "leg4")       # a quadruped's hind legs: their feet stay by the ring while the body reaches
_FOUR = ("leg",)


def _quad_crouch(front, hind):
    """Knees folded, 0..1 each: elbows back / hocks forward, so the body sinks."""
    legs = {}
    for leg, depth, sign in (("leg1", front, -1), ("leg2", front, -1), ("leg3", hind, 1), ("leg4", hind, 1)):
        legs[f"{leg}.upper"] = (sign * 35 * depth, 0, 0)
        legs[f"{leg}.lower"] = (-sign * 65 * depth, 0, 0)
    return legs


QUADRUPED = {
    "pounce": {
        "kind": "attack", "impact": 5, "air": (4,), "stay": _HIND,
        "note": "pounce: sinks on the haunches, springs forward with forelegs reaching and lands stretched out over "
                "hind feet that stay by the ring; held, then gathers back",
        "keys": {
            1: REST,
            2: _with(_quad_crouch(0.4, 0.9), {"root": (0, 0, 0, -0.14), "head": (-10, 0, 0),
                                              "tail.1": (-20, 0, 0)}),
            4: _with(_quad_legs(70, -55), {"root": (0, 0, 0, 0.50, 0.35), "spine.1": (10, 0, 0),
                                           "head": (15, 0, 0), "tail.1": (25, 0, 0),
                                           "leg1.lower": (-20, 0, 0), "leg2.lower": (-20, 0, 0)}),
            5: {"root": (0, 0, 0, 0.72), "spine.1": (-10, 0, 0), "head": (-22, 0, 0), "tail.1": (15, 0, 0),
                "leg1.upper": (40, 0, 0), "leg2.upper": (40, 0, 0)},
            8: {"root": (0, 0, 0, 0.68), "spine.1": (-12, 0, 0), "head": (-26, 0, 0),
                "leg1.upper": (34, 0, 0), "leg2.upper": (34, 0, 0)},
            10: REST,
        },
    },
    "ram": {
        "kind": "attack", "impact": 6,
        "note": "head-butt: lowers the head, rocks back, then drives forward off the hind legs",
        "keys": {
            1: REST,
            3: _with(_quad_crouch(0.3, 0.5), {"root": (0, 0, 0, -0.15), "head": (-35, 0, 0)}),
            6: _with(_quad_legs(20, -35), {"root": (0, 0, 0, 0.35, 0.0), "head": (-45, 0, 0),
                                           "spine.1": (-8, 0, 0), "tail.1": (25, 0, 0)}),
            7: _with(_quad_legs(20, -35), {"root": (0, 0, 0, 0.35, 0.0), "head": (-40, 0, 0),
                                           "spine.1": (-8, 0, 0), "tail.1": (25, 0, 0)}),
            10: REST,
        },
    },
    "rear_up": {
        "kind": "attack", "impact": 6,
        "note": "rear and stomp: rises on the hind legs, forelegs pawing high, crashes down on them",
        "keys": {
            1: REST,
            4: {"root": (40, 0, 0, -0.30, 0.10), "leg1.upper": (80, 0, 0), "leg1.lower": (-70, 0, 0),
                "leg2.upper": (60, 0, 0), "leg2.lower": (-80, 0, 0),
                "leg3.upper": (-40, 0, 0), "leg4.upper": (-40, 0, 0), "head": (-25, 0, 0)},
            5: {"root": (45, 0, 0, -0.30, 0.12), "leg1.upper": (60, 0, 0), "leg1.lower": (-90, 0, 0),
                "leg2.upper": (85, 0, 0), "leg2.lower": (-60, 0, 0),
                "leg3.upper": (-45, 0, 0), "leg4.upper": (-45, 0, 0), "head": (-30, 0, 0)},
            6: _with(_quad_legs(25, -10), {"root": (-5, 0, 0, 0.05), "head": (-20, 0, 0)}),
            10: REST,
        },
    },
    "roar": {
        "kind": "spell", "impact": 5,
        "note": "roar: plants the forelegs wide, rocks the chest down, stretches the neck out and up, holds",
        "keys": {
            1: REST,
            3: _with(_quad_legs(-10, 10), {"root": (0, 0, 0, -0.08), "head": (-20, 0, 0)}),
            5: {"root": (-8, 0, 0, 0), "leg1.upper": (20, 25, 0), "leg2.upper": (20, -25, 0),
                "head": (35, 0, 0), "tail.1": (30, 0, 0), "tail.2": (20, 0, 0)},
            8: {"root": (-8, 0, 0, 0), "leg1.upper": (20, 25, 0), "leg2.upper": (20, -25, 0),
                "head": (30, 0, 0), "tail.1": (30, 0, 0), "tail.2": (20, 0, 0)},
            10: REST,
        },
    },
}


# ---------------------------------------------------------------- spider
FRONT_PAIR = ("leg2", "leg3")          # the ring: leg1 left-front-side ... leg2/leg3 the front pair


def _spider_front(upper, lower):
    return {f"{leg}.upper": (upper, 0, 0) for leg in FRONT_PAIR} | {
        f"{leg}.lower": (lower, 0, 0) for leg in FRONT_PAIR}


def _fore(left, right=None):
    """World directions (x, forward is -y, up) of the front pair's upper and lower bones: `left` =
    (upper, lower) of the leg on +x, `right` the other's (mirrored from `left` when left out)."""
    def flip(d):
        return (-d[0], d[1], d[2])
    right = right or left
    return {"leg2.upper": left[0], "leg2.lower": left[1], "leg3.upper": flip(right[0]), "leg3.lower": flip(right[1])}


_FORE_UP = ((0.25, -0.45, 0.85), (0.10, -0.80, 0.60))       # a front leg cocked high over the head
_FORE_OUT = ((0.20, -1.00, 0.10), (0.05, -1.00, -0.45))     # and thrust straight ahead, claw down
_SPIDER_REAR = ("leg5", "leg6", "leg7", "leg8")
_SPIDER_STAND = ("leg1", "leg4") + _SPIDER_REAR             # every leg but the front pair

_FORE_WIDE = ((0.80, -0.35, 0.50), (0.70, -0.60, 0.40))     # a front leg cocked out to its own side
_FORE_RAKED = ((0.10, -0.95, 0.20), (-0.60, -0.75, -0.25))  # and raked across the front, past the middle

SPIDER = {
    # the bite is the lunge; this one stays on the ring and reads by what crosses the front: the claws rake
    # from the sides across the target in turn and the body swings into each rake
    "scratch": {
        "kind": "attack", "impact": 5, "stay": _SPIDER_STAND,
        "note": "scratch: both front legs cocked out wide, then the left rakes across the front as the body swings "
                "into it, the right rakes back across a beat later; claws held crossed on the target, then back",
        "aims": {3: _fore(_FORE_WIDE), 5: _fore(_FORE_RAKED, _FORE_WIDE), 6: _fore(_FORE_WIDE, _FORE_RAKED),
                 7: _fore(_FORE_RAKED), 8: _fore(_FORE_RAKED)},
        "keys": {
            1: REST,
            3: {"body": (8, 0, 0), "root": (0, 0, 0, -0.10)},
            5: {"body": (-4, 0, 0), "head": (-8, 0, 0), "root": (0, 0, -16, 0.14)},
            6: {"body": (-4, 0, 0), "head": (-8, 0, 0), "root": (0, 0, 16, 0.14)},
            7: {"body": (-6, 0, 0), "head": (-10, 0, 0), "root": (0, 0, 0, 0.16)},
            8: {"body": (-6, 0, 0), "head": (-10, 0, 0), "root": (0, 0, 0, 0.14)},
            10: REST,
        },
    },
    "spit": {
        "kind": "attack", "impact": 6,
        "note": "spit: front rises, head draws back, abdomen pumps, then the head snaps forward and spits",
        "keys": {
            1: REST,
            3: {"body": (25, 0, 0), "head": (40, 0, 0), "abdomen": (30, 0, 0), "root": (0, 0, 0, -0.08)},
            5: {"body": (30, 0, 0), "head": (50, 0, 0), "abdomen": (-25, 0, 0), "root": (0, 0, 0, -0.10)},
            6: {"body": (-10, 0, 0), "head": (-45, 0, 0), "abdomen": (20, 0, 0), "root": (0, 0, 0, 0.12)},
            7: {"body": (-10, 0, 0), "head": (-40, 0, 0), "abdomen": (15, 0, 0), "root": (0, 0, 0, 0.12)},
            10: REST,
        },
    },
    "pounce": {
        "kind": "attack", "impact": 5, "air": (4,), "stay": _SPIDER_REAR,
        "note": "pounce: body drops low, springs forward with the front pair raised and lands stretched out, front "
                "claws thrust ahead, rear feet still by the ring; held, then back",
        "aims": {5: _fore(_FORE_OUT), 8: _fore(_FORE_OUT)},
        "keys": {
            1: REST,
            2: {"root": (0, 0, 0, -0.10), "body": (-8, 0, 0), "head": (-5, 0, 0)},
            4: _with(_spider_front(70, 40), {"root": (0, 0, 0, 0.42, 0.40), "body": (15, 0, 0),
                                             "abdomen": (-15, 0, 0)}),
            5: {"root": (0, 0, 0, 0.60), "body": (-8, 0, 0), "head": (-20, 0, 0)},
            8: {"root": (0, 0, 0, 0.56), "body": (-8, 0, 0), "head": (-20, 0, 0)},
            10: REST,
        },
    },
    "sting": {
        "kind": "attack", "impact": 6,
        "note": "sting: front rises, abdomen curls up and over, then jabs down and forward",
        "keys": {
            1: REST,
            3: {"body": (15, 0, 0), "abdomen": (-60, 0, 0), "head": (-5, 0, 0)},
            5: {"body": (20, 0, 0), "abdomen": (-120, 0, 0), "head": (-5, 0, 0)},
            6: {"body": (-8, 0, 0), "abdomen": (-185, 0, 0), "head": (-10, 0, 0),
                "root": (0, 0, 0, 0.1)},
            7: {"body": (-8, 0, 0), "abdomen": (-185, 0, 0), "head": (-10, 0, 0),
                "root": (0, 0, 0, 0.1)},
            10: REST,
        },
    },
    "rear_up": {
        "kind": "spell", "impact": 5,
        "note": "threat display: rears the front half up, front two pairs spread high and wide, holds",
        "keys": {
            1: REST,
            3: {"body": (15, 0, 0), "head": (5, 0, 0)},
            5: {"body": (35, 0, 0), "head": (10, 0, 0),
                "leg2.upper": (40, 25, 0), "leg3.upper": (40, -25, 0),
                "leg1.upper": (30, 20, 0), "leg4.upper": (30, -20, 0), "abdomen": (15, 0, 0)},
            8: {"body": (35, 0, 0), "head": (10, 0, 0),
                "leg2.upper": (45, 25, 0), "leg3.upper": (45, -25, 0),
                "leg1.upper": (30, 20, 0), "leg4.upper": (30, -20, 0), "abdomen": (15, 0, 0)},
            10: REST,
        },
    },
}

# ---------------------------------------------------------------- machines and odd bodies
def _scaled(pose, share):
    return {bone: tuple(c * share for c in value) for bone, value in pose.items()}


def _kick(shot, wind=None):
    """The drawings of a shot from its peak pose: a one-drawing wind-up (the barrel lowers, the body
    gathers), the kick in the next drawing, then it settles through one small overshoot. A slow
    return reads as a lean at unit size; the snap and the bounce read as a shot."""
    return {1: REST, 2: wind or REST, 3: shot, 4: _scaled(shot, 0.4), 5: _scaled(shot, -0.18), 7: REST, 10: REST}


def _thrown(shot, wind):
    """The drawings of a body that is its own weapon (a pod, a shard): gathered back for one drawing, thrown at
    the target, HELD out there for a second drawing (the game camera needs the reach to stay), then one bounce
    back. Use with "impact": 3."""
    return {1: REST, 2: wind, 3: shot, 4: _scaled(shot, 0.92), 5: _scaled(shot, 0.3), 6: _scaled(shot, -0.15),
            8: REST, 10: REST}


def _recoil(extra_hit=None, extra_wind=None):
    """A gun's kick: the turret/barrel snaps up, the body hops and is shoved back, then bounces to rest."""
    shot = {"head": (28, 0, 0), "root": (0, 0, 0, -0.28, 0.05), **(extra_hit or {})}
    return {"kind": "attack", "impact": 3,
            "note": "fires: barrel dips, then kicks up as the whole body hops back, one bounce forward and settles",
            "keys": _kick(shot, {"head": (-8, 0, 0), **(extra_wind or {})})}


def _brace(note, hold):
    return {"kind": "spell", "impact": 5, "note": note, "keys": {1: REST, 5: hold, 8: hold, 10: REST}}


_ROCK = ({"hull": (18, 0, 0)}, {"hull": (-4, 0, 0)})      # a shot's hull: the nose dips, then is thrown up
VEHICLE = {"recoil": _recoil(*_ROCK),
           "fire": {"kind": "attack", "impact": 3,
                    "note": "one-piece launcher (no turret bone): the whole cart bucks nose-up off its front wheels",
                    "keys": _kick({"hull": (28, 0, 0), "root": (0, 0, 0, -0.28, 0.10)}, {"hull": (-6, 0, 0)})},
           "brace": _brace("deploys: turret rises and holds, the hull rocks back", {"head": (18, 0, 0),
                                                                                     "hull": (3, 0, 0)}),
           # a catapult (o001): its throwing arm is the spec's own prop bone "arm" (on the hull, pointing ahead from
           # the axle; the arm itself lies back from it), so a NEGATIVE turn about its x whips the cup up and over to
           # the stop bar; the cart bucks, then the winch lowers the arm again. A prop bone, not the head: the family's
           # head swung that far would dip under the wheels and the plant would lift the whole cart
           "lob": {"kind": "attack", "impact": 3, "props": ("arm",),
                   "note": "catapult: the arm dips, whips up and over to its stop bar as the cart bucks, then is winched back down",
                   "keys": {1: REST, 2: {"arm": (6, 0, 0), "hull": (2, 0, 0)},
                            3: {"arm": (-118, 0, 0), "hull": (-7, 0, 0), "root": (0, 0, 0, -0.06, 0.04)},
                            4: {"arm": (-112, 0, 0), "hull": (4, 0, 0)}, 5: {"arm": (-104, 0, 0)},
                            7: {"arm": (-60, 0, 0)}, 9: {"arm": (-12, 0, 0)}, 10: REST}}}
def _arms(pitch):
    return {"arm.L": (pitch, 0, 0), "arm.R": (pitch, 0, 0)}


# the arms of the tracked units that slam hang at the sides (h06U, n01T): overhead is a long way up, and
# the blow must stop out in front, not back at the hip where the arms rest
TRACKED = {"recoil": _recoil(*_ROCK),
           "arm_slam": {"kind": "attack", "impact": 5,
                        "note": "tool arms swing up overhead, the body leans back, then both slam down in front",
                        "keys": {1: REST, 3: _with(_arms(150), {"hull": (10, 0, 0), "root": (0, 0, 0, -0.05)}),
                                 4: _with(_arms(165), {"hull": (12, 0, 0), "root": (0, 0, 0, -0.05)}),
                                 5: _with(_arms(62), {"hull": (-16, 0, 0), "root": (0, 0, 0, 0.10)}),
                                 6: _with(_arms(55), {"hull": (-14, 0, 0), "root": (0, 0, 0, 0.10)}), 10: REST}},
           "brace": _brace("deploys: turret rises and holds, the hull rocks back", {"head": (18, 0, 0),
                                                                                     "hull": (3, 0, 0)})}
def _burst(beat):
    """A strafing pass's drawing `beat` (0..4): the nose down at the target and the craft thrown at it on the even
    beats, kicked back by its guns on the odd ones. The game camera looks down on it, so the rattle is travel along
    the ground: the airframe jolts fore and aft, the guns (gondola) slide back in their mounts, the nose shakes
    side to side and the rotor (prop) is spun on."""
    fire = beat % 2 == 0
    return {"hull": (-26 if fire else -14, 6 if fire else -6, 0), "gondola": (14, 0, 0, 0, 0.0 if fire else -0.30),
            "prop": (0, 80.0 * (beat + 1), 0), "root": (0, 0, 0, 0.95 if fire else 0.15, -0.12)}


AIRCRAFT = {"strafe": {"kind": "attack", "impact": 3,
                       "note": "strafing run: the nose swings down at the target, three bursts throw the craft at it and "
                               "kick it back along the ground, guns sliding in their mounts, then it pulls up",
                       "keys": {1: REST, 2: {"hull": (8, 0, 0), "root": (0, 0, 0, -0.20, 0.05)},
                                **{3 + i: _burst(i) for i in range(5)},
                                8: {"hull": (10, 0, 0), "gondola": (-6, 0, 0), "prop": (0, 560, 0),
                                    "root": (0, 0, 0, -0.06, 0.08)},
                                9: {"prop": (0, 720, 0)},      # two whole turns: the rest pose again
                                10: REST}},
            "bomb": {"kind": "attack", "impact": 6,
                     "note": "bomb drop: gondola swings back, then forward to release, the craft bobs up",
                     "keys": {1: REST, 4: {"gondola": (-25, 0, 0)}, 6: {"gondola": (25, 0, 0), "hull": (-4, 0, 0)},
                              7: {"gondola": (15, 0, 0), "root": (0, 0, 0, 0, 0.08)}, 10: REST}},
            "turn": {"kind": "spell", "impact": 5, "note": "banks and turns, rudder hard over",
                     "keys": {1: REST, 5: {"hull": (0, 0, 20), "rudder": (0, 30, 0)},
                              8: {"hull": (0, 0, 20), "rudder": (0, 30, 0)}, 10: REST}}}
CREW = {"fire": {"kind": "attack", "impact": 3,
                 "note": "fires: barrel kicks up, cradle jolts back on the crew's legs, then settles",
                 "keys": {1: REST, 2: {"barrel": (-4, 0, 0)},
                          3: {"barrel": (22, 0, 0), "cradle": (6, 0, 0), "root": (0, 0, 0, -0.10)},
                          5: {"barrel": (10, 0, 0), "cradle": (3, 0, 0), "root": (0, 0, 0, -0.05)}, 10: REST}},
        "reload": {"kind": "spell", "impact": 5, "note": "reload: barrel tips down, the crew crouches, back up",
                   "keys": {1: REST, 4: {"barrel": (-25, 0, 0), "thigh.L": (25, 0, 0), "thigh.R": (25, 0, 0),
                                         "shin.L": (-40, 0, 0), "shin.R": (-40, 0, 0)},
                            7: {"barrel": (-20, 0, 0)}, 10: REST}}}
_TENDRILS = ("tendril1", "tendril2", "tendril3")
def _whip(body, stalk, tendril, reach=0.0):
    """A pod's lash drawing: the body leant `body` degrees back, each stalk bone `stalk` more (a stalk is the
    whip: its tip travels the farthest along the ground), the tendrils' first bones `tendril` forward."""
    return {"body": (body, 0, 0), "stalk.1": (stalk, 0, 0), "stalk.2": (stalk, 0, 0), "root": (0, 0, 0, reach),
            **{f"{t}.1": (tendril, 0, 0) for t in _TENDRILS}, **{f"{t}.2": (0.6 * tendril, 0, 0) for t in _TENDRILS}}


POD = {"lash": {"kind": "attack", "impact": 6,
                "note": "lash: the body and stalk bend back with the tendrils coiled, then the whole stalk whips down "
                        "at the target along the ground, tendrils thrown forward after it; held, then back",
                "keys": {1: REST, 4: _whip(14, 26, -40, -0.08), 6: _whip(-26, -34, 70, 0.22),
                         7: _whip(-24, -32, 55, 0.20), 8: _whip(-22, -28, 45, 0.18), 10: REST}},
       # the bud on the stalk is the emitter: the base stays planted on its tendrils (thrown whole, the pod toppled 45-70
       # degrees, its tendrils left the ground and the bud pointed at the sky as the bolt left); the body and stalk gather
       # back clearly, then surge forward aimed at the target and hold before a crisp recoil
       "pulse": {"kind": "attack", "impact": 5,
                 "note": "pulse: the body and bud gather back over planted tendrils, then surge forward at the target; "
                         "held, crisp recoil, settles",
                 "keys": {1: REST,
                          2: {"body": (12, 0, 0), "root": (0, 0, 0, -0.04), "stalk.1": (26, 0, 0), "stalk.2": (22, 0, 0)},
                          3: {"body": (16, 0, 0), "root": (0, 0, 0, -0.06), "stalk.1": (34, 0, 0), "stalk.2": (28, 0, 0)},
                          5: {"body": (-18, 0, 0), "root": (0, 0, 0, 0.08), "stalk.1": (-52, 0, 0), "stalk.2": (-38, 0, 0)},
                          7: {"body": (-16, 0, 0), "root": (0, 0, 0, 0.07), "stalk.1": (-46, 0, 0), "stalk.2": (-34, 0, 0)},
                          8: {"body": (6, 0, 0), "root": (0, 0, 0, -0.02), "stalk.1": (10, 0, 0), "stalk.2": (8, 0, 0)},
                          10: REST}}}


def _reach(wound, struck, held=None):
    """The drawings of a strike that reads from the game camera, which looks down on the units: a short
    pull-back, the strike out along the ground on drawing 5 (the contact), held to drawing 8 (ten
    frames of the clip, 0.4 s), back to rest on 10. Use with "impact": 5."""
    return {1: REST, 3: wound, 5: struck, 8: held or struck, 10: REST}


def _swept(upper=(0.55, 0.75, 0.25), lower=(0.30, 0.93, 0.0)):
    """World directions of both wings swept back along the body (x out, +y is back): seen from above,
    the wings open the silhouette so the head thrown forward is clear of them."""
    return {f"wing{n}.{part}": (side * d[0], d[1], d[2])
            for n, side in ((1, 1), (2, -1)) for part, d in (("upper", upper), ("lower", lower))}


def _spit(body, surge, stay=(), swept=None):
    """A ranged head attack for beasts without one in their references: the head rears as the body is
    drawn back, then head and body are thrown `surge` metres forward along the ground (over the feet
    of `stay`, wings swept back where it has them) and held."""
    return {"kind": "attack", "impact": 5, "stay": stay,
            "note": "spit: the body draws back and the head rears, then both are thrown forward along the ground; held",
            "aims": {5: swept, 8: swept} if swept else {},
            "keys": _reach({body: (18, 0, 0), "head": (40, 0, 0), "root": (0, 0, 0, -0.4 * surge)},
                           {body: (-10, 0, 0), "head": (-20, 0, 0), "root": (0, 0, 0, surge)},
                           {body: (-8, 0, 0), "head": (-16, 0, 0), "root": (0, 0, 0, 0.92 * surge)})}


# a four-legged spitter's head is what reads from above: it is cocked back and to one side, snapped out straight with
# the neck stretched (the head slides out along its bone) as the body darts under it, and the body is thrown BACK by
# the shot before it settles; a lunge that is held (quill_volley, a bite) is a different read
QUADRUPED["spit"] = {
    "kind": "attack", "impact": 5, "stay": _FOUR,
    "note": "spit: the body draws back, the head reared and cocked to one side, then the head snaps out straight at the "
            "target, neck stretched, the body darting under it; the shot throws the body back, then it settles",
    "keys": {1: REST,
             3: {"spine.2": (14, 0, 0), "head": (30, 36, 0, 0, -0.04), "root": (0, 0, 0, -0.30)},
             5: {"spine.2": (-8, 0, 0), "head": (-14, 0, 0, 0, 0.09), "root": (0, 0, 0, 0.62)},
             6: {"spine.2": (-6, 0, 0), "head": (-10, -8, 0, 0, 0.07), "root": (0, 0, 0, 0.56)},
             7: {"head": (10, 0, 0), "root": (0, 0, 0, -0.12)},
             9: REST, 10: REST}}
QUADRUPED["quill_volley"] = {
    "kind": "attack", "impact": 5, "stay": _FOUR,
    "note": "back quills: rocks back on the haunches, then drives forward over planted feet with the front down and "
            "the rump up so the quills tip over the head and fly; held, then settles",
    "keys": _reach({"root": (10, 0, 0, -0.18), "head": (20, 0, 0), "spine.1": (-6, 0, 0)},
                   {"root": (-10, 0, 0, 0.42), "head": (-16, 0, 0), "spine.1": (-8, 0, 0)},
                   {"root": (-9, 0, 0, 0.39), "head": (-14, 0, 0), "spine.1": (-7, 0, 0)})}
QUADRUPED["tail_shot"] = {
    "kind": "attack", "impact": 5, "stay": _FOUR,
    "note": "tail gun: the raised tail curls back as the body leans in, whips forward over the back and fires; the shot "
            "throws the body back onto its hind legs (a spit darts forward: this one recoils), one bounce and settles",
    "keys": {1: REST,
             3: {"tail.1": (24, 0, 0), "tail.2": (10, 0, 0), "root": (-6, 0, 0, 0.14), "head": (-10, 0, 0)},
             5: {"tail.1": (-58, 0, 0), "tail.2": (-34, 0, 0), "root": (-4, 0, 0, 0.16), "head": (-14, 0, 0)},
             6: {"tail.1": (-40, 0, 0), "tail.2": (-20, 0, 0), "root": (12, 0, 0, -0.36), "head": (10, 0, 0)},
             7: {"tail.1": (-44, 0, 0), "tail.2": (-24, 0, 0), "root": (8, 0, 0, -0.26), "head": (6, 0, 0)},
             8: {"tail.1": (-16, 0, 0), "tail.2": (-8, 0, 0), "root": (0, 0, 0, 0.05)},
             10: REST}}
# the head is what spits: coils back in an S without tipping the snout skyward or sliding the head off spine.1, then
# whips forward along the ground with wings swept cleanly back, held and recoiled
WYRM = {"spit": {"kind": "attack", "impact": 5, "stay": (),
                 "note": "spit: coils back in an S with wings flared, then whips forward along the ground, wings "
                         "swept back; held, recoils, settles",
                 "aims": {5: _swept(), 7: _swept(), 8: _swept()},
                 "keys": {1: REST,
                          3: {"spine.1": (12, 0, 0), "spine.2": (-16, 22, 0), "spine.3": (10, -26, 0),
                              "spine.4": (6, 18, 0), "head": (-10, 0, 0), "root": (6, 0, 0, -0.30, 0.16)},
                          5: {"spine.1": (-16, 0, 0), "spine.2": (10, -10, 0), "spine.3": (-6, 12, 0),
                              "head": (-14, 0, 0), "root": (-10, 0, 0, 1.05, 0.04)},
                          7: {"spine.1": (-14, 0, 0), "spine.2": (8, -8, 0), "spine.3": (-4, 10, 0),
                              "head": (-12, 0, 0), "root": (-8, 0, 0, 0.95, 0.04)},
                          8: {"spine.1": (6, 0, 0), "head": (-2, 0, 0), "root": (4, 0, 0, -0.16, 0.06)},
                          10: REST}}}
_RAY_SWEPT = _swept((0.50, 0.80, 0.10), (0.30, 0.95, 0.0))
RAY = {"spit": {"kind": "attack", "impact": 5, "aims": {5: _RAY_SWEPT, 8: _RAY_SWEPT},
                "note": "spit: the front pitches up as it drifts back, then it darts forward flat with the wings "
                        "swept back as the bolt leaves, the tail lashing; held, then back",
                "keys": _reach({"body": (30, 0, 0), "tail.1": (-25, 0, 0), "root": (0, 0, 0, -0.20, 0.06)},
                               {"body": (-14, 0, 0), "tail.1": (40, 0, 0), "tail.2": (25, 0, 0), "root": (0, 0, 0, 0.60)},
                               {"body": (-12, 0, 0), "tail.1": (32, 0, 0), "tail.2": (22, 0, 0), "root": (0, 0, 0, 0.55)})}}
_CLAWS = ("claw.L", "claw.R")       # a lobster's (n00W): prop bones of its spec, not in the crawler table


def _claws(lift, spread):
    """Both claws lifted `lift` degrees and opened `spread` degrees outward (negative: shut across the front)."""
    return {"claw.L": (lift, spread, 0), "claw.R": (lift, -spread, 0)}


_CRAWLER_REAR = ("leg3", "leg4")
CRAWLER = {"spit": _spit("body", 0.30, _CRAWLER_REAR),
           # the gun rides the head bone: it slides back along itself and the whole body is shoved back and HELD there
           # a drawing (a one-drawing kick of a body this small is lost from the game camera)
           "shoot": {"kind": "attack", "impact": 3,
                     "note": "fires: leans in behind the gun, then the gun kicks up and back and the body is thrown "
                             "back along the ground, held a beat, one bounce forward and settles",
                     "keys": {1: REST, 2: {"head": (-8, 0, 0), "body": (-6, 0, 0), "root": (0, 0, 0, 0.12)},
                              3: {"head": (24, 0, 0, 0, -0.16), "body": (10, 0, 0), "root": (0, 0, 0, -0.40, 0.04)},
                              4: {"head": (14, 0, 0, 0, -0.10), "body": (8, 0, 0), "root": (0, 0, 0, -0.36)},
                              5: {"head": (4, 0, 0, 0, -0.02), "root": (0, 0, 0, -0.12)},
                              6: {"head": (-4, 0, 0), "root": (0, 0, 0, 0.06)}, 8: REST, 10: REST}},
           # the claws open wide as it draws in, snap shut ahead on the target, open and snap again (one rear-up with
           # the claws over its back read as a recoil, not a pinch)
           "pinch": {"kind": "attack", "impact": 5, "props": _CLAWS, "stay": _CRAWLER_REAR,
                     "note": "pinch: draws in with both claws opened wide ahead, lunges over planted rear feet and snaps "
                             "them shut across the front, opens and snaps once more; then back",
                     "keys": {1: REST, 2: _with(_claws(8, 45), {"body": (4, 0, 0), "root": (0, 0, 0, -0.10)}),
                              3: _with(_claws(10, 50), {"body": (4, 0, 0), "root": (0, 0, 0, -0.12)}),
                              5: _with(_claws(-4, -24), {"body": (-6, 0, 0), "root": (0, 0, 0, 0.40)}),
                              6: _with(_claws(0, 18), {"body": (-5, 0, 0), "root": (0, 0, 0, 0.38)}),
                              7: _with(_claws(-4, -24), {"body": (-6, 0, 0), "root": (0, 0, 0, 0.38)}),
                              8: _with(_claws(-3, -20), {"body": (-4, 0, 0), "root": (0, 0, 0, 0.36)}),
                              9: _with(_claws(2, 6), {"root": (0, 0, 0, 0.06)}), 10: REST}}}
# the carriage (spine.1 carries every other piece) rocks on its wheels, the front piece kicks on top of that
SLED = {"fire": {**_recoil({"spine.1": (10, 0, 0), "spine.4": (4, 0, 0)}, {"spine.1": (-3, 0, 0)}),
                 "note": "fires: the carriage rocks back on its wheels, the front kicks up, one bounce forward"}}


def _hull_rock(lean, barrels):
    """A walker's one-piece hull leaning back `lean` degrees about the hips: the thighs turn the other
    way, so the legs stay planted under it and nothing bends at the waist."""
    return {"pelvis": (lean, 0, 0), "thigh.L": (-lean, 0, 0), "thigh.R": (-lean, 0, 0),
            **{bone: (turn, 0, 0) for bone, turn in barrels.items()}}


_LEVEL = -36        # degrees a walker's raised barrels drop to point at a target on the ground


def _levelled(shove, fired=None):
    """A walker's quick-fire drawing: the hull leant in with both barrels dropped at the target, the whole machine
    `shove` metres along the ground (negative: thrown back by the shot), the barrel `fired` slid back in its mount."""
    pose = _hull_rock(-6 if fired is None else 5, {"barrel.L": _LEVEL, "barrel.R": _LEVEL})
    if fired:
        pose[fired] = (_LEVEL + 6, 0, 0, 0, -0.30)
    return {**pose, "root": (0, 0, 0, shove)}


WALKER = {"shoot": {"kind": "attack", "impact": 3,
                    "note": "main guns: the hull dips to aim, both barrels kick and the whole hull is thrown back "
                            "on planted legs, one bounce forward",
                    "keys": _kick(_hull_rock(22, {"barrel.L": 10, "barrel.R": 10}),
                                  _hull_rock(-8, {"barrel.L": -5, "barrel.R": -5}))},
          "fire": {"kind": "attack", "impact": 3,
                   "note": "quick pair, levelled: both barrels drop at the target, the left fires and slides back in "
                           "its mount as the hull is shoved back along the ground, then the right; settles",
                   "keys": {1: REST, 2: _levelled(0.08), 3: _levelled(-0.34, "barrel.L"), 4: _levelled(-0.06),
                            5: _levelled(-0.36, "barrel.R"), 6: _levelled(-0.06),
                            7: _with(_hull_rock(-3, {"barrel.L": -16, "barrel.R": -16}), {"root": (0, 0, 0, 0.04)}),
                            9: REST, 10: REST}}}
SHARD = {"pulse": {"kind": "attack", "impact": 3,
                   "note": "pulse: the shard tips back, is thrown at the target top first and held there, one bounce back",
                   "keys": _thrown({"body": (-36, 0, 0), "root": (0, 0, 0, 0.50, 0.10), "tail.1": (30, 0, 0)},
                                   {"body": (18, 0, 0), "root": (0, 0, 0, -0.16), "tail.1": (-15, 0, 0)})}}


def _push(lean, reach, bend, spread=0):
    """A limbless caster's push: the column leans `lean` degrees back, both arms `reach` degrees up
    in front and `spread` degrees open to the sides, elbows bent `bend`; the head stays level."""
    return {"base": (0.5 * lean, 0, 0), "spine": (0.5 * lean, 0, 0), "head": (-0.6 * lean, 0, 0),
            "arm.L": (reach, spread, 0), "arm.R": (reach, -spread, 0),
            "forearm.L": (bend, 0, 0), "forearm.R": (bend, 0, 0)}


WRAITH = {"pulse": {"kind": "attack", "impact": 5,
                    "note": "wail/surge: draws back with arms gathered out to the sides, then lunges forward with "
                            "head thrust out and both arms flung wide open; held, then smoothly back",
                    "keys": {1: REST,
                             3: _with(_push(18, 12, 22, 26), {"root": (0, 0, 0, -0.14)}),
                             5: _with(_push(-24, 64, -10, 40), {"root": (0, 0, 0, 0.30)}),
                             7: _with(_push(-20, 58, -8, 36), {"root": (0, 0, 0, 0.26)}),
                             9: _with(_push(4, 6, 4, 6), {"root": (0, 0, 0, -0.02)}),
                             10: REST}}}

_NECKS = [f"neck{n}" for n in (1, 2, 3)]
HYDRA = {"roar": {"kind": "spell", "impact": 5,
                  "note": "roar: the three necks rear up and fan out, heads high, then settle",
                  "keys": {1: REST,
                           5: {**{f"{n}.1": (35, side, 0) for n, side in zip(_NECKS, (25, 0, -25))},
                               **{f"{n}.2": (20, 0, 0) for n in _NECKS}, **{f"{n}.3": (-15, 0, 0) for n in _NECKS}},
                           8: {**{f"{n}.1": (35, side, 0) for n, side in zip(_NECKS, (25, 0, -25))},
                               **{f"{n}.2": (20, 0, 0) for n in _NECKS}, **{f"{n}.3": (-15, 0, 0) for n in _NECKS}},
                           10: REST}}}
_COILED = (28, 10, -20)         # a hydra neck's three bones: drawn back in an S, the head tucked


def _volley(note, struck):
    """A hydra's necks strike in turn, one drawing apart: all coil back, then each is thrown forward
    along the ground to `struck` (its three bones: pitch, or (pitch, side, twist, fwd, stretch along
    the bone)) and HELD for three drawings while the next ones land; the body surges a little with
    each and stays over its place."""
    def necks(surge, *states):
        pose = {f"{n}.{k + 1}": (turn if isinstance(turn, tuple) else (turn, 0, 0))
                for n, state in zip(_NECKS, states) for k, turn in enumerate(state)}
        return {**pose, "root": (0, 0, 0, surge)}
    rest, out = (0, 0, 0), struck
    return {"kind": "attack", "impact": 3, "note": note,
            "keys": {1: REST, 2: necks(-0.10, _COILED, _COILED, _COILED), 3: necks(0.16, out, _COILED, _COILED),
                     4: necks(0.22, out, out, _COILED), 5: necks(0.28, out, out, out), 6: necks(0.22, rest, out, out),
                     7: necks(0.14, rest, rest, out), 9: REST, 10: REST}}


HYDRA["spit_volley"] = _volley("spit volley: each neck in turn coils back, is thrown out level along the ground and spits; held",
                               ((-58, 0, 0, 0, 0.08), (-4, 0, 0, 0, 0.08), (22, 0, 0, 0, 0.04)))
HYDRA["bite_volley"] = _volley("bites in turn: each neck coils back and strikes out along the ground, head down; held",
                               ((-64, 0, 0, 0, 0.08), (-10, 0, 0, 0, 0.08), (-8, 0, 0, 0, 0.04)))
SLED["rear"] = {"kind": "spell", "impact": 5, "note": "rears: the front lifts and holds, then drops back",
                "keys": {1: REST, 5: {"spine.4": (25, 0, 0), "spine.3": (10, 0, 0), "head": (-15, 0, 0)},
                         8: {"spine.4": (25, 0, 0), "spine.3": (10, 0, 0), "head": (-15, 0, 0)}, 10: REST}}

# A flying mount shot out of the air (the reference's death lays the animal on its belly under drooping wings with the
# rider sat upright: it read as a landing). Read from the match camera, where a drop does not show: the mount is knocked
# back and rears, rolls over onto its side as it comes down and slides to a stop with the wings folded under and over it
# and the neck and legs limp; the rider is thrown out of the saddle (slid along his own spine) and ends laid out past the
# mount's back, arms flung.
def _crash(roll, yaw, slide, out, limp):
    """One drawing of the crash: the root rolled, turned on the ground (a pitch under the roll) and slid along it; the
    rider slid `out` metres out of the saddle along his spine; neck, legs and tail limp (0..1)."""
    legs = {f"leg{n}.{part}": (turn * limp, 0, 0) for n in (1, 2, 3, 4) for part, turn in (("upper", 35), ("lower", -50))}
    return {"root": (yaw, roll, 0, slide, 0), "neck.1": (-30 * limp, 0, 0), "neck.2": (-25 * limp, 0, 0),
            "head": (-30 * limp, 20 * limp, 0), "jaw": (-25 * limp, 0, 0), "tail.1": (-25 * limp, 0, 0), "tail.2": (-20 * limp, 0, 0),
            "rider.spine": (0, 0, 0, out), **legs}


# where the wings and the rider lie once the mount is on its side, back toward +x (armature axes: x, y back, z up): the
# under wing flat on the ground swept back, the upper one fallen open over the back, the rider laid out on the ground
# from the saddle, ahead of the wings, arms flung
_CRASHED = {"wing1.upper": (0.55, 0.80, 0.05), "wing1.lower": (0.30, 0.95, 0.0),
            "wing2.upper": (0.80, 0.58, 0.14), "wing2.lower": (0.92, 0.30, -0.25),
            "rider.spine": (0.80, -0.55, 0.12), "rider.head": (0.70, -0.70, 0.0),
            "rider.arm.L": (0.20, -0.95, 0.10), "rider.forearm.L": (0.60, -0.80, 0.0),
            "rider.arm.R": (0.90, 0.40, 0.10), "rider.forearm.R": (0.95, 0.10, 0.0)}
_CRASH_HIT = {"root": (-22, 0, 0, -0.25, 0.12), "neck.1": (20, 0, 0), "head": (25, 0, 0), "jaw": (-30, 0, 0),
              "rider.spine": (-35, 0, 0), "rider.head": (-20, 0, 0), "rider.arm.L": (-150, 30, 0), "rider.arm.R": (-150, -30, 0)}
MOUNTED_FLYER = {"crash": {
    "kind": "death", "impact": None,
    "note": "shot down: knocked back and rearing, rolls onto its side as it comes down and slides to a stop, wings crumpled, "
            "neck and legs limp; the rider is thrown out of the saddle and laid out beside the mount",
    # the game shows a corpse 1.6 s and fades it over the last 0.6 s: the mount is down by drawing 4 (0.56 s) and lies
    # there while it is still whole (down at drawing 6, 0.93 s, the fallen pose only showed through the fade)
    "aims": {4: _CRASHED, 5: _CRASHED, 6: _CRASHED, 10: _CRASHED},
    "keys": {1: REST, 2: _CRASH_HIT, 3: _crash(55, 10, -0.05, 0.15, 0.6),
             4: _crash(92, 22, 0.15, 0.40, 1.0), 5: _crash(86, 24, 0.22, 0.45, 1.0),
             6: _crash(92, 25, 0.25, 0.45, 1.0), 10: _crash(92, 25, 0.25, 0.45, 1.0)}}}

# ---------------------------------------------------------------- deaths of the bodies without a biped's
# The references (and today's roll-over) left these upright: a spider reared onto its abdomen and hung there, a quadruped
# bowed on four legs, a flyer rolled in the air at its own height. Read from the match camera (high 3/4, where a drop
# alone does not show): the body collapses ONTO the ground and stays there, and what lies reads as a corpse (an animal on
# its side with its legs out, a bug on its back with its legs curled, a column fallen along its facing, a wreck).
# "floor": {drawing: share} of the rest pose's height over the floor that the lowest skinned vertex keeps (1 = where it
# rests, 0 = on the floor), eased as a fall (hand_unit._grounded holds it there on EVERY frame: a body toppled about its
# root neither sinks nor floats, a flyer modelled high over its origin comes down; the game drops a flyer's lift itself).
_FELL = {1: 1.0, 4: 1.0, 5: 0.0}       # down by drawing 5 (0.7 s): the game fades the corpse over its last 0.6 s


def _readable(family, clip):
    """Clip values {bone: (rx, ry, rz, ...)} back to the readable (pitch, side, twist) raw() turns into them."""
    out = {}
    for bone, v in clip.items():
        s = _signs(family, bone)
        out[bone] = (v[0] * s[0], v[2] * s[1], v[1])
    return out


def _legs_to(family, upper, lower):
    """Every leg's bones pointed, in the body's rest frame, along upper(out) / lower(out), `out` the leg's own way out
    from the body in plan (readable keys: a turn of the root above them carries them with the body)."""
    js, targets = P.joints(family), {}
    for bone in (b for b in RF.bones(family) if b.startswith("leg") and b.endswith(".upper")):
        hip, foot = js[bone][0], js[bone.replace(".upper", ".lower")][1]
        out = P.unit((foot[0] - hip[0], foot[1] - hip[1], 0.0))
        targets[bone], targets[bone.replace(".upper", ".lower")] = P.unit(upper(out)), P.unit(lower(out))
    return _readable(family, {b: v for b, v in P.repose(family, {}, targets).items() if b in targets})


def _flared(family):
    """Legs thrown out flat and wide (the hit)."""
    return _legs_to(family, lambda o: (o[0], o[1], 0.25), lambda o: (o[0], o[1], -0.35))


def _curled(family):
    """Legs folded under the body, the claws drawn in under the middle: on its back, a dead bug's legs curled up."""
    return _legs_to(family, lambda o: (0.45 * o[0], 0.45 * o[1], -1.0), lambda o: (-0.9 * o[0], -0.9 * o[1], -0.45))


def _scaled_legs(legs, share):
    return {bone: tuple(c * share for c in v) for bone, v in legs.items()}


def _curl(family, note):
    """Thrown up by the hit with the legs flared, rolls over onto its back and lands with the legs curling up over the
    belly; they twitch once and draw in."""
    flared, curled = _flared(family), _curled(family)
    return {"kind": "death", "impact": None, "floor": _FELL, "note": note,
            "keys": {1: REST, 2: _with(_scaled_legs(flared, 0.6), {"body": (12, 0, 0), "head": (15, 0, 0)}),
                     3: _with(_scaled_legs(curled, 0.4), {"root": (8, 60, 0), "head": (-10, 0, 0)}),
                     4: _with(_scaled_legs(curled, 0.8), {"root": (4, 125, 0), "head": (-15, 0, 0)}),
                     5: _with(curled, {"root": (0, 180, 0), "head": (-20, 0, 0)}),
                     6: _with(_scaled_legs(curled, 0.75), {"root": (0, 172, 0), "head": (-20, 0, 0)}),
                     7: _with(curled, {"root": (0, 178, 0), "head": (-22, 0, 0)}),
                     10: _with(curled, {"root": (0, 178, 0), "head": (-22, 0, 0)})}}


def _side_legs(front, hind, bend):
    """A quadruped's legs as they lie on its side: fore legs `front` degrees ahead, hind ones `hind` back, knees `bend`."""
    legs = {}
    for leg, turn, sign in (("leg1", front, 1), ("leg2", front * 0.8, 1), ("leg3", hind, -1), ("leg4", hind * 0.8, -1)):
        legs[f"{leg}.upper"] = (sign * turn, 0, 0)
        legs[f"{leg}.lower"] = (-sign * bend, 0, 0)
    return legs


_QUAD_LIMP = {"head": (-20, 0, 0), "tail.1": (-25, 0, 0), "tail.2": (-15, 0, 0)}
QUADRUPED["collapse"] = {
    "kind": "death", "impact": None, "floor": {1: 1.0, 2: 1.0, 3: 0.65, 4: 0.22, 5: 0.0},
    "note": "struck: the head flies up, the fore legs buckle and the chest drops, rolling smoothly onto its side "
            "with legs out stiff across the ground; one bounce, then still",
    "keys": {1: REST,
             2: _with(_quad_crouch(0.2, 0.0), {"root": (8, 8, 0), "head": (22, 0, 0), "tail.1": (18, 0, 0)}),
             3: _with(_quad_crouch(0.8, 0.4), {"root": (-10, 34, 0), "head": (-22, 0, 0), "tail.1": (-8, 0, 0)}),
             4: _with(_side_legs(24, 20, 28), {"root": (-4, 66, 0), "head": (-30, 0, 0), "tail.1": (-18, 0, 0)}),
             5: _with(_side_legs(42, 38, 10), _QUAD_LIMP, {"root": (0, 92, 0)}),
             6: _with(_side_legs(48, 44, 22), _QUAD_LIMP, {"root": (0, 82, 0), "head": (-10, 0, 0)}),
             7: _with(_side_legs(40, 36, 8), _QUAD_LIMP, {"root": (0, 90, 0)}),
             10: _with(_side_legs(38, 34, 8), _QUAD_LIMP, {"root": (0, 90, 0)})}}
# a body broader than it is tall (a flat lizard, a turtle) on its side stands as tall as it is wide: it goes over onto
# its back with its legs in the air
QUADRUPED["flip"] = {
    "kind": "death", "impact": None, "floor": _FELL,
    "note": "struck: the head flies up, the fore legs buckle, it rolls right over onto its back and lies legs up, "
            "splayed; they kick once and go still",
    "keys": {1: REST,
             2: _with(_quad_crouch(0.2, 0.0), {"root": (8, 0, 0), "head": (25, 0, 0), "tail.1": (20, 0, 0)}),
             3: _with(_quad_crouch(1.0, 0.3), {"root": (-10, 30, 0), "head": (-30, 0, 0), "tail.1": (-10, 0, 0)}),
             4: _with(_side_legs(30, 26, 25), _QUAD_LIMP, {"root": (0, 110, 0)}),
             5: _with(_side_legs(36, 32, 15), _QUAD_LIMP, {"root": (0, 180, 0)}),
             6: _with(_side_legs(44, 40, 30), _QUAD_LIMP, {"root": (0, 172, 0)}),
             7: _with(_side_legs(34, 30, 12), _QUAD_LIMP, {"root": (0, 178, 0)}),
             10: _with(_side_legs(32, 28, 12), _QUAD_LIMP, {"root": (0, 178, 0)})}}
SPIDER_HIGH = {**SPIDER}
SPIDER["curl"] = _curl("spider", "struck: thrown up with the legs flared, rolls onto its back and lies with its legs "
                                 "curled up over the belly; one twitch")
SPIDER_HIGH["curl"] = _curl("spider_high", SPIDER["curl"]["note"])
CRAWLER["curl"] = _curl("crawler", "struck: thrown up with the legs flared, flips onto its back and lies with its "
                                   "legs curled up; one twitch")

# a drake shot down falls as the flying mount does (the crash above), without a rider
# its wings sprawl flat ACROSS the match camera (a wing laid back along the body runs up the screen: read as raised)
# and flat_wings rolls the wing membranes horizontal on the ground so they never hang under a floating corpse
_SPRAWLED = {"wing1.upper": (0.70, -0.70, -0.05), "wing1.lower": (0.45, -0.85, -0.10),
             "wing2.upper": (-0.70, 0.70, 0.05), "wing2.lower": (-0.85, 0.45, -0.10)}
_ROAR_WINGS = {"wing1.upper": (0.80, 0.35, 0.48), "wing1.lower": (0.88, 0.30, 0.36),
               "wing2.upper": (-0.80, 0.35, 0.48), "wing2.lower": (-0.88, 0.30, 0.36)}
_DRAKE_CRASH_KEYS = {1: REST, 2: {b: v for b, v in _CRASH_HIT.items() if not b.startswith("rider.")},
                     3: {b: v for b, v in _crash(42, 10, -0.05, 0.0, 0.5).items() if not b.startswith("rider.")},
                     4: {b: v for b, v in _crash(72, 18, 0.10, 0.0, 0.85).items() if not b.startswith("rider.")},
                     5: {b: v for b, v in _crash(92, 24, 0.20, 0.0, 1.0).items() if not b.startswith("rider.")},
                     6: {b: v for b, v in _crash(86, 25, 0.24, 0.0, 1.0).items() if not b.startswith("rider.")},
                     7: {b: v for b, v in _crash(92, 25, 0.25, 0.0, 1.0).items() if not b.startswith("rider.")},
                     10: {b: v for b, v in _crash(92, 25, 0.25, 0.0, 1.0).items() if not b.startswith("rider.")}}
DRAKE = {"crash": {**MOUNTED_FLYER["crash"], "floor": {1: 1.0, 2: 1.0, 3: 0.55, 4: 0.15, 5: 0.0}, "flat_wings": True,
                   "note": "shot down: knocked back and rearing, rolls smoothly onto its side as it comes down and "
                           "slides to a stop, wings sprawled flat on the ground, neck and legs limp",
                   "aims": {d: _SPRAWLED for d in (4, 5, 6, 7, 10)},
                   "keys": _DRAKE_CRASH_KEYS},
         "roar": {"kind": "spell", "impact": 5,
                  "note": "roar cast: coils low, then rears skyward with wings mantled wide overhead, neck arched "
                          "and jaws open wide; held with beating wings, then settles",
                  "aims": {5: _ROAR_WINGS, 7: _ROAR_WINGS},
                  "keys": {1: REST,
                           3: {"root": (-8, 0, 0, -0.10, -0.04), "neck.1": (-10, 0, 0), "head": (-10, 0, 0)},
                           5: {"root": (24, 0, 0, -0.14, 0.16), "neck.1": (24, 0, 0), "neck.2": (18, 0, 0),
                               "head": (20, 0, 0), "jaw": (-44, 0, 0),
                               "leg1.upper": (40, 15, 0), "leg2.upper": (40, -15, 0)},
                           7: {"root": (22, 0, 0, -0.12, 0.14), "neck.1": (22, 0, 0), "neck.2": (16, 0, 0),
                               "head": (18, 0, 0), "jaw": (-42, 0, 0),
                               "leg1.upper": (36, 15, 0), "leg2.upper": (36, -15, 0)},
                           10: REST}}}

# a shard falls over sideways: its blades and slab stand in the plane of its facing (a wind sprite's V seen from the
# side), so a fall backward stood the front blade up on end; on its side they lie flat, turned on the ground (laid flat
# square to the camera the V looked as it stands), the wings sprawled across the screen as a drake's do
SHARD["shatter"] = {
    "kind": "death", "impact": None, "floor": {1: 1.0, 3: 1.0, 5: 0.0},
    "note": "struck: tips back as the plates on its crest burst off, keels over onto its side and lies broken on the "
            "ground, the plates strewn past its top, the wings sprawled",
    "aims": {d: _SPRAWLED for d in (5, 6, 7, 10)},
    "keys": {1: REST,
             2: {"root": (18, 0, 0), "tail.1": (-25, 0, 0), "plate.1": (-20, 0, 0, 0, 0.10),
                 "plate.2": (15, 0, 0, 0, 0.12), "plate.3": (30, 0, 0, 0, 0.10)},
             3: {"root": (25, 45, 0), "tail.1": (-30, 0, 0), "plate.1": (-60, 25, 0, 0, 0.35),
                 "plate.2": (40, -30, 0, 0, 0.40), "plate.3": (75, 15, 0, 0, 0.35)},
             5: {"root": (40, 90, 0), "tail.1": (-20, 0, 0), "plate.1": (-95, 40, 0, 0, 0.60),
                 "plate.2": (80, -50, 0, 0, 0.75), "plate.3": (110, 30, 0, 0, 0.65)},
             6: {"root": (38, 82, 0), "tail.1": (-15, 0, 0), "plate.1": (-100, 42, 0, 0, 0.62),
                 "plate.2": (85, -52, 0, 0, 0.78), "plate.3": (112, 32, 0, 0, 0.68)},
             7: {"root": (40, 90, 0), "tail.1": (-20, 0, 0), "plate.1": (-100, 42, 0, 0, 0.62),
                 "plate.2": (85, -52, 0, 0, 0.78), "plate.3": (112, 32, 0, 0, 0.68)},
             10: {"root": (40, 90, 0), "tail.1": (-20, 0, 0), "plate.1": (-100, 42, 0, 0, 0.62),
                  "plate.2": (85, -52, 0, 0, 0.78), "plate.3": (112, 32, 0, 0, 0.68)}}}


def _slump(lean, fold, arms):
    """A limbless caster's column folding forward over what the root carries (a pool stays on the ground): the base
    `lean` degrees (negative: forward), the spine and head `fold` more, the arms `arms` degrees out to their sides."""
    return {"base": (lean, 0, 0), "spine": (0.6 * fold, 0, 0), "head": (fold, 0, 0),
            "arm.L": (10, arms, 0), "arm.R": (10, -arms, 0), "forearm.L": (-15, 0, 0), "forearm.R": (-15, 0, 0)}

# where the arms lie once the column is down (x out, y back, z up): out ahead of the shoulders along the facing, a little
# apart and a little down to the ground. Keyed as turns they kept the arm as the unit models it (a stream reaching AHEAD of
# a wave, a blade arm) and the column tipped flat stood that arm straight down: the corpse lay in the air propped on it.
# Along the facing they run across the match screen with the body (laid out to the sides, one of them ran down the
# screen from the body and read as a leg).
_LAID_ARMS = {"arm.L": (0.35, -0.92, -0.15), "forearm.L": (0.32, -0.93, -0.12),
              "arm.R": (-0.35, -0.92, -0.15), "forearm.R": (-0.32, -0.93, -0.12)}
WRAITH["topple"] = {
    "kind": "death", "impact": None, "floor": _FELL, "grounds": "base",
    "note": "struck: rears back with the arms thrown up, then folds forward and falls face down along its facing, "
            "arms flung out ahead on the ground, the pool it rose from left on the ground; one bounce, then still",
    "aims": {d: _LAID_ARMS for d in (5, 6, 7, 10)},
    "keys": {1: REST, 2: _push(14, 35, 25), 3: _slump(-35, -20, 25),
             5: _slump(-88, -10, 40), 6: _slump(-80, -16, 45), 7: _slump(-90, -8, 40), 10: _slump(-90, -8, 40)}}
# a wave whose crest curls over its front (the water elementals) fell on that crest and lay propped up as an arch: it
# spills forward with the curl thrown back open, lying flat along the ground in front of its pool, arms laid out ahead
WRAITH["spill"] = {
    "kind": "death", "impact": None, "floor": _FELL, "grounds": "base",
    "note": "struck: the wave rears back, then spills forward along its facing, the crest unrolling flat as it lands "
            "in front of the pool it rose from, the arm streams laid out ahead on the ground; one surge, then still",
    "aims": {d: _LAID_ARMS for d in (5, 6, 7, 10)},
    "keys": {1: REST, 2: _push(14, 35, 25), 3: _slump(-35, 10, 25),
             5: _slump(-88, 45, 40), 6: _slump(-80, 35, 45), 7: _slump(-90, 50, 40), 10: _slump(-90, 50, 40)}}
# a tail swept back off the base (h03R's bolt) rose as high as the body once the base lay flat: the base goes down half
# way and the trunk folds over it onto the ground, the tail left lying back along the floor
WRAITH["slump"] = {
    "kind": "death", "impact": None, "floor": _FELL, "grounds": "base",
    "note": "struck: rears back with the arms thrown up, then the base sinks forward and the trunk folds over it onto "
            "the ground, face down along its facing, the tail lying back along the floor; one bounce, then still",
    "keys": {1: REST, 2: _push(14, 35, 25), 3: _slump(-25, -20, 25),
             5: _slump(-48, -70, 40), 6: _slump(-44, -62, 45), 7: _slump(-48, -72, 40), 10: _slump(-48, -72, 40)}}


def _coiled(share):
    """A serpent's spine thrown into an S on the ground, `share` of the full curve."""
    return {f"spine.{n}": (0, share * side, 0) for n, side in zip(range(2, 7), (22, -30, 30, -26, 20))}


# a wyrm tumbles belly-up/sideways onto the ground in a tight dead coil with wings crumpled flat
WYRM["fall"] = {
    "kind": "death", "impact": None, "floor": {1: 1.0, 2: 1.0, 3: 0.55, 4: 0.15, 5: 0.0}, "flat_wings": True,
    "note": "struck: the head flies up and the wings stop, it pitches nose-down and tumbles rolled onto its back/side, "
            "the body thrown into a limp S-coil with wings sprawled flat; one writhe, then still",
    "aims": {d: _SPRAWLED for d in (5, 6, 7, 10)},
    "keys": {1: REST, 2: {"head": (30, 0, 0), "spine.1": (16, 0, 0), "root": (10, 12, 0)},
             3: _with(_coiled(0.6), {"root": (-28, 65, 0), "head": (-14, 15, 0)}),
             4: _with(_coiled(1.1), {"root": (-16, 118, 0), "head": (-18, 25, 0)}),
             5: _with(_coiled(1.5), {"root": (-6, 158, 0), "head": (-20, 32, 0)}),
             6: _with(_coiled(-0.5), {"root": (-6, 146, 0), "head": (-12, -20, 0)}),
             7: _with(_coiled(1.4), {"root": (-6, 156, 0), "head": (-18, 28, 0)}),
             10: _with(_coiled(1.4), {"root": (-6, 156, 0), "head": (-18, 28, 0)})}}


def _splayed(family, share):
    """A pod's tendrils splayed out flat from the base (world directions), `share` of the way."""
    js, out = P.joints(family), {}
    for n in (1, 2, 3):
        hip = js[f"tendril{n}.1"][0]
        o = P.unit((hip[0], hip[1], 0.0))
        out[f"tendril{n}.1"] = (o[0], o[1], -1.0 + 0.8 * share)
        out[f"tendril{n}.2"] = (o[0], o[1], -1.0 + 1.0 * share)
    return out


POD["wilt"] = {
    "kind": "death", "impact": None, "floor": _FELL,
    "note": "struck: the stalk whips up, then wilts and falls forward over the base until its tip lies on the ground; "
            "the body sags, the tendrils splay flat; the base stays rooted",
    "aims": {4: _splayed("pod", 0.6), **{d: _splayed("pod", 1.0) for d in (5, 6, 7, 10)}},
    "keys": {1: REST, 2: {"body": (8, 0, 0), "stalk.1": (20, 0, 0), "stalk.2": (25, 0, 0)},
             3: {"body": (-6, 0, 0), "stalk.1": (-30, 0, 0), "stalk.2": (-25, 0, 0)},
             4: {"body": (-14, 0, 0), "stalk.1": (-55, 8, 0), "stalk.2": (-55, 0, 0)},
             5: {"body": (-18, 0, 0), "stalk.1": (-70, 10, 0), "stalk.2": (-65, 0, 0)},
             6: {"body": (-16, 0, 0), "stalk.1": (-62, 10, 0), "stalk.2": (-55, 0, 0)},
             7: {"body": (-18, 0, 0), "stalk.1": (-70, 10, 0), "stalk.2": (-68, 0, 0)},
             10: {"body": (-18, 0, 0), "stalk.1": (-70, 10, 0), "stalk.2": (-68, 0, 0)}}}


def _wreck(tip, note):
    """An aircraft shot down: dives nose first, hits, bounces, slides on and settles tipped `tip` degrees onto one side."""
    k = tip / 32
    return {"kind": "death", "impact": None, "floor": {1: 1.0, 2: 1.0, 5: 0.0}, "note": note,
            "keys": {1: REST, 2: {"root": (6, 8, 0), "prop": (0, 60, 0), "gondola": (10, 0, 0)},
                     3: {"root": (-30, 14, 0, 0.30), "prop": (0, 105, 0), "gondola": (-15, 0, 0), "rudder": (0, 15, 0)},
                     5: {"root": (-20, 24 * k, 0, 0.70), "prop": (0, 140, 0), "gondola": (20, 0, 0), "rudder": (0, -20, 0)},
                     6: {"root": (-8, 30 * k, 0, 0.85), "prop": (0, 150, 0), "gondola": (-10, 0, 0), "rudder": (0, 10, 0)},
                     7: {"root": (-16, tip, 0, 0.95), "prop": (0, 155, 0), "gondola": (6, 0, 0), "rudder": (0, -8, 0)},
                     10: {"root": (-16, tip, 0, 1.00), "prop": (0, 155, 0), "gondola": (0, 0, 0), "rudder": (0, -8, 0)}}}


# tipped no further than a third over: a rotor on top (h06R) stood up like a wall past that
AIRCRAFT["crash"] = _wreck(32, "shot down: jolted, the nose drops and it dives, the prop winding down; hits the ground "
                               "nose first, bounces, and the wreck slides on and settles tipped on one side")
# a hull under tall sails (h07S) tipped a third still stood under them: it capsizes, the sails laid nearly flat
AIRCRAFT["capsize"] = _wreck(75, "shot down: jolted, the nose drops and it dives; hits the ground nose first, bounces, "
                                 "and the wreck slides on and rolls over onto its side, the sails laid on the ground")

MOTIONS = {"biped": BIPED, "quadruped": QUADRUPED, "spider": SPIDER, "spider_high": SPIDER_HIGH, "vehicle": VEHICLE,
           "tracked": TRACKED, "aircraft": AIRCRAFT, "crew": CREW, "pod": POD, "crawler": CRAWLER, "sled": SLED,
           "hydra": HYDRA, "wyrm": WYRM, "ray": RAY, "walker": WALKER, "shard": SHARD, "wraith": WRAITH,
           "mounted_flyer": MOUNTED_FLYER, "drake": DRAKE}

# ---------------------------------------------------------------- from reference animations
# (model, clip, map, kind, note): retargeted by rig_retarget from artifacts/anim-ref/<model>
# KayKit Character Animations 1.1 (CC0, Rig_Medium; the same rig as the KayKit characters),
# captured per pack file: kk_melee, kk_ranged, kk_general, kk_move, kk_sim, kk_tools.
_ML, _RG = "Melee_", "Ranged_"
_KK = {  # name: (capture, clip, kind, note[, impact frame when the fastest move is not the hit])
    "chop": ("kk_melee", _ML + "1H_Attack_Chop", "attack", "one-hand chop"),
    "jump_chop": ("kk_melee", _ML + "1H_Attack_Jump_Chop", "attack", "leaping one-hand chop"),
    "slice_diagonal": ("kk_melee", _ML + "1H_Attack_Slice_Diagonal", "attack", "one-hand diagonal slice"),
    "slice_horizontal": ("kk_melee", _ML + "1H_Attack_Slice_Horizontal", "attack", "one-hand horizontal slice"),
    "stab": ("kk_melee", _ML + "1H_Attack_Stab", "attack", "one-hand stab / short spear"),
    "chop_2h": ("kk_melee", _ML + "2H_Attack_Chop", "attack", "two-hand overhead chop"),
    "slice_2h": ("kk_melee", _ML + "2H_Attack_Slice", "attack", "two-hand slice"),
    "spin_2h": ("kk_melee", _ML + "2H_Attack_Spin", "attack", "two-hand spin"),
    "stab_2h": ("kk_melee", _ML + "2H_Attack_Stab", "attack", "two-hand thrust: spear, lance, pike"),
    "dual_chop": ("kk_melee", _ML + "Dualwield_Attack_Chop", "attack", "two weapons chop"),
    "dual_slice": ("kk_melee", _ML + "Dualwield_Attack_Slice", "attack", "two weapons slice"),
    "dual_stab": ("kk_melee", _ML + "Dualwield_Attack_Stab", "attack", "two weapons stab"),
    "punch": ("kk_melee", _ML + "Unarmed_Attack_Punch_A", "attack", "punch / claw"),
    "kick": ("kk_melee", _ML + "Unarmed_Attack_Kick", "attack", "kick"),
    "shield_bash": ("kk_melee", _ML + "Block_Attack", "attack", "shield bash"),
    "bow": ("kk_ranged", _RG + "Bow_Draw+" + _RG + "Bow_Release", "attack", "bow: draw to the cheek, release", 7),
    "bow_up": ("kk_ranged", _RG + "Bow_Draw_Up+" + _RG + "Bow_Release_Up", "attack", "bow shot upward (at flyers)", 7),
    "shoot_1h": ("kk_ranged", _RG + "1H_Shoot", "attack", "one-hand shot: pistol, wand"),
    "burst_1h": ("kk_ranged", _RG + "1H_Shooting", "attack", "one-hand rapid fire"),
    "shoot_2h": ("kk_ranged", _RG + "2H_Shoot", "attack", "two-hand shot: rifle, crossbow"),
    "burst_2h": ("kk_ranged", _RG + "2H_Shooting", "attack", "two-hand rapid fire"),
    "shoot_braced": ("kk_ranged", _RG + "2H_Shoot", "attack", "crossbow braced in both hands as its role carries it: the trunk leans into the stock, the shot throws it back"),
    "throw": ("kk_general", "Throw", "attack", "overarm throw: axe, spear, grenade"),
    "lob": ("kk_general", "Throw", "spell", "grenade lobbed overarm by the free hand, the weapon kept in the other"),
    "fist_slam": ("kk_melee", _ML + "1H_Attack_Chop", "attack", "one fist hammers down from overhead"),
    "big_arm_slam": ("kk_melee", _ML + "1H_Attack_Chop", "attack", "the big arm lifts and drops like a log"),
    "big_arm_swipe": ("kk_melee", _ML + "1H_Attack_Slice_Horizontal", "attack", "the big arm scythes across"),
    "claw_rake": ("kk_melee", _ML + "1H_Attack_Slice_Diagonal", "attack", "one claw rakes down and across"),
    "reverse_slash": ("kk_melee", _ML + "1H_Attack_Slice_Horizontal", "attack", "reverse grip: rising backhand rip"),
    "fan_gust": ("kk_melee", _ML + "1H_Attack_Slice_Horizontal", "attack", "fan: flat backhand snap outward"),
    "staff_point": ("kk_ranged", _RG + "Magic_Shoot", "attack", "staff head dips back and jabs at the target"),
    "staff_aim": ("kk_ranged", _RG + "Magic_Shoot", "attack", "staff caster: staff drawn up upright at its side and held, head driven out nearly level at the target on the shot (the staff slides through the fist: hand_unit._slid), empty hand opens ahead"),
    "flail_sling": ("kk_general", "Throw", "attack", "chained weight: one circle overhead, released forward"),
    "dart": ("kk_general", "Throw", "attack", "dart or light javelin: cocked at the cheek, pushed straight out"),
    "javelin": ("kk_general", "Throw", "attack", "javelin: drawn back at shoulder height, point at the target, whipped over the shoulder and let go"),
    "throw_side": ("kk_general", "Throw", "attack", "sidearm throw of a flat blade (crescent, glaive): arm opens out to the side, whips round ahead"),
    "hipfire_sweep": ("kk_ranged", _RG + "2H_Shooting", "attack", "gun or nozzle at the hip, fanned while firing"),
    "tool_chop": ("kk_tools", "Chop", "attack", "builder: axe"),
    "tool_hammer": ("kk_tools", "Hammer", "attack", "builder: hammer"),
    "tool_pickaxe": ("kk_tools", "Pickaxe", "attack", "builder: pickaxe"),
    "tool_saw": ("kk_tools", "Saw", "attack", "builder: saw"),
    "cast_raise": ("kk_ranged", _RG + "Magic_Raise", "spell", "spell: raise"),
    "cast_staff": ("kk_ranged", _RG + "Magic_Raise", "spell", "spell with a staff: the staff is lifted and held out ahead, upright, the free arm thrown open"),
    "cast_shoot": ("kk_ranged", _RG + "Magic_Shoot", "spell", "spell: shoot a bolt"),
    "cast_channel": ("kk_ranged", _RG + "Magic_Spellcasting", "spell", "spell: channel"),
    "cast_long": ("kk_ranged", _RG + "Magic_Spellcasting_Long", "spell", "spell: long channel"),
    "summon": ("kk_ranged", _RG + "Magic_Summon", "spell", "spell: summon from the ground"),
    "cheer": ("kk_sim", "Cheering", "spell", "war cry / cheer"),
    "use_item": ("kk_general", "Use_Item", "spell", "uses an item (potion, horn)"),
    "idle": ("kk_general", "Idle_A", "loop", "idle"),
    "idle_b": ("kk_general", "Idle_B", "loop", "idle, alert"),
    "walk": ("kk_move", "Walking_A", "loop", "walk"),
    "walk_b": ("kk_move", "Walking_B", "loop", "walk, heavy"),
    "run": ("kk_move", "Running_A", "loop", "run"),
    "death_a": ("kk_general", "Death_A", "death", "death A"),
    "death_b": ("kk_general", "Death_B", "death", "death B"),
}


def kk(name, map_name):
    """A KayKit motion as a layer on `map_name`."""
    capture, clip, *_ = _KK[name]
    return (capture, clip, map_name)


A_ = "AnimalArmature|"
_MOUNT = "e006"             # Quaternius animal (CC0): walk, gallop, kick, headbutt
_RIDER = [                  # (name, mount clip, rider KayKit motion, kind, note)
    ("idle", "Idle", "idle", "loop", "standing, rider sits"),
    ("walk", "Walk", "idle", "loop", "walk, rider sits"),
    ("gallop", "Gallop", "idle", "loop", "gallop, rider sits"),
    ("chop", "Idle", "chop", "attack", "rider: one-hand chop"),
    ("slice", "Idle", "slice_diagonal", "attack", "rider: diagonal slice"),
    # one-handed: the two-handed stab sent the rein/shield hand to the shaft and is not solved on the rider's own arm
    # (rig_strike.arms: no "own" for "two"): a lance modelled raised ended upright through its rider's helmet in the wind-up
    ("lance", "Idle", "stab", "attack", "rider: lance thrust, one hand"),
    ("slice_2h", "Idle", "slice_2h", "attack", "rider: two-hand slice"),
    ("charge_chop", "Gallop", "chop", "attack", "charge: gallop and chop"),
    ("charge_lance", "Gallop", "stab_2h", "attack", "charge: gallop, lance couched"),
    ("bow", "Idle", "bow", "attack", "rider: bow"),
    ("shoot", "Idle", "shoot_2h", "attack", "rider: rifle / crossbow"),
    ("throw", "Idle", "throw", "attack", "rider: throws"),
    ("cast", "Idle", "cast_raise", "spell", "rider: spell, raise"),
    # an armed rider's cast: "cast" leaves the weapon arm as carried and lifts the rein hand alone for two seconds
    ("cast_staff", "Idle", "cast_staff", "spell", "rider: the weapon lifted upright ahead and held, the free arm thrown open"),
    ("cheer", "Idle", "cheer", "spell", "rider: war cry"),
    ("mount_kick", "Attack_Kick", "idle", "attack", "the mount kicks"),
    ("death", "Death", "death_a", "death", "the mount falls and the rider slumps (sat upright on a dead mount)"),
]
_GAITS = ("walk", "walk_b", "run")     # KayKit gaits: their arms are replaced by a hanging swing
_STANCES = ("idle", "idle_b")          # KayKit idles: arms drawn in to the stance the gaits swing from


def _biped_map(name):
    return "kaykit_biped_walk" if name in _GAITS else "kaykit_biped_idle" if name in _STANCES else "kaykit_biped"


REF_MOTIONS = {
    "biped": {name: (kind, f"{note} (KayKit, CC0)", [kk(name, _biped_map(name))], *hit)
              for name, (_, _, kind, note, *hit) in _KK.items()},
    "quadruped": {
        **{name: (kind, f"{note} (Quaternius animal, CC0)", [(_MOUNT, A_ + clip, "quaternius_animal")])
           for name, clip, kind, note in (("idle", "Idle", "loop", "idle"), ("walk", "Walk", "loop", "walk"),
                                          ("gallop", "Gallop", "loop", "gallop"),
                                          ("kick", "Attack_Kick", "attack", "hind kick"),
                                          ("headbutt", "Attack_Headbutt", "attack", "headbutt"),
                                          ("jump", "Gallop_Jump", "attack", "leap"),
                                          ("death", "Death", "death", "death"))},
        "claw_chop": ("attack", "ghoul claws: both forelegs chop like arms (animal idle + KayKit dual-wield chop)",
                      [(_MOUNT, A_ + "Idle", "quaternius_animal"),
                       kk("dual_chop", "kaykit_forelegs")]),
    },
    "mounted": {name: (kind, f"{note} (Quaternius animal + KayKit rider, CC0)",
                       [(_MOUNT, A_ + mount, "quaternius_animal"), kk(rider, "kaykit_rider")])
                for name, mount, rider, kind, note in _RIDER},
    "spider": {name: (kind, f"{note} (Quaternius, CC0)",
                      [("n00U", f"SpiderArmature|Spider_{clip}", "quaternius_spider")])
               for name, clip, kind, note in (("idle", "Idle", "loop", "idle"), ("walk", "Walk", "loop", "walk"),
                                              ("bite", "Attack", "attack", "attack: front legs up, strike down"),
                                              ("jump", "Jump", "attack", "jump / pounce"),
                                              ("death", "Death", "death", "death"))},
}
_DR = "DragonArmature|Dragon_"
_SN = "SnakeArmature|Snake_"
_RIDER_ACTS = [("chop", "chop", "attack", "rider: one-hand chop"),
               ("slice", "slice_diagonal", "attack", "rider: diagonal slice"),
               ("lance", "stab_2h", "attack", "rider: lance thrust"),
               ("bow", "bow", "attack", "rider: bow"),
               ("shoot", "shoot_2h", "attack", "rider: rifle / crossbow"),
               ("throw", "throw", "attack", "rider: throws (hammer, spear)"),
               ("javelin", "javelin", "attack", "rider: a long spear drawn back level and thrown overarm"),
               ("cast", "cast_raise", "spell", "rider: spell, raise")]
_CREDIT = {**dict.fromkeys(("kk_melee", "kk_ranged", "kk_general", "kk_move", "kk_sim", "kk_tools"), "KayKit"),
           "e006": "Quaternius animal", "h009": "Quaternius dragon",
           "o009": "clintbellanger wyvern, CC-BY-SA-4.0",
           "n00H": "Quaternius snake", "n01P": "Quaternius apatosaurus", "cr_rat": "Quaternius rat",
           "n00U": "Quaternius spider", "h097": "Quaternius robot", "n01N": "TheGameAssets spider, CC-BY-4.0"}


def _entry(kind, note, *layers):
    models = dict.fromkeys(_CREDIT.get(layer[0], layer[0]) for layer in layers)
    return (kind, f"{note} ({' + '.join(models)})", list(layers))


_NEW_ACTS = ("fist_slam", "big_arm_slam", "big_arm_swipe", "claw_rake", "reverse_slash", "fan_gust", "staff_point", "staff_aim", "shoot_braced",
             "flail_sling", "hipfire_sweep", "shield_bash", "dart", "throw_side", "javelin")


def _upper_body(map_name, base):
    """KayKit actions on an upper body (naga, centaur, wraith) over `base` layers per slot."""
    acts = _NEW_ACTS + ("chop", "slice_diagonal", "slice_horizontal", "stab", "stab_2h", "slice_2h", "chop_2h", "spin_2h",
            "dual_chop", "dual_slice", "dual_stab", "punch", "kick", "bow", "shoot_1h", "burst_1h", "shoot_2h",
            "burst_2h", "throw", "cast_raise", "cast_staff", "cast_shoot", "cast_channel", "cast_long", "summon", "cheer",
            "tool_hammer", "tool_chop", "tool_pickaxe")
    out = {name: _entry(_KK[name][2], _KK[name][3], *base["still"], kk(name, map_name)) for name in acts}
    out["idle"] = _entry("loop", "idle", *base["idle"], kk("idle", map_name))
    out["walk"] = _entry("loop", "move", *base["walk"], kk("walk", map_name))
    out["death"] = _entry("death", "death", *base["death"], kk("death_a", map_name))
    return out


def _flyer_rider(mount, rider_still, death):
    out = {"fly": _entry("loop", "fly, rider sits", mount["fly"], kk("idle", "kaykit_rider")),
           "death": _entry("death", "the mount falls, the rider slumps", death, kk("death_a", "kaykit_rider"))}
    for name, motion, kind, note in _RIDER_ACTS:
        out[name] = _entry(kind, note, rider_still, kk(motion, "kaykit_rider"))
    return out


_BIRD_FLY = ("h009", _DR + "Flying", "dragon_bird")
_BIRD = {"hover": _entry("loop", "hover", _BIRD_FLY), "fly": _entry("loop", "fly", _BIRD_FLY),
         "bite": _entry("attack", "peck: the neck rears, the head darts forward and down (LUNGES)", _BIRD_FLY),
         "breath": _entry("attack", "breath / roar", _BIRD_FLY, ("h009", _DR + "Attack2", "dragon_neck")),
         "death": _entry("death", "falls", ("h009", _DR + "Death", "dragon_bird"))}
_WYVERN_MOVES = {"hover": _entry("loop", "hover", ("o009", "Hover", "wyvern")),
                 "fly": _entry("loop", "fly", ("o009", "Fly", "wyvern")),
                 "sting": _entry("attack", "tail sting", ("o009", "Sting", "wyvern")),
                 "breath": _entry("attack", "breath", ("o009", "Breathe", "wyvern")),
                 "death": _entry("death", "falls", ("o009", "Die", "wyvern"))}
_WYVERN = {"fly": ("o009", "Fly", "wyvern"), "hover": ("o009", "Hover", "wyvern")}
_SNAKE_BASE = {"still": [("n00H", _SN + "Idle", "snake_tail")], "idle": [("n00H", _SN + "Idle", "snake_tail")],
               "walk": [("n00H", _SN + "Walk", "snake_tail")], "death": [("n00H", _SN + "Idle", "snake_tail")]}
_HORSE_BASE = {slot: [(_MOUNT, A_ + clip, "quaternius_animal")]
               for slot, clip in (("still", "Idle"), ("idle", "Idle"), ("walk", "Walk"), ("death", "Death"))}
_GHOST_BASE = {"still": [], "idle": [], "walk": [], "death": []}


_WINGS = ("h009", _DR + "Flying", "dragon_wings")
_DRAKE_STILL = [(_MOUNT, A_ + "Idle", "animal_drake"), _WINGS]
_DRAKE = {"fly": _entry("loop", "hover, wings beating", *_DRAKE_STILL),
          "glide": _entry("loop", "fly forward", (_MOUNT, A_ + "Walk", "animal_drake"), _WINGS),
          "bite": _entry("attack", "bite: the neck rears, the head darts out and snaps shut (LUNGES)", *_DRAKE_STILL),
          "breath": _entry("attack", "breath: the neck rears, the head thrusts forward and down, jaws held open "
                           "(fire, frost, acid; LUNGES)", *_DRAKE_STILL),
          "spit": _entry("attack", "spit: the body rears under wings swept back, then head, body and wings are thrown "
                         "forward, jaws held open (a small body under tall wings; LUNGES)", *_DRAKE_STILL),
          "headbutt": _entry("attack", "head ram: the neck rears, then the head is driven down and out at the target, "
                             "brow first, the body thrown in behind it (LUNGES)", *_DRAKE_STILL),
          "claw": _entry("attack", "claw: rears with the wings raised, then dives at the target, both fore claws raking "
                         "down across the front, wings mantled out wide, head snapping in (LUNGES)", *_DRAKE_STILL),
          "death": _entry("death", "falls", (_MOUNT, A_ + "Death", "animal_drake"),
                          ("h009", _DR + "Death", "dragon_wings"))}
_CREDIT["n017"] = "Quaternius wolf"


def _necks(clip):
    return [("n01P", f"Armature|Apatosaurus_{clip}", f"apatosaurus_neck{n}", 8 * (n - 1)) for n in (1, 2, 3)]


def _snake_body(map_name, extra=()):
    return {"idle": _entry("loop", "idle, swaying", ("n00H", _SN + "Idle", map_name), *extra),
            "walk": _entry("loop", "slither", ("n00H", _SN + "Walk", map_name), *extra),
            "bite": _entry("attack", "strike", ("n00H", _SN + "Attack", map_name), *extra),
            "lunge": _entry("attack", "leaping lunge", ("n00H", _SN + "Jump", map_name), *extra)}


REF_MOTIONS.update({
    "drake": _DRAKE,
    "mounted_flyer": {**{name: (kind, note.replace(")", " + KayKit rider)"),
                                layers + [kk("death_a" if name == "death" else "idle", "kaykit_rider")])     # the rider slumps
                         for name, (kind, note, layers) in _DRAKE.items()},
                      **{name: _entry(kind, note, *_DRAKE_STILL, kk(motion, "kaykit_rider"))
                         for name, motion, kind, note in _RIDER_ACTS}},
    "bird": {**_BIRD, **{f"wyvern_{k}": v for k, v in _WYVERN_MOVES.items()}},
    "bird_rider": {**_flyer_rider({"fly": _BIRD_FLY}, _BIRD_FLY, ("h009", _DR + "Death", "dragon_bird")),
                   "hover": _entry("loop", "hover, rider sits", _BIRD_FLY, kk("idle", "kaykit_rider")),
                   "mount_bite": _entry("attack", "the mount bites", _BIRD_FLY, ("h009", _DR + "Attack", "dragon_neck"),
                                        kk("idle", "kaykit_rider")),
                   "wyvern_fly": _entry("loop", "fly, rider sits", _WYVERN["fly"], kk("idle", "kaykit_rider")),
                   "wyvern_sting": _entry("attack", "the mount stings", ("o009", "Sting", "wyvern"),
                                          kk("idle", "kaykit_rider"))},
    "harpy": {**{name: _entry(_KK[name][2], _KK[name][3], kk(name, _biped_map(name)),
                              ("h009", _DR + "Flying", "dragon_wings"))
                 for name in _NEW_ACTS + ("idle", "walk", "chop", "slice_diagonal", "slice_horizontal", "stab", "stab_2h", "chop_2h",
                              "slice_2h", "spin_2h", "dual_chop", "dual_slice", "dual_stab", "punch", "kick", "bow",
                              "bow_up", "shoot_1h", "shoot_2h", "throw", "cast_raise", "cast_staff", "cast_shoot",
                              "cast_long", "summon", "cheer")},
              "death_a": _entry(_KK["death_a"][2], _KK["death_a"][3], kk("death_a", _biped_map("death_a")))},
    "ray": {"swim": _entry("loop", "glide", ("h009", _DR + "Flying", "dragon_ray")),
            "bite": _entry("attack", "strike", ("h009", _DR + "Attack", "dragon_ray")),
            "lash": _entry("attack", "tail lash", ("h009", _DR + "Attack2", "dragon_ray")),
            "death": _entry("death", "sinks", ("h009", _DR + "Death", "dragon_ray"))},
    "shard": {"fly": _entry("loop", "hover", ("h009", _DR + "Flying", "dragon_shard")),
              "strike": _entry("attack", "strike", ("h009", _DR + "Attack", "dragon_shard")),
              "pulse": _entry("spell", "pulse", ("h009", _DR + "Attack2", "dragon_shard")),
              "death": _entry("death", "falls", ("h009", _DR + "Death", "dragon_shard"))},
    "serpent": _snake_body("snake"),
    "sled": _snake_body("snake_sled"),
    "wyrm": _snake_body("snake_wyrm", [("h009", _DR + "Flying", "dragon_wings")]),
    "hydra": {"idle": _entry("loop", "idle, necks out of step", ("n00H", _SN + "Idle", "snake_sled"), *_necks("Idle")),
              "walk": _entry("loop", "walk", ("n00H", _SN + "Walk", "snake_sled"), *_necks("Walk")),
              "bite": _entry("attack", "three heads strike in turn", ("n00H", _SN + "Idle", "snake_sled"),
                             *_necks("Attack"))},
    "naga": _upper_body("kaykit_upper", _SNAKE_BASE),
    "centaur": {**_upper_body("kaykit_centaur", _HORSE_BASE),
                "gallop": _entry("loop", "gallop", (_MOUNT, A_ + "Gallop", "quaternius_animal"),
                                 kk("idle", "kaykit_centaur")),
                "kick": _entry("attack", "hind kick", (_MOUNT, A_ + "Attack_Kick", "quaternius_animal"),
                               kk("idle", "kaykit_centaur"))},
    "wraith": _upper_body("kaykit_wraith", _GHOST_BASE),
    "crawler": {name: _entry(kind, note, ("cr_rat", f"RatArmature|Rat_{clip}", "rat"))
                for name, clip, kind, note in (("idle", "Idle", "loop", "idle"), ("walk", "Walk", "loop", "scurry"),
                                               ("bite", "Attack", "attack", "bite"), ("jump", "Jump", "attack", "leap"),
                                               ("death", "Death", "death", "death"))},
    "crustacean": {name: _entry(kind, note, ("n00U", f"SpiderArmature|Spider_{clip}", "spider_crab"))
                   for name, clip, kind, note in (("idle", "Idle", "loop", "idle"), ("walk", "Walk", "loop", "walk"),
                                                  ("pinch", "Attack", "attack", "claws up, snap down"),
                                                  ("jump", "Jump", "attack", "leap"),
                                                  ("death", "Death", "death", "death"))},
    "walker": {name: _entry(kind, note, ("h097", f"RobotArmature|{clip}", "robot_walker"))
               for name, clip, kind, note in (("idle", "Idle", "loop", "idle"), ("walk", "Walk", "loop", "stomp"),
                                              ("kick", "Kick", "attack", "kick"),
                                              ("shoot_big", "Shoot_Big", "attack", "cannon recoil"),
                                              ("shoot_small", "Shoot_Small", "attack", "gun burst"),
                                              ("death", "Death", "death", "collapse"))},
})
REF_MOTIONS["mounted_flyer"]["mount_cast"] = _entry(     # "cast" is the spell slot's: there the mount only hovers
    "attack", "rider raises the spell as the mount snaps its head out at the target (MOUNT_LUNGES)",
    *_DRAKE_STILL, kk("cast_raise", "kaykit_rider"))
REF_MOTIONS["spider"].update({
    "rear_strike": ("attack", "rears up on the back legs and hammers down with the front pair "
                    "(TheGameAssets spider, CC-BY-4.0)", [("n01N", "Spider_Attack_1", "gameassets_spider")]),
    "lunge": ("attack", "lunges and strikes with the front legs (TheGameAssets spider, CC-BY-4.0)",
              [("n01N", "Spider_Attack_2", "gameassets_spider")]),
})
_SPIDER_BITE_NOTE = ("bite: rocks back with the front pair cocked, then the body lunges over planted legs, front claws "
                     "and fangs thrust out ahead; held (LUNGES; Quaternius idle, CC0)")
REF_MOTIONS["spider"]["bite"] = ("attack", _SPIDER_BITE_NOTE, [("n00U", "SpiderArmature|Spider_Idle", "quaternius_spider")])
REF_MOTIONS["spider_high"] = REF_MOTIONS["spider"]     # same legs by name; the foot IK bends the arched knee
_STANCE = [(_MOUNT, A_ + "Idle", "quaternius_animal")]      # the idle a keyed lunge (LUNGES) is struck from
REF_MOTIONS["quadruped"].update({
    "bite": ("attack", "darting bite: the head and neck shoot level at the target, the chest behind them, and snap back (LUNGES)", _STANCE),
    "maul": ("attack", "mauling bite: rocks back, the chest drives over planted feet, the head snaps down (LUNGES)", _STANCE),
    "gore": ("attack", "gore: the head lifts and drops as the body drives horn or tusks in, then rips upward (LUNGES)", _STANCE),
    "paw_slam": ("attack", "rocks back on planted hind legs, forepaws cocked, and throws both out ahead along the ground (LUNGES)", _STANCE),
    "claw_punch": ("attack", "paw hook: one forepaw cocked out to its side sweeps forward and across the front (LUNGES)", _STANCE),
    "hawk": ("attack", "spit: the front rears and the head draws back, then both snap forward and down (LUNGES)", _STANCE),
    "swipe": ("attack", "tusk swipe: head cocked out to one side, then head and shoulders swept across the target (LUNGES)", _STANCE),
})


FAMILIES = sorted(f for f in RF.FAMILIES if f not in RF.STATIC)


def impact(family, poses):
    """1-based index of the fastest moment of the limb ends (tails of leaf bones)."""
    kids = set(RF.parents(family).values())
    flaps = ("wing", "tail", "tendril", "foot", "shin", "thigh")  # beat/wave all the time, or stand
    leaves = [b for b in RF.bones(family) if b not in kids and b != "root"]
    ends = [b for b in leaves if not b.startswith(flaps)] or leaves     # a ray is all wing and tail
    tips = [P.joints(family, p) for p in poses]
    speed = [max(math.dist(tips[i][b][1], tips[i - 1][b][1]) for b in ends) for i in range(1, len(tips))]
    return speed.index(max(speed)) + 2


def _complete(poses):
    """Every pose keys every bone the clip moves anywhere (rest = zeros): an empty rest key
    would let Blender hold the previous value and end the clip off rest."""
    zero = (0.0, 0.0, 0.0, 0.0, 0.0)
    bones = sorted({bone for pose in (poses.values() if isinstance(poses, dict) else poses) for bone in pose})

    def fill(pose):
        return {bone: P.pad(pose.get(bone, zero)) for bone in bones}
    return {k: fill(v) for k, v in poses.items()} if isinstance(poses, dict) else [fill(v) for v in poses]


_KK_NAMES = {}
for _name, (_capture, _clip, *_) in _KK.items():
    _KK_NAMES.setdefault((_capture, _clip), _name)        # the first motion on a clip: a rider's "slice", "lance"
_BEAST_LEGS = ("leg", "thigh.", "shin.", "foot.")
_BEAST_TORSO = ("spine.2", "spine.1", "body", "pelvis")


def _strike(layers, name):
    """(strike, map) of the layer that is a KayKit strike on a pair of arms (rig_strike), or None.
    The strike is the motion's own name where rig_strike has it, else the first motion made on
    that clip (a rider's "lance" is stab_2h)."""
    for capture, clip, map_name, *_ in layers:
        found = name if name in RS.STRIKES and _KK.get(name, ())[:2] == (capture, clip) else _KK_NAMES.get((capture, clip))
        if found in RS.STRIKES and _limbs(RT.MAPS[map_name]["bones"]):
            return found, map_name
    return None


def _limbs(bones):
    """{side: (upper, fore)}: our bones on the reference's arms (a ghoul's forelegs too), or None."""
    out = {}
    for s in "lr":
        upper = [b for b, pair in bones.items() if pair == (f"upperarm.{s}", f"lowerarm.{s}")]
        fore = [b for b, pair in bones.items() if pair == (f"lowerarm.{s}", f"hand.{s}")]
        if not upper or not fore:
            return None
        out[s.upper()] = (upper[0], fore[0])
    return out


_GUNS = ("shoot_1h", "shoot_2h", "burst_1h", "burst_2h", "hipfire_sweep", "shoot_braced")     # KayKit holds these in the right hand
_BOWS = ("bow", "bow_up")                                                     # and the bow in the left
_KICK = {0: 0.0, 2: 0.0, 3: 1.0, 5: 0.6, 9: 0.0}       # samples from the shot: share of the recoil
# a braced crossbow (shoot_braced: the arms do not move): the trunk leans in over the stock to aim, then the kick
_BRACED = {0: 0.0, 1: -0.5, 2: -0.5, 3: 1.4, 5: 0.8, 9: 0.0}
# samples from the shot (rig_strike's contact): an archer leans back on the draw and snaps forward loosing (these were
# counted from the clip's start for a contact on sample 5: with the contact on 7 the snap came two samples before the shot)
_LOOSE = {-7: 0.0, -4: 0.7, -1: 1.0, 0: -0.8, 2: -0.3, 5: 0.0}
# and stands side-on: the torso turns the bow shoulder at the target as the bow comes up, stays through the hold and the
# follow-through (rig_strike.FOLLOW) and squares up as the bow comes down; the head stays on the target
_SIDE_ON = {-7: 0.0, -5: 0.55, -3: 1.0, RS.FOLLOW: 1.0, 8: 0.0}
SIDE_ON = 58.0      # degrees: all the way (90) the string arm crosses behind the head from the match camera
_PAN = {0: 0.0, 1: -0.7, 4: -1.0, 7: 0.0, 10: 1.0, 12: 0.8, 14: -0.3, 17: 0.0}    # a sweep from the hip (rig_strike._SWEEP's beats)


def _share(table, i):
    return P.pad(P.sample({at: {"k": (share, 0, 0, 0)} for at, share in table.items()}, i)["k"])[0]


def _side_on(family, poses, torso, shoulder, hit):
    """The poses with the torso turned about its own axis so that `shoulder` (the bow arm's upper bone) leads at the
    target, by _SIDE_ON around the sample `hit`; the head is turned back by as much, so it looks where it looked."""
    def lead(turn):     # how far ahead (-y) of the torso the shoulder is with the torso turned
        js = P.joints(family, {torso: (0.0, turn, 0.0, 0.0)})
        return js[torso][0][1] - js[shoulder][0][1]
    sign = 1.0 if lead(10.0) > lead(-10.0) else -1.0
    head = "head" if RF.parents(family).get("head") == torso else None
    out = []
    for i, pose in enumerate(poses):
        turn = sign * SIDE_ON * _share(_SIDE_ON, i - hit)
        rx, ry, *rest = P.pad(pose.get(torso, ()))
        pose = {**pose, torso: (rx, ry + turn, *rest)}
        if head:
            hx, hy, *more = P.pad(pose.get(head, ()))
            pose[head] = (hx, hy - turn, *more)
        out.append(pose)
    return out


def _swayed(family, poses, torso, name, armed, bow=None):
    """What the torso adds to a shot the arms alone do not show: an archer leans back on the draw and
    snaps forward on the release, side-on to the target when a hand carries the bow (`bow`: that arm's upper bone;
    a bow skinned to the body stays square, it is aimed by the body); a sweep from the hip turns the torso with
    the barrel, all the way for a gun the hands do not carry (it is skinned to the body: the torso's turn is its only pan)."""
    if name in _BOWS:
        hit = RS.STRIKES[name]["contacts"][0]
        table, axis, gain = {hit + at: share for at, share in _LOOSE.items()}, 0, 9.0 * _probe(family, torso, 0)
    elif name == "hipfire_sweep":           # in the hands: the shoulders follow the barrel the arms pan
        table, axis, gain = _PAN, 1, 14.0 if armed else 30.0
    else:
        return poses
    out = []
    for i, pose in enumerate(poses):
        turn = list(P.pad(pose.get(torso, ())))
        turn[axis] += gain * _share(table, i)
        out.append({**pose, torso: tuple(turn)})
    return _side_on(family, out, torso, bow, hit) if name in _BOWS and bow else out


def _held(family, poses, name, layers, grip):
    """A shot's poses for the hand that holds the gun or the bow (mirrored when it is not KayKit's),
    a gun's with a recoil that reads: the torso is thrown back and the body shoved, then settles."""
    found = next(((RT.MAPS[m], _limbs(RT.MAPS[m]["bones"])) for c, cl, m, *_ in layers if (c, cl) == _KK.get(name, ())[:2]), None)
    if name not in _GUNS + _BOWS or found is None or found[1] is None:
        return poses
    layer, limbs = found
    main = RS.hands({"hands": "one"}, dict(grip or ()))[1] if grip and any(b for s, b in grip if not s.startswith(("axis.", "own.", "face.", "limb."))) else None
    if name in _BOWS and main == "R" and all(b.endswith((".L", ".R")) for limb in limbs.values() for b in limb):
        poses = [RS.mirror(pose, layer["bones"]) for pose in poses]
    torso = next((b for b, pair in layer["bones"].items() if pair == ("spine", "head")), None)
    bow = limbs[main][0] if main and name in _BOWS else None
    poses = _swayed(family, poses, torso, name, main is not None, bow) if torso else poses
    if name in _BOWS or torso is None:
        return poses
    carried = layer.get("still_root") and family not in RF.HOVER      # a rider on legs: the mount stands; in the air it is shoved
    back, shove = 14.0 * _probe(family, torso, 0), 0.0 if carried else -(0.20 if name == "shoot_braced" else 0.14) * RF.top(family)
    out = []
    for i, pose in enumerate(poses):
        k = _share(_KICK, i)
        rx, *rest = P.pad(pose.get(torso, ()))
        lift = P.pad(pose.get("root", ()))
        lean = _share(_BRACED, i) if name == "shoot_braced" else k
        out.append({**pose, torso: (rx + back * lean, *rest), "root": (*lift[:3], lift[3] + shove * k, lift[4])})
    return out


def _spun(poses, hit):
    """A spin: the whole body turns once on the spot while the weapon is out (the reference's turn
    is lost by a retarget that only aims bones)."""
    out = []
    for i, pose in enumerate(poses):
        t = min(max((i - hit + 2) / 9.0, 0.0), 1.0)
        rx, ry, rz, *rest = P.pad(pose.get("root", ()))
        out.append({**pose, "root": (rx, ry + 360.0 * t * t * (3 - 2 * t), rz, *rest)})
    return out


def _stance(family, carry=None, grip=None):
    """The pose a strike's arms start from and return to: the family's idle. A rider's arms are held at the unit's own
    rest by the one role a riding family has (ROLES "rider", idle and walk): its strikes start and end there too, not in
    the reference rider's idle, which no unit of the family ever shows (the weapon jumped at both ends of every clip).
    `carry`: the unit's own idle when it is a standing role loop ("idle_fwd", "idle_shoulder": ROLES): the arms that
    role holds wait as IT holds them, for the same reason (a rifle levelled in the idle dropped to the family's hanging
    arm on the first and the last frame of every shot)."""
    idle = motion(family, DEFAULTS[family]["idle"])["clip"][0]
    if _has_role(family, RIDER_ROLES[0]):
        return {**idle, **{bone: (0.0,) * 5 for bone in _role_arms(family, "both", None)}}
    role = role_of(carry or "")
    if not role or not _has_role(family, role[1]):
        return idle
    held = _role(family, carry, dict(grip or ()))["clip"][0]
    return {**idle, **{bone: held[bone] for bone in _role_arms(family, "both", None) if bone in held}}


def _struck(family, poses, name, map_name, grip, soft=1.0, carry=None):
    """The reference's poses with the body's step and lean scaled down and the strike's arms keyed
    on the unit's weapons (rig_strike): the motion mirrored for a weapon in the left hand, the arms
    from and back to the idle stance. Returns (poses, contact sample, samples cut from the start)."""
    spec, layer = RS.STRIKES[name], RT.MAPS[map_name]
    bones, grip = layer["bones"], dict(grip or ())
    limbs = _limbs(bones)
    legs = [b for b in bones if b.startswith(("thigh.", "shin.", "foot."))] + ["root"]
    torso = next((b for b, pair in bones.items() if pair == ("spine", "head")), None)
    poses = RS.calm(family, poses, [] if layer.get("still_root") else legs, torso, spec.get("root", RS.ROOT_MAX))
    sided = all(b.endswith((".L", ".R")) for limb in limbs.values() for b in limb)
    if sided and spec["hands"] in ("one", "two", "off", "free") and RS.left_handed(spec, grip):
        poses = [RS.mirror(pose, bones) for pose in poses]
    idle = _stance(family, carry, grip)
    role = role_of(carry or "")
    if role and _has_role(family, role[1]) and ROLES[role[1]]["hold"] == "both" and spec["hands"] == "one":
        spec = {**spec, "free": "stance"}       # the other hand is held too (a shield, a fist ahead): it waits as held
    if role and _has_role(family, role[1]) and ROLES[role[1]].get("wide") and "wide" in spec:
        spec = {**spec, "rider": spec["wide"]}
    out, hit = RS.arms(family, poses, spec, grip, idle, limbs, soft)
    if spec.get("cock"):
        out = RS.cocked(family, out, limbs, grip, hit, spec["cock"])
    if name == "spin_2h" and not layer.get("still_root"):
        out = _spun(out, hit)
    if name == "jump_chop" and not layer.get("still_root"):
        out = _leapt(family, out, hit)
    if name in _THRUSTS and torso:
        out = _thrust(family, out, torso, hit, _THRUSTS[name], not layer.get("still_root"))
    if (map_name == "kaykit_rider" and family in RF.HOVER) or family == "harpy":
        out = _glided(out, HARPY_WINGS["strike"] if family == "harpy" else RIDER_WINGS)
    return out, hit, len(poses) - len(out)


# a staff caster's shot (staff_aim): the trunk sits back on the wound-up staff, leans into the thrust and the body comes
# a step's worth along the ground with it (what the match camera reads), rocks back on the recoil and settles. Samples
# from the contact: share of THRUST_LEAN degrees and of THRUST_STEP body heights, forward
_THRUSTS = {"staff_aim": {-4: 0.0, -2: -0.3, 0: 1.0, 1: 1.0, 3: 0.35, 5: 0.5, 9: 0.4, 13: 0.0}}
THRUST_LEAN, THRUST_STEP = 12.0, 0.04


def _thrust(family, poses, torso, hit, table, step):
    """The poses with the trunk leaned into a thrust and (`step`: the body stands on its own legs) the root carried
    forward with it, by a _THRUSTS table around the contact sample `hit`."""
    lean, ahead = -THRUST_LEAN * _probe(family, torso, 0), THRUST_STEP * RF.top(family) if step else 0.0
    table = {hit + at: share for at, share in table.items()}
    out = []
    for i, pose in enumerate(poses):
        k = _share(table, i)
        rx, *rest = P.pad(pose.get(torso, ()))
        root = P.pad(pose.get("root", ()))
        out.append({**pose, torso: (rx + lean * k, *rest), "root": (*root[:3], root[3] + ahead * k, root[4])})
    return out


RIDER_WINGS = 0.6       # share of its wing beat a flying mount keeps while its rider strikes
HARPY_WINGS = {"idle": 0.22, "walk": 0.42, "strike": 0.25}  # Dragon_Flying folds ~154 deg; upright harpies need a calmer beat
# share of its beat a flyer's wings keep through its own strike (bite, breath, spit, peck, a mount's recoil). Was 0.2,
# and wings swept back by the strike's aims were HELD there: in the game a flyer is mostly attacking, so its wings
# stood still (playtest alpha-19: "dragões e outros voadores não batem asa"). Now the beat also rides on the sweep
# (_ridden), still only at the contact itself, so the head still leads the wings there
FLYER_WINGS = 0.6


def _glided(poses, scale=RIDER_WINGS):
    """A flying mount under a striking rider holds its wings near the first pose: at full beat the
    wings are the motion and the rider's weapon, a few pixels long, is lost behind them. A harpy's
    own clips too: Dragon_Flying folds 154 deg, sweeping upright wings through the chest or floor."""
    first = poses[0]
    return [{bone: RS._toward(P.pad(v), P.pad(first.get(bone, ())), scale) if bone.startswith("wing") else v
             for bone, v in pose.items()} for pose in poses]


def _stood(family, poses):
    """A beast's strike on the spot (a bite): its lunge and lean scaled down as a biped's are
    (rig_strike.calm), legs with it. Legs on foot IK are held by _from_ref instead."""
    names = RF.bones(family)
    torso = next((b for b in _BEAST_TORSO if b in names), None)
    if torso is None:
        return poses
    return RS.calm(family, poses, [b for b in names if b.startswith(_BEAST_LEGS)] + ["root"], torso, BEAST_REACH)


BEAST_REACH = 0.3       # body heights a beast's chest may drive forward in a bite or a butt: its body is the weapon
_SNAP = {-5: 0.0, -3: 45.0, -2: 55.0, 0: -70.0, 2: -65.0, 7: 0.0}      # samples from the bite: head pitch


_DART = {1: 0.0, 3: 1.0, 4: 1.0, 6: -1.0, 8: -1.0, 14: 0.0}     # sample: neck reared (+) or thrust out and down (-)
_DART_TURN = {"neck.1": (22.0, -24.0), "neck.2": (18.0, -20.0), "head": (14.0, -26.0), "jaw": (-30.0, -22.0)}


def _dart(family, poses):
    """A necked beast's bite or breath, keyed in place of the reference's neck (stacking a snap on it
    folds the neck): the neck and head rear back, thrust forward and down with the jaw open and
    hold; the wings only flare (their beat scaled down about the first pose)."""
    first, out = poses[0], []
    for i, pose in enumerate(poses):
        k = P.pad(P.sample({at: {"k": (v, 0, 0, 0)} for at, v in _DART.items()}, i)["k"])[0]
        pose = dict(pose)
        for bone, (back, out_) in _DART_TURN.items():
            if bone in RF.bones(family):
                base = P.pad(first.get(bone, ()))
                pose[bone] = (base[0] + (back if k > 0 else -out_) * k * _probe(family, bone, 0), *base[1:])
        for bone in (b for b in pose if b.startswith("wing")):
            pose[bone] = RS._toward(P.pad(pose[bone]), P.pad(first.get(bone, ())), FLYER_WINGS)
        out.append(pose)
    return out


# A beast's strike keyed over its idle stance, where the reference's own does not survive our meshes
# (a wolf's lunge folds a bear in two, the dragon's neck at twice its turn pitches a drake flat):
#   "root":  body heights the body is drawn back, driven forward at the hit, and where it is after it
#   "turns": {bone: (wound up, struck[, after])} from the stance (the idle holds the head as the model draws
#            it, rig_retarget._NOD; a head turn of a necked beast offsets its neck's dive, so the head ends
#            forward and a little down at the target): readable pitch in degrees, or
#            (pitch, side, twist, fwd, stretch along the bone)
#   "aims":  {bone: (wound up, struck[, after])} world directions (x, forward is -y, up) the bone points
#            in at that beat, None = as the stance has it: a paw hooked across the front, wings swept back
#   "stay":  the legs (name prefixes) whose feet stay where the stance put them, by two-bone IK: the body
#            is the weapon and reaches over them ("feet": the same by turning the upper bone only)
#   "wings": share kept of the wing beat about the stance (wings an aim does not key)
#   "beats": the samples of each beat where the strike is not _BEATS'
# The game camera looks down on the units from 56 degrees (CameraMath.hpp): a strike reads there by how
# far it travels along the ground toward the target and by how long it stays out, hardly by how far a
# head dips or a paw is raised. So every strike is a short pull-back, a reach of about half a body
# length by the contact (sample _LUNGE_HIT, frame CONTACT), the reached pose HELD eight samples (nine
# frames, 0.38 s: three frames of a 640x360 capture, whose frames are 0.13 s apart), and a slower
# return; the clip is 1.1 s, inside the units' cooldowns (ClipPlayer speeds a longer clip up).
_BEATS = {"stance": (0, 21), "wound": (2, 3), "struck": (5,), "after": (13,)}      # samples of a 24-sample clip
_LUNGE_HIT = 5
_LUNGE_FRAMES = 26      # a lunge's clip: the contact on frame CONTACT (_early), held nine frames, home on 24
_DART_BEATS = {"stance": (0, 19), "wound": (2, 3), "struck": (5,), "after": (13,)}     # held as long, back faster
_NECK_OUT = {"neck.1": (14, (-46, 0, 0, 0, 0.05)), "neck.2": (10, (-14, 0, 0, 0, 0.05))}    # reared, then thrown out level
_WINGS_BACK = {bone: (None, d) for bone, d in _swept().items()}
_PAWS_OUT = {f"leg{n}.{part}": tuple((side * d[0], d[1], d[2]) for d in beats)
             for n, side in ((1, 1), (2, -1))
             for part, beats in (("upper", ((0.25, -0.55, 0.60), (0.15, -1.00, -0.25))),
                                 ("lower", ((0.10, -0.90, 0.30), (0.05, -1.00, -0.35))))}
_PAWS_SLAM = {f"leg{n}.{part}": tuple((side * d[0], d[1], d[2]) for d in beats)       # raised high, then down ahead
              for n, side in ((1, 1), (2, -1))
              for part, beats in (("upper", ((0.25, -0.35, 0.90), (0.15, -0.70, -0.70))),
                                  ("lower", ((0.20, -0.60, 0.75), (0.05, -0.55, -0.83))))}
_PAW_HOOK = {"leg1.upper": ((0.90, -0.10, -0.30), (0.25, -0.95, -0.15), (-0.20, -0.95, -0.20)),      # out to its side,
             "leg1.lower": ((0.95, 0.10, -0.10), (-0.35, -0.90, -0.10), (-0.70, -0.65, -0.15))}     # hooked across the front
# a drake's claw (its spell): both fore claws cocked up ahead of the chest, then raked down across the front; the wings
# mantled out wide and flat on the strike (the breath and the bite sweep them back along the body). The aims are solved
# on the FAMILY's wing, which rests level out to the side, and the unit gets the turn on its own: every drake's wing is
# modelled raised, so the family's is aimed down-out to lay the unit's out level
_CLAW_RAKE = {f"leg{n}.{part}": tuple((side * d[0], d[1], d[2]) for d in beats)
              for n, side in ((1, 1), (2, -1))
              for part, beats in (("upper", ((0.35, -0.55, 0.75), (0.05, -0.90, -0.40), (0.05, -0.85, -0.50))),
                                  ("lower", ((0.25, -0.85, 0.45), (-0.45, -0.70, -0.55), (-0.45, -0.65, -0.60))))}
_CLAW_AIMS = {**_CLAW_RAKE, **{f"wing{n}.upper": (None, (side * 0.85, 0.35, 0.30)) for n, side in ((1, 1), (2, -1))}}
_SPIDER_BITE = {"root": (-0.14, 0.60, 0.56), "stay": _SPIDER_STAND,
                "turns": {"body": (8, -6), "head": (6, -16)},
                "aims": {bone: (_fore(_FORE_UP)[bone], d) for bone, d in _fore(_FORE_OUT).items()}}
LUNGES = {
    "quadruped": {
        "bite": {"root": (-0.14, 0.52, 0.52), "stay": _FOUR, "beats": _DART_BEATS,
                 "turns": {"spine.2": (8, -4), "head": (18, -8), "jaw": (-34, -30, 0)}},
        "maul": {"root": (-0.12, 0.46, 0.46), "stay": _FOUR,
                 "turns": {"spine.2": (6, -8), "head": (40, -16, -20)}},
        "gore": {"root": (-0.14, 0.50, 0.44), "stay": _FOUR,
                 "turns": {"spine.2": (-8, -8, 8), "head": (12, -24, 6)}},
        # the reach is short and back by sample 19: held out to the end of the clip, the body snapped back on the loop
        "hawk": {"root": (-0.22, 0.42, 0.14), "stay": _FOUR,
                 "beats": {"stance": (0, 19), "wound": (2, 3), "struck": (5,), "after": (10,)},
                 "turns": {"root": (16, -8), "spine.2": (16, -10), "head": (16, -2, 0)}},
        # a second strike for a beast that already gores: where the gore drives straight in, this one crosses the front
        # (the body's yaw and the head's own side turn), which is what tells them apart from above
        "swipe": {"root": (-0.06, 0.32, 0.30), "stay": _FOUR,
                  "beats": {"stance": (0, 21), "wound": (2, 3), "struck": (5,), "after": (8, 14)},
                  "turns": {"root": ((0, 0, 20), (0, 0, 2), (0, 0, -22)),
                            "head": ((-8, 30, 0), (-14, 4, 0), (-6, -36, 0))}},
        # rears on the hind legs (the body pitched up AND risen over them, the tail lifted off the floor: pitched alone it
        # sat back on its haunches) with both forepaws raised high, then the front comes down and the paws slam the
        # ground ahead (the root pitched 14 degrees and the paws swung forward read as a hop and a belly-flop)
        "paw_slam": {"root": (-0.10, 0.30, 0.28), "stay": _HIND, "aims": _PAWS_SLAM,
                     "turns": {"root": ((38, 0, 0, 0, 0.25), -2), "tail.1": (-35, 0), "head": (-10, 16)}},
        # the shoulder turns into the hook (the root's yaw), the paw's arm stretched a little past its length
        "claw_punch": {"root": (-0.08, 0.42, 0.42), "stay": ("leg2",) + _HIND, "aims": _PAW_HOOK,
                       "turns": {"root": ((0, 0, 12), (0, 0, -14), (0, 0, -18)), "head": (6, -10),
                                 "leg1.lower": (0, (0, 0, 0, 0, 0.10))}},
    },
    "drake": {
        "breath": {"root": (-0.10, 0.36, 0.32), "wings": FLYER_WINGS, "aims": _WINGS_BACK,
                   "turns": {**_NECK_OUT, "head": (-6, 40), "jaw": (-6, -40)}},
        "bite": {"root": (-0.08, 0.36, 0.30), "wings": FLYER_WINGS, "aims": _WINGS_BACK,
                 "turns": {**_NECK_OUT, "head": (0, 40), "jaw": (-34, -30, 0)}},
        # a ram (n01B/n01D's spell): the neck rears with the head tipped back, then the head is driven down and out,
        # brow first, the body thrown in behind it; no jaw
        "headbutt": {"root": (-0.12, 0.44, 0.36), "wings": FLYER_WINGS, "aims": _WINGS_BACK,
                     "turns": {**_NECK_OUT, "head": (-16, 34)}},
        # a small body under tall wings: the head alone is a few pixels, so the body rears and dives with it
        "spit": {"root": (-0.14, 0.40, 0.34), "wings": FLYER_WINGS, "aims": _WINGS_BACK,
                 "turns": {"root": (10, -8), **_NECK_OUT, "head": (-6, 48), "jaw": (-6, -40)}},
        # the drake's spell (claw): the breath/bite/spit sweep the wings BACK and thrust the head; this one must not
        # read as either, nor as the wing beat it replaced (a forelegs chop under the flap: from above only the flap
        # showed): it rears with the wings raised high, then dives along the ground with both fore claws raking down
        # across the front and the wings mantled OUT wide and flat, the head snapping in low between the claws
        "claw": {"root": (-0.12, 0.46, 0.40), "wings": FLYER_WINGS, "aims": _CLAW_AIMS, "ride": 0.2,
                 "turns": {"root": (12, -14), **_NECK_OUT, "head": (-10, 46), "jaw": (-30, -8)}},
    },
    "bird": {
        "bite": {"root": (-0.06, 0.36, 0.30), "wings": FLYER_WINGS, "aims": _WINGS_BACK,
                 "turns": {"root": (6, -10), "neck.1": (14, -34), "neck.2": (10, -14), "head": (8, -8)}},
    },
    "spider": {"bite": _SPIDER_BITE},
    "spider_high": {"bite": _SPIDER_BITE},
}
LUNGES["mounted_flyer"] = LUNGES["drake"]      # the same body under a rider
# The MOUNT's strike under its rider's, by the rider's motion (_mount_strike): from the game camera a rider's weapon
# is a few pixels, so the mount carries the hit along the ground on the rider's contact: it drives its head in under
# a chop, sweeps head and shoulders across the front under a slice, charges under a lance, and a flying mount is thrown
# back by a shot. "sweep": samples after the contact by which the "after" pose is reached (default: held).
_MOUNT_GORE = {"root": (-0.10, 0.40, 0.36), "stay": _FOUR,
               "turns": {"spine.2": (-6, -6, 4), "head": (-14, -22, 6)}}
# (the sweep goes the way the rider's cut does, from the right, the weapon's side, across: swept the other way, the
# mount's head swung into the blade held ahead on that side, a rhino's through a spear)
_MOUNT_SWIPE = {"root": (-0.06, 0.30, 0.28), "stay": _FOUR, "sweep": 3,
                "turns": {"root": ((0, 0, -9), (0, 0, 0), (0, 0, 12)), "head": ((-6, -24, 0), (-12, -4, 0), (-6, 28, 0))}}
_MOUNT_CHARGE = {"root": (-0.14, 0.50, 0.45), "stay": _FOUR, "turns": {"spine.2": (6, -6), "head": (14, -16)}}
# a flying mount under a gun: it noses in on the aim and the shot throws it back along the ground (a neck snapped out
# and held reads as a hover from above: the rifle is a few pixels), most of the way home four samples later
_MOUNT_RECOIL = {"root": (0.10, -0.60, -0.10), "sweep": 4, "wings": FLYER_WINGS, "aims": _WINGS_BACK,
                 "turns": {"root": (-4, 10, 0), **_NECK_OUT, "head": (0, 30)}}
# a flying mount under a rider's javelin or mount_cast (o009): drives forward with neck/head snap while its wings keep
# beating smoothly through wind-up, strike and recovery (sweeping wings back with _WINGS_BACK and holding to last-3
# snapped the wings between tucked and swept-back and froze them mid-air for half the clip)
_MOUNT_FLYER_DRIVE = {"root": (-0.10, 0.34, 0.14), "sweep": 2, "hold": 4, "wings": 0.9,
                      "turns": {**_NECK_OUT, "head": (-6, 40), "jaw": (-6, -40)}}
MOUNT_LUNGES = {
    "mounted": {"chop": _MOUNT_GORE, "slice": _MOUNT_SWIPE, "lance": _MOUNT_CHARGE},
    # under a throw the mount drives in with the arm (a hover under a thrown hammer: only the rider's arm moved, a few pixels)
    "mounted_flyer": {"shoot": _MOUNT_RECOIL, "mount_cast": _MOUNT_FLYER_DRIVE, "throw": LUNGES["drake"]["breath"],
                      "javelin": _MOUNT_FLYER_DRIVE},
    "bird_rider": {"shoot": LUNGES["bird"]["bite"]},
}
FITTED = {"quadruped": 1.25, "spider": 0.95, "spider_high": 0.95, "hydra": 1.0, "drake": 1.2, "wyrm": 0.9, "ray": 1.2,
          "bird": 1.5, "crawler": 0.65}
"""Families whose strikes are a reach along the ground, with the length in metres of the body their
travel was drawn for (about half of it): anim_refresh measures the unit against it (fit), so a long
beast travels in proportion to its own length and a short-legged one still has its feet solved."""


def _unit(v):
    n = math.sqrt(sum(c * c for c in v)) or 1.0
    return tuple(c / n for c in v)


def _aimed(family, pose, aims, soft=1.0):
    """`pose` with each bone of `aims` ({bone: world direction or None}) pointed that way, `soft` of
    the way from where the pose has it."""
    aims = {bone: d for bone, d in aims.items() if d is not None and bone in RF.bones(family)}
    if not aims:
        return pose
    now, targets = P.joints(family, pose), {}
    for bone, want in aims.items():
        head, tail = now[bone]
        have = _unit([t - h for h, t in zip(head, tail)])
        targets[bone] = _unit([a + (b - a) * soft for a, b in zip(have, _unit(want))])
    return P.repose(family, pose, targets)


def _knee_side(hip, knee, foot):
    """The direction a leg's knee stands off the line from hip to foot (forward when it is straight)."""
    line = _unit([f - h for h, f in zip(hip, foot)])
    off = [k - h for h, k in zip(hip, knee)]
    along = sum(a * b for a, b in zip(off, line))
    side = [o - along * c for o, c in zip(off, line)]
    return _unit(side) if math.sqrt(sum(c * c for c in side)) > 1e-3 else (0.0, -1.0, 0.0)


def _reached(family, pose, want, uppers):
    """`pose` with each leg of `uppers` bent (two-bone IK) so its foot is where `want` (joints) has it."""
    now, targets = P.joints(family, pose), {}
    for upper in uppers:
        lower = upper.replace(".upper", ".lower")
        (hip, knee), foot = want[upper], want[lower][1]
        at = now[upper][0]
        bent, end = P.two_bone(at, foot, math.dist(hip, knee), math.dist(knee, foot), _knee_side(hip, knee, foot))
        targets[upper] = tuple(b - a for a, b in zip(at, bent))
        targets[lower] = tuple(e - b for b, e in zip(bent, end))
    return P.repose(family, pose, targets)


def _stay(family, pose, stance, legs, stride=1.0):
    """`pose` with the legs of `legs` (name prefixes) reaching for the feet of `stance`: the body moves
    and the feet stay put, the legs stretching behind it (out of reach they straighten and the foot
    drags). `stride` scales the body's travel the legs are solved for: a unit with legs half the
    family's length travels twice as far in leg lengths (anim_refresh.fit). The pose is solved at the
    height plant will give it."""
    uppers = [b for b in RF.bones(family) if b.startswith(tuple(legs)) and b.endswith(".upper")] if legs else []
    if not uppers:
        return pose
    want, floor = P.joints(family, stance), lowest(family, {})
    rx, ry, rz, lift, up = P.pad(pose.get("root", ()))
    base = P.pad(stance.get("root", ()))[3]
    far = {**pose, "root": (rx, ry, rz, base + (lift - base) * stride, up)}
    for _ in range(1 if family in RF.HOVER else 6):
        far = _reached(family, far, want, uppers)
        if family not in RF.HOVER:
            level = {**far, "root": (*far["root"][:4], 0.0)}
            far["root"] = (*far["root"][:4], floor - lowest(family, level) + max(up, 0.0))
    return {**pose, **{b: far[b] for u in uppers for b in (u, u.replace(".upper", ".lower"))}}


def _planted(family, pose, stance, legs):
    """`pose` with the upper bone of each of `legs` (name prefixes) turned until its foot is as far
    forward as in `stance`: the body moves over feet that stay put (plant then sets the height)."""
    want, out = P.joints(family, stance), dict(pose)
    for upper in (b for b in RF.bones(family) if b.startswith(tuple(legs)) and b.endswith(".upper")):
        lower, value = upper.replace(".upper", ".lower"), P.pad(pose.get(upper, ()))
        lo, hi = -70.0, 70.0
        ahead = P.joints(family, {**out, upper: (value[0] + hi, *value[1:])})[lower][1][1] < want[lower][1][1]
        for _ in range(12):
            mid = (lo + hi) / 2
            y = P.joints(family, {**out, upper: (value[0] + mid, *value[1:])})[lower][1][1]
            lo, hi = (lo, mid) if (y < want[lower][1][1]) == ahead else (mid, hi)
        out[upper] = (value[0] + (lo + hi) / 2, *value[1:])
    return out


def _turned(family, bone, base, turn, soft):
    """`base` (a bone's stance) plus a LUNGES turn: readable pitch, or (pitch, side, twist, fwd, stretch)."""
    pitch, side, twist, fwd, up = P.pad(turn if isinstance(turn, tuple) else (turn,))
    signs = _signs(family, bone)
    return tuple(b + a * soft for b, a in zip(base, (pitch * signs[0], twist, side * signs[1], fwd, up)))


def _beat(table, phase):
    """{bone: value at beat `phase`} of a LUNGES table whose rows may stop before the last beat."""
    return {bone: row[min(phase, len(row) - 1)] for bone, row in table.items()}


def _lunge_key(family, stance, spec, phase, soft, stride=1.0):
    """The pose of one beat of a lunge (phase 0 = wound up, 1 = struck, 2 = after) over `stance`."""
    names, pose = RF.bones(family), {}
    for bone, turn in _beat(spec["turns"], phase).items():
        if bone in names:
            pose[bone] = _turned(family, bone, P.pad(stance.get(bone, ())), turn, soft)
    rx, ry, rz, lift, up = P.pad(pose.get("root", stance.get("root", ())))
    pose["root"] = (rx, ry, rz, lift + spec["root"][phase] * RF.top(family) * soft, up)
    pose = _aimed(family, {**stance, **pose}, _beat(spec.get("aims", {}), phase), soft)
    pose = _stay(family, pose, stance, spec.get("stay", ()), stride)
    return _planted(family, pose, stance, spec.get("feet", ()))


def _lunge(family, poses, spec, soft=1.0, stride=1.0):
    """The layers' poses with the strike of `spec` (LUNGES) keyed over their first pose, the stance:
    wound up, struck and held, back to the stance. What the strike does not key (a tail, a rider)
    keeps the layers' motion; the wings keep a share of their beat."""
    stance = {bone: P.pad(v) for bone, v in poses[0].items()}
    beats = {"stance": stance, **{name: _lunge_key(family, stance, spec, phase, soft, stride)
                                  for phase, name in enumerate(("wound", "struck", "after"))}}
    keyed = {b for name in ("wound", "struck", "after") for b, v in beats[name].items() if v != stance.get(b)}
    keys = {at: {b: beats[name][b] for b in keyed} for name, ats in spec.get("beats", _BEATS).items() for at in ats}
    hit = spec.get("beats", _BEATS)["struck"][0]
    out = []
    for i, layer in enumerate(poses):
        pose = {**layer, **P.sample(keys, i)}
        for bone in (b for b in pose if b.startswith("wing")):
            if bone in keyed:       # swept by the strike's aims: the layer's beat rides on the sweep
                pose[bone] = _ridden(pose[bone], layer.get(bone, ()), stance.get(bone, P.pad(())), abs(i - hit),
                                     spec.get("ride", FLYER_WINGS))
            else:
                pose[bone] = RS._toward(P.pad(pose[bone]), stance.get(bone, P.pad(())), spec.get("wings", 0.35))
        out.append(pose)
    return out


def _ridden(keyed, layer, stance, off_hit, ride=FLYER_WINGS):
    """A wing the strike aims (swept back) with `ride` of the layer's beat about the stance laid on it, faded in
    over the two samples either side of the contact (there the sweep alone shows the head clear of the wings)."""
    k, a = P.pad(keyed), P.pad(layer)
    share = ride * min(1.0, off_hit / 2)
    return (*(k[c] + share * (a[c] - stance[c]) for c in range(3)), *k[3:])


def _staged(family, keys, m, soft, stride):
    """A hand-keyed motion's key drawings with its "aims" ({drawing: {bone: world direction}}) pointed and
    the feet of its "stay" legs held where they rest (a drawing at rest is left alone)."""
    out = {}
    for frame, pose in keys.items():
        pose = {bone: P.pad(v) for bone, v in pose.items()}
        if pose:
            pose = _aimed(family, pose, m.get("aims", {}).get(frame) or {}, soft)
            if frame not in m.get("air", ()):          # in the air the legs fly with the body
                pose = _stay(family, pose, {}, m.get("stay", ()), stride)
        out[frame] = pose
    return out


def _leapt(family, poses, hit):
    """A jumping chop leaves the ground: the body rises 0.15 of its height with the legs tucked and
    lands on the contact (plant adds an authored rise on top of the floor)."""
    out = []
    for i, pose in enumerate(poses):
        k = math.sin(math.pi * min(i / max(hit, 1), 1.0)) if i <= hit else 0.0
        pose = dict(pose)
        rx, ry, rz, lift, up = P.pad(pose.get("root", ()))
        pose["root"] = (rx, ry, rz, lift, max(up, 0.0) + 0.15 * RF.top(family) * k)
        for bone, turn in crouch(0.8 * k).items():
            if bone in RF.bones(family):
                v = P.pad(pose.get(bone, ()))
                pose[bone] = (v[0] + turn[0] * _probe(family, bone, 0), *v[1:])
        out.append(pose)
    return out


def _snap(family, poses):
    """A beast that strikes with its head shows it: the head rears, snaps down onto the target at
    the moment the body is farthest forward and holds there (the reference bites by lunging the
    whole body, which is scaled down). Returns (poses, bite sample), or (poses, None) without a head."""
    names = RF.bones(family)
    if any(b.startswith("neck") for b in names):
        return _dart(family, poses), 6
    if "head" not in names or RS.contact_free(family, poses):
        return poses, None
    lifts = [P.pad(p.get("root", ()))[3] for p in poses]
    hit = min(max(lifts.index(max(lifts)), 5), len(poses) - 3)
    sign = _probe(family, "head", 0)
    keys = {hit + at: {"head": (value * sign, 0, 0, 0)} for at, value in _SNAP.items()}
    jaw = _probe(family, "jaw", 0) if "jaw" in RF.bones(family) else 0
    out = []
    for i, pose in enumerate(poses):
        rx, *rest = P.pad(pose.get("head", ()))
        turn = P.pad(P.sample(keys, i)["head"])[0]
        pose = {**pose, "head": (rx + turn, *rest)}
        if jaw:                                 # the mouth opens as the head rears, shuts on the bite
            pose["jaw"] = (-0.6 * max(turn * sign, 0.0) * jaw, 0.0, 0.0, 0.0, 0.0)
        out.append(pose)
    return out, hit


def _mount_strike(family, poses, name, hit, soft, stride):
    """`poses` with the mount's own strike (MOUNT_LUNGES) keyed under the rider's: wound up just before the
    rider's contact sample `hit` (a rider without a keyed strike: _LUNGE_HIT), struck on it, held, home by
    the last sample. The rider's bones are not touched: the mount carries them."""
    spec = MOUNT_LUNGES.get(family, {}).get(name)
    last = len(poses) - 1
    if spec is None or last < 12:
        return poses
    at = min(max(_LUNGE_HIT if hit is None else hit, 3), last - 8)
    hold = spec.get("hold", 8)
    after = sorted({min(at + spec.get("sweep", hold), last - 3), min(at + hold, last - 3)})
    beats = {"stance": (0, last), "wound": (at - 2,), "struck": (at,), "after": tuple(after)}
    return _lunge(family, poses, {**spec, "beats": beats}, soft, stride)


def _from_ref(family, layers, count, name="", grip=None, stand=False, soft=1.0, stride=1.0, carry=None):
    """([pose] planted on the floor, contact sample of a strike or None). A strike's clip starts at
    its wind-up, so it may be shorter than `count`. `stand`: an attack that is not a leap, whose
    body is to stay on the spot."""
    got = RT.clip(family, layers, count)
    poses, hit, cut, found = _held(family, got["poses"], name, layers, grip), None, 0, _strike(layers, name)
    if name in LUNGES.get(family, ()):
        poses, hit = _lunge(family, poses, LUNGES[family][name], soft, stride), _LUNGE_HIT
    elif found:
        poses, hit, cut = _struck(family, poses, *found, grip, soft, carry)
    elif stand and not got["air"]:
        if any("legs" in RT.MAPS[layer[2]] for layer in layers):
            poses = RT.clip(family, layers, count, RS.ROOT_MAX * RF.top(family))["poses"]     # the feet stay: foot IK
        else:
            poses = _stood(family, poses)
        poses, hit = _snap(family, poses)
    poses = _mount_strike(family, poses, name, hit, soft, stride)
    full = plant(family, dict(enumerate(poses, start=1)), {i + 1 - cut for i in got["air"]})
    return [full[k] for k in sorted(full)], hit


# clip length in frames (24 fps) of the hand-keyed and today's motions, by kind
LENGTH = {"attack": 30, "spell": 36, "loop": 24, "death": 40}


# Loops that only accompany a motion (wings beating, a mount or rider standing, a snake
# swaying): the motion's length comes from the first layer that is not one of them.
COMPANIONS = {("h009", "DragonArmature|Dragon_Flying"), ("e006", "AnimalArmature|Idle"),
              ("kk_general", "Idle_A"), ("n00H", "SnakeArmature|Snake_Idle"), ("o009", "Hover"),
              ("n01P", "Armature|Apatosaurus_Idle")}


def _ref_length(layers):
    """Frames of the layer that drives the motion: the first that is not a companion loop
    (a harpy's chop runs at the chop's pace, not its wings'); all companions: the first."""
    driver = next((layer for layer in layers if (layer[0], layer[1]) not in COMPANIONS), layers[0])
    return RT.duration(driver[0], driver[1])


def _today(family):
    return RF.BIPED_ACTIONS if family == "biped" else RF.actions(family)


def names(family):
    """Every motion of a family: today's clips, the retargeted ones, the hand-keyed ones."""
    return ([f"today_{name}" for name, *_ in _today(family)] + list(REF_MOTIONS.get(family, {}))
            + [f"keyed_{name}" for name in MOTIONS.get(family, {})] + (list(PROC_TIMING) if family in PROC_FAMILIES else [])
            + [f"{base}_{role}" for base in ROLE_BASES for role in ROLES if _has_role(family, role)])


WINGED = ("drake", "harpy", "bird", "bird_rider", "mounted_flyer", "wyrm", "ray")     # flyers whose wing bones are wings


def _beaten(family, poses):
    """A hand-keyed strike or cast of a winged flyer with a share (FLYER_WINGS) of its hover beat laid over what the keys
    do with the wings (a spit sweeps them back): keyed alone, the wings stood still through every attack."""
    wings = [b for b in RF.bones(family) if b.startswith("wing")]
    if family not in WINGED or not wings:
        return poses
    beat = RT.ten(motion(family, DEFAULTS[family]["idle"])["clip"], FRAMES)
    mean = {w: [sum(P.pad(b.get(w, ()))[c] for b in beat) / len(beat) for c in range(3)] for w in wings}
    out = {}
    for i, (frame, pose) in enumerate(sorted(poses.items())):
        pose = dict(pose)
        share = FLYER_WINGS * math.sin(math.pi * i / max(len(poses) - 1, 1))     # from the stance and back to it
        for wing in wings:
            v = P.pad(pose.get(wing, ()))
            dev = [P.pad(beat[i % len(beat)].get(wing, ()))[c] - mean[wing][c] for c in range(3)]
            pose[wing] = (*(v[c] + share * dev[c] for c in range(3)), *v[3:])
        out[frame] = pose
    return out


@functools.lru_cache(maxsize=None)
def motion(family, name, rate=24, grip=None, soft=1.0, stride=1.0, carry=None):
    """{"kind", "impact", "note", "poses": {1..10: pose}, "clip": [pose] * rate, "frames":
    clip length at 24 fps} of one motion (cached: treat the result as read-only). `grip` is the
    unit's weapons ((side, blade), ...) for the strikes keyed on them (rig_strike); `stride` is the
    unit's travel in leg lengths over the family's (_stay); `carry` is the unit's idle motion, when a strike's arms
    must start from and return to a role's hold (_stance)."""
    if name in PROC_TIMING:
        return _proc(family, name, dict(grip or ()), soft, carry)
    if role_of(name) and _has_role(family, role_of(name)[1]):
        return _role(family, name, dict(grip or ()))
    if name.startswith("today_"):
        poses = next(p for n, p, *_ in _today(family) if n == name[len("today_"):])
        return {"kind": "existing", "impact": None, "note": f"today's {name[6:]} clip",
                "poses": _complete(_frames(poses)), "clip": _complete(P.strip(poses, rate)),
                "frames": max(poses) - min(poses)}
    if name.startswith("keyed_"):
        m = MOTIONS[family][name[len("keyed_"):]]
        keys = {f: {b: tuple(c * soft for c in v) for b, v in pose.items()} for f, pose in m["keys"].items()}
        poses = _complete(plant(family, _frames(_staged(family, raw(family, keys), m, soft, stride)), m.get("air", ())))
        if m["kind"] in ("attack", "spell"):
            poses = _beaten(family, poses)
        return {"kind": m["kind"], "impact": m["impact"], "note": m["note"], "poses": poses, "props": m.get("props", ()),
                "clip": _complete(P.strip(poses, rate)), "frames": LENGTH[m["kind"]]}
    kind, note, layers, *hit = REF_MOTIONS[family][name]
    full, struck = _from_ref(family, layers, rate, name, grip, kind == "attack" and family not in RF.HOVER, soft, stride,
                             carry)
    strip = RT.ten(full, FRAMES)
    auto = impact(family, strip) if kind in ("attack", "spell") else None
    out = {"kind": kind, "impact": hit[0] if hit else auto, "note": note, "poses": dict(enumerate(strip, start=1)),
           "clip": full, "frames": round(_ref_length(layers) * (len(full) - 1) / (rate - 1))}
    if name in LUNGES.get(family, ()):
        out["frames"] = _LUNGE_FRAMES
    if struck is not None:
        out["impact"], out["hit"] = min(max(2, 1 + round(struck * (FRAMES - 1) / (len(full) - 1))), FRAMES - 1), struck
    return out


def storyboard(family, motion_rate=24):
    """{name: motion(...)} for every motion of a family."""
    return {name: motion(family, name, motion_rate) for name in names(family)}


# ---------------------------------------------------------------- proc clips: the whirl and the wide swing
# The game's spin proc (Wild Swings, Whirlwind) and every cleave play a clip of the unit's own when it has one (clip_spin,
# clip_swing in data/models.tsv; src/render/ProcClips.cpp), else the whole body whirls or sweeps. These two are keyed per
# family from the weapon (arms: rig_strike) or the forelegs (a beast), not from a reference clip: frames at 24 fps and
# the share of the clip the contact falls on match the game's table (0.6 s / 0.5, 0.45 s / 0.45).
PROC_TIMING = {"whirl": (14, 0.5), "wide_swing": (11, 0.45)}
PROC_ARMS = {"biped": "kaykit_biped", "naga": "kaykit_upper", "centaur": "kaykit_centaur", "wraith": "kaykit_wraith",
             "mounted": "kaykit_rider"}
PROC_FAMILIES = (*PROC_ARMS, "quadruped")
_OUT = ((0.90, 0.10, 0.05), (0.95, 0.30, 0.0))               # hand at full reach to the side, the weapon along the arm
_WHIRL = [(-4, *_OUT), (-2, *_OUT), (0, *_OUT), (3, *_OUT)]
# standing wide arc: wound up out and AHEAD (reaching back behind the hips under a -40 deg trunk twist threw arms
# horizontally straight behind the body on brutes/mechs), sweeps wide across the front; solved on the unit's own arm
_WIDE_OUT = ((0.72, 0.26, 0.14), (0.76, 0.30, 0.20))
_MIDWAY = ((0.55, 0.72, 0.06), (0.48, 0.88, 0.02))
_FAR = ((-0.32, 0.80, 0.0), (-0.68, 0.72, -0.05))
_WIDE = [(-3, *_WIDE_OUT), (-2, (0.74, 0.20, 0.16), (0.78, 0.22, 0.20)), (-1, *_MIDWAY), (0, *_FAR), (2, *_FAR)]
# a rider's wide arc: level, from out and ahead on the weapon's side round to across the front, over the mount's head (wound
# up low behind, as it was, the blade lay a body length behind the rider and came forward down the mount's flank; keyed
# straight out to the side, the hand of a unit whose arm is modelled raised still ended behind its shoulder)
# the wind-up is raised, out and AHEAD (level and square out at the side, under a trunk twisted 40 degrees to that side,
# the blade read from the match camera as dropped behind the mount's rump)
_RIDER_OUT = ((0.62, 0.50, 0.38), (0.62, 0.62, 0.48))
_RIDER_FAR = ((0.20, 0.80, 0.15), (-0.50, 0.85, 0.10))
_RIDER_WIDE = [(-3, *_RIDER_OUT), (-2, (0.64, 0.46, 0.40), (0.66, 0.56, 0.50)), (-1, (0.60, 0.65, 0.20), (0.45, 0.88, 0.15)),
               (0, *_RIDER_FAR), (2, *_RIDER_FAR)]
# share of the swing's torso twist a rider keeps: sat in a saddle he turns a little, and what he carries on his back (a
# banner pole) turns with his trunk: at the full 85 degrees it whipped round like a second weapon, with a pop on the cut
RIDER_TWIST = 0.3
PROC_STRIKES = {"whirl": {"hands": "dual", "keys": _WHIRL, "lead": 5, "tail": 6},
                "wide_swing": {"hands": "one", "keys": _WIDE, "rider": _RIDER_WIDE, "lead": 4, "tail": 5, "own": True}}
_TWIST = {"whirl": {}, "wide_swing": {0: 0.0, 2: -40.0, 5: 40.0, 8: 45.0, 11: 0.0}}      # torso yaw by sample (degrees)
_FORELEGS = {"whirl": {0: {}, 3: {"up": (60, 35, 0)}, 11: {"up": (60, 35, 0)}, 14: {}},
             "wide_swing": {0: {}, 2: {"up": (75, 70, 0), "spin": -45}, 5: {"up": (75, -70, 0), "spin": 45},
                            8: {"up": (70, -70, 0), "spin": 45}, 11: {}}}


def _turn(table, i):
    """Degrees a {sample: degrees} table gives at sample i, eased between its keys."""
    return P.pad(P.sample({at: {"k": (0.0, deg, 0.0, 0.0)} for at, deg in table.items()}, i)["k"])[1] if table else 0.0


def _whirled(count):
    """Root yaw by sample: one full turn, eased in and out, standing still on the first and last samples."""
    return [360.0 * P._ease(min(max((i - 1) / (count - 4), 0.0), 1.0)) for i in range(count)]


def _yawed(idle, degrees):
    """The idle's root turned to `degrees` of yaw."""
    rx, _, *rest = P.pad(idle.get("root", ()))
    return (rx, degrees, *rest)


def _beast_poses(family, name, idle, count):
    """A beast's forelegs as the hands: both raised and swept (wide_swing) or held out (whirl), the spine twisting."""
    keys = {}
    for at, part in _FORELEGS[name].items():
        pose = {"spine.2": (0, 0, 0)} if "spin" not in part else {"spine.2": (0, part["spin"], 0), "head": (0, -part["spin"] / 2, 0)}
        if "up" in part:
            pose.update({"leg1.upper": part["up"], "leg2.upper": part["up"], "leg1.lower": (-25, 0, 0), "leg2.lower": (-25, 0, 0)})
        keys[at + 1] = pose
    return [{**idle, **pose} for pose in P.strip(raw(family, keys), count)]


def _proc(family, name, grip, soft, carry=None):
    """The motion dict (as `motion` returns) of a whirl or a wide swing: the idle stance with the arms keyed on the
    weapon (a beast: the forelegs), the body turning, contact on the share of the clip the game's proc table names."""
    frames, share = PROC_TIMING[name]
    count, hit = frames + 1, round(share * frames)
    idle = _stance(family, carry, grip)
    yaw = _whirled(count) if name == "whirl" else [0.0] * count
    if family in PROC_ARMS:
        layer = RT.MAPS[PROC_ARMS[family]]
        torso = next(b for b, pair in layer["bones"].items() if pair == ("spine", "head"))
        spec = {**PROC_STRIKES[name], "contacts": (hit,)}
        role = role_of(carry or "")
        if not torso.startswith("rider.") and role and _has_role(family, role[1]) and ROLES[role[1]]["hold"] == "both" and spec["hands"] == "one":
            spec = {**spec, "free": "stance"}       # same as _struck: keep a brute/fwd off-arm in guard instead of flinging it out
        flip = (-1.0 if RS.left_handed(spec, grip) else 1.0) * (RIDER_TWIST if torso.startswith("rider.") else 1.0)
        poses = [{**idle, torso: (*P.pad(idle.get(torso, ()))[:1], flip * _turn(_TWIST[name], i), *P.pad(idle.get(torso, ()))[2:]),
                  "root": _yawed(idle, yaw[i])} for i in range(count)]
        clip, _ = RS.arms(family, poses, spec, grip, idle, _limbs(layer["bones"]), soft)
    else:
        clip = [{**pose, "root": _yawed(idle, yaw[i])} for i, pose in enumerate(_beast_poses(family, name, idle, count))]
    clip = _complete(clip)
    note = {"whirl": "full-body whirl, weapon or arms held out", "wide_swing": "wide horizontal arc across the front"}[name]
    return {"kind": "attack", "impact": None, "hit": hit, "note": f"{note} (keyed, {frames / 24:.2f} s)",
            "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)), "clip": clip, "frames": frames}


# ---------------------------------------------------------------- role loops: the idle and the walk of a role
# At the match camera a unit is ~22 game pixels tall and walks two frames after it spawns: what tells a rifleman from a
# brute is where the weapon points and how the trunk leans, in the idle AND in the walk (castle_fight
# reports/model-review-final-2026-11-18.md). A unit is modelled in its role's pose (hand_unit: the arms and the weapon
# where the brief puts them, the bones on them through `joints`); `idle_<role>` / `walk_<role>` are the family's idle
# and walk with the arms that carry the pose held at the unit's own rest instead of the family's hanging swing, and the
# trunk leaned as the role stands. Legs, root and head bob stay the family's.
#   lean   degrees the torso pitches forward (the head tips back by HEAD_BACK of it, to keep looking ahead)
#   hold   the arms held at rest: "both", or "main" (the hand that holds the weapon: rig_strike.hands; the other swings)
#   swing  share of the family's own arm motion the held arms keep (a brute's hanging fists still sway)
ROLES = {
    "fwd": {"lean": 4.0, "hold": "both", "swing": 0.0},         # weapon levelled ahead in both hands: rifle, crossbow, bayonet
    "shoulder": {"lean": 0.0, "hold": "main", "swing": 0.0},    # blade or hammer resting on the shoulder, pointing back
    "shield": {"lean": 6.0, "hold": "both", "swing": 0.0},      # shield ahead of the body, weapon low behind it
    "caster": {"lean": 0.0, "hold": "main", "swing": 0.0},      # staff tilted ahead in one hand
    "brute": {"lean": 16.0, "hold": "both", "swing": 0.35},     # hunched, fists hanging ahead of the knees
    "stealth": {"lean": 12.0, "hold": "both", "swing": 0.0},    # trunk leaned in, blade ahead; no crouch (it costs height)
    "rider": {"lean": 0.0, "hold": "both", "swing": 0.0},       # a rider's arms and weapon as modelled; the mount moves
    # the same on a kodo: a mount wide and heavy, short in the leg. It walks the LUMBER gait and the rider's strikes
    # land further out (a strike's "wide" keys, where it has them)
    "kodo": {"lean": 0.0, "hold": "both", "swing": 0.0, "gait": "lumber", "wide": True},
}
ROLE_ONLY = ("harpy",)          # arms of its own but no proc strikes: the standing roles hold them over its own idle/walk
RIDER_ROLES = ("rider", "kodo")        # the roles of a family whose arms are a rider's (mounted, mounted_flyer, bird_rider)
ROLE_BASES = ("idle", "walk")
HEAD_BACK = 0.6


def role_of(name):
    """(base, role) of a role loop's name ("walk_fwd"), else None."""
    base, _, role = name.partition("_")
    return (base, role) if base in ROLE_BASES and role in ROLES else None


def _has_role(family, role):
    """A family on its own legs with arms (PROC_ARMS) has the standing roles, one with a rider has "rider"."""
    riding = any(b.startswith("rider.") and b.endswith(("arm.L", "arm.R")) for b in RF.bones(family))
    return riding if role in RIDER_ROLES else family in (*PROC_ARMS, *ROLE_ONLY) and not riding


def _role_arms(family, hold, grip):
    """The arm bones a role holds at the unit's rest."""
    main = RS.hands({"hands": "one"}, grip)[1]
    sides = ("L", "R") if hold == "both" else (main,)
    return [b for b in RF.bones(family) if b.endswith(tuple(f"arm.{s}" for s in sides))]


def _role(family, name, grip):
    """The motion dict of a role loop (see ROLES): the family's idle or walk, re-posed."""
    base, role = role_of(name)
    spec, m = ROLES[role], motion(family, DEFAULTS[family][base])
    torso = next((b for b, pair in RT.MAPS[PROC_ARMS[family]]["bones"].items() if pair == ("spine", "head")), None) \
        if family in PROC_ARMS and spec["lean"] else None
    forward = -spec["lean"] * _probe(family, torso, 0) if torso else 0.0
    back = spec["lean"] * HEAD_BACK * _probe(family, "head", 0) if torso and "head" in RF.bones(family) else 0.0
    held = _role_arms(family, spec["hold"], grip)
    clip = []
    for pose in m["clip"]:
        out = dict(pose)
        for bone in held:
            out[bone] = tuple(c * spec["swing"] for c in P.pad(pose.get(bone, ())))
        for bone, turn in ((torso, forward), ("head", back)):
            if turn:
                rx, *rest = P.pad(pose.get(bone, ()))
                out[bone] = (rx + turn, *rest)
        clip.append(out)
    clip = _complete(clip)
    return {**m, "note": f"{base} of the {role} role: {spec['hold']} arm(s) held at the unit's rest, torso {spec['lean']:.0f} deg forward",
            "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)), "clip": clip}


# A standing idle that reads from the match camera. The reference idles move a degree or two: at the size a unit is
# drawn, eight frames of it are one frozen figure. Over them goes one slow breath (the trunk tips forward and comes
# back, the head stays level) and one shift of weight (the trunk turns a little to one side and to the other); a
# mount nods and swishes its tail under a rider that breathes. The loop is played twice so the breath takes two
# seconds; nothing moves at the first sample (the strikes start from it: _stance). Arms hang from the trunk, so what
# they hold goes with it and never through it; legs and root stay, the feet do not slide.
BREATH = {"pitch": 7.0, "yaw": 7.0, "head": 0.6}        # degrees of the trunk; share of them the head takes back
MOUNT_BREATH = {"nod": 12.0, "tail": 22.0, "rider": 4.0}
ALIVE = ("biped", "naga", "centaur", "mounted")         # on their own feet or coils; hoverers and flyers already bob


def _turned_by(pose, bone, pitch=0.0, yaw=0.0, side=0.0):
    rx, ry, rz, *rest = P.pad(pose.get(bone, ()))
    return (rx + pitch, ry + yaw, rz + side, *rest)


def _alive(family, m):
    """The idle motion `m` (a family idle or a role's) with the breath and the weight shift over it, twice as long."""
    names = RF.bones(family)
    riding = "rider.spine" in names
    torso = "rider.spine" if riding else next(b for b, pair in RT.MAPS[PROC_ARMS[family]]["bones"].items() if pair == ("spine", "head"))
    head = "rider.head" if riding else "head"
    loop = m["clip"][:-1] + m["clip"]
    last = len(loop) - 1
    clip = []
    for i, pose in enumerate(loop):
        a = 2.0 * math.pi * i / last
        breath, shift = (1.0 - math.cos(a)) / 2.0, math.sin(a)
        depth = MOUNT_BREATH["rider"] if riding else BREATH["pitch"]
        pitch = -depth * breath * _probe(family, torso, 0)
        yaw = 0.0 if riding else BREATH["yaw"] * shift
        out = {**pose, torso: _turned_by(pose, torso, pitch, yaw)}
        if head in names:
            back = depth * BREATH["head"] * breath * _probe(family, head, 0)
            out[head] = _turned_by(pose, head, back * _probe(family, torso, 0) * _probe(family, head, 0), -yaw * BREATH["head"])
        if riding:
            out["head"] = _turned_by(pose, "head", -MOUNT_BREATH["nod"] * breath * _probe(family, "head", 0))
        for n, tail in enumerate(b for b in ("tail.1", "tail.2") if b in names and (riding or family == "centaur")):
            out[tail] = _turned_by(pose, tail, side=MOUNT_BREATH["tail"] * math.sin(a - 0.9 * n) / (n + 1))
        clip.append(out)
    clip = _complete(clip)
    return {**m, "note": m["note"] + "; breath and weight shift over it", "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)),
            "clip": clip, "frames": 2 * m["frames"]}


# A wraith's idle carries the arms as modelled (KayKit's Idle_A crossed blades over the chest on e00B and stuck one arm
# straight forward on n03C) while the body floats: rises and sinks twice in the two-second loop (the base slides along
# itself, a pool on the root stays on the ground), rocks gently fore-aft and side-to-side, and arms trail the bob.
FLOAT = {"bob": 0.06, "rock": 4.0, "sway": 3.0, "trail": 8.0, "trunk": 0.4}


def _floated(family, m):
    """The idle motion `m` of a wraith with the float over it, twice as long, arms carried as modelled."""
    names = RF.bones(family)
    loop = m["clip"][:-1] + m["clip"]
    last = len(loop) - 1
    k = FLOAT
    clip = []
    for i, pose in enumerate(loop):
        a = 2.0 * math.pi * i / last
        rise = k["bob"] * RF.top(family) * (1.0 - math.cos(2.0 * a)) / 2.0
        rx, ry, rz, lift, up = P.pad(pose.get("base", ()))
        out = {**pose, **{b: tuple(c * k["trunk"] for c in P.pad(pose.get(b, ()))) for b in ("spine", "head") if b in names}}
        out["base"] = (rx + k["rock"] * math.sin(a) * _probe(family, "base", 0), ry, rz + k["sway"] * math.sin(a), lift, up + rise)
        for n, side in enumerate(("L", "R")):
            arm, fore = f"arm.{side}", f"forearm.{side}"
            if arm in names:
                trail = k["trail"] * (math.sin(2.0 * a - 1.2 + 0.4 * n) + math.sin(1.2 - 0.4 * n))
                out[arm] = (trail * _probe(family, arm, 0), 0.0, 0.0, 0.0)
            if fore in names:
                out[fore] = (0.35 * k["trail"] * (math.sin(2.0 * a - 1.6 + 0.4 * n) + math.sin(1.6 - 0.4 * n)) * _probe(family, fore, 0), 0.0, 0.0, 0.0)
        clip.append(out)
    clip = _complete(clip)
    return {**m, "note": m["note"] + "; floats: bob, rock, sway, arms carried as modelled", "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)),
            "clip": clip, "frames": 2 * m["frames"]}


# A wraith's walk was the reference biped's walk on its upper body: the arms swung like a walker's (wild flailing on
# n03C, an arm hiked up against the crest on h02X: the swing is keyed for the family's hanging arm, not the unit's)
# over a base that never moved, so it slid. It hovers along: the base leans into the travel, bobs twice a loop and
# sways, the arms are carried as modelled and trail back, swaying a little out of step; the trunk keeps a share of
# the reference's walk (HOVER_WALK).
HOVER_WALK = {"lean": 9.0, "bob": 0.05, "sway": 5.0, "trail": 14.0, "swing": 5.0, "trunk": 0.4}


def _hovered(family, m):
    """The walk `m` of a wraith as a hover: base lean/bob/sway, arms trailing (pitch + is forward for the base, back
    for a hanging arm: rig_poses)."""
    names = RF.bones(family)
    last = len(m["clip"]) - 1
    k = HOVER_WALK
    clip = []
    for i, pose in enumerate(m["clip"]):
        a = 2.0 * math.pi * i / last
        out = {**pose, **{b: tuple(c * k["trunk"] for c in P.pad(pose.get(b, ()))) for b in ("spine", "head") if b in names}}
        out["base"] = (k["lean"], 0.0, k["sway"] * math.sin(a), 0.0, k["bob"] * RF.top(family) * (1.0 - math.cos(2.0 * a)) / 2.0)
        for n, side in enumerate(("L", "R")):
            if f"arm.{side}" in names:
                out[f"arm.{side}"] = (k["trail"] + k["swing"] * math.sin(a + math.pi * n), 0.0, 0.0, 0.0)
                out[f"forearm.{side}"] = (0.4 * k["trail"], 0.0, 0.0, 0.0)
        clip.append(out)
    return {**m, "note": "hovers along: base leans, bobs and sways, arms carried as modelled and trailing",
            "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)), "clip": clip}


WRAITH_LOOPS = {"idle": _floated, "walk": _hovered}      # a wraith's own idle/walk over the reference's


# A drake's idle (fly) damped Dragon_Flying's -148 deg downstroke (which stabbed wings below the feet on n010/n02A/u000)
# and adds a crisp hover bob; its walk (glide) leans forward into flight with stretched neck, swept-back gliding wing
# strokes and wide leg stride so moving clearly differs from hovering in place.
DRAKE_FLY = {"wings": 0.55, "bob": 0.06}
DRAKE_GLIDE = {"wings": 0.32, "sweep": 34.0, "pitch": 22.0, "neck": 18.0, "head": 28.0, "bob": 0.05}
STRIDE = 2.2


def _drake_fly(family, m):
    """The idle `m` of a drake: calmer hover wingbeat (never stabs below feet) with subtle vertical hover bob."""
    loop = _glided(m["clip"], DRAKE_FLY["wings"])
    last = len(loop) - 1
    bob = DRAKE_FLY["bob"] * RF.top(family)
    clip = []
    for i, pose in enumerate(loop):
        a = 2.0 * math.pi * i / last
        rx, ry, rz, lift, up = P.pad(pose.get("root", ()))
        clip.append({**pose, "root": (rx, ry, rz, lift, up + bob * (1.0 - math.cos(2.0 * a)) / 2.0)})
    return {**m, "note": m["note"] + "; hover bob, wings above floor", "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)), "clip": clip}


def _strode(family, m):
    """The walk `m` of a drake as a forward-leaning glide: pitched forward, neck stretched, wings swept back with
    shallower glide beats, legs striding wide."""
    names = RF.bones(family)
    legs = [b for b in names if b.startswith("leg")]
    loop = _glided(m["clip"], DRAKE_GLIDE["wings"])
    last = len(loop) - 1
    mean = {b: sum(P.pad(p.get(b, ()))[0] for p in loop[:-1]) / last for b in legs}
    k = DRAKE_GLIDE
    lean, neck, head = -k["pitch"] * _probe(family, "root", 0), -k["neck"] * _probe(family, "neck.1", 0), k["head"] * _probe(family, "head", 0)
    clip = []
    for i, pose in enumerate(loop):
        a = 2.0 * math.pi * i / last
        out = {**pose, **{b: (mean[b] + (P.pad(pose.get(b, ()))[0] - mean[b]) * STRIDE, *P.pad(pose.get(b, ()))[1:]) for b in legs}}
        rx, ry, rz, lift, up = P.pad(out.get("root", ()))
        out["root"] = (rx + lean + 3.0 * math.sin(2.0 * a), ry, rz, lift, up + k["bob"] * RF.top(family) * (1.0 - math.cos(2.0 * a)) / 2.0)
        if "neck.1" in names:
            out["neck.1"] = _turned_by(out, "neck.1", pitch=neck)
        if "head" in names:
            out["head"] = _turned_by(out, "head", pitch=head)
        for n, side in ((1, 1), (2, -1)):
            w = f"wing{n}.upper"
            if w in names:
                out[w] = _turned_by(out, w, side=side * k["sweep"])
        clip.append(out)
    return {**m, "note": m["note"] + "; forward glide, swept wings, wide stride", "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)), "clip": clip}


# A wyrm (n00H) rests horizontal with wide bat wings: Dragon_Flying's -166 deg forward fold swept the wingtips past its
# snout into jagged triangles covering the head. Clean up/down-out wing beats keep wings clear of the head; walk sweeps
# them further back with a lively serpentine S-wave down the spine so glide differs cleanly from hover idle.
def _wyrm_loop(family, m, glide=False):
    """The idle or walk `m` of a wyrm with clean bat-wing beats (never forward past the head) and serpentine weave."""
    names = RF.bones(family)
    last = len(m["clip"]) - 1
    spines = [b for b in names if b.startswith("spine.")]
    sweep, flap, wave, bob = (24.0, 22.0, 14.0, 0.05) if glide else (6.0, 34.0, 5.0, 0.08)
    clip = []
    for i, pose in enumerate(m["clip"]):
        a = 2.0 * math.pi * i / last
        beat = math.sin(2.0 * a)
        out = {**pose}
        rx, ry, rz, lift, up = P.pad(out.get("root", ()))
        out["root"] = (rx + (8.0 if glide else 0.0), ry + (5.0 if glide else 2.0) * math.sin(a), rz,
                       lift, up + bob * RF.top(family) * (1.0 - math.cos(2.0 * a)) / 2.0)
        for idx, sp in enumerate(spines):
            out[sp] = _turned_by(out, sp, side=wave * math.sin(a - 0.85 * idx))
        for n, side in ((1, 1), (2, -1)):
            if f"wing{n}.upper" in names:
                out[f"wing{n}.upper"] = (flap * beat, 0.0, side * (sweep - 8.0 * beat), 0.0)
            if f"wing{n}.lower" in names:
                out[f"wing{n}.lower"] = (0.7 * flap * math.sin(2.0 * a - 0.7), 0.0, side * (0.4 * sweep), 0.0)
        clip.append(out)
    clip = _complete(clip)
    return {**m, "note": m["note"] + ("; serpentine glide" if glide else "; hover beat"),
            "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)), "clip": clip}


# Upright harpies (n008, n02W, n032, n034, h04I): Dragon_Flying folds wings ~154 deg forward across chests/faces or
# into the floor, while heavy damping pinned them stiffly straight down (reading frozen/sliding). Replace the wing
# layer on idle/walk with clean out-and-back wingbeats behind the shoulders + hover bob (and breath on idle, forward
# flight lean on walk), keeping wings spread back and above the floor on every frame.
def _harpy_loop(family, m, walk=False):
    """Idle (2 s hover breath + calm beat) or walk (1 s forward hover-glide + bold out-back wingbeat) for harpies."""
    names = RF.bones(family)
    loop = m["clip"] if walk else m["clip"][:-1] + m["clip"]
    last = len(loop) - 1
    bob, lean = (0.075, -8.0) if walk else (0.055, 0.0)
    up_base, up_amp, sw_base, sw_amp = (22.0, 28.0, 22.0, 12.0) if walk else (12.0, 12.0, 14.0, 5.0)
    lo_base, lo_amp, lsw_base, lsw_amp = (14.0, 24.0, 12.0, 8.0) if walk else (8.0, 10.0, 8.0, 4.0)
    sp_sign, hd_sign = _probe(family, "spine", 0), _probe(family, "head", 0)
    clip = []
    for i, pose in enumerate(loop):
        a = 2.0 * math.pi * i / last
        w = a if walk else 2.0 * a
        beat, lag = math.sin(w), math.sin(w - 0.65)
        breath = (1.0 - math.cos(a)) / 2.0
        out = {**pose}
        rx, ry, rz, lift, up = P.pad(out.get("root", ()))
        out["root"] = (rx, ry, rz, lift, up + bob * RF.top(family) * (1.0 - math.cos(2.0 * a)) / 2.0)
        pitch = (lean - 2.0 * math.sin(2.0 * a) if walk else -4.5 * breath) * sp_sign
        yaw = 0.0 if walk else 4.5 * math.sin(a)
        out["spine"] = _turned_by(out, "spine", pitch, yaw)
        if "head" in names:
            out["head"] = _turned_by(out, "head", -0.65 * pitch * sp_sign * hd_sign, -0.6 * yaw)
        for n, s in ((1, 1), (2, -1)):
            if f"wing{n}.upper" in names:
                out[f"wing{n}.upper"] = (up_base + up_amp * beat, 0.0, s * (sw_base - sw_amp * beat), 0.0)
            if f"wing{n}.lower" in names:
                out[f"wing{n}.lower"] = (lo_base + lo_amp * lag, 0.0, s * (lsw_base - lsw_amp * lag), 0.0)
        clip.append(out)
    clip = _complete(clip)
    note = m["note"] + ("; hover-glide with out-back wingbeat" if walk else "; hover breath with calm out-back wingbeat")
    return {**m, "note": note, "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)),
            "clip": clip, "frames": m["frames"] if walk else 2 * m["frames"]}


# A naga's walk was the reference snake's tail tip wagging under a trunk that stood still: from the match camera the
# figure slid. One wave per loop runs down the tail from the body to the tip, growing, and the body weaves against
# it (the root turns and leans into the bend; the trunk takes most of the turn back so the head and what the hands
# hold stay on the heading).
SLITHER = {"tail": 8.0, "grow": 3.0, "lag": 0.9, "yaw": 7.0, "lean": 4.0, "trunk": 0.7}


def _slither(family, m):
    """The walk `m` of a naga with the wave down its tail and the weave of its body over it."""
    names = RF.bones(family)
    torso = next(b for b, pair in RT.MAPS[PROC_ARMS[family]]["bones"].items() if pair == ("spine", "head"))
    tails = [b for b in names if b.startswith("tail.")]
    last = len(m["clip"]) - 1
    clip = []
    for i, pose in enumerate(m["clip"]):
        a = 2.0 * math.pi * i / last
        yaw = SLITHER["yaw"] * math.sin(a)
        out = {**pose, "root": _turned_by(pose, "root", yaw=yaw, side=SLITHER["lean"] * math.sin(a)),
               torso: _turned_by(pose, torso, yaw=-SLITHER["trunk"] * yaw)}
        for n, tail in enumerate(tails):
            out[tail] = _turned_by(pose, tail, side=(SLITHER["tail"] + SLITHER["grow"] * n) * math.sin(a - SLITHER["lag"] * (n + 1)))
        clip.append(out)
    return {**m, "note": m["note"] + "; wave down the tail, body weaving", "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)),
            "clip": clip}


# A mount's walk was the reference animal's legs under a body, a rider and a tail that stood still (root 2 cm, trunk 1
# degree): from the match camera, with the upper legs under a barding, a pose that slid. Over it: the legs swing wider,
# the body rises and falls over them (plant: the lowest hoof stays on the floor) and rocks twice a stride, the head nods against the rock, the tail swishes
# once a stride, and the rider sits the rock out (his trunk takes it back, a beat late, the head after it).
TROT = {"legs": 1.3, "rock": 3.0, "nod": 9.0, "tail": 16.0, "rider": 0.8, "late": 0.9, "roll": 0.0, "sway": 0.0, "swing": 0.0}
# A kodo's walk (role "kodo"): on its short legs the trot showed nothing from the match camera (eight frames alike).
# It lumbers: the legs swing twice as wide, the body ROLLS from side to side and its front sways once a stride (what
# reads from above), the head swings against the sway and nods deeper, the tail lashes, the rider leans against the roll.
LUMBER = {"legs": 2.0, "rock": 4.0, "nod": 13.0, "tail": 26.0, "rider": 0.8, "late": 0.9, "roll": 7.0, "sway": 6.0, "swing": 13.0}
GAITS = {"lumber": LUMBER}


def _trot(family, m, TROT=TROT):
    """The walk `m` of a mount under a rider with the wider stride, the rock and the rider's counter-motion over it
    (`TROT`: the gait's numbers; LUMBER for a kodo)."""
    names = RF.bones(family)
    legs = [b for b in names if b.startswith("leg")]
    loop = m["clip"]
    last = len(loop) - 1
    mean = {b: sum(P.pad(p.get(b, ()))[0] for p in loop[:-1]) / last for b in legs}
    clip = []
    for i, pose in enumerate(loop):
        a = 2.0 * math.pi * i / last
        out = {**pose, **{b: (mean[b] + (P.pad(pose.get(b, ()))[0] - mean[b]) * TROT["legs"], *P.pad(pose.get(b, ()))[1:]) for b in legs}}
        rx, ry, rz, lift, _ = P.pad(out.get("root", ()))
        roll, sway = TROT["roll"] * math.sin(a), TROT["sway"] * math.sin(a - TROT["late"])
        out["root"] = (rx + TROT["rock"] * math.sin(2.0 * a), ry + sway, rz + roll, lift, 0.0)     # planted anew: no height kept
        out = plant(family, {1: out})[1]        # the lowest hoof stays on the floor: the body rises and falls over the wider swing
        if "head" in names:
            out["head"] = _turned_by(out, "head", -TROT["nod"] * math.sin(2.0 * a - TROT["late"]) * _probe(family, "head", 0),
                                     yaw=-TROT["swing"] * math.sin(a - 2.0 * TROT["late"]))
        for n, tail in enumerate(b for b in ("tail.1", "tail.2") if b in names):
            out[tail] = _turned_by(out, tail, side=TROT["tail"] * math.sin(a - TROT["late"] * n) / (n + 1))
        back = -TROT["rider"] * TROT["rock"] * math.sin(2.0 * a - TROT["late"])
        out["rider.spine"] = _turned_by(out, "rider.spine", back, side=-TROT["rider"] * roll)
        if "rider.head" in names:
            out["rider.head"] = _turned_by(out, "rider.head", -0.5 * back)
        clip.append(out)
    clip = _complete(clip)
    return {**m, "note": m["note"] + "; wider stride, rock and the rider sitting it out", "poses": dict(enumerate(RT.ten(clip, FRAMES), start=1)),
            "clip": clip}


# ---------------------------------------------------------------- what the builder keys
def _slots(idle, walk, attack, death, spell):
    return {"idle": idle, "walk": walk, "attack": attack, "death": death, "spell": spell}


_MACHINE = ("today_idle", "today_walk", "today_death")
DEFAULTS = {
    "biped": _slots("idle", "walk", "chop+slice_diagonal+slice_horizontal", "death_a", "cast_raise"),
    "quadruped": _slots("idle", "walk", "bite", "keyed_collapse", "keyed_roar"),
    "mounted": _slots("idle", "walk", "chop", "death", "cast"),
    "spider": _slots("idle", "walk", "bite", "keyed_curl", "keyed_rear_up"),
    "spider_high": _slots("idle", "walk", "bite", "keyed_curl", "keyed_rear_up"),
    "drake": _slots("fly", "glide", "bite", "keyed_crash", "claw"),
    "mounted_flyer": _slots("fly", "glide", "chop", "death", "cast"),
    "bird": _slots("hover", "fly", "bite", "death", "breath"),
    "bird_rider": _slots("hover", "fly", "lance", "death", "cast"),
    "harpy": _slots("idle", "walk", "chop", "death_a", "cast_shoot"),
    "ray": _slots("swim", "swim", "bite", "death", "lash"),
    "shard": _slots("fly", "fly", "strike", "keyed_shatter", "pulse"),
    "serpent": _slots("idle", "walk", "bite", "today_death", "lunge"),
    "sled": _slots("idle", "walk", "bite", "today_death", "lunge"),
    "wyrm": _slots("idle", "walk", "bite", "keyed_fall", "lunge"),
    "hydra": _slots("idle", "walk", "bite", "today_death", "keyed_roar"),
    "naga": _slots("idle", "walk", "stab", "death", "cast_shoot"),
    "centaur": _slots("idle", "walk", "chop", "death", "cheer"),
    "wraith": _slots("idle", "walk", "punch", "death", "cast_shoot"),
    "crawler": _slots("idle", "walk", "bite", "keyed_curl", "jump"),
    "crustacean": _slots("idle", "walk", "pinch", "death", "jump"),
    "walker": _slots("idle", "walk", "kick", "death", "shoot_big"),
    **{fam: _slots(_MACHINE[0], _MACHINE[1], attack, death, spell) for fam, attack, death, spell in (
        ("vehicle", "keyed_recoil", _MACHINE[2], "keyed_brace"), ("tracked", "keyed_arm_slam", _MACHINE[2], "keyed_brace"),
        ("aircraft", "keyed_strafe", "keyed_crash", "keyed_turn"), ("crew", "keyed_fire", _MACHINE[2], "keyed_reload"),
        ("pod", "keyed_lash", "keyed_wilt", "keyed_pulse"))},
}


SLOTS = ("idle", "walk", "attack", "death", "spell")
PROC_SLOTS = ("spin", "swing")      # optional columns of the registry ("-" = none) holding PROC_TIMING motions: clips of the same name


UNIT_TABLE = pathlib.Path(__file__).resolve().parents[2] / "data/unit_anim.tsv"


@functools.lru_cache(maxsize=1)
def unit_rows():
    """data/unit_anim.tsv as {unit_id: row} (read once per process)."""
    if not UNIT_TABLE.exists():
        return {}
    lines = UNIT_TABLE.read_text().splitlines()
    head = lines[0].split("\t")
    return {row["unit_id"]: row for row in (dict(zip(head, line.split("\t"))) for line in lines[1:])}


def unit_in_path(path):
    """The unit id a spec path names: spec-<id>-v11.json, or runs/draft/<id>/<variant>/spec.json.
    Other directories are not looked at (a checkout under a folder named like a unit is not one)."""
    rows, path = unit_rows(), pathlib.Path(path)
    stem = path.stem.split("-")
    if len(stem) > 1 and stem[0] == "spec" and stem[1] in rows:
        return stem[1]
    parts = path.parts
    if len(parts) >= 4 and parts[-4] == "draft" and parts[-3] in rows:
        return parts[-3]
    return None


def keyed_on_weapon(family, name):
    """True when a motion's arms are keyed on the unit's weapons (rig_strike): hand_unit re-keys such a clip so the
    unit's arm bones turn in the world as the family's do."""
    entry = REF_MOTIONS.get(family, {}).get(name)
    return bool(entry) and _strike(entry[2], name) is not None


def unit_picks(unit_id, family):
    """The unit's row of data/unit_anim.tsv as {slot: motion}, when it is drawn on `family`."""
    row = unit_rows().get(unit_id)
    if not row or row["rig"] != family:
        return None
    return {**{slot: row[slot] for slot in SLOTS}, **{slot: row[slot] for slot in PROC_SLOTS if row.get(slot, "-") != "-"}}


STRIDE_MAX = 1.5    # travel in leg lengths over the family's past which the feet drag: legs laid flat tear the mesh


def _fitted(clip, reach, legs):
    """A strike's poses for a unit whose skeleton is `reach` times the family's along the body and whose
    legs are `legs` times as long: the root travels in proportion, and rises or sinks by its own legs."""
    out = []
    for pose in clip:
        rx, ry, rz, lift, up = P.pad(pose.get("root", ()))
        out.append({**pose, "root": (rx, ry, rz, lift * reach, up * legs)})
    return out


FAMILY_LOOPS = {
    ("wraith", "idle", "idle"): _floated,
    ("wraith", "walk", "walk"): _hovered,
    ("drake", "idle", "fly"): _drake_fly,
    ("drake", "walk", "glide"): _strode,
    ("wyrm", "idle", "idle"): _wyrm_loop,
    ("wyrm", "walk", "walk"): lambda fam, m: _wyrm_loop(fam, m, glide=True),
}


def _looped(family, slot, name, m):
    """The idle or walk motion `m` with what its family lays over the reference's loop: a breath, a float, a stride,
    a slither, a trot."""
    if slot == "idle" and family in ALIVE and (name == "idle" or role_of(name)):
        return _alive(family, m)
    fn = FAMILY_LOOPS.get((family, slot, name))
    if fn:
        return fn(family, m)
    if slot == "walk" and family == "naga":
        return _slither(family, m)
    if slot == "walk" and family == "mounted" and (name == "walk" or role_of(name)):
        return _trot(family, m, GAITS.get(ROLES[role_of(name)[1]].get("gait"), TROT) if role_of(name) else TROT)
    if family == "harpy" and slot in ("idle", "walk"):
        return _harpy_loop(family, m, slot == "walk")
    if family == "wyrm" and slot == "spell":
        return _wyrm_loop(family, m, glide=False)
    return m


def clips(family, choice=None, grip=None, soft=1.0, fit=None):
    """The clips a unit of `family` gets, in build_unit's format [(name, {frame: pose},
    cyclic, contacts, lags)]: DEFAULTS[family] overridden by the spec's `choice`
    ({"attack": "chop", ...}). Frames follow the reference's own timing. `grip` {side: blade or
    None} is the unit's weapons (rig_strike): its strikes are keyed on them, `soft` (1 = full) of
    the way from the stance when the unit's mesh tears on the full arc (anim_refresh). `fit` (reach,
    legs) is the unit's skeleton over the family's (anim_refresh.fit): its strikes travel by it."""
    picks = {**DEFAULTS.get(family, {}), **(choice or {})}
    held = tuple(sorted((side, blade and tuple(round(c, 3) for c in blade)) for side, blade in (grip or {}).items()))
    out = []
    reach, legs = fit or (1.0, 1.0)
    for slot, name in _expanded(picks):
        strike = slot.startswith("attack") and fit is not None
        carry = picks.get("idle") if role_of(picks.get("idle") or "") and slot not in ("idle", "walk", "death") else None
        m = motion(family, name, 24, held or None, soft, round(min(reach / legs, STRIDE_MAX), 2) if strike else 1.0, carry)
        m = _looped(family, slot, name, m)
        span = max(m["frames"], len(m["clip"]) - 1)
        last = len(m["clip"]) - 1
        clip = _fitted(m["clip"], reach, legs) if strike else m["clip"]
        cyclic = m["kind"] == "loop" or slot in ("idle", "walk")
        if slot == "death" and name.startswith("today_"):     # the old roll-over sinks: lay it on the floor
            clip = [plant(family, {1: pose})[1] for pose in clip]
        if cyclic:                          # the last sample is the first again: keying it holds a frame
            clip = clip[:-1]
        poses = {1 + round(i * span / last): pose for i, pose in enumerate(clip)}
        hit = 1 + round((m["impact"] - 1) * span / (FRAMES - 1)) if m["impact"] else None
        if "hit" in m:
            hit = 1 + round(m["hit"] * span / last)
        if slot.startswith("attack") and hit:
            cocked = 1 + round((m["hit"] - _windup(name)[0]) * span / last) if "hit" in m and _windup(name) else None
            poses, hit = _wound(poses, hit, name, cocked)
        out.append((slot, poses, cyclic, (hit,) if hit else (), ()))
    return out


# The game starts an attack clip BEFORE the sim deals the hit, so that the clip's contact frame (the action's `contact`,
# carried to the game by its tools/anchor_table.py) falls on the hit: the wind-up is seen, at the pace keyed here. A hit
# the game could not foresee (the first blow on reaching the target) plays the frames before the contact squeezed into
# CONTACT - 1 frames, as every attack was before.
CONTACT = 6         # a work loop's first blow lands on this frame (a builder's clips play back to back, never foreseen)
CONTACT_MAX = 9     # a motion without a WINDUP row: its own wind-up at its own pace, landing on this frame at the latest
# motion: (cock, rise, hold, strike). `cock`: samples before the contact at which a strike keyed on the weapon (rig_strike)
# is wound up; then frames at 24/s: the stance to the wound-up pose, that pose held, and from it to the contact. Bounded by
# the catalog's cooldowns (a bow 1.0 s, a throw 0.6 s, a blade 0.5 s: the game plays what comes after the contact faster
# when the clip is longer than the cooldown, never the wind-up).
_BLADE = (2, 4, 2, 2)       # a blade: up in 0.17 s, held 0.08 s, down in 0.08 s
_THROWN = (2, 5, 3, 2)      # a throw: cocked in 0.2 s, held 0.12 s, the whip 0.08 s
_SHOT = (1, 3, 2, 1)        # a gun: levelled in 0.12 s, aimed 0.08 s, the shot
WINDUP = {
    # raised 0.14 s, drawn 0.21 s, held 0.12 s, loosed in ONE frame: over two, the frame between the hold and the release
    # showed the string forearm (and the arrow still in the hand) half way to the open hand, tilted up at the sky
    "bow": (1, 10, 2, 1), "bow_up": (1, 10, 2, 1),
    "throw": _THROWN, "throw_side": _THROWN, "javelin": _THROWN, "dart": (1, 5, 3, 2), "cast_shoot": _THROWN, "staff_point": (2, 4, 3, 2),
    "staff_aim": (2, 3, 7, 2),      # aimed in 0.12 s and HELD on the target 0.3 s before the shot: the shot leaves an aimed staff
    "shoot_1h": _SHOT, "burst_1h": _SHOT, "shoot_2h": _SHOT, "burst_2h": _SHOT, "shoot_braced": _SHOT,
}
_NO_WINDUP = ("tool_", "hipfire_sweep", "cast_raise", "cast_long", "cast_staff")       # a work loop, a spray, a held cast: as keyed


def _windup(name):
    """The WINDUP row of a strike keyed on the weapon (a blade's by default), None for a motion that has none."""
    if name.startswith(_NO_WINDUP) or name not in RS.STRIKES:
        return None
    return WINDUP.get(name, _BLADE)


def _wound(poses, hit, name, cocked=None):
    """({frame: pose}, contact frame) of an attack's keys re-timed before the contact: a strike with a wound-up pose
    (`cocked`, its frame) takes its WINDUP's pace, with that pose held; any other attack that lands after CONTACT_MAX
    (a work loop: CONTACT) has what comes before the hit played faster to land on it. After the contact nothing changes."""
    if cocked is None or not 1 < cocked < hit:
        limit = CONTACT if name.startswith("tool_") else CONTACT_MAX
        return (_early(poses, hit, limit), limit) if hit > limit else (poses, hit)
    _, rise, hold, strike = _windup(name)
    held, contact = 1 + rise + hold, 1 + rise + hold + strike
    out = {}
    for frame in sorted(poses):
        if frame <= cocked:
            out[1 + round((frame - 1) * rise / (cocked - 1))] = poses[frame]
        elif frame <= hit:
            out[held + max(1, round((frame - cocked) * strike / (hit - cocked)))] = poses[frame]
        else:
            out[frame - hit + contact] = poses[frame]
    out[held] = poses[cocked]
    return out, contact


def _early(poses, hit, contact=CONTACT):
    """An attack's keys with everything before the hit played faster, so the hit is on frame `contact`."""
    out = {}
    for frame in sorted(poses):
        early = 1 + round((frame - 1) * (contact - 1) / (hit - 1)) if frame <= hit else frame - hit + contact
        out[early] = poses[frame]
    return out


def combo(value):
    """The motions of a slot: "chop+slice_diagonal+stab" is a combo the game plays in turn."""
    return value.split("+")


def _expanded(picks):
    """[(action name, motion)]: a combo's motions become attack, attack2, attack3..."""
    out = []
    for slot in SLOTS + PROC_SLOTS:
        for i, name in enumerate(combo(picks[slot]) if picks.get(slot, "-") != "-" else []):
            out.append((slot if i == 0 else f"{slot}{i + 1}", name))
    return out
