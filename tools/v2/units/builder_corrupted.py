"""Corrupted Thrall Builder (builder_corrupted, family wraith), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/builder_corrupted.py OUT_ID=builder_corrupted-v2 tools/blender/hand_review.sh builder_corrupted wraith

The same thrall as the original (tools/blender/units/builder_corrupted.py): a legless slate-green robe that floats on
six long tatters, a deep hood with the peak fallen back and two lime eyes in its shadow, a torn shoulder mantle, the
large lime lantern hung on the chest (spine bone), the tall tan crook staff closed in the left fist. What changes is
the construction, in the faction's language (n01I / n027: one ridged skin per mass with the furrows turning, a ragged
collar ring, every glow a cut lime crystal with a deep under tone): hood, mantle, trunk and skirt are one skin each,
the tatters are broad cloth tongues, the arms have a built shoulder and elbow, a bell sleeve and a shaped hand, the
lantern is a roofed iron cage round one crystal. Joints and build call are the original's, unchanged; the staff is
the original's chain, verbatim (the grip is measured on its far vertices).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus a deep tone for the crystal and a light one for the iron roof
    "robe": 0x35483F, "robe_dk": 0x27352F, "robe_lt": 0x4E665A, "hood": 0x67806F, "void": 0x1E2B31, "staff": 0x94815A,
    "eye": 0x8CFF3A, "iron": 0x3D4348, "flame": 0x66F53B, "flame_dp": 0x3EC41E, "iron_lt": 0x596169,
}
ROBE = ("robe", "robe", "robe_dk")      # dark as the original: the light tones are rims only
CAPE = ("robe", "robe", "robe_dk")
GLOW = ("flame", "flame", "flame_dp")
IRON = ("iron_lt", "iron", "iron")
RIDGES = (1.0, 0.9, 1.05, 0.92, 1.0, 0.88, 1.06, 0.9, 1.02, 0.9, 1.04, 0.92)     # cloth: fold and furrow round the body

SH = {"L": (0.5, 1.72, 0.0), "R": (-0.5, 1.72, 0.0)}
EL = {"L": (0.6, 1.2, 0.1), "R": (-0.68, 1.22, 0.24)}
FIST_L = Vector((0.76, 1.4, 0.32))          # on the staff
HAND_R = Vector((-0.53, 1.09, 0.5))         # forward, at the lantern
LANTERN_Z = 0.56


def fold_ring(y, z, w, front, back, turn=0.0, lift=0.0):
    """One section of a robe mass at height y, centred at depth z: an oval whose folds are turned by `turn` degrees
    (the furrows wind from ring to ring); `lift` raises every second point (a torn edge)."""
    out, n = [], len(RIDGES)
    for i, r in enumerate(RIDGES):
        a = 2 * math.pi * i / n + math.radians(turn)
        reach = front if math.cos(a) > 0 else back
        dy = lift * (1 if i % 2 else -1)
        out.append((w * r * math.sin(a), y + dy, z + reach * r * math.cos(a)))
    return out


def hood():
    """The hood IS the head: one skin from the rim round the face back to the fallen peak. The rim leans back at the
    top so the match camera looks into it; its cap is the shadow, two large slanted lime eyes stand proud of it."""
    arch = ((0.0, 1.0), (0.62, 0.55), (1.0, -0.2), (0.86, -0.85), (0.0, -1.0), (-0.86, -0.85), (-1.0, -0.2), (-0.62, 0.55))

    def loop(c, hw, hh, peak=0.0, lean=0.0):
        """A pointed arch, wide at its foot: the cloth falls to the shoulders (an oval reads as a helmet)."""
        return [Vector((c[0] + hw * u, c[1] + hh * v + (peak if i == 0 else 0.0), c[2] + lean * v)) for i, (u, v) in enumerate(arch)]

    tip = Vector((0, 2.22, -0.5))
    rim = ("hood", "robe_lt", "robe", "robe_dk", "robe_dk", "robe", "robe_lt", "hood")
    tones = ("robe", "robe", "robe", "robe_dk", "robe_dk", "robe", "robe", "robe")
    S.skin("head", "void", [loop((0, 2.0, 0.27), 0.4, 0.34, peak=0.04, lean=-0.14), loop((0, 2.02, 0.17), 0.44, 0.37, lean=-0.1),
                            loop((0, 2.04, 0.04), 0.46, 0.38),
                            loop((0, 2.1, -0.16), 0.33, 0.31), loop((0, 2.2, -0.34), 0.15, 0.13), [tip] * 8],
           paint=lambda k, i: rim[i] if k == 0 else tones[i])
    for s in (-1, 1):
        S.profile("head", "eye", [(s * 0.03, 1.88), (s * 0.25, 1.96), (s * 0.26, 2.18), (s * 0.05, 2.08)], 0.16,
                  origin=(0, 0, 0.28), u=X, v=Y)


def torso():
    """One trunk skin, the chest ahead and the waist drawn in; over it the torn shoulder mantle, one ragged ring."""
    S.skin("spine", ROBE, [fold_ring(0.98, 0.0, 0.33, 0.25, 0.25, -16), fold_ring(1.3, 0.0, 0.4, 0.3, 0.28, -6),
                           fold_ring(1.6, 0.02, 0.48, 0.34, 0.3, 6), fold_ring(1.8, 0.0, 0.44, 0.3, 0.3, 14),
                           fold_ring(1.92, 0.0, 0.3, 0.24, 0.24, 20)])
    S.skin("spine", CAPE, [fold_ring(1.56, 0.0, 0.7, 0.46, 0.48, 0, lift=0.1), fold_ring(1.63, 0.0, 0.66, 0.44, 0.46, 3, lift=0.07),
                           fold_ring(1.76, 0.0, 0.56, 0.4, 0.41, 8),
                           fold_ring(1.9, 0.0, 0.38, 0.3, 0.32, 14)], paint=lambda k, i: "robe_lt" if k == 0 else None)


def hem():
    """The skirt: one bell with the original's dark hem band and a ragged edge, and six broad tatters that open the
    base into a star in plan (the ones behind trail further): the original's roots and tips."""
    S.skin("base", ROBE, [fold_ring(1.1, 0.0, 0.33, 0.26, 0.26, -24), fold_ring(0.9, 0.0, 0.36, 0.28, 0.28, -14),
                          fold_ring(0.7, -0.02, 0.45, 0.32, 0.33, -4), fold_ring(0.44, -0.04, 0.58, 0.38, 0.4, 6, lift=0.05)],
           paint=lambda k, i: "robe_dk" if k == 2 else None)
    for i in range(6):
        ang = math.radians(30 + 60 * i)
        cx, cz = math.cos(ang), math.sin(ang)
        far = 0.8 if cz > 0 else 1.0
        tone = "robe_lt" if i % 2 else "robe"
        out = Vector((cx, 0, cz * far)).normalized()
        S.loft("base", tone, [((cx * 0.4, 0.56, cz * 0.24 - 0.04), 0.22, 0.1), ((cx * 0.64, 0.3, cz * 0.5 * far - 0.04), 0.18, 0.08),
                              ((cx * 0.9, 0.03, cz * 0.82 * far - 0.04), 0.0, 0.0)], sides=4, shape="point",
               side=Y.cross(out), front=out)


def lantern():
    """The lantern hung on the middle of the chest (spine bone: the same standing and floating, read from both sides):
    one lime crystal larger than its frame, a small iron roof so the lime shows from above, an iron foot."""
    z = LANTERN_Z
    S.limb("spine", "iron", (0, 1.52, 0.3), (0, 1.4, z), 0.05, 0.05, sides=4)                             # hook
    S.lathe("spine", IRON, (0, 1.3, z), (0, 1.46, z), [(0.15, 0.0), (0.09, 0.45), (0.05, 1.0)], sides=6)  # roof
    S.lathe("spine", GLOW, (0, 0.84, z), (0, 1.3, z), [(0.2, 0.0), (0.3, 0.16), (0.29, 0.84), (0.22, 1.0)], sides=6)
    S.lathe("spine", "iron", (0, 0.72, z), (0, 0.86, z), [(0.07, 0.0), (0.21, 0.7), (0.21, 1.0)], sides=6)


def sleeve(side, wrist, mouth):
    """Shoulder on the pivot (under the mantle), upper arm, a built elbow, a bell sleeve that opens to `mouth`."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(SH[side]), Vector(EL[side]), Vector(wrist)
    S.joint(up, "robe", sh, 0.18, 0.18, grow=1.1, n=12)
    S.limb(up, ROBE, sh, el, (0.18, 0.19), (0.16, 0.17), swell=1.06)
    S.joint(fore, "robe", el, 0.17, 0.17, grow=1.1, n=12)
    S.loft(fore, ROBE, [(el, 0.15, 0.15), (el.lerp(wr, 0.5), 0.18, 0.18), (wr, mouth, mouth), (el.lerp(wr, 1.06), mouth * 0.6, mouth * 0.6)],
           sides=8)


def lantern_arm():
    """Right arm (x -): forearm forward, the hand at the lantern."""
    wr = Vector(EL["R"]).lerp(HAND_R, 0.72)
    sleeve("R", wr, 0.21)
    S.hull("forearm.R", "robe_lt", S.ball(HAND_R, (0.11, 0.1, 0.12), n=12))


def staff_arm():
    """Left arm (x +): the fist closed on the tall crook staff. The staff is the original's chain, unchanged."""
    wr = Vector(EL["L"]).lerp(FIST_L, 0.7)
    sleeve("L", wr, 0.2)
    S.hull("forearm.L", "robe_lt", S.ball(FIST_L, (0.15, 0.13, 0.15), n=12))
    pts = [(0.76, 0.02, 0.32), (0.77, 0.9, 0.32), (0.75, 1.7, 0.32), (0.78, 2.15, 0.32), (0.72, 2.4, 0.32),
           (0.56, 2.44, 0.32), (0.44, 2.32, 0.32), (0.43, 2.18, 0.32)]
    H.chain("forearm.L", "staff", pts, [(0.075, 0.075)] * 5 + [(0.075, 0.075), (0.07, 0.07), (0.05, 0.05)], sides=6)


def make():
    hood()
    torso()
    hem()
    lantern()
    lantern_arm()
    staff_arm()


def joints():
    """Bracos na vertical (direcao de repouso da familia); cotovelo/ombro nas posicoes da prancha."""
    return {
        "arm.R": ((-0.5, 1.72, 0.0), (-0.5, 1.22, 0.0)),
        "forearm.R": ((-0.68, 1.22, 0.24), (-0.68, 0.7, 0.24)),
        "arm.L": ((0.5, 1.72, 0.0), (0.5, 1.2, 0.0)),
        "forearm.L": ((0.6, 1.2, 0.1), (0.6, 0.7, 0.1)),
    }


H.build("builder_corrupted", "wraith", PALETTE, make, joints())
