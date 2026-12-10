"""Lesser Vampire (h01V), geometry standard v2: the original's concept, skeleton and pose (tools/blender/units/h01V.py).

    UNIT_SCRIPT=tools/v2/units/h01V.py OUT_ID=h01V-v2 tools/blender/hand_review.sh h01V biped

Short pale ghoul in a vampire-purple trench coat. The trunk is one lofted coat with sloped shoulders a tone lighter,
a turned-up collar open in a V over a dark shirt, lapels; the skirt is ONE pleated bell to the knee, soft on the
thighs, its hem a few large points. A sculpted bald head (cheekbones, pointed chin, brow over slanted lime eyes,
swept pointed ears), the flying goggles pushed up on the forehead (dark strap, lime lenses: the one accent). Bare
pale shins in slouched boots. Small bat wings on the back: four dark finger bones fanned from a knuckle, three
lilac membranes with scalloped trailing edges. Right hand: a fist round a trench knife (grip, drawn guard, a wide
two-tone blade with a clipped point) whose tip and butt are the original's points; left hand open, clawed.
"""
import itertools
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a top tone for the head and an under tone for the blade; the membrane
    # (wing_dk) a pale, slightly pinker lilac well above the coat, so the wings read apart from it at true size
    "coat": 0x5A3492, "coat_dk": 0x3E2466, "coat_lt": 0x7650B0, "skin": 0xDCD2BC, "skin_dk": 0xB5A890, "eye": 0xB6F020,
    "black": 0x3A2A40, "boot": 0x33262E, "sole": 0x2A2028, "wing": 0x3A2C4A, "wing_dk": 0xB088D8, "blade": 0xC8CED6,
    "hilt": 0x4A3A44,
    "skin_lt": 0xEAE2CE, "blade_dk": 0x8E96A2,
}
COAT = ("coat_lt", "coat", "coat_dk")
YOKE = COAT
SKIN = ("skin_lt", "skin", "skin_dk")
BOOT = ("boot", "boot", "sole")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.86, 0.5, 0.13, 0.19, 0.21
WAIST, NECK, TOP = 1.15, 1.8, 2.42
SH_X, SH_Y = 0.4, 1.76
# pose do papel (stealth): os dois braços dobrados à frente; a direita leva a faca apontando à frente
# cotovelo baixo junto à cintura, antebraço subindo à frente, faca nivelada: o ângulo faca/antebraço deixa o stab recuar a mão
ELBOW, WRIST, HAND = (0.54, 1.2, 0.0), (0.38, 1.5, 0.46), (0.34, 1.5, 0.66)
HEM, SKIRT_TOP = 0.58, 1.12
SKIRT_MID = (HEM + SKIRT_TOP) / 2

CHEST = S.body([(1.08, 0.3, 0.24, 0.24), (1.3, 0.34, 0.27, 0.25), (1.52, 0.4, 0.3, 0.28), (1.66, 0.41, 0.29, 0.28),
                (1.78, 0.33, 0.25, 0.25), (1.9, 0.18, 0.16, 0.16)])
# the head's section: cheekbones wide, a deep skull behind (metres, scaled per row)
SKULL = [(0.19, 0.0), (0.15, 0.17), (0.0, 0.215), (-0.15, 0.17), (-0.19, 0.0), (-0.16, -0.16), (0.0, -0.22), (0.16, -0.16)]
HEAD_ROWS = ((1.9, 0.42, 0.05), (1.98, 0.72, 0.035), (2.08, 0.95, 0.02), (2.2, 1.04, 0.01), (2.31, 1.0, 0.0), (2.38, 0.82, 0.0),
             (2.43, 0.42, -0.01))
FOLDS = 6
BLADE = [(1, 0), (0.6, 1), (-0.6, 1), (-1, 0), (-0.6, -1), (0.6, -1)]      # a flat blade: a broad top, bevelled edges
# the coat skirt, top to hem: height, half width, front, back, pleat depth, hem zigzag; then stepped in underneath
SKIRT = ((1.15, 0.31, 0.245, 0.245, 0.0, 0.0), (0.95, 0.37, 0.28, 0.29, 0.05, 0.0), (0.76, 0.44, 0.33, 0.34, 0.1, 0.0),
         (HEM, 0.5, 0.37, 0.38, 0.12, 0.08), (0.66, 0.34, 0.25, 0.26, 0.0, 0.0))
# wings: the original's finger tips (x out, y up) and root, swept back as x grows
ROOT = (0.1, 1.86)
FINGERS = [(0.5, 2.3), (0.86, 2.02), (0.82, 1.5), (0.44, 1.12)]


def mir(p, s):
    return Vector((s * p[0], p[1], p[2]))


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve; o meio divide-se entre as duas."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    if abs(p[0]) < 0.08:
        return {"pelvis": 0.45, "thigh.L": 0.275, "thigh.R": 0.275}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    """Bald sculpted skull, brow over slanted lime eyes, a nose ridge, swept pointed ears, goggles up on the forehead."""
    S.loft("head", SKIN, [((0, y, 0.02 + dz), [(a * k, b * k) for a, b in SKULL]) for y, k, dz in HEAD_ROWS], axis=Y)
    S.wedge("head", "skin", (0, 2.17, 0.215), (0.34, 0.06, 0.1), bevel=0.012)                           # brow
    S.loft("head", "skin_dk", [((0, 2.15, 0.235), 0.03, 0.02), ((0, 2.06, 0.27), 0.045, 0.04), ((0, 2.02, 0.235), 0.035, 0.02)],
           sides=4, side=X, front=Z)                                                                   # nose
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.09, 2.125, 0.215), (0.085, 0.06, 0.05), bevel=0.01,
              axes=((1, s * 0.3, 0), (-s * 0.3, 1, 0), Z))
        S.loft("head", SKIN, [((s * 0.17, 2.1, -0.02), 0.075, 0.035), ((s * 0.27, 2.16, -0.06), 0.05, 0.025),
                              ((s * 0.34, 2.25, -0.1), 0.0, 0.0)], sides=4, side=Y, front=Z)           # ear
    # the goggles: a dark strap round the skull, two rimmed lime lenses tipped up on the forehead
    S.loft("head", "coat_dk", [((0, y, 0.02), [(a * 1.07, b * 1.07) for a, b in SKULL]) for y in (2.25, 2.31)], axis=Y)
    up = Vector((0, 0.85, 0.53)).normalized()
    for s in (-1, 1):
        c = Vector((s * 0.105, 2.32, 0.17))
        S.lathe("head", "black", c - up * 0.05, c + up * 0.06, [(0.1, 0.0), (0.108, 0.5), (0.1, 1.0)], sides=8)
        S.lathe("head", "eye", c + up * 0.04, c + up * 0.1, [(0.089, 0.0), (0.081, 1.0)], sides=8)
    S.box("head", "black", (0, 2.32, 0.245), (0.07, 0.05, 0.05), bevel=0.01)                            # bridge


def collar():
    """Turned-up coat collar open in a V at the throat over the dark shirt (on the head bone, as the original's)."""
    S.loft("head", "black", [((0, 1.72, 0.06), 0.14, 0.08), ((0, 1.96, 0.06), 0.15, 0.09)], sides=6, axis=Y)
    rows = ((1.74, 0.28, 0.21, 0.23), (1.84, 0.3, 0.23, 0.25), (1.95, 0.33, 0.25, 0.27))
    S.loft("head", YOKE, [((0, y, -0.02), S.pleated(w, f, b, folds=5, gap=38, apex=0.2)) for y, w, f, b in rows], axis=Y)


def torso():
    S.loft("spine", COAT, [CHEST(y) for y in (1.08, 1.3, 1.52, 1.66, 1.78, 1.9)], sides=12, **CHEST.frame)
    for s in (-1, 1):       # sloped shoulder: cloth rounded over the arm's pivot, running up to the collar
        cap = S.ball((s * 0.37, 1.7, -0.01), (0.19, 0.13, 0.18), n=16)
        S.mass("spine", YOKE, [*cap, (s * 0.12, 1.88, 0.15), (s * 0.12, 1.88, -0.17), (s * 0.15, 1.7, 0.25), (s * 0.15, 1.7, -0.25)])
        S.plate("spine", "coat_lt", CHEST, [(s * 0.02, 1.46), (s * 0.12, 1.8), (s * 0.22, 1.76), (s * 0.08, 1.46)], lift=0.05)   # lapel
    S.plate("spine", "black", CHEST, [(-0.11, 1.84), (0.11, 1.84), (0, 1.46)], lift=0.025)               # shirt in the V
    S.loft("pelvis", "coat_dk", [((0, y, 0.0), w, d) for y, w, d in ((1.04, 0.31, 0.25), (1.07, 0.33, 0.27), (1.17, 0.33, 0.27),
                                                                     (1.2, 0.31, 0.25))], sides=12, axis=Y)          # belt
    skirt()


def skirt():
    """The coat below the belt: one pleated bell to the knee, a few large hem points, stepped in underneath."""
    rings = [[(u, y - (zig if i % 3 == 0 else 0.0), v) for i, (u, v) in enumerate(S.pleated(w, f, b, folds=FOLDS, deep=deep))]
             for y, w, f, b, deep, zig in SKIRT]
    tones = (None, None, None, "coat_dk")
    for part in S.skin("pelvis", COAT, rings, paint=lambda k, i: tones[k]):
        H.soft(part, hem)


def leg(s, side):
    kx = s * KNEE_X
    hip, knee = Vector((s * LEG_X, HIP + 0.04, 0)), Vector((kx, KNEE, 0))
    S.limb(f"thigh.{side}", "skin", hip, knee, 0.13, 0.105, sides=7)
    S.joint(f"shin.{side}", "skin", knee + Vector((0, 0, 0.02)), 0.105, 0.1, grow=1.1, n=10)
    S.limb(f"shin.{side}", "skin_dk", knee, (kx, 0.3, 0), 0.1, 0.085, swell=1.1, sides=7)
    # the boot: a slouched shaft wider at its top, on the ankle; a toe-capped foot and a sole
    S.loft(f"shin.{side}", BOOT, [((kx, 0.4, -0.01), 0.15, 0.15), ((kx, 0.36, -0.01), 0.17, 0.17), ((kx, 0.24, 0.0), 0.135),
                                  ((kx, ANKLE - 0.01, 0.0), 0.14, 0.15, 0.15)], sides=7, axis=-Y)
    foot = []
    for o in (-1, 1):
        foot += [(kx + o * 0.14, 0.04, -0.16), (kx + o * 0.12, 0.22, -0.12), (kx + o * 0.15, 0.04, 0.16), (kx + o * 0.12, 0.19, 0.08),
                 (kx + o * 0.12, 0.04, 0.37), (kx + o * 0.08, 0.12, 0.37)]
    S.mass(f"foot.{side}", BOOT, foot)
    S.loft(f"foot.{side}", "sole", [((kx, 0.025, z), w, 0.025) for z, w in ((-0.17, 0.12), (-0.13, 0.15), (0.2, 0.16), (0.39, 0.1))],
           shape="rect", side=X, front=Y, axis=Z)


def sleeve(s, side):
    """Upper arm from under the shoulder cloth, an elbow on its pivot, the forearm, a turned-back dark cuff."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * (SH_X - 0.04), SH_Y - 0.02, 0)), mir(ELBOW, s), mir(WRIST, s)
    S.limb(up, COAT, sh, el, (0.16, 0.165), (0.13, 0.135), swell=1.06, sides=7)
    S.joint(fore, "coat", el, 0.135, 0.14, grow=1.1, n=12)
    S.limb(fore, "coat", el, lerp(el, wr, 0.75), 0.14, 0.13, sides=7)
    S.loft(fore, "coat_dk", [(lerp(el, wr, 0.66), 0.14), (lerp(el, wr, 0.74), 0.18), (lerp(el, wr, 0.98), 0.185),
                             (lerp(el, wr, 1.02), 0.15)], sides=7)
    return wr


def arm_l():
    """Left hand open in front: a palm, three hooked fingers and a thumb."""
    wr, hd = sleeve(1, "L"), Vector(HAND)
    run = (hd - wr).normalized()
    palm = wr.lerp(hd, 0.55)
    S.hull("forearm.L", SKIN[1], S.ball(palm, (0.13, 0.07, 0.11), n=12, axis=Z))
    for dx in (-0.08, 0.0, 0.08):
        base = palm + Vector((dx, 0.0, 0.07))
        tip = base + run * 0.12 + Vector((dx * 0.4, -0.12, 0.04))
        S.loft("forearm.L", "skin", [(base, 0.045, 0.04), (base + run * 0.09 + Vector((0, -0.02, 0)), 0.04), (tip, 0.0)],
               sides=4, side=X, front=Y)
    S.loft("forearm.L", "skin", [(palm + Vector((-0.1, 0.02, -0.02)), 0.045), (palm + Vector((-0.16, 0.0, 0.08)), 0.0)], sides=4)


def arm_r():
    """Right fist round the knife's grip, the thumb along the top."""
    sleeve(-1, "R")
    x, y, z = mir(HAND, -1)
    S.hull("forearm.R", "skin", S.ball((x, y, z - 0.04), (0.14, 0.12, 0.12), n=14, axis=Z))
    S.loft("forearm.R", "skin", [((x + 0.05, y + 0.08, z - 0.1), 0.045), ((x + 0.02, y + 0.11, z + 0.05), 0.035)], sides=4)


def knife():
    """Trench knife on forearm.R: the grip (butt where the original's ends), a drawn guard, a wide flat blade with a clipped point whose tip
    is the original's (the strike was tuned on it)."""
    x, y, z = mir(HAND, -1)
    S.lathe("forearm.R", "hilt", (x, y, z - 0.16), (x, y, z + 0.07), [(0.075, 0.0), (0.085, 0.1), (0.055, 0.25), (0.06, 1.0)],
            sides=6)
    guard = [(-0.17, -0.02), (-0.15, 0.05), (0.15, 0.05), (0.17, -0.02), (0.14, -0.07), (0.1, -0.025), (-0.1, -0.025),
             (-0.14, -0.07)]
    S.profile("forearm.R", "hilt", guard, 0.06, origin=(x, y, z + 0.09), u=X, v=Y, bevel=0.01)
    tip = (x, y - 0.04, z + 0.68)
    S.loft("forearm.R", ("blade", "blade", "blade_dk"),
           [((x, y, z + 0.11), 0.13, 0.05), ((x, y - 0.005, z + 0.18), 0.155, 0.06), ((x + 0.005, y - 0.015, z + 0.36), 0.162, 0.055),
            ((x + 0.02, y - 0.025, z + 0.5), 0.148, 0.05), ((x + 0.035, y - 0.033, z + 0.6), 0.085, 0.035), (tip, 0.0, 0.0)],
           outline=BLADE, side=X, front=Y, axis=Z)


def wings():
    """Bat wings on the back (spine): a knuckle at each root, four dark finger bones fanned to the original's tips, three
    lilac membranes between them, their trailing edges scalloped toward the root."""
    for s in (1, -1):
        def pt(x, y, back=0.0, s=s):
            return Vector((s * x, y, -0.25 - (x - 0.1) * 0.5 - back))
        root = pt(*ROOT)
        rim = []
        for (x0, y0), (x1, y1) in itertools.pairwise(FINGERS):
            rim.append(pt(x0, y0))
            for t in (0.3, 0.7):
                mx, my = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                depth = 0.16 if t == 0.3 else 0.13
                rim.append(pt(mx + (ROOT[0] - mx) * depth, my + (ROOT[1] - my) * depth, 0.04))
        rim.append(pt(*FINGERS[-1]))
        S.membrane("spine", "wing_dk", root, rim, 0.05)
        S.joint("spine", "wing", root, 0.08, 0.08, grow=1.25, n=10)
        for x, y in FINGERS:
            mid = pt(ROOT[0] + (x - ROOT[0]) * 0.5, ROOT[1] + (y - ROOT[1]) * 0.5 + 0.04, -0.02)
            S.loft("spine", "wing", [(root, 0.08), (mid, 0.07), (pt(x, y), 0.03)], sides=4)


def make():
    head()
    collar()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
    arm_l()
    arm_r()
    knife()
    wings()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), tuple(mir(ELBOW, s)))
        out[f"forearm.{side}"] = (tuple(mir(ELBOW, s)), tuple(mir(WRIST, s)))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.45))
    return out


H.build("h01V", "biped", PALETTE, make, joints(), hand="R:-0.04,0.88,-0.04")     # a faca aponta à frente (a linha da tabela é da faca antiga, ponta para baixo)
