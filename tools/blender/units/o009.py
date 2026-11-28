"""Wyvern Rider (o009, familia mounted_flyer): goblin de capacete de cranio com fuzil de baioneta sobre leao alado de asas de morcego.

    blender -b --factory-startup -P tools/blender/units/o009.py -- <out.glb>

Montaria na escala da prancha (x1.5); piloto ~36 % da altura; fuzil grande a frente, bem acima da cabeca do leao.
Asas abertas para os lados e para tras (membrana presa ao ombro), sem cobrir o piloto.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "tan": 0xDCB67C, "tan_dk": 0xA87C48, "belly": 0xECCFA0, "mane": 0x4A2A1A, "spot": 0x6B3F22, "red": 0xC4541E,
    "red_dk": 0x8C3416, "finger": 0xD05A2A, "tail": 0x5A1E2E, "skin": 0x5BAA3C, "skin_dk": 0x3F7F2A,
    "skull": 0xE8DDC8, "feather": 0xF2EEE0, "vest": 0x6B4A2E, "wood": 0x6B3F26, "metal": 0x7A7C80,
    "steel": 0xB0B4BA, "claw": 0x4A2E2A, "eye": 0xFFC010, "wrap": 0xA88458, "venom": 0xA8FF2A, "tuft": 0xF4C41E,
}


# Montaria na escala da prancha (x S); piloto menor (x R) sentado no dorso, fuzil exagerado (coordenadas locais do piloto).
S, R = 1.5, 1.17      # playtest alpha-19: piloto 1,3x maior (era 0,9: "humanoide muito pequeno")
MOUNT = {"k": S, "piv": (0.0, 0.0, 0.0), "org": (0.0, 0.0, 0.0)}
RIDER = {"k": R, "piv": (0.0, 1.25, 0.0), "org": (0.0, 1.25 * S, 0.0)}
XF = dict(MOUNT)


def use(xf):
    XF.update(xf)


def T(p, xf=None):
    xf = xf or XF
    return tuple(o + xf["k"] * (c - v) for c, v, o in zip(p, xf["piv"], xf["org"]))


def rad(r):
    return tuple(v * XF["k"] for v in r)


def fr(bone, tone, a, b, ra, rb, sides=8):
    ra, rb = (ra, ra) if isinstance(ra, float) else ra, (rb, rb) if isinstance(rb, float) else rb
    H.frustum(bone, tone, T(a), T(b), rad(ra), rad(rb), sides)


def chain(bones, tone, pts, radii):
    H.chain(bones, tone, [T(p) for p in pts], [rad(r) for r in radii])


def panel(bone, tone, pts, thickness):
    return H.panel(bone, tone, [T(p) for p in pts], thickness=thickness * XF["k"])


def torso():
    fr("spine.1", "tan", (0, 0.95, -0.9), (0, 0.95, -0.1), (0.38, 0.4), (0.5, 0.5))
    fr("spine.2", "tan", (0, 0.95, -0.15), (0, 1.0, 0.62), (0.5, 0.5), (0.48, 0.52))
    fr("spine.2", "belly", (0, 0.7, 0.2), (0, 0.8, 0.8), (0.34, 0.3), (0.3, 0.3), sides=6)
    for s, z, bone in ((1, -0.5, "spine.1"), (-1, -0.2, "spine.1"), (1, 0.3, "spine.2"), (-1, 0.1, "spine.2")):
        fr(bone, "spot", (s * 0.4, 1.0, z), (s * 0.55, 1.05, z), (0.12, 0.1), (0.1, 0.08), sides=6)


def neck_head():
    fr("neck.1", "tan", (0, 1.05, 0.6), (0, 1.4, 0.85), (0.38, 0.36), (0.32, 0.32))
    fr("neck.2", "mane", (0, 1.25, 0.65), (0, 1.8, 0.85), (0.6, 0.55), (0.5, 0.46))
    fr("neck.2", "mane", (0, 1.0, 0.6), (0, 1.5, 0.75), (0.5, 0.4), (0.62, 0.5))
    fr("head", "tan", (0, 1.62, 0.95), (0, 1.62, 1.38), (0.38, 0.38), (0.32, 0.33))
    fr("head", "tan", (0, 1.55, 1.3), (0, 1.5, 1.75), (0.26, 0.24), (0.2, 0.17), sides=6)
    fr("head", "claw", (0, 1.56, 1.72), (0, 1.56, 1.82), (0.11, 0.08), (0.1, 0.07), sides=6)
    for s in (-1, 1):
        fr("head", "eye", (s * 0.2, 1.74, 1.2), (s * 0.27, 1.74, 1.3), (0.05, 0.04), (0.035, 0.03), sides=6)
        fr("head", "mane", (s * 0.22, 1.9, 0.95), (s * 0.27, 2.05, 0.95), (0.1, 0.08), (0.07, 0.06), sides=6)


def legs():
    for s, f, h in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z, thigh in ((f, 0.47, 0.22), (h, -0.47, 0.27)):
            x = s * 0.36
            fr(f"{tag}.upper", "tan", (x, 1.08, z), (x, 0.55, z + 0.03), (thigh, thigh + 0.02), (0.13, 0.14))
            fr(f"{tag}.lower", "tan_dk", (x, 0.58, z + 0.03), (x, 0.16, z + 0.03), (0.14, 0.14), (0.09, 0.1))
            fr(f"{tag}.lower", "tan_dk", (x, 0.18, z + 0.03), (x, 0.04, z + 0.2), (0.1, 0.1), (0.15, 0.07))
            fr(f"{tag}.lower", "claw", (x, 0.06, z + 0.2), (x, 0.0, z + 0.4), (0.12, 0.03), (0.07, 0.01), sides=6)


TAIL = [(0, 0.98, -0.75), (0, 0.95, -1.15), (0, 0.92, -1.55), (0, 0.9, -1.95)]


def tail():
    chain(("tail.1", "tail.2", "tail.3"), "tail", TAIL, [(0.2, 0.2), (0.14, 0.14), (0.1, 0.1), (0.07, 0.07)])
    fr("tail.3", "claw", (0, 0.9, -1.9), (0, 0.9, -2.35), (0.12, 0.05), (0.01, 0.01), sides=4)


SH, WR = (0.45, 1.5, 0.1), (1.6, 2.7, -0.15)
TIPS = [(2.7, 2.9, -0.5), (2.55, 1.6, -0.9), (1.9, 1.1, -1.3), (1.2, 1.0, -1.55)]
ROOT = (0.4, 1.05, -0.7)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SH, s), flip(WR, s), flip(ROOT, s)
    tips = [flip(t, s) for t in TIPS]
    fr(up, "tan", sh, wr, (0.18, 0.16), (0.12, 0.11), sides=6)
    for i, t in enumerate(tips):
        fr(low, "finger" if i else "tan", wr, t, (0.09, 0.08) if i == 0 else (0.06, 0.05), (0.02, 0.02), sides=4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        scallop = lerp(lerp(a, b, 0.5), wr, 0.18)
        panel(low, "red" if i % 2 == 0 else "red_dk", [wr, a, scallop, b], 0.04)
    inner = panel(up, "red", [sh, wr, tips[3], root], 0.04)
    key = [(T(wr), 1.0), (T(tips[3]), 1.0), (T(sh), 0.0), (T(root), 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)
    fr(low, "claw", tips[0], (tips[0][0] + s * 0.05, tips[0][1] + 0.25, tips[0][2] + 0.05), (0.05, 0.05), (0.01, 0.01), sides=4)


def rider_body():
    fr("rider.spine", "wrap", (0, 1.25, 0.0), (0, 1.6, 0.0), (0.4, 0.34), (0.38, 0.3))
    fr("rider.spine", "skin", (0, 1.55, 0.0), (0, 2.3, 0.0), (0.36, 0.3), (0.52, 0.34))
    fr("rider.spine", "vest", (0, 1.7, -0.02), (0, 2.25, -0.02), (0.38, 0.33), (0.52, 0.36), sides=4)
    fr("rider.head", "skin", (0, 2.25, 0.04), (0, 2.8, 0.08), (0.36, 0.32), (0.42, 0.36))
    fr("rider.head", "skull", (0, 2.66, 0.08), (0, 2.86, 0.08), (0.57, 0.52), (0.52, 0.48))       # crânio-elmo 1,3x
    fr("rider.head", "skull", (0, 2.86, 0.08), (0, 3.06, 0.06), (0.52, 0.48), (0.3, 0.3))
    fr("rider.head", "tuft", (0, 3.02, 0.0), (0, 3.3, -0.3), (0.16, 0.2), (0.03, 0.03), sides=4)   # tufo amarelo do ícone, no eixo
    fr("rider.head", "claw", (0, 2.45, 0.38), (0, 2.62, 0.46), (0.2, 0.08), (0.2, 0.08), sides=4)
    for s in (-1, 1):
        fr("rider.head", "skin", (s * 0.3, 2.5, 0.05), (s * 0.7, 2.62, 0.0), (0.08, 0.06), (0.012, 0.012), sides=4)
        fr("rider.head", "eye", (s * 0.16, 2.55, 0.38), (s * 0.18, 2.55, 0.46), (0.06, 0.04), (0.04, 0.03), sides=4)


def rider_legs():
    for s in (-1, 1):
        fr("spine.2", "wrap", (s * 0.26, 1.5, 0.0), (s * 0.62, 1.3, 0.38), (0.2, 0.22), (0.16, 0.16), sides=6)
        fr("spine.2", "skin", (s * 0.62, 1.32, 0.38), (s * 0.7, 0.9, 0.3), (0.17, 0.17), (0.13, 0.13), sides=6)
        fr("spine.2", "skin_dk", (s * 0.7, 0.95, 0.3), (s * 0.72, 0.65, 0.42), (0.13, 0.13), (0.15, 0.1), sides=6)


def arms():
    fr("rider.arm.R", "skin", (-0.5, 2.15, 0.0), (-0.6, 2.2, 0.35), (0.27, 0.25), (0.21, 0.21), sides=6)
    fr("rider.forearm.R", "skin", (-0.6, 2.2, 0.35), (-0.45, 2.75, 0.6), (0.22, 0.22), (0.2, 0.2), sides=6)
    fr("rider.forearm.R", "skin_dk", (-0.45, 2.7, 0.58), (-0.45, 2.95, 0.7), (0.19, 0.19), (0.16, 0.16), sides=6)
    fr("rider.arm.L", "skin", (0.5, 2.15, 0.0), (0.55, 1.85, 0.45), (0.27, 0.25), (0.21, 0.21), sides=6)
    fr("rider.forearm.L", "skin", (0.55, 1.85, 0.45), (0.32, 1.76, 0.9), (0.17, 0.17), (0.15, 0.15), sides=6)     # mão esquerda na juba
    fr("rider.forearm.L", "skin_dk", (0.34, 1.77, 0.86), (0.28, 1.75, 1.0), (0.19, 0.19), (0.16, 0.16), sides=6)


def spear():
    """Lança de arremesso no lugar do fuzil (ícone Poisoned Spears): haste grossa nivelada à frente, por cima da cabeça
    do leão, com a ponta larga em lima envenenada (o acento). No osso próprio `spear` (no punho direito): é arremessada
    (hand_unit._thrown: some no golpe e volta no fim do clipe; antes o projétil do jogo saía com ela ainda na mão)."""
    x = -0.45
    fr("spear", "skull", (x, 2.9, -1.1), (x, 3.04, 2.4), (0.2, 0.2), (0.2, 0.2), sides=6)      # haste clara e grossa: a 14 px a escura sumia
    fr("spear", "metal", (x, 3.03, 2.3), (x, 3.04, 2.5), (0.27, 0.27), (0.27, 0.27), sides=6)
    fr("spear", "venom", (x, 3.04, 2.45), (x, 3.08, 3.75), (0.48, 0.22), (0.04, 0.04), sides=4)
    fr("spear", "feather", (x, 2.9, -1.1), (x, 2.88, -1.45), (0.2, 0.06), (0.1, 0.03), sides=4)      # penas do contrapeso


def make():
    use(MOUNT)
    torso()
    neck_head()
    legs()
    tail()
    wing(1, 1)
    wing(-1, 2)
    use(RIDER)
    rider_body()
    rider_legs()
    arms()
    spear()


def joints():
    m = {"spine.1": ((0, 0.95, -0.7), (0, 1.0, 0.0)), "spine.2": ((0, 1.0, 0.0), (0, 1.0, 0.6)),
         "neck.1": ((0, 1.05, 0.6), (0, 1.4, 0.85)), "neck.2": ((0, 1.4, 0.85), (0, 1.7, 0.98)),
         "head": ((0, 1.7, 0.98), (0, 1.7, 1.6))}
    r = {"rider.spine": ((0, 1.25, 0.0), (0, 2.3, 0.0)), "rider.head": ((0, 2.3, 0.0), (0, 2.95, 0.0)),
         # papel rider: os ossos dos braços seguem o cotovelo e o punho modelados (ficam parados no descanso)
         "rider.arm.R": ((-0.5, 2.15, 0.0), (-0.6, 2.2, 0.35)), "rider.forearm.R": ((-0.6, 2.2, 0.35), (-0.45, 2.9, 0.68)),
         "rider.arm.L": ((0.5, 2.15, 0.0), (0.55, 1.85, 0.45)), "rider.forearm.L": ((0.55, 1.85, 0.45), (0.3, 1.75, 0.98))}
    for i in range(3):
        m[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 1), (-1, 2)):
        m[f"wing{n}.upper"] = (flip(SH, s), flip((SH[0] + 0.9, SH[1] + 0.35, SH[2] - 0.14), s))
        m[f"wing{n}.lower"] = (flip(WR, s), flip((WR[0] + 0.9, WR[1] - 0.22, WR[2] - 0.35), s))
    out = {k: tuple(T(p, MOUNT) for p in v) for k, v in m.items()}
    out.update({k: tuple(T(p, RIDER) for p in v) for k, v in r.items()})
    return out


# a lança no osso próprio não entra na medida do punho (anim_refresh.grips só lê o antebraço): a lâmina vai dita, como
# ela fica no descanso (do punho à ponta, nivelada à frente), e a mão esquerda segura a juba parada
SPEAR = [("spear", "rider.forearm.R", T((-0.45, 2.95, 0.68), RIDER), T((-0.45, 2.97, 1.3), RIDER))]


def _ground_no_spear(arm, act, floor):
    """Assenta o leao alado e o piloto em y=0 na queda (ignorando a lanca solta): MOUNTED_FLYER['crash'] nao tinha
    'floor', deixando a montaria flutuando ~2 m no ar acima da lanca caida."""
    import bpy
    from mathutils import Vector

    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    moved = arm.pose.bones["root"]
    skip = H._on_bone(meshes, "spear")
    to_bone = (arm.matrix_world.to_3x3() @ moved.bone.matrix_local.to_3x3()).inverted()
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
    arm.animation_data.action = None
    bpy.context.view_layer.update()
    rest, middle = H._low_middle(meshes, skip)
    ground = min(rest, 0.0)
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        want = ground + (rest - ground) * H._fall_share(floor, 1 + (f - first) * 9 / max(last - first, 1))
        low, x = H._low_middle(meshes, skip)
        moved.location = moved.location + to_bone @ Vector((middle - x, 0, want - low))
        moved.keyframe_insert("location", frame=f)
    arm.animation_data.action = None


def _release_spear(arm, act, where=(-1.85, 0.14, 0.45), along=(0.08, 0.0, 1.0), share=0.45):
    """Solta a lanca diretamente da pose horizontal de f0 (antes do braco direito de _CRASH_HIT girar -150 graus)
    num arco lateral suave ate o chao ao lado do flanco direito: nunca vira para cima nem atravessa a montaria."""
    import math
    import bpy
    from mathutils import Matrix, Vector

    first, last = (int(round(v)) for v in act.frame_range)
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    pb = arm.pose.bones["spear"]
    line = rest["spear"].to_3x3().col[1].normalized()
    laid_q = line.rotation_difference(K.to_blender(along).normalized()) @ rest["spear"].to_quaternion()
    laid_pos = K.to_blender(where)
    arm.animation_data.action = act
    bpy.context.scene.frame_set(first)
    start = pb.parent.matrix @ rest[pb.parent.name].inverted() @ rest["spear"]
    start_q, start_pos = start.to_quaternion(), start.translation.copy()
    if start_q.dot(laid_q) < 0:
        laid_q.negate()
    frames = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        t = min(1.0, max(0.0, (f - first) / max(last - first, 1) / share))
        w = t * t * (3 - 2 * t)
        world = start_q.slerp(laid_q, w).to_matrix().to_4x4()
        xy = start_pos.lerp(laid_pos, w)
        world.translation = Vector((xy.x - 1.15 * math.sin(math.pi * w), xy.y,
                                    start_pos.z * (1.0 - t * t) + laid_pos.z * (t * t)))
        frames[f] = {"spear": K.local(arm, rest, "spear", world)}
    K.key(arm, act, frames)
    pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def drop_spear(arm):
    """Na queda (keyed_crash) assenta as asas planas e derruba a montaria ate y=0 antes de soltar a lanca ao lado."""
    import bpy

    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["mounted_flyer"]["crash"]
    H._aimed_death(arm, act, motion)
    H._flat_wings(arm, act)
    _ground_no_spear(arm, act, {1: 1.0, 2: 0.90, 3: 0.45, 4: 0.0, 5: 0.0})
    _release_spear(arm, act)


H.build("o009", "mounted_flyer", PALETTE, make, joints(), extras=SPEAR, thrown="spear", again=(0.45, 0.80),
        hand=f"R:0.00,{3.07 * R:.2f},{0.17 * R:.2f};L:still", keyed=drop_spear)
