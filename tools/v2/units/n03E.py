"""Sagepaw Monk (n03E), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n03E.py OUT_ID=n03E-v2 tools/blender/hand_review.sh n03E biped

The junior form of the panda sage (n03E -> n03T), in the construction of the approved pandas (n03G/J/O/I): one
skinned trunk whose dark sash is a flat band of the same skin, a hull skull with muzzle and dark eye patches wrapping
to the temples, a joint on every pivot, shaped paws. Its own gear and palette stay: the straw cone hat (turned, pushed
back and tipped so the white face shows from the match camera, the dark ears through it, the wine button on top), the
wide wine mantle that rings the hat from above, grey robe, dark trouser legs with a gold hem, gold cuffs, and the wine
staff with the gold spiral disc, designed between the original's butt ring and disc rim (the grip is measured there).

What n03T shares is written to be lifted as it is, positions and tones as arguments: `skull` (no headgear in it),
`mantle` (n03T's ochre collar has the same footprint), `sleeve` (gold cuff, grey paw) and `trunk`.
Constants, joints and the build call are the original's (tools/blender/units/n03E.py), unchanged.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a light step of robe and wine and a shaded step of the fur
    "cream": 0xEEE4CC, "cream_dk": 0xD6CAB0, "patch": 0x33313A, "ear": 0x33313A, "nose": 0x33313A,
    "hat": 0xDDB960, "hat_dk": 0xA88238, "robe": 0x78747E, "robe_dk": 0x47434C, "robe_lt": 0x8A8690,
    "wine": 0x8A1F3A, "wine_dk": 0x6A1830, "wine_lt": 0xA02A48,
    "gold": 0xB98C34, "belt": 0x33313A, "glove": 0x8A8C96, "boot": 0x33313A, "sock": 0xF2F2F0,
    "staff": 0x7A2030, "disc": 0x3E1622, "spiral": 0xF2B824, "spiral_dk": 0xA86A14, "spiral_lt": 0xFFE27A,
}

HIP, KNEE, ANKLE, LEG_X = 1.05, 0.55, 0.17, 0.29
WAIST, NECK, TOP = 1.36, 2.0, 2.72
# pose do papel caster: cajado inclinado à frente na mão esquerda, a cabeça dele (espiral dourada) à frente do chapéu e
# para fora da aba (perto do eixo do corpo, de cima a haste só aparecia sob o chapéu e o disco); o cabo passa para trás
# do corpo e equilibra a caixa
BOT, TIP = Vector((0.85, 0.35, -0.7)), Vector((0.6, 2.6, 1.1))
SH_L, ELBOW_L = (0.6, 1.95, 0.0), (0.82, 1.6, -0.15)
WRIST_L = tuple(BOT.lerp(TIP, 0.5))
SH_R, ELBOW_R, WRIST_R = (-0.6, 1.95, 0), (-0.74, 1.3, 0), (-0.82, 0.74, 0.07)

# the hat sits on the crown: its axis passes through the skull (0, 2.2, 0.14) a little behind the middle, the brim
# under the top of the skull, tipped back so the face and the eye patches stay clear of the brim
SKULL = Vector((0, 2.2, 0.14))
HAT_TILT = math.radians(28)
HAT_A = SKULL + Vector((0, 0.16, -0.2))
HAT_D = Vector((0, math.cos(HAT_TILT), -math.sin(HAT_TILT)))

# the robe's trunk: (height, half width, half depth front, back). Slim: the staff passes the left flank
BODY = S.body([(0.92, 0.38, 0.34, 0.34), (1.02, 0.48, 0.45, 0.42), (1.22, 0.5, 0.47, 0.42), (1.4, 0.45, 0.42, 0.38),
               (1.62, 0.46, 0.42, 0.37), (1.86, 0.48, 0.4, 0.38), (2.02, 0.38, 0.32, 0.32)])
ROWS = (0.92, 1.02, 1.22, 1.4, 1.62, 1.86, 2.02)
# the mantle over the shoulders, wider than the hat
CAPE = S.body([(1.64, 0.85, 0.67, 0.63), (1.98, 0.57, 0.46, 0.45), (2.14, 0.33, 0.31, 0.29)])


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
    skull(SKULL)
    for s in (-1, 1):       # the ears stand through the hat, as the sheet draws them
        S.hull("head", "ear", S.ball(HAT_A + HAT_D * 0.25 + Vector((s * 0.37, 0, 0)), (0.15, 0.17, 0.1), n=12, axis=HAT_D))
    a, b = HAT_A, HAT_A + HAT_D * 0.5
    S.lathe("head", "hat_dk", a, b, [(0.2, -0.1), (0.66, -0.03), (0.72, 0.03), (0.4, 0.1)], sides=10)       # underside and edge
    S.lathe("head", "hat", a, b, [(0.3, 0.02), (0.725, 0.045), (0.68, 0.13), (0.32, 0.5), (0.2, 0.5)], sides=10)
    S.lathe("head", "hat", a, b, [(0.2, 0.4), (0.33, 0.47), (0.17, 0.78), (0.1, 0.8)], sides=10)          # the high point
    S.lathe("head", "wine", a, b, [(0.13, 0.72), (0.15, 0.82), (0.11, 0.98), (0.0, 1.02)], sides=6)       # the wine button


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
    trunk(BODY, ROWS, ("robe_lt", "robe", "robe_dk"), (2, "belt"), "robe_dk")
    p, n = S.on(BODY, 0, 1.31)
    S.box("pelvis", "gold", p + n * 0.02, (0.24, 0.2, 0.08), bevel=0.03, axes=(S.X, S.Y, n))               # the sash buckle
    mantle(CAPE, 1.64, 1.98, 2.14, 0.85, ("wine_lt", "wine", "wine_dk"), "wine_dk")
    S.plate("spine", "belt", CAPE, [(-0.17, 2.1), (0.17, 2.1), (0.0, 1.74)], lift=0.03)                    # the dark throat


def leg(s, side):
    x = s * LEG_X
    knee, low = (x, KNEE, 0.0), (x, 0.2, 0.0)
    S.loft(f"thigh.{side}", "robe_dk", [((x, HIP + 0.08, 0), 0.27, 0.31), ((x, 0.98, 0), 0.33, 0.37), ((x, 0.76, 0), 0.35, 0.39), (knee, 0.27, 0.3)],
           sides=10, axis=S.Y)                                              # bloused: full over the knee, drawn in at it
    S.joint(f"shin.{side}", "robe_dk", knee, 0.28, 0.3, grow=1.05, n=18)
    # the trouser leg flares to a gold hem, the white sock and the dark slipper under it
    S.lathe(f"shin.{side}", "robe_dk", knee, low, [(0.27, 0.0), (0.3, 0.25), (0.355, 0.5)], sides=10)
    S.lathe(f"shin.{side}", "gold", knee, low, [(0.33, 0.44), (0.385, 0.5), (0.39, 0.93), (0.3, 1.0)], sides=10)
    S.lathe(f"shin.{side}", "sock", (x, 0.26, 0), (x, 0.12, 0), [(0.15, 0.0), (0.14, 1.0)], sides=6)
    foot = S.loft(f"foot.{side}", "boot", [((x, 0.12, zz), w, up, 0.12) for zz, w, up in
                                          ((-0.22, 0.14, 0.08), (-0.1, 0.21, 0.15), (0.2, 0.22, 0.13), (0.38, 0.18, 0.07), (0.46, 0.11, 0.02))],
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


def arm_left():
    sleeve("L", SH_L, ELBOW_L, WRIST_L, (0.42, 0.74))
    el, wr = Vector(ELBOW_L), Vector(WRIST_L)
    d, out = (TIP - BOT).normalized(), (wr - el).normalized()
    fist = S.ball(wr - out * 0.02, (0.215, 0.19, 0.215), n=14, axis=d)                 # closed round the haft
    fist += S.ring_points([(wr + out * 0.17, 0.14)], sides=6, axis=out) + [el.lerp(wr, 0.6)]
    S.hull("forearm.L", "glove", fist)


def arm_right():
    sleeve("R", SH_R, ELBOW_R, WRIST_R, (0.3, 0.52))
    # the big open paw hanging at the thigh: palm, fingers turned down, a thumb forward
    paw = S.ball((-0.81, 0.86, 0.05), (0.19, 0.17, 0.2), n=14)
    paw += S.ring_points([((-0.82, 0.67, 0.09), 0.13, 0.12)], sides=6, axis=S.Y)
    paw += [Vector((-0.79, 1.0, 0.03)), Vector((-0.72, 0.8, 0.26))]
    S.hull("forearm.R", "glove", paw)


def staff():
    """The wine staff and its gold spiral disc. The butt ring and the disc's rim and chamfer are the original's pieces
    (the grip is measured on them); the ferrule, the swelling haft, the socket, the dished back and the coil are new."""
    b = "forearm.L"
    d = (TIP - BOT).normalized()
    H.frustum(b, "spiral_dk", BOT, BOT + d * 0.1, (0.13, 0.13), (0.13, 0.13), sides=6)                  # ferrule
    S.lathe(b, "staff", BOT, TIP, [(0.13, 0.03), (0.135, 0.3), (0.155, 0.46), (0.155, 0.54), (0.135, 0.7), (0.14, 0.87)], sides=6)
    S.lathe(b, "spiral_dk", TIP - d * 0.46, TIP - d * 0.1, [(0.13, 0.0), (0.19, 0.12), (0.19, 0.3), (0.15, 0.42)], sides=10)   # socket
    # the disc is dark from every side (back, rim, face): only the coil on its face is gold, apart from the hat
    S.lathe(b, "disc", TIP - d * 0.46, TIP - d * 0.1, [(0.15, 0.4), (0.2, 0.62), (0.46, 1.0)], sides=10)   # dished back
    H.frustum(b, "disc", TIP - d * 0.1, TIP + d * 0.06, (0.46, 0.46), (0.46, 0.46), sides=10)            # rim
    H.frustum(b, "disc", TIP + d * 0.06, TIP + d * 0.16, (0.46, 0.46), (0.38, 0.38), sides=10)
    # the spiral: one coil lying on the face, a turn and a half in to the boss
    u = (S.Y - d * d.dot(S.Y)).normalized()
    v = d.cross(u)
    c = TIP + d * 0.2
    path = []
    for i in range(13):
        a = math.radians(180 + 45 * i)       # widest at the bottom: nothing of it stands above the rim's top vertex
        r = 0.27 * (1 - i / 14)
        path.append((c + (u * math.cos(a) + v * math.sin(a)) * r, 0.085 if i else 0.03))
    S.sweep(b, "spiral", path, fronts=[d] * len(path), sides=5)
    S.lathe(b, "spiral_lt", c, c + d * 0.14, [(0.1, 0.0), (0.11, 0.5), (0.05, 1.0)], sides=6)


def make():
    head()
    torso()
    arm_left()
    arm_right()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": (SH_L, ELBOW_L), "forearm.L": (ELBOW_L, WRIST_L),
           "arm.R": ((-0.6, 1.95, 0), (-0.74, 1.3, 0)), "forearm.R": ((-0.74, 1.3, 0), (-0.82, 0.74, 0.07))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.02), (s * LEG_X, 0.06, 0.45))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("n03E", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
