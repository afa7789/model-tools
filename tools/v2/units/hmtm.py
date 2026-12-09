"""Morteiro / Mortar Team (hmtm), geometry standard v2: the same mortar on its four-wheel iron cart with the same crew
of two (loader with the shell across his chest, gun captain with the hammer at the push bar).

    UNIT_SCRIPT=tools/v2/units/hmtm.py OUT_ID=hmtm-v2 tools/blender/hand_review.sh hmtm vehicle

The tube is one turned skin (rounded breech, reinforce at the trunnions, swelling muzzle, a real hollow mouth) toned by
facet, with two broad gold bands; it lies in A-frame cheeks drawn in profile on a chamfered bed. Each dwarf is a lofted
trunk, a sculpted head, a beard hull, a turned helmet, limbs with a joint on every pivot. Skeleton, joints, extras,
positions and every keyed clip are the original's (tools/blender/units/hmtm.py), unchanged, and every piece stays on
the bone the original had it on.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import math  # noqa: E402

import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from unit_keys import basis, ease, key, local, pad  # noqa: E402

PALETTE = {
    # the original's tones
    "iron": 0x73777D, "iron_dk": 0x565A60, "barrel": 0x959BA2, "barrel_dk": 0x6C7077, "gold": 0xB9954F,
    "bore": 0x55585E, "sole": 0x2A2B2F, "red": 0xE23A1C, "wood": 0x6E4A2E,
    "skin": 0xC9937A, "beard": 0x7A4E2C, "apron": 0xC4A06A, "brown": 0x5C3D28, "boot": 0x40281A, "steel": 0x8A8E93,
    "white": 0xDEDCD2, "flash": 0xFFC43A, "smoke": 0xD8D6CC, "rust": 0xB0602F, "rust_dk": 0x8A4526, "brass": 0xD2A84E,
    "khaki": 0x6F7560, "khaki_dk": 0x565A4C, "helmet_lt": 0xB9BEC8,
    # facet steps and the parts that must read apart
    "barrel_lt": 0xAAB0B8, "iron_sh": 0x43464C, "gold_lt": 0xD6B468, "gold_dk": 0x957640, "khaki_lt": 0x858B72, "brass_lt": 0xE8C468, "wood_lt": 0x8A6240, "wood_dk": 0x54361F, "skin_dk": 0xA87660,
    "apron_dk": 0xA3824F, "white_dk": 0xB4B2A8, "bore_dk": 0x34363B, "tyre": 0x3A3C42,
}
T_TUBE = ("barrel_lt", "barrel", "barrel_dk")
T_BED = ("iron_dk", "iron_dk", "iron_sh")
T_GOLD = ("gold_lt", "gold", "gold_dk")
T_WOOD = ("wood_lt", "wood", "wood_dk")
T_HELMET = ("helmet_lt", "steel", "iron")
T_BRASS = ("brass_lt", "brass", "gold_dk")

BREECH, MUZZLE = (0.0, 0.34, -0.42), (0.0, 1.36, 0.52)     # eixo do tubo (y, z), inclinado 47 graus
PIVOT_Y = 0.78
AXLES = (("wheel1", "wheel2", 0.42), ("wheel3", "wheel4", -0.42))
WHEEL_R, WHEEL_X = 0.25, 0.66
RAIL_Y, RAIL_X = 0.28, 0.5
CHEEK_X = 0.53
TRUNNION = 0.44             # where the tube's axis passes the pivot, as a share of breech -> muzzle

AXIS_T = tuple((m - b) / math.dist(BREECH, MUZZLE) for b, m in zip(BREECH, MUZZLE))


def along(t):
    return tuple(b + t * (m - b) for b, m in zip(BREECH, MUZZLE))


def plan(y, pts):
    """Points of a level outline at height y, mirrored: pts = (half width, z)."""
    return [(s * x, y, z) for x, z in pts for s in (-1, 1)]


def barrel():
    """One turned tube: rounded breech, reinforce where the trunnions sit, waist, swelling muzzle with a rolled lip and
    a hollow mouth (the floor at 0.93 hides the flash, the smoke and the swallowed shell)."""
    S.lathe("head", T_TUBE, BREECH, MUZZLE,
            [(0.0, -0.07), (0.2, -0.06), (0.33, 0.02), (0.41, 0.13), (0.44, 0.3), (0.44, 0.52), (0.4, 0.6), (0.39, 0.8),
             (0.44, 0.88), (0.44, 1.0), (0.41, 1.02), (0.33, 1.02), (0.33, 0.93)], sides=12)
    S.lathe("head", "bore_dk", BREECH, MUZZLE, [(0.37, 0.85), (0.37, 0.935)], sides=12)                  # the dark of the mouth
    for t, r, out in ((0.44, 0.42, 0.055), (0.925, 0.42, 0.06)):       # two broad gold bands, rings: the mouth stays open
        S.ring("head", T_GOLD, along(t), AXIS_T, r, 0.0, segments=12, phase=0.5,
               outline=[(-0.03, -0.1), (out, -0.07), (out, 0.07), (-0.03, 0.1)])
    H.frustum("bore", "bore", along(1.03), along(1.04), (0.05, 0.05), (0.05, 0.05), sides=4)   # o centro da boca: de onde sai o tiro (unit_muzzle.tsv)
    p = along(TRUNNION)
    for s in (-1, 1):                                    # munhoes
        S.lathe("head", "gold_dk", (s * 0.38, p[1], p[2]), (s * 0.5, p[1], p[2]), [(0.12, 0), (0.12, 1)], sides=8)
    S.lathe("head", "gold_dk", (0.0, 0.5, -0.2), (0.0, 0.33, 0.0), [(0.1, 0), (0.1, 0.3), (0.07, 0.36), (0.07, 1)], sides=6)   # elevating screw


SMOKES = ("fx.smoke", "fx.smoke2", "fx.smoke3")
PUFF = along(0.8)        # o clarão e a fumaça do tiro, miúdos e escondidos DENTRO do tubo maciço; o tiro os tira e amplia


def puff():
    a, b = (tuple(c + k * d for c, d in zip(PUFF, AXIS_T)) for k in (-0.05, 0.07))
    H.frustum("fx.flash", "flash", a, PUFF, (0.012, 0.012), (0.04, 0.04), sides=6)
    H.frustum("fx.flash", "flash", PUFF, b, (0.04, 0.04), (0.004, 0.004), sides=6)
    for bone, r in zip(SMOKES, (0.034, 0.03, 0.026)):      # três bolinhas, cada uma no seu osso: juntas e grandes liam como um bloco
        c = PUFF
        H.frustum(bone, "smoke", (c[0], c[1] - r, c[2]), c, (r * 0.5, r * 0.5), (r, r), sides=6)
        H.frustum(bone, "smoke", c, (c[0], c[1] + r, c[2]), (r, r), (r * 0.5, r * 0.5), sides=6)


BAR_Y, BAR_Z = 0.9, -0.85       # a barra de empurrar, atrás: a mão do chefe de peça vai nela no andar
SADDLE = [(-0.17, 0.68), (0.17, 0.68), (0.21, 0.86), (0.1, 0.96), (-0.1, 0.96), (-0.21, 0.86)]      # (z, y): the trunnion's seat


def frame():
    """The cart: an open bed (centre trail, a side beam under each cheek, two cross-members), an A-frame cheek each side with the trunnion bearing at
    its apex, the push bar on two raked rails, the shell crate on the stern."""
    S.mass("hull", T_BED, plan(0.2, [(0.13, -0.72), (0.13, 0.42)]) + plan(0.35, [(0.22, -0.84), (0.22, 0.54)]))   # centre trail
    for z, w in ((0.5, 0.12), (-0.78, 0.3)):                 # cross-members: the stern one carries the crate
        S.box("hull", "iron_dk", (0, 0.28, z), (1.06, 0.1, w), bevel=0.025)
    p = along(TRUNNION)
    for s in (-1, 1):
        x = s * CHEEK_X
        S.loft("hull", T_BED, [((x, 0.31, -0.93), 0.05, 0.03), ((x, 0.29, -0.82), 0.07, 0.07), ((x, 0.29, 0.6), 0.07, 0.07),
                               ((x, 0.31, 0.72), 0.05, 0.03)], shape="rect", side=X, front=Y, axis=Z)      # longarina
        for zf in (0.56, -0.56):                             # an open A-frame: two raked legs under a saddle block
            S.loft("hull", "iron", [((x, 0.3, zf), 0.05, 0.11), ((x, 0.82, zf * 0.12), 0.05, 0.08)], shape="rect", side=X, front=Z)
        S.hull("hull", "iron", [(x + k * 0.06, y, z) for z, y in SADDLE for k in (-1, 1)])
        S.lathe("hull", "gold", (s * 0.55, p[1], p[2]), (s * 0.66, p[1], p[2]), [(0.15, 0), (0.15, 0.6), (0.1, 1.0)], sides=8)   # mancal
        S.loft("hull", "iron", [((s * CHEEK_X, 0.32, -0.66), 0.045, 0.06), ((s * CHEEK_X, BAR_Y, BAR_Z), 0.04, 0.05)], shape="rect")
    S.lathe("hull", "iron_dk", (-0.6, BAR_Y, BAR_Z), (0.6, BAR_Y, BAR_Z), [(0.045, 0), (0.045, 1)], sides=6)
    S.lathe("hull", "wood_lt", (-0.34, BAR_Y, BAR_Z), (0.34, BAR_Y, BAR_Z), [(0.05, 0), (0.07, 0.1), (0.07, 0.9), (0.05, 1)], sides=6)
    S.box("hull", T_WOOD, (0, 0.49, -0.78), (0.62, 0.26, 0.24), bevel=0.035)                             # caixa de projeteis
    S.lathe("hull", "red", (0.14, 0.6, -0.78), (0.14, 0.73, -0.78), [(0.1, 0), (0.09, 0.4), (0.0, 1.0)], sides=6)   # ponta de projetil
    for z in (0.5, -0.5):                                                                              # eixos
        S.lathe("hull", "iron_sh", (-WHEEL_X, WHEEL_R, z * 0.84), (WHEEL_X, WHEEL_R, z * 0.84), [(0.05, 0), (0.05, 1)], sides=6)


def wheel(bone, s, z):
    """Iron wheel: tyre with chamfered shoulders, a lighter dished face, a gold hub, five fat lugs on the rim and one
    off-centre rivet (without them the turn of a ten-sided disc does not show)."""
    r = WHEEL_R
    a, b = Vector((s * (WHEEL_X - 0.07), r, z)), Vector((s * (WHEEL_X + 0.07), r, z))
    S.lathe(bone, "tyre", a, b, [(r * 0.8, 0), (r, 0.18), (r, 0.82), (r * 0.8, 1)], sides=10)
    S.lathe(bone, "barrel", a, b, [(r * 0.66, 0.9), (r * 0.66, 1.2), (r * 0.5, 1.3)], sides=8)
    S.lathe(bone, "gold", a, b, [(0.08, 1.2), (0.08, 1.4), (0.05, 1.5)], sides=6)
    S.box(bone, "gold", (b.x + s * 0.035, r + 0.1, z + 0.06), (0.05, 0.07, 0.07), bevel=0)
    for i in range(5):
        t = 2 * math.pi * i / 5
        out, tang = Vector((0, math.cos(t), math.sin(t))), Vector((0, -math.sin(t), math.cos(t)))
        S.box(bone, "barrel", a.lerp(b, 0.5) + out * r, (0.15, 0.07, 0.12), bevel=0, axes=(X, out, tang))


# ---------------------------------------------------------------- the crew's shared build
HIP_Y, KNEE_Y = 0.66, 0.42
FACE = [(0.19, 0.0), (0.15, 0.17), (0.0, 0.215), (-0.15, 0.17), (-0.19, 0.0), (-0.13, -0.17), (0.13, -0.17)]        # metres


def boots_legs(who, cx, cz, leg, gap):
    """Short dwarf legs: thigh into a knee ball, shin that ends in the boot (a tone split with a clean cap), a foot
    lofted toe-forward on a dark sole. The boot rides the shin bone (there is no foot bone)."""
    for side, s in (("L", 1), ("R", -1)):
        x, calf, femur = cx + s * gap, f"{who}.calf.{side}", f"{who}.femur.{side}"
        hip, knee, foot = Vector((x, HIP_Y + 0.02, cz)), Vector((x, KNEE_Y, cz + 0.02)), Vector((x, 0.05, cz))
        S.limb(femur, leg, hip, knee, (0.18, 0.19), (0.15, 0.16), sides=6)
        S.joint(calf, leg, knee, 0.15, 0.15, grow=1.08, n=10)
        shin = S.limb(calf, leg, knee, foot, 0.15, 0.17, sides=6)
        S.split(shin, (x, 0.31, cz), (0, -1, 0), tone="boot")
        S.loft(calf, "boot", [((x, 0.1, cz - 0.17), 0.12, 0.07), ((x, 0.12, cz - 0.02), 0.17, 0.11), ((x, 0.11, cz + 0.24), 0.16, 0.09),
                              ((x, 0.08, cz + 0.38), 0.1, 0.05)], sides=6, axis=Z, side=X, front=Y)
        S.loft(calf, "sole", [((x, 0.03, z), w, 0.03) for z, w in ((cz - 0.18, 0.12), (cz - 0.1, 0.17), (cz + 0.26, 0.17), (cz + 0.39, 0.1))],
               shape="rect", side=X, front=Y, axis=Z)


def leg_bones(who, cx, cz, gap):
    out = []
    for side, s in (("L", 1), ("R", -1)):
        x = cx + s * gap
        out += [(f"{who}.femur.{side}", f"{who}.hips", (x, HIP_Y, cz), (x, KNEE_Y, cz + 0.02)),
                (f"{who}.calf.{side}", f"{who}.femur.{side}", (x, KNEE_Y, cz + 0.02), (x, 0.04, cz))]
    return out


def face(bone, cx, cz, y0, y1, r):
    """A sculpted head: narrow jaw, cheeks, flat back of the skull, and a nose."""
    k = r / 0.19
    rows = ((y0, 0.62), (y0 + (y1 - y0) * 0.45, 1.0), (y1, 0.95))
    S.loft(bone, "skin", [((cx, y, cz + 0.02), [(a * k * m, b * k * m) for a, b in FACE]) for y, m in rows], axis=Y)
    yn, zn = y0 + (y1 - y0) * 0.62, cz + 0.02 + 0.2 * k
    S.hull(bone, "skin_dk", [(cx - 0.05, yn - 0.05, zn), (cx + 0.05, yn - 0.05, zn), (cx, yn + 0.05, zn), (cx, yn - 0.04, zn + 0.09)])


def cap(bone, tone, sh, el, r):
    """A shoulder cap turned on the arm's own line: a dome over the pivot that flares into a short sleeve the upper
    arm slides in (regular facets, where a ball hull came out lumpy)."""
    d = (el - sh).normalized()
    S.lathe(bone, tone, sh - d * r * 0.95, sh + d * r * 0.5, [(r * 0.4, 0.0), (r * 0.95, 0.3), (r * 1.15, 1.0)], sides=6)


def beard(bone, tone, cx, cz, pts):
    """A beard as one faceted wedge: pts = (half width, y, z forward of the head), mirrored."""
    S.hull(bone, tone, [(cx + s * x, y, cz + z) for x, y, z in pts for s in (-1, 1)])


def brodie(bone, cx, cz, y):
    """Capacete de aço claro: aba larga caída, copa baixa arredondada, a aba por baixo um tom abaixo."""
    S.lathe(bone, T_HELMET, (cx, y - 0.02, cz), (cx, y + 0.19, cz),
            [(0.2, 0.0), (0.29, 0.03), (0.3, 0.1), (0.215, 0.24), (0.2, 0.5), (0.14, 0.85), (0.0, 1.0)], sides=10)


def kettle(bone, cx, cz, y):
    """Chapéu de latão claro de copa chata com faixa escura: outro capacete, para o segundo tripulante não se
    confundir com o primeiro."""
    S.lathe(bone, T_BRASS, (cx, y - 0.02, cz), (cx, y + 0.23, cz),
            [(0.18, 0.0), (0.275, 0.04), (0.27, 0.12), (0.2, 0.2), (0.19, 0.5), (0.16, 0.88), (0.1, 1.0)], sides=10)
    S.lathe(bone, "iron_dk", (cx, y - 0.02, cz), (cx, y + 0.23, cz), [(0.205, 0.2), (0.21, 0.24), (0.205, 0.46), (0.19, 0.5)], sides=10)


# ---------------------------------------------------------------- o municiador (ld): ao lado da boca do tubo
LX, LZ = 1.2, 0.2
SHELL_Y, SHELL_Z = 1.0, LZ + 0.36                    # o projétil atravessado no peito, a ogiva para a esquerda dele
SHELL_TAIL, SHELL_NOSE = (LX - 0.48, SHELL_Y, SHELL_Z), (LX + 0.5, SHELL_Y, SHELL_Z)
SHELL_HEAD = (LX - 0.2, SHELL_Y, SHELL_Z)            # a cabeça do osso: 0,28 à frente do culote, 0,70 atrás da ponta
GRIP = {s: (LX + s * 0.27, SHELL_Y - 0.18, SHELL_Z) for s in (1, -1)}
L_SHOULDER, L_ELBOW = (0.4, 1.18, 0.0), (0.48, 0.86, -0.04)
LD = S.body([(0.5, 0.27, 0.21, 0.21), (0.66, 0.35, 0.26, 0.25), (0.84, 0.37, 0.28, 0.26), (1.0, 0.38, 0.27, 0.25),
             (1.18, 0.47, 0.29, 0.28), (1.27, 0.4, 0.25, 0.25), (1.33, 0.2, 0.16, 0.16)], origin=(LX, 0, LZ))


def shell():
    """Projétil: estojo de latão, corpo de ferro, colar claro e ogiva vermelho-alaranjada (o colar claro solta a ogiva
    do disco vermelho de time). É também a cabeça 3D do tiro (projectiles.py, visual human-mortar-shell): the original's
    lengths, radii and tone order, turned as four parts with a rounded base and an ogive that curves to its point."""
    a, b = SHELL_TAIL, (SHELL_TAIL[0] + 1.0, SHELL_Y, SHELL_Z)
    S.lathe("ld.shell", "gold", a, b, [(0.11, 0.0), (0.155, 0.08), (0.15, 0.3)], sides=8)
    S.lathe("ld.shell", "iron_dk", a, b, [(0.148, 0.28), (0.145, 0.56)], sides=8)
    S.lathe("ld.shell", "white", a, b, [(0.17, 0.54), (0.17, 0.64)], sides=8)
    S.lathe("ld.shell", "red", a, b, [(0.17, 0.62), (0.13, 0.8), (0.03, 0.98)], sides=8)


def loader():
    """O tripulante grande, no cáqui da raça e de capacete claro: one khaki trunk, the apron as its big pale mass (the
    skirt all round the hips as the original has it, a bib on the chest, each on its own bone, lapped at the waist), the ammunition pack, arms
    with shoulder and elbow joints and the palms under the shell."""
    cx, cz = LX, LZ
    boots_legs("ld", cx, cz, "brown", 0.15)
    S.loft("ld.hips", ("apron", "apron", "apron_dk"), [LD(t) for t in (0.5, 0.66, 0.86)], sides=10, **LD.frame)
    S.loft("ld.chest", "khaki", [LD(t) for t in (0.82, 1.0, 1.18, 1.27, 1.33)], sides=10, **LD.frame)
    S.plate("ld.chest", "apron", LD, [(-0.22, 0.83), (0.22, 0.83), (0.18, 1.15), (-0.18, 1.15)], lift=0.045)
    S.box("ld.chest", T_WOOD, (cx, 1.06, cz - 0.36), (0.44, 0.36, 0.22), bevel=0.04)                  # mochila de munição
    for s in (-1, 1):
        S.lathe("ld.chest", "red", (cx + s * 0.11, 1.22, cz - 0.36), (cx + s * 0.11, 1.37, cz - 0.36), [(0.085, 0), (0.07, 0.4), (0.0, 1.0)], sides=6)
    for side, s in (("L", 1), ("R", -1)):
        sh, el = (Vector((cx + s * p[0], p[1], cz + p[2])) for p in (L_SHOULDER, L_ELBOW))
        g = Vector(GRIP[s])
        cap(f"ld.bicep.{side}", "khaki_lt", sh, el, 0.18)
        S.limb(f"ld.bicep.{side}", "khaki", sh, el, 0.17, 0.14, sides=6)
        S.joint(f"ld.wrist.{side}", "khaki_dk", el, 0.14, 0.14, grow=1.12, n=10)                      # dobra da manga
        S.limb(f"ld.wrist.{side}", "skin", el, g + Vector((s * 0.02, -0.02, -0.04)), 0.125, 0.095, sides=6)
        S.hull(f"ld.wrist.{side}", "skin", S.ball(g + Vector((0, -0.03, 0.01)), (0.09, 0.06, 0.14), n=10))   # palma por baixo
    shell()
    face("ld.nog", cx, cz, 1.26, 1.5, 0.2)
    beard("ld.nog", "beard", cx, cz, [(0.19, 1.38, 0.05), (0.13, 1.37, 0.21), (0.2, 1.27, 0.12), (0.0, 1.27, 0.3), (0.09, 1.16, 0.26), (0.0, 1.1, 0.24)])
    brodie("ld.nog", cx, cz, 1.44)


def loader_bones():
    cx, cz = LX, LZ
    out = [("ld.hips", "root", (cx, 0.62, cz), (cx, 0.82, cz)), ("ld.chest", "ld.hips", (cx, 0.82, cz), (cx, 1.28, cz)),
           ("ld.nog", "ld.chest", (cx, 1.28, cz + 0.02), (cx, 1.55, cz + 0.02)),
           ("ld.shell", "ld.chest", SHELL_HEAD, (SHELL_HEAD[0] + 0.4, SHELL_Y, SHELL_Z))]
    for side, s in (("L", 1), ("R", -1)):
        sh, el = ((cx + s * p[0], p[1], cz + p[2]) for p in (L_SHOULDER, L_ELBOW))
        g = GRIP[s]
        out += [(f"ld.bicep.{side}", "ld.chest", sh, el), (f"ld.wrist.{side}", f"ld.bicep.{side}", el, g),
                (f"ld.grip.{side}", "ld.shell", g, (g[0], g[1] + 0.1, g[2]))]
    return out + leg_bones("ld", cx, cz, 0.15)


# ---------------------------------------------------------------- o chefe de peça (gn): atrás, do outro lado
GX, GZ = -0.45, -1.3
GN = S.body([(0.5, 0.24, 0.19), (0.62, 0.29, 0.22), (0.76, 0.31, 0.23), (0.92, 0.37, 0.26, 0.25), (1.04, 0.34, 0.23),
             (1.12, 0.17, 0.15)], origin=(GX, 0, GZ))


def hammer(hx, cz):
    """Martelo em pé na mão direita: a thick shaft, a turned steel head with a flared gold face at each end."""
    S.lathe("gn.wrist.R", "wood", (hx, 0.2, cz + 0.08), (hx, 1.5, cz + 0.08), [(0.055, 0), (0.05, 1)], sides=6)
    a, b = (hx, 1.5, cz - 0.1), (hx, 1.5, cz + 0.26)
    S.lathe("gn.wrist.R", "steel", a, b, [(0.11, 0.2), (0.14, 0.27), (0.14, 0.73), (0.11, 0.8)], sides=8)
    S.lathe("gn.wrist.R", "gold", a, b, [(0.1, 0.0), (0.13, 0.06), (0.125, 0.24)], sides=8)
    S.lathe("gn.wrist.R", "gold", a, b, [(0.125, 0.76), (0.13, 0.94), (0.1, 1.0)], sides=8)


def gunner():
    """O segundo tripulante, diferente do primeiro: gibão de couro ferrugem, barba branca, chapéu de latão com faixa
    escura, martelo em pé na mão direita."""
    cx, cz = GX, GZ
    boots_legs("gn", cx, cz, "khaki_dk", 0.13)
    S.loft("gn.hips", "rust", [GN(t) for t in (0.5, 0.62, 0.78)], sides=10, **GN.frame)
    S.belt("gn.hips", "brown", GN, 0.63, 0.74, sides=10)                                             # cinto
    S.loft("gn.chest", "rust", [GN(t) for t in (0.74, 0.92, 1.04, 1.12)], sides=10, **GN.frame)
    for side, s in (("L", 1), ("R", -1)):
        x = cx + s * 0.38
        sh, el, wr = Vector((x, 1.04, cz)), Vector((x, 0.84, cz + 0.02)), Vector((x, 0.6, cz + 0.07))
        cap(f"gn.bicep.{side}", "rust", sh, el, 0.145)
        S.limb(f"gn.bicep.{side}", "rust_dk", sh, el, 0.13, 0.115, sides=6)                           # manga
        S.joint(f"gn.wrist.{side}", "khaki_dk", el, 0.115, 0.115, grow=1.12, n=10)                    # cotovelo
        S.limb(f"gn.wrist.{side}", "skin", el, wr.lerp(el, 0.3), 0.11, 0.095, sides=6)
        S.hull(f"gn.wrist.{side}", "skin", S.ball(wr + Vector((0, 0.03, 0)), (0.11, 0.09, 0.12), n=10))   # punho fechado
    hammer(cx - 0.38, cz)
    face("gn.nog", cx, cz, 1.03, 1.22, 0.17)
    beard("gn.nog", "white", cx, cz, [(0.17, 1.1, 0.04), (0.12, 1.1, 0.18), (0.2, 0.98, 0.1), (0.0, 0.98, 0.27), (0.1, 0.82, 0.2), (0.0, 0.76, 0.17)])
    kettle("gn.nog", cx, cz, 1.19)


def gunner_bones():
    cx, cz = GX, GZ
    out = [("gn.hips", "root", (cx, 0.6, cz), (cx, 0.76, cz)), ("gn.chest", "gn.hips", (cx, 0.76, cz), (cx, 1.06, cz)),
           ("gn.nog", "gn.chest", (cx, 1.06, cz + 0.02), (cx, 1.3, cz + 0.02))]
    for side, s in (("L", 1), ("R", -1)):
        x = cx + s * 0.38
        out += [(f"gn.bicep.{side}", "gn.chest", (x, 1.04, cz), (x, 0.84, cz + 0.02)),
                (f"gn.wrist.{side}", f"gn.bicep.{side}", (x, 0.84, cz + 0.02), (x, 0.6, cz + 0.07))]
    return out + leg_bones("gn", cx, cz, 0.13)


def make():
    frame()
    barrel()
    puff()
    loader()
    gunner()
    for bl, br, z in AXLES:
        wheel(bl, 1, z * 0.84)
        wheel(br, -1, z * 0.84)


def joints():
    out = {"head": ((0, PIVOT_Y, -0.1), (0, PIVOT_Y, 0.4))}
    for bl, br, z in AXLES:
        out[bl] = ((WHEEL_X - 0.07, WHEEL_R, z * 0.84), (WHEEL_X + 0.07, WHEEL_R, z * 0.84))
        out[br] = ((-WHEEL_X + 0.07, WHEEL_R, z * 0.84), (-WHEEL_X - 0.07, WHEEL_R, z * 0.84))
    return out


EXTRAS = [("bore", "head", along(1.0), along(1.1)), ("fx.flash", "head", PUFF, along(0.9)), *((bone, "head", PUFF, along(0.9)) for bone in SMOKES),
          *loader_bones(), *gunner_bones()]


# ---------------------------------------------------------------- os clipes da equipe (chaveados aqui: animate)
# Uma pose é {osso: (arfagem, guinada, rolagem[, dx, dy, dz])}: graus em torno de x (o alto tomba para a frente), de y
# (a frente vira para a esquerda) e de z (o lado esquerdo sobe), e metros, tudo nos eixos da família e no quadro do
# pai; uma trilha é [(quadro, valores)], suavizada entre as chaves. Os controles do projétil: "ik" (as mãos presas nele),
# "w" (0 = no peito, 1 = no alvo do clipe: a boca do tubo ou o chão), "slide" (0 = sobre a boca, 1 = no fundo do tubo),
# "size" (GONE = no ar).
AXIS = Vector(MUZZLE) - Vector(BREECH)
TUBE = AXIS.length
AXIS.normalize()
CONTACT, ATTACK_END, DEATH_END = 29, 64, 44
OVER, DEEP = 0.42, -0.85        # a cabeça do osso do projétil ao longo do eixo, a partir da boca: apresentado, engolido
SIDES = (("L", 1), ("R", -1))
STAND = {"ld.hips": (0, -55, 0), "gn.hips": (0, 0, 0)}      # a espera: o municiador meio virado para o tubo


def tracks(table, f):
    return {name: ease([(k, pad(v) if "." in name or name in ("head", "hull", "root") else v) for k, v in tr], f)
            for name, tr in table.items()}


def crouch(who, k):
    """As pernas dobradas para o quadril descer 0,15 k com as botas no lugar."""
    return {**{f"{who}.femur.{side}": (-50 * k, 0, 0) for side, _ in SIDES}, **{f"{who}.calf.{side}": (85 * k, 0, 0) for side, _ in SIDES}}


def recoil(d):
    return (0, 0, 0, *(AXIS * d))


def wisp(d, side, up):
    """Uma bolinha de fumaça a d do fundo do tubo ao longo do eixo, `side` metros para o lado e `up` acima dali."""
    return (0, 0, 0, *(AXIS * d + Vector((side, up, 0))))


LOADER = {
    # o municiador sai do lado do tubo, vai à frente da roda e entra (1-9), apresenta o projétil (até 13), solta-o (15-19) e
    # recua para TRÁS da boca, ao lado da culatra, abaixado, antes do contato: a câmera de partida sobe a tela com a
    # altura, e quem fica ao lado da boca fica debaixo do tiro que sai; atrás dela, não, olhe a unidade para onde olhar
    "ld.hips": [(1, (0, -55, 0)), (5, (0, -70, 0, -0.08, 0, 0.45)), (9, (0, -90, 0, -0.46, 0, 0.7)), (16, (3, -90, 0, -0.46, 0, 0.7)),
                (22, (0, -30, 0, -0.1, -0.04, 0.0)), (28, (0, 10, 0, -0.05, -0.13, -0.75)), (42, (0, 10, 0, -0.05, -0.13, -0.75)),
                (54, (0, -55, 0, 0, -0.05, 0)), (64, (0, -55, 0))],
    "ld.femur.L": [(1, (0, 0, 0)), (3, (-28, 0, 0)), (5, (10, 0, 0)), (7, (-24, 0, 0)), (9, (0, 0, 0)), (16, (0, 0, 0)), (18, (20, 0, 0)),
                   (21, (-18, 0, 0)), (24, (18, 0, 0)), (28, (-43, 0, 0)), (42, (-43, 0, 0)), (46, (-10, 0, 0)), (50, (-30, 0, 0)),
                   (54, (-17, 0, 0)), (64, (0, 0, 0))],
    "ld.femur.R": [(1, (0, 0, 0)), (3, (14, 0, 0)), (5, (-24, 0, 0)), (7, (12, 0, 0)), (9, (0, 0, 0)), (16, (0, 0, 0)), (18, (-15, 0, 0)),
                   (21, (20, 0, 0)), (24, (-15, 0, 0)), (28, (-43, 0, 0)), (42, (-43, 0, 0)), (46, (-30, 0, 0)), (50, (-8, 0, 0)),
                   (54, (-17, 0, 0)), (64, (0, 0, 0))],
    "ld.calf.L": [(1, (0, 0, 0)), (3, (30, 0, 0)), (5, (0, 0, 0)), (7, (25, 0, 0)), (9, (0, 0, 0)), (16, (0, 0, 0)), (19, (30, 0, 0)),
                  (22, (5, 0, 0)), (25, (30, 0, 0)), (28, (74, 0, 0)), (42, (74, 0, 0)), (54, (28, 0, 0)), (64, (0, 0, 0))],
    "ld.calf.R": [(3, (0, 0, 0)), (5, (30, 0, 0)), (7, (0, 0, 0)), (16, (0, 0, 0)), (21, (30, 0, 0)), (24, (5, 0, 0)), (28, (74, 0, 0)),
                  (42, (74, 0, 0)), (54, (28, 0, 0)), (64, (0, 0, 0))],
    "ld.chest": [(1, (0, 0, 0)), (6, (-8, 0, 0)), (13, (27, 0, 0)), (16, (28, 0, 0)), (22, (15, 10, 0)), (28, (32, 30, 0)), (42, (34, 30, 0)),
                 (48, (10, 15, 0)), (54, (8, 0, 0)), (64, (0, 0, 0))],
    "ld.nog": [(1, (0, 0, 0)), (6, (-8, 0, 0)), (13, (-16, 0, 0)), (16, (-16, 0, 0)), (22, (5, 0, 0)), (28, (28, 0, 0)), (42, (24, 0, 0)),
               (54, (4, 0, 0)), (64, (0, 0, 0))],
    "ld.bicep.L": [(1, (0, 0, 0)), (16, (-60, 0, 10)), (22, (-80, 0, 0)), (28, (-105, 0, -8)), (42, (-105, 0, -8)), (51, (0, 0, 0))],
    "ld.wrist.L": [(16, (0, 0, 0)), (28, (-35, 0, 0)), (42, (-35, 0, 0)), (51, (0, 0, 0))],
    # a mão direita vai por cima do ombro à mochila de munição antes de o projétil novo aparecer no peito
    "ld.bicep.R": [(1, (0, 0, 0)), (16, (-60, 0, -10)), (22, (-80, 0, 0)), (28, (-105, 0, 8)), (42, (-105, 0, 8)), (47, (-165, 0, 8)),
                   (51, (-165, 0, 8)), (56, (0, 0, 0))],
    "ld.wrist.R": [(16, (0, 0, 0)), (28, (-35, 0, 0)), (42, (-35, 0, 0)), (47, (-85, 0, 0)), (51, (-85, 0, 0)), (56, (0, 0, 0))],
    "ik": [(1, (1.0,)), (15, (1.0,)), (17, (0.0,)), (53, (0.0,)), (57, (1.0,))],
    "w": [(5, (0.0,)), (13, (1.0,))],
    "slide": [(15, (0.0,)), (19, (1.0,))],
}
# o resto do tiro, escrito com o contato no quadro 25 e levado ao 29 (late): o chefe de peça e o morteiro
REST = {
    "gn.hips": [(1, (0, 0, 0)), (24, (0, 0, 0)), (27, (0, 0, 0, 0, -0.13, -0.08)), (38, (0, 0, 0, 0, -0.13, -0.08)), (50, (0, 0, 0))],
    **{f"gn.femur.{side}": [(24, (0, 0, 0)), (27, (-43, 0, 0)), (38, (-43, 0, 0)), (50, (0, 0, 0))] for side, _ in SIDES},
    **{f"gn.calf.{side}": [(24, (0, 0, 0)), (27, (74, 0, 0)), (38, (74, 0, 0)), (50, (0, 0, 0))] for side, _ in SIDES},
    "gn.chest": [(1, (0, 0, 0)), (12, (-6, 0, 0)), (22, (-6, 0, 0)), (27, (28, 0, 0)), (38, (28, 0, 0)), (50, (0, 0, 0))],
    "gn.nog": [(1, (0, 0, 0)), (12, (-6, 25, 0)), (22, (-6, 25, 0)), (27, (26, 0, 0)), (38, (26, 0, 0)), (50, (0, 0, 0))],
    "gn.bicep.L": [(6, (0, 0, 0)), (13, (-165, 0, 0)), (21, (-165, 0, 0)), (25, (-50, 0, 0)), (28, (-125, 0, 10)), (38, (-125, 0, 10)), (50, (0, 0, 0))],
    "gn.wrist.L": [(21, (0, 0, 0)), (28, (-110, 0, 0)), (38, (-110, 0, 0)), (50, (0, 0, 0))],
    "gn.bicep.R": [(24, (0, 0, 0)), (27, (-25, 0, -12)), (38, (-25, 0, -12)), (50, (0, 0, 0))],
    # o tubo recua no próprio eixo e o carrinho é jogado para trás sobre as rodas, que rolam e voltam
    "head": [(24, recoil(0.0)), (25, recoil(-0.36)), (27, recoil(-0.4)), (33, recoil(0.04)), (38, recoil(0.0))],
    "hull": [(24, (0, 0, 0)), (25, (-4, 0, 0, 0, -0.07, -0.1)), (28, (1.5, 0, 0, 0, 0.02, -0.14)), (38, (0, 0, 0))],
    **{f"wheel{i}": [(24, (0, 0, 0)), (27, (-30, 0, 0)), (38, (0, 0, 0))] for i in (1, 2, 3, 4)},
    # clarão (3 quadros) e fumaça (três bolinhas, uma atrás da outra, 0,3 s ao todo) saem de dentro do tubo para a
    # frente da boca: a fumaça fica junto dela, sobe um pouco e abre para os lados, encolhe e volta para dentro
    "fx.flash": [(24, recoil(0.0)), (25, recoil(1.0)), (27, recoil(1.15)), (28, recoil(1.15)), (29, recoil(0.0))],
    "fx.smoke": [(24, recoil(0.0)), (25, recoil(1.0)), (30, wisp(1.1, 0.0, 0.3)), (31, recoil(0.0))],
    "fx.smoke2": [(25, recoil(0.0)), (26, wisp(1.0, 0.12, 0.05)), (31, wisp(1.1, 0.24, 0.4)), (32, recoil(0.0))],
    "fx.smoke3": [(26, recoil(0.0)), (27, wisp(1.0, -0.1, 0.1)), (31, wisp(1.05, -0.22, 0.5)), (32, recoil(0.0))],
}
LATE = 4


def late(table):
    return {name: [(k + LATE if k >= 21 else k, v) for k, v in track] for name, track in table.items()}


ATTACK = {**LOADER, **late(REST)}
SIZES = late({"fx.flash": [(24, (1.0,)), (25, (7.0,)), (27, (5.0,)), (28, (0.3,)), (29, (1.0,))],
              "fx.smoke": [(24, (1.0,)), (25, (4.0,)), (27, (4.5,)), (30, (1.8,)), (31, (1.0,))],
              "fx.smoke2": [(25, (1.0,)), (26, (3.2,)), (28, (3.6,)), (31, (1.6,)), (32, (1.0,))],
              "fx.smoke3": [(26, (1.0,)), (27, (2.6,)), (29, (2.8,)), (31, (1.4,)), (32, (1.0,))]})
DEATH = {
    "head": [(1, (0, 0, 0)), (8, (6, 0, 0)), (20, (64, 0, 0)), (24, (56, 0, 0)), (28, (64, 0, 0))],
    "hull": [(8, (0, 0, 0)), (20, (0, 0, 8, 0, 0.04, 0)), (23, (0, 0, 6, 0, 0.04, 0)), (26, (0, 0, 8, 0, 0.04, 0))],
    "wheel2": [(8, (0, 0, 0)), (16, (0, 20, 30, -0.3, -0.05, 0.15)), (24, (0, 30, 85, -0.6, -0.09, 0.3)), (27, (0, 30, 76, -0.62, -0.07, 0.3)),
               (30, (0, 30, 85, -0.63, -0.09, 0.3))],
    "ld.hips": [(1, (0, -55, 0)), (8, (-12, -45, 0, 0.08, 0, 0)), (22, (-88, -30, 0, 0.4, -0.33, 0.1)), (25, (-83, -30, 0, 0.4, -0.31, 0.1)),
                (29, (-88, -30, 0, 0.4, -0.33, 0.1))],
    "ld.chest": [(1, (0, 0, 0)), (8, (-10, 0, 0)), (22, (0, 0, 0))],
    "ld.nog": [(1, (0, 0, 0)), (8, (-15, 0, 0)), (22, (-4, 0, 0))],
    "ld.femur.L": [(1, (0, 0, 0)), (10, (-25, 0, 0)), (22, (6, 0, 8))],
    "ld.femur.R": [(1, (0, 0, 0)), (10, (10, 0, 0)), (22, (-12, 0, -8))],
    "ld.calf.R": [(10, (0, 0, 0)), (22, (30, 0, 0))],
    **{f"ld.bicep.{side}": [(1, (0, 0, 0)), (9, (-80, 0, s * 20)), (22, (-15, 0, s * 60))] for side, s in SIDES},
    **{f"ld.wrist.{side}": [(9, (0, 0, 0)), (22, (25, 0, 0))] for side, s in SIDES},
    "ik": [(4, (1.0,)), (8, (0.0,))],
    "w": [(4, (0.0,)), (18, (1.0,))],
    # o chefe de peça cai de costas para trás e para fora: longe da culatra, que sobe e recua quando o tubo tomba
    "gn.hips": [(1, (0, 0, 0)), (9, (-10, 10, 0, -0.05, -0.05, -0.12)), (24, (-88, 25, 0, -0.25, -0.35, -0.45)),
                (27, (-83, 25, 0, -0.25, -0.33, -0.45)), (30, (-88, 25, 0, -0.25, -0.35, -0.45))],
    **{f"gn.femur.{side}": [(1, (0, 0, 0)), (9, (-22, 0, 0)), (24, (8, 0, s * 8))] for side, s in SIDES},
    **{f"gn.calf.{side}": [(1, (0, 0, 0)), (9, (30, 0, 0)), (24, (12, 0, 0))] for side, _ in SIDES},
    "gn.nog": [(9, (0, 0, 0)), (24, (-6, 20, 0))],
    "gn.bicep.L": [(1, (0, 0, 0)), (9, (-60, 0, 20)), (24, (-20, 0, 60))],
    "gn.bicep.R": [(1, (0, 0, 0)), (9, (-40, 0, -20)), (24, (-25, 0, -75))],
}
GROUND = ((LX + 0.5, 0.17, LZ + 0.95), (-1.0, 0.0, 0.3))      # onde o projétil largado na morte fica: cabeça do osso, direção


def attack(f, _first, _last):
    pose = tracks(ATTACK, f)
    ctl = {k: pose.pop(k)[0] for k in ("ik", "w", "slide")}
    if f >= CONTACT:        # no ar; outro sai da mochila com o municiador abaixado
        ctl.update(w=0.0, size=ease([(51, (H.GONE,)), (55, (1.0,))], f)[0])
    return pose, {**ctl, "goal": "tube", "sizes": {name: ease(track, f)[0] for name, track in SIZES.items()}}


def death(f, _first, _last):
    pose = tracks(DEATH, f)
    return pose, {"ik": pose.pop("ik")[0], "w": pose.pop("w")[0], "goal": "ground"}


def steps(who, a, stride=26.0):
    """Um passo por meia volta: a coxa vai e volta, o joelho dobra na perna que avança, o quadril sobe e desce."""
    out = {f"{who}.femur.L": (-stride * math.sin(a), 0, 0), f"{who}.femur.R": (stride * math.sin(a), 0, 0),
           f"{who}.calf.L": (38 * max(0.0, math.cos(a)), 0, 0), f"{who}.calf.R": (38 * max(0.0, -math.cos(a)), 0, 0)}
    return out, 0.025 * math.cos(2 * a) - 0.02


def walk(f, first, last):
    a = 2 * math.pi * (f - first) / (last - first + 1)
    pose, bob = steps("ld", a)
    pose.update({"ld.hips": (0, 0, 0, 0, bob, 0), "ld.chest": (6, 4 * math.sin(a), 0), "ld.nog": (-4, -4 * math.sin(a), 0)})
    b = a + 2.2
    legs, bob = steps("gn", b, 24.0)
    pose.update(legs)
    # o chefe de peça empurra: inclinado para a frente, a mão esquerda na barra de trás, o martelo ao lado
    pose.update({"gn.hips": (0, 0, 0, 0, bob, 0), "gn.chest": (14, 3 * math.sin(b), 0), "gn.nog": (-10, 0, 0),
                 "gn.bicep.L": (-85 - 60 * bob, 0, 0), "gn.bicep.R": (-6 * math.sin(b), 0, 0)})
    pose.update({f"wheel{i}": (math.degrees(a), 0, 0) for i in (1, 2, 3, 4)})
    return pose, {"ik": 1.0}


def idle(f, first, last):
    """A espera, com movimento no chão (a câmera de partida não vê o que sobe e desce): o municiador gira entre o tubo
    e a frente e troca o peso de perna com o projétil, o chefe de peça vira para os lados e balança o martelo para fora."""
    a = 2 * math.pi * (f - first) / (last - first + 1)
    look, sway = math.sin(a), math.sin(2 * a)
    pose = {"ld.hips": (0, -55 + 30 * look, 0, 0.05 * sway, 0, 0.04 * look), "ld.chest": (3 * sway, 12 * look, 0),
            "ld.nog": (0, 20 * look, 0), "ld.femur.L": (0, 0, -4 * sway), "ld.femur.R": (0, 0, -4 * sway),
            "gn.hips": (0, -25 * look, 0, -0.04 * sway, 0, 0), "gn.chest": (2 * sway, -10 * look, 0),
            "gn.nog": (0, -22 * math.sin(a + 0.6), 0), "gn.femur.L": (0, 0, 3 * sway), "gn.femur.R": (0, 0, 3 * sway),
            "gn.bicep.R": (-10 * max(0.0, look), 0, -22 * max(0.0, look)), "gn.bicep.L": (14 * sway, 0, 4)}
    return pose, {"ik": 1.0}


def spell(f, first, last):
    """A folga da espera (o Mortar não lança nada): o chefe de peça bate duas vezes o martelo, o municiador ajeita o
    projétil no peito."""
    t = (f - first) / (last - first)
    k = math.sin(math.pi * t) ** 0.5
    tap = max(0.0, math.sin(4 * math.pi * t)) * k
    pose = {"ld.hips": STAND["ld.hips"], "ld.chest": (-7 * k, 10 * k, 0), "ld.nog": (0, 30 * k, 0),
            "gn.hips": STAND["gn.hips"], "gn.chest": (6 * k, 0, 0), "gn.nog": (10 * k, 20 * k, 0),
            "gn.bicep.R": (-35 * k - 30 * tap, 0, 0), "gn.wrist.R": (-20 * k + 45 * tap, 0, 0)}
    return pose, {"ik": 1.0}


# clipe -> (a pose do quadro, os ossos da família que ele toma, o último quadro quando o clipe é todo daqui)
CLIPS = {"idle": (idle, (), None), "spell": (spell, (), None), "walk": (walk, ("wheel1", "wheel2", "wheel3", "wheel4"), None),
         "attack": (attack, None, ATTACK_END), "death": (death, None, DEATH_END)}


def shell_goal(ctl):
    """(cabeça do osso, direção da ogiva) do projétil no alvo do clipe, no espaço do esqueleto."""
    if ctl.get("goal") == "ground":
        return H.to_blender(GROUND[0]), H.to_blender(GROUND[1]).normalized()
    d = OVER + (DEEP - OVER) * ctl.get("slide", 0.0)
    return H.to_blender(Vector(MUZZLE) + AXIS * d), H.to_blender(AXIS)


def bake(arm, act, rest, mine, cons):
    """As poses do clipe quadro a quadro: {quadro: {osso: matriz de pose}} com as mãos já resolvidas (IK lida e
    guardada como giro), e o maior erro de mão do clipe."""
    pose_at, taken, end = CLIPS[act.name]
    first, last = (int(round(v)) for v in act.frame_range)
    own = set(mine) | (set(rest) if taken is None else set(taken))
    H._drop_keys(act, own)
    last = end or last
    arm.animation_data.action = act
    bones, out, miss = arm.pose.bones, {}, 0.0
    hands = [f"ld.{part}.{side}" for side, _ in SIDES for part in ("bicep", "wrist")]
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        pose, ctl = pose_at(f, first, last)
        for name in own:
            bones[name].matrix_basis = basis(rest[name], pose.get(name, STAND.get(name, ())))
        for c in cons:
            c.influence = ctl.get("ik", 0.0)
        bpy.context.view_layer.update()
        if ctl.get("w", 0.0) > 0.0:
            at, nose = shell_goal(ctl)
            carried = bones["ld.shell"].matrix.copy()
            q0 = carried.to_quaternion()
            q1 = (rest["ld.shell"].to_quaternion() @ Vector((0, 1, 0))).rotation_difference(nose) @ rest["ld.shell"].to_quaternion()
            world = q0.slerp(q1, ctl["w"]).to_matrix().to_4x4()
            world.translation = carried.translation.lerp(at, ctl["w"])
            bones["ld.shell"].matrix_basis = local(arm, rest, "ld.shell", world)
            bpy.context.view_layer.update()
        for name, size in {"ld.shell": ctl.get("size", 1.0), **ctl.get("sizes", {})}.items():
            bones[name].scale = (size, size, size)
        bpy.context.view_layer.update()
        frame = {name: bones[name].matrix_basis.copy() for name in own if name not in hands}
        for name in hands:        # pai antes do filho: o antebraço lê o braço já resolvido
            frame[name] = local(arm, rest, name, bones[name].matrix.copy())
        if ctl.get("ik", 0.0) >= 1.0:
            miss = max([miss] + [(bones[f"ld.wrist.{s}"].tail - bones[f"ld.grip.{s}"].head).length for s, _ in SIDES])
        out[f] = frame
    return out, miss


def animate(arm):
    """Chaveia a equipe (e, no tiro e na morte, o morteiro todo) sobre os clipes da família."""
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    mine = [name for name in rest if name.startswith(("ld.", "gn.", "fx."))]
    cons = []
    for side, _ in SIDES:
        c = arm.pose.bones[f"ld.wrist.{side}"].constraints.new("IK")
        c.target, c.subtarget, c.chain_count = arm, f"ld.grip.{side}", 2
        cons.append(c)
    acts = [act for act in bpy.data.actions if act.name in CLIPS]
    baked = {act.name: bake(arm, act, rest, mine, cons) for act in acts}
    for (side, _), c in zip(SIDES, cons):
        arm.pose.bones[f"ld.wrist.{side}"].constraints.remove(c)
    for act in acts:
        frames, miss = baked[act.name]
        key(arm, act, frames, CONTACT if act.name == "attack" else None)
        print(f"HMTM {act.name}: frames={tuple(int(v) for v in act.frame_range)} hand_miss={miss:.3f}", flush=True)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


H.build("hmtm", "vehicle", PALETTE, make, joints(), extras=EXTRAS, keyed=animate)
