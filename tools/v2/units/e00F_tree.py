"""Gigante da Montanha com a arvore (e00F_tree), geometry standard v2: the v2 e00F body plus the trunk Grab Tree puts
in the right hand.

    SHEET_ID=e00F UNIT_SCRIPT=tools/v2/units/e00F_tree.py OUT_ID=e00F_tree-v2 tools/blender/hand_review.sh e00F_tree biped

Role shoulder (idle_shoulder / walk_shoulder). Body, palette and joints come from the v2 e00F (same folder), less the
right arm, which here lifts the fist ahead of the shoulder: the same boulder arm (joint, upper arm rock, elbow rock,
dark club, E.fist) on this pose. The tree is rigid on forearm.R: one lofted bark skin from the torn root flare, through
the fist, over the right shoulder boulder, to the crown behind the head; three root lofts, one cut branch, and a
canopy of three leaf boulders, lighter and cooler than the shoulder moss. Pose constants, joints, grip word and
warcry overlay are the original's (tools/blender/units/e00F_tree.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import e00F as E  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {**E.PALETTE, "bark": 0x7A5230, "bark_dk": 0x4E3422, "bark_lt": 0x9A6E44, "wood": 0xC9A36A,
           # crown lighter than the shoulder moss (0x5C9A2C) and cooler than the lime of the head
           "leaf": 0x7FD06A, "leaf_dk": 0x62B458, "leaf_lt": 0xA6E68C}
BARK = ("bark_lt", "bark", "bark_dk")
LEAF = ("leaf_lt", "leaf", "leaf_dk")

BONE = "forearm.R"
SH = E.mirror(E.SHOULDER, -1)
ELBOW, WRIST, FIST = (-1.02, 1.5, 0.4), (-1.0, 1.86, 0.7), (-0.98, 2.08, 0.82)
AIM = Vector((0.2, 0.62, -1.0)).normalized()


def at(t, dx=0.0, dy=0.0, dz=0.0):
    """Point of the trunk's axis `t` metres from the fist (negative: the foot of the trunk, ahead of the hand)."""
    return Vector((FIST[0] + AIM.x * t + dx, FIST[1] + AIM.y * t + dy, FIST[2] + AIM.z * t + dz))


def right_arm():
    up, fore = "arm.R", "forearm.R"
    sh, el, wr, fi = (Vector(p) for p in (SH, ELBOW, WRIST, FIST))
    S.joint(up, "stone", sh, 0.28, 0.28, grow=1.1)
    E.rock(up, E.ROCK, E.rings([(sh, 0.28, 0.28), (sh.lerp(el, 0.5), 0.32, 0.3), (el, 0.24, 0.24)], 7), seed=57)
    E.rock(fore, E.PALE, [*S.ball(el, 0.28, n=14), el + Vector((-0.18, -0.2, -0.16))], jitter=0.07, seed=58)
    club = [(el, 0.24, 0.24), (el.lerp(wr, 0.55), 0.32, 0.31), (el.lerp(wr, 1.05), 0.33, 0.31)]
    E.rock(fore, E.DARK, E.rings(club, 7), seed=59)
    d = (fi - wr).normalized()
    E.fist(fore, -1, fi - d * 0.42, fi, 60)          # the fist's middle on the trunk's axis


def tree():
    # the trunk: one skin, flared and torn at the foot, slightly bowed, tapering into the crown
    trunk = S.loft(BONE, "bark", [(at(-0.72, 0.03, 0.0, 0.02), 0.2, 0.17), (at(-0.58), 0.36, 0.33), (at(-0.36), 0.27, 0.26),
                                  (at(0.1), 0.23, 0.23), (at(0.8, 0.02, 0.03), 0.23, 0.22), (at(1.25, 0.0, 0.02), 0.2, 0.21),
                                  (at(1.75), 0.16, 0.16)], sides=7, axis=AIM)
    S.tritone(trunk, BARK)
    # torn foot: pale heartwood showing in the break
    S.hull(BONE, "wood", S.ball(at(-0.73, 0.03, 0.0, 0.02), (0.19, 0.07, 0.16), n=10, axis=AIM), jitter=0.12, seed=5)
    for dx, dy, r in ((0.38, 0.14, 0.17), (-0.38, 0.06, 0.16), (0.02, -0.4, 0.17)):               # three torn roots
        S.loft(BONE, "bark_dk", [(at(-0.42, dx * 0.3, dy * 0.3), r, r), (at(-0.7, dx * 0.85, dy * 0.85), r * 0.75, r * 0.7),
                                 (at(-0.95, dx * 1.2, dy * 1.2), r * 0.3, r * 0.3)], sides=5)
    # one cut branch, pale on the saw face
    a, b = at(1.0), at(1.34, 0.02, 0.5)
    S.loft(BONE, "bark_dk", [(a, 0.18), (a.lerp(b, 0.6), 0.15), (b, 0.13)], sides=6)
    S.hull(BONE, "wood", S.ball(b, (0.11, 0.03, 0.11), n=8, axis=b - a))
    # the crown: three leaf boulders, the big one on the axis, two tufts off it
    E.rock(BONE, LEAF, S.ball(at(2.1), (0.7, 0.68, 0.7), n=22, axis=AIM), jitter=0.1, seed=91,
           cuts=[(at(1.5), -AIM)])
    E.rock(BONE, LEAF, S.ball(at(1.95, -0.52, 0.24), (0.42, 0.4, 0.42), n=14), jitter=0.1, seed=92)
    E.rock(BONE, LEAF, S.ball(at(2.0, 0.46, 0.34), (0.38, 0.36, 0.38), n=14), jitter=0.1, seed=93)


def make():
    E.head()
    E.torso()
    for s, side in S.SIDES:
        E.leg(s, side)
        E.shoulder_pad(s)
    E.arm(1, "L")
    right_arm()
    tree()


def joints():
    out = E.joints()
    out["arm.R"], out["forearm.R"] = (SH, ELBOW), (ELBOW, FIST)
    return out


def warcry_tree(arm):
    """In the warcry (Taunt) the right arm lifts the tree high and open to the right (clear of the head and the hip)."""
    arm_track = [(0.0, (0, 0, 0)), (0.28, (8, -6, 18)), (0.55, (14, -14, 38)), (0.78, (14, -14, 38)), (1.0, (0, 0, 0))]
    fore_track = [(0.0, (0, 0, 0)), (0.28, (12, -4, 10)), (0.55, (28, -10, 20)), (0.78, (28, -10, 20)), (1.0, (0, 0, 0))]

    def pose_at(f, first, last, _hit):
        t = (f - first) / max(last - first, 1)
        return {"arm.R": K.ease(arm_track, t), "forearm.R": K.ease(fore_track, t)}, {}

    K.overlay(arm, {"spell": (pose_at, ("arm.R", "forearm.R"))})


if __name__ == "__main__":
    # grip: the original's word (not the trunk's real chord: said more upright, the forearm extends and both strikes
    # pass the attack_gate)
    H.build("e00F_tree", "biped", PALETTE, make, joints(), hand="R:0,-1.2,1.2", own_arm=True, keyed=warcry_tree)
