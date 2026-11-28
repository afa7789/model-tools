"""Dragonhawk Rider (n01Y), bird_rider: measured on artifacts/model-sheets/refs/n01Y/sheet.jpg (top view 330 px per
metre, z=0 over the rider's back, bird's beak at z=+1.05, wing tips at x=+-1.4, tail feathers to z=-1.45).

    blender -b --factory-startup -P tools/blender/units/n01Y.py -- <out.glb>

The sheet draws the trench-soldier tiny on a big hawk; here the rider is enlarged (seat 1.25 m to helmet top 2.4 m,
48 % of the unit's height) and the bayonet rifle is oversized, held forward at y=1.8 m, well above the wings.
Rifle on rider.forearm.R, round cross shield on rider.forearm.L, both the rider's own bones.
Bird bones keep the family's table (wings and rider joints are moved onto the model).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "yellow": 0xE2B23C, "yellow_dk": 0xB98B2C, "orange": 0xE0622A, "teal": 0x2E8C7C, "spot": 0x4A3A30,
    "helm": 0x586A7C, "helm_lt": 0xC2CCD4, "steel": 0xDCE4E6, "steel_dk": 0x5A5F66, "olive": 0x5E5C36, "olive_dk": 0x464428,
    "wood": 0x5A3626, "strap": 0x3A2418, "lens": 0x9ED8E0, "mask": 0x3E403A, "hair": 0xD8B860,
    "skin": 0x9AA7A0, "boot": 0x40342A, "shield": 0x62748A, "cross": 0x39475A,
    "gold": 0xE8BC44, "gold_dk": 0xAE8222, "crystal": 0x3CEEFF, "crystal_lt": 0xDCFFFF, "ivory": 0xECE5D0,
}
SHOULDER, WRIST, TIP = (0.22, 1.2, 0.2), (0.76, 1.4, 0.12), (1.4, 1.27, -0.08)      # wing1; wing2 mirrors x


# Montaria na escala da prancha (x S); piloto ~36 % da altura (x R) sentado no dorso, fuzil exagerado.
S, R = 1.5, 1.17      # playtest alpha-19: piloto 1,3x maior (era 0,9: "humanoide muito pequeno")
MOUNT = {"k": S, "piv": (0.0, 0.0, 0.0), "org": (0.0, 0.0, 0.0)}
RIDER = {"k": R, "piv": (0.0, 1.3, 0.1), "org": (0.0, 1.3 * S, 0.1 * S + 0.05)}
XF = dict(MOUNT)


def use(xf):
    XF.update(xf)


def T(p, xf=None):
    xf = xf or XF
    return tuple(o + xf["k"] * (c - v) for c, v, o in zip(p, xf["piv"], xf["org"]))


def rad(r):
    return tuple(v * XF["k"] for v in r)


def fr(bone, tone, a, b, ra, rb, sides=8):
    H.frustum(bone, tone, T(a), T(b), rad(ra), rad(rb), sides)


def chain(bones, tone, pts, radii, sides=6):
    H.chain(bones, tone, [T(p) for p in pts], [rad(r) for r in radii], sides)


def panel(bone, tone, pts, thickness=0.03):
    return H.panel(bone, tone, [T(p) for p in pts], thickness=thickness * XF["k"])


def box(bone, tone, centre, size):
    H.box(bone, tone, T(centre), tuple(v * XF["k"] for v in size))


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def body():
    fr("spine.1", "yellow", (0, 1.0, -0.45), (0, 1.08, 0.1), (0.14, 0.12), (0.28, 0.27), sides=8)
    fr("spine.2", "yellow", (0, 1.08, 0.1), (0, 1.18, 0.45), (0.28, 0.27), (0.2, 0.2), sides=8)
    fr("spine.2", "teal", (0, 1.0, 0.3), (0, 1.1, 0.56), (0.17, 0.2), (0.14, 0.18), sides=6)
    fr("spine.1", "yellow_dk", (0, 0.8, -0.2), (0, 0.82, 0.12), (0.12, 0.05), (0.2, 0.05), sides=4)
    chain(("neck.1", "neck.2"), "teal", [(0, 1.2, 0.4), (0, 1.4, 0.52), (0, 1.6, 0.64)], [(0.2, 0.2), (0.15, 0.15), (0.11, 0.11)], sides=6)


def head():
    fr("head", "teal", (0, 1.6, 0.6), (0, 1.62, 0.95), (0.12, 0.12), (0.1, 0.1), sides=6)
    fr("head", "orange", (0, 1.58, 0.9), (0, 1.5, 1.2), (0.07, 0.06), (0.01, 0.01), sides=6)
    for s in (-1, 1):
        fr("head", "teal", (s * 0.07, 1.68, 0.68), (s * 0.12, 1.84, 0.46), (0.03, 0.04), (0.008, 0.008), sides=4)
        fr("head", "yellow", (s * 0.1, 1.64, 0.82), (s * 0.11, 1.64, 0.86), (0.03, 0.03), (0.03, 0.03), sides=4)


def bird_legs():
    for s, n in ((1, 1), (-1, 2)):
        fr(f"leg{n}.upper", "yellow", (s * 0.22, 1.0, 0.05), (s * 0.25, 0.8, 0.12), (0.15, 0.14), (0.08, 0.08), sides=6)
        fr(f"leg{n}.lower", "orange", (s * 0.25, 0.82, 0.12), (s * 0.27, 0.66, 0.3), (0.06, 0.06), (0.045, 0.045), sides=6)
        for dx in (-0.08, 0, 0.08):
            fr(f"leg{n}.lower", "orange", (s * 0.27 + dx * 0.4, 0.68, 0.3), (s * 0.27 + dx, 0.56, 0.58), (0.045, 0.035), (0.01, 0.01), sides=4)


def tail():
    zs, ys, bones = (-0.35, -0.75, -1.15, -1.55), (1.0, 0.95, 0.9, 0.85), ("tail.1", "tail.2", "tail.3")
    for dx, tone in ((-1, "yellow"), (0, "yellow"), (1, "yellow")):
        pts = [(dx * k, ys[i] + 0.0, zs[i]) for i, k in enumerate((0.0, 0.08, 0.15, 0.22))]
        chain(bones, tone, pts, [(0.1, 0.025), (0.15, 0.025), (0.16, 0.025), (0.02, 0.02)], sides=4)
        fr("tail.3", "spot", (pts[3][0], 0.86, -1.3), (pts[3][0], 0.86, -1.4), (0.04, 0.04), (0.04, 0.04), sides=6)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, tip = flip(SHOULDER, s), flip(WRIST, s), flip(TIP, s)
    fr(up, "yellow_dk", sh, wr, (0.12, 0.07), (0.08, 0.06), sides=6)
    fr(low, "yellow_dk", wr, tip, (0.08, 0.06), (0.02, 0.02), sides=6)
    panel(up, "yellow", [sh, wr, (wr[0] - s * 0.02, wr[1] - 0.02, -0.5), (sh[0], sh[1] - 0.0, -0.4)])
    for i in range(5):                   # trailing feathers: yellow, with an orange tip
        b0, b1 = lerp(wr, tip, i / 5), lerp(wr, tip, (i + 1) / 5)
        mid = lerp(b0, b1, 0.5)
        apex = (mid[0] + s * 0.1, mid[1] - 0.04, mid[2] - 0.8 + i * 0.03)
        panel(low, "yellow", [b0, b1, apex], 0.03)
        panel(low, "orange", [apex, lerp(apex, b0, 0.68), lerp(apex, b1, 0.68)], 0.045)


def rider_torso():
    fr("rider.spine", "olive", (0, 1.3, 0.1), (0, 1.6, 0.12), (0.28, 0.22), (0.3, 0.24), sides=8)
    fr("rider.spine", "olive", (0, 1.55, 0.12), (0, 1.95, 0.14), (0.3, 0.24), (0.46, 0.27), sides=8)
    fr("rider.spine", "olive_dk", (0, 1.5, 0.08), (0, 1.14, -0.12), (0.3, 0.24), (0.5, 0.4), sides=8)   # coat skirt
    fr("rider.spine", "strap", (0.3, 1.92, 0.38), (-0.22, 1.48, 0.36), (0.035, 0.02), (0.035, 0.02), sides=4)
    for s in (-1, 1):
        fr("rider.spine", "helm", (s * 0.34, 2.0, 0.12), (s * 0.52, 1.88, 0.12), (0.12, 0.18), (0.18, 0.2), sides=6)   # pauldron
        fr("rider.spine", "olive", (s * 0.2, 1.4, 0.1), (s * 0.4, 1.22, 0.3), (0.14, 0.15), (0.12, 0.13), sides=6)    # thigh
        fr("rider.spine", "olive_dk", (s * 0.4, 1.24, 0.3), (s * 0.42, 1.0, 0.28), (0.12, 0.13), (0.1, 0.11), sides=6)
        fr("rider.spine", "boot", (s * 0.42, 1.02, 0.28), (s * 0.43, 0.86, 0.4), (0.1, 0.1), (0.13, 0.09), sides=6)


def rider_head():
    fr("rider.head", "skin", (0, 1.96, 0.14), (0, 2.2, 0.15), (0.17, 0.16), (0.2, 0.18), sides=8)
    fr("rider.head", "helm_lt", (0, 2.18, 0.15), (0, 2.42, 0.15), (0.27, 0.25), (0.15, 0.14), sides=8)     # copa clara: o topo da unidade
    fr("rider.head", "helm", (0, 2.2, 0.15), (0, 2.25, 0.15), (0.27, 0.25), (0.25, 0.23), sides=8)
    fr("rider.head", "mask", (0, 2.08, 0.28), (0, 2.04, 0.44), (0.1, 0.1), (0.07, 0.07), sides=6)
    fr("rider.head", "hair", (0, 2.1, 0.0), (0, 1.9, -0.08), (0.12, 0.08), (0.09, 0.05), sides=6)
    for s in (-1, 1):
        fr("rider.head", "lens", (s * 0.09, 2.14, 0.31), (s * 0.09, 2.14, 0.35), (0.05, 0.05), (0.05, 0.05), sides=6)
        fr("rider.head", "skin", (s * 0.18, 2.12, 0.12), (s * 0.4, 2.2, 0.06), (0.05, 0.03), (0.01, 0.01), sides=4)


WX = -0.45


def elven_stock():
    """Sculpted elven crossbow-rifle stock with golden filigree buttplate, ivory cheek inlay and trigger guard."""
    b = "rider.forearm.R"
    chain(b, "wood", [(WX, 1.93, -0.22), (WX, 1.99, 0.08), (WX, 2.04, 0.38), (WX, 2.06, 0.62)],
          [(0.095, 0.175), (0.085, 0.145), (0.078, 0.105), (0.10, 0.115)], sides=8)
    fr(b, "gold", (WX, 1.92, -0.26), (WX, 1.94, -0.19), (0.11, 0.195), (0.10, 0.18), sides=8)
    fr(b, "gold_dk", (WX, 1.84, -0.24), (WX, 1.78, -0.30), (0.07, 0.05), (0.02, 0.02), sides=4)
    fr(b, "ivory", (WX, 2.04, -0.14), (WX, 2.08, 0.24), (0.096, 0.048), (0.085, 0.038), sides=6)
    fr(b, "gold", (WX, 2.12, 0.02), (WX, 2.14, 0.56), (0.06, 0.038), (0.08, 0.048), sides=6)
    chain(b, "gold_dk", [(WX, 1.95, 0.26), (WX, 1.88, 0.38), (WX, 1.96, 0.54)],
          [(0.032, 0.032), (0.03, 0.03), (0.032, 0.032)], sides=4)


def crystal_chamber():
    """Glowing arcane crystal core cradled in golden focusing rings and twin filigree barrel rails."""
    b = "rider.forearm.R"
    chain(b, "crystal", [(WX, 2.07, 0.56), (WX, 2.09, 0.72), (WX, 2.10, 1.04), (WX, 2.10, 1.24)],
          [(0.045, 0.045), (0.13, 0.13), (0.13, 0.13), (0.04, 0.04)], sides=8)
    fr(b, "crystal_lt", (WX, 2.14, 0.72), (WX, 2.15, 1.04), (0.075, 0.07), (0.075, 0.07), sides=8)
    for z, y in ((0.62, 2.07), (1.16, 2.10)):
        fr(b, "gold", (WX, y, z - 0.045), (WX, y, z + 0.045), (0.15, 0.15), (0.15, 0.15), sides=10)
    for s in (-1, 1):
        chain(b, "steel_dk", [(WX + s * 0.125, 2.05, 0.56), (WX + s * 0.115, 2.07, 1.08), (WX + s * 0.095, 2.09, 1.54)],
              [(0.042, 0.048), (0.038, 0.045), (0.042, 0.048)], sides=6)
        fr(b, "gold", (WX + s * 0.13, 2.10, 0.62), (WX + s * 0.105, 2.13, 1.50), (0.025, 0.026), (0.025, 0.026), sides=4)
    fr(b, "steel_dk", (WX, 1.97, 0.58), (WX, 2.01, 1.52), (0.075, 0.048), (0.07, 0.048), sides=6)
    fr(b, "crystal", (WX, 2.11, 1.22), (WX, 2.12, 1.56), (0.048, 0.048), (0.032, 0.032), sides=6)
    fr(b, "gold", (WX, 2.09, 1.44), (WX, 2.10, 1.58), (0.13, 0.13), (0.155, 0.155), sides=10)
    fr(b, "gold_dk", (WX, 2.10, 1.56), (WX, 2.10, 1.63), (0.115, 0.115), (0.09, 0.09), sides=10)


def bow_limbs():
    """Sculpted golden filigree recurve crossbow limbs with glowing arcane energy bowstring."""
    b = "rider.forearm.R"
    fr(b, "gold_dk", (WX, 2.10, 1.20), (WX, 2.11, 1.38), (0.17, 0.115), (0.145, 0.10), sides=8)
    for s in (-1, 1):
        pts = [(WX + s * 0.12, 2.10, 1.32), (WX + s * 0.32, 2.12, 1.25),
               (WX + s * 0.50, 2.16, 1.06), (WX + s * 0.56, 2.21, 0.82), (WX + s * 0.49, 2.24, 0.70)]
        rads = [(0.055, 0.068), (0.05, 0.062), (0.042, 0.052), (0.034, 0.042), (0.018, 0.022)]
        chain(b, "gold", pts, rads, sides=6)
        chain(b, "gold_dk", [(x, y - 0.04, z - 0.02) for x, y, z in pts[:4]],
              [(0.036, 0.036), (0.032, 0.032), (0.026, 0.028), (0.018, 0.02)], sides=4)
        fr(b, "ivory", pts[2], (WX + s * 0.58, 2.23, 0.88), (0.028, 0.024), (0.014, 0.014), sides=4)
        fr(b, "crystal_lt", pts[4], (WX, 2.12, 0.66), (0.024, 0.024), (0.026, 0.026), sides=4)


def curved_bayonet():
    """Sleek curved elven scimitar-leaf bayonet mounted beneath the golden muzzle crown."""
    b = "rider.forearm.R"
    fr(b, "gold", (WX, 1.98, 1.46), (WX, 1.97, 1.62), (0.055, 0.065), (0.048, 0.055), sides=6)
    fr(b, "gold_dk", (WX, 1.96, 1.54), (WX, 1.84, 1.48), (0.035, 0.035), (0.012, 0.012), sides=4)
    spine = [(WX, 1.99, 1.58), (WX, 1.96, 1.78), (WX, 2.00, 2.00), (WX, 2.10, 2.20), (WX, 2.23, 2.38)]
    chain(b, "steel_dk", spine, [(0.038, 0.052), (0.034, 0.055), (0.028, 0.048), (0.02, 0.034), (0.008, 0.012)], sides=6)
    edge = [(WX, 1.94, 1.60), (WX, 1.88, 1.82), (WX, 1.92, 2.05), (WX, 2.04, 2.24), (WX, 2.24, 2.40)]
    chain(b, "steel", edge, [(0.022, 0.075), (0.02, 0.095), (0.018, 0.088), (0.014, 0.058), (0.006, 0.012)], sides=4)


def rifle_arm():
    """Right arm out in front holding the ornate elven crystal crossbow-rifle with curved bayonet clear of the wings."""
    fr("rider.arm.R", "olive", (-0.5, 1.92, 0.12), (-0.54, 1.78, 0.15), (0.22, 0.21), (0.2, 0.2), sides=6)
    fr("rider.arm.R", "olive", (-0.54, 1.78, 0.15), (-0.62, 1.82, 0.2), (0.2, 0.2), (0.17, 0.17), sides=6)
    fr("rider.forearm.R", "olive", (-0.62, 1.82, 0.2), (-0.5, 1.99, 0.4), (0.17, 0.17), (0.15, 0.15), sides=6)
    fr("rider.forearm.R", "strap", (-0.5, 1.98, 0.38), (-0.44, 2.05, 0.52), (0.13, 0.14), (0.16, 0.16), sides=6)    # glove
    elven_stock()
    crystal_chamber()
    bow_limbs()
    curved_bayonet()


def shield_arm():
    fr("rider.arm.L", "olive", (0.5, 1.92, 0.12), (0.55, 1.78, 0.12), (0.22, 0.21), (0.2, 0.2), sides=6)
    fr("rider.arm.L", "olive", (0.55, 1.78, 0.12), (0.58, 1.66, 0.14), (0.15, 0.15), (0.12, 0.12), sides=6)
    fr("rider.forearm.L", "olive", (0.58, 1.66, 0.14), (0.66, 1.76, 0.26), (0.12, 0.12), (0.13, 0.13), sides=6)
    fr("rider.forearm.L", "strap", (0.64, 1.74, 0.24), (0.7, 1.8, 0.3), (0.14, 0.14), (0.16, 0.16), sides=6)
    fr("rider.forearm.L", "shield", (0.74, 1.8, 0.28), (0.8, 1.8, 0.28), (0.36, 0.36), (0.34, 0.34), sides=12)
    box("rider.forearm.L", "cross", (0.82, 1.8, 0.28), (0.03, 0.56, 0.09))
    box("rider.forearm.L", "cross", (0.82, 1.8, 0.28), (0.03, 0.09, 0.56))


def make():
    use(MOUNT)
    body()
    head()
    bird_legs()
    tail()
    wing(1, 1)
    wing(-1, 2)
    use(RIDER)
    rider_torso()
    rider_head()
    rifle_arm()
    shield_arm()


def joints():
    r = {"rider.spine": ((0, 1.3, 0.1), (0, 1.95, 0.12)), "rider.head": ((0, 1.95, 0.12), (0, 2.42, 0.15)),
         "rider.arm.L": ((0.5, 1.92, 0.12), (0.58, 1.66, 0.14)), "rider.forearm.L": ((0.58, 1.66, 0.14), (0.62, 1.4, 0.14)),
         "rider.arm.R": ((-0.5, 1.92, 0.12), (-0.62, 1.82, 0.2)), "rider.forearm.R": ((-0.62, 1.82, 0.2), (-0.62, 1.4, 0.2))}
    out = {k: tuple(T(p, RIDER) for p in v) for k, v in r.items()}
    for s, n in ((1, 1), (-1, 2)):
        out[f"wing{n}.upper"] = tuple(T(p, MOUNT) for p in (flip(SHOULDER, s), flip(WRIST, s)))
        out[f"wing{n}.lower"] = tuple(T(p, MOUNT) for p in (flip(WRIST, s), flip(TIP, s)))
    return out


# o fuzil engrossou e a medida passou a tomar a coronha: a boca do cano é quem aponta (à frente, nivelado); o escudo fica como medido
H.build("n01Y", "bird_rider", PALETTE, make, joints(), hand="L;R:0,2.08,0.09")
