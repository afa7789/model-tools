"""Black Spider (n00U), spider family, geometry standard v2. The original is tools/blender/units/n00U.py (same
palette family, joints, pose constants and H.build call); sheet artifacts/model-sheets/refs/n00U/sheet.jpg.

    UNIT_SCRIPT=tools/v2/units/n00U.py OUT_ID=n00U-v2 tools/blender/hand_review.sh n00U spider

The smallest, plainest form of the chain n00U -> Giant Spider (n01N) -> Brood Mother (n01W): the same low two-mass
body, hooked fangs and thorned knees, on its own original: a dark round spider under a red shell of three
overlapping plates with a pale lip and a low horn on its crown, a blunt head with green eyes, stubby legs.
Thorax and abdomen are one swept skin each (lighter top tone for the match camera); the thorax carries the whole
hip ring and the abdomen rides over its back, so the rear femurs leave the body under the abdomen, not through it.
The head is a cut hull, every leg a coxa ball, a flattened tapered femur, a built knee cap with its thorn, a tapered
shin and a claw. The red shell is the one marking.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import rig_families as R  # noqa: E402

PALETTE = {
    "dark": 0x3A3037, "dark_lt": 0x443940, "leg": 0x4A3F45, "red": 0xA44A38, "rim": 0xEAD9A6,
    "tan": 0xD8CC96, "glow": 0x8FF03C,
    "dark_top": 0x4E4249, "dark_dk": 0x2E262C, "leg_lt": 0x5C5056, "leg_dk": 0x3C3238, "red_dk": 0x853829,
    "rim_dk": 0xC9B684, "tan_dk": 0xB3A674,
}
DARK = ("dark_top", "dark", "dark_dk")
RED = ("red", "red_dk", "red_dk")
RIM = ("rim", "rim", "rim_dk")
KNEE_Y = 0.8
# feet read off the top panel (x, z) for the +x side; legs 4, 3, 5, 6 mirror 1, 2, 8, 7
FEET = {1: (0.88, 0.66), 2: (0.55, 1.03), 8: (0.84, 0.06), 7: (0.72, -0.44)}
MIRROR = {4: 1, 3: 2, 5: 8, 6: 7}
# abdomen sections, back to front: (z, centre y, half width, reach up, reach down). A full ball behind the legs; from
# the rear hips forward (leg 6 and 7: knee at z -0.38, 0.45 out, 0.8 up) its belly lifts over the femurs
ABD = ((-0.92, 0.62, 0.12, 0.12, 0.1), (-0.83, 0.64, 0.33, 0.24, 0.28), (-0.64, 0.7, 0.45, 0.32, 0.38),
       (-0.43, 0.86, 0.42, 0.3, 0.16), (-0.2, 0.9, 0.36, 0.25, 0.12), (0.0, 0.9, 0.25, 0.19, 0.1),
       (0.12, 0.88, 0.12, 0.1, 0.08))
# thorax sections, back to front: it carries the whole hip ring (radius 0.34)
THORAX = ((-0.5, 0.6, 0.12, 0.12, 0.1), (-0.3, 0.62, 0.3, 0.24, 0.26), (-0.02, 0.65, 0.4, 0.34, 0.36),
          (0.25, 0.63, 0.37, 0.27, 0.3), (0.52, 0.6, 0.22, 0.17, 0.16))
# the shell, front to back: (bone, front arc, rear arc), an arc = (z, y of its crown, half width, drop to its ends)
# and the rise of its middle: every plate's rear edge stands a step above the next plate's front
SHELL = (("body", (0.42, 0.86, 0.27, 0.1), (-0.04, 1.24, 0.45, 0.2), 0.05),
         ("abdomen", (0.06, 1.07, 0.45, 0.2), (-0.5, 1.22, 0.5, 0.24), 0.05),
         ("abdomen", (-0.4, 1.08, 0.5, 0.24), (-0.8, 0.94, 0.36, 0.14), 0.12))


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def tile(bone, tones, front, rear, rise, thick=0.1, bow=0.1, grow=0.0, n=7):
    """Kit gap: a shell plate between two arcs (front, rear), each (z, crown y, half width, drop to the ends): arched
    across, bowed out at both ends in plan, `thick` deep. `grow` widens and lengthens it (the lip under a plate)."""
    pts = []
    for k in (0.0, 0.5, 1.0):
        z, y, w, drop = (front[i] + (rear[i] - front[i]) * k for i in range(4))
        y, w = y + rise * (k == 0.5), w + 0.04 * (k == 0.5)
        for i in range(n):
            t = -1 + 2 * i / (n - 1)
            zz = z + (1 - 2 * k) * (bow * (1 - t * t) + grow)
            x, yy = (w + grow) * t, y - drop * t * t
            pts += [(x, yy, zz), (x * 0.9, yy - thick, zz)]
    return S.mass(bone, tones, pts)


def shell():
    for bone, front, rear, rise in SHELL:
        tile(bone, RED, front, rear, rise)
        lip = [(a[0], a[1] - 0.055, a[2], a[3]) for a in (front, rear)]
        tile(bone, RIM, *lip, rise, thick=0.07, grow=0.035)
    # the knob on the crown: a low horn of the shell itself, leaning back
    S.loft("abdomen", RED, [((0, 1.16, -0.22), 0.15), ((0, 1.27, -0.25), 0.1), ((0, 1.36, -0.33), 0.0)], sides=6)


def body():
    S.sweep("abdomen", DARK, [((0, y, z), w, up, down) for z, y, w, up, down in ABD], sides=10)
    S.sweep("body", DARK, [((0, y, z), w, up, down) for z, y, w, up, down in THORAX], sides=10)


def head():
    pts = S.ring_points([((0, 0.6, 0.42), 0.23, 0.2, 0.18), ((0, 0.6, 0.72), 0.29, 0.23, 0.2),
                         ((0, 0.57, 0.97), 0.22, 0.17, 0.15)], sides=8, axis=(0, 0, 1), side=S.X, front=S.Y)
    S.mass("head", ("dark_top", "dark_lt", "dark"), pts, cuts=[((0, 0.72, 0.88), (0, 0.8, 1))])      # a sloped brow the eyes sit on
    for s in (-1, 1):
        # green eyes proud of the brow: the big pair of the sheet and a smaller pair out and back
        S.hull("head", "glow", S.ball((s * 0.1, 0.725, 0.88), (0.075, 0.06, 0.075), n=9, axis=(0, 0.8, 1)))
        S.hull("head", "glow", S.ball((s * 0.235, 0.67, 0.8), (0.05, 0.045, 0.05), n=8, axis=(s, 0.6, 0.6)))
        # chelicera and the tan hooked fang
        S.joint("head", "dark", (s * 0.14, 0.5, 0.86), 0.14, 0.14, grow=1.0, n=10)
        path = [(s * 0.14, 0.5, 0.86), (s * 0.18, 0.42, 1.0), (s * 0.17, 0.3, 1.08), (s * 0.12, 0.2, 1.1), (s * 0.07, 0.12, 1.07)]
        S.sweep("head", ("tan", "tan", "tan_dk"), [(path[0], 0.11, 0.115), (path[1], 0.115, 0.115), (path[2], 0.09, 0.09),
                                                   (path[3], 0.055, 0.06), (path[4], 0.0)], sides=6)


def leg_joints(n):
    table = {b[0]: b for b in R.SPIDER}
    hip = table[f"leg{n}.upper"][2]
    fx, fz = FEET.get(n) or FEET[MIRROR[n]]
    foot = (fx if n in FEET else -fx, 0.04, fz)
    k = lerp((hip[0], 0, hip[2]), (foot[0], 0, foot[2]), 0.55)
    return hip, (k[0], KNEE_Y, k[2]), foot


def knee_cap(bone, knee, out, across):
    """A built knee: a faceted cap, long along the leg, its ridge rising to the root of the thorn."""
    k, up = Vector(knee), Vector((0, 1, 0))
    pts = [k + across * 0.12 - up * 0.02, k - across * 0.12 - up * 0.02,
           k + out * 0.16 - up * 0.11 + across * 0.07, k + out * 0.16 - up * 0.11 - across * 0.07,
           k - out * 0.15 - up * 0.12 + across * 0.08, k - out * 0.15 - up * 0.12 - across * 0.08,
           k + out * 0.11 + up * 0.08, k - out * 0.09 + up * 0.09, k + up * 0.13 + across * 0.06, k + up * 0.13 - across * 0.06,
           k - up * 0.13 + out * 0.02]
    S.mass(bone, ("leg_lt", "leg_lt", "leg"), pts)


def leg(n):
    hip, knee, foot = leg_joints(n)
    upper, lower = f"leg{n}.upper", f"leg{n}.lower"
    out = Vector((foot[0] - hip[0], 0, foot[2] - hip[2])).normalized()
    across = Vector((-out.z, 0, out.x))
    frame = {"side": across, "front": out}
    S.joint(upper, "leg_dk", hip, 0.13, 0.13, grow=1.0, n=10)                                              # coxa
    S.limb(upper, "leg", hip, knee, (0.1, 0.13), (0.085, 0.1), swell=1.12, sides=6, **frame)                # femur
    knee_cap(lower, knee, out, across)
    S.limb(lower, "leg", knee, lerp(knee, foot, 0.7), (0.085, 0.1), (0.065, 0.075), swell=1.1, sides=6, **frame)
    S.loft(lower, "dark", [(lerp(knee, foot, 0.62), 0.07), (lerp(knee, foot, 0.74), 0.09), (foot, 0.0)], sides=6)    # claw
    tip = Vector(knee) + out * 0.2 + Vector((0, 0.2, 0))                                                 # thorn
    S.loft(lower, "leg_dk", [(Vector(knee).lerp(tip, 0.15), 0.09, 0.075), (Vector(knee).lerp(tip, 0.6), 0.06, 0.05), (tip, 0.0)],
           sides=4, **frame)


def make():
    body()
    shell()
    head()
    for n in range(1, 9):
        leg(n)


def joints():
    out = {}
    for n in range(1, 9):
        hip, knee, foot = leg_joints(n)
        out[f"leg{n}.upper"], out[f"leg{n}.lower"] = (hip, knee), (knee, foot)
    return out


H.build("n00U", "spider", PALETTE, make, joints())
