"""Succubus (n008, family harpy), v3: the Furnace Company's saleswoman (user 2026-12-10, tools/v2/CHAOS-CORP.md).

    UNIT_SCRIPT=tools/v2/units/n008.py OUT_ID=n008-v3 tools/blender/hand_review.sh n008 harpy

Same skeleton, pose constants and build call as tools/blender/units/n008.py. v3 dresses the v2 body in the Company's
black: charcoal fitted trousers down to the boots, a charcoal jacket (a step darker, its own lighter top) with a
flared hem over the hips and a magenta blouse V at the chest, one grey belt with the gold buckle; arms, hands, hood,
mask, horns, wings and the violet heart keep v2's identity colours. The dagger keeps its end points and gets a broad
two-tone leaf blade and a swept gold crescent guard.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a lighter top for the body, the hood and the pauldrons and a darker leather
    "red": 0xE04CB0, "red_dk": 0xB03A8C, "hood": 0x6A4690, "wing": 0xCDBFA8, "wing_lt": 0xE4DAC6,
    "steel": 0x5E4A76, "horn": 0xF2E8CA, "gold": 0xD8AE50, "heart": 0xB43CFF, "heart_lt": 0xD27CFF,
    "wand": 0x6A4634, "boot": 0x74667E, "boot_dk": 0x54485E, "claw": 0x3E3646, "belt": 0x7C7684, "blade": 0xC8CCD6,
    "red_lt": 0xEC6CC2, "hood_lt": 0x7E5AA6, "hood_dk": 0x563A78, "steel_lt": 0x8E80AA, "wing_dk": 0xB3A28C,
    # v3, the Company's uniform: charcoal trousers, a jacket a step darker (each with a lighter top), one grey belt
    "pants_lt": 0x575060, "pants": 0x403A48, "pants_dk": 0x2E2934, "coat_lt": 0x4A4252, "coat": 0x2B2630, "coat_dk": 0x1F1B23,
    "belt_lt": 0x9C96A2, "blade_dk": 0x8E94A4,
}
BODY = ("red_lt", "red", "red_dk")
HOOD = ("hood_lt", "hood", "hood_dk")
PLATE = ("steel_lt", "steel", "boot_dk")
PANTS = ("pants_lt", "pants", "pants_dk")
COAT = ("coat_lt", "coat", "coat_dk")
BELT = ("belt_lt", "belt", "belt")

# metros do biped; 0,0029 m por pixel na frente e no perfil da prancha
HIP, KNEE, ANKLE, LEG_X = 1.2, 0.7, 0.26, 0.13
WAIST, NECK, TOP = 1.55, 2.2, 2.75
SH = (0.4, 2.05, 0.0)
EL_L, HAND_L = (0.54, 1.72, 0.06), (0.66, 1.62, 0.34)       # esquerda: punhal erguido e mais à frente
EL_R, HAND_R = (-0.52, 1.58, 0.08), (-0.52, 1.50, 0.48)      # direita: coração violeta adiante, claro fora das asas
ROOT, ELB, TIP = (0.18, 2.02, -0.18), (0.76, 2.52, -0.58), (1.32, 2.98, -1.02)     # abertas para fora e para trás: enquadram cabeça e mãos sem cobri-las
UP_DIR, LOW_DIR = (0.55, 0.25, -0.10), (0.55, -0.15, -0.25)   # direcao de repouso dos ossos de asa da familia
WIDTH = (-0.22, -0.42, -0.24)                                 # sentido da largura da membrana

# the trunk's sections: (height, half width, half depth front, half depth back)
TRUNK = S.body([(0.96, 0.2, 0.16, 0.17), (1.14, 0.33, 0.24, 0.27), (1.34, 0.32, 0.23, 0.25), (1.56, 0.24, 0.19, 0.18),
                (1.86, 0.36, 0.31, 0.23), (2.08, 0.4, 0.28, 0.25), (2.26, 0.2, 0.19, 0.2)])


def mx(p, s):
    return (p[0] * s, p[1], p[2])


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def along(p, w, k):
    return tuple(p[i] + w[i] * k for i in range(3))


def both(points):
    """The points and their mirror images (a point on the middle once)."""
    return [mx(p, s) for p in points for s in ((1, -1) if p[0] else (1,))]


def head():
    """A smooth cream mask in a peaked plum hood; thick cream horns curve up through it."""
    hood = [*S.ball((0, 2.46, -0.1), (0.31, 0.3, 0.3), n=16), (0, 2.96, -0.3), (0, 2.2, -0.34)]
    hood += both([(0.25, 2.66, 0.14), (0, 2.78, 0.2), (0.27, 2.36, 0.12)])
    S.hull("head", HOOD, hood)
    mask = [(0.17, 2.64, 0.2), (0.2, 2.46, 0.2), (0.11, 2.27, 0.22), (0, 2.16, 0.25), (0, 2.62, 0.33), (0, 2.42, 0.39),
            (0, 2.26, 0.33), (0.15, 2.4, 0.06), (0.1, 2.52, 0.33)]
    S.hull("head", ("horn", "horn", "wing"), both(mask))
    for s in (-1, 1):
        S.loft("head", "horn", [((s * 0.2, 2.54, -0.02), 0.17), ((s * 0.4, 2.72, -0.02), 0.155), ((s * 0.47, 2.92, -0.04), 0.115),
                                ((s * 0.44, 3.1, -0.07), 0.065), ((s * 0.4, 3.22, -0.1), 0.0)], sides=6, side=S.X, front=S.Z)


def torso():
    def waist(p):
        w = min(max((p[1] - 1.62) / 0.2, 0.0), 1.0)
        return {"spine": w, "pelvis": 1.0 - w}

    # trousers to the belt, the jacket from a flared hem over the hips to the collar: two garments, overlapping
    for part in S.loft("pelvis", PANTS, [TRUNK(t) for t in (0.96, 1.14, 1.34, 1.56)], sides=10, **TRUNK.frame):
        H.soft(part, waist)
    hem = [TRUNK(1.28, 0.07), TRUNK(1.34, 0.09), TRUNK(1.5, 0.035), TRUNK(1.56, 0.03)]
    for part in S.loft("pelvis", COAT, [*hem, *(TRUNK(t, 0.03) for t in (1.86, 2.08)), TRUNK(2.26)], sides=10, **TRUNK.frame):
        H.soft(part, waist)
    S.plate("spine", "red", TRUNK, [(-0.2, 2.02), (0.2, 2.02), (0.0, 1.6)], lift=0.065, sink=0.0)     # the blouse V
    S.belt("pelvis", BELT, TRUNK, 1.44, 1.58, lift=0.075, sides=10)
    S.box("pelvis", "gold", (0, 1.51, 0.25), (0.24, 0.16, 0.1), taper=0.75)
    # the cowl: one plum mass over the shoulders, a V down the chest, a tail down the back between the wings
    cowl = S.ring_points([((0, 2.08, 0.0), 0.33, 0.29, 0.27), ((0, 2.18, 0.0), 0.37, 0.31, 0.29), ((0, 2.36, -0.02), 0.25, 0.23, 0.25)],
                         sides=8, axis=S.Y)
    S.hull("spine", HOOD, [*cowl, (0, 1.93, 0.33), (0, 1.9, -0.28)])
    S.loft("spine", "hood_dk", [((0, 2.2, -0.24), 0.2, 0.08), ((0, 1.95, -0.27), 0.17, 0.07), ((0, 1.62, -0.25), 0.0, 0.0)],
           sides=4, shape="point", side=S.X, front=S.Z)


def legs(s, side):
    x = s * LEG_X
    thigh, shin, foot = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, ank = (x, HIP + 0.04, 0.0), (x, KNEE, 0.02), (x, ANKLE, 0.0)
    S.joint(thigh, PANTS, hip, 0.2, 0.2, grow=1.0)
    S.limb(thigh, PANTS, hip, knee, (0.2, 0.2), (0.14, 0.15), swell=1.1, bend=(0, 0, 0.04))
    S.joint(shin, "boot", knee, 0.15, 0.15, grow=1.1)                                       # the boot's cuff over the knee
    calf = S.limb(shin, "boot", knee, ank, (0.15, 0.15), (0.085, 0.085), swell=1.12, bend=(0, 0, -0.05))
    S.split(calf, (x, KNEE - 0.27, 0), (0, -1, 0.25), tone="boot_dk")
    S.joint(foot, "boot_dk", ank, 0.09, 0.09, grow=1.1)
    S.loft(foot, "boot", [(ank, 0.085, 0.085), ((x, 0.17, 0.08), 0.12, 0.08), ((x, 0.1, 0.18), 0.14, 0.06)], sides=6)
    for dx in (-0.1, 0.0, 0.1):       # three talons, broad at the root
        base = (x + dx, 0.12, 0.14)
        S.loft(foot, "claw", [(base, 0.065, 0.06), ((x + dx * 1.35, 0.07, 0.31), 0.05, 0.05), ((x + dx * 1.5, -0.03, 0.43), 0.0, 0.0)],
               sides=4)


def pauldron(s, side):
    """A steel shoulder shell with a lighter top and one big spike, on the upper arm as the original's."""
    bone = f"arm.{side}"
    shell = [(0.3, 2.28, 0.17), (0.3, 2.28, -0.12), (0.48, 2.34, 0.02), (0.64, 2.2, 0.19), (0.64, 2.2, -0.16), (0.72, 2.1, 0.02),
             (0.64, 1.98, 0.21), (0.64, 1.98, -0.18), (0.7, 1.97, 0.02), (0.34, 2.04, 0.22), (0.34, 2.04, -0.12)]
    S.hull(bone, PLATE, [mx(p, s) for p in shell])
    S.loft(bone, "steel_lt", [((s * 0.54, 2.2, 0.02), 0.13), ((s * 0.74, 2.33, 0.02), 0.09), ((s * 0.94, 2.48, 0.02), 0.0)], sides=4)


def arms(s, side, el, hand):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh = mx(SH, s)
    S.joint(up, "red", sh, 0.17, 0.17, grow=1.05)
    S.limb(up, "red", sh, el, 0.17, 0.135, swell=1.08, sides=6)
    S.joint(fore, "red", el, 0.135, 0.14, grow=1.08)
    S.limb(fore, "red", el, hand, 0.14, 0.105, swell=1.08, sides=6)
    pauldron(s, side)


def heart():
    """The violet heart of smoke (Allure) over the open right palm (-x), on the forearm: what she holds and what
    the hand pushes in the attack. Two faceted lobes that share the point below."""
    S.hull("forearm.R", "red_dk", S.ball((HAND_R[0], HAND_R[1] - 0.03, HAND_R[2] + 0.05), (0.14, 0.07, 0.16), n=12))    # open palm
    cx, y, z = HAND_R[0], HAND_R[1] + 0.07, HAND_R[2] + 0.1
    for s in (-1, 1):
        lobe = S.ball((cx + s * 0.13, y + 0.36, z), (0.16, 0.15, 0.17), n=12)
        S.hull("forearm.R", ("heart_lt", "heart", "heart"), [*lobe, (cx, y, z), (cx - s * 0.02, y + 0.3, z)])


def dagger():
    """The dagger in the left fist, pointing forward and up: pommel, grip through the fist, gold guard, a broad blade
    with a ridge. The tip is the original's point."""
    hx, hy, hz = HAND_L
    S.hull("forearm.L", "red_dk", S.ball((hx, hy - 0.02, hz + 0.03), (0.125, 0.12, 0.13), n=12))                         # fist
    back, guard, tip = Vector((hx - 0.01, hy - 0.05, hz - 0.13)), Vector((hx + 0.03, hy + 0.07, hz + 0.19)), Vector((hx + 0.12, hy + 0.26, hz + 0.66))
    S.lathe("forearm.L", "wand", back, guard, [(0.0, -0.12), (0.08, 0.0), (0.06, 0.3), (0.065, 1.0)], sides=6)
    run = (tip - guard).normalized()
    side = run.cross(Vector((0, 1, 0))).normalized()             # across the blade, level
    flat = side.cross(run).normalized()                           # the blade's flat faces up and down
    # a crescent guard swept toward the point: a chamfered bar with its horns forward
    horns = [guard + side * k * 0.24 + run * 0.12 + flat * f for k in (-1, 1) for f in (-0.035, 0.035)]
    bar = [guard + side * k * 0.11 + run * r + flat * f for k in (-1, 1) for r in (-0.04, 0.05) for f in (-0.06, 0.06)]
    S.hull("forearm.L", ("gold", "gold", "wand"), [*horns, *bar])
    # a broad leaf, widest a third of the way, waisted, then a long point; its under facets a darker steel
    leaf = [(0.02, 0.13, 0.06), (0.3, 0.2, 0.065), (0.62, 0.13, 0.055), (0.84, 0.075, 0.04)]
    S.loft("forearm.L", ("blade", "blade", "blade_dk"), [*((guard.lerp(tip, t), w, d) for t, w, d in leaf), (tip, 0.0, 0.0)],
           sides=4, shape="point", side=side, front=flat)


def scallop(a, b, hub, depth):
    """Two points of a trailing edge between a and b, drawn in toward the hub."""
    out = []
    for t in (0.33, 0.67):
        p = Vector(a).lerp(Vector(b), t)
        out.append(p + (Vector(hub) - p).normalized() * depth)
    return out


def wing(s, n):
    """A bat wing swept up, out and back: the plum arm on the leading edge with a knuckle, one
    finger from the knuckle, three scalloped membranes in the two leather tones. The membranes are soft: root and
    knuckle follow the upper bone, the finger tips the lower."""
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    r, e, t = mx(ROOT, s), mx(ELB, s), mx(TIP, s)
    w = mx(WIDTH, s)
    f2 = along(along(lerp(e, t, 0.5), w, 1.25), (s, 0, -0.1), 0.48)           # middle finger tip: cupped outward, so the
    # membrane shows a face to the front and to the match camera, not only its edge
    f3 = along(along(e, w, 1.45), (s, 0, 0), 0.42)                            # inner finger tip
    hip = along(r, w, 0.95)                                                   # where the membrane meets the back
    corners = ((r, {up: 1.0}), (hip, {up: 1.0}), (e, {up: 1.0}), (f3, {up: 1.0}), (f2, {low: 1.0}), (t, {low: 1.0}))

    def weigh(p):
        return min(corners, key=lambda c: (Vector(p) - Vector(c[0])).length_squared)[1]

    rims = (("wing", [t, *scallop(t, f2, e, 0.12), f2]),
            ("wing_lt", [f2, *scallop(f2, f3, e, 0.14), f3]),
            ("wing_dk", [f3, *scallop(f3, hip, e, 0.16), hip, r]))   # behind the head a step darker: the cream horns
                                                                     # and mask stay the lightest thing on her
    for tone, rim in rims:
        H.soft(S.membrane(up, tone, e, rim, 0.06), weigh)
    S.joint(up, "steel", r, 0.12, 0.12, grow=1.1, n=10)
    S.limb(up, "steel", r, e, (0.12, 0.1), (0.095, 0.085), swell=1.1, sides=6)
    S.joint(low, "steel", e, 0.1, 0.1, grow=1.25, n=10)
    S.loft(low, "steel", [(e, 0.095), (along(lerp(e, t, 0.5), (s, 0.5, 0), 0.05), 0.07), (t, 0.0)], sides=5)
    S.loft(low, "steel", [(e, 0.085), (lerp(e, f2, 0.5), 0.07), (f2, 0.0)], sides=4)       # one finger; the tones carry the rest


def make():
    head()
    torso()
    for s, side, el, hand in ((1, "L", EL_L, HAND_L), (-1, "R", EL_R, HAND_R)):
        legs(s, side)
        arms(s, side, el, hand)
    heart()
    dagger()
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": (mx(SH, 1), EL_L), "forearm.L": (EL_L, HAND_L), "arm.R": (mx(SH, -1), EL_R), "forearm.R": (EL_R, HAND_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.1, 0.4))
    for s, n in ((1, 1), (-1, 2)):
        r, e = mx(ROOT, s), mx(ELB, s)      # cabecas nas juntas do modelo, caudas na direcao de repouso da familia
        out[f"wing{n}.upper"] = (r, along(r, mx(UP_DIR, s), 0.7))
        out[f"wing{n}.lower"] = (e, along(e, mx(LOW_DIR, s), 0.7))
    return out


H.build("n008", "harpy", PALETTE, make, joints(), hand="R:-", own_arm=True, flat=True)      # a mão direita é nua (o coração paira): a medida lia o coração como lâmina e o soco reprovava
