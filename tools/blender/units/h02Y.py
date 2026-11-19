"""Greater Elemental Of Water (h02Y): corpo liquido, refeito a pedido do usuario em 2026-11-19 (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02Y.py -- <out.glb>

A onda grande: coluna d'agua alta e esguia que sobe de uma poca pequena e escura, crista central alta que quebra
a frente, duas cristas de ombro enroladas e uma barbatana de onda atras, todas com espuma. Os bracos sao jatos
longos que escorrem das cristas de ombro e abrem em respingo grande. O maior dos tres de agua (h02W: uma crista,
claro; h02X: tres cristas, medio): o mais escuro, teal profundo. Sem conchas nem ombreiras.
A agua e pesada por altura entre base, spine e head: o corpo ondula nos clipes da familia.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # teal profundo, fora do azul de time; base petroleo, espuma quase branca nas cristas
    "deep": 0x123E44, "body_dk": 0x16585C, "body": 0x1F7A7A, "lt": 0x62C4BE, "foam": 0xD8ECEA, "aqua": 0x10A8A6,
    "jet": 0x2E9A96,
}

SH_X = 0.95
ARM_Z = 0.26

# cristas de perfil: (y, z) e (meia largura, meia espessura) de cada anel; sobem, arqueiam e quebram a frente
WAVE = [((0.06, -0.05), (0.5, 0.42)), ((0.5, -0.2), (0.32, 0.28)), ((1.1, -0.38), (0.36, 0.28)),
        ((1.7, -0.46), (0.42, 0.28)), ((2.25, -0.36), (0.46, 0.27)), ((2.7, -0.08), (0.46, 0.25)),
        ((2.92, 0.42), (0.44, 0.23)), ((2.84, 0.95), (0.4, 0.22)), ((2.52, 1.4), (0.32, 0.2)),
        ((2.12, 1.5), (0.08, 0.07))]
WAVE_TONES = ["body_dk", "body_dk", "body", "body", "body", "aqua", "lt", "foam", "foam"]     # lombo aqua: o acento
SHOULDER = [((1.1, -0.3), (0.26, 0.22)), ((1.7, -0.36), (0.38, 0.25)), ((2.14, -0.14), (0.4, 0.24)),
            ((2.3, 0.32), (0.36, 0.23)), ((2.16, 0.78), (0.3, 0.21)), ((1.84, 0.94), (0.07, 0.06))]
SHOULDER_TONES = ["body", "aqua", "lt", "foam", "foam"]
SHOULDER_X = 0.74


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
    H.soft(H.frustum("spine", "body_dk", (0, 1.2, -0.06), (0, 2.2, -0.04), (0.22, 0.06), (0.3, 0.06), sides=4), flow)  # oco
    fin = [(0, 0.9, -0.5), (0, 1.7, -0.86), (0, 2.4, -1.0), (0, 2.86, -0.84), (0, 3.02, -0.52)]     # barbatana atras
    for i, tone in enumerate(("body", "body", "aqua", "foam")):
        radii = [(0.16, 0.34), (0.15, 0.36), (0.13, 0.3), (0.11, 0.22), (0.04, 0.05)]
        H.soft(H.frustum("spine", tone, fin[i], fin[i + 1], radii[i], radii[i + 1], sides=4), flow)
    drop(0.2, 2.14, 1.4, 0.15)
    drop(-0.74, 1.86, 0.86, 0.13)
    drop(0.78, 1.82, 0.88, 0.13)



def pool():
    """Poca pequena e escura em tres lobos (nao e disco) e o rabicho para tras, que centra o corpo no disco de time."""
    H.frustum("root", "deep", (0, 0.0, -0.05), (0, 0.07, -0.05), (0.86, 0.7), (0.78, 0.62), sides=7)
    H.frustum("root", "deep", (0.42, 0.0, 0.3), (0.42, 0.05, 0.3), (0.3, 0.26), (0.24, 0.2), sides=6)
    H.frustum("root", "deep", (-0.36, 0.0, -0.42), (-0.36, 0.045, -0.42), (0.3, 0.24), (0.24, 0.18), sides=6)
    H.chain("base", "body_dk", [(0, 0.3, -0.3), (0, 0.14, -0.85), (0, 0.05, -1.3)],
            [(0.26, 0.2), (0.16, 0.1), (0.03, 0.03)], sides=6)


def jets():
    """Bracos: jato grosso que escorre da crista de ombro, arqueia a frente e abre num respingo claro."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.chain(arm, "jet", [(s * 0.82, 1.84, 0.0), (s * 1.1, 1.64, 0.16), (s * 1.0, 1.16, 0.3)],
                [(0.26, 0.24), (0.22, 0.21), (0.18, 0.18)], sides=6)
        H.chain(fore, "jet", [(s * 1.0, 1.16, 0.3), (s * 1.04, 0.9, 0.62), (s * 1.04, 0.8, 0.84)],
                [(0.18, 0.18), (0.16, 0.16), (0.16, 0.16)], sides=6)
        H.frustum(fore, "lt", (s * 1.04, 0.82, 0.82), (s * 1.04, 0.54, 1.14), (0.16, 0.16), (0.52, 0.52), sides=7)   # leque
        H.frustum(fore, "foam", (s * 1.04, 0.54, 1.14), (s * 1.04, 0.49, 1.2), (0.52, 0.52), (0.4, 0.4), sides=7)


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


H.build("h02Y", "wraith", PALETTE, make, joints())
