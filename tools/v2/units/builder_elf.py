"""Elf Hooded Ranger Builder (builder_elf, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/builder_elf.py OUT_ID=builder_elf-v2 tools/blender/hand_review.sh builder_elf biped

Same skeleton, pose constants, overlays and build call as tools/blender/units/builder_elf.py. The slim surveyor: long
teal coat drawn in at the cream sash, cream bib under two leather straps, brass goggles pushed up on the forehead, the
long pale ears swept back, the surveyor's staff (brass sight head with the amber lamp, tripod foot) in the left fist,
clipboard and scroll in the right hand, the plan tube across the back. Construction: one coat skin for the trunk, a
pleated skirt open in front with the leather hem, soft on the thighs, a drawn skull with a chin and a nose, ears as
tapered blades, built shoulders, elbows and knees, flared leather cuffs, tall boots with a turned-down cuff, and a
turned staff between the original's end pieces (sight head and tripod, kept vertex for vertex).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus top / under tones for the facets
    "coat": 0x49A898, "coat_dk": 0x23625F, "teal": 0x7A5226, "sash": 0xE2D3AC, "skin": 0xE4BC94,
    "boot": 0x7A5626, "boot_dk": 0x5E4318, "wood": 0xB08A44, "brass": 0xD0A630, "paper": 0xE2D3AC,
    "book": 0x6A4A28, "lens": 0xD8FFF4, "eye": 0xBFF5E8, "strap": 0x5A3E1C, "lamp": 0xFF9A1E, "thigh": 0x2C6A68, "ear": 0xF6E2C4,
    "coat_lt": 0x5CBBAA, "coat_md": 0x3A8F84, "skin_dk": 0xC59A74, "ear_dk": 0xDCC29E, "wood_lt": 0xC29A50, "wood_dk": 0x8E6C32,
    "brass_dk": 0xA9831F, "boot_lt": 0x8F6830, "paper_dk": 0xC3B38A, "book_lt": 0x7E5A32, "sole": 0x3E2C12,
}
COAT = ("coat_lt", "coat", "coat_md")
WOOD = ("wood_lt", "wood", "wood_dk")
SKIN = ("skin", "skin", "skin_dk")
BOOT = ("boot_lt", "boot", "boot_dk")
TUBE = ("book_lt", "book", "strap")

HIP, KNEE, ANKLE, LEG_X = 1.12, 0.62, 0.14, 0.16
WAIST, NECK, TOP = 1.66, 2.26, 2.72
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.36, 2.14, 0.50, 1.62, 1.25
STAFF_X, STAFF_Z = 0.72, 0.32

# the trunk: (height, half width, front, back); narrow waist, square shoulders, sloped to the neck
CHEST = S.body([(1.5, 0.27, 0.22, 0.21), (1.62, 0.255, 0.205, 0.2), (1.8, 0.28, 0.225, 0.21), (2.02, 0.35, 0.25, 0.235),
                (2.15, 0.365, 0.245, 0.24), (2.23, 0.28, 0.2, 0.2), (2.31, 0.15, 0.14, 0.14)])
SKIRT = ((1.6, 0.285, 0.23, 0.225), (1.25, 0.36, 0.29, 0.285), (0.83, 0.455, 0.36, 0.355), (0.68, 0.475, 0.375, 0.37))


def hem(p):
    if p[1] > 1.2:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    """A section of an upright loft."""
    return ((x, y, z), rw, rf, rf if rb is None else rb)


def ear(s):
    """A long ear swept out and back: a flat blade, broad near the root, drawn to a point."""
    root, tip = Vector((s * 0.14, 2.5, 0.02)), Vector((s * 0.64, 2.645, -0.52))
    run = (tip - root).normalized()
    flat = run.cross(Y).normalized()
    rows = ((0.0, 0.07, 0.105), (0.3, 0.075, 0.12), (0.72, 0.05, 0.08), (1.0, 0.02, 0.03))
    S.loft("head", ("ear", "ear", "ear_dk"), [(root.lerp(tip, t), a, b) for t, a, b in rows], sides=6, side=flat, front=Y)


def head():
    """A narrow face with a chin, cheekbones and a nose; the goggles pushed up: a brass band round the forehead and two
    turned eyepieces with pale lenses; the coat's high collar open at the throat."""
    b = "head"
    S.loft(b, SKIN, [up(2.24, 0.09, 0.1, z=0.02), up(2.32, 0.12, 0.175, 0.12, z=0.02), up(2.44, 0.185, 0.215, 0.17, z=0.02),
                     up(2.56, 0.19, 0.205, 0.19, z=0.02), up(2.665, 0.185, 0.2, 0.2, z=0.02), up(2.72, 0.135, 0.15, 0.15, z=0.02)],
           sides=8, axis=Y)
    S.wedge(b, "skin_dk", (0, 2.43, 0.235), (0.075, 0.15, 0.1), bevel=0.012)                     # nose
    S.loft(b, ("brass", "brass", "brass_dk"), [up(2.5, 0.19, 0.205, z=0.01), up(2.53, 0.215, 0.232, z=0.01),
                                               up(2.64, 0.217, 0.234, z=0.01), up(2.67, 0.19, 0.205, z=0.01)], sides=8, axis=Y)
    for s in (-1, 1):
        ear(s)
        a, e = Vector((s * 0.115, 2.59, 0.06)), Vector((s * 0.115, 2.6, 0.32))
        S.lathe(b, ("brass", "brass", "brass_dk"), a, e, [(0.1, 0.0), (0.128, 0.25), (0.13, 0.9), (0.115, 1.0)], sides=8)
        S.lathe(b, "lens", a, e, [(0.09, 0.95), (0.09, 1.06), (0.05, 1.1)], sides=8)
        S.box(b, "eye", (s * 0.085, 2.465, 0.185), (0.09, 0.05, 0.06), bevel=0.012)
    rings = [[(u, y + (0.09 if v < -0.05 else -0.1 if v > 0.08 else 0.0) * k, v - 0.01) for u, v in S.pleated(w, f, bk, folds=5, gap=38, apex=0.45)]
             for y, w, f, bk, k in ((2.19, 0.2, 0.18, 0.18, 0), (2.36, 0.275, 0.215, 0.24, 1), (2.33, 0.2, 0.15, 0.17, 1))]
    S.skin(b, ("coat_lt", "coat", "coat_md"), rings)


def torso():
    """One coat skin, the cream bib on its chest under two leather straps, the cream sash with its brass buckle."""
    b = "spine"
    S.loft(b, COAT, [CHEST(t) for t in (1.6, 1.8, 2.02, 2.15, 2.23, 2.31)], sides=12, **CHEST.frame)
    S.plate(b, "sash", CHEST, [(-0.17, 1.7), (0.17, 1.7), (0.225, 2.1), (0.12, 2.17), (-0.12, 2.17), (-0.225, 2.1)], lift=0.03)
    for s in (-1, 1):
        S.band(b, "teal", CHEST, [(s * 0.1, 1.68), (s * 0.13, 1.95), (s * 0.17, 2.2)], 0.075, lift=0.055)
    S.belt("pelvis", "sash", CHEST, WAIST - 0.13, WAIST + 0.1, lift=0.04)
    p, n = S.on(CHEST, 0.0, WAIST - 0.01)
    S.box("pelvis", "brass", p + n * 0.04, (0.16, 0.15, 0.07), bevel=0.025, axes=(X, Y, n))


def coat():
    """The coat's skirt: a pleated bell open in front on its dark lining, the leather hem, soft on the thighs."""
    b = "pelvis"
    rings = [[(u, y, v) for u, v in S.pleated(w, f, k, folds=6, deep=0.035, gap=13, apex=0.72)] for y, w, f, k in SKIRT]

    def paint(k, i):
        if k == 2:
            return "teal"                       # the leather hem
        return "coat_dk" if i in (12, 13) else None

    for part in S.skin(b, ("coat", "coat", "coat_md"), rings, paint=paint):
        H.soft(part, hem)
    S.loft(b, "coat_dk", [up(0.76, 0.33, 0.27), up(0.84, 0.39, 0.31), up(1.3, 0.3, 0.24), up(1.56, 0.25, 0.2)], sides=8, axis=Y)


def leg(s, side):
    """Dark trouser thigh, a knee under the boot's turned-down cuff, a tall boot with a calf, a foot with a toe and a sole."""
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.04, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", "thigh", hip, knee, (0.14, 0.15), (0.12, 0.13), swell=1.04, sides=8)
    sh = f"shin.{side}"
    S.joint(sh, "boot_dk", knee + Z * 0.02, 0.135, 0.135, grow=1.08, n=12)
    S.loft(sh, BOOT, [(knee.lerp(ankle, -0.14), 0.13, 0.14), (knee.lerp(ankle, 0.04), 0.155, 0.165), (knee.lerp(ankle, 0.34), 0.15, 0.15, 0.17),
                      (ankle + Y * 0.02, 0.115, 0.125)], sides=8)
    S.loft(sh, "boot_dk", [(knee.lerp(ankle, -0.16), 0.14, 0.15), (knee.lerp(ankle, -0.12), 0.17, 0.18), (knee.lerp(ankle, 0.1), 0.175, 0.185),
                           (knee.lerp(ankle, 0.16), 0.15, 0.16)], sides=8)
    f = f"foot.{side}"
    S.loft(f, BOOT, [((x, 0.1, -0.15), 0.09, 0.05, 0.05), ((x, 0.12, -0.1), 0.13, 0.09, 0.07), ((x, 0.14, 0.03), 0.14, 0.12, 0.08),
                     ((x, 0.11, 0.2), 0.135, 0.08, 0.06), ((x, 0.09, 0.36), 0.115, 0.055, 0.045), ((x, 0.08, 0.43), 0.07, 0.035, 0.035)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.025, -0.16), 0.1, 0.025), ((x, 0.025, -0.1), 0.135, 0.025), ((x, 0.025, 0.22), 0.145, 0.025),
                       ((x, 0.025, 0.38), 0.12, 0.025), ((x, 0.025, 0.44), 0.075, 0.025)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def sleeve(side, shoulder, elbow, wrist):
    """A slim arm: shoulder cap on the pivot, sleeve, elbow ball, forearm, a flared leather cuff."""
    up_, fore = f"arm.{side}", f"forearm.{side}"
    d = (wrist - elbow).normalized()
    S.joint(up_, "coat_lt", shoulder, 0.155, 0.16, grow=1.06, n=12)
    S.limb(up_, COAT, shoulder, elbow, (0.13, 0.14), (0.105, 0.11), swell=1.04, sides=8)
    S.joint(fore, "coat_md", elbow, 0.11, 0.115, grow=1.1, n=12)
    cuff = elbow.lerp(wrist, 0.5)
    S.limb(fore, COAT, elbow, cuff + d * 0.03, (0.108, 0.113), (0.095, 0.1), sides=8)
    S.loft(fore, "teal", [(cuff - d * 0.02, 0.1, 0.105), (cuff + d * 0.02, 0.125, 0.13), (wrist - d * 0.02, 0.13, 0.135),
                          (wrist + d * 0.015, 0.1, 0.105)], sides=8)


def arms():
    """Left: bent forward to the staff, the fist closed round it, thumb up the shaft. Right: hanging with the clipboard,
    an open hand on its edge."""
    grip = Vector((STAFF_X, WR_Y + 0.02, STAFF_Z))
    sleeve("L", Vector((SH_X + 0.02, SH_Y + 0.02, 0)), Vector((EL_X, EL_Y, 0.04)), Vector((STAFF_X - 0.02, WR_Y + 0.1, STAFF_Z - 0.1)))
    S.hull("forearm.L", SKIN, S.ball(grip + Vector((-0.01, 0.0, -0.01)), (0.165, 0.145, 0.165), n=14, axis=Y))
    S.loft("forearm.L", "skin_dk", [(grip + Vector((-0.07, 0.0, 0.08)), 0.045, 0.05), (grip + Vector((-0.07, 0.12, 0.09)), 0.045, 0.05),
                                    (grip + Vector((-0.06, 0.19, 0.08)), 0.025, 0.03)], sides=6)
    wr = Vector((-EL_X, WR_Y + 0.06, 0.1))
    sleeve("R", Vector((-SH_X - 0.02, SH_Y + 0.02, 0)), Vector((-EL_X, EL_Y, 0.04)), wr)
    S.loft("forearm.R", SKIN, [(wr + Y * 0.02, 0.095, 0.11), (wr + Vector((0, -0.1, 0.02)), 0.11, 0.14),
                               (wr + Vector((0, -0.2, 0.03)), 0.1, 0.13), (wr + Vector((0, -0.28, 0.03)), 0.06, 0.08)], sides=6)
    S.loft("forearm.R", "skin_dk", [(wr + Vector((0.02, -0.05, 0.12)), 0.04, 0.045), (wr + Vector((0.02, -0.14, 0.17)), 0.045, 0.05),
                                    (wr + Vector((0.02, -0.2, 0.18)), 0.03, 0.03)], sides=6)


def staff():
    """The surveyor's staff. The sight head, the amber ring and the tripod are the original's pieces, where they were
    (the strike is keyed on them); between them a turned shaft that swells in the hand, with one brass ferrule."""
    x, z = STAFF_X, STAFF_Z
    f = "forearm.L"
    S.lathe(f, WOOD, (x, 0.56, z), (x, 2.4, z), [(0.08, 0.0), (0.082, 0.15), (0.09, 0.42), (0.086, 0.6), (0.08, 0.85), (0.08, 1.0)], sides=8)
    S.lathe(f, ("brass", "brass", "brass_dk"), (x, 0.86, z), (x, 1.04, z), [(0.09, 0.0), (0.115, 0.2), (0.115, 0.8), (0.09, 1.0)], sides=8)
    S.lathe(f, ("brass", "brass", "brass_dk"), (x, 2.34, z), (x, 2.56, z), [(0.08, 0.0), (0.11, 0.15), (0.11, 0.24), (0.11, 0.72), (0.09, 0.84), (0.115, 1.0)], sides=8)
    S.lathe(f, "lamp", (x, 2.4, z), (x, 2.5, z), [(0.105, 0.0), (0.14, 0.25), (0.14, 0.75), (0.105, 1.0)], sides=8)      # the amber ring
    a, b = Vector((x, 2.58, z - 0.12)), Vector((x, 2.58, z + 0.4))
    S.lathe(f, ("brass", "brass", "brass_dk"), a, b, [(0.06, 0.0), (0.095, 0.07), (0.095, 0.5), (0.11, 0.6), (0.135, 0.92), (0.12, 1.0)], sides=8)
    S.lathe(f, "lamp", a, b, [(0.1, 0.97), (0.1, 1.07), (0.06, 1.096)], sides=8)
    S.lathe(f, ("brass", "brass", "brass_dk"), (x, 0.48, z), (x, 0.66, z), [(0.07, 0.0), (0.12, 0.3), (0.12, 0.7), (0.09, 1.0)], sides=8)
    for dx, dz in ((0, 0.26), (0.24, -0.18), (-0.22, -0.18)):       # the tripod's feet where the original's stand
        S.limb(f, WOOD, (x, 0.58, z), (x + dx, 0.0, z + dz), 0.1, 0.07, sides=6)


def carry():
    """Clipboard with its sheet and the scroll under the right arm; the plan tube across the back, capped."""
    f = "forearm.R"
    n = Vector((-0.85, 0.5, 0.15)).normalized()                 # its face turned up and out, to the match camera
    fwd = (Z - n * n.z).normalized()
    rise = fwd.cross(n).normalized()
    rise = rise if rise.y > 0 else -rise
    c = Vector((-0.66, 1.1, 0.14))
    S.box(f, "book", c, (0.5, 0.6, 0.06), bevel=0.02, axes=(fwd, rise, n))
    S.box(f, ("paper", "paper", "paper_dk"), c + n * 0.035 - rise * 0.03, (0.44, 0.5, 0.05), bevel=0.015, axes=(fwd, rise, n))
    S.box(f, "strap", c + n * 0.06 + rise * 0.24, (0.26, 0.11, 0.07), bevel=0.02, axes=(fwd, rise, n))
    S.lathe(f, ("paper", "paper", "paper_dk"), (-0.4, 1.55, -0.13), (-0.4, 1.55, 0.35),
            [(0.06, 0.0), (0.095, 0.06), (0.095, 0.94), (0.06, 1.0)], sides=8)
    lo, hi = Vector((0.3, 1.36, -0.31)), Vector((-0.25, 2.36, -0.38))
    S.lathe("spine", TUBE, lo, hi, [(0.07, 0.0), (0.125, 0.05), (0.12, 0.88), (0.07, 0.93)], sides=8)
    S.lathe("spine", "strap", lo, hi, [(0.1, 0.85), (0.14, 0.88), (0.135, 0.98), (0.08, 1.0)], sides=8)


def make():
    head()
    torso()
    coat()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arms()
    staff()
    carry()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * SH_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _survey_work(f, first, last, _hit):
    """Trabalho de agrimensor: ergue o cajado com tripe ~0.45 m acima do chao por fora do flanco esquerdo, inclina a
    frente e finca o tripe firme no chao duas vezes por ciclo enquanto a direita confere a prancheta."""
    t = (f - first) / max(last - first, 1)
    tracks = {
        "root": [(0.0, (0, 0, 0, 0, 0, 0)), (0.14, (0, 0, 0, 0, 0.02, -0.04)), (0.30, (0, 0, 0, 0, -0.08, 0.14)),
                 (0.48, (0, 0, 0, 0, 0, 0)), (0.64, (0, 0, 0, 0, 0.02, -0.04)), (0.80, (0, 0, 0, 0, -0.08, 0.14)),
                 (1.0, (0, 0, 0, 0, 0, 0))],
        "spine": [(0.0, (0, 0, 0)), (0.14, (-8, 10, 0)), (0.30, (24, -14, 0)), (0.48, (4, 0, 0)),
                  (0.64, (-8, 10, 0)), (0.80, (24, -14, 0)), (1.0, (0, 0, 0))],
        "head": [(0.0, (0, 0, 0)), (0.14, (6, -8, 0)), (0.30, (-14, 12, 0)), (0.48, (-2, 0, 0)),
                 (0.64, (6, -8, 0)), (0.80, (-14, 12, 0)), (1.0, (0, 0, 0))],
        "arm.L": [(0.0, (0, 0, 0)), (0.14, (-68, 6, 20)), (0.30, (-22, 0, 10)), (0.48, (-12, 0, 6)),
                  (0.64, (-68, 6, 20)), (0.80, (-22, 0, 10)), (1.0, (0, 0, 0))],
        "forearm.L": [(0.0, (0, 0, 0)), (0.14, (54, -4, -12)), (0.30, (20, 0, -6)), (0.48, (10, 0, -4)),
                      (0.64, (54, -4, -12)), (0.80, (20, 0, -6)), (1.0, (0, 0, 0))],
        "arm.R": [(0.0, (0, 0, 0)), (0.14, (-18, 0, -8)), (0.30, (-34, 0, -10)), (0.48, (-10, 0, -4)),
                  (0.64, (-18, 0, -8)), (0.80, (-34, 0, -10)), (1.0, (0, 0, 0))],
        "forearm.R": [(0.0, (0, 0, 0)), (0.14, (-22, 12, 0)), (0.30, (-44, 22, 0)), (0.48, (-12, 6, 0)),
                      (0.64, (-22, 12, 0)), (0.80, (-44, 22, 0)), (1.0, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _clipboard_spell(f, first, last, _hit):
    """Mantem a prancheta direita erguida a frente durante cast_staff em vez de girar de lado para tras e saltar em f6."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    return {
        "arm.R": (-34.0 * w, 0.0, -12.0 * w),
        "forearm.R": (-38.0 * w, 16.0 * w, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {
        "attack": (_survey_work, ("root", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R")),
        "spell": (_clipboard_spell, ("arm.R", "forearm.R")),
    })


# o cajado fica sempre com a luneta para CIMA (e o tripe embaixo), igual no repouso, idle, walk, spell e attack
H.build("builder_elf", "biped", PALETTE, make, joints(), hand="L:0,0,1.45;R:still", dropped="ground", flat=True,
        faced=True, keyed=animate)
