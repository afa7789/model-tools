"""Satyr (n00A), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n00A.py OUT_ID=n00A-v3 tools/blender/hand_review.sh n00A biped

The junior of the Quill Demon (z000, its upgrade): the same cream bone horns swept out of a socket, the same dark plum
under-tone and one orange accent, but a plain upright goat-man with no armour plates. The head is a fur skull behind a
cream goat-skull mask (cranial plate with a brow ridge, a long muzzle, two dark lenses in rims under the brow), leaf
ears and two horns swept back from ferrules; the trunk is one hunched skin with a dark mane down the back; the legs are
digitigrade (haunch, knee forward, gaskin back to a built hock, short cannon, cloven hoof of two toes); the hands are
shaped (a fist with a thumb on the dart, a curled open hand on the right). The dart is thicker, a barbed leaf blade.
Skeleton, joints, pose constants, extras, the thrown dart and the spell keys are the original's
(tools/blender/units/n00A.py), unchanged.
v3 (Chaos = Furnace Company, tools/v2/CHAOS-CORP.md): the operator keeps his jumpsuit; the goat-skull mask is bone
white (the brightest mass, like the Twins' masks), the horns one warm step below it, the belt grey; the dart gains an
iron butt ferrule, an iron socket and two swept-back barbs; the hip case is a designed tool case (lid, red seal) with
an open-end wrench strapped across its outer face.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's; v3 (Company uniform): the mask bone white like the Twins', horns one step down, grey belt
    "fur": 0x4A3D44, "fur_dk": 0x372C33, "fur_lt": 0x56474F, "mask": 0xEFE8D8, "mask_dk": 0xCFC6B4, "glass": 0x26343C,
    "horn": 0xD9C9A0, "horn_dk": 0xB3A27E, "hoof": 0x8C7A62, "hoof_lt": 0xA08D73, "hoof_dk": 0x6F5F4B, "belt": 0x67615F,
    "buckle": 0xC9A227, "case": 0x6E6155, "case_lt": 0x857668, "case_dk": 0x524840, "seal": 0x9E2230,
    "scarf": 0xE8861C, "scarf_dk": 0xC66C12, "steel": 0xD2DAE2, "steel_dk": 0xB8C2CE, "iron": 0x7D858E,
    "shaft": 0x8A5A34, "shaft_dk": 0x6E4628,
}
FUR = ("fur_lt", "fur", "fur_dk")
DARK = ("fur", "fur_dk", "fur_dk")
BONE = ("mask", "mask", "mask_dk")
HOOF = ("hoof_lt", "hoof", "hoof_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.98, 0.52, 0.14, 0.26, 0.33
WAIST, NECK, TOP = 1.32, 1.98, 2.56
SH_X, SH_Y = 0.52, 1.95
# pose of the role (idle_caster / walk_caster): the dart carried OUTSIDE the left flank; the right hand free
JAV_BUTT, JAV_TIP = Vector((0.86, 1.16, -0.18)), Vector((0.76, 1.62, 1.38))
ELBOW = {"L": (0.76, 1.48, -0.06), "R": (-0.68, 1.44, 0.02)}
WRIST = {"L": tuple(JAV_BUTT.lerp(JAV_TIP, 0.46)), "R": (-0.64, 1.02, 0.24)}
AIM = (JAV_TIP - JAV_BUTT).normalized()

# the trunk, hunched: chest forward low, the back growing into a hump under the neck (t, half width, front, back)
CHEST = S.body([(1.26, 0.34, 0.3, 0.3), (1.5, 0.41, 0.35, 0.33), (1.72, 0.52, 0.43, 0.38), (1.9, 0.5, 0.4, 0.45),
                (2.02, 0.38, 0.33, 0.43), (2.1, 0.25, 0.26, 0.32)], origin=(0, 0, 0.03))
KNEE_P, HOCK_P = (KNEE_X, 0.54, 0.18), (KNEE_X, 0.25, -0.14)


def both(pts):
    return [(s * x, y, z) for x, y, z in pts for s in (-1, 1)]


def head():
    """Fur skull, cream goat-skull mask (cranial plate with a brow ridge, long muzzle), dark lenses in rims under the
    brow, leaf ears, horns swept back out of ferrules; the orange scarf round the neck is the accent."""
    S.hull("head", FUR, S.ball((0, 2.2, 0.15), (0.28, 0.27, 0.3), n=14))
    S.loft("head", ("scarf", "scarf", "scarf_dk"), [((0, 1.87, 0.08), 0.36, 0.36, 0.33), ((0, 1.97, 0.09), 0.43, 0.42, 0.38),
                                                    ((0, 2.06, 0.12), 0.34, 0.32, 0.31), ((0, 2.11, 0.13), 0.27, 0.26, 0.26)],
           sides=10, axis=Y)
    S.hull("head", BONE, both([(0.2, 2.5, 0.1), (0.17, 2.53, 0.34), (0.31, 2.41, 0.48), (0.12, 2.43, 0.57), (0.32, 2.3, 0.14),
                               (0.3, 2.15, 0.46), (0.3, 2.12, 0.24), (0.15, 2.13, 0.54)]))
    S.hull("head", BONE, both([(0.17, 2.22, 0.5), (0.21, 2.14, 0.36), (0.12, 1.85, 0.6), (0.1, 1.8, 0.5), (0.14, 1.9, 0.38)])
           + [(0, 2.24, 0.62), (0, 1.86, 0.67)])
    for s in (-1, 1):
        c, n = Vector((s * 0.155, 2.28, 0.47)), Vector((s * 0.12, -0.05, 1)).normalized()
        S.lathe("head", "mask_dk", c, c + n * 0.1, [(0.15, 0.0), (0.15, 0.7), (0.125, 1.0)], sides=8)        # rim
        S.lathe("head", "glass", c, c + n * 0.14, [(0.11, 0.0), (0.11, 0.8), (0.07, 1.0)], sides=8)            # lens
        S.loft("head", "mask_dk", [((s * 0.17, 2.36, 0.22), 0.165), ((s * 0.24, 2.47, 0.19), 0.16)], sides=6, side=Z, front=Y)   # ferrule
        horn = [((s * 0.17, 2.36, 0.22), 0.13), ((s * 0.29, 2.55, 0.15), 0.125), ((s * 0.39, 2.66, 0.0), 0.105),
                ((s * 0.44, 2.68, -0.2), 0.075), ((s * 0.46, 2.63, -0.4), 0.0)]
        S.sweep("head", ("horn", "horn", "horn_dk"), horn, side=X, sides=6)
        S.hull("head", DARK, [(s * 0.24, 2.31, 0.1), (s * 0.24, 2.19, 0.1), (s * 0.26, 2.25, 0.21), (s * 0.26, 2.25, -0.01),
                              (s * 0.45, 2.33, 0.15), (s * 0.45, 2.2, 0.1), (s * 0.45, 2.27, -0.01), (s * 0.65, 2.3, 0.06)])   # ear


def torso():
    S.loft("spine", ("fur_lt", "fur", "fur"), [CHEST(t) for t in (1.26, 1.5, 1.72, 1.9, 2.02, 2.1)], sides=12, **CHEST.frame)
    S.plate("spine", "fur_dk", CHEST, [(-0.2, 1.5), (0.2, 1.5), (0.32, 1.9), (0.17, 2.07), (-0.17, 2.07), (-0.32, 1.9)], face=-1, lift=0.06)   # mane
    S.loft("pelvis", "fur_dk", [((0, 0.84, 0), 0.3, 0.26), ((0, 0.96, 0), 0.42, 0.36), ((0, 1.2, 0), 0.4, 0.35), ((0, 1.28, 0), 0.36, 0.33)],
           sides=10, axis=Y)
    S.loft("pelvis", "belt", [((0, 1.2, 0), 0.37, 0.34), ((0, 1.23, 0), 0.4, 0.37), ((0, 1.37, 0), 0.39, 0.36), ((0, 1.4, 0), 0.36, 0.33)],
           sides=10, axis=Y)
    S.box("pelvis", "buckle", (0, 1.3, 0.37), (0.2, 0.15, 0.06), bevel=0.02)
    case()


def case():
    """The operator's tool case on the rear right hip: a chamfered box, a darker lid with a light rim, a red seal,
    a big open-end wrench strapped across its outer face (one mass with the case, clear of the thigh)."""
    S.box("pelvis", ("case_lt", "case", "case_dk"), (-0.22, 1.05, -0.43), (0.52, 0.36, 0.22), bevel=0.04, taper=0.94)
    S.box("pelvis", ("case_lt", "case_dk", "case_dk"), (-0.22, 1.26, -0.43), (0.56, 0.1, 0.26), bevel=0.03)        # lid
    S.lathe("pelvis", "seal", (-0.38, 1.15, -0.53), (-0.38, 1.15, -0.58), [(0.085, 0.0), (0.085, 0.6), (0.06, 1.0)], sides=7)
    jaw = [(-0.22, -0.045), (0.1, -0.045), (0.15, -0.1), (0.24, -0.1), (0.28, -0.05), (0.18, -0.04), (0.18, 0.04),
           (0.28, 0.05), (0.24, 0.1), (0.15, 0.1), (0.1, 0.045), (-0.22, 0.045), (-0.25, 0.0)]
    along, up_ = Vector((0.87, 0.5, 0)), Vector((-0.5, 0.87, 0))
    S.profile("pelvis", ("steel", "steel_dk", "steel_dk"), jaw, 0.045, origin=(-0.27, 1.06, -0.56), u=along, v=up_)


def leg(s, side):
    """Digitigrade goat leg: haunch, knee forward, gaskin back to a built hock, short cannon, cloven hoof."""
    thigh, shin, foot = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    knee, hock = Vector(S.mirror(KNEE_P, s)), Vector(S.mirror(HOCK_P, s))
    x = s * KNEE_X
    S.limb(thigh, FUR, (s * 0.27, 1.03, 0.0), knee, (0.25, 0.29), (0.16, 0.17), swell=1.12)
    S.joint(shin, "fur_dk", knee, 0.16, 0.17, grow=1.1)
    S.limb(shin, ("fur", "fur", "fur_dk"), knee, hock, (0.15, 0.17), (0.09, 0.1), swell=1.12)
    S.joint(shin, "fur_dk", hock, 0.11, 0.11, grow=1.15)
    S.limb(foot, "fur_dk", hock, (x, 0.12, -0.02), 0.09, 0.13)
    for t in (-1, 1):
        cx = x + t * 0.088
        S.hull(foot, HOOF, [(cx - 0.07, 0.18, -0.12), (cx + 0.07, 0.18, -0.12), (cx - 0.08, 0.0, -0.14), (cx + 0.08, 0.0, -0.14),
                            (cx - 0.088, 0.0, 0.18), (cx + 0.088, 0.0, 0.18), (cx - 0.06, 0.14, 0.2), (cx + 0.06, 0.14, 0.2),
                            (cx - 0.045 + t * 0.02, 0.0, 0.37), (cx + 0.045 + t * 0.02, 0.0, 0.37), (cx + t * 0.02, 0.08, 0.35)])


def hand(bone, wrist, along, palm, curl):
    """A shaped hand in one hull: wrist, a wide knuckle line, the fingers curled toward `palm`; and a thumb."""
    d, n = Vector(along).normalized(), Vector(palm).normalized()
    w = d.cross(n).normalized()
    pts = [wrist + n * a * 0.08 + w * b * 0.085 for a in (-1, 1) for b in (-1, 1)]
    pts += [wrist + d * 0.19 + n * a + w * b for a in (-0.06, 0.05) for b in (-0.11, 0.11)]
    pts += [wrist + d * (0.3 - 0.1 * curl) + n * (a + 0.14 * curl) + w * b for a in (-0.02, 0.06) for b in (-0.085, 0.085)]
    S.hull(bone, "fur_dk", pts)
    S.loft(bone, "fur_dk", [(wrist + d * 0.04 + w * 0.08, 0.055), (wrist + d * 0.15 + w * 0.17 + n * 0.04, 0.05),
                            (wrist + d * 0.24 + w * 0.19 + n * 0.1, 0.0)], sides=5)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.hull(up, DARK, S.ball(sh + Vector((s * 0.03, 0.02, 0)), (0.2, 0.17, 0.21), n=16, axis=(s * 0.5, 1, 0)))
    S.limb(up, FUR, sh, elbow, (0.16, 0.17), (0.12, 0.13), swell=1.12)
    S.joint(fore, "fur_dk", elbow, 0.13, 0.13, grow=1.1)
    S.limb(fore, FUR, elbow, elbow.lerp(wrist, 0.92), (0.13, 0.14), (0.1, 0.105), swell=1.18)
    if side == "L":     # closed on the dart: a faceted fist round the shaft, knuckles up, the thumb along it
        S.hull(fore, "fur_dk", S.ball(wrist, (0.15, 0.13, 0.15), n=12, axis=AIM))
        up_ = (Y - AIM * AIM.dot(Y)).normalized()
        S.box(fore, "fur_dk", wrist + up_ * 0.1 + X * 0.02, (0.2, 0.24, 0.12), bevel=0.04, axes=(X, AIM, up_), taper=0.8)
    else:               # free: hanging open, fingers curled in
        hand(fore, wrist, wrist - elbow + Vector((0, 0, 0.1)), (1, 0, 0.3), 0.6)


def dart():
    """On its own bone (thrown): an iron butt ferrule, a two-tone shaft, the orange lashing, an iron socket, then a
    diamond-section leaf blade with a ridge and two swept-back barbs, ending on the original's tip point."""
    def at(t):
        return JAV_BUTT.lerp(JAV_TIP, t)

    u = (X - AIM * AIM.dot(X)).normalized()          # across the blade, flat to the match camera
    v = AIM.cross(u).normalized()                    # its thickness
    S.lathe("dart", "iron", JAV_BUTT, at(0.07), [(0.05, 0.0), (0.09, 0.25), (0.09, 0.8), (0.075, 1.0)], sides=6)
    S.lathe("dart", ("shaft", "shaft", "shaft_dk"), at(0.06), at(0.53), [(0.072, 0.0), (0.075, 0.5), (0.07, 1.0)], sides=6)
    S.lathe("dart", ("scarf", "scarf", "scarf_dk"), at(0.52), at(0.645), [(0.085, 0.0), (0.125, 0.2), (0.125, 0.8), (0.085, 1.0)], sides=6)
    S.lathe("dart", "iron", at(0.635), at(0.7), [(0.08, 0.0), (0.095, 0.35), (0.07, 1.0)], sides=6)       # socket
    S.loft("dart", ("steel", "steel", "steel_dk"), [(at(0.66), 0.07, 0.05), (at(0.71), 0.2, 0.075), (at(0.79), 0.19, 0.07),
                                                    (at(1.0), 0.0)], sides=4, shape="point", side=X, front=Y, axis=AIM)
    for k in (-1, 1):    # barbs: from the blade's shoulder back past the socket
        root, barb = at(0.72) + u * k * 0.15, at(0.6) + u * k * 0.235
        S.hull("dart", ("steel", "steel_dk", "steel_dk"), [root + v * 0.04, root - v * 0.04, at(0.69) + u * k * 0.05 + v * 0.035,
                                                           at(0.69) + u * k * 0.05 - v * 0.035, at(0.76) + u * k * 0.1, barb])


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
    dart()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


def _satyr_cast(f, first, last, _hit):
    """Feitico do satiro (spell): arqueia o peito para tras e ergue o braco direito vazio bem alto para cima-frente
    acima da mascara de chifres (enquanto a esquerda mantem o dardo firme fora do flanco esquerdo)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-16.0, -14.0, 0.0),
        "head": sc(-12.0, 10.0, 0.0),
        "arm.R": sc(-136.0, -16.0, -32.0),
        "forearm.R": sc(-14.0, 0.0, -10.0),
        "arm.L": sc(-14.0, 8.0, 10.0),
        "forearm.L": sc(-8.0, 0.0, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_satyr_cast, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})


# the dart is thrown: its own bone on the left hand, gone after the hit and back by the end of the clip (hand_unit._thrown)
BLADE = JAV_TIP - Vector(WRIST["L"])
DART = [("dart", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (JAV_TIP - JAV_BUTT).normalized() * 0.5))]
H.build("n00A", "biped", PALETTE, make, joints(), extras=DART, thrown="dart",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f}", keyed=animate)
