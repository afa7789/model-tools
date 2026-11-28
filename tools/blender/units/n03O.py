"""Drunken Brewmaster (n03O): medido em artifacts/model-sheets/refs/n03O/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n03O.py -- <out.glb>

Lendária, papel brute (idle_brute / walk_brute). O chapéu FICA (decisão do usuário): separa-se das irmãs de palha pelo
chapéu creme de faixa âmbar, pelo barril 1,4x de aros claros com tampa âmbar e pelo galão verde 1,3x à frente.
"""
import math
import pathlib
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # cores lidas da prancha; preto chapado virou carvão
    "fur": 0x7A3F28, "fur_lt": 0x96553A, "fur_dk": 0x3E2420, "white": 0xF2EEEA, "white_dk": 0xD8D2CC,
    "tan": 0xC9A262, "tan_dk": 0x9A7A46, "can": 0x35B07E, "can_dk": 0x237A58, "can_lt": 0x7FE0B0, "hose": 0x2A2228,
    "patch": 0x6F7A48, "eye": 0x7FC4D4, "nose": 0x4A2A20,
    "hat": 0xF1E6BE, "hat_dk": 0xD9C894, "amber": 0xFF9A1C, "amber_dk": 0xD9741A, "hoop": 0xEFE6C8,
}

HIP, WAIST, NECK, TOP = 0.75, 1.3, 2.0, 2.72
KNEE, ANKLE, LEG_X = 0.4, 0.1, 0.31
RING = 0.62
KEG_Z = -0.95
# papel brute: punhos pendendo à frente dos joelhos (o clipe inclina o tronco 16 graus, por isso ficam altos e à frente
# aqui); o punho direito traz o galão verde para a FRENTE e para o centro
SHOULDER = {"L": (0.7, 1.98, 0.03), "R": (-0.7, 1.98, 0.03)}
ELBOW = {"L": (0.95, 1.48, 0.3), "R": (-0.93, 1.52, 0.36)}
WRIST = {"L": (0.92, 1.04, 0.72), "R": (-0.62, 1.26, 0.8)}
FIST = {"L": (0.92, 0.76, 0.9), "R": (-0.5, 1.08, 0.98)}
CAN = (-0.42, 0.66, 1.12)       # centro do galão, pendurado no punho direito


def head():
    H.frustum("head", "white", (0, 2.02, 0.1), (0, 2.3, 0.12), (0.3, 0.28), (0.3, 0.28), sides=8)
    H.frustum("head", "white", (0, 2.3, 0.12), (0, 2.44, 0.1), (0.3, 0.28), (0.22, 0.2), sides=8)
    H.frustum("head", "white_dk", (0, 2.15, 0.3), (0, 2.12, 0.46), (0.14, 0.11), (0.09, 0.07), sides=6)      # focinho
    H.box("head", "nose", (0, 2.17, 0.47), (0.09, 0.07, 0.05))
    for s in (-1, 1):
        H.box("head", "patch", (s * 0.13, 2.27, 0.38), (0.14, 0.1, 0.06))
        H.box("head", "eye", (s * 0.12, 2.27, 0.42), (0.07, 0.025, 0.02))
        H.frustum("head", "fur", (s * 0.34, 2.36, 0.04), (s * 0.4, 2.46, 0.04), (0.1, 0.07), (0.08, 0.06), sides=6)
    # chapéu: aba maior de lendária, cone creme, faixa âmbar larga e ponteira âmbar
    H.frustum("head", "hat_dk", (0, 2.27, 0.0), (0, 2.34, 0.0), (0.62, 0.62), (0.6, 0.6), sides=8)
    H.frustum("head", "amber", (0, 2.34, 0.0), (0, 2.44, 0.0), (0.6, 0.6), (0.44, 0.44), sides=8)
    H.frustum("head", "hat", (0, 2.44, 0.0), (0, 2.68, 0.0), (0.44, 0.44), (0.1, 0.1), sides=8)
    H.frustum("head", "amber_dk", (0, 2.66, 0.0), (0, 2.8, 0.0), (0.12, 0.12), (0.04, 0.04), sides=6)


def torso():
    H.frustum("pelvis", "fur", (0, 0.66, 0), (0, WAIST, 0), (0.5, 0.46), (0.62, 0.55), sides=8)
    H.frustum("pelvis", "white", (0, 0.86, 0.14), (0, 1.5, 0.14), (0.5, 0.48), (0.46, 0.45), sides=8)      # barriga branca
    H.frustum("spine", "fur", (0, WAIST, 0), (0, 1.85, 0.0), (0.62, 0.55), (0.68, 0.5), sides=8)
    H.frustum("spine", "fur_lt", (0, 1.85, 0.0), (0, 2.08, 0.02), (0.68, 0.5), (0.4, 0.36), sides=8)       # ombros
    H.frustum("pelvis", "hose", (0, 0.84, 0), (0, 0.94, 0), (RING + 0.02, RING - 0.02), (RING + 0.02, RING - 0.02), sides=8)  # cinto


def kegs():
    for deg in (-62, -31, 0, 31, 62, 105, -105, 145, -145):
        a = math.radians(deg)
        x, z = RING * math.sin(a) * 0.95, RING * math.cos(a)
        H.frustum("pelvis", "tan", (x, 0.64, z), (x, 0.94, z), (0.12, 0.12), (0.15, 0.15), sides=6)
        H.frustum("pelvis", "tan_dk", (x, 0.92, z), (x, 0.96, z), (0.1, 0.1), (0.1, 0.1), sides=6)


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
    """Barril das costas 1,4x: aros claros grossos, tampa âmbar acesa (o acento da lendária, atrás do chapéu)."""
    z = KEG_Z
    ys, rs = (0.98, 1.36, 1.74, 2.12, 2.5), (0.36, 0.47, 0.5, 0.47, 0.36)
    H.chain("spine", "tan", [(0, y, z) for y in ys], [(r, r * 0.92) for r in rs], sides=8)
    for y, r in ((1.12, 0.43), (1.74, 0.53), (2.36, 0.43)):
        H.frustum("spine", "hoop", (0, y - 0.07, z), (0, y + 0.07, z), (r, r * 0.92), (r, r * 0.92), sides=8)
    H.frustum("spine", "amber_dk", (0, 2.5, z), (0, 2.56, z), (0.37, 0.34), (0.34, 0.31), sides=8)
    H.frustum("spine", "amber", (0, 2.56, z), (0, 2.66, z), (0.3, 0.28), (0.2, 0.18), sides=8)
    H.frustum("spine", "hose", (0, 1.7, z + 0.42), (0, 1.9, -0.45), (0.4, 0.06), (0.4, 0.06), sides=4)     # correias
    hose()


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "fur", (x, KNEE - 0.04, 0), (x, HIP + 0.1, 0), (0.22, 0.24), (0.3, 0.3), sides=6)
    H.frustum(f"shin.{side}", "fur_dk", (x, 0.1, 0), (x, KNEE + 0.02, 0), (0.2, 0.21), (0.25, 0.25), sides=6)
    H.frustum(f"foot.{side}", "fur_dk", (x, 0.1, -0.03), (x, 0.08, 0.32), (0.24, 0.17), (0.21, 0.1), sides=6)
    H.frustum(f"foot.{side}", "fur_dk", (x, 0.04, -0.16), (x, 0.04, 0.34), (0.23, 0.04), (0.2, 0.04), sides=4)


def arm(s, side):
    sh, el, wr, fi = SHOULDER[side], ELBOW[side], WRIST[side], FIST[side]
    H.frustum("spine", "fur_lt", (s * 0.4, 2.1, 0), (s * 0.86, 1.86, 0.02), (0.2, 0.3), (0.2, 0.28), sides=6)     # ombro caído em cunha
    H.frustum(f"arm.{side}", "fur", sh, el, (0.233, 0.251), (0.215, 0.224), sides=6)
    H.frustum(f"forearm.{side}", "fur", el, wr, (0.215, 0.224), (0.206, 0.215), sides=6)
    H.frustum(f"forearm.{side}", "fur_dk", wr, fi, (0.215, 0.224), (0.26, 0.269), sides=6)       # punho grande
    H.frustum(f"forearm.{side}", "fur_dk", fi, (fi[0], fi[1] - 0.14, fi[2] + 0.05), (0.26, 0.269), (0.179, 0.188), sides=6)


def jerrycan():
    """Galão verde 1,3x, à frente do corpo e perto do centro: aparece dos dois lados."""
    b, (x, y, z) = "forearm.R", CAN
    H.frustum(b, "can", (x, y - 0.4, z), (x, y + 0.24, z), (0.41, 0.31), (0.41, 0.31), sides=4)
    H.frustum(b, "can_lt", (x, y + 0.24, z), (x, y + 0.36, z), (0.41, 0.31), (0.3, 0.2), sides=4)      # topo chanfrado claro
    H.box(b, "can_dk", (x, y - 0.42, z), (0.82, 0.05, 0.62))
    H.frustum(b, "can_lt", (x, y + 0.3, z + 0.2), (x, y + 0.5, z + 0.5), (0.1, 0.1), (0.07, 0.07), sides=6)   # bico


def make():
    head()
    torso()
    kegs()
    backpack()
    arm(1, "L")
    arm(-1, "R")
    jerrycan()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)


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
