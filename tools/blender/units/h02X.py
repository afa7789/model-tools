"""Elemental Of Water (h02X): corpo liquido (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02X.py -- <out.glb>

Leva sequencial (2026-11-19): o do MEIO dos tres de agua, no kit hand_parts_water (uma pele continua por volume,
sombreada redonda). Uma arrebentacao: parede de onda mais alta e bem mais larga que a do h02W, que enrola a frente com uma linha
comprida de espuma por cima; bracos em jorro claros a frente. Um tom mais fundo que o
h02W (o h02Y e o vagalhao: mais alto, mais escuro, com cauda de onda e coroa).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

import hand_parts_water as W  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # agua-marinha um tom mais funda que a do h02W; poca ciano, espuma quase branca so nas cristas
    "deep": 0x0E4450, "body_dk": 0x146274, "body": 0x1A8498, "lt": 0x58C8D2, "foam": 0xEAF8F4, "pool": 0x2A98AE,
}
K, HEIGHT = 0.99, 2.7
W.setup(K, HEIGHT)

# (y, z) do centro de cada anel e (meia largura, meia espessura): base larga que afina na cintura e abre numa onda
# arqueada com crista afunilada (sem parecer barril reto visto de frente ou de costas)
BODY = [((0.04, -0.22), (1.06, 0.92)), ((0.32, -0.24), (0.90, 0.84)), ((0.72, -0.24), (0.72, 0.72)),
        ((1.15, -0.16), (0.64, 0.62)), ((1.6, -0.02), (0.70, 0.56)), ((1.96, 0.16), (0.74, 0.48)),
        ((2.28, 0.38), (0.68, 0.38)), ((2.52, 0.68), (0.58, 0.28)), ((2.64, 1.02), (0.48, 0.22))]
HOOK = [((2.64, 1.02), (0.48, 0.22)), ((2.54, 1.32), (0.42, 0.17)), ((2.32, 1.46), (0.34, 0.13)), ((2.12, 1.4), (0.22, 0.08))]
# bracos em jorro saindo do flanco e abrindo ligeiramente a frente com espuma nas pontas
SH = {"L": (0.54, 1.44, 0.08), "R": (-0.54, 1.44, 0.08)}
EL = {"L": (0.82, 1.04, 0.38), "R": (-0.82, 1.04, 0.38)}
WR = {"L": (0.88, 0.72, 1.02), "R": (-0.88, 0.72, 1.02)}


def make():
    W.puddle(0.95, [(40, 0.82, 0.34), (140, 0.8, 0.34), (220, 0.78, 0.32), (305, 0.82, 0.34), (0, 1.02, 0.3)], tone="pool", inner="body_dk")
    W.mass(BODY + HOOK[1:], sides=16)      # onda afinada na cintura e arqueada na crista
    W.lip(2.62, 1.18, 0.50, 0.20, drops=3)  # espuma quebrando na crista com gotas
    for s in (-1, 1):                      # pequenos borrifos nos ombros da onda
        W.ball("spine", "lt", (s * 0.64, 1.88, 0.24), 0.22)
        W.ball("spine", "foam", (s * 0.68, 2.02, 0.34), 0.13)
    for side in "LR":
        W.jet(side, SH[side], EL[side], WR[side], 0.25, tone="lt", foam="foam")


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


def spill_flat(arm):
    """Ao derramar na morte (keyed_spill), a coluna de agua achata e espalha no chao em vez de ficar rigida como barril."""
    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["wraith"]["spill"]
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        d = 1 + (f - first) * 9 / max(last - first, 1)
        t = min(max((d - 3.0) / 2.2, 0.0), 1.0)
        w = t * t * (3 - 2 * t)
        for name, sx, sy, sz in (("base", 1.25, 1.0, 0.62), ("spine", 1.30, 1.0, 0.58), ("head", 1.25, 1.0, 0.58)):
            pb = arm.pose.bones[name]
            pb.scale = Vector((1 + (sx - 1) * w, 1 + (sy - 1) * w, 1 + (sz - 1) * w))
            pb.keyframe_insert("scale", frame=f)
    arm.animation_data.action = None
    H._grounded(arm, act, motion["floor"], motion.get("grounds", "root"))


H.build("h02X", "wraith", PALETTE, make, joints(), hand="L:-;R:-", keyed=spill_flat)
