"""Bruxo / Warlock (n005), geometry standard v2: the gas-masked gunman in the charcoal greatcoat as shaped masses.

    UNIT_SCRIPT=tools/v2/units/n005.py OUT_ID=n005-v2 tools/blender/hand_review.sh n005 biped

The coat is one lofted trunk (light yoke by facet) over one pleated bell skirt open at the front in a real notch, the
wine lining behind it; lapels are plates lying on the chest's surface; the high wine collar is a notched ring open to
the face. The mask is a drawn skull with a light turned cap, a wedge snout and a turned filter; the revolver a wooden
grip and a frame drawn in profile, a turned cylinder and a heavy lofted barrel with an underlug; the flask a turned
bulb toned by facet. Skeleton, joints, pose constants and the grip word are the original's
(tools/blender/units/n005.py), unchanged.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "coat": 0x45454F, "coat_lt": 0x8C8C99, "lapel": 0x8A2740, "lining": 0x641E32, "under": 0x2F2F37, "boot": 0x2B2B32,
    "sole": 0x222228, "mask": 0x4A4A55, "mask_lt": 0xA8A8B6, "lens": 0xFF3344, "filter": 0xB4B4C0, "metal": 0xA4A4B0,
    "metal_dk": 0x5A5A64, "glass": 0xD8E0DC, "liquid": 0xFF7A10, "glove": 0x585862,
    "coat_dk": 0x30303A, "metal_lt": 0xCDD1DA, "liquid_lt": 0xFFAE2E, "brass": 0xB9954F, "grip": 0x5A3A2A,
    "liquid_dk": 0xD9600A, "lapel_lt": 0xA23350,
}
COAT = ("coat_lt", "coat", "coat_dk")
FLASK = ("liquid_lt", "liquid", "liquid_dk")

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.58, 0.17, 0.22
KNEE_Z = 0.05
WAIST, NECK, TOP = 1.42, 2.12, 2.72
SH_X, SH_Y = 0.5, 2.08
# pose do papel (idle_fwd / walk_fwd): braço direito estendido à frente e para fora com o revólver nivelado; esquerdo
# erguido com o frasco. A barra aberta do sobretudo equilibra o revólver atrás (o jogo centra a caixa no disco)
ELBOW = {"R": (-0.72, 1.66, 0.12), "L": (0.72, 1.62, 0.16)}
WRIST = {"R": (-0.7, 1.7, 0.6), "L": (0.6, 1.9, 0.56)}
GUN = 0.88                      # do pulso à boca do revólver
SKIRT_MID = 1.1

# trunk: (height, half width, half depth front, back): chest forward, waist pulled in, sloped yoke
CHEST = S.body([(1.34, 0.34, 0.28, 0.27), (1.44, 0.325, 0.265, 0.255), (1.7, 0.42, 0.33, 0.3), (1.94, 0.51, 0.37, 0.34),
                (2.04, 0.47, 0.33, 0.33), (2.13, 0.31, 0.25, 0.27), (2.2, 0.2, 0.18, 0.2)])
# the coat's bell: (height, centre z, half width, half depth, half gap of the front opening in degrees, the opening's
# depth as a share of the half depth, pleat depth)
BELL = [(0.42, -0.07, 0.66, 0.56, 25, 0.45, 0.13), (0.6, -0.06, 0.61, 0.51, 23, 0.5, 0.11), (0.95, -0.03, 0.47, 0.39, 18, 0.65, 0.07),
        (1.25, -0.01, 0.37, 0.31, 11, 0.85, 0.03), (1.4, 0.0, 0.335, 0.275, 5, 0.94, 0.0)]


def notched(w, d, gap, apex, pleat=0.0, n=14):
    """A section outline open at the front in a V (kit gap, from h00W): from one lip of the opening round the back to
    the other, every second point pulled in by `pleat`, then the bottom of the V."""
    pts = []
    for i in range(n + 1):
        a = math.radians(gap + (360 - 2 * gap) * i / n)
        r = 1 - (pleat if i % 2 else 0)
        pts.append((w * r * math.sin(a), d * r * math.cos(a)))
    return [*pts, (0.0, d * apex)]


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def plate(bone, tone, pts, lift=0.06, sink=0.05):
    """A plate lying on the chest: the hull of the outline's surface points (x, t) and of the midpoints between them
    (so it follows the chest's curve instead of cutting a chord through it), pushed `lift` out and `sink` in."""
    out = []
    pts = [*pts, *(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for i, a in enumerate(pts) for b in pts[i + 1:])]
    for x, t in pts:
        p, n = S.on(CHEST, x, t)
        out += [p + n * lift, p - n * sink]
    return S.hull(bone, tone, out)


def head():
    """Gas mask: drawn skull, LIGHT turned cap, brow wedge, snout that runs down into the light filter canister,
    big red hexagon lenses turned outward."""
    skull = [(0.2, 0.0), (0.17, 0.2), (0.0, 0.25), (-0.17, 0.2), (-0.2, 0.0), (-0.15, -0.2), (0.0, -0.24), (0.15, -0.2)]
    S.loft("head", "mask", [((0, y, 0.05), [(a * k, b * k) for a, b in skull])
                            for y, k in ((2.02, 0.7), (2.2, 1.0), (2.34, 1.2), (2.5, 1.22))], axis=Y)
    S.lathe("head", "mask_lt", (0, 2.46, 0.05), (0, TOP, 0.02), [(0.245, 0.0), (0.255, 0.18), (0.21, 0.6), (0.11, 0.92), (0.0, 1.0)], sides=8)
    S.wedge("head", "mask_lt", (0, 2.57, 0.29), (0.42, 0.08, 0.14), bevel=0.015)
    S.loft("head", "mask", [((0, 2.3, 0.2), 0.18, 0.16), ((0, 2.2, 0.44), 0.14, 0.13), ((0, 2.14, 0.56), 0.11, 0.1)], sides=6)
    S.lathe("head", "filter", (0, 2.16, 0.5), (0, 2.07, 0.78), [(0.1, 0.0), (0.17, 0.15), (0.18, 0.8), (0.12, 1.0)], sides=8)
    S.lathe("head", "metal_dk", (0, 2.075, 0.765), (0, 2.062, 0.805), [(0.115, 0.0), (0.1, 1.0)], sides=8)
    for s in (-1, 1):
        S.lathe("head", "lens", (s * 0.13, 2.38, 0.22), (s * 0.215, 2.39, 0.43), [(0.145, 0.0), (0.145, 0.8), (0.1, 1.0)], sides=6)


def torso():
    """Trunk in one skin, light yoke; chest open on the wine lining, two wine lapels widening to the shoulders; wine
    collar standing behind the neck, open to the face."""
    trunk = S.loft("spine", "coat", [CHEST(y) for y in (1.34, 1.44, 1.7, 1.94, 2.04, 2.13, 2.2)], sides=12, **CHEST.frame)
    S.split(trunk, (0, 1.95, 0), (0, 1, 0), tone="coat_lt")           # the light yoke the match camera sees
    plate("spine", "lining", [(-0.1, 1.46), (0, 1.46), (0.1, 1.46), (0, 1.8), (0.17, 2.1), (0, 2.1), (-0.17, 2.1)], lift=0.045)
    for s in (-1, 1):
        plate("spine", "lapel", [(s * 0.06, 1.47), (s * 0.22, 1.5), (s * 0.43, 1.82), (s * 0.45, 2.0), (s * 0.3, 2.1), (s * 0.11, 2.1)], lift=0.075)
    S.loft("spine", "lapel", [((0, y, -0.1), notched(w, d, 62, -0.1, n=10))
                              for y, w, d in ((2.04, 0.3, 0.24), (2.22, 0.39, 0.31), (2.37, 0.43, 0.34))], axis=Y)
    S.belt("pelvis", "under", CHEST, 1.33, 1.48, lift=0.035)
    p, n = S.on(CHEST, 0, 1.4)
    S.box("pelvis", "brass", p + n * 0.04, (0.22, 0.17, 0.07), bevel=0.03)


def skirt():
    """One pleated bell, wider to the back, open at the front in a V on the wine lining; dark hem band cut from it."""
    bell = S.loft("pelvis", "coat", [((0, y, z), notched(w, d, g, a, k)) for y, z, w, d, g, a, k in BELL], axis=Y)
    for part in S.split(bell, (0, 0.6, 0), (0, -1, 0), tone="coat_dk"):
        H.soft(part, hem)
    fill = []
    for y, z, w, d, g, a, _ in BELL:
        x, f = w * math.sin(math.radians(g)) * 0.92 + 0.02, d * math.cos(math.radians(g)) * 0.92
        fill.append(((0, y + 0.02, z), [(x, f), (-x, f), (0.0, d * a - 0.1)]))
    H.soft(S.loft("pelvis", "lining", fill, axis=Y), hem)
    S.loft("pelvis", "under", [((0, 0.84, 0), 0.3, 0.24), ((0, 0.92, 0), 0.34, 0.27), ((0, 1.2, 0), 0.34, 0.28)], sides=8, axis=Y)
    # spare flask behind the left hip: the orange also reads from behind
    S.lathe("pelvis", "liquid", (0.43, 1.0, -0.32), (0.43, 1.36, -0.32), [(0.1, 0.0), (0.2, 0.25), (0.2, 0.5), (0.08, 0.85), (0.07, 1.0)], sides=6)
    S.lathe("pelvis", "glass", (0.43, 1.34, -0.32), (0.43, 1.43, -0.32), [(0.07, 0.0), (0.085, 0.6), (0.05, 1.0)], sides=6)


def arm(s, side):
    """Shoulder cap on the pivot (light), tapered sleeve, elbow ball, forearm into a turned-back dark cuff, gloved fist."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y - 0.04, 0.02)), Vector(ELBOW[side]), Vector(WRIST[side])
    fwd = (wrist - elbow).normalized()
    S.joint(up, "coat_lt", sh, 0.19, 0.19, grow=1.15, n=12)
    S.limb(up, "coat", sh, elbow, (0.18, 0.19), (0.145, 0.15), swell=1.05, sides=6)
    S.joint(fore, "coat", elbow, 0.15, 0.15, n=10)
    S.limb(fore, "coat", elbow, elbow.lerp(wrist, 0.8), 0.15, 0.125, sides=6)
    S.lathe(fore, "coat_dk", elbow.lerp(wrist, 0.55), elbow.lerp(wrist, 0.92), [(0.13, 0.0), (0.165, 0.25), (0.18, 0.8), (0.12, 1.0)], sides=6)
    S.hull(fore, "glove", S.ball(wrist + fwd * 0.08, (0.15, 0.17, 0.15), n=12, axis=fwd))


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, KNEE_Z)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", "under", hip + Y * 0.04, knee, (0.21, 0.23), (0.18, 0.2), sides=6)
    S.joint(f"shin.{side}", "under", knee, 0.18, 0.19, n=10)
    shin = S.limb(f"shin.{side}", "under", knee, ankle - Y * 0.05, (0.17, 0.19), (0.18, 0.2), sides=6)
    S.split(shin, (0, 0.47, 0), (0, -1, 0.2), tone="boot")
    S.joint(f"shin.{side}", "metal_dk", (x, 0.47, 0.02), 0.19, 0.2, axis=Y, squash=0.4, n=10)          # boot collar
    S.box(f"foot.{side}", "boot", (x, 0.14, -0.02), (0.38, 0.22, 0.38), bevel=0.05)
    S.wedge(f"foot.{side}", "boot", (x, 0.14, 0.31), (0.35, 0.22, 0.36), bevel=0.03)
    S.loft(f"foot.{side}", "sole", [((x, 0.03, z), w, 0.035) for z, w in ((-0.22, 0.15), (-0.17, 0.2), (0.3, 0.19), (0.5, 0.12))],
           shape="rect", side=X, front=Y, axis=Z)


def revolver():
    """In the right fist, level, pointing ahead: wooden grip and dark frame with the hammer spur drawn in profile,
    fat turned cylinder, LONG heavy light-steel barrel with an underlug; the muzzle ends at the grip word's point."""
    x, y, z = WRIST["R"]
    o = (x, y, z)
    S.profile("forearm.R", "grip", [(-0.03, 0.02), (0.13, 0.02), (0.1, -0.2), (0.03, -0.37), (-0.13, -0.38), (-0.12, -0.18)], 0.19,
              origin=o, bevel=0.025)
    S.profile("forearm.R", "metal_dk", [(-0.06, -0.04), (-0.08, 0.2), (-0.2, 0.38), (-0.04, 0.34), (0.1, 0.34), (0.1, -0.1), (0.4, -0.12),
                                        (0.4, -0.2), (0.2, -0.2), (0.14, -0.04)], 0.2, origin=o, bevel=0.02)
    S.lathe("forearm.R", "metal", (x, y + 0.07, z + 0.07), (x, y + 0.07, z + 0.37), [(0.2, 0.0), (0.26, 0.14), (0.26, 0.86), (0.2, 1.0)], sides=6)
    S.loft("forearm.R", "metal_lt", [((x, y + 0.08, z + 0.36), 0.16, 0.19, 0.23), ((x, y + 0.08, z + GUN - 0.07), 0.155, 0.18, 0.22),
                                     ((x, y + 0.08, z + GUN - 0.01), 0.12, 0.14, 0.16)], sides=8, side=X, front=Y, axis=Z)
    S.lathe("forearm.R", "metal_dk", (x, y + 0.08, z + GUN - 0.04), (x, y + 0.08, z + GUN), [(0.09, 0.0), (0.085, 1.0)], sides=6)


def flask():
    """On the left palm, raised ahead: a turned bulb of orange liquid toned by facet (the accent up high), glass neck,
    cork."""
    x, y, z = WRIST["L"]
    y += 0.1
    z += 0.1
    S.lathe("forearm.L", FLASK, (x, y, z), (x, y + 0.5, z), [(0.15, 0.0), (0.31, 0.2), (0.35, 0.45), (0.31, 0.7), (0.13, 1.0)], sides=8)
    S.lathe("forearm.L", "glass", (x, y + 0.48, z), (x, y + 0.6, z), [(0.13, 0.0), (0.1, 0.5), (0.13, 1.0)], sides=6)
    S.lathe("forearm.L", "grip", (x, y + 0.59, z), (x, y + 0.66, z), [(0.1, 0.0), (0.11, 0.6), (0.07, 1.0)], sides=6)


def make():
    head()
    torso()
    skirt()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
    revolver()
    flask()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0.02), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


# só a direita atira (do pulso à boca do revólver); o frasco da esquerda não é arma
H.build("n005", "biped", PALETTE, make, joints(), hand=f"R:0,{GUN},0.08")
