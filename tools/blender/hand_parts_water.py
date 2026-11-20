"""Liquid pieces for the water elementals (h02W, h02X, h02Y; family wraith): a body that reads as water running,
not as ice or crystal, in the match camera.

    import hand_parts_water as W
    W.setup(k=0.9, height=2.6)                      # metres scale of the script's coordinates, body height (unscaled)
    W.mass(RINGS, "body")                           # the wave: ONE lofted skin, soft between base / spine / head
    W.crest(HOOK, foam_from=3)                      # the curl that breaks ahead, its lip in foam
    W.puddle(1.1, lobes)                            # a spread, lobed pool under the body (closed, flat)
    W.jet("L", shoulder, elbow, wrist, 0.3)         # an arm as a pouring stream ending in a round splash fist

What makes it liquid (blind reviews read the earlier bodies as ice or crystal blocks):
- one continuous skin per volume (loft), shaded round: a body stacked from separate frusta gets a dark contour line
  at every joint from the game's outline pass, and flat facets shine like cut crystal;
- few large volumes: every extra bead or runnel is one more outlined block at 22 game pixels (the game's `water`
  surface shader already draws the running streaks);
- a darker foot that melts into a pool, foam only where the wave breaks, round drops under the lip.
Coordinates are the families' (x left +, y up, z front, metres).
"""
import math

import bmesh
from mathutils import Vector

import hand_unit as H

STATE = {"k": 1.0, "height": 2.6}
HEAD = 0.45         # the crest follows the head bone only this much: fully on it, the family's walk stood it up like a neck


def setup(k, height):
    """Scale every piece of the unit by k (the tier's size) and tell the body height the soft weights are cut by."""
    STATE.update(k=k, height=height)


def flow(p):
    """Weight by height: the water bends as one mass from the pool to the crest instead of turning in blocks."""
    t = p[1] / (STATE["k"] * STATE["height"])
    if t < 0.22:
        return {"base": 1.0}
    if t < 0.55:
        u = (t - 0.22) / 0.33
        return {"base": 1 - u, "spine": u}
    if t < 0.85:
        u = (t - 0.55) / 0.30 * HEAD
        return {"spine": 1 - u, "head": u}
    return {"spine": 1 - HEAD, "head": HEAD}


def _frames(centres):
    """(u, v) across each ring: u as near the x axis as the path allows, v square to it and to the path."""
    out = []
    for i, c in enumerate(centres):
        t = (centres[min(i + 1, len(centres) - 1)] - centres[max(i - 1, 0)]).normalized()
        u = Vector((1, 0, 0)) - t * t.x
        u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
        out.append((u, t.cross(u)))
    return out


def loft(bone, tone, rings, sides=12, weigh=flow):
    """ONE closed skin through `rings` [((x, y, z), (half width, half depth))], shaded round, the two ends capped:
    no joint inside it for the outline pass to draw. Soft by `weigh` (None: rigid on `bone`)."""
    k = STATE["k"]
    centres = [H.to_blender(tuple(v * k for v in c)) for c, _ in rings]
    bm = bmesh.new()
    loops = []
    for (u, v), c, (_, (ru, rv)) in zip(_frames(centres), centres, rings):
        loops.append([bm.verts.new(c + u * ru * k * math.cos(2 * math.pi * (j + 0.5) / sides)
                                   + v * rv * k * math.sin(2 * math.pi * (j + 0.5) / sides)) for j in range(sides)])
    for a, b in zip(loops, loops[1:]):
        for j in range(sides):
            bm.faces.new((a[j], a[(j + 1) % sides], b[(j + 1) % sides], b[j]))
    bm.faces.new(loops[0][::-1])
    bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = H.rounded(H._piece(bm, bone, tone))
    return H.soft(obj, weigh) if weigh else obj


def _yz(rings, x=0.0):
    return [((x, y, z), r) for (y, z), r in rings]


def mass(rings, tone="body", sides=14, x=0.0, bone="spine"):
    """The wave's body through the rings ((y, z), (half width, half depth)): one skin, one tone."""
    return loft(bone, tone, _yz(rings, x), sides)


def ball(bone, tone, c, r, weigh=flow, sides=10):
    """A round drop, one skin, no point (a point reads as ice)."""
    x, y, z = c
    rings = [((x, y + dy * r, z), (r * w, r * w)) for dy, w in ((-1.0, 0.3), (-0.7, 0.72), (-0.2, 0.98), (0.35, 0.92), (0.8, 0.6), (1.0, 0.25))]
    return loft(bone, tone, rings, sides, weigh)


def crest(rings, foam_from, tone="body", foam="foam", sides=12, x=0.0, lip=0.2, drops=True):
    """The curl of a breaking wave through `rings` (as mass): one skin in the body tone up to ring `foam_from`, one
    in foam from that same ring to the lip (no gap, nothing coincident), and two round drops of foam under the lip."""
    full = _yz(rings, x)
    if foam_from > 0:
        loft("spine", tone, full[:foam_from + 1], sides)
    loft("spine", foam, full[foam_from:], sides)
    (y, z), (rx, _) = rings[-1]
    for dx in (-rx * 0.9, rx * 0.9) if drops else ():
        ball("spine", foam, (x + dx, y - lip * 0.7, z - 0.02), lip)


def puddle(radius, lobes, tone="deep", inner="body_dk", depth=1.0):
    """A pool spread under the body: a low disc (never a pedestal: 0.07 m thick) with round lobes running out of it,
    and a wet patch inside. `lobes` = [(angle in degrees from the front, distance, radius)]; `depth` squeezes the
    main disc front to back."""
    k = STATE["k"]

    def disc(tone_, c, r, top, ry=None):
        ry = r if ry is None else ry
        H.frustum("root", tone_, (c[0] * k, 0.0, c[1] * k), (c[0] * k, top * k, c[1] * k), (r * k, ry * k), (r * k * 0.86, ry * k * 0.86), sides=12)
    disc(tone, (0, 0), radius, 0.07, radius * depth)
    disc(inner, (0, 0), radius * 0.7, 0.1, radius * depth * 0.7)
    for deg, dist, r in lobes:
        a = math.radians(deg)
        disc(tone, (math.sin(a) * dist, math.cos(a) * dist), r, 0.06)


def jet(side, shoulder, elbow, wrist, r, tone="body", fist="lt", foam=None):
    """An arm as a pouring stream: one skin from inside the body's flank down to the elbow, one from the elbow that
    swells into a round splash fist with a foam cap ahead. Rigid on arm.<side> / forearm.<side> (the strikes turn
    these); the two skins overlap at the elbow."""
    arm, fore = f"arm.{side}", f"forearm.{side}"
    mid = tuple((shoulder[i] + elbow[i]) / 2 for i in range(3))
    over = tuple(elbow[i] + (elbow[i] - shoulder[i]) * 0.12 for i in range(3))
    loft(arm, tone, [(shoulder, (r * 1.2, r * 1.2)), (mid, (r * 1.08, r * 1.08)), (elbow, (r, r)), (over, (r * 0.7, r * 0.7))], 10, None)
    back = tuple(elbow[i] + (elbow[i] - wrist[i]) * 0.12 for i in range(3))
    tip = (wrist[0], wrist[1] - r * 0.7, wrist[2] + r * 0.6)
    end = (wrist[0], wrist[1] - r * 1.5, wrist[2] + r * 1.0)
    loft(fore, tone, [(back, (r * 0.7, r * 0.7)), (elbow, (r, r)), (tuple((elbow[i] + wrist[i]) / 2 for i in range(3)), (r * 1.1, r * 1.1)),
                      (wrist, (r * 1.45, r * 1.45)), (tip, (r * 1.3, r * 1.3)), (end, (r * 0.5, r * 0.5))], 10, None)
    if foam:        # a foam ball on the fist: off by default (small white balls flickered and read as loose beads)
        ball(fore, foam, (wrist[0], wrist[1] - r * 0.3, wrist[2] + r * 1.5), r * 0.8, weigh=None)


def fin(side, shoulder, elbow, wrist, r, thin=0.6, tone="body", tip="lt"):
    """An arm as a side wave: a broad lobe (r deep, r * thin across) that leaves the flank, hugs the body and runs
    ahead to a round lighter tip. No tube and no ball at the end: two tubes with knobs beside a hooked crest read as
    the fingers of a claw. Rigid on arm.<side> / forearm.<side>; the two skins overlap at the elbow."""
    arm, fore = f"arm.{side}", f"forearm.{side}"
    mid = tuple((shoulder[i] + elbow[i]) / 2 for i in range(3))
    over = tuple(elbow[i] + (elbow[i] - shoulder[i]) * 0.15 for i in range(3))
    loft(arm, tone, [(shoulder, (r * thin * 1.1, r * 1.25)), (mid, (r * thin, r * 1.15)), (elbow, (r * thin, r)),
                     (over, (r * thin * 0.7, r * 0.7))], 10, None)
    back = tuple(elbow[i] + (elbow[i] - wrist[i]) * 0.15 for i in range(3))
    half = tuple((elbow[i] + wrist[i]) / 2 for i in range(3))
    end = tuple(wrist[i] + (wrist[i] - elbow[i]) * 0.3 for i in range(3))
    loft(fore, tone, [(back, (r * thin * 0.7, r * 0.7)), (elbow, (r * thin, r)), (half, (r * thin, r * 0.95)),
                      (wrist, (r * thin * 0.8, r * 0.7))], 10, None)
    loft(fore, tip, [(half, (r * thin * 0.5, r * 0.5)), (wrist, (r * thin * 0.85, r * 0.75)), (end, (r * thin * 0.6, r * 0.5)),
                     (tuple(end[i] + (end[i] - wrist[i]) * 0.5 for i in range(3)), (r * thin * 0.25, r * 0.2))], 10, None)


def lip(y, z, half, r, tone="foam", x=0.0, drops=0):
    """The foam of a breaking crest: one round roll lying across the lip (a sausage along x, not a white block:
    a block of flat white read as a shard of ice) and round drops hanging under it."""
    loft("spine", tone, [((x - half, y, z), (r * 0.5, r * 0.5)), ((x - half * 0.7, y + r * 0.2, z + r * 0.2), (r, r)),
                         ((x, y + r * 0.3, z + r * 0.3), (r * 1.1, r * 1.1)), ((x + half * 0.7, y + r * 0.2, z + r * 0.2), (r, r)),
                         ((x + half, y, z), (r * 0.5, r * 0.5))], 8)
    for i in range(drops):
        dx = half * (2 * i / max(drops - 1, 1) - 1) * 0.75
        ball("spine", tone, (x + dx, y - r * (1.5 + 0.5 * (i % 2)), z - r * 0.2), r * 0.6)


def arm_joints(side, shoulder, elbow, wrist):
    k = STATE["k"]
    s, e, w = (tuple(v * k for v in p) for p in (shoulder, elbow, wrist))
    return {f"arm.{side}": (s, e), f"forearm.{side}": (e, w)}
