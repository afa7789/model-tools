"""Which hand-made units carry a weapon THROUGH the body? Dry-runs unit scripts (no Blender: hand_unit is stubbed) and
measures, in the rest pose, how much of each long thin piece held on a forearm lies deep inside

- the trunk: a thick piece on the spine, pelvis, chest, hull, head or an upper arm ("trunk");
- the holding arm's own sleeve: a thick piece on a forearm, past the length a closed hand covers ("sleeve").

    python3 tools/blender/weapon_through.py <units dir> [id ...]      # exit code 1 when any unit is a suspect

Only the rest pose is read (the pose a role holds in idle and walk), and only weapons riding a forearm bone. A hit is a
suspect to look at on the sheet, not a verdict: a scabbard or a quiver crosses the trunk on purpose.
"""
import contextlib
import io
import math
import pathlib
import runpy
import sys
import types

LONG, THIN = 0.8, 0.2           # a haft, a barrel, a blade: at least LONG metres, no radius over THIN
DEEP = 0.7                      # share of a body piece's radii a point must be inside to count
SAMPLES = 41
SUSPECT = 0.2                   # metres inside the trunk from which a unit is listed
GRIP = 0.35                     # metres of a haft a closed hand and its cuff may cover
TRUNK = ("spine", "pelvis", "chest", "hull", "body", "torso", "arm.", "head")
SLEEVE = ("forearm",)
PIECES = []                     # (bone, tone, a, b, ra, rb) of the script being read


class Vector(tuple):
    """The little of mathutils.Vector the unit scripts use."""

    def __new__(cls, v=(0, 0, 0)):
        return tuple.__new__(cls, tuple(float(c) for c in v))

    def __add__(self, o):
        return Vector(a + b for a, b in zip(self, o))

    def __sub__(self, o):
        return Vector(a - b for a, b in zip(self, o))

    def __neg__(self):
        return Vector(-a for a in self)

    def __mul__(self, k):
        return Vector(a * k for a in self)

    __rmul__ = __mul__

    def __truediv__(self, k):
        return Vector(a / k for a in self)

    def lerp(self, o, t):
        return Vector(a + (b - a) * t for a, b in zip(self, o))

    def dot(self, o):
        return sum(a * b for a, b in zip(self, o))

    def cross(self, o):
        return Vector((self[1] * o[2] - self[2] * o[1], self[2] * o[0] - self[0] * o[2], self[0] * o[1] - self[1] * o[0]))

    def copy(self):
        return Vector(self)

    @property
    def length(self):
        return math.sqrt(sum(a * a for a in self))

    def normalized(self):
        return self / (self.length or 1)

    x = property(lambda self: self[0])
    y = property(lambda self: self[1])
    z = property(lambda self: self[2])


class _Piece(dict):
    """What a stubbed hand_unit call returns: takes item and attribute writes (obj["rounded"] = 1) and forgets them."""

    def __init__(self, name):
        super().__init__()
        self.name = name


class _Built(Exception):
    """Raised by the stubbed build(): the script's pieces are all in PIECES."""


def _frustum(bone, tone, a, b, ra, rb, sides=8):
    PIECES.append((bone, tone, Vector(a), Vector(b), tuple(ra), tuple(rb)))
    return _Piece(tone)


def _box(bone, tone, centre, size):
    x, y, z = centre
    half = (size[0] / 2, size[2] / 2)
    return _frustum(bone, tone, (x, y - size[1] / 2, z), (x, y + size[1] / 2, z), half, half, 4)


def _chain(bones, tone, points, radii, sides=6):
    names = [bones] * (len(points) - 1) if isinstance(bones, str) else list(bones)
    return [_frustum(names[i], tone, points[i], points[i + 1], radii[i], radii[i + 1], sides) for i in range(len(points) - 1)]


def _wheel(bone, tone, centre, radius, width, sides=12):
    x, y, z = centre
    return _frustum(bone, tone, (x - width / 2, y, z), (x + width / 2, y, z), (radius, radius), (radius, radius))


def _build(unit, family, palette, make, joints=None, **options):
    make()
    raise _Built(family)


def _stub():
    """hand_unit and mathutils as modules that only record the pieces."""
    maths = types.ModuleType("mathutils")
    maths.Vector = Vector
    sys.modules["mathutils"] = maths
    hand = types.ModuleType("hand_unit")
    for name, fn in (("frustum", _frustum), ("box", _box), ("chain", _chain), ("wheel", _wheel), ("build", _build),
                     ("panel", lambda bone, tone, points, thickness=0.03: _Piece(tone)), ("soft", lambda obj, weigh: obj),
                     ("rounded", lambda obj: obj), ("to_blender", lambda p: Vector((p[0], -p[2], p[1])))):
        setattr(hand, name, fn)
    hand.PIECES, hand.WEIGHTS = [], {}
    sys.modules["hand_unit"] = hand


def pieces(path):
    """(family, [(bone, tone, a, b, ra, rb)]) of a unit script, or (None, why) when the stub cannot run it."""
    PIECES.clear()
    for name in [k for k in sys.modules if k.startswith("hand_parts")]:     # the kits bind hand_unit at import
        del sys.modules[name]
    _stub()
    argv = sys.argv
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            sys.argv = [str(path)]
            runpy.run_path(str(path), run_name="__main__")
    except _Built as built:
        return str(built), list(PIECES)
    except BaseException as error:      # noqa: BLE001 - a script the stub cannot run is reported, not fatal
        return None, f"{type(error).__name__}: {error}"[:80]
    finally:
        sys.argv = argv
    return None, "the script never called hand_unit.build"


def inside(p, piece, k=DEEP):
    """Is p inside the piece's tapered elliptic prism shrunk to k of its radii?"""
    _, _, a, b, ra, rb = piece
    axis = b - a
    n = axis.length
    if n < 1e-6:
        return False
    d = axis / n
    t = (p - a).dot(d) / n
    if not 0.0 <= t <= 1.0:
        return False
    u = Vector((1, 0, 0)) - d * d[0]
    u = u.normalized() if u.length > 1e-4 else Vector((0, 1, 0))
    v = d.cross(u)
    rel = p - (a + axis * t)
    ru, rv = (ra[0] + (rb[0] - ra[0]) * t) * k, (ra[1] + (rb[1] - ra[1]) * t) * k
    return ru > 1e-6 and rv > 1e-6 and (rel.dot(u) / ru) ** 2 + (rel.dot(v) / rv) ** 2 < 1.0


def _thick(piece, least=0.12, most=0.2):
    """A body piece and not a strap or a blade: no radius under `least`, one of `most` or more."""
    return min(piece[4] + piece[5]) >= least and max(piece[4] + piece[5]) >= most


def _buried(piece, bodies):
    """Metres of a held piece's axis inside any of `bodies`."""
    _, _, a, b, _, _ = piece
    hits = sum(1 for i in range(SAMPLES) if any(inside(a.lerp(b, i / (SAMPLES - 1)), body) for body in bodies))
    return hits / SAMPLES * (b - a).length


def scan(parts):
    """{"trunk": (metres, what), "sleeve": (metres, what)}: the worst held piece against the trunk, and against the
    forearm that holds it (past GRIP metres, which a hand covers)."""
    trunk = [p for p in parts if p[0].startswith(TRUNK) and _thick(p)]
    worst = {"trunk": (0.0, ""), "sleeve": (0.0, "")}
    for part in parts:
        bone, tone, a, b, ra, rb = part
        length = (b - a).length
        if "forearm" not in bone or length < LONG or max(ra + rb) > THIN:
            continue
        what = f"{tone} on {bone}, {length:.2f} m long"
        sleeve = [p for p in parts if p is not part and p[0] == bone and p[0].startswith(SLEEVE) and _thick(p, 0.08, 0.11)]
        for kind, metres in (("trunk", _buried(part, trunk)), ("sleeve", max(_buried(part, sleeve) - GRIP, 0.0))):
            if metres > worst[kind][0]:
                worst[kind] = (metres, what)
    return worst


def report(root, ids):
    """(lines, number of suspects) over the unit scripts `ids` of folder `root`."""
    suspects, failed, clean = [], [], 0
    for unit in ids:
        family, parts = pieces(root / f"{unit}.py")
        if family is None:
            failed.append((unit, parts))
            continue
        hits = [(metres, kind, what) for kind, (metres, what) in scan(parts).items() if metres >= SUSPECT]
        suspects += [(metres, unit, family, kind, what) for metres, kind, what in hits]
        clean += not hits
    lines = [f"{unit:18s} {family:10s} {metres:.2f} m inside the {kind}: {what}"
             for metres, unit, family, kind, what in sorted(suspects, reverse=True)]
    lines.append(f"-- {len(ids)} scripts: {len({s[1] for s in suspects})} suspects, {clean} clean, {len(failed)} not checked")
    lines += [f"   not checked: {unit} {why}" for unit, why in failed]
    return lines, len(suspects)


def main(argv):
    root = pathlib.Path(argv[1])
    ids = argv[2:] or sorted(p.stem for p in root.glob("*.py") if not p.stem.startswith("_"))
    sys.path.insert(0, str(root.parent))
    lines, suspects = report(root, ids)
    print("\n".join(lines))
    return 1 if suspects else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
