"""Crusader (h03B, family mounted), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/h03B.py OUT_ID=h03B-v2 tools/blender/hand_review.sh h03B mounted

Same skeleton, pose constants, rider scale and build call as tools/blender/units/h03B.py. Construction: the horse's
trunk is one soft skin (deep chest, croup that falls to the dock), the neck a second one under a jagged mane drawn in
profile; the head is a skull skin with a dark muzzle under a faceted iron chamfron. A leg is a muscle on the pivot
(shoulder, or haunch and gaskin), a built knee / hock, a dark cannon, a fetlock and a flared hoof. The caparison is
one draped cloth with a scalloped wine hem and ONE dark cross that wraps the croup. The rider is one greatcoat skin
with a flared skirt, ochre pauldrons over modelled shoulders, a light steel helmet with a neck guard; the cleaver is a
blade drawn in profile (clipped tip, light edge) on a thick dark spine, on the original's line.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "horse": 0x9E7446, "horse_dk": 0x7E5A36, "mane": 0x2E2A2C, "mask": 0x4A4E57, "muzzle": 0x6B4A33,
    "eye": 0xC98B3C, "hoof": 0x35302F, "coat": 0x5E1D3A, "coat_dk": 0x47172E, "pad": 0xD9A030,
    "leather": 0x5E4330, "breech": 0x5A4231, "boot": 0x2B2625, "iron": 0x8A8C92,
    "skin": 0xD0906E, "helmet": 0xCDD3DD, "steel_dk": 0x4A4E57, "wood": 0x6B4A33,
    "cream": 0xEADCB6, "cream_dk": 0xB9A478, "cross": 0x3A2230, "blade": 0xB4BAC4, "bevel": 0xE2E6EC, "spine": 0x55595F, "hem": 0x6E3A48,
    "sock": 0x3E2C20, "mask_lt": 0x6A6E78,
    # v2: the lighter top planes of the horse, the coat and the pauldrons
    "horse_lt": 0xB68A58, "coat_lt": 0x742848, "pad_dk": 0xB07E22,
}
HORSE = ("horse_lt", "horse", "horse_dk")
COAT = ("coat_lt", "coat", "coat_dk")
PAD = ("pad", "pad", "pad_dk")
STEEL = ("helmet", "helmet", "iron")

BACK = 1.26                      # altura do dorso
HIND_Z, FORE_Z = -0.48, 0.5      # pernas
SEAT = (0.0, 1.25, 0.06)
# papel rider (idle_rider / walk_rider seguram os braços do cavaleiro no descanso): o braço direito é modelado NA POSE,
# arma erguida à frente; rider.arm.R / rider.forearm.R vão ao cotovelo e ao pulso por joints
ELBOW_R, HAND_R = (-0.57, 1.49, 0.0), (-0.52, 1.74, 0.3)
CROSS_Z = -0.4                   # a cruz da manta: uma faixa que passa por cima da garupa e desce os dois flancos

# the horse's trunk: sections along z, (z, half width, up from the axis, down from it)
TRUNK = S.body([(-0.8, 0.12, 0.1, 0.08), (-0.7, 0.22, 0.24, 0.2), (-0.5, 0.275, 0.275, 0.25), (-0.2, 0.285, 0.265, 0.27),
                (0.1, 0.29, 0.26, 0.3), (0.38, 0.28, 0.27, 0.31), (0.58, 0.23, 0.24, 0.27), (0.72, 0.13, 0.15, 0.17)],
               origin=(0, 0.97, 0), along=Z, side=X, front=Y)
# the rider's trunk: (height, half width, front, back)
CHEST = S.body([(1.25, 0.2, 0.15, 0.15), (1.4, 0.19, 0.15, 0.14), (1.56, 0.225, 0.175, 0.15), (1.71, 0.285, 0.18, 0.165),
                (1.78, 0.24, 0.15, 0.15), (1.84, 0.11, 0.1, 0.1)], origin=(0, 0, 0.06))


def parts(made):
    return made if isinstance(made, list) else [made]


def neck_w(p):
    """O pescoco acompanha o tronco na base e a cabeca no topo."""
    w = min(1.0, max(0.0, (p[2] - 0.5) / 0.42))
    return {"spine.2": 1 - w, "head": w}


def trunk_w(p):
    """Garupa em spine.1, peito em spine.2, misturados em volta da cernelha da sela."""
    w = min(1.0, max(0.0, (p[2] + 0.12) / 0.24))
    return {"spine.1": 1 - w, "spine.2": w}


def mir(p, s):
    return (s * p[0], p[1], p[2])


# the mount ---------------------------------------------------------------------------------------------------------
def mount():
    for part in parts(S.loft("spine.1", HORSE, [TRUNK(z) for z in (-0.8, -0.7, -0.5, -0.2, 0.1, 0.38, 0.58, 0.72)], sides=10,
                             **TRUNK.frame)):
        H.soft(part, trunk_w)
    # the neck: deep where it leaves the chest, fine at the poll (half width, throat, crest)
    neck = [((0, 0.96, 0.46), 0.21, 0.26, 0.24), ((0, 1.22, 0.72), 0.14, 0.17, 0.17), ((0, 1.45, 0.93), 0.1, 0.12, 0.115)]
    for part in parts(S.loft("spine.2", HORSE, neck, sides=8, side=X, front=Z)):
        H.soft(part, neck_w)
    # the mane: one crest drawn in profile (z, y), three big locks and a forelock
    mane = [(0.2, 1.2), (0.25, 1.3), (0.37, 1.33), (0.4, 1.27), (0.5, 1.42), (0.55, 1.36), (0.66, 1.54), (0.7, 1.47),
            (0.81, 1.64), (0.93, 1.66), (1.03, 1.58), (1.08, 1.47), (0.98, 1.5), (0.86, 1.45), (0.6, 1.27), (0.36, 1.1)]
    H.soft(S.profile("spine.2", "mane", mane, 0.13, u=Z, v=Y, bevel=0.02), neck_w)
    # the tail: a dock that lifts off the croup, then one hanging lock that swells and ends in a point
    S.loft("tail.1", "mane", [((0, 1.16, -0.6), 0.07, 0.08), ((0, 1.06, -0.76), 0.085, 0.09), ((0, 0.9, -0.8), 0.1, 0.1)], sides=6)
    S.loft("tail.2", "mane", [((0, 0.92, -0.8), 0.1, 0.1), ((0, 0.72, -0.87), 0.12, 0.11), ((0, 0.5, -0.87), 0.08, 0.08),
                              ((0, 0.36, -0.83), 0.0, 0.0)], sides=6)
    horse_head()
    caparison()
    for s, front, hind in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        fore_leg(s, front)
        hind_leg(s, hind)


def horse_head():
    """A skull skin from the poll to the lips (deep at the jaw), its end split off as the dark muzzle; the iron
    chamfron is one faceted plate from the poll over the brow and the cheeks to the nose, a tone lighter on top."""
    skull = S.loft("head", "horse", [((0, 1.53, 0.92), 0.1, 0.1, 0.12), ((0, 1.39, 1.04), 0.12, 0.11, 0.16),
                                     ((0, 1.2, 1.19), 0.08, 0.075, 0.09), ((0, 1.12, 1.26), 0.068, 0.06, 0.065)], sides=8, side=X, front=Z)
    S.split(skull, (0, 1.235, 1.165), (0, -0.77, 0.63), tone="muzzle")
    plate = [(0.0, 1.63, 1.01), (0.0, 1.5, 1.17), (0.0, 1.3, 1.3), (0.115, 1.58, 0.94), (0.155, 1.45, 1.03), (0.15, 1.35, 1.0),
             (0.14, 1.31, 1.09), (0.1, 1.22, 1.2), (0.06, 1.25, 1.28), (0.1, 1.52, 1.1)]
    S.hull("head", ("mask_lt", "mask", "mask"), [mir(p, s) for p in plate for s in ((-1, 1) if p[0] else (1,))])
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.15, 1.41, 1.05), (0.05, 0.075, 0.085), bevel=0.012)
        S.loft("head", "horse", [((s * 0.075, 1.52, 0.94), 0.05, 0.035), ((s * 0.09, 1.64, 0.91), 0.045, 0.03),
                                 ((s * 0.1, 1.76, 0.9), 0.0, 0.0)], sides=4, shape="point", side=X, front=Z)       # ear


def drape(z, hem, k=1.0, top=1.3):
    """A section of the caparison at z: an outline in metres (x, y), flared at the hem."""
    right = [(0.33 * k, hem), (0.39 * k, hem + 0.03), (0.35 * k, 1.08), (0.27 * k, top - 0.05), (0.11 * k, top)]
    return ((0, 0, z), right + [(-x, y) for x, y in reversed(right)])


def caparison():
    """One cloth draped over the croup: it falls to a scalloped hem (wine band), its rear closes round the dock. ONE
    cross per flank: the upright is a single band that wraps the croup, the arms lie on the flanks."""
    cloth = S.loft("spine.1", "cream", [drape(-0.86, 1.0, 0.5, 1.2), drape(-0.76, 0.8, 0.92, 1.29), drape(-0.58, 0.86),
                                         drape(-0.4, 0.74), drape(-0.22, 0.86), drape(-0.07, 0.78, 0.97), drape(-0.02, 0.9, 0.88, 1.28)],
                   axis=Z, side=X, front=Y)
    S.split(cloth, (0, 0.93, 0), (0, -1, 0), tone="hem")
    outer = [(0.42, 0.95), (0.385, 1.09), (0.3, 1.275), (0.12, 1.335)]
    inner = [(0.1, 1.24), (0.2, 1.2), (0.28, 1.05), (0.3, 0.95)]
    band = outer + [(-x, y) for x, y in reversed(outer)] + [(-x, y) for x, y in reversed(inner)] + inner
    S.profile("spine.1", "cross", band, 0.2, origin=(0, 0, CROSS_Z), u=X, v=Y)
    for s in (-1, 1):
        S.box("spine.1", "cross", (s * 0.365, 1.1, CROSS_Z), (0.52, 0.17, 0.1), bevel=0.015, axes=(Z, Y, X))
    # the saddle: a cantle behind the rider and a pommel the rein hand rests on
    S.hull("spine.2", "leather", [(x, y, z) for x in (-1, 1) for x, y, z in
                                  ((x * 0.22, 1.24, -0.32), (x * 0.2, 1.37, -0.3), (x * 0.1, 1.4, -0.31), (x * 0.2, 1.24, -0.14),
                                   (x * 0.14, 1.34, -0.18))])


def hoof(bone, x, z):
    S.loft(bone, "hoof", [((x, 0.15, z), 0.055, 0.06, 0.055), ((x, 0.1, z + 0.01), 0.065, 0.085, 0.06),
                          ((x, 0.0, z + 0.02), 0.08, 0.115, 0.075)], sides=6, axis=Y)


def cannon(bone, s, knee, z):
    """Knee or hock on the pivot, the dark cannon bone, the fetlock and the hoof."""
    x = s * 0.13
    S.joint(bone, "horse_dk", knee, 0.07, 0.08, grow=1.15, squash=1.25, n=12)
    S.limb(bone, "sock", knee, (x, 0.17, z), (0.06, 0.07), (0.05, 0.055), sides=6, side=X, front=Z)
    S.joint(bone, "sock", (x, 0.18, z - 0.01), 0.065, 0.07, grow=1.1, n=10)
    hoof(bone, x, z)


def fore_leg(s, tag):
    """Shoulder muscle from the withers side over the pivot, narrowing down the forearm into the knee."""
    knee = (s * 0.13, 0.55, FORE_Z + 0.015)
    S.loft(f"{tag}.upper", ("horse", "horse", "horse_dk"),
           [((s * 0.2, 1.15, FORE_Z - 0.08), 0.07, 0.13), ((s * 0.215, 0.98, FORE_Z - 0.01), 0.11, 0.18),
            ((s * 0.16, 0.76, FORE_Z + 0.02), 0.09, 0.12), (knee, 0.065, 0.075)], sides=8, side=X, front=Z)
    cannon(f"{tag}.lower", s, knee, FORE_Z)


def hind_leg(s, tag):
    """Haunch on the pivot, the stifle forward of it, the gaskin sloping back into the hock."""
    hock = (s * 0.13, 0.55, HIND_Z - 0.045)
    S.loft(f"{tag}.upper", ("horse", "horse", "horse_dk"),
           [((s * 0.17, 1.17, HIND_Z - 0.06), 0.08, 0.17), ((s * 0.2, 1.0, HIND_Z), 0.13, 0.25),
            ((s * 0.18, 0.8, HIND_Z + 0.1), 0.105, 0.17), (hock, 0.065, 0.085)], sides=8, side=X, front=Z)
    cannon(f"{tag}.lower", s, hock, HIND_Z)
    S.hull(f"{tag}.lower", "horse_dk", [(hock[0] + o * 0.035, y, z) for o in (-1, 1) for y, z in
                                         ((0.66, HIND_Z - 0.1), (0.57, HIND_Z - 0.15), (0.46, HIND_Z - 0.09), (0.55, HIND_Z - 0.02))])   # point of the hock


# the rider ---------------------------------------------------------------------------------------------------------
def rider_body():
    """One greatcoat skin from the saddle to the collar, belt, bandolier, tall collar; the skirt flares over the
    saddle and the horse's flanks, longer behind, with a leather hem."""
    b = "rider.spine"
    S.loft(b, COAT, [CHEST(y) for y in (1.25, 1.4, 1.56, 1.71, 1.78, 1.84)], sides=10, **CHEST.frame)
    S.belt(b, "leather", CHEST, 1.36, 1.46, lift=0.022, sides=10)
    S.box(b, "pad", (0, 1.41, 0.225), (0.1, 0.09, 0.05), bevel=0.012)                                # buckle
    for face in (1, -1):
        S.band(b, "leather", CHEST, [(0.17, 1.73), (0.0, 1.6), (-0.15, 1.47)], 0.075, face=face, lift=0.022, sink=0.04)
    S.loft(b, "coat_dk", [((0, 1.76, 0.06), 0.15, 0.12, 0.14), ((0, 1.8, 0.055), 0.15, 0.11, 0.15), ((0, 1.845, 0.045), 0.165, 0.1, 0.17),
                          ((0, 1.83, 0.05), 0.1, 0.06, 0.1)], sides=8, axis=Y)                       # collar, open at the top
    skirt = S.loft("spine.2", "coat", [((0, 1.36, 0.06), 0.2, 0.16, 0.15), ((0, 1.22, 0.04), 0.3, 0.2, 0.24),
                                       ((0, 0.98, 0.0), 0.38, 0.25, 0.33), ((0, 0.92, 0.0), 0.36, 0.23, 0.31)], sides=10, axis=Y)
    S.split(skirt, (0, 1.04, 0), (0, -1, 0), tone="coat_dk")


def rider_head():
    """Wedge face, a big beard and hair to the nape in one dark tone, steel helmet with a flared brim and neck guard."""
    b = "rider.head"
    S.loft(b, "skin", [((0, 1.76, 0.07), 0.07, 0.08), ((0, 1.84, 0.075), 0.105, 0.115), ((0, 1.95, 0.07), 0.11, 0.115)], sides=8, axis=Y)
    S.hull(b, "mane", [(x, y, z) for x in (-1, 1) for x, y, z in
                       ((x * 0.1, 1.83, 0.12), (x * 0.085, 1.78, 0.19), (x * 0.035, 1.67, 0.215), (x * 0.05, 1.82, 0.215), (x * 0.07, 1.74, 0.1))])   # beard
    S.loft(b, "mane", [((0, 1.94, -0.02), 0.12, 0.06, 0.07), ((0, 1.84, -0.04), 0.125, 0.06, 0.08), ((0, 1.74, -0.05), 0.09, 0.04, 0.05)],
           sides=6, axis=Y)                                                                           # hair on the nape
    S.loft(b, "iron", [((0, 1.8, -0.1), 0.15, 0.03, 0.08), ((0, 1.86, -0.09), 0.19, 0.04, 0.12), ((0, 1.93, -0.04), 0.19, 0.06, 0.14)],
           sides=6, axis=Y)                                                                           # neck guard
    S.loft(b, STEEL, [((0, 1.9, 0.05), 0.2, 0.2, 0.22), ((0, 1.925, 0.05), 0.225, 0.235, 0.245), ((0, 1.955, 0.055), 0.18, 0.19, 0.195),
                      ((0, 2.03, 0.055), 0.16, 0.165, 0.17), ((0, 2.075, 0.055), 0.1, 0.105, 0.105), ((0, 2.09, 0.055), 0.0, 0.0, 0.0)],
           sides=10, axis=Y)


def pauldron(s):
    pts = [(0.13, 1.85, 0.06), (0.14, 1.8, 0.2), (0.14, 1.8, -0.08), (0.31, 1.84, 0.06), (0.33, 1.78, 0.23), (0.33, 1.78, -0.11),
           (0.43, 1.7, 0.06), (0.43, 1.62, 0.2), (0.43, 1.62, -0.08), (0.4, 1.57, 0.06), (0.28, 1.68, 0.22), (0.28, 1.68, -0.1)]
    S.hull("rider.spine", PAD, [mir(p, s) for p in pts])


def rider_arms():
    """Thick coat arms out of the ochre pauldrons, a built elbow, a leather gauntlet and a fist: the right raised
    with the cleaver, the left low on the pommel with the reins."""
    for s in (-1, 1):
        pauldron(s)
    sh, hand = Vector((-0.28, 1.7, 0.06)), Vector(HAND_R)
    S.limb("rider.arm.R", "coat", sh, ELBOW_R, 0.115, 0.095, sides=6)
    S.joint("rider.forearm.R", "coat_dk", ELBOW_R, 0.095, 0.095, grow=1.12, n=10)
    S.limb("rider.forearm.R", "coat", ELBOW_R, hand.lerp(Vector(ELBOW_R), 0.3), 0.095, 0.085, sides=6)
    S.limb("rider.forearm.R", "leather", hand.lerp(Vector(ELBOW_R), 0.34), hand, 0.095, 0.085, sides=6)                # gauntlet
    S.joint("rider.forearm.R", "skin", (-0.52, 1.755, 0.33), 0.08, 0.08, grow=1.1, n=10)                                # fist round the grip
    sh, el, wrist = (0.28, 1.7, 0.06), (0.36, 1.33, 0.06), Vector((0.22, 1.395, 0.29))
    S.limb("rider.arm.L", "coat", sh, el, 0.115, 0.095, sides=6)
    S.joint("rider.forearm.L", "coat_dk", el, 0.095, 0.095, grow=1.12, n=10)
    S.limb("rider.forearm.L", "coat", el, wrist.lerp(Vector(el), 0.35), 0.095, 0.085, sides=6)
    S.limb("rider.forearm.L", "leather", wrist.lerp(Vector(el), 0.4), wrist, 0.095, 0.085, sides=6)
    S.joint("rider.forearm.L", "skin", (0.185, 1.4, 0.35), 0.075, 0.075, grow=1.1, n=10)


def rider_legs():
    """Astride: thigh down the flank, a built knee, a tall dark boot with a toe."""
    for s in (-1, 1):
        hip, knee, ank = (s * 0.17, 1.25, 0.0), (s * 0.285, 1.02, 0.22), (s * 0.3, 0.72, 0.08)
        S.limb("spine.2", "breech", hip, knee, (0.1, 0.12), (0.085, 0.095), swell=1.08, sides=6)
        S.joint("spine.2", "breech", knee, 0.09, 0.095, grow=1.12, n=10)
        S.limb("spine.2", "boot", knee, ank, (0.09, 0.1), (0.06, 0.065), swell=1.1, sides=6)
        S.joint("spine.2", "leather", (knee[0], knee[1] - 0.05, knee[2] - 0.02), 0.095, 0.1, grow=1.1, axis=(0, 1, -0.45), squash=0.45, n=10)   # boot cuff
        S.loft("spine.2", "boot", [((ank[0], 0.69, 0.0), 0.06, 0.05), ((ank[0], 0.685, 0.1), 0.075, 0.065, 0.055),
                                   ((ank[0], 0.665, 0.2), 0.07, 0.045, 0.035), ((ank[0], 0.655, 0.27), 0.04, 0.02, 0.02)],
               sides=6, side=X, front=Y)


def cleaver():
    """The cleaver on the original's line (handle, guard, back along p0 -> p1, face almost lying flat): a blade drawn
    in profile with a clipped tip and a heel notch, its edge split off in the light tone, a thick dark spine."""
    b = "rider.forearm.R"
    p0, p1, wide = Vector((-0.5, 1.8, 0.44)), Vector((-0.47, 2.02, 1.24)), Vector((-0.46, -0.13, 0.03))
    run, across = (p1 - p0).normalized(), wide.normalized()
    length, width = (p1 - p0).length, wide.length
    S.limb(b, "wood", (-0.538, 1.63, 0.12), p0, 0.045, 0.05, sides=6)
    S.loft(b, "spine", [(p0 - run * 0.06, 0.085, 0.085), (p0 + run * 0.03, 0.075, 0.075)], sides=4, shape="rect")       # guard
    edge = width * 0.7           # the light edge starts here
    face = [(0.0, -0.02), (length + 0.02, -0.02), (length + 0.05, 0.1), (length - 0.003, edge), (0.073, edge), (0.04, width * 0.6),
            (0.0, width * 0.25)]
    bevel = [(0.073, edge), (length - 0.003, edge), (length - 0.02, width * 0.86), (length - 0.14, width), (0.16, width * 0.96)]
    S.profile(b, "blade", face, 0.085, origin=p0, u=run, v=across)
    S.profile(b, "bevel", bevel, 0.06, origin=p0, u=run, v=across)
    S.loft(b, "spine", [(p0 - run * 0.02, 0.06, 0.075), (p0.lerp(p1, 0.6), 0.055, 0.07), (p1 + run * 0.03, 0.045, 0.055)],
           sides=4, shape="rect", side=across)                                                         # thick back


def make():
    mount()
    with H.riding():
        rider_body()
        rider_head()
        rider_arms()
        rider_legs()
        with H.held():
            cleaver()


def joints():
    out = {"head": ((0, 1.3, 0.7), (0, 1.4, 1.1)),
           "tail.1": ((0, 1.16, -0.6), (0, 0.9, -0.8)), "tail.2": ((0, 0.9, -0.8), (0, 0.5, -0.86)),
           "rider.spine": (SEAT, (0, 1.74, 0.06)), "rider.head": ((0, 1.74, 0.06), (0, 2.08, 0.06))}
    for s, side, f, h in ((1, "L", "leg1", "leg3"), (-1, "R", "leg2", "leg4")):
        for tag, z in ((f, FORE_Z), (h, HIND_Z)):
            out[f"{tag}.upper"] = ((s * 0.17, 1.0, z), (s * 0.13, 0.55, z))
            out[f"{tag}.lower"] = ((s * 0.13, 0.55, z), (s * 0.13, 0.06, z))
        out[f"rider.arm.{side}"] = ((s * 0.27, 1.7, 0.06), (s * 0.34, 1.33, 0.06))
        out[f"rider.forearm.{side}"] = ((s * 0.34, 1.33, 0.06), (s * 0.34, 1.08, 0.06))
    out["rider.arm.R"] = ((-0.27, 1.7, 0.06), ELBOW_R)
    out["rider.forearm.R"] = (ELBOW_R, HAND_R)
    return out


# playtest alpha-19 ("humanoide muito pequeno" na montaria): o cavaleiro cresce 1.3x em volta do assento, a montaria não
RIDER_K = 1.3
# a pegada medida (anim_refresh.grips) pega o canto do FIO do cutelo largo, não a ponta do dorso: o golpe saía de lado
H.build("h03B", "mounted", PALETTE, make, joints(), rider=RIDER_K, hand="R:-0.08,0.75,0.18")
