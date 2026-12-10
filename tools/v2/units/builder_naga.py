"""Naga Tribal Builder (builder_naga, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_naga.py OUT_ID=builder_naga-v2 tools/blender/hand_review.sh builder_naga biped

O mesmo construtor do original (tools/blender/units/builder_naga.py): murloc de casaco verde-petroleo, corcunda,
capacete de mergulhador de latao com cupula de azinhavre e duas vigias ciano grandes (frente e topo), gola de latao,
corda enrolada em diagonal (clara na frente, escura nas costas), cinto, joelheiras e cotoveleiras de latao escuro,
maos e pes de nadadeira e o croque (gancho de barco) na mao direita: cabo de madeira, luva de latao, haste e gancho
de aco claro adiante e acima do punho. Esqueleto, constantes de pose e a chamada H.build sao os do original.

A pega e medida na geometria do antebraco direito: a ponta e o vertice mais alto do gancho (anel em at(1.62, 0.32))
e a outra ponta um vertice do anel do pe do cabo (at(-1.15)). O gancho (H.chain) e o pe do cabo (H.frustum) sao as
pecas do original, sem mudanca; o desenho novo fica entre elas. Nada no antebraco esquerdo passa de 0,45 m do osso.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a light or a dark step of the masses
    "coat": 0x1F4F49, "coat_dk": 0x173C39, "skin": 0x4F7F80, "skin_dk": 0x3B6667, "brass": 0xB08A3C, "brass_dk": 0x75602F,
    "verdigris": 0x6BA68A, "glass": 0x4FE0D8, "rope": 0xA88C58, "rope_dk": 0x7E6842, "wood": 0x6B5638,
    "steel": 0xB4BCC0,
    "coat_lt": 0x2B675E, "coat_hem": 0x347A70, "muzzle": 0x74ABAA, "port": 0x143230, "coat_sh": 0x122F2D, "skin_lt": 0x5E9394, "brass_lt": 0xC49C46, "verdigris_dk": 0x558C73,
    "wood_dk": 0x524029, "rope_sh": 0x655334, "mouth": 0x24484A,
}
COAT = ("coat_lt", "coat", "coat_dk")
LEG = ("coat_dk", "coat_dk", "coat_sh")
SKIN = ("skin_lt", "skin", "skin_dk")
BRASS = ("brass_lt", "brass", "brass_dk")
VERD = ("verdigris", "verdigris", "verdigris_dk")
WOOD = ("wood", "wood", "wood_dk")

HIP, KNEE, ANKLE, WAIST, NECK, TOP = 1.05, 0.55, 0.14, 1.4, 2.1, 2.72
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.72, 2.0, 0.8, 1.45, 1.05
LEG_X = 0.3

EL_L, WR_L = (EL_X, EL_Y, -0.14), (EL_X - 0.02, WR_Y + 0.02, 0.16)       # r2: cotovelo atrás, punho à frente (pendia reto)
EL_R = (-EL_X, EL_Y, -0.06)
HAND = (-0.7, WR_Y, 0.45)       # o punho direito (ponta do osso forearm.R): a haste passa por ele
AIM = (0, 0.87, 0.5)

# the coat's trunk: (height, half width, half depth front, back), hunched: shoulders wide and deep, waist drawn in
CHEST = S.body([(1.3, 0.43, 0.4, 0.38), (1.6, 0.57, 0.52, 0.52), (1.88, 0.71, 0.6, 0.66), (2.03, 0.6, 0.5, 0.58),
                (2.16, 0.4, 0.4, 0.42)], origin=(0, 0, -0.04))
HIPS = S.body([(0.76, 0.56, 0.47, 0.48), (0.9, 0.6, 0.5, 0.51), (1.14, 0.56, 0.47, 0.47), (1.4, 0.43, 0.4, 0.38)])
HELM = (0, 0, 0.08)            # the helmet's axis


def helmet():
    """Diver's helmet in turned parts on one axis: brass bowl with a rolled lower lip, verdigris dome, dark rim and
    the top port; the big front port leans up toward the match camera; a bolt boss on each side."""
    def up(y):
        return (0, y, HELM[2])

    S.lathe("head", BRASS, up(2.2), up(2.47), [(0.4, 0.0), (0.455, 0.12), (0.5, 0.4), (0.53, 0.8), (0.525, 1.0)], sides=8)
    S.lathe("head", VERD, up(2.43), up(2.68), [(0.535, 0.0), (0.5, 0.5), (0.33, 1.0)], sides=8)
    S.lathe("head", "brass_dk", up(2.64), up(2.75), [(0.335, 0.0), (0.33, 0.6), (0.28, 1.0)], sides=8)
    S.lathe("head", "glass", up(2.72), up(2.8), [(0.25, 0.0), (0.22, 0.6), (0.12, 1.0)], sides=8)
    port, look = Vector((0, 2.46, 0.48)), Vector((0, 0.16, 1)).normalized()
    S.lathe("head", "brass_dk", port, port + look * 0.17, [(0.295, 0.0), (0.295, 0.6), (0.25, 1.0)], sides=8)
    S.lathe("head", "glass", port + look * 0.1, port + look * 0.24, [(0.215, 0.0), (0.2, 0.6), (0.11, 1.0)], sides=8)
    for s in (-1, 1):
        boss = Vector((s * 0.44, 2.5, 0.12))
        S.lathe("head", BRASS, boss, boss + X * (s * 0.14), [(0.17, 0.0), (0.16, 0.55), (0.1, 1.0)], sides=6)


def face():
    """The murloc's muzzle pushed out under the front port: one broad wedge with a wide dark mouth and the two
    cyan eyes on its upper corners, clear of the port's rim."""
    pts = []
    for s in (-1, 1):
        pts += [(s * 0.36, 2.04, 0.1), (s * 0.38, 2.34, 0.12), (s * 0.35, 2.05, 0.56), (s * 0.37, 2.3, 0.56),
                (s * 0.24, 2.07, 0.78), (s * 0.26, 2.25, 0.8), (s * 0.1, 2.34, 0.68)]
    S.mass("head", ("muzzle", "muzzle", "skin"), pts)
    # the dark opening of the helmet the muzzle comes out of: the light face reads against it
    S.lathe("head", "port", (0, 2.2, 0.3), (0, 2.2, 0.5), [(0.5, 0.0), (0.49, 0.6), (0.44, 1.0)], sides=8)
    S.box("head", "mouth", (0, 2.13, 0.76), (0.54, 0.08, 0.1), bevel=0.02)
    for s in (-1, 1):
        eye, look = Vector((s * 0.33, 2.3, 0.5)), Vector((s * 0.45, 0.55, 0.7)).normalized()
        S.lathe("head", "glass", eye, eye + look * 0.1, [(0.135, 0.0), (0.125, 0.6), (0.07, 1.0)], sides=6)


def torso():
    """The coat: one hunched skin from waist to neck, the dark hump one mass on its back, a flared skirt over the
    hips, the brass belt and the brass collar the helmet stands in."""
    S.loft("spine", COAT, [CHEST(y) for y in (1.3, 1.6, 1.88, 2.03, 2.16)], sides=12, **CHEST.frame)
    hump = []
    for s in (-1, 1):
        hump += [(s * 0.46, 1.46, -0.38), (s * 0.57, 1.9, -0.4), (s * 0.4, 2.12, -0.3), (s * 0.36, 1.5, -0.66),
                 (s * 0.46, 1.86, -0.72), (s * 0.28, 2.1, -0.6)]
    S.mass("spine", ("coat_lt", "coat_dk", "coat_sh"), hump + [(0, 1.66, -0.74), (0, 2.02, -0.7)])
    S.loft("pelvis", COAT, [HIPS(y) for y in (0.76, 0.9, 1.14, 1.4)], sides=12, **HIPS.frame)
    S.belt("pelvis", "coat_hem", HIPS, 0.76, 0.98, lift=0.03)                      # the coat's lighter hem band
    S.belt("pelvis", "brass_dk", HIPS, 1.24, 1.46, lift=0.06)
    S.lathe("spine", BRASS, (0, 1.98, 0.08), (0, 2.24, 0.08), [(0.42, 0.0), (0.5, 0.2), (0.46, 0.62), (0.46, 1.0)], sides=8)


def rope():
    """The coil of rope worn across the trunk, from the left shoulder to the right hip: one thick flat strand lying
    on the chest (light), one on the back lying on the hump (dark). It starts below the collar: helmet and collar
    stand free of it."""
    path = [((0.6, 2.1, -0.02), Vector((0.6, 1, 0.2)))]
    for x, t in ((0.38, 1.96), (0.02, 1.78), (-0.3, 1.6), (-0.46, 1.47)):
        p, n = S.on(CHEST, x, t)
        path.append((p + n * 0.05, n))
    path.append(((-0.6, 1.4, -0.06), Vector((-1, -0.2, 0.2))))
    dims = [(0.16, 0.12), (0.23, 0.14), (0.25, 0.14), (0.25, 0.14), (0.23, 0.14), (0.16, 0.12)]
    S.sweep("spine", ("rope", "rope", "rope_dk"), [(p, *d) for (p, _), d in zip(path, dims)], fronts=[n for _, n in path],
            sides=6)
    back = [((0.6, 2.1, -0.02), (0.6, 1, -0.2)), ((0.48, 2.09, -0.42), (0.4, 0.7, -0.6)), ((0.14, 2.02, -0.67), (0.1, 0.5, -1)),
            ((-0.26, 1.8, -0.7), (-0.3, 0.2, -1)), ((-0.56, 1.58, -0.42), (-0.8, 0, -0.6)), ((-0.6, 1.4, -0.06), (-1, -0.2, -0.2))]
    S.sweep("spine", ("rope_dk", "rope_dk", "rope_sh"), [(p, 0.17, 0.13) for p, _ in back], fronts=[Vector(n) for _, n in back],
            sides=6)


def leg(s, side):
    """Trouser leg in two tapered skins, the diving suit's brass knee cap a mass on the pivot, a bare ankle and the
    flipper: instep, three toes and the web between them in its own tone."""
    kx = s * LEG_X
    hip, knee, cuff = Vector((kx, HIP + 0.06, 0)), Vector((kx, KNEE, 0.06)), Vector((kx, ANKLE + 0.17, 0.04))
    S.limb(f"thigh.{side}", LEG, hip, knee, (0.3, 0.31), (0.21, 0.22), swell=1.05)
    S.joint(f"shin.{side}", "coat_dk", knee, 0.21, 0.22, grow=1.05)
    S.hull(f"shin.{side}", "brass_dk", [(kx + a * 0.16, KNEE + 0.12, 0.2) for a in (-1, 1)] + [(kx + a * 0.18, KNEE - 0.06, 0.23) for a in (-1, 1)]
           + [(kx, KNEE + 0.2, 0.22), (kx, KNEE - 0.18, 0.2), (kx, KNEE + 0.02, 0.36), (kx - 0.14, KNEE, 0.06), (kx + 0.14, KNEE, 0.06)])
    S.limb(f"shin.{side}", LEG, knee, cuff, (0.21, 0.23), (0.17, 0.17), swell=1.2)
    S.limb(f"shin.{side}", "skin", cuff + Y * 0.04, (kx, ANKLE - 0.02, 0.04), 0.14, 0.15)
    S.joint(f"foot.{side}", "skin", (kx, ANKLE + 0.02, 0.03), 0.15, 0.15, grow=1.0)
    web = [(-0.17, -0.12), (-0.22, 0.2), (-0.3, 0.6), (-0.15, 0.58), (0.0, 0.7), (0.15, 0.58), (0.3, 0.6), (0.22, 0.2),
           (0.17, -0.12)]
    S.profile(f"foot.{side}", "skin_dk", web, 0.06, origin=(kx, 0.02, 0), u=X, v=Z)
    S.loft(f"foot.{side}", SKIN, [((kx, 0.1, -0.1), 0.15, 0.09), ((kx, 0.11, 0.12), 0.19, 0.1), ((kx, 0.08, 0.34), 0.2, 0.06)],
           sides=6, side=X, front=Y, axis=Z)
    for dx in (-0.25, 0.0, 0.25):
        S.loft(f"foot.{side}", "skin", [((kx + dx * 0.4, 0.08, 0.26), 0.08, 0.06), ((kx + dx, 0.06, 0.63 if dx else 0.7), 0.045, 0.035)],
               sides=4, side=X, front=Y)


def arm(side, elbow, cuff, wrist):
    """Shoulder mass on the pivot, sleeve with a belly, the suit's brass elbow joint, a sleeve that opens at the cuff
    and the bare wrist."""
    s = 1 if side == "L" else -1
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, cuff, wrist = Vector((s * (SH_X - 0.02), SH_Y + 0.02, 0)), Vector(elbow), Vector(cuff), Vector(wrist)
    S.joint(up, COAT, sh, 0.27, 0.27, grow=1.05)
    S.limb(up, COAT, sh, elbow, (0.26, 0.27), (0.2, 0.21), swell=1.1)
    S.joint(fore, "coat", elbow, 0.2, 0.2, grow=1.08)
    S.hull(fore, "brass_dk", S.ball(elbow + Vector((s * 0.04, 0, -0.12)), (0.17, 0.19, 0.15), n=10))
    S.limb(fore, COAT, elbow, cuff, 0.19, 0.235)
    S.limb(fore, "skin", cuff.lerp(elbow, 0.15), wrist, 0.15, 0.13)


def hand_open(bone, wrist, tip):
    """The open webbed hand that hangs at the left side: a broad palm that thins to the fingertips and a thumb."""
    w, t = Vector(wrist), Vector(tip)
    S.loft(bone, SKIN, [(w, 0.13, 0.1), (w.lerp(t, 0.5), 0.2, 0.1), (t + Z * 0.06, 0.12, 0.055)], sides=6, side=X, front=Z)
    base = w.lerp(t, 0.22) + Z * 0.08
    S.loft(bone, "skin", [(base, 0.07, 0.07), (base + Vector((0, -0.16, 0.16)), 0.035, 0.035)], sides=4, side=X)


def fist(bone, grip, along, r):
    """A closed hand round the shaft: the back of the hand one faceted mass, the knuckles a tone down outside."""
    along = Vector(along).normalized()
    out = -X
    front = out.cross(along).normalized()
    S.hull(bone, "skin", S.ball(grip, (r, r * 0.95, r * 1.05), n=12, axis=along), jitter=0.05, seed=5)
    S.hull(bone, "skin_dk", S.ring_points([(grip - along * r * 0.7 + out * r * 0.55, r * 0.5, r * 0.72),
                                           (grip + out * r * 0.72, r * 0.55, r * 0.86),
                                           (grip + along * r * 0.7 + out * r * 0.55, r * 0.5, r * 0.72)],
                                          sides=6, side=out, front=front))


def boat_hook(bone="forearm.R"):
    """The croque: wooden shaft with a swell under the hand, a flared brass socket, the pale steel shank and hook.
    The hook (H.chain) and the shaft's foot ring are the original's pieces: the grip measure reads its two ends there."""
    hand, aim = Vector(HAND), Vector(AIM).normalized()

    def at(d, out=0.0, up=0.0):
        return hand + aim * d + Vector((-out, up, 0))
    H.frustum(bone, "wood", at(-1.15), at(0.6), (0.1, 0.1), (0.1, 0.1), sides=6)                    # original: its foot ring is the grip's other end
    S.lathe(bone, WOOD, at(-1.1), at(0.4), [(0.105, 0.0), (0.11, 0.35), (0.125, 0.72), (0.115, 1.0)], sides=6)
    S.lathe(bone, BRASS, at(0.28), at(0.61), [(0.15, 0.0), (0.19, 0.25), (0.185, 0.6), (0.13, 1.0)], sides=8)
    S.lathe(bone, "steel", at(0.56), at(1.32), [(0.125, 0.0), (0.115, 0.5), (0.105, 1.0)], sides=6)
    H.chain(bone, "steel", [at(1.3), at(1.5, 0.05), at(1.62, 0.32), at(1.45, 0.52), at(1.2, 0.5)],
            [(0.1, 0.1), (0.11, 0.11), (0.11, 0.11), (0.1, 0.1), (0.03, 0.03)], sides=6)        # original: the hook, its top is the grip's tip


def make():
    helmet()
    face()
    torso()
    rope()
    for s, side in S.SIDES:
        leg(s, side)
    arm("L", EL_L, (EL_X - 0.01, 1.16, 0.09), (WR_L[0], WR_L[1] - 0.05, WR_L[2]))
    hand_open("forearm.L", (WR_L[0], WR_L[1] - 0.03, WR_L[2]), (WR_L[0], WR_L[1] - 0.4, WR_L[2] + 0.12))
    # the arm fin: one scalloped plate standing off the left forearm
    fin = [(0.0, 0.0), (0.3, 0.16), (0.21, 0.27), (0.25, 0.4), (0.0, 0.44)]
    S.profile("forearm.L", "skin_dk", fin, 0.05, origin=(EL_X + 0.06, 1.38, -0.14), u=(0.8, 0, -0.6), v=(-0.03, -0.8, 0.6))
    arm("R", EL_R, (-0.73, 1.2, 0.3), HAND)
    fist("forearm.R", Vector(HAND), AIM, 0.21)
    boat_hook()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0.08)),
           "head": ((0, NECK, 0.08), (0, TOP, 0.08)),
           "arm.L": ((SH_X, SH_Y, 0), EL_L), "forearm.L": (EL_L, WR_L),
           "arm.R": ((-SH_X, SH_Y, 0), EL_R), "forearm.R": (EL_R, HAND)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("builder_naga", "biped", PALETTE, make, joints())
