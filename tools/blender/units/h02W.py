"""Lesser Elemental Of Water (h02W): corpo liquido, refeito a pedido do usuario em 2026-11-19 (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02W.py -- <out.glb>

Uma onda so: coluna d'agua em fita que sobe de uma poca pequena e escura, abre em leque e quebra a frente numa crista
unica com labio de espuma virado para baixo. Os bracos sao dois jatos que saem dos lados da onda, arqueiam a frente e
abrem em respingo. E o menor dos tres de agua (h02X tem duas cristas de ombro, h02Y tres cristas e barbatana): o mais
claro, verde-agua. A fita e pesada por altura entre base, spine e head: o corpo ondula nos clipes da familia.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # verde-agua claro, fora do azul de time; base petroleo-esverdeada, espuma quase branca na crista
    "deep": 0x1C5E5C, "body_dk": 0x2FA595, "body": 0xA6F0DE, "lt": 0xBDF5E4, "foam": 0xDDF5EE, "aqua": 0x10D8C0,
    "jet": 0x1FA890,
}

SH_X = 0.78
ARM_Z = 0.1

# a onda de perfil: (y, z) e (meia largura, meia espessura) de cada anel; sobe, abre em leque e quebra a frente
WAVE = [((0.06, -0.05), (0.5, 0.42)), ((0.45, -0.2), (0.34, 0.3)), ((0.95, -0.36), (0.42, 0.3)),
        ((1.45, -0.4), (0.62, 0.3)), ((1.9, -0.26), (0.82, 0.28)), ((2.25, 0.05), (0.8, 0.25)),
        ((2.44, 0.55), (0.72, 0.24)), ((2.36, 1.05), (0.6, 0.23)), ((2.04, 1.5), (0.46, 0.21)),
        ((1.62, 1.6), (0.1, 0.08))]
WAVE_TONES = ["body_dk", "body_dk", "body", "body", "aqua", "aqua", "lt", "foam", "foam"]     # lombo aqua: o acento


def flow(p):
    """Peso por altura: a agua dobra inteira, da base a crista, em vez de girar em blocos."""
    y = p[1]
    if y < 0.6:
        return {"base": 1.0}
    if y < 1.5:
        t = (y - 0.6) / 0.9
        return {"base": 1 - t, "spine": t}
    if y < 2.3:
        t = (y - 1.5) / 0.8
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
    ribbon(WAVE_TONES, WAVE)
    H.soft(H.frustum("spine", "body_dk", (0, 1.15, -0.06), (0, 1.9, 0.04), (0.26, 0.06), (0.4, 0.06), sides=4), flow)  # oco
    drop(0.22, 1.66, 1.5, 0.14)
    drop(-0.18, 1.6, 1.3, 0.12)


def pool():
    """Poca pequena e escura em tres lobos (nao e disco) e o rabicho para tras, que centra o corpo no disco de time."""
    H.frustum("root", "deep", (0, 0.0, -0.05), (0, 0.07, -0.05), (0.86, 0.7), (0.78, 0.62), sides=7)
    H.frustum("root", "deep", (0.42, 0.0, 0.3), (0.42, 0.05, 0.3), (0.3, 0.26), (0.24, 0.2), sides=6)
    H.frustum("root", "deep", (-0.36, 0.0, -0.42), (-0.36, 0.045, -0.42), (0.3, 0.24), (0.24, 0.18), sides=6)
    H.chain("base", "body_dk", [(0, 0.3, -0.3), (0, 0.14, -0.85), (0, 0.05, -1.3)],
            [(0.26, 0.2), (0.16, 0.1), (0.03, 0.03)], sides=6)


def jets():
    """Bracos: a borda do leque escorre em jato grosso pelos lados, arqueia a frente e abre num respingo claro."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.chain(arm, "jet", [(s * 0.66, 1.98, -0.1), (s * 1.1, 1.9, 0.24), (s * 1.24, 1.56, 0.6)],
                [(0.22, 0.2), (0.18, 0.17), (0.15, 0.15)], sides=6)
        H.chain(fore, "jet", [(s * 1.24, 1.56, 0.6), (s * 1.22, 1.24, 0.88), (s * 1.18, 1.08, 1.0)],
                [(0.15, 0.15), (0.14, 0.14), (0.14, 0.14)], sides=6)
        H.frustum(fore, "lt", (s * 1.18, 1.1, 1.0), (s * 1.14, 0.78, 1.22), (0.14, 0.14), (0.46, 0.46), sides=7)   # leque
        H.frustum(fore, "foam", (s * 1.14, 0.78, 1.22), (s * 1.13, 0.72, 1.26), (0.46, 0.46), (0.36, 0.36), sides=7)


def make():
    wave()
    pool()
    jets()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * SH_X, 1.1, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.1, ARM_Z), (s * SH_X, 0.6, ARM_Z))
    return out


# grip: os jatos pendem a frente e medem como laminas; dito "maos nuas", o soco passa o attack_gate
H.build("h02W", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
