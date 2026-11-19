"""Greater Elemental Of Water (h02Y): corpo liquido (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02Y.py -- <out.glb>

O maior dos tres de agua (h02W: so o gancho, claro; h02X: rolo de espuma, medio): a massa lisa do concept, alta, com
TRES cristas: o gancho central com capa de espuma em bolhas e duas cristas de ombro que enrolam a frente (no lugar
das conchas do concept: sem bloco de armadura, pedido do usuario), o mesmo corpo dos outros dois, maior. O mais escuro, teal profundo.

Fase 3 (2026-11-19, "ainda nao parece agua"): passe de GEOMETRIA, o shader `water` fica. Saiu a fita em degraus e os
bracos em funil; entrou uma massa so em aneis de 12 lados, de um tom so (faixas de tom liam como aneis de gelo), com a
espuma em bulbos colados na crista. A agua e pesada por altura entre base, spine e head: o corpo ondula nos clipes da familia.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # teal profundo, fora do azul de time; base petroleo, espuma quase branca nas cristas
    "deep": 0x123E44, "body_dk": 0x16585C, "body": 0x1F7A7A, "lt": 0x62C4BE, "foam": 0xDCEFED, "aqua": 0x10A8A6,
    "jet": 0x16585C,
}

SH_X = 0.95
ARM_Z = 0.26

K = 0.85      # o corpo novo e mais alto em metros que o anterior: K devolve a altura que a unidade tinha na partida


def _scaled(make_frustum):
    """As pecas saem todas por H.frustum (H.chain tambem): escala aqui, as coordenadas do script ficam legiveis."""
    def frustum(bone, tone, a, b, ra, rb, sides=8):
        return make_frustum(bone, tone, tuple(v * K for v in a), tuple(v * K for v in b), (ra[0] * K, ra[1] * K),
                            (rb[0] * K, rb[1] * K), sides)
    return frustum


H.frustum = _scaled(H.frustum)


# a massa de frente: (y, z) e (meia largura, meia espessura) de cada anel; coluna alta, tronco largo, pescoco
BODY = [((0.04, 0.0), (0.90, 0.80)), ((0.22, 0.0), (0.64, 0.58)), ((0.65, -0.02), (0.42, 0.4)),
        ((1.15, -0.06), (0.46, 0.42)), ((1.6, -0.12), (0.64, 0.52)), ((1.98, -0.16), (0.9, 0.62)),
        ((2.28, -0.18), (0.94, 0.62)), ((2.52, -0.14), (0.72, 0.54)), ((2.74, -0.06), (0.52, 0.46)),
        ((2.96, 0.04), (0.42, 0.4))]
BODY_TONES = ["body_dk", "body_dk", "body", "body", "body", "body", "body", "body", "body"]
# o gancho central: sobe do pescoco e enrola a frente
HOOK = [((2.96, 0.04), (0.42, 0.4)), ((3.28, 0.24), (0.4, 0.34)), ((3.48, 0.6), (0.37, 0.29)),
        ((3.46, 1.02), (0.33, 0.24)), ((3.24, 1.32), (0.28, 0.2)), ((2.98, 1.38), (0.24, 0.18)), ((2.84, 1.3), (0.2, 0.15))]
HOOK_TONES = ["body", "body", "body", "body", "foam", "foam"]
# crista de ombro: (y, z) e raios, espelhada em x = +-SHOULDER_X
SHOULDER = [((2.2, -0.2), (0.34, 0.34)), ((2.52, -0.16), (0.32, 0.3)), ((2.72, 0.08), (0.29, 0.26)),
            ((2.72, 0.38), (0.26, 0.22)), ((2.56, 0.56), (0.22, 0.18)), ((2.42, 0.52), (0.12, 0.1))]
SHOULDER_TONES = ["body", "body", "body", "foam", "foam"]
SHOULDER_X = 0.8


def flow(p):
    """Peso por altura: a agua dobra inteira, da base a crista, em vez de girar em blocos."""
    y = p[1] / K
    if y < 0.6:
        return {"base": 1.0}
    if y < 1.5:
        t = (y - 0.6) / 0.9
        return {"base": 1 - t, "spine": t}
    if y < 2.7:
        t = (y - 1.5) / 1.2
        return {"spine": 1 - t, "head": t}
    return {"head": 1.0}


def ribbon(tones, rings, sides=12):
    """Massa de agua pelos aneis ((y, z), raios), um tom por trecho, pesada por altura."""
    for i, tone in enumerate(tones):
        (ya, za), ra = rings[i]
        (yb, zb), rb = rings[i + 1]
        H.soft(H.frustum("spine", tone, (0, ya, za), (0, yb, zb), ra, rb, sides=sides), flow)


def bead(bone, tone, c, r, weigh=flow):
    """Gota redonda (tres troncos: fundo, bojo, ombro curto), sem ponta: ponta le como gelo."""
    x, y, z = c
    for ya, yb, ra, rb in ((-r, -r * 0.4, 0.4, 0.92), (-r * 0.4, r * 0.3, 0.92, 0.9), (r * 0.3, r * 1.1, 0.9, 0.3)):
        piece = H.frustum(bone, tone, (x, y + ya, z), (x, y + yb, z), (r * ra, r * ra), (r * rb, r * rb), sides=7)
        if weigh:
            H.soft(piece, weigh)


def wave():
    ribbon(BODY_TONES, BODY)
    ribbon(HOOK_TONES, HOOK, sides=10)
    bead("head", "foam", (0.0, 2.9, 1.3), 0.34)                 # a capa de espuma: um bulbo grande e dois colados
    bead("head", "foam", (0.3, 3.1, 1.12), 0.24)
    bead("head", "foam", (-0.3, 3.1, 1.12), 0.24)
    bead("head", "foam", (0.0, 3.4, 1.16), 0.22)
    for s in (-1, 1):
        for i, tone in enumerate(SHOULDER_TONES):
            (ya, za), ra = SHOULDER[i]
            (yb, zb), rb = SHOULDER[i + 1]
            H.soft(H.frustum("spine", tone, (s * SHOULDER_X, ya, za), (s * SHOULDER_X, yb, zb), ra, rb, sides=8), flow)


def pool():
    """Poca pequena e escura em lobos (nao e disco): o disco de time fica a vista em volta."""
    H.frustum("root", "deep", (0, 0.0, 0.0), (0, 0.07, 0.0), (0.9, 0.76), (0.8, 0.66), sides=10)
    H.frustum("root", "deep", (0.56, 0.0, 0.36), (0.56, 0.05, 0.36), (0.32, 0.28), (0.26, 0.22), sides=8)
    H.frustum("root", "deep", (-0.5, 0.0, -0.46), (-0.5, 0.045, -0.46), (0.34, 0.28), (0.28, 0.22), sides=8)
    H.frustum("root", "body_dk", (-0.34, 0.0, 0.7), (-0.34, 0.04, 0.7), (0.17, 0.14), (0.13, 0.11), sides=7)   # respingo


def jets():
    """Bracos: o ombro escorre num lobo grosso que cai ao lado do corpo e fecha num punho em gota, escuro."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.chain(arm, "body", [(s * 0.74, 2.2, -0.12), (s * 1.08, 1.84, 0.04), (s * 1.16, 1.22, 0.2)],
                [(0.42, 0.44), (0.4, 0.4), (0.34, 0.34)], sides=10)
        H.chain(fore, "body", [(s * 1.16, 1.22, 0.2), (s * 1.18, 0.88, 0.3), (s * 1.16, 0.58, 0.36), (s * 1.14, 0.38, 0.38)],
                [(0.34, 0.34), (0.39, 0.37), (0.43, 0.41), (0.25, 0.24)], sides=10)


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
