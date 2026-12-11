"""Gyrocopter (h06R, family aircraft), geometry standard v2: the heavy form of the Roterothopter (h06Q), the same
dwarf-flown seaplane (ochre fuselage, olive wings, bald bearded pilot in goggles, floats, red-tipped fin) with what
is the Gyrocopter's own: the derrick mast and the big yellow X rotor over the cockpit, two dark engine nacelles on
the stub wings, shark-mouth log floats and a twin machine gun in place of the revolver.

    UNIT_SCRIPT=tools/v2/units/h06R.py OUT_ID=h06R-v2 tools/blender/hand_review.sh h06R aircraft

Joints, the death's loose rotor (crashed) and the build call are the original's (tools/blender/units/h06R.py).
Construction: fuselage and tail boom in ONE skin of drawn sections (three tones by facet), bronze nose cap, wings and
tail drawn in plan, turned nacelles with an open brass intake, floats in one pointed skin with a red jaw, a mast of
four legs round a dark core, narrow gunmetal blades with yellow tips on iron root arms, a twin gun with turned jackets and open muzzles.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402
from mathutils import Quaternion, Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "ochre_lt": 0xB8995C, "ochre": 0x977A46, "ochre_dk": 0x7A6038,          # fuselage: painted metal, off skin
    "bronze_lt": 0x9C6B38, "bronze": 0x80552C, "bronze_dk": 0x5C3C22,       # nose cap
    "olive_lt": 0x8C9458, "olive": 0x6C7446, "olive_dk": 0x4C5234,          # wings and tailplane
    "yel_lt": 0xF4C22C, "yel": 0xD9A21C, "yel_dk": 0xA87A14,                # rotor: hazard yellow
    "brass": 0xD2A030, "brass_dk": 0x9A7222,
    "iron_lt": 0x7C8590, "iron": 0x5C646E, "iron_dk": 0x3E444C,             # mast, gearbox
    "coal_lt": 0x4E4A4C, "coal": 0x38353A, "coal_dk": 0x29272B,             # nacelles
    "wood_lt": 0xB86238, "wood": 0x9A4A2A, "wood_dk": 0x6E3420,             # floats
    "red": 0xB02A28, "teeth": 0xECE8D8,
    "jacket": 0x542C2A, "jacket_dk": 0x402022, "shirt": 0x8FB4CF, "skin": 0xE0A090, "beard": 0xA8672C,
    "cyan": 0x30D0F0, "gun_lt": 0x48505A, "gun": 0x30363E, "grey": 0x8A9098, "steel": 0x9AA2AC, "bore": 0x1C1A20,
    "well": 0x2A2422,
}
OCHRE = ("ochre_lt", "ochre", "ochre")       # the boom's lower facets would mottle with a third tone
BRONZE = ("bronze_lt", "bronze", "bronze_dk")
OLIVE = ("olive_lt", "olive", "olive_dk")
YELLOW = ("yel_lt", "yel", "yel_dk")
IRON = ("iron_lt", "iron", "iron_dk")
COAL = ("coal_lt", "coal", "coal_dk")
WOOD = ("wood_lt", "wood", "wood_dk")
GUN = ("gun_lt", "gun", "gun")
BLADE = ("iron", "iron_dk", "iron_dk")

YC = 1.6             # eixo da fuselagem
HUB = (0, 3.1, -0.2)  # cubo do rotor
ROTOR_R = 2.6
TIP = 2.1           # where the blade turns yellow
NAC_X, NAC_Y = 0.83, 1.62
FLOAT_Y = 1.08
SEAT_Z = 0.3
GUN_X, GUN_Y = 0.15, 2.05
MAST_Z = -0.2
# fuselage section: flat deck, chamfered shoulders, keel
SECTION = [(1, 0.1), (0.8, 0.75), (0.35, 1), (-0.35, 1), (-0.8, 0.75), (-1, 0.1), (-0.85, -0.6), (-0.4, -1), (0.4, -1),
           (0.85, -0.6)]
# (z, y of the axis, half width, up, down), from the tail tip to the nose ring: one skin, the boom rising to the fin
SPINE = ((-1.66, 2.2, 0.05, 0.06, 0.05), (-1.3, 2.02, 0.1, 0.1, 0.09), (-0.95, 1.83, 0.16, 0.15, 0.13),
         (-0.55, 1.64, 0.27, 0.26, 0.24), (-0.1, YC, 0.41, 0.36, 0.34), (0.4, YC, 0.45, 0.36, 0.38),
         (0.9, YC, 0.4, 0.31, 0.34), (1.28, YC, 0.28, 0.22, 0.24))
JAW = [(1, 0.15), (0.75, -0.7), (0, -1), (-0.75, -0.7), (-1, 0.15)]
TEETH = [(1.04, 0.44), (1.04, 0.12), (-1.04, 0.12), (-1.04, 0.44)]


def plan(y, pts):
    """Points of a level outline at height y, mirrored: pts = (half width, z)."""
    return [(s * x, y, z) for x, z in pts for s in (-1, 1)]


def fuselage():
    S.loft("hull", OCHRE, [((0, y, z), w, up, dn) for z, y, w, up, dn in SPINE], axis=Z, side=X, front=Y, outline=SECTION)
    nose = ((1.26, 0.285, 0.225, 0.245), (1.46, 0.18, 0.15, 0.16), (1.57, 0.06, 0.05, 0.05), (1.6, 0.0, 0.0, 0.0))
    S.loft("hull", BRONZE, [((0, YC, z), w, up, dn) for z, w, up, dn in nose], axis=Z, side=X, front=Y, outline=SECTION)
    S.loft("hull", "brass", [((0, YC, z), w, up, dn) for z, w, up, dn in ((1.2, 0.32, 0.26, 0.28), (1.24, 0.335, 0.27, 0.29),
                                                                            (1.31, 0.31, 0.25, 0.27), (1.34, 0.27, 0.215, 0.235))],
           axis=Z, side=X, front=Y, outline=SECTION)
    # cockpit: a brass coaming round a dark well
    S.lathe("hull", "well", (0, 1.9, SEAT_Z), (0, 2.0, SEAT_Z), [(0.36, 0), (0.36, 1)], sides=10)
    S.ring("hull", "brass", (0, 1.98, SEAT_Z), Y, 0.36, 0.06, segments=10,
           outline=[(-0.02, -0.1), (0.07, -0.1), (0.1, 0.02), (0.05, 0.08), (-0.02, 0.06)])
    # gearbox behind the seat: the foot of the mast
    S.mass("hull", IRON, plan(1.72, [(0.36, 0.02), (0.36, -0.52)]) + plan(1.96, [(0.34, 0.0), (0.34, -0.5)])
           + plan(2.06, [(0.27, -0.04), (0.27, -0.42)]))


def tail():
    S.profile("hull", OLIVE, [(0.08, -1.16), (0.7, -1.3), (0.73, -1.42), (0.1, -1.47), (-0.1, -1.47), (-0.73, -1.42),
                              (-0.7, -1.3), (-0.08, -1.16)], 0.09, origin=(0, 2.04, 0), u=X, v=Z, bevel=0.02)
    S.profile("rudder", "ochre", [(-1.14, 2.0), (-1.48, 2.85), (-1.82, 2.85), (-1.75, 2.12), (-1.6, 2.02)], 0.09,
              u=Z, v=Y, bevel=0.02)
    S.profile("rudder", "red", [(-1.4, 2.46), (-1.5, 2.86), (-1.83, 2.86), (-1.79, 2.42)], 0.13, u=Z, v=Y, bevel=0.015)


def wing(s):
    S.profile("hull", OLIVE, [(0.3, 0.64), (1.1, 0.58), (1.52, 0.46), (1.68, 0.3), (1.68, 0.14), (1.5, 0.04), (0.3, -0.14)],
              0.15, origin=(0, YC, 0), u=(s, 0.04, 0), v=Z, bevel=0.035)
    # engine nacelle: a turned dark barrel, open brass intake round the fan, brass band at the exhaust
    x = NAC_X * s
    a, b = (x, NAC_Y, 0.8), (x, NAC_Y, -0.14)
    S.lathe("hull", COAL, a, b, [(0.25, 0.05), (0.32, 0.14), (0.34, 0.45), (0.3, 0.8), (0.2, 0.96), (0.12, 1.0)], sides=10)
    S.ring("hull", "brass", (x, NAC_Y, 0.74), Z, 0.24, 0.07, segments=10,
           outline=[(0, -0.08), (0.07, -0.08), (0.09, 0.0), (0.06, 0.09), (0, 0.09)])
    S.lathe("hull", "iron", a, b, [(0.25, 0.02), (0.25, 0.06)], sides=10)                          # fan face
    S.lathe("hull", "brass", a, b, [(0.11, 0.03), (0.09, -0.04), (0.0, -0.14)], sides=6)           # spinner
    S.lathe("hull", "brass_dk", a, b, [(0.3, 0.74), (0.325, 0.76), (0.29, 0.88), (0.26, 0.88)], sides=10)
    for z in (0.5, -0.05):                                                                       # struts to the float
        S.limb("hull", "brass_dk", (0.38 * s, 1.5, z), (0.78 * s, FLOAT_Y + 0.1, z), 0.06, 0.055, sides=6)


def float_(s):
    """A log float in one pointed skin; the shark mouth is a red jaw under the nose and a row of teeth above it."""
    x = NAC_X * s
    S.loft("hull", WOOD, [((x, FLOAT_Y, z), *r) for z, r in ((-0.72, (0.02, 0.02)), (-0.5, (0.12, 0.12)),
                                                              (-0.15, (0.2, 0.19, 0.2)), (1.05, (0.21, 0.19, 0.21)),
                                                              (1.32, (0.15, 0.14, 0.15)), (1.52, (0.03, 0.03)))],
           sides=8, axis=Z, side=X, front=Y)
    S.loft("hull", "red", [((x, FLOAT_Y, z), r, r, r) for z, r in ((0.96, 0.2), (1.04, 0.228), (1.32, 0.168), (1.44, 0.09))],
           axis=Z, side=X, front=Y, outline=JAW)
    S.loft("hull", "teeth", [((x, FLOAT_Y, z), r, r, r) for z, r in ((1.0, 0.212), (1.05, 0.215), (1.32, 0.155), (1.38, 0.12))],
           axis=Z, side=X, front=Y, outline=TEETH)


def mast():
    """The derrick: four legs leaning in round a dark core, two collars, on the gearbox."""
    base, top = 2.0, 3.0
    S.loft("hull", "iron_dk", [((0, base, MAST_Z), 0.2, 0.14), ((0, top, MAST_Z), 0.05, 0.04)], shape="rect", axis=Y)
    for sx in (-1, 1):
        for sz in (-1, 1):
            S.limb("hull", "iron_lt", (0.27 * sx, base, MAST_Z + 0.2 * sz), (0.08 * sx, top, MAST_Z + 0.06 * sz), 0.065, 0.05,
                   sides=4)
    S.box("hull", "iron", (0, 2.32, MAST_Z), (0.5, 0.1, 0.4), bevel=0.03)
    S.box("hull", "iron", (0, 2.66, MAST_Z), (0.37, 0.09, 0.3), bevel=0.03)


def rotor():
    """Hub and two crossed pairs of paddle blades (an X from above): iron root arms, gunmetal blades, yellow tips."""
    hx, hy, hz = HUB
    S.lathe("prop", "brass", (hx, hy - 0.16, hz), (hx, hy + 0.2, hz), [(0.1, 0), (0.2, 0.2), (0.2, 0.62), (0.12, 0.82), (0.0, 1.0)],
            sides=8)
    for k in range(4):
        a = math.radians(48 + 90 * k)
        d, across = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
        at = Vector(HUB)
        S.loft("prop", "iron", [(at + d * t, 0.075, 0.055) for t in (0.1, 0.95)], shape="rect", side=across, front=Y, axis=d)
        # gunmetal blade, narrow enough for hull, pilot and floats to show between; only the outer fifth is yellow
        S.loft("prop", BLADE, [(at + d * t, w, th) for t, w, th in ((0.62, 0.09, 0.04), (0.95, 0.16, 0.045), (TIP, 0.14, 0.037))],
               shape="rect", side=across, front=Y, axis=d)
        S.loft("prop", YELLOW, [(at + d * t, w, th) for t, w, th in ((TIP, 0.14, 0.037), (2.42, 0.135, 0.034), (ROTOR_R, 0.08, 0.03))],
               shape="rect", side=across, front=Y, axis=d)


def pilot():
    z = SEAT_Z
    S.loft("hull", ("jacket", "jacket", "jacket_dk"), [((0, 1.9, z), 0.3, 0.24), ((0, 2.12, z), 0.4, 0.27, 0.25),
                                                       ((0, 2.25, z), 0.28, 0.22)], sides=8, axis=Y)
    S.lathe("hull", "shirt", (0, 2.2, z + 0.02), (0, 2.31, z + 0.02), [(0.25, 0), (0.22, 1)], sides=8)
    S.hull("hull", "skin", S.ball((0, 2.47, z + 0.02), (0.24, 0.26, 0.26), n=14))
    S.hull("hull", "beard", S.ball((0, 2.31, z + 0.2), (0.24, 0.17, 0.15), n=12))
    S.loft("hull", "beard", [((-0.34, 2.31, z + 0.2), 0.03), ((0, 2.38, z + 0.27), 0.07), ((0.34, 2.31, z + 0.2), 0.03)],
           sides=6)                                                                               # moustache
    S.box("hull", "brass", (0, 2.5, z + 0.2), (0.44, 0.14, 0.12), bevel=0.03)                     # goggles
    for s in (-1, 1):
        S.box("hull", "cyan", (0.11 * s, 2.5, z + 0.265), (0.15, 0.11, 0.05), bevel=0.015)
        sh, elbow = (0.4 * s, 2.1, z), (0.37 * s, 1.97, z + 0.27)
        S.joint("hull", "jacket", sh, 0.14, 0.14)
        S.limb("hull", "jacket", sh, elbow, 0.14, 0.12)
    # windscreen: a pale pane standing between the pilot and the gun
    S.hull("hull", "cyan", [(sx * x, y, zz) for x, y in ((0.2, 2.1), (0.06, 2.36)) for sx in (-1, 1) for zz in (0.6, 0.64)])


def guns():
    """Twin machine gun on the gondola bone (it slides back in its mount when firing): one breech block in a brass
    cradle, a pan drum, two turned cooling jackets, barrels and open muzzles; the pilot's forearms hold it."""
    S.hull("gondola", "brass", plan(1.9, [(0.2, 0.52), (0.2, 0.96)]) + plan(2.0, [(0.28, 0.56), (0.28, 1.02)]))
    S.mass("gondola", GUN, plan(1.96, [(0.24, 0.6), (0.24, 1.0)]) + plan(2.05, [(0.28, 0.56), (0.28, 1.04)])
           + plan(2.15, [(0.22, 0.62), (0.22, 1.0)]))
    S.lathe("gondola", "steel", (0, 2.12, 0.86), (0, 2.29, 0.86), [(0.17, 0), (0.19, 0.15), (0.19, 0.8), (0.1, 1.0)], sides=8)
    for s in (-1, 1):
        x = GUN_X * s
        a, b = (x, GUN_Y, 0.98), (x, GUN_Y, 1.9)
        S.lathe("gondola", "grey", a, b, [(0.085, 0), (0.105, 0.04), (0.105, 0.5), (0.075, 0.54)], sides=6)
        S.lathe("gondola", "gun", a, b, [(0.06, 0.5), (0.06, 0.92)], sides=6)
        S.ring("gondola", "grey", (x, GUN_Y, 1.83), Z, 0.05, 0.05, segments=6, phase=0.5,
               outline=[(0, -0.08), (0.04, -0.08), (0.06, -0.03), (0.06, 0.08), (0, 0.08)])
        S.lathe("gondola", "bore", a, b, [(0.055, 0.9), (0.055, 0.99)], sides=6)
        elbow, wrist = (0.37 * s, 1.97, SEAT_Z + 0.27), (0.25 * s, 2.03, 0.72)
        S.joint("gondola", "jacket_dk", elbow, 0.12, 0.12)
        S.limb("gondola", "jacket_dk", elbow, wrist, 0.12, 0.1)
        S.joint("gondola", "skin", wrist, 0.1, 0.1, n=10)


def make():
    fuselage()
    pilot()
    guns()
    tail()
    mast()
    rotor()
    for s in (-1, 1):
        wing(s)
        float_(s)


JOINTS = {"hull": ((0, YC, -0.4), (0, YC, 0.6)), "gondola": ((0, 2.0, 0.15), (0, 2.0, 0.9)),
          "rudder": ((0, 2.0, -1.2), (0, 2.7, -1.6)), "prop": ((HUB[0], HUB[1], HUB[2]), (HUB[0], HUB[1], HUB[2] - 0.3))}

# o rotor solto: entre estes desenhos da morte (1..10) sai do cubo e deita no chão; cai FLUNG metros além de onde o cubo
# termina, para fora do casco, girado TURN graus, o cubo a LIFT do chão (as pás deitadas, o anel do cubo encostado)
BREAK = (3.5, 5.5)
FLUNG, TURN, LIFT = 0.9, 35.0, 0.28


def _smooth(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def crashed(arm):
    """O rotor solto na morte. Antes, o casco é assentado de novo sem contar o rotor (o assentamento da família contou
    as pás em pé do casco tombado e o deixaria no ar): o ponto mais baixo do resto fica no chão como a queda manda."""
    act = bpy.data.actions["death"]
    floor = H.BU.sibling("rig_motions").MOTIONS["aircraft"][H.BU.ANIM["death"][len("keyed_"):]]["floor"]
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    rotor = H._on_bone(meshes, "prop")
    root, prop = arm.pose.bones["root"], arm.pose.bones["prop"]
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    to_root = (arm.matrix_world.to_3x3() @ root.bone.matrix_local.to_3x3()).inverted()
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
    arm.animation_data.action = None
    bpy.context.view_layer.update()
    low_rest, _ = H._low_middle(meshes, rotor)
    ground = min(low_rest, 0.0)
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    drawing = {f: 1 + (f - first) * 9 / max(last - first, 1) for f in range(first, last + 1)}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        want = ground + (low_rest - ground) * H._fall_share(floor, drawing[f])
        low, _ = H._low_middle(meshes, rotor)
        root.location = root.location + to_root @ Vector((0, 0, want - low))
        root.keyframe_insert("location", frame=f)
    bpy.context.scene.frame_set(last)
    hub, centre = prop.matrix.translation.copy(), root.matrix.translation.copy()
    out = Vector((hub.x - centre.x, hub.y - centre.y, 0.0))
    out = out.normalized() if out.length > 1e-3 else Vector((1, 0, 0))
    spot = hub + out * FLUNG
    spot.z = LIFT
    lying = Quaternion((0, 0, 1), math.radians(TURN)) @ rest["prop"].to_quaternion()
    before = None
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        w = _smooth((drawing[f] - BREAK[0]) / (BREAK[1] - BREAK[0]))
        if w > 0.0:
            carried = prop.matrix.copy()
            world = carried.to_quaternion().slerp(lying, w).to_matrix().to_4x4()
            world.translation = carried.translation.lerp(spot, w) + Vector((0, 0, 0.6 * math.sin(math.pi * w)))
            prop.matrix_basis = (prop.parent.matrix @ rest["hull"].inverted() @ rest["prop"]).inverted() @ world
            bpy.context.view_layer.update()
        q = prop.rotation_quaternion.copy()
        if before is not None and before.dot(q) < 0:
            q.negate()
        before = prop.rotation_quaternion = q
        prop.keyframe_insert("rotation_quaternion", frame=f)
        prop.keyframe_insert("location", frame=f)
    arm.animation_data.action = None
    print(f"H06R rotor: lies at ({spot.x:.2f}, {spot.y:.2f}, {spot.z:.2f}), hub ended at z={hub.z:.2f}", flush=True)


# o rotor gira em todo clipe menos a morte: voltas inteiras por clipe (o laço fecha), ~1.5-2.3 voltas/s; a família só o
# girava no ataque, aos trancos (até 115 graus por quadro: a cruz de 4 pás parecia parada ou de ré)
TURNS = {"idle": 3, "walk": 2, "attack": 3, "spell": 3}


def spinning(turns):
    """O rotor girando `turns` voltas no clipe, em torno do eixo de pé do casco."""
    def pose_at(f, first, last, hit):
        return {"prop": (0, 360.0 * turns * (f - first) / max(last - first, 1), 0)}, {}
    return pose_at


def animate(arm):
    crashed(arm)
    K.overlay(arm, {clip: (spinning(n), ("prop",)) for clip, n in TURNS.items()})


H.build("h06R", "aircraft", PALETTE, make, JOINTS, keyed=animate)
