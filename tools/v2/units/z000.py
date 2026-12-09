"""Quill Demon (z000), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/z000.py OUT_ID=z000-v2 tools/blender/hand_review.sh z000 quadruped

A low armoured demon beast of shaped masses: the trunk is one skin per spine bone on a beast section (ridged back,
magenta flank, dark belly by facet), roofed by four large crimson chevron plates that overlap like tiles; the two
giant horns are a magenta stem on a shoulder boss and one cream scythe swept forward over the head out of a socket;
the quill fan is two flank fans of three broad bone blades and one crest blade, rooted in a boss, all on the `quills`
bone (the volley flares it); the head is a wedge skull with a brow ridge, a magenta snout, a jaw, two fangs and
slanted eyes under the brow; a leg is a shoulder or haunch mass on the pivot, a knee, a shin and a clawed paw.
Kin of the Satyr (n00A): the same cream bone horns, dark plum under-tone and single orange accent.
Skeleton, joints, extras and the keyed quill flare are the original's (tools/blender/units/z000.py), unchanged.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "crimson": 0x98142F, "crimson_lt": 0xB61A38, "wine": 0x6E1030, "pink": 0xB0197A, "pink_lt": 0xC4208F,
    "pink_dk": 0x86145E, "dark": 0x3E1A38, "cream": 0xF2D2B0, "cream_dk": 0xE2BE9A, "cream_sh": 0xCFA886,
    "eye": 0xFF8A20, "claw": 0xEADFC4,
}
PLATE = ("crimson_lt", "crimson", "wine")           # top / side / under
HIDE = ("crimson", "pink", "dark")
FLESH = ("pink_lt", "pink", "pink_dk")
BONE = ("cream", "cream_dk", "cream_sh")

# juntas (x, y, z) do ombro/quadril, joelho e tornozelo
FRONT = ((0.3, 0.7, 0.38), (0.33, 0.36, 0.3), (0.34, 0.1, 0.45))
HIND = ((0.3, 0.66, -0.32), (0.34, 0.34, -0.5), (0.3, 0.1, -0.4))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))

# the trunk along z: (z, half width, depth up, depth down) about y = 0.68
TRUNK = S.body([(-0.68, 0.1, 0.02, 0.12), (-0.5, 0.25, 0.16, 0.2), (-0.3, 0.32, 0.23, 0.25), (0.0, 0.37, 0.28, 0.28),
                (0.3, 0.38, 0.3, 0.3), (0.5, 0.31, 0.27, 0.25), (0.64, 0.22, 0.2, 0.18)],
               origin=(0, 0.68, 0), along=Z, side=X, front=Y)
# a beast's section: a ridged back, the widest point above the middle, the flank falling to a keel
BEAST = [(1, 0.05), (0.86, 0.55), (0.5, 0.9), (0.16, 1), (-0.16, 1), (-0.5, 0.9), (-0.86, 0.55), (-1, 0.05), (-0.9, -0.45),
         (-0.55, -0.85), (-0.2, -1), (0.2, -1), (0.55, -0.85), (0.9, -0.45)]


def mir(p, s):
    return (s * p[0], p[1], p[2])


def ring(z, top, bot, w, crown=0.5, keel=0.5):
    """Ten points of a head section at z for a hull: narrow crown, widest above the middle, a keel."""
    h = top - bot
    prof = ((crown, top), (0.88, top - 0.2 * h), (1.0, top - 0.5 * h), (0.84, bot + 0.18 * h), (keel, bot))
    return [(s * w * k, y, z) for k, y in prof for s in (-1, 1)]


def chevron(bone, z0, length, lift):
    """One armour plate on the back: its front edge low on the hide, its rear edge a raised V that trails over the
    next plate (roof tiles). The rim points stand on the trunk's own surface."""
    pts = []
    for frac, z, off in ((0.8, z0, 0.03), (0.0, z0 + 0.05, 0.05), (0.86, z0 - 0.55 * length, 0.07),
                         (0.5, z0 - 0.85 * length, 0.8 * lift), (0.0, z0 - length, lift)):
        for s in ((-1, 1) if frac else (1,)):
            p, n = S.on(TRUNK, s * frac * TRUNK(z)[1], z)
            pts += [p + n * off, p - n * 0.07]
    S.hull(bone, PLATE, pts)


def trunk():
    kw = {"outline": BEAST, **TRUNK.frame}
    S.tritone(S.loft("spine.1", "pink", [TRUNK(z) for z in (-0.68, -0.5, -0.3, -0.12)] + [TRUNK(0.03, -0.02)], **kw), HIDE)
    S.tritone(S.loft("spine.2", "pink", [TRUNK(z) for z in (-0.05, 0.1, 0.3, 0.5, 0.64)], **kw), HIDE)
    chevron("spine.2", 0.56, 0.34, 0.13)
    chevron("spine.2", 0.28, 0.32, 0.15)
    chevron("spine.1", -0.02, 0.3, 0.14)
    chevron("spine.1", -0.3, 0.3, 0.11)


def quill(root, tip, w):
    """One broad bone blade, flat side up, bowed a little: a diamond section that ends in a point."""
    a, b = Vector(root), Vector(tip)
    mid = a.lerp(b, 0.45) + Vector((0, 0.05, 0))
    S.loft("quills", ("cream", "cream", "cream_dk"), [(a, w, w * 0.6), (mid, w * 0.9, w * 0.5), (b, 0.0)], sides=4, shape="point", side=X, front=Y)


def quills():
    """The fan on its own bone: three broad blades on each flank, opening back and out, and one crest blade; rooted
    in a wine boss on the loin. Envelope as the original's (tips under the horn tops, short of the tail tip)."""
    S.hull("quills", ("wine", "wine", "pink_dk"), S.ball((0, 0.86, -0.12), (0.24, 0.1, 0.22), n=14))
    for s in (-1, 1):
        for z, tx, ty in ((0.0, 0.3, 1.52), (-0.12, 0.44, 1.4), (-0.24, 0.54, 1.22)):
            quill((s * 0.15, 0.86, z), (s * tx, ty, z - 0.8), 0.1)
    quill((0, 0.9, -0.02), (0, 1.58, -0.84), 0.11)


def horns(s):
    """A magenta stem up from a boss on the shoulder, a socket at its top, and one cream scythe arching forward and
    out over the head, its tip above and ahead of the snout."""
    stem = [(s * 0.2, 0.9, 0.32), (s * 0.4, 1.35, 0.32), (s * 0.56, 1.76, 0.3)]
    S.hull("spine.2", PLATE, S.ball(stem[0], (0.17, 0.15, 0.17), n=12))
    S.sweep("spine.2", FLESH, [(stem[0], 0.13, 0.14), (stem[1], 0.105, 0.115), (stem[2], 0.085, 0.09)], side=X, sides=6)
    S.joint("spine.2", "pink_dk", stem[2], 0.1, 0.1, grow=1.25, n=12)
    blade = [((s * 0.56, 1.76, 0.3), 0.09, 0.1, 0.09), ((s * 0.68, 1.89, 0.52), 0.12, 0.11, 0.12),
             ((s * 0.82, 1.89, 0.8), 0.115, 0.11, 0.12), ((s * 0.92, 1.77, 1.02), 0.09, 0.1, 0.09),
             ((s * 0.97, 1.56, 1.15), 0.055, 0.07, 0.06), ((s * 0.98, 1.36, 1.2), 0.0)]
    S.sweep("spine.2", BONE, blade, side=X, sides=6)


def head():
    S.hull("head", PLATE, ring(0.48, 1.04, 0.56, 0.25) + ring(0.72, 1.0, 0.56, 0.28, crown=0.55) + ring(0.92, 0.87, 0.6, 0.2, crown=0.6))
    S.hull("head", FLESH, ring(0.84, 0.86, 0.62, 0.19, crown=0.6, keel=0.7) + ring(1.08, 0.76, 0.6, 0.15, crown=0.6, keel=0.8)
           + ring(1.17, 0.7, 0.6, 0.1, crown=0.6, keel=0.8))                                        # snout
    S.hull("head", "dark", [(-0.08, 0.72, 1.14), (0.08, 0.72, 1.14), (-0.08, 0.62, 1.14), (0.08, 0.62, 1.14),
                            (-0.05, 0.7, 1.2), (0.05, 0.7, 1.2), (0, 0.62, 1.19)])                 # nose
    S.hull("head", ("pink_dk", "pink_dk", "dark"), [(-0.21, 0.62, 0.56), (0.21, 0.62, 0.56), (-0.17, 0.48, 0.62), (0.17, 0.48, 0.62),
                                                    (-0.13, 0.62, 1.1), (0.13, 0.62, 1.1), (-0.09, 0.53, 1.1), (0.09, 0.53, 1.1),
                                                    (0, 0.45, 0.85)])                               # lower jaw
    S.hull("head", PLATE, [(-0.1, 0.98, 0.5), (0.1, 0.98, 0.5), (-0.07, 0.96, 0.82), (0.07, 0.96, 0.82), (0, 1.14, 0.5), (0, 1.04, 0.76)])  # crest
    for s in (-1, 1):
        # brow ridge overhanging the eye, the eye a slanted wedge under it
        S.hull("head", PLATE, [(s * 0.3, 0.92, 0.74), (s * 0.27, 0.98, 0.86), (s * 0.04, 0.99, 0.9), (s * 0.27, 0.91, 0.9),
                               (s * 0.04, 0.93, 0.94), (s * 0.04, 0.99, 0.76)])
        S.hull("head", "eye", [(s * 0.09, 0.89, 0.99), (s * 0.28, 0.93, 0.87), (s * 0.27, 0.83, 0.9), (s * 0.11, 0.82, 1.0),
                               (s * 0.16, 0.86, 0.84)])
        S.loft("head", BONE, [((s * 0.16, 0.66, 1.0), 0.065), ((s * 0.2, 0.5, 1.06), 0.05), ((s * 0.21, 0.36, 1.09), 0.0)], sides=5)   # fang, down outside the jaw
        S.loft("head", ("crimson", "wine", "wine"), [((s * 0.17, 0.94, 0.62), 0.1), ((s * 0.25, 1.18, 0.54), 0.065),
                                                     ((s * 0.23, 1.38, 0.5), 0.0)], sides=5)      # short horn


def tail():
    S.loft("tail.1", FLESH, [((0, 0.64, -0.46), 0.15, 0.13), ((0, 0.58, -0.97), 0.08, 0.075)], sides=6)
    S.loft("tail.2", FLESH, [((0, 0.58, -0.93), 0.08, 0.075), ((0, 0.56, -1.25), 0.05, 0.045), ((0, 0.56, -1.5), 0.0)], sides=6)


def paw(bone, s, p):
    """A dark pad and three thick claws forward, merged at their roots."""
    x, _, z = p
    x *= s
    S.hull(bone, ("pink_dk", "dark", "dark"), [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                                               ((0.11, 0.0, -0.12), (0.09, 0.2, -0.07), (0.17, 0.0, 0.1), (0.13, 0.15, 0.08), (0.1, 0.22, 0.03))])
    for t in (-1, 0, 1):
        cx = x + t * 0.1
        S.hull(bone, "claw", [(cx - 0.05, 0.0, z + 0.06), (cx + 0.05, 0.0, z + 0.06), (cx - 0.035, 0.09, z + 0.05), (cx + 0.035, 0.09, z + 0.05),
                              (x + t * 0.13, 0.07, z + 0.17), (x + t * 0.15, 0.0, z + 0.25 - abs(t) * 0.03)])


SHOULDER = [(0.24, 0.96, 0.44), (0.24, 0.94, 0.24), (0.44, 0.84, 0.5), (0.5, 0.7, 0.38), (0.44, 0.82, 0.22), (0.46, 0.56, 0.5),
            (0.46, 0.54, 0.2), (0.2, 0.56, 0.48), (0.2, 0.56, 0.22), (0.44, 0.32, 0.4), (0.44, 0.32, 0.22), (0.22, 0.32, 0.4),
            (0.22, 0.32, 0.22), (0.33, 0.27, 0.3)]
SHOULDER_PLATE = [(0.3, 1.0, 0.34), (0.47, 0.9, 0.47), (0.47, 0.88, 0.23), (0.55, 0.74, 0.2), (0.51, 0.54, 0.3), (0.51, 0.54, 0.42),
                  (0.55, 0.76, 0.53), (0.36, 0.7, 0.36), (0.3, 0.9, 0.5), (0.3, 0.88, 0.2)]
HAUNCH = [(0.22, 0.92, -0.3), (0.24, 0.9, -0.12), (0.46, 0.82, -0.4), (0.51, 0.7, -0.28), (0.45, 0.8, -0.14), (0.38, 0.74, -0.58),
          (0.48, 0.5, -0.6), (0.46, 0.52, -0.2), (0.2, 0.52, -0.2), (0.46, 0.3, -0.42), (0.22, 0.3, -0.42), (0.44, 0.26, -0.6),
          (0.24, 0.26, -0.6), (0.34, 0.3, -0.65), (0.2, 0.66, -0.54)]


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    front = geo is FRONT
    S.hull(up, FLESH if front else PLATE, [mir(p, s) for p in (SHOULDER if front else HAUNCH)])
    if front:
        S.hull(up, PLATE, [mir(p, s) for p in SHOULDER_PLATE])
    S.joint(lo, "pink_dk" if front else "dark", knee, 0.12, 0.12, grow=1.15, n=12)
    S.limb(lo, FLESH if front else ("pink_dk", "dark", "dark"), knee, (ank[0], 0.16, ank[2]), (0.12, 0.13), (0.095, 0.1), swell=1.1)
    paw(lo, s, geo[2])


def make():
    trunk()
    quills()
    head()
    tail()
    for s in (-1, 1):
        horns(s)
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.65, -0.55), (0, 0.7, 0.0)), "spine.2": ((0, 0.7, 0.0), (0, 0.8, 0.55)),
        "head": ((0, 0.8, 0.55), (0, 0.7, 1.15)),
        "tail.1": ((0, 0.6, -0.5), (0, 0.58, -0.95)), "tail.2": ((0, 0.58, -0.95), (0, 0.56, -1.5)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


# o osso do leque: da raiz no lombo ao longo do espinho do meio
EXTRAS = [("quills", "spine.1", (0, 0.88, -0.05), (0, 1.5, -0.85))]
# o leque no ataque, por quadro a partir do contato: deita para trás ao juntar, levanta para cima e PARA A FRENTE na
# soltura (graus, o topo tomba para a frente), segura, volta. Os espinhos apontavam para cima e para trás.
FLARE = [(-12, 0), (-4, -14), (-1, 40), (0, 82), (5, 78), (10, 30), (14, 0)]


def keyed(arm):
    """O leque de espinhos: chaveado no ataque (FLARE em volta do contato) e parado em todo outro clipe."""
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    for act in bpy.data.actions:
        first, last = (round(v) for v in act.frame_range)
        if act.name.startswith("attack"):
            c = int(act["contact"])
            track = {}
            for d, p in FLARE:      # a clip too short for a key puts it on the end: the later key wins
                track[max(first, min(last, c + d))] = (p,)
            track = sorted(track.items())
            frames = {f: {"quills": K.basis(rest["quills"], K.ease(track, f))} for f in range(first, last + 1)}
        else:
            frames = {f: {"quills": K.basis(rest["quills"], ())} for f in (first, last)}
        K.key(arm, act, frames)
    arm.animation_data.action = None
    print(f"Z000 quills: flare {max(p for _, p in FLARE)} deg at the contact", flush=True)


H.build("z000", "quadruped", PALETTE, make, joints(), extras=EXTRAS, keyed=keyed)
