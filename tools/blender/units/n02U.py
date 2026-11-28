"""Razormane (n02U): medido em artifacts/model-sheets/refs/n02U/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02U.py -- <out.glb>

Javali em pe, bruto: ombros enormes, barriga, couro laranja-ferrugem, juba vinho com leque de espinhos claros da nuca
a cintura, presas grandes em creme. Pose do papel shoulder (idle_shoulder / walk_shoulder): a mao direita (da unidade)
segura a clava a frente do ombro, a cabeca da clava deita no ombro e aponta para tras e para cima.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # laranja-ferrugem no lugar do areia; nada de preto chapado
    "skin": 0xC8642A, "skin_dk": 0xA04C1E, "belly": 0xEED2A4, "mane": 0x7A1424, "quill": 0xE2DCCC, "quill_dk": 0x8E6A58, "hoof": 0x3A2A26,
    "leg": 0x7A3E26, "snout": 0xF2D6B4, "tusk": 0xF6ECCC, "club": 0x3A2620, "band": 0xC6CAD2,
    "gold": 0xF2B41E, "flame": 0xFF7A1E, "ear": 0x8A4A2A,
}

SH, EL, WR = (0.6, 1.74, 0.0), (0.72, 1.2, 0.05), (0.62, 0.76, 0.12)
HIP, KNEE, ANKLE = 0.9, 0.46, 0.14
# clava no ombro direito: a mao a frente do ombro, a cabeca para tras e para cima (55 graus)
ELBOW_R, HAND = (-0.8, 1.3, 0.2), Vector((-0.72, 1.72, 0.52))
AIM = Vector((-0.34, 0.8, -0.46))      # clava inclinada para FORA: sai do leque de espinhos


def head():
    H.frustum("head", "skin", (0, 2.0, 0.15), (0, 2.2, 0.55), (0.34, 0.32), (0.3, 0.28), sides=8)
    H.frustum("head", "snout", (0, 2.08, 0.45), (0, 1.96, 1.0), (0.27, 0.24), (0.22, 0.19), sides=8)       # focinho grande e claro
    H.frustum("head", "hoof", (0, 1.96, 0.99), (0, 1.94, 1.08), (0.2, 0.17), (0.17, 0.14), sides=8)          # disco do nariz
    H.frustum("head", "gold", (0, 2.26, 0.5), (0, 2.4, 0.46), (0.32, 0.17), (0.32, 0.17), sides=4)        # faixa da testa: o acento no alto
    H.frustum("head", "mane", (0, 2.2, 0.05), (0, 2.5, -0.15), (0.24, 0.22), (0.14, 0.12), sides=6)
    for s in (-1, 1):
        H.chain("head", "tusk", [(s * 0.22, 1.84, 0.78), (s * 0.44, 1.92, 0.98), (s * 0.5, 2.2, 1.04), (s * 0.44, 2.44, 1.0)],
                [(0.15, 0.15), (0.14, 0.14), (0.1, 0.1), (0.04, 0.04)], sides=4)       # presas grossas para fora do vulto da cabeca
        H.chain("head", "quill", [(s * 0.28, 2.2, 0.2), (s * 0.48, 2.4, 0.15), (s * 0.44, 2.66, 0.08)],
                [(0.12, 0.11), (0.09, 0.08), (0.02, 0.02)], sides=4)
        H.frustum("head", "ear", (s * 0.22, 2.3, 0.25), (s * 0.3, 2.48, 0.2), (0.1, 0.04), (0.02, 0.01), sides=4)


def torso():
    H.frustum("spine", "skin_dk", (0, 0.75, 0), (0, 1.3, 0.05), (0.42, 0.36), (0.52, 0.42), sides=8)
    H.frustum("spine", "belly", (0, 0.8, 0.3), (0, 1.3, 0.34), (0.3, 0.16), (0.34, 0.16), sides=8)
    H.frustum("spine", "skin", (0, 1.25, 0.02), (0, 1.8, 0.1), (0.5, 0.4), (0.64, 0.44), sides=8)
    H.frustum("spine", "skin", (0, 1.8, 0.1), (0, 2.05, 0.15), (0.64, 0.44), (0.34, 0.3), sides=8)
    H.frustum("spine", "mane", (0, 1.1, -0.36), (0, 2.15, -0.34), (0.3, 0.14), (0.54, 0.17), sides=6)
    # sete espinhos separados e grossos, raiz escura e ponta clara, abrindo para cima e para fora (nao uma placa)
    for x, y, z in ((-0.4, 2.12, -0.26), (0.0, 2.2, -0.3), (0.4, 2.12, -0.26), (-0.3, 1.68, -0.42), (0.3, 1.68, -0.42),
                    (-0.2, 1.24, -0.42), (0.2, 1.24, -0.42)):
        tip = (x * 2.1, y + 0.5, z - 0.62)
        half = tuple(a + (b - a) * 0.42 for a, b in zip((x, y, z), tip))
        H.frustum("spine", "quill_dk", (x, y, z), half, (0.16, 0.15), (0.11, 0.1), sides=4)
        H.frustum("spine", "quill", half, tip, (0.11, 0.1), (0.025, 0.025), sides=4)
    H.frustum("pelvis", "skin_dk", (0, 0.7, 0), (0, 1.0, 0), (0.42, 0.36), (0.44, 0.38), sides=8)
    H.frustum("pelvis", "club", (0, 0.92, 0.02), (0, 1.06, 0.03), (0.5, 0.48), (0.51, 0.49), sides=8)       # cinturao de couro
    H.frustum("pelvis", "band", (0, 0.9, 0.5), (0, 1.08, 0.52), (0.12, 0.05), (0.1, 0.05), sides=4)         # fivela
    for s in (-1, 1):       # tanga de couro em duas abas
        H.frustum("pelvis", "club", (s * 0.2, 0.94, 0.42), (s * 0.22, 0.56, 0.4), (0.19, 0.05), (0.13, 0.04), sides=4)
    H.chain("pelvis", "skin_dk", [(0, 0.95, -0.38), (0, 0.85, -0.62), (0, 0.55, -0.7), (0, 0.35, -0.66)],
            [(0.07, 0.07), (0.06, 0.06), (0.05, 0.05), (0.03, 0.03)], sides=6)
    H.frustum("pelvis", "flame", (0, 0.36, -0.66), (0, 0.1, -0.6), (0.1, 0.03), (0.01, 0.01), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "skin_dk", (s * 0.3, KNEE, 0.04), (s * 0.28, HIP + 0.1, 0), (0.25, 0.25), (0.33, 0.33), sides=8)
        H.frustum(f"shin.{side}", "leg", (s * 0.3, 0.12, -0.02), (s * 0.3, KNEE + 0.06, 0.04), (0.2, 0.2), (0.27, 0.27), sides=8)
        H.frustum(f"foot.{side}", "hoof", (s * 0.3, 0.12, -0.08), (s * 0.3, 0.08, 0.1), (0.2, 0.12), (0.2, 0.1), sides=6)
        H.frustum(f"foot.{side}", "hoof", (s * 0.3, 0.1, 0.05), (s * 0.3, 0.06, 0.46), (0.2, 0.1), (0.14, 0.06), sides=6)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"arm.{side}", "skin", (s * 0.45, 1.85, 0), (s * 0.62, 1.8, 0.02), (0.26, 0.26), (0.3, 0.3), sides=8)
    # esquerdo: pende e balanca
    H.frustum("arm.L", "skin", SH, EL, (0.28, 0.27), (0.23, 0.22), sides=8)
    H.frustum("forearm.L", "skin", (EL[0], EL[1] + 0.05, EL[2]), (WR[0], WR[1] + 0.05, WR[2]), (0.24, 0.23), (0.27, 0.26), sides=8)
    H.frustum("forearm.L", "skin_dk", (WR[0], WR[1] + 0.05, WR[2]), (WR[0], WR[1] - 0.25, WR[2] + 0.02), (0.27, 0.25), (0.2, 0.18), sides=8)
    H.frustum("forearm.L", "skin_dk", (WR[0] - 0.22, WR[1] - 0.02, WR[2] + 0.1), (WR[0] - 0.12, WR[1] - 0.26, WR[2] + 0.2), (0.09, 0.09), (0.07, 0.07), sides=4)   # polegar do punho
    # direito: dobrado, o punho a frente do ombro segura a clava
    elbow = Vector(ELBOW_R)
    H.frustum("arm.R", "skin", (-SH[0], SH[1], SH[2]), elbow, (0.28, 0.27), (0.23, 0.22), sides=8)
    H.frustum("forearm.R", "skin", elbow, elbow.lerp(HAND, 0.75), (0.24, 0.23), (0.25, 0.24), sides=8)
    H.frustum("forearm.R", "skin_dk", elbow.lerp(HAND, 0.7), elbow.lerp(HAND, 1.2), (0.26, 0.25), (0.22, 0.2), sides=8)
    # dedos fechados em volta do cabo e polegar por cima: a mao segura a clava
    H.frustum("forearm.R", "skin_dk", HAND + Vector((0.2, -0.04, 0.2)), HAND + Vector((-0.2, 0.0, 0.26)), (0.1, 0.12), (0.1, 0.12), sides=4)
    H.frustum("forearm.R", "skin_dk", HAND + Vector((0.2, 0.1, 0.02)), HAND + Vector((0.08, 0.3, 0.1)), (0.08, 0.08), (0.06, 0.06), sides=4)


def club():
    def at(d):
        return HAND + AIM * d
    H.frustum("forearm.R", "club", at(-0.38), at(0.85), (0.12, 0.12), (0.16, 0.16), sides=6)
    H.frustum("forearm.R", "club", at(0.85), at(1.75), (0.25, 0.25), (0.36, 0.36), sides=8)       # cabeca da clava
    for d in (0.95, 1.5):
        H.frustum("forearm.R", "band", at(d), at(d + 0.16), (0.3 + (d - 0.95) * 0.12, 0.3 + (d - 0.95) * 0.12),
                  (0.32 + (d - 0.95) * 0.12, 0.32 + (d - 0.95) * 0.12), sides=8)


def make():
    head()
    torso()
    legs()
    arms()
    club()


def joints():
    out = {"pelvis": ((0, HIP - 0.05, 0), (0, 1.15, 0)), "spine": ((0, 1.15, 0), (0, 1.85, 0.1)),
           "head": ((0, 1.85, 0.2), (0, 2.2, 0.8))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * 0.28, HIP, 0), (s * 0.3, KNEE, 0.04))
        out[f"shin.{side}"] = ((s * 0.3, KNEE, 0.04), (s * 0.3, ANKLE, -0.02))
        out[f"foot.{side}"] = ((s * 0.3, ANKLE, -0.02), (s * 0.3, 0.06, 0.4))
    out["arm.L"], out["forearm.L"] = (SH, EL), (EL, WR)
    out["arm.R"], out["forearm.R"] = ((-SH[0], SH[1], SH[2]), ELBOW_R), (ELBOW_R, tuple(HAND))
    return out


def _warcry_spell(f, first, last, _hit):
    """Grito de guerra (spell): dobra o cotovelo esquerdo erguendo o punho bem alto para o ceu acima do ombro
    (nunca em meio T-pose rigido para o lado) enquanto ergue o focinho e levanta a clava no ombro direito."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-14.0, -10.0, 0.0),
        "head": sc(-18.0, 6.0, 0.0),
        "arm.L": sc(-146.0, -12.0, 22.0),
        "forearm.L": sc(-20.0, -10.0, -8.0),
        "arm.R": sc(12.0, 8.0, -14.0),
        "forearm.R": sc(10.0, 0.0, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_warcry_spell, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


H.build("n02U", "biped", PALETTE, make, joints(), hand="R:0.6,-0.82,1.43", own_arm=True, faced=True, keyed=animate)
