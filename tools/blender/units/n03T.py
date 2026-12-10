"""Sagepaw Soulkeeper (n03T), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n03T.py OUT_ID=n03T-v2 tools/blender/hand_review.sh n03T biped

The senior form of the panda sage (n03E -> n03T): the same skull, mantle, sleeve and trunk as the monk (copied from
tools/v2/units/n03E.py, positions and tones as arguments), heavier and with its own gear: the burnt-ochre hood, open
and set back so the white face and the dark eye patches show from the match camera, the wide ochre collar, the grey
coat down to a gold hem, the wine pot with its cream lid on the back, the iron brazier carried in front on its pole
and the thick ladle levelled ahead in the left hand. The ladle is designed between the original's butt ring and bowl
rim (the grip is measured there). Constants, joints and the build call are the original's
(tools/blender/units/n03T.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a light step of coat and wine and a shaded step of fur, lid and collar
    "coat": 0x6A6A72, "coat_dk": 0x55555C, "coat_lt": 0x7C7C85, "gold": 0xC89A3C,
    "red": 0x6A1C34, "red_dk": 0x4A1226, "red_lt": 0x7E2440, "lid": 0xECE2C6, "lid_dk": 0xCFC4A4,
    "black": 0x35323C, "white": 0xF0ECE6, "white_dk": 0xD6D0C6,
    "hood": 0xB46C18, "hood_lt": 0xCE8626, "hood_dk": 0x8A5212, "collar_dk": 0x6E400E,
    "iron": 0x7C7882, "iron_dk": 0x4E4A54, "glow": 0xFF6A2A, "ladle": 0x5A5660, "shaft": 0xB8B4BE, "soup": 0xF2E4B4,
    "iron_lt": 0x9A96A2, "glove": 0x77777F,
}

HIP, KNEE, ANKLE, LEG_X = 0.78, 0.42, 0.1, 0.28
WAIST, NECK, TOP = 1.25, 1.95, 2.75
SH_X, SH_Y = 0.72, 2.0
SKIRT_MID = 0.85
# papel fwd (idle_fwd / walk_fwd): a mão esquerda leva a concha grossa nivelada à frente (bojo com brasa passando do
# fogareiro), a direita segura o varal do fogareiro, que vai à frente e no centro
BUTT, BOWL = Vector((0.95, 1.2, -0.35)), Vector((0.62, 1.6, 1.22))
ELBOW = {"L": (0.98, 1.5, 0.05), "R": (-0.93, 1.45, 0.2)}
WRIST = {"L": tuple(BUTT.lerp(BOWL, 0.34) + Vector((0.05, 0.03, 0))), "R": (-0.76, 1.06, 0.7)}

# the coat's trunk: (height, half width, half depth front, back). Broad and deep: the senior, heavier panda
BODY = S.body([(0.86, 0.66, 0.6, 0.58), (1.04, 0.675, 0.63, 0.6), (1.3, 0.68, 0.64, 0.6), (1.6, 0.68, 0.6, 0.56),
               (1.9, 0.66, 0.52, 0.52), (2.1, 0.36, 0.3, 0.3)])
ROWS = (0.86, 0.95, 1.13, 1.3, 1.6, 1.9, 2.1)
# the ochre collar over the shoulders
CAPE = S.body([(1.8, 0.8, 0.64, 0.62), (2.02, 0.56, 0.46, 0.46), (2.16, 0.37, 0.33, 0.31)])
SKULL = Vector((0, 2.24, 0.1))
POT_Z, STOVE_Z = -0.74, 0.78


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def skull(c, fur="cream", shade="cream_dk", dark="patch", nose="nose"):
    """A panda's head round c (the skull's middle): one broad hull with cheeks and a neck, a muzzle, the two eye
    patches wrapping to the temples. No ears and no headgear: those are the unit's."""
    c = Vector(c)
    pts = S.ball(c, (0.43, 0.29, 0.37), n=20)
    pts += [c + Vector((s * 0.42, -0.12, 0.08)) for s in (-1, 1)]
    pts += [c + Vector((s * 0.2, -0.24, z)) for s in (-1, 1) for z in (-0.2, 0.1)]
    S.hull("head", fur, pts)
    S.loft("head", shade, [(c + Vector((0, -0.08, 0.28)), 0.22, 0.14), (c + Vector((0, -0.1, 0.5)), 0.17, 0.11),
                           (c + Vector((0, -0.11, 0.57)), 0.1, 0.07)], sides=6, side=S.X, front=S.Y)
    S.box("head", nose, c + Vector((0, -0.06, 0.57)), (0.15, 0.1, 0.07), bevel=0.02)
    for s in (-1, 1):
        patch = S.ball(c + Vector((s * 0.2, 0.06, 0.3)), (0.155, 0.13, 0.09), n=12)
        S.hull("head", dark, [*patch, c + Vector((s * 0.42, -0.06, 0.1)), c + Vector((s * 0.41, 0.06, 0.12))])


def head():
    skull(SKULL, "white", "white_dk", "black", "black")
    # the hood: one shell over the back of the skull, its opening a tilted plane behind the eye patches (the face
    # stands out of it), the ears as two bumps under the cloth, the point standing to the back
    back = [p for p in S.ball(SKULL + Vector((0, 0.05, -0.14)), (0.54, 0.44, 0.47), n=26) if p.z < SKULL.z - 0.12]
    rim = [(0.5, 1.98, 0.03), (0.56, 2.28, 0.0), (0.48, 2.56, 0.06), (0.26, 2.72, 0.16)]
    pts = back + [Vector((s * x, y, z)) for x, y, z in rim for s in (-1, 1)] + [Vector((0, 2.77, 0.2))]
    S.mass("head", ("hood_lt", "hood", "hood_dk"), pts)
    for s in (-1, 1):
        S.hull("head", "hood_lt", S.ball((s * 0.33, 2.62, -0.18), (0.17, 0.15, 0.14), n=12))
    S.loft("head", "hood", [((0, 2.5, -0.28), 0.32, 0.24), ((0, 2.7, -0.4), 0.22, 0.18), ((0, 2.8, -0.5), 0.1, 0.09),
                            ((0, 2.79, -0.58), 0.0)], sides=6)


def trunk(body, rows, tones, sash, low, split=1.2):
    """The robe as one skin on the body's rows: `sash` = (band, tone) paints the facets of that band (the sash, right
    round), the lowest band takes the tone `low`."""
    rings = [[tuple(p) for p in S.ring_points([body(t)], sides=12, **body.frame)] for t in rows]
    weights = []
    for t in rows:
        k = min(max((t - split) / 0.35, 0.0), 1.0)
        weights.append({b: w for b, w in (("pelvis", 1 - k), ("spine", k)) if w > 0})
    S.skin("spine", tones, rings, paint=lambda k, i: sash[1] if k == sash[0] else low if k == 0 else None, weights=weights)


def mantle(cape, hem, shoulder, neck, width, tones, collar):
    """The cloth over the shoulders: one skin from a thick hem (at height `hem`, drooping over the arms: `width` is
    the cape's half width there) up over the `shoulder` row to a standing collar that ends at `neck`."""
    def ring(t, grow=0.0, droop=0.0):
        pts = S.ring_points([cape(t, grow)], sides=12, **cape.frame)
        return [(p.x, p.y - droop * (p.x / width) ** 2, p.z) for p in pts]
    rings = [ring(hem + 0.08, -0.14, 0.16), ring(hem, 0.0, 0.2), ring(hem + 0.06, 0.015, 0.18), ring(shoulder), ring(neck)]
    S.skin("spine", tones, rings, paint=lambda k, i: collar if k == 3 else None)


def torso():
    trunk(BODY, ROWS, ("coat_lt", "coat", "coat_dk"), (1, "red"), "coat", split=1.1)
    # the coat's skirt over the thighs (it follows them) and its gold hem
    skirt = S.loft("pelvis", ("coat_lt", "coat", "coat_dk"), [((0, 0.47, 0), 0.72, 0.66, 0.64), ((0, 0.7, 0), 0.7, 0.64, 0.62),
                                                              ((0, 0.9, 0), 0.665, 0.605, 0.585)], sides=12, axis=S.Y)
    gold = S.loft("pelvis", "gold", [((0, 0.41, 0), 0.69, 0.63, 0.61), ((0, 0.44, 0), 0.755, 0.695, 0.675),
                                     ((0, 0.53, 0), 0.75, 0.69, 0.67), ((0, 0.56, 0), 0.7, 0.64, 0.62)], sides=12, axis=S.Y)
    for part in [*skirt, gold]:
        H.soft(part, hem)
    for s in (-1, 1):       # the crossed wine straps of the pot, flat on the chest
        S.plate("spine", "red", BODY, [(s * 0.4, 1.88), (s * 0.22, 1.88), (-s * 0.38, 1.2), (-s * 0.2, 1.2)], lift=0.04)
    mantle(CAPE, 1.8, 2.02, 2.16, 0.8, ("hood_dk", "hood_dk", "collar_dk"), "collar_dk")


def pot():
    """The wine pot on the back: one turned belly with a foot and a shoulder, a dark neck ring, the pale lid with its
    knob, two flared spouts."""
    a, b = Vector((0, 1.0, POT_Z)), Vector((0, 2.0, POT_Z))      # 1 m: a profile position is a height above 1.0
    S.lathe("spine", ("red_lt", "red", "red_dk"), a, b, [(0.26, 0.0), (0.34, 0.02), (0.52, 0.26), (0.64, 0.58), (0.64, 0.84),
                                                        (0.61, 1.1), (0.48, 1.26), (0.36, 1.3)], sides=10)
    S.lathe("spine", "red_dk", a, b, [(0.44, 1.22), (0.5, 1.25), (0.5, 1.3), (0.38, 1.32)], sides=10)
    S.lathe("spine", "lid", a, b, [(0.36, 1.28), (0.475, 1.31), (0.465, 1.37), (0.32, 1.45), (0.1, 1.47)], sides=10)
    S.lathe("spine", "lid_dk", a, b, [(0.12, 1.43), (0.15, 1.5), (0.1, 1.55), (0.0, 1.56)], sides=6)
    for s in (-1, 1):
        low, top = Vector((s * 0.3, 2.05, POT_Z + 0.1)), Vector((s * 0.58, 2.42, POT_Z + 0.2))
        S.lathe("spine", "red", low, top, [(0.21, 0.0), (0.16, 0.45), (0.19, 0.8), (0.23, 1.0)], sides=6)
        S.lathe("spine", "red_dk", low, top, [(0.15, 0.96), (0.15, 1.03)], sides=6)


def stove():
    """The round iron brazier carried in front: a turned bowl on a foot ring, a thick dark rim, the heap of embers
    filling its top (what the match camera sees), the furnace mouth in its frame, three legs, the pole through it."""
    c = STOVE_Z
    a, b = Vector((0, 0.6, c)), Vector((0, 1.6, c))
    S.lathe("pelvis", ("iron_lt", "iron_lt", "iron"), a, b, [(0.3, 0.0), (0.37, 0.03), (0.36, 0.1), (0.44, 0.3), (0.5, 0.52),
                                                            (0.5, 0.6)], sides=10)
    S.lathe("pelvis", "iron", a, b, [(0.49, 0.52), (0.56, 0.55), (0.56, 0.65), (0.47, 0.68)], sides=10)
    heap = S.ring_points([((0, 1.27, c), 0.5, 0.48)], sides=8, axis=S.Y) + S.ring_points([((0, 1.39, c), 0.36, 0.33)], sides=6, axis=S.Y)
    S.hull("pelvis", "glow", [*heap, (0.04, 1.45, c - 0.03)], jitter=0.04, seed=3)
    S.box("pelvis", "iron_dk", (0, 0.86, c + 0.4), (0.58, 0.42, 0.1), bevel=0.04)                         # mouth frame
    S.box("pelvis", "glow", (0, 0.85, c + 0.42), (0.44, 0.29, 0.1), bevel=0.03, taper=0.85)
    for x, z in ((0.3, 0.14), (-0.3, 0.14), (0.0, -0.32)):
        S.loft("pelvis", "iron_dk", [((x, 0.68, c + z), 0.1, 0.08), ((x * 1.2, 0.5, c + z * 1.2), 0.07, 0.06),
                                     ((x * 1.3, 0.44, c + z * 1.3), 0.09, 0.07)], sides=4, shape="rect")
    S.lathe("pelvis", "iron_dk", (-0.92, 1.0, c), (0.8, 1.0, c), [(0.05, 0.0), (0.075, 0.02), (0.07, 0.5), (0.075, 0.97),
                                                                 (0.1, 0.98), (0.1, 1.0)], sides=6)       # the pole
    for s in (-1, 1):       # the lugs the pole runs through
        S.box("pelvis", "iron", (s * 0.5, 1.0, c), (0.12, 0.26, 0.3), bevel=0.04)


def leg(s, side):
    x = s * LEG_X
    hip, knee = (x, HIP + 0.05, 0.0), (x, KNEE, 0.0)
    S.limb(f"thigh.{side}", "black", hip, knee, (0.3, 0.3), (0.25, 0.27), swell=1.05, sides=8)
    S.joint(f"shin.{side}", "black", knee, 0.25, 0.27, grow=1.0, n=14)
    S.lathe(f"shin.{side}", "black", knee, (x, ANKLE, 0), [(0.25, 0.0), (0.27, 0.3), (0.24, 0.62)], sides=8)
    S.lathe(f"shin.{side}", "white", (x, ANKLE + 0.2, 0), (x, ANKLE - 0.02, 0), [(0.2, 0.0), (0.27, 0.2), (0.28, 0.8), (0.24, 1.0)], sides=8)
    foot = S.loft(f"foot.{side}", "white",
                  [((x, 0.12, zz), w, up, 0.12) for zz, w, up in
                   ((-0.24, 0.16, 0.07), (-0.12, 0.25, 0.14), (0.18, 0.26, 0.12), (0.36, 0.21, 0.06), (0.44, 0.12, 0.01))],
                  sides=8, side=S.X, front=S.Y, axis=S.Z)
    S.cut(foot, (0, 0.015, 0), (0, -1, 0))


def sleeve(side, sh, el, wr, cuff, tones=("robe_lt", "robe", "robe_dk"), trim="gold"):
    """Shoulder cap on the pivot, upper sleeve, elbow ball, a sleeve flaring into a turned cuff between the shares
    `cuff` of elbow -> wrist. The paw is the caller's (it closes on what the unit holds)."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(sh), Vector(el), Vector(wr)
    S.joint(up, tones[1], sh + Vector((0, -0.03, 0)), 0.22, 0.22, grow=1.0)
    S.limb(up, tones, sh, el, (0.2, 0.215), (0.185, 0.2), swell=1.16, sides=10)
    S.joint(fore, tones[1], el, 0.21, 0.22, grow=1.08)
    k0, k1 = cuff
    S.loft(fore, tones[1], [(el, 0.2), (el.lerp(wr, k0), 0.225), (el.lerp(wr, (k0 + k1) / 2), 0.2)], sides=8)
    S.lathe(fore, trim, el.lerp(wr, k0 - 0.04), el.lerp(wr, k1), [(0.2, 0.0), (0.25, 0.15), (0.255, 0.8), (0.17, 1.0)], sides=8)


COAT = ("coat_lt", "coat", "coat_dk")


def arm_left():
    """The short forearm ends in the fist closed round the ladle's haft."""
    el, wr = Vector(ELBOW["L"]), Vector(WRIST["L"])
    sleeve("L", (SH_X, SH_Y, 0), el, wr, (0.3, 1.0), COAT)
    d, out = (BOWL - BUTT).normalized(), (wr - el).normalized()
    on_haft = BUTT.lerp(BOWL, 0.34)
    fist = S.ball(on_haft + out * 0.03, (0.22, 0.2, 0.22), n=14, axis=d) + [wr - out * 0.08]
    S.hull("forearm.L", "glove", fist)


def arm_right():
    """The right paw closed on the brazier's pole."""
    el, wr = Vector(ELBOW["R"]), Vector(WRIST["R"])
    sleeve("R", (-SH_X, SH_Y, 0), el, wr, (0.34, 0.68), COAT)
    out = (wr - el).normalized()
    grip = Vector((-0.78, 1.0, STOVE_Z))
    fist = S.ball(grip, (0.2, 0.2, 0.2), n=14, axis=S.X) + S.ring_points([(el.lerp(wr, 0.66), 0.15)], sides=6, axis=out)
    S.hull("forearm.R", "glove", fist)


def ladle():
    """The thick ladle levelled ahead. The butt ring, the bowl's rim and the broth are the original's pieces (the grip
    is measured on them); the swelling haft, the collar, the neck and the rounded bowl under the rim are new."""
    b = "forearm.L"
    d = (BOWL - BUTT).normalized()
    neck = BUTT.lerp(BOWL, 0.86)
    H.frustum(b, "ladle", BUTT, BUTT + d * 0.12, (0.15, 0.15), (0.15, 0.15), sides=6)                      # butt cap
    S.lathe(b, "shaft", BUTT, neck, [(0.13, 0.05), (0.145, 0.3), (0.15, 0.5), (0.135, 0.8), (0.14, 1.0)], sides=6)
    S.lathe(b, "ladle", BUTT, neck, [(0.14, 0.9), (0.18, 0.93), (0.18, 0.99), (0.14, 1.02)], sides=6)       # collar
    S.lathe(b, "ladle", neck, BOWL, [(0.14, 0.0), (0.13, 1.0)], sides=6)
    c = BOWL + Vector((0, 0, 0.05))
    S.lathe(b, "ladle", c + Vector((0, -0.24, 0)), c + Vector((0, 0.06, 0)), [(0.1, 0.0), (0.24, 0.1), (0.35, 0.45), (0.4, 1.0)], sides=8)
    H.frustum(b, "ladle", c + Vector((0, 0.04, 0)), c + Vector((0, 0.12, 0)), (0.41, 0.41), (0.42, 0.42), sides=8)   # rim
    H.frustum(b, "soup", c + Vector((0, 0.12, 0)), c + Vector((0, 0.17, 0)), (0.36, 0.36), (0.28, 0.28), sides=8)    # broth


def make():
    head()
    torso()
    pot()
    stove()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    ladle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("n03T", "biped", PALETTE, make, joints())
