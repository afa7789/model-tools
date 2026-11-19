"""Finishing pieces for the hand-made humanoids (models phase 3, races Corrupted / Chaos / Mech / Pandaren): limbs
that swell and taper, elbow and knee caps, mitten hands with a thumb, fists closed on a haft. A copy of the pieces of
hand_parts_p3b.py these races use (that file belongs to another worker of the same phase and was not committed yet:
the integrator may fold the two into one). Everything is hand_unit frusta: flat colour per piece, rigid on one bone.

    import hand_parts_p3c as PP
    PP.limb("arm.L", "sleeve", shoulder, elbow, (0.15, 0.17), (0.12, 0.13))
    PP.cap("forearm.L", "pad", elbow, 0.14)
    PP.mitten("forearm.L", "glove", wrist, tip, 0.11, thumb=(0, 0, 1))
    PP.fist("forearm.R", "glove", grip_point, haft_direction, 0.1)

Coordinates are the families' (x left +, y up, z front, metres).
"""
import math

import hand_unit as H


def _add(a, b, k=1.0):
    return tuple(a[i] + b[i] * k for i in range(3))


def _sub(a, b):
    return tuple(a[i] - b[i] for i in range(3))


def _lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def _unit(v):
    n = math.sqrt(sum(c * c for c in v)) or 1.0
    return tuple(c / n for c in v)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def limb(bone, tone, a, b, ra, rb, swell=1.14, at=0.38, sides=6):
    """A limb segment from a to b that swells to `swell` x its mean girth at `at` of its length and tapers to
    rb: an upper arm, a forearm, a thigh, a calf. Never a plain cylinder."""
    mid = _lerp(a, b, at)
    rm = tuple((ra[i] * (1 - at) + rb[i] * at) * swell for i in range(2))
    return H.chain(bone, tone, [a, mid, b], [ra, rm, rb], sides=sides)


def cap(bone, tone, p, r, front=(0, 0, 1), sides=6):
    """An elbow or knee cap: a small faceted diamond pushed `front` of the joint p."""
    c = _add(p, front, r * 0.45)
    top, low = _add(c, (0, 1, 0), r * 0.9), _add(c, (0, -1, 0), r * 0.9)
    return H.chain(bone, tone, [low, c, top], [(r * 0.35, r * 0.3), (r, r * 0.8), (r * 0.35, r * 0.3)], sides=sides)


def mitten(bone, tone, wrist, tip, w, thumb=(0, 0, 1), curl=0.0):
    """An open mitten hand from the wrist to the fingertips, `w` half wide: narrow wrist, wide knuckles, tapered
    fingers (bent `curl` metres toward `thumb`) and a thumb wedge standing off the palm toward `thumb`."""
    d = _sub(tip, wrist)
    knuckle = _lerp(wrist, tip, 0.5)
    end = _add(tip, thumb, curl)
    out = H.chain(bone, tone, [wrist, knuckle, end], [(w * 0.72, w * 0.5), (w, w * 0.55), (w * 0.6, w * 0.3)], sides=6)
    base = _add(_lerp(wrist, tip, 0.22), thumb, w * 0.45)
    out.append(H.frustum(bone, tone, base, _add(_add(base, thumb, w * 0.75), d, 0.42), (w * 0.34, w * 0.34), (w * 0.16, w * 0.16), sides=4))
    return out


def fist(bone, tone, centre, haft, r, knuckles=(0, 0, 1)):
    """A fist closed on a haft that runs along `haft` through `centre`: a faceted block wider across the
    knuckles (which point `knuckles`), and a thumb wedge laid along the haft on the knuckle side."""
    haft = _unit(haft)
    side = _unit(_cross(haft, knuckles))
    a, b = _add(centre, side, -r * 0.95), _add(centre, side, r * 0.95)
    out = H.chain(bone, tone, [a, centre, b], [(r * 0.8, r * 0.85), (r * 1.05, r * 1.1), (r * 0.8, r * 0.85)], sides=6)
    k = _add(centre, knuckles, r * 0.95)
    out.append(H.frustum(bone, tone, _add(k, haft, -r * 0.7), _add(k, haft, r * 0.9), (r * 0.42, r * 0.36), (r * 0.26, r * 0.22), sides=4))
    return out
