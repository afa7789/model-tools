"""Elemental Of Water (h02X): corpo liquido, refeito a pedido do usuario em 2026-11-19 (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02X.py -- <out.glb>

Coluna d'agua que sobe de uma poca pequena e escura com TRES cristas: a central, que quebra a frente, e duas cristas
de ombro enroladas, cada uma com labio de espuma. Os bracos sao jatos que escorrem das cristas de ombro, arqueiam a
frente e abrem em respingo. Valor medio dos tres de agua (h02W claro e de uma crista so; h02Y escuro, mais alto, com
barbatana): aqua/ciano-esverdeado.
A agua e pesada por altura entre base, spine e head: o corpo ondula nos clipes da familia.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # aqua medio, fora do azul de time; base petroleo-esverdeada, espuma quase branca nas cristas
    "deep": 0x18504F, "body_dk": 0x1F8A8C, "body": 0x45B8B4, "lt": 0xA8E8E0, "foam": 0xDDF2EE, "aqua": 0x1CF0DC,
    "jet": 0x1F8A8C,
}

SH_X = 1.05
ARM_Z = 0.26

# cristas de perfil: (y, z) e (meia largura, meia espessura) de cada anel; sobem, arqueiam e quebram a frente
WAVE = [((0.06, -0.05), (0.5, 0.42)), ((0.45, -0.16), (0.3, 0.27)), ((0.95, -0.28), (0.36, 0.27)),
        ((1.5, -0.32), (0.46, 0.28)), ((2.0, -0.24), (0.56, 0.27)), ((2.42, 0.0), (0.56, 0.25)),
        ((2.62, 0.4), (0.5, 0.23)), ((2.54, 0.8), (0.42, 0.22)), ((2.28, 1.1), (0.32, 0.2)),
        ((1.96, 1.16), (0.08, 0.07))]
WAVE_TONES = ["body_dk", "body_dk", "body", "body", "aqua", "aqua", "lt", "foam", "foam"]     # lombo aqua: o acento
SHOULDER = [((1.2, -0.25), (0.24, 0.2)), ((1.6, -0.3), (0.34, 0.24)), ((1.92, -0.12), (0.36, 0.23)),
            ((2.04, 0.26), (0.34, 0.22)), ((1.9, 0.64), (0.28, 0.2)), ((1.62, 0.78), (0.07, 0.06))]
SHOULDER_TONES = ["body", "aqua", "foam", "foam", "foam"]
SHOULDER_X = 0.95


def flow(p):
    """Peso por altura: a agua dobra inteira, da base a crista, em vez de girar em blocos."""
    y = p[1]
    if y < 0.6:
        return {"base": 1.0}
    if y < 1.5:
        t = (y - 0.6) / 0.9
        return {"base": 1 - t, "spine": t}
    if y < 1.9:
        return {"spine": 1.0}
    if y < 2.7:
        t = (y - 1.9) / 0.8
        return {"spine": 1 - t, "head": t}
    return {"head": 1.0}


def ribbon(tones, rings, x=0.0, sides=8):
    """Fita de agua pelos aneis ((y, z), raios), um tom por trecho, pesada por altura."""
    for i, tone in enumerate(tones):
        (ya, za), ra = rings[i]
        (yb, zb), rb = rings[i + 1]
        H.soft(H.frustum("spine", tone, (x, ya, za), (x, yb, zb), ra, rb, sides=sides), flow)


def drop(x, y, z, r):
    """Gota em lagrima que pinga da crista."""
    H.soft(H.frustum("head", "lt", (x, y, z), (x, y - 0.3, z), (r * 0.4, r * 0.4), (r, r), sides=5), flow)
    H.soft(H.frustum("head", "lt", (x, y - 0.3, z), (x, y - 0.44, z), (r, r), (0.03, 0.03), sides=5), flow)


def wave():
    """Crista central que quebra a frente e as duas cristas de ombro enroladas, cada uma com labio de espuma."""
    ribbon(WAVE_TONES, WAVE)
    for s in (-1, 1):
        ribbon(SHOULDER_TONES, SHOULDER, x=s * SHOULDER_X, sides=6)
        H.frustum("spine", "body", (0, 1.45, -0.28), (s * SHOULDER_X, 1.62, -0.28), (0.26, 0.2), (0.26, 0.2), sides=6)   # a agua que liga
    H.soft(H.frustum("spine", "body_dk", (0, 1.15, -0.06), (0, 2.0, 0.0), (0.24, 0.06), (0.32, 0.06), sides=4), flow)  # oco
    drop(0.2, 1.96, 1.1, 0.14)
    drop(-0.95, 1.62, 0.72, 0.12)
    drop(0.98, 1.58, 0.7, 0.12)



def pool():
    """Poca pequena e escura em tres lobos (nao e disco) e o rabicho para tras, que centra o corpo no disco de time."""
    H.frustum("root", "deep", (0, 0.0, -0.05), (0, 0.07, -0.05), (0.86, 0.7), (0.78, 0.62), sides=7)
    H.frustum("root", "deep", (0.42, 0.0, 0.3), (0.42, 0.05, 0.3), (0.3, 0.26), (0.24, 0.2), sides=6)
    H.frustum("root", "deep", (-0.36, 0.0, -0.42), (-0.36, 0.045, -0.42), (0.3, 0.24), (0.24, 0.18), sides=6)
    H.chain("base", "body_dk", [(0, 0.3, -0.3), (0, 0.14, -0.75), (0, 0.05, -1.1)],
            [(0.26, 0.2), (0.16, 0.1), (0.03, 0.03)], sides=6)


def jets():
    """Bracos: jato grosso que escorre da crista de ombro, arqueia a frente e abre num respingo claro."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.chain(arm, "jet", [(s * 0.95, 1.72, 0.0), (s * 1.18, 1.56, 0.16), (s * 1.1, 1.16, 0.3)],
                [(0.24, 0.22), (0.2, 0.19), (0.16, 0.16)], sides=6)
        H.chain(fore, "jet", [(s * 1.1, 1.16, 0.3), (s * 1.1, 0.92, 0.56), (s * 1.1, 0.82, 0.74)],
                [(0.16, 0.16), (0.15, 0.15), (0.15, 0.15)], sides=6)
        H.frustum(fore, "lt", (s * 1.1, 0.84, 0.72), (s * 1.1, 0.6, 1.02), (0.15, 0.13), (0.5, 0.2), sides=6)   # leque chato
        H.frustum(fore, "foam", (s * 1.1, 0.6, 1.02), (s * 1.1, 0.5, 1.14), (0.5, 0.2), (0.3, 0.06), sides=6)


def make():
    wave()
    pool()
    jets()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * SH_X, 1.16, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.16, ARM_Z), (s * SH_X, 0.6, ARM_Z))
    return out


# grip: os jatos pendem a frente e medem como laminas; dito "maos nuas", o soco passa o attack_gate
H.build("h02X", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
