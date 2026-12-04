"""Balista / Ballista (e005), geometry standard v2: a boat on wheels carrying a giant crossbow.

    UNIT_SCRIPT=tools/v2/units/e005.py OUT_ID=e005-v2 tools/blender/hand_review.sh e005 vehicle

The hull is one lofted boat skin (keel, bilge, sheer rising to bow and stern) toned by facet, with a gold gunwale, a
gold stem and a flat Y fork at the stern. Bow limbs are flat lofted beams with a gold leading edge and a horn that
ends in a point; the bolt is a wide flat shaft with a barbed head and three vanes; wheels are turned tyres with tread
bars, a two-value face and a fat hub spike. Skeleton, joints, extras and the keyed idle / attack are the original's
(tools/blender/units/e005.py), unchanged, and every piece stays on the bone the original had it on.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # the original's tones
    "gold": 0xE8B230, "gold_dk": 0xB98620, "brown": 0x6E4529, "brown_dk": 0x4E2F1A, "white": 0xD4E0E6,
    "blue": 0x2A82D8, "black": 0x3B3A3D, "purple": 0x7B58A8,
    # facet steps and the parts that must read apart
    "gold_lt": 0xF6CF5A, "brown_lt": 0x91603A, "deck": 0x66412A, "shaft": 0xC09458, "white_dk": 0xA6B6C0,
    "soot": 0x29282C, "tyre": 0xCC9826,
}
GOLD = ("gold_lt", "gold", "gold_dk")
WOOD = ("brown_lt", "brown", "brown_dk")

# (osso esquerdo, osso direito, z, raio, x interno, x externo)
AXLES = (("wheel1", "wheel2", 0.4, 0.36, 0.68, 0.92), ("wheel3", "wheel4", -0.8, 0.3, 0.46, 0.66))
PIVOT = (0.0, 1.55, 0.3)
ARM = ((0.15, 1.62, 0.3), (0.55, 1.62, 0.12), (0.9, 1.52, -0.12), (1.2, 1.45, -0.4))     # braco da besta (lado esquerdo)
CRESCENT = ((1.2, 1.45, -0.4), (1.42, 1.58, -0.46), (1.46, 1.82, -0.44), (1.3, 2.0, -0.38))
NOCK_PT = (0.0, 1.64, -0.62)
BOLT_Y = 1.64

# the boat's stations: (z, half width at the sheer, keel height, sheer height)
STATIONS = ((1.38, 0.05, 1.02, 1.36), (1.15, 0.3, 0.66, 1.24), (0.7, 0.58, 0.44, 1.12), (0.1, 0.7, 0.36, 1.06),
            (-0.6, 0.66, 0.38, 1.08), (-1.0, 0.5, 0.5, 1.16), (-1.3, 0.22, 0.78, 1.28), (-1.42, 0.05, 1.05, 1.36))


def station(w, keel, sheer):
    """A boat section in metres: sheer, tumble of the side, bilge, flat keel; the deck is the face across the top."""
    h = sheer - keel
    half = [(w, sheer), (w * 0.96, keel + 0.6 * h), (w * 0.6, keel + 0.2 * h), (w * 0.12, keel)]
    return half + [(-a, b) for a, b in reversed(half)]


def hull():
    skin = S.loft("hull", "brown", [((0, 0, z), station(w, k, s)) for z, w, k, s in STATIONS], axis=Z, side=X, front=Y)
    S.tritone(skin, ("deck", "brown", "brown_dk"), under=-0.62)          # only the bilge goes dark: the side stays brown
    for s in (-1, 1):
        S.loft("hull", GOLD, [((s * (w - 0.005), sh + 0.01, z), 0.05, 0.065) for z, w, _, sh in STATIONS],
               shape="rect", side=X, front=Y)                                                      # gunwale
        S.loft("hull", "purple", [((s * (w * 0.975 + 0.005), k + 0.68 * (sh - k), z), 0.04, h) for (z, w, k, sh), h in
                                  zip(STATIONS[1:7], (0.0, 0.07, 0.07, 0.07, 0.07, 0.0))], shape="rect", side=X, front=Y)                                                      # strake
    # stem: one gold plate drawn in profile, from under the forefoot to a prow above the sheer
    S.profile("hull", GOLD, [(0.55, 0.34), (1.1, 0.54), (1.4, 0.92), (1.5, 1.5), (1.3, 1.46), (1.24, 1.0), (1.0, 0.7), (0.55, 0.5)],
              0.18, u=Z, v=Y, bevel=0.03)
    # stern: a flat Y fork rising aft
    aft = Vector((0, 0.45, -0.89)).normalized()
    fork = [(-0.1, -0.1), (0.1, -0.1), (0.1, 0.28), (0.3, 0.6), (0.14, 0.68), (0, 0.46), (-0.14, 0.68), (-0.3, 0.6), (-0.1, 0.28)]
    S.profile("hull", GOLD, fork, 0.15, origin=(0, 1.16, -1.25), u=X, v=aft, bevel=0.025)
    # exhaust: one bent pipe with a flared mouth, standing between the right limb and the string
    pipe = [((-0.42, 0.95, -0.31), 0.1), ((-0.42, 1.6, -0.31), 0.1), ((-0.47, 1.77, -0.3), 0.11), ((-0.62, 1.87, -0.27), 0.15)]
    S.loft("hull", "black", pipe, sides=8)
    S.lathe("hull", "soot", pipe[2][0], pipe[3][0], [(0.11, 0.97), (0.11, 1.03)], sides=8)
    for _, _, z, r, x0, _ in AXLES:
        S.lathe("hull", "brown_dk", (-x0, r, z), (x0, r, z), [(0.08, 0), (0.08, 1)], sides=6)


def stock():
    S.loft("hull", "brown", [((0, y, 0.3), a, b) for y, a, b in ((0.98, 0.32, 0.36), (1.2, 0.2, 0.24), (1.42, 0.2, 0.24), (1.5, 0.27, 0.31))],
           sides=8, axis=Y)                                                                        # cavalete
    tiller = [((0, 1.48, z), w, up, dn) for z, w, up, dn in ((1.0, 0.08, 0.05, 0.06), (0.8, 0.12, 0.08, 0.1), (0.35, 0.21, 0.1, 0.17),
                                                             (-0.1, 0.16, 0.1, 0.14), (-0.6, 0.11, 0.08, 0.1), (-0.76, 0.06, 0.05, 0.06))]
    S.loft("head", WOOD, tiller, sides=6, axis=Z, side=X, front=Y)
    S.box("head", GOLD, (0, 1.5, 0.3), (0.74, 0.18, 0.36), bevel=0.05)                              # riser: the limbs' seat


def limb_edge(pts, k):
    """The points k metres ahead of a limb's line (across it, in plan)."""
    out = []
    for i, p in enumerate(pts):
        t = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]
        n = Vector((-t.z, 0, t.x)).normalized()
        out.append(p + (n if n.z > 0 else -n) * k + Y * 0.05)
    return out


def bow():
    for s, side in S.SIDES:
        bone = f"bow.{side}"
        pts = [Vector(S.mirror(p, s)) for p in ARM]
        S.joint(bone, "gold_dk", pts[0] + Vector((s * 0.1, -0.02, 0)), 0.15, 0.15, grow=1.1)
        dims = ((0.22, 0.1), (0.23, 0.1), (0.2, 0.09), (0.15, 0.085))
        S.loft(bone, WOOD, [(p, *d) for p, d in zip(pts, dims)], sides=6, side=Z, front=Y)
        S.loft(bone, GOLD, [(p, 0.055, 0.07) for p in limb_edge(pts, 0.19)], sides=6, side=Z, front=Y)
        horn = [Vector(S.mirror(p, s)) for p in CRESCENT]
        S.loft(bone, GOLD, [(horn[0], 0.15, 0.13), (horn[1], 0.16, 0.13), (horn[2], 0.12, 0.1), (horn[3], 0.0)], sides=6)
        # corda tensa entre a ponta do braço do arco e o encaixe (nock) na calha: deforma junto no disparo e recarga
        tip = (s * 1.24, 1.56, -0.42)
        seg = S.loft("nock", "white", [(tip, 0.05), (NOCK_PT, 0.05)], sides=4)
        H.soft(seg, lambda p, b=bone: {b: 1.0} if abs(p[0]) > 0.6 else {"nock": 1.0})
    S.box("nock", "gold_dk", NOCK_PT, (0.2, 0.14, 0.16), bevel=0.03)


def arrow():
    S.loft("bolt", "shaft", [((0, BOLT_Y, z), 0.105, 0.055) for z in (-1.2, 0.85)], sides=6, axis=Z, side=X, front=Y)
    barbs = [(1.55, 0), (1.05, 0.3), (0.76, 0.32), (0.92, 0.11), (0.7, 0.1)]
    S.profile("bolt", "white", barbs + [(a, -b) for a, b in reversed(barbs[1:])], 0.1, origin=(0, BOLT_Y, 0), u=Z, v=X)
    S.loft("bolt", "white_dk", [((0, BOLT_Y, 0.7), 0.1, 0.085), ((0, BOLT_Y, 1.0), 0.085, 0.085), ((0, BOLT_Y, 1.5), 0.0)],
           sides=4, shape="point", axis=Z, side=X, front=Y)                                         # midrib
    vane = [(-0.55, 0.06), (-0.8, 0.3), (-1.02, 0.3), (-0.98, 0.2), (-1.3, 0.34), (-1.24, 0.06)]
    S.profile("bolt", "blue", vane + [(a, -b) for a, b in reversed(vane)], 0.07, origin=(0, BOLT_Y, 0), u=Z, v=X)
    S.profile("bolt", "blue", [(-0.6, 0.0), (-0.84, 0.28), (-1.3, 0.32), (-1.22, 0.0)], 0.07, origin=(0, BOLT_Y, 0), u=Z, v=Y)


def wheel(bone, s, z, r, x0, x1):
    a, b = Vector((s * x0, r, z)), Vector((s * x1, r, z))
    w = x1 - x0
    S.lathe(bone, "tyre", a, b, [(r * 0.8, 0), (r, 0.16), (r, 0.84), (r * 0.8, 1)], sides=12)            # tyre, chamfered shoulders
    S.lathe(bone, "gold_dk", a, b, [(r * 0.84, 0.9), (r * 0.84, 1.08), (r * 0.78, 1.12)], sides=12)           # rim
    S.lathe(bone, "brown", a, b, [(r * 0.7, 1.0), (r * 0.7, 1.16), (r * 0.58, 1.22)], sides=8)            # wooden disc
    S.lathe(bone, "white", a, b, [(0.12, 1.1), (0.12, 1.32), (0.09, 1.42), (0.0, 1 + 0.5 / w)], sides=6)   # hub and spike
    for i in range(6):                                                                                    # tread bars: the turn reads
        t = 2 * math.pi * i / 6
        out, along = Vector((0, math.cos(t), math.sin(t))), Vector((0, -math.sin(t), math.cos(t)))
        S.box(bone, "gold_dk", a.lerp(b, 0.5) + out * r, (w * 0.8, 0.08, r * 0.32), bevel=0.02, axes=(X, out, along))


def make():
    hull()
    stock()
    bow()
    arrow()
    for bl, br, z, r, x0, x1 in AXLES:
        wheel(bl, 1, z, r, x0, x1)
        wheel(br, -1, z, r, x0, x1)


def joints():
    out = {"head": (PIVOT, (PIVOT[0], PIVOT[1], PIVOT[2] + 0.5))}
    for bl, br, z, r, x0, x1 in AXLES:
        out[bl] = ((x0, r, z), (x1, r, z))
        out[br] = ((-x0, r, z), (-x1, r, z))
    return out


EXTRAS = [
    ("bow.L", "head", ARM[0], ARM[-1]),
    ("bow.R", "head", (-ARM[0][0], ARM[0][1], ARM[0][2]), (-ARM[-1][0], ARM[-1][1], ARM[-1][2])),
    ("nock", "head", NOCK_PT, (0.0, 1.64, -0.12)),
    ("bolt", "head", (0.0, 1.64, -0.5), (0.0, 1.64, 1.0)),
]


def _idle_creak(f, first, last, _hit):
    """Pequeno ajuste de mira e tensão nos braços do arco para o idle não parecer congelado."""
    a = 2.0 * math.pi * (f - first) / max(last - first, 1)
    s, c = math.sin(a), math.sin(2.0 * a)
    return {"head": (2.5 * c, 4.0 * s, 0.0),
            "bow.L": (0.0, 2.5 * c, 0.0), "bow.R": (0.0, -2.5 * c, 0.0),
            "nock": (0.0, 0.0, 0.0, 0.0, 0.0, -0.02 * c)}, {}


def _fire_ballista(f, first, last, hit):
    """Disparo da balista: tensiona braços e corda para trás, solta num estalo à frente com o virote saindo da calha
    no contato (anchor_table lê release pela escala do osso bolt) e recarrega o arco e o novo virote na segunda metade."""
    hit = hit or first + 7
    t = f - hit
    span = max(last - hit, 12)
    r0, r1 = round(span * 0.28), round(span * 0.88)
    # bow.L (+X): +yaw puxa para trás, -yaw estala para a frente; bow.R (-X) é espelhado
    bow_tr = [(-7, (0.0,)), (-2, (16.0,)), (-1, (18.0,)), (0, (-34.0,)), (2, (-22.0,)), (4, (-28.0,)),
              (r0, (-26.0,)), (r1, (0.0,)), (span, (0.0,))]
    nock_tr = [(-7, (0.0,)), (-2, (-0.22,)), (-1, (-0.24,)), (0, (0.86,)), (2, (0.64,)), (4, (0.74,)),
               (r0, (0.72,)), (r1, (0.0,)), (span, (0.0,))]
    hull_tr = [(-7, (0.0, 0.0, 0.0)), (-2, (-4.0, 0.0, 0.04)), (0, (10.0, 0.03, -0.20)),
               (2, (3.0, 0.0, -0.08)), (4, (-2.0, 0.0, 0.02)), (7, (0.0, 0.0, 0.0))]
    head_tr = [(-7, (0.0,)), (-2, (-4.0,)), (0, (10.0,)), (2, (3.0,)), (5, (0.0,))]
    yaw = K.ease(bow_tr, t)[0]
    nz = K.ease(nock_tr, t)[0]
    hp, hy, hz = K.ease(hull_tr, t)
    hd = K.ease(head_tr, t)[0]
    b_back = hit + round(span * 0.62)
    b_full = hit + round(span * 0.90)
    if f < hit:
        bscale, bz = 1.0, nz
    elif f <= b_back:
        bscale, bz = K.GONE, 0.0
    else:
        u = min(1.0, (f - b_back) / max(b_full - b_back, 1))
        bscale, bz = K.GONE + (1.0 - K.GONE) * u, 0.25 * (1.0 - u)
    return {
        "root": (0.0, 0.0, 0.0, 0.0, hy, hz),
        "hull": (hp, 0.0, 0.0),
        "head": (hd, 0.0, 0.0),
        "bow.L": (0.0, yaw, 0.0),
        "bow.R": (0.0, -yaw, 0.0),
        "nock": (0.0, 0.0, 0.0, 0.0, 0.0, nz),
        "bolt": (0.0, 0.0, 0.0, 0.0, 0.0, bz),
    }, {"bolt": bscale}


def animate(arm):
    K.overlay(arm, {
        "idle": (_idle_creak, ("head", "bow.L", "bow.R", "nock")),
        "attack": (_fire_ballista, ("root", "hull", "head", "bow.L", "bow.R", "nock", "bolt")),
    })


H.build("e005", "vehicle", PALETTE, make, joints(), extras=EXTRAS, keyed=animate)
