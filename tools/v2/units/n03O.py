"""Drunken Brewmaster (n03O), v2 geometry: one skinned panda trunk, built joints, turned barrel, hat and kegs.

    UNIT_SCRIPT=tools/v2/units/n03O.py OUT_ID=n03O-v2 tools/blender/hand_review.sh n03O biped

Skeleton, joints, pose constants, hose bone and spell overlay are the original's (tools/blender/units/n03O.py). The hat
STAYS (user rule): cream cone, amber brim, tipped back so the white face shows from the match camera.
"""
import math
import pathlib
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "fur": 0x7A3F28, "fur_lt": 0x96553A, "fur_dk": 0x5A2E20, "paw": 0x3E2420, "white": 0xF2EEEA, "white_dk": 0xD8D2CC,
    "tan": 0xC9A262, "tan_lt": 0xDDBB7C, "tan_dk": 0x9A7A46, "can": 0x35B07E, "can_dk": 0x237A58, "can_lt": 0x7FE0B0,
    "hose": 0x2A2228, "patch": 0x6F7A48, "eye": 0x7FC4D4, "nose": 0x4A2A20,
    "hat": 0xF1E6BE, "hat_dk": 0xD9C894, "amber": 0xFF9A1C, "amber_dk": 0xD9741A, "hoop": 0xEFE6C8,
}
FUR = ("fur_lt", "fur", "fur_dk")
WOOD = ("tan_lt", "tan", "tan_dk")
CANT = ("can_lt", "can", "can_dk")

HIP, WAIST, NECK, TOP = 0.75, 1.3, 2.0, 2.72
KNEE, ANKLE, LEG_X = 0.4, 0.1, 0.31
RING = 0.62
KEG_Z = -0.95
SHOULDER = {"L": (0.7, 1.98, 0.03), "R": (-0.7, 1.98, 0.03)}
ELBOW = {"L": (0.95, 1.48, 0.3), "R": (-0.93, 1.52, 0.36)}
WRIST = {"L": (0.92, 1.04, 0.72), "R": (-0.62, 1.26, 0.8)}
FIST = {"L": (0.92, 0.76, 0.9), "R": (-0.5, 1.08, 0.98)}
CAN = (-0.42, 0.66, 1.12)       # centre of the jerrycan, hanging from the right fist

# the trunk: (height, half width, half depth front, back): a pear with the belly ahead and sloped shoulders
BODY = S.body([(0.6, 0.4, 0.34, 0.34), (0.8, 0.6, 0.54, 0.46), (1.1, 0.68, 0.68, 0.5), (1.4, 0.67, 0.64, 0.5),
               (1.75, 0.7, 0.5, 0.48), (1.98, 0.6, 0.42, 0.42), (2.12, 0.34, 0.3, 0.3)])
HAT_A = Vector((0, 2.41, 0.02))
HAT_D = Vector((0, math.cos(math.radians(18)), -math.sin(math.radians(18))))     # tipped back: the face shows


def trunk_weight(p):
    k = min(max((p[1] - 1.1) / 0.4, 0.0), 1.0)
    return {"pelvis": 1 - k, "spine": k}


def torso():
    for part in S.loft("spine", FUR, [BODY(t) for t in (0.6, 0.8, 1.1, 1.4, 1.75, 1.98, 2.12)], sides=12, **BODY.frame):
        H.soft(part, trunk_weight)
    # the white belly: an oval lens lying on the trunk's own surface
    pts = []
    for k, off in ((1.0, -0.06), (0.88, 0.045), (0.45, 0.05)):
        for i in range(10):
            a = 2 * math.pi * i / 10
            pts.append(S._at(BODY, 0.6 * k * math.cos(a), 1.36 + 0.46 * k * math.sin(a), 1, off))
    pts.append(S._at(BODY, 0, 1.36, 1, 0.05))
    H.soft(S.hull("spine", "white", pts), trunk_weight)
    S.belt("pelvis", "hose", BODY, 0.8, 0.94, lift=0.035)
    for deg in (0, 36, -36, 72, -72, 128, -128):
        a = math.radians(deg)
        x, z = 0.66 * math.sin(a), (0.6 if abs(deg) < 90 else 0.52) * math.cos(a)
        S.lathe("pelvis", WOOD, (x, 0.6, z), (x, 1.0, z), [(0.1, 0.0), (0.16, 0.18), (0.175, 0.5), (0.16, 0.82), (0.1, 1.0)], sides=7)


def head():
    skull = S.ball((0, 2.28, 0.14), (0.38, 0.3, 0.33), n=18) + [Vector((s * 0.36, 2.14, 0.26)) for s in (-1, 1)]
    S.hull("head", "white", skull)
    S.loft("head", "white_dk", [((0, 2.18, 0.34), 0.19, 0.13), ((0, 2.16, 0.54), 0.14, 0.1), ((0, 2.15, 0.6), 0.09, 0.06)],
           sides=6, side=S.X, front=S.Y)
    S.box("head", "nose", (0, 2.2, 0.6), (0.12, 0.09, 0.06), bevel=0.015)
    for s in (-1, 1):
        S.hull("head", "patch", S.ball((s * 0.17, 2.32, 0.41), (0.11, 0.085, 0.07), n=10))
        S.box("head", "eye", (s * 0.16, 2.32, 0.475), (0.09, 0.04, 0.03), bevel=0.008)
        S.hull("head", "fur", S.ball((s * 0.4, 2.4, 0.06), (0.11, 0.13, 0.09), n=10))          # ears under the brim
    a, b = HAT_A, HAT_A + HAT_D * 0.5
    S.lathe("head", "hat_dk", a, b, [(0.3, -0.06), (0.62, 0.0), (0.64, 0.08), (0.4, 0.12)], sides=10)
    S.lathe("head", "amber", a, b, [(0.3, 0.06), (0.645, 0.07), (0.62, 0.15), (0.46, 0.35), (0.3, 0.35)], sides=10)
    S.lathe("head", "hat", a, b, [(0.3, 0.28), (0.47, 0.3), (0.46, 0.36), (0.14, 0.84), (0.0, 0.86)], sides=10)
    S.lathe("head", "amber_dk", a, b, [(0.15, 0.8), (0.11, 0.94), (0.0, 1.12)], sides=6)


HOSE_A = (-0.2, 2.56, KEG_Z + 0.1)
HOSE_MID = (-0.78, 2.52, -0.04)
HOSE_B = (CAN[0], CAN[1] + 0.36, CAN[2] + 0.04)


def hose():
    """Mangueira continua em malha unica (curva de Bezier quadratica): peso suave de spine -> hose.mid -> forearm.R,
    para nunca quebrar em varetas soltas nos golpes."""
    p0, p1, p2 = (H.to_blender(p) for p in (HOSE_A, HOSE_MID, HOSE_B))
    n, sides, rad = 11, 6, 0.065
    bm = bmesh.new()
    rings, ring_t = [], []
    for i in range(n):
        t = i / (n - 1)
        c = p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t ** 2
        d = (p1 - p0) * (2 * (1 - t)) + (p2 - p1) * (2 * t)
        d = d.normalized()
        u = (Vector((1, 0, 0)) - d * d.x)
        u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
        v = d.cross(u)
        rings.append([bm.verts.new(p) for p in H._ring(c, u, v, (rad, rad), sides)])
        ring_t.append(t)
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(sides):
            j = (i + 1) % sides
            bm.faces.new((r0[i], r0[j], r1[j], r1[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = H._piece(bm, "spine", "hose")
    H.WEIGHTS[obj.name] = {
        i * sides + j: {"spine": (1 - t) ** 2, "hose.mid": 2 * t * (1 - t), "forearm.R": t ** 2}
        for i, t in enumerate(ring_t) for j in range(sides)
    }


def backpack():
    """The back barrel: turned staves, three broad pale hoops, a lit amber lid (the legendary's accent)."""
    z = KEG_Z
    a, b = (0, 0.98, z), (0, 2.5, z)
    S.lathe("spine", WOOD, a, b, [(0.3, 0.0), (0.38, 0.02), (0.47, 0.25), (0.5, 0.5), (0.47, 0.75), (0.38, 0.98), (0.3, 1.0)], sides=10)
    for t, r in ((0.1, 0.44), (0.5, 0.53), (0.9, 0.44)):
        S.lathe("spine", "hoop", a, b, [(r - 0.04, t - 0.06), (r, t - 0.045), (r, t + 0.045), (r - 0.04, t + 0.06)], sides=10)
    S.lathe("spine", "amber_dk", (0, 2.48, z), (0, 2.58, z), [(0.3, 0.0), (0.38, 0.2), (0.35, 1.0), (0.2, 1.0)], sides=10)
    S.lathe("spine", "amber", (0, 2.56, z), (0, 2.68, z), [(0.2, 0.0), (0.31, 0.1), (0.22, 1.0), (0.0, 1.0)], sides=10)
    S.box("spine", "hose", (0, 1.74, -0.52), (0.62, 0.5, 0.3), bevel=0.06)            # the saddle that carries it
    hose()


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = (x, HIP, 0), (x * 1.06, KNEE, 0.02), (x * 1.06, 0.12, 0)
    S.joint(f"thigh.{side}", "fur", hip, 0.3, 0.3, grow=1.0)
    S.limb(f"thigh.{side}", "fur", hip, knee, (0.3, 0.31), (0.25, 0.26), swell=1.06)
    S.joint(f"shin.{side}", "fur_dk", knee, 0.25, 0.25, grow=1.08)
    S.limb(f"shin.{side}", "paw", knee, ankle, (0.25, 0.26), (0.23, 0.24))
    foot = S.loft(f"foot.{side}", "paw", [((x * 1.06, 0.12, zz), w, up, 0.12) for zz, w, up in
                                         ((-0.24, 0.16, 0.08), (-0.14, 0.25, 0.16), (0.2, 0.27, 0.15), (0.4, 0.22, 0.07), (0.47, 0.13, 0.02))],
                  sides=8, side=S.X, front=S.Y, axis=S.Z)
    S.cut(foot, (0, 0.015, 0), (0, -1, 0))


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, fi = (Vector(d[side]) for d in (SHOULDER, ELBOW, WRIST, FIST))
    S.joint(up, FUR, sh + Vector((-s * 0.03, -0.05, 0)), 0.27, 0.27, grow=1.04)
    S.limb(up, "fur", sh, el, (0.26, 0.27), (0.22, 0.23), swell=1.08)
    S.joint(fore, "fur", el, 0.23, 0.23, grow=1.1)
    S.limb(fore, "fur", el, wr, (0.22, 0.23), (0.21, 0.22), swell=1.06)
    # the paw: the original's fist rings (the grip is measured on them) as one hull, with a knuckle ring between
    tip = fi + Vector((0, -0.14, 0.05))
    pts = []
    for a, b, ra, rb in ((wr, fi, (0.215, 0.224), (0.26, 0.269)), (fi, tip, (0.26, 0.269), (0.179, 0.188))):
        d = (S.K(b) - S.K(a)).normalized()
        u = (Vector((1, 0, 0)) - d * d.x).normalized()
        for c, r in ((S.K(a), ra), (S.K(b), rb)):
            pts += H._ring(c, u, d.cross(u), r, 6)
    pts = [Vector((q.x, q.z, -q.y)) for q in pts]
    S.hull(fore, "paw", pts + S.ring_points([(wr.lerp(fi, 0.55), 0.245)], sides=8, axis=fi - wr))


def jerrycan():
    """Green jerrycan ahead of the body, near the middle: chamfered tank, sloped shoulder, grab bar and spout."""
    b, (x, y, z) = "forearm.R", CAN
    S.box(b, "can_dk", (x, y - 0.42, z), (0.82, 0.05, 0.62), bevel=0)             # base plate: the original's far corners
    S.box(b, CANT, (x, y - 0.09, z), (0.78, 0.62, 0.58), bevel=0.07)
    S.box(b, "can_lt", (x, y + 0.215, z), (0.82, 0.05, 0.62), bevel=0)            # top rim: the original's top corners
    S.loft(b, "can_lt", [((x, y + 0.22, z), 0.4, 0.3), ((x, y + 0.36, z - 0.03), 0.27, 0.2)], shape="rect", axis=S.Y)
    S.profile(b, "can_dk", [(-0.24, 0.0), (-0.2, 0.2), (0.12, 0.2), (0.18, 0.0), (0.08, 0.0), (0.05, 0.1), (-0.13, 0.1), (-0.15, 0.0)],
              0.12, origin=(x, y + 0.3, z - 0.02), u=S.Z, v=S.Y)
    H.frustum(b, "can_lt", (x, y + 0.3, z + 0.2), (x, y + 0.5, z + 0.5), (0.1, 0.1), (0.07, 0.07), sides=6)   # spout, as measured
    S.joint(b, "can_lt", (x, y + 0.3, z + 0.2), 0.1, 0.1, grow=1.25, n=10)


def make():
    head()
    torso()
    backpack()
    for s, side in S.SIDES:
        arm(s, side)
        leg(s, side)
    jerrycan()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (SHOULDER[side], ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.04), (s * LEG_X, 0.06, 0.4))
    return out


HOSE_BONE = [("hose.mid", "spine", HOSE_MID, (HOSE_MID[0], HOSE_MID[1] + 0.2, HOSE_MID[2]))]


def hose_keys(arm):
    """Mantem o ponto medio da mangueira arqueado sobre o ombro direito entre o barril e o galao em todo quadro."""
    sp, fr, hm = arm.pose.bones["spine"], arm.pose.bones["forearm.R"], arm.pose.bones["hose.mid"]
    sp_rest, fr_rest, hm_rest = sp.bone.matrix_local, fr.bone.matrix_local, hm.bone.matrix_local
    a_loc = sp_rest.inverted() @ H.to_blender(HOSE_A)
    b_loc = fr_rest.inverted() @ H.to_blender(HOSE_B)
    m_in_sp = sp_rest.inverted() @ hm_rest.translation
    sp_r_inv = sp_rest.to_3x3().inverted()
    rel_r = sp_r_inv @ hm_rest.to_3x3()
    for act in bpy.data.actions:
        first, last = (int(round(f)) for f in act.frame_range)
        arm.animation_data.action = act
        H._drop_keys(act, {"hose.mid"})
        locs = []
        for f in range(first, last + 1):
            bpy.context.scene.frame_set(f)
            a, b = sp.matrix @ a_loc, fr.matrix @ b_loc
            sp_m = sp.matrix.to_3x3() @ sp_r_inv
            want = (a + b) * 0.5 + (sp_m @ Vector((0, 0, 1))) * 0.46 + (sp_m @ Vector((-1, 0, 0))) * 0.36
            cur = sp.matrix @ m_in_sp
            hm_m = sp.matrix.to_3x3() @ rel_r
            locs.append(hm_m.inverted() @ (want - cur))
        for f, loc in zip(range(first, last + 1), locs):
            hm.location = loc
            hm.keyframe_insert("location", frame=f)
    hm.location = (0, 0, 0)
    arm.animation_data.action = None


def _brew_cast(f, first, last, _hit):
    """Feitico de cerveja (spell): ergue bem alto o galao verde a frente-cima (inclinando o bico para despejar) e
    levanta o braco esquerdo dobrado para cima-fora, lendo claramente como conjuracao da camera de partida."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-16, -10, 0), "head": sc(-10, 8, 0),
        "arm.R": sc(-108, -14, -22), "forearm.R": sc(-30, 12, -10),
        "arm.L": sc(-92, 16, 36), "forearm.L": sc(-36, 0, 14),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_brew_cast, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})
    hose_keys(arm)


H.build("n03O", "biped", PALETTE, make, joints(), extras=HOSE_BONE, keyed=animate, own_arm=True, faced=True)
