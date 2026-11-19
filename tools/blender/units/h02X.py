"""Elemental Of Water (h02X): corpo liquido (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02X.py -- <out.glb>

O do meio dos tres de agua (h02W: menor e mais claro, so o gancho; h02Y: o mais alto e escuro, tres cristas): a massa
lisa do concept com tronco largo, ombros redondos de onde os bracos escorrem grossos ate punhos em gota, e o gancho
da crista que quebra a frente num ROLO DE ESPUMA (bola clara na ponta). Aqua medio.

Fase 3 (2026-11-19, "ainda nao parece agua"): passe de GEOMETRIA, o shader `water` fica. Saiu a fita em degraus com
tres cristas em arco e bracos em funil; entrou uma massa so em aneis de 12 lados, de um tom so (faixas de tom liam como
aneis de gelo), com a espuma num bulbo so na crista. A agua e pesada por altura entre base,
spine e head: o corpo ondula nos clipes da familia.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # aqua medio, fora do azul de time; base petroleo-esverdeada, espuma quase branca na crista
    "deep": 0x18504F, "body_dk": 0x1F8A8C, "body": 0x45B8B4, "lt": 0xA8E8E0, "foam": 0xE4F5F1, "aqua": 0x1CF0DC,
    "jet": 0x1F8A8C,
}

SH_X = 1.05
ARM_Z = 0.26

K = 0.83      # o corpo novo e mais alto em metros que o anterior: K devolve a altura que a unidade tinha na partida


def _scaled(make_frustum):
    """As pecas saem todas por H.frustum (H.chain tambem): escala aqui, as coordenadas do script ficam legiveis."""
    def frustum(bone, tone, a, b, ra, rb, sides=8):
        return make_frustum(bone, tone, tuple(v * K for v in a), tuple(v * K for v in b), (ra[0] * K, ra[1] * K),
                            (rb[0] * K, rb[1] * K), sides)
    return frustum


H.frustum = _scaled(H.frustum)


# a massa de frente: (y, z) e (meia largura, meia espessura) de cada anel; coluna, tronco largo, pescoco
BODY = [((0.04, 0.0), (0.88, 0.78)), ((0.22, 0.0), (0.62, 0.56)), ((0.6, -0.02), (0.4, 0.38)),
        ((1.05, -0.06), (0.46, 0.42)), ((1.45, -0.12), (0.66, 0.52)), ((1.8, -0.16), (0.9, 0.6)),
        ((2.08, -0.18), (0.92, 0.6)), ((2.3, -0.14), (0.7, 0.52)), ((2.5, -0.06), (0.5, 0.44)),
        ((2.7, 0.04), (0.4, 0.38))]
BODY_TONES = ["body_dk", "body_dk", "body", "body", "body", "body", "body", "body", "body"]
# o gancho da crista: sobe do pescoco e enrola a frente; a ponta e o rolo de espuma
HOOK = [((2.7, 0.04), (0.4, 0.38)), ((3.0, 0.24), (0.38, 0.32)), ((3.18, 0.58), (0.35, 0.27)),
        ((3.16, 0.98), (0.31, 0.22)), ((2.96, 1.26), (0.27, 0.19)), ((2.74, 1.3), (0.22, 0.16))]
HOOK_TONES = ["body", "body", "body", "foam", "foam"]


def flow(p):
    """Peso por altura: a agua dobra inteira, da base a crista, em vez de girar em blocos."""
    y = p[1] / K
    if y < 0.6:
        return {"base": 1.0}
    if y < 1.5:
        t = (y - 0.6) / 0.9
        return {"base": 1 - t, "spine": t}
    if y < 2.3:
        t = (y - 1.5) / 0.8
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
    bead("head", "foam", (0.0, 2.6, 1.28), 0.3)                 # o rolo de espuma na ponta do gancho
    bead("head", "foam", (0.27, 2.72, 1.18), 0.2)
    bead("head", "foam", (-0.27, 2.72, 1.18), 0.2)


def pool():
    """Poca pequena e escura em lobos (nao e disco): o disco de time fica a vista em volta."""
    H.frustum("root", "deep", (0, 0.0, 0.0), (0, 0.07, 0.0), (0.9, 0.76), (0.8, 0.66), sides=10)
    H.frustum("root", "deep", (0.56, 0.0, 0.36), (0.56, 0.05, 0.36), (0.32, 0.28), (0.26, 0.22), sides=8)
    H.frustum("root", "deep", (-0.5, 0.0, -0.46), (-0.5, 0.045, -0.46), (0.34, 0.28), (0.28, 0.22), sides=8)
    H.frustum("root", "body_dk", (-0.34, 0.0, 0.7), (-0.34, 0.04, 0.7), (0.17, 0.14), (0.13, 0.11), sides=7)   # respingo


def jets():
    """Bracos: o ombro redondo escorre num lobo grosso que cai ao lado do corpo e fecha num punho em gota, escuro."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.chain(arm, "body", [(s * 0.7, 2.06, -0.12), (s * 1.08, 1.76, 0.04), (s * 1.2, 1.2, 0.2)],
                [(0.42, 0.44), (0.4, 0.4), (0.33, 0.33)], sides=10)
        H.chain(fore, "body", [(s * 1.2, 1.2, 0.2), (s * 1.22, 0.86, 0.3), (s * 1.2, 0.56, 0.36), (s * 1.18, 0.36, 0.38)],
                [(0.33, 0.33), (0.38, 0.36), (0.42, 0.4), (0.24, 0.23)], sides=10)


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


H.build("h02X", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
