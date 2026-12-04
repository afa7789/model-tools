"""Guerreiro Saltalodo (n00I), pilot 2, arm FORMA: every piece is modelled in n00I_forma.forma (Forma-Pipe); the rig,
palette, skin and clips are hand_unit's. Joints, pose constants, the mallet overlay and the H.build arguments are those
of tools/blender/units/n00I.py, unchanged.

    FORMA=$PWD/tools/pilot2/forma-bin UNIT_SCRIPT=tools/pilot2/n00I_forma.py OUT_ID=n00I-p2-forma \
        tools/blender/hand_review.sh n00I biped
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import forma_bridge as FB  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # the original's, plus a dark olive (brow), a dark green (joints) and two stone tones (mallet faces)
    "green": 0x11A75C, "green_dk": 0x0C8A4A, "olive": 0xA9A31A, "lime": 0x8DBF1E, "pale": 0xD7E57F,
    "fin": 0xC4E63A, "teal": 0x13927A, "eye": 0x3FE6F0, "tooth": 0xF2DDA0, "mouth": 0x7A1228, "tongue": 0xD84A5A,
    "pink": 0xC0409A, "rope": 0xD9A857, "stone": 0x7C7D82, "wood": 0x6B4428,
    "olive_dk": 0x7C7612, "stone_lt": 0xA3A4AA, "stone_dk": 0x55565C,
}

# juntas (família biped): quadril baixo e atrás, joelhos abertos à frente
HIP, KNEE, ANKLE, TOE = (0.3, 0.95, -0.45), (0.8, 0.68, 0.1), (0.55, 0.15, -0.35), (1.0, 0.07, 0.35)
SH, EL_L, WR_L = (0.62, 1.62, -0.05), (0.8, 1.05, 0.1), (0.4, 0.45, 0.35)
# pose do papel shoulder (idle_shoulder / walk_shoulder): cotovelo direito dobrado, punho fora do ombro, o malho deita
# sobre o ombro direito fora da barbatana da bochecha (cabeça de pedra atrás do ombro, longe do crânio)
EL_R, HAND_R = (0.98, 1.25, 0.2), (-0.96, 1.72, 0.5)
AIM = Vector((-0.04, 0.54, -1.0)).normalized()


def mx(s, p):
    return (s * p[0], p[1], p[2])


def make():
    FB.load(pathlib.Path(__file__).with_name("n00I_forma.forma"))


def joints():
    out = {"pelvis": ((0, 0.95, -0.5), (0, 1.25, -0.42)), "spine": ((0, 1.25, -0.42), (0, 1.65, -0.05)),
           "head": ((0, 1.65, -0.05), (0, 1.95, 0.55)),
           "arm.L": (SH, EL_L), "forearm.L": (EL_L, WR_L),
           "arm.R": (mx(-1, SH), mx(-1, EL_R)), "forearm.R": (mx(-1, EL_R), HAND_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = (mx(s, HIP), mx(s, KNEE))
        out[f"shin.{side}"] = (mx(s, KNEE), mx(s, ANKLE))
        out[f"foot.{side}"] = (mx(s, ANKLE), mx(s, TOE))
    return out


def mallet_chop(arm):
    """Golpe de malho aberto pelo lado direito: ergue alto fora da cabeça, desce forte à frente fora do focinho e volta
    pelo mesmo arco externo (sem nunca cruzar o crânio grande do murloc)."""
    arm_t = [(0.0, (0, 0, 0)), (0.20, (-22, -16, -24)), (0.34, (-28, -18, -28)),
             (0.47, (38, -14, -16)), (0.58, (34, -14, -16)), (0.76, (-14, -18, -24)), (1.0, (0, 0, 0))]
    fore_t = [(0.0, (0, 0, 0)), (0.20, (24, 0, -10)), (0.34, (32, 0, -12)),
              (0.47, (108, 0, -6)), (0.58, (104, 0, -6)), (0.76, (28, 0, -10)), (1.0, (0, 0, 0))]

    def pose_at(f, first, last, hit):
        t = (f - first) / max(last - first, 1)
        if hit:
            # alinha o pico do golpe (0.47) exatamente no frame de contato do clipe
            if f <= hit:
                t = 0.47 * (f - first) / max(hit - first, 1)
            else:
                t = 0.47 + 0.53 * (f - hit) / max(last - hit, 1)
        return {"arm.R": K.ease(arm_t, t), "forearm.R": K.ease(fore_t, t)}, {}

    K.overlay(arm, {"attack": (pose_at, ("arm.R", "forearm.R"))})


# o malho sobre o ombro direito: arco externo sem cruzar o crânio; flat deita o cadáver no chão
_M = AIM * 1.7
H.build("n00I", "biped", PALETTE, make, joints(), hand=f"R:{-_M.x:.2f},{_M.z:.2f},{_M.y:.2f}",
        own_arm=True, faced=True, flat=True, keyed=mallet_chop)
