"""Finishing pieces for the hand-made humanoids (models phase 3, races Nightelf / Naga / Nature / Northern):
mitten hands with a thumb, fists closed on a haft, boots with a toe wedge, limbs that swell and taper, elbow and
knee caps, belt pouches. Everything is hand_unit frusta: flat colour per piece, crisp facets, rigid on one bone.

    import hand_parts_p3b as P
    P.limb("arm.L", "sleeve", shoulder, elbow, (0.15, 0.17), (0.12, 0.13))
    P.cap("forearm.L", "pad", elbow, 0.14)
    P.mitten("forearm.L", "glove", wrist, tip, 0.11, thumb=(0, 0, 1))
    P.fist("forearm.R", "glove", grip_point, haft_direction, 0.1)
    P.boot("foot.L", "boot", "sole", x, ankle_y)
    P.shoulder("arm.L", "sleeve", joint, 0.3)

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


def boot(bone, tone, sole, x, ankle, z=0.0, w=0.17, length=0.44, cuff=None):
    """A boot under the ankle (x, ankle, z): heel block, instep wedge and an upturned toe wedge on a darker
    sole; `cuff` (a tone) adds a folded top above the ankle."""
    out = [H.frustum(bone, sole, (x, 0.0, z - 0.14), (x, 0.0, z + length), (w * 1.05, 0.045), (w * 0.8, 0.035), sides=4)]
    out.append(H.frustum(bone, tone, (x, 0.04, z - 0.03), (x, ankle + 0.05, z - 0.02), (w, w * 1.15), (w * 0.86, w * 0.95), sides=6))    # heel + ankle
    out += H.chain(bone, tone, [(x, 0.15, z + 0.08), (x, 0.11, z + length * 0.62), (x, 0.1, z + length)],
                   [(w * 0.95, 0.13), (w * 0.92, 0.09), (w * 0.6, 0.055)], sides=6)                     # instep, toe
    if cuff:
        out.append(H.frustum(bone.replace("foot", "shin"), cuff, (x, ankle + 0.02, z - 0.02), (x, ankle + 0.14, z - 0.02),
                             (w * 0.95, w * 1.05), (w * 1.12, w * 1.2), sides=6))
    return out


def pouch(bone, tone, flap, p, size=0.1, out=(0, 0, 1)):
    """A belt pouch at p with a lighter flap, standing `out` of the body."""
    c = _add(p, out, size * 0.5)
    return [H.frustum(bone, tone, _add(c, (0, -size, 0)), _add(c, (0, size * 0.6, 0)), (size * 0.8, size * 0.5), (size * 0.9, size * 0.6), sides=4),
            H.frustum(bone, flap, _add(c, (0, size * 0.1, 0)), _add(c, (0, size * 0.75, 0)), (size * 0.95, size * 0.66), (size * 0.85, size * 0.55), sides=4)]


def strap(bone, tone, a, b, w=0.05, t=0.03):
    """A flat strap from a to b (a bandolier, a sling): two of them across the chest read from the match camera."""
    return H.frustum(bone, tone, a, b, (w, t), (w, t), sides=4)


def shoulder(bone, tone, joint, r, sides=8):
    """A faceted ball centred on the arm bone's head (the shoulder joint), rigid on the arm: turning about its own
    centre it never leaves the trunk, so a rigid arm stretched all the way out keeps a piece overlapping the torso
    instead of opening a gap. `r` a little over the upper arm's girth."""
    x, y, z = joint
    rings = [(-r, 0.3), (-r * 0.6, 0.8), (0.0, 1.0), (r * 0.6, 0.8), (r, 0.3)]
    return H.chain(bone, tone, [(x, y + dy, z) for dy, _ in rings], [(r * k, r * k) for _, k in rings], sides=sides)
