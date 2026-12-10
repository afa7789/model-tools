"""Ghost of Sorrow (n03C, family wraith), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/n03C.py: its own wraith, no longer the Banshee u001 with a tint).

    SHEET_ID=u001 UNIT_SCRIPT=tools/v2/units/n03C.py OUT_ID=n03C-v2 tools/blender/hand_review.sh n03C wraith

A pale bone-cream shroud with a peaked hood (no hat): the shroud is ONE skin from the throat to a dark tail that hangs
straight down to a point over the hover gap, light on the shoulders, greige on the skirt, its hem torn; six broad
tongues splay out from the hem round the tail, grey and charcoal in turn. The hood is one skin, its rim leaning back
so the match camera looks into the dark hollow: a pale grey mask tilted up to that camera, a long dark wailing
mouth open down its middle, and two amber teardrop eyes apart over the nose, their tails drooping round the cheeks
past the hood's rim (the one accent). Both arms hang forward: a capped shoulder, a sleeve with a built elbow that opens into a bell with a torn
cuff and one broad tatter trailing back, a bony charcoal hand with three long fingers drooping to the original's tip.
Joints, pose constants, the walk overlay and the build call are the original's, unchanged (bare hands: hand="L:-").
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's tones, plus a cool pale grey mask and its dark open mouth
    "shroud": 0xD6CCB0, "shroud_lt": 0xE6DEC6, "fold": 0xA69C86, "rag": 0x7C766C, "tail": 0x5E5C62, "void": 0x3A3440,
    "eye": 0xFFB21E, "mask": 0xC4C2C2, "maw": 0x2A2230,
}
SHROUD = ("shroud_lt", "shroud", "fold")
HOOD = ("shroud_lt", "shroud", "fold")

# braços caídos à frente (o idle e o walk da família os erguem a partir daqui): ombro, cotovelo, pulso e ponta dos dedos do lado esquerdo (+x)
SHOULDER, ELBOW, WRIST, TIP = (0.36, 1.96, 0.0), (0.48, 1.6, 0.24), (0.44, 1.22, 0.52), (0.42, 0.98, 0.66)

RIDGES = (1.0, 0.92, 1.04, 0.9, 1.02, 0.93, 1.0, 0.93, 1.02, 0.9, 1.04, 0.92)     # cloth folds round the shroud


def mir(p, s):
    return (s * p[0], p[1], p[2])


def fold_ring(y, z, w, front, back, turn=0.0, zig=0.0):
    """One ring of the shroud at height y, centred at depth z: an oval with soft folds turned by `turn` degrees;
    `zig` drops every second point and lifts the others (a torn hem)."""
    out = []
    for i, r in enumerate(RIDGES):
        a = 2 * math.pi * i / len(RIDGES) + math.radians(turn)
        reach = front if math.cos(a) > 0 else back
        out.append((w * r * math.sin(a), y + zig * (-1 if i % 2 else 1), z + reach * r * math.cos(a)))
    return out


# the shroud, throat to tail tip: (height, centre z, half width, front, back, fold turn, hem zigzag)
BODY = [(2.0, -0.04, 0.19, 0.12, 0.16, 0, 0.0),             # throat: behind the hollow's lining
        (1.9, 0.0, 0.37, 0.27, 0.27, 4, 0.0),                  # shoulders: the top tone the camera sees
        (1.66, 0.02, 0.39, 0.3, 0.28, 8, 0.0),
        (1.42, 0.0, 0.34, 0.27, 0.27, 2, 0.0),
        (1.18, -0.01, 0.42, 0.31, 0.33, -6, 0.0),
        (0.96, -0.03, 0.52, 0.38, 0.42, -12, 0.0),
        (0.78, -0.04, 0.58, 0.42, 0.48, -18, 0.1),             # the hem, torn
        (0.82, -0.05, 0.4, 0.3, 0.33, -18, 0.0),               # stepped in under it
        (0.52, -0.05, 0.34, 0.27, 0.29, -10, 0.0),
        (0.24, -0.08, 0.17, 0.15, 0.16, 0, 0.0),
        (0.0, -0.13, 0.0, 0.0, 0.0, 0, 0.0)]
# the tone of each band (None: the shroud's three tones by facet); a pair is (on the ridges, in the folds): the cream
# runs down the ridges into the greige skirt, the greige down the ridges into the grey hem, no straight stripe
BANDS = [None, None, None, (None, "fold"), "fold", "rag", "tail", "tail", "tail", "tail"]


def band_tone(k, i):
    tone = BANDS[k]
    return tone[i % 2] if isinstance(tone, tuple) else tone


def body_weight(y):
    if y >= 1.4:
        return {"spine": 1.0}
    if y >= 1.1:
        return {"spine": 0.5, "base": 0.5}
    return {"base": 1.0}


def shroud():
    """One skin from the throat to the tail tip, cream above, greige skirt, a grey torn hem, the dark tail; six broad
    tongues splay out from the hem (the original's six strips, in its two tones)."""
    S.skin("spine", SHROUD, [fold_ring(*r) for r in BODY], paint=band_tone, weights=[body_weight(r[0]) for r in BODY])
    for k, (length, tone) in enumerate(((0.74, "rag"), (0.56, "tail"), (0.8, "rag"), (0.56, "tail"), (0.74, "rag"), (0.6, "tail"))):
        a = math.tau * (k + 0.5) / 6
        out = Vector((math.sin(a), 0, math.cos(a)))
        root = Vector((out.x * 0.44, 0.9, out.z * 0.38 - 0.04))
        tip = Vector((out.x * 0.66, 0.9 - length, out.z * 0.56 - 0.04))
        S.loft("base", tone, [(root, 0.26, 0.08), (root.lerp(tip, 0.45) + out * 0.04, 0.22, 0.07), (tip, 0.0, 0.0)],
               sides=4, shape="point", side=Y.cross(out), front=out)


def hood_loop(c, hw, hh, peak=0.0, lean=0.0, chin=1.0):
    """A pointed arch round the face, wide at its foot; `lean` moves its top back, `chin` stretches its foot down."""
    arch = ((0.0, 1.0), (0.64, 0.6), (1.0, -0.1), (0.8, -0.78), (0.0, -chin), (-0.8, -0.78), (-1.0, -0.1), (-0.64, 0.6))
    return [Vector((c[0] + hw * u, c[1] + hh * v + (peak if i == 0 else 0.0), c[2] + lean * v)) for i, (u, v) in enumerate(arch)]


def hood():
    """The hood: one skin from the hollow's floor out over its rim and back to the peak. The first band is the
    hollow's lining (void), the second the rim (fold), then the hood in three tones by facet."""
    peak = Vector((0, 2.54, -0.26))
    lining = ("void", "void", "fold") + (None,) * 5
    S.skin("head", HOOD, [[Vector((0, 2.18, 0.04))] * 8, hood_loop((0, 2.18, 0.1), 0.22, 0.24, chin=1.1), hood_loop((0, 2.2, 0.31), 0.31, 0.31, peak=0.05, lean=-0.12),
                          hood_loop((0, 2.22, 0.18), 0.35, 0.35, peak=0.05, lean=-0.08), hood_loop((0, 2.24, -0.02), 0.36, 0.36, peak=0.04),
                          hood_loop((0, 2.28, -0.2), 0.27, 0.27, peak=0.02), [peak] * 8],
           paint=lambda k, i: lining[k])
    # the torn back fall of the hood, down between the shoulder blades (the original's back veil)
    S.loft("head", ("fold", "fold", "rag"), [((0, 2.3, -0.22), 0.24, 0.07), ((0, 1.94, -0.29), 0.23, 0.07), ((0, 1.64, -0.32), 0.17, 0.06),
                                            ((0, 1.44, -0.35), 0.0, 0.0)], sides=4, shape="point", side=X, front=-Z)


# the face's frame: centre of the mask, tilted back so it looks up the match camera's 52-degree line
FACE_C, FACE_TILT = Vector((0, 2.15, 0.3)), math.radians(26)
FACE_U = Vector((0, math.cos(FACE_TILT), -math.sin(FACE_TILT)))
FACE_N = X.cross(FACE_U)


def wrap(u):
    """Depth of the mask's front at `u` across: it rounds back towards the temples."""
    return 0.07 - 1.4 * u * u


def fp(u, v, d):
    """A point on the face frame: u across, v up the mask, d out of its surface (0 = on the curved front)."""
    return FACE_C + X * u + FACE_U * v + FACE_N * (wrap(u) + d)


def face():
    """A pale grey mask set in the hood's dark hollow (brow, cheekbones, sunken jaw, a chin), a long dark wailing
    mouth open down its middle, and two amber teardrop eyes slanted down at their outer corners, apart over the
    bridge of the nose."""
    front = [(0, 0.28, 0.0), (0.13, 0.24, 0.0), (0.2, 0.13, -0.01), (0.22, 0.0, 0.0), (0.2, -0.2, -0.01),
             (0.15, -0.36, 0.0), (0, -0.43, 0.0), (0, 0.12, 0.02), (0.12, 0.04, 0.02)]
    pts = [fp(s * u, v, d) for u, v, d in front for s in (-1, 1)]
    pts += [fp(s * u * 0.8, v * 0.85, -0.14) for u, v, d in front[:7] for s in (-1, 1)]
    S.hull("head", "mask", pts)
    mouth = [(0.0, 0.02), (0.075, -0.02), (0.12, -0.1), (0.125, -0.22), (0.09, -0.33), (0.0, -0.37)]
    ring = [(s * u, v) for u, v in mouth for s in (-1, 1)]
    S.hull("head", "maw", [fp(u, v, 0.03) for u, v in ring] + [fp(u * 0.8, v, -0.04) for u, v in ring])
    tear = [(0.07, 0.17), (0.09, 0.23), (0.15, 0.235), (0.21, 0.17), (0.21, 0.07), (0.13, 0.05), (0.08, 0.1)]   # the full inner end
    tail = [(0.17, 0.2), (0.23, 0.15), (0.3, 0.03), (0.34, -0.07), (0.25, -0.02), (0.17, 0.06)]      # drooping round the cheek
    for s in (-1, 1):
        for outline in (tear, tail):     # proud of the mask, more so towards the outer tip: it shows past the hood's rim
            S.hull("head", "eye", [fp(s * u, v, 0.09 + 0.4 * max(0.0, u - 0.15)) for u, v in outline]
                   + [fp(s * u * 0.95, v, -0.03) for u, v in outline])


def sleeve_rings(el, wr):
    """The bell sleeve, elbow to mouth: it widens, its mouth hangs in a torn point on the underside, and the last ring
    steps back inside it (the dark opening the hand comes out of)."""
    d = (wr - el).normalized()
    down = (-Y - d * d.dot(-Y)).normalized()
    side = d.cross(down).normalized()
    rings = []
    for t, r, hang, zig in ((0.0, 0.16, 0.0, 0.0), (0.45, 0.19, 0.0, 0.0), (0.78, 0.245, 0.0, 0.0), (0.96, 0.28, 0.2, 0.05), (0.84, 0.19, 0.0, 0.0)):
        c = el.lerp(wr, t)
        ring = []
        for i in range(8):
            a = 2 * math.pi * (i + 0.5) / 8
            lip = max(0.0, math.sin(a)) * hang + zig * (1 if i % 2 else -1)
            ring.append(c + (side * math.cos(a) + down * math.sin(a)) * r + d * lip + down * lip * 0.5)
        rings.append(ring)
    return rings


def arm(s, side):
    """Capped shoulder, sleeve, built elbow, a bell sleeve with a torn grey cuff and one broad tatter trailing back, a
    bony charcoal hand with three long fingers to the original's tip."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, tp = (Vector(mir(p, s)) for p in (SHOULDER, ELBOW, WRIST, TIP))
    S.joint(up, "shroud", sh, 0.19, 0.19, grow=1.12, n=12)
    S.limb(up, SHROUD, sh, el, (0.17, 0.18), (0.16, 0.17), swell=1.06)
    S.joint(fore, "shroud", el, 0.16, 0.17, grow=1.08, n=12)
    d = (wr - el).normalized()
    S.skin(fore, SHROUD, sleeve_rings(el, wr), paint=lambda k, i: "rag" if k == 3 or (k == 2 and i in (2, 3, 4, 5)) else None)
    a = el.lerp(wr, 0.5) - Y * 0.12
    S.loft(fore, "rag", [(a, 0.2, 0.06), (a + Vector((0, -0.12, -0.24)), 0.17, 0.05), (a + Vector((0, -0.14, -0.5)), 0.0, 0.0)],
           sides=4, shape="point", side=X, front=Y)
    S.hull(fore, "tail", S.ball(wr + d * 0.04, (0.1, 0.11, 0.1), n=12, axis=d))                        # palm
    out = Vector((s, 0, 0))
    for off in (out * 0.06, Vector(), out * -0.06):
        base = wr + d * 0.08 + off
        S.loft(fore, "tail", [(base, 0.045), (base.lerp(tp + off * 0.8, 0.55) + Y * 0.02, 0.04), (tp + off * 0.8, 0.0)], sides=4)


def make():
    shroud()
    hood()
    face()
    for s, side in S.SIDES:
        arm(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mir(SHOULDER, s), mir(ELBOW, s))
        out[f"forearm.{side}"] = (mir(ELBOW, s), mir(WRIST, s))
    return out


def hover_walk(f, first, last, hit):
    """Voo espectral legivel na camera de partida: inclinacao a frente, flutuacao vertical, zig-zag lateral do corpo
    e mortalha, e mangas compridas balancando alternadas para tras."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, s2 = math.sin(a), math.sin(2 * a)
    bob = 0.22 * (1 - math.cos(2 * a)) / 2
    return {
        "base": (18 + 6 * s2, 14 * s, 12 * s, 0.16 * s, bob, 0.10 * s2),
        "spine": (6 * math.sin(2 * a - 0.5), -10 * math.sin(a - 0.5), -10 * math.sin(a - 0.6)),
        "head": (-14 - 4 * math.sin(2 * a - 0.5), -4 * s, -4 * s),
        "arm.L": (14 + 22 * s, 10 * s, 14 + 10 * s),
        "arm.R": (14 - 22 * s, 10 * s, -14 + 10 * s),
        "forearm.L": (12 + 16 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
        "forearm.R": (12 - 16 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
    }, {}


def animate(arm):
    K.overlay(arm, {"walk": (hover_walk, ("base", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


H.build("n03C", "wraith", PALETTE, make, joints(), hand="L:-", keyed=animate)      # mãos vazias: os farrapos da manga mediam como lâmina
