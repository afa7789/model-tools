"""Chaos Champion (n00Z), v5: the approved Round 3 sheet (tools/v2/CHAOS-CORP.md, refs/n00Z/sheet.jpg). A hulking
Company mercenary, the senior form of the Chaos Warrior (n009): same kind of horned demon soldier in the same plain
work uniform, ~12% taller and broader, with gold epaulettes and gold on the helm as the only marks of rank.

    UNIT_SCRIPT=tools/v2/units/n00Z.py OUT_ID=n00Z-v5 tools/blender/hand_review.sh n00Z biped

Upright brute (head stacked on the neck over the shoulders, no jut): barrel chest, charcoal work tunic with short
sleeves rolled at the elbow, one plain grey belt, dark trousers, tall dark boots, bare red-orange forearms and fists.
Grey-green helm with a gold crest stripe and gold horn rings, green eye slits, short dark horns swept back. The weapon
is a long-hafted crescent great-axe held upright in the right fist at the side (butt by the boot), the big ichor-green
crescent head with a jade edge above the shoulder; the left hand hangs as an empty fist. Joints and pose are new for
Round 3 (waived there); the strikes are keyed along the haft (hand=), the war cry raises the axe.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # read off the sheet: charcoal tunic with a lighter top, dark brown trousers and boots, demon skin, gold
    "tunic_hi": 0x666B78, "tunic": 0x4C505C, "tunic_dk": 0x383B45, "cuff": 0x5C616E,
    "trouser_hi": 0x46393A, "trouser": 0x352B2B, "trouser_dk": 0x271F20, "boot_hi": 0x3A302D, "boot": 0x2B2321, "sole": 0x1E1918,
    "skin_lt": 0xEE7444, "skin": 0xD85A2E, "skin_dk": 0xAE4220, "gold": 0xE2B24C, "gold_dk": 0xAE8431,
    "helm_hi": 0x86918C, "helm": 0x66716C, "helm_dk": 0x4A534F, "horn": 0x4E4441, "horn_dk": 0x342D2B,
    "slot": 0x1C3A2A, "eye": 0x46FF6E, "belt": 0x75807C, "belt_dk": 0x5A6460,
    "ichor_hi": 0x2C7A50, "ichor": 0x1F5E3C, "ichor_dk": 0x16462E, "jade": 0x78D094, "jade_dk": 0x58A872,
    "haft": 0x3E3A38, "haft_dk": 0x2C2927, "steel": 0x6C7076,
}
SKIN = ("skin_lt", "skin", "skin_dk")
TUNIC = ("tunic_hi", "tunic", "tunic_dk")
TROUSER = ("trouser_hi", "trouser", "trouser_dk")
BOOT = ("boot_hi", "boot", "sole")
GOLD = ("gold", "gold", "gold_dk")
HELM = ("helm_hi", "helm", "helm_dk")
HORN = ("horn", "horn", "horn_dk")
ICHOR = ("ichor_hi", "ichor", "ichor_dk")
JADE = ("jade", "jade", "jade_dk")

# joints (metres; the roster's biped stands 2.7, this one 3.0): upright, the neck over the hips
HIP, KNEE, ANKLE, LEG_X = 1.12, 0.6, 0.2, 0.45
WAIST, NECK, TOP = 1.62, 2.42, 3.0
SH_X, SH_Y = 0.9, 2.22
ELBOW = {"L": (1.06, 1.76, -0.04), "R": (-1.06, 1.78, -0.04)}
WRIST = {"L": (1.12, 1.28, 0.08), "R": (-1.12, 1.6, 0.32)}
# the axe: haft upright through the right fist, butt just off the ground, the head's plane turned out and forward
FIST_R = Vector(WRIST["R"]) + (Vector(WRIST["R"]) - Vector(ELBOW["R"])).normalized() * 0.07
GX, GZ = FIST_R.x, FIST_R.z
BUTT_Y, MOUNT_Y, HAFT_TOP = 0.1, 2.05, 3.0
OUT = Vector((-0.5, 0, 0.87)).normalized()         # the crescent's belly points forward and out of the right side
HEAD_C = Vector((GX, MOUNT_Y + 0.5, GZ))          # the head's middle on the haft: what the strikes swing at the target

# the trunk (t, half width, front, back): waist under the belt, barrel chest, sloped yoke to a short neck
CHEST = S.body([(1.52, 0.5, 0.41, 0.39), (1.8, 0.7, 0.53, 0.45), (2.06, 0.86, 0.6, 0.5), (2.24, 0.84, 0.54, 0.48),
                (2.38, 0.72, 0.44, 0.42), (2.47, 0.38, 0.31, 0.31)])
# the tunic's skirt below the belt (y, half width, front, back) and the ring weights that let the hem follow the thighs
SKIRT = [(1.6, 0.51, 0.42, 0.4), (1.36, 0.68, 0.5, 0.52), (1.04, 0.81, 0.57, 0.62)]
SKIRT_W = [{"pelvis": 1.0}, {"pelvis": 0.8, "thigh.L": 0.1, "thigh.R": 0.1}, {"pelvis": 0.5, "thigh.L": 0.25, "thigh.R": 0.25}]
# the crescent in (u along OUT, v up) metres from the haft at MOUNT_Y: the outer edge from the upper horn's tip to
# the lower horn's tip, then the inner edge back along the haft
EDGE_LINE = [(-0.2, 1.62), (0.04, 1.52), (0.25, 1.36), (0.42, 1.12), (0.53, 0.8), (0.57, 0.46), (0.53, 0.14),
             (0.45, -0.1), (0.36, -0.28), (0.3, -0.36)]
BACK_LINE = [(0.25, -0.2), (0.17, -0.06), (0.06, 0.0), (0.0, 0.02), (0.0, 0.9), (0.02, 1.1), (-0.04, 1.3), (-0.12, 1.5)]
BAND = [0.0, 0.05, 0.07, 0.08, 0.08, 0.08, 0.08, 0.07, 0.05, 0.0]        # the jade edge's width at each outer point


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def oval(y, w, f, b, n=12, x=0.0, z=0.0):
    return [(x + u, y, z + v) for u, v in S.pleated(w, f, b, folds=n // 2)]


def head():
    """Grey-green helm stacked on the neck: dome, a mask narrowing to the chin, gold crest stripe front to back, a
    dark slot down the face with two green eye slits, short dark horns swept back out of gold rings."""
    S.loft("head", "skin", [((0, 2.34, 0.0), 0.29, 0.25), ((0, 2.5, 0.01), 0.26, 0.23), ((0, 2.58, 0.02), 0.22, 0.2)], sides=8, axis=Y)     # neck
    S.loft("head", HELM, [((0, 2.5, 0.05), 0.16, 0.2, 0.12), ((0, 2.58, 0.02), 0.26, 0.29, 0.25), ((0, 2.76, 0.0), 0.29, 0.31, 0.3),
                          ((0, 2.9, 0.0), 0.26, 0.27, 0.28), ((0, 2.97, 0.0), 0.16, 0.17, 0.18), ((0, 3.0, 0.0), 0.0)],
           sides=10, axis=Y)
    crest = [(0.36, 2.66), (0.33, 2.82), (0.25, 2.94), (0.12, 3.02), (0.0, 3.04), (-0.14, 3.0), (-0.26, 2.9), (-0.32, 2.74),
             (-0.26, 2.74), (-0.2, 2.87), (-0.1, 2.94), (0.0, 2.96), (0.1, 2.94), (0.21, 2.86), (0.27, 2.74), (0.29, 2.66)]
    S.profile("head", "gold", crest, 0.12, origin=(0, 0, 0), u=Z, v=Y)
    S.box("head", "slot", (0, 2.62, 0.3), (0.1, 0.24, 0.06), bevel=0.015)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.12, 2.72, 0.285), (0.13, 0.05, 0.06), bevel=0.012, axes=((1, -0.35 * s, 0), Y, (s * 0.35, 0, 1)))
        S.loft("head", GOLD, [((s * 0.27, 2.76, -0.02), 0.085), ((s * 0.31, 2.76, -0.03), 0.085)], sides=8, side=Z, front=Y)
        horn = [((s * 0.3, 2.76, -0.03), 0.1), ((s * 0.4, 2.77, -0.12), 0.085), ((s * 0.46, 2.8, -0.26), 0.065),
                ((s * 0.47, 2.88, -0.38), 0.045), ((s * 0.45, 2.97, -0.44), 0.0)]
        S.sweep("head", HORN, horn, side=Y, sides=6)


def torso():
    """One skin for the tunic from the belt to the collar, lighter on top; the skirt below the belt follows the hips."""
    S.loft("spine", TUNIC, [CHEST(t) for t in (1.52, 1.8, 2.06, 2.24, 2.38, 2.47)], sides=12, **CHEST.frame)
    S.skin("pelvis", TUNIC, [oval(*r) for r in SKIRT], weights=SKIRT_W)
    S.loft("pelvis", ("belt", "belt", "belt_dk"), [((0, 1.55, 0), 0.53, 0.44, 0.42), ((0, 1.58, 0), 0.56, 0.47, 0.45),
                                                   ((0, 1.7, 0), 0.57, 0.48, 0.46), ((0, 1.73, 0), 0.54, 0.45, 0.43)], sides=12, axis=Y)
    S.box("pelvis", "belt_dk", (0, 1.64, 0.48), (0.24, 0.2, 0.06), bevel=0.02)


def leg(s, side):
    """Thick trouser leg bloused into a tall boot, the boot's foot wide with a heel."""
    x = s * LEG_X
    hip, knee = Vector((x, HIP, 0)), Vector((x, KNEE, 0.03))
    S.joint(f"thigh.{side}", "trouser", hip, 0.27, 0.28, grow=1.0)
    S.limb(f"thigh.{side}", TROUSER, hip, knee, (0.29, 0.31), (0.25, 0.27), swell=1.05)
    S.joint(f"shin.{side}", "trouser", knee, 0.25, 0.26, grow=1.0)
    S.loft(f"shin.{side}", TROUSER, [((x, 0.62, 0.03), 0.25, 0.27), ((x, 0.54, 0.03), 0.28, 0.29)], sides=8, axis=Y)
    S.loft(f"shin.{side}", BOOT, [((x, 0.56, 0.03), 0.24, 0.25), ((x, 0.36, 0.02), 0.23, 0.24), ((x, 0.16, 0.02), 0.24, 0.25)],
           sides=8, axis=Y)
    S.loft(f"foot.{side}", BOOT, [((x, 0.12, -0.24), 0.17, 0.09), ((x, 0.13, 0.08), 0.23, 0.13), ((x, 0.1, 0.36), 0.21, 0.08),
                                  ((x, 0.08, 0.52), 0.14, 0.05)], sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "sole", [((x, 0.025, z), w, 0.025) for z, w in ((-0.26, 0.17), (0.36, 0.22), (0.54, 0.14))],
           shape="rect", side=X, front=Y, axis=Z)


def arm(s, side):
    """Short sleeve rolled at the elbow, bare forearm, big fist."""
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(f"arm.{side}", "tunic", sh, 0.26, 0.26, grow=1.0)
    S.limb(f"arm.{side}", TUNIC, sh, el, (0.29, 0.3), (0.26, 0.27), swell=1.08)
    S.loft(f"arm.{side}", "cuff", [(lerp(sh, el, 0.76), 0.28, 0.29), (lerp(sh, el, 0.88), 0.31, 0.32), (lerp(sh, el, 1.04), 0.28, 0.29)], sides=8)
    f = f"forearm.{side}"
    S.joint(f, "skin_dk", el, 0.24, 0.24, grow=1.0)
    S.loft(f, SKIN, [(el, 0.23, 0.23), (lerp(el, wr, 0.5), 0.28, 0.27), (wr, 0.23, 0.22)], sides=8)
    d = (wr - el).normalized()
    S.hull(f, SKIN, S.ball(wr + d * 0.09, (0.24, 0.21, 0.24), n=14, axis=d))


def epaulette(s, side):
    """A big thick gold plate over the whole shoulder, from the collar out past the arm, its outer edge lower and its
    corners cut (the sheet's octagon seen from above)."""
    pts = []
    for (u, v) in [(1, 0.55), (0.7, 1), (-0.7, 1), (-1, 0.55), (-1, -0.55), (-0.7, -1), (0.7, -1), (1, -0.55)]:
        x = s * (0.86 + u * 0.3)
        top = 2.61 - (u + 1) * 0.07
        pts += [(x, top, v * 0.23), (x, top - 0.15, v * 0.22)]
    S.hull(f"arm.{side}", GOLD, pts)


def inset(line, widths):
    """The line moved into the blade (to its right, walking tip to tip along the outer edge) by each point's width."""
    out = []
    for i, ((a, b), w) in enumerate(zip(line, widths)):
        (a0, b0), (a1, b1) = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
        da, db = a1 - a0, b1 - b0
        n = (da * da + db * db) ** 0.5
        out.append((a + db / n * w, b - da / n * w))
    return out


def axe():
    """Dark haft from a steel butt to the head, a gold collar under it, the crescent head and its jade edge."""
    f = "forearm.R"
    S.lathe(f, ("haft", "haft", "haft_dk"), (GX, BUTT_Y, GZ), (GX, HAFT_TOP, GZ), [(0.065, 0.0), (0.065, 1.0)], sides=6)
    S.lathe(f, "steel", (GX, 0.04, GZ), (GX, 0.2, GZ), [(0.06, 0.0), (0.085, 0.3), (0.08, 1.0)], sides=6)
    S.lathe(f, GOLD, (GX, MOUNT_Y - 0.16, GZ), (GX, MOUNT_Y - 0.04, GZ), [(0.085, 0.0), (0.095, 0.5), (0.085, 1.0)], sides=6)
    frame = {"origin": (GX, MOUNT_Y, GZ), "u": OUT, "v": Y}
    S.profile(f, ICHOR, EDGE_LINE + BACK_LINE, 0.09, **frame)
    S.profile(f, JADE, EDGE_LINE + inset(EDGE_LINE, BAND)[-2:0:-1], 0.11, **frame)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
        epaulette(s, side)
    axe()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0.03))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0.03), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
    return out


def _warcry(f, first, last, _hit):
    """Grito de guerra (CastRoar): ergue o machado à frente e acima, o punho esquerdo dobra cerrado."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-8, 12, 0), "head": sc(-12, -6, 0),
        "arm.R": sc(-55, -10, -20), "forearm.R": sc(72, 0, 0),
        "arm.L": sc(-28, 14, 38), "forearm.L": sc(-72, 0, 14),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_warcry, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})


_W = Vector(WRIST["R"])
H.build("n00Z", "biped", PALETTE, make, joints(), hand=f"R:{_W.x - HEAD_C.x:.2f},{HEAD_C.z - _W.z:.2f},{HEAD_C.y - _W.y:.2f}",
        own_arm=True, faced=True, keyed=animate)
