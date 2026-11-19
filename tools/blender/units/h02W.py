"""Lesser Elemental Of Water (h02W): corpo liquido, refeito a pedido do usuario em 2026-11-19 (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02W.py -- <out.glb>

Uma onda so: coluna d'agua em fita que sobe de uma poca pequena e escura, abre em leque e quebra a frente numa crista
unica com labio de espuma virado para baixo. Os bracos sao dois jatos que saem dos lados da onda, arqueiam a frente e
abrem em respingo. E o menor dos tres de agua (h02X tem duas cristas de ombro, h02Y tres cristas e barbatana): o mais
claro, verde-agua. A fita e pesada por altura entre base, spine e head: o corpo ondula nos clipes da familia.

Fase 3 (2026-11-19, "ainda nao parece agua"): passe de GEOMETRIA para a massa lisa do concept, o shader `water`
fica. Uma massa so, em aneis de 12 lados sem degraus: coluna que abre da poca, ombros largos e caidos de onde os
bracos escorrem grossos ate as maos em gota, e no topo o gancho da crista que enrola a frente com labio de espuma.
Um tom so na massa (faixas de tom liam como aneis de gelo), mais escuro onde empoca, espuma so no gancho.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # verde-agua claro, fora do azul de time; base petroleo-esverdeada, espuma quase branca na crista
    "deep": 0x1C5E5C, "body_dk": 0x2FA595, "body": 0x7FE6D2, "lt": 0xC4F7EA, "foam": 0xE6F8F2, "aqua": 0x10D8C0,
    "jet": 0x1FA890,
}

SH_X = 0.78
ARM_Z = 0.1

K = 0.86      # o corpo novo e mais alto em metros que o anterior: K devolve a altura que a unidade tinha na partida


def _scaled(make_frustum):
    """As pecas saem todas por H.frustum (H.chain tambem): escala aqui, as coordenadas do script ficam legiveis."""
    def frustum(bone, tone, a, b, ra, rb, sides=8):
        return make_frustum(bone, tone, tuple(v * K for v in a), tuple(v * K for v in b), (ra[0] * K, ra[1] * K),
                            (rb[0] * K, rb[1] * K), sides)
    return frustum


H.frustum = _scaled(H.frustum)


# a massa de frente: (y, z) e (meia largura, meia espessura) de cada anel; coluna, ombros caidos, pescoco
BODY = [((0.04, 0.0), (0.86, 0.78)), ((0.22, 0.0), (0.62, 0.56)), ((0.55, -0.02), (0.4, 0.38)),
        ((0.95, -0.05), (0.42, 0.4)), ((1.3, -0.1), (0.56, 0.48)), ((1.6, -0.14), (0.74, 0.56)),
        ((1.85, -0.16), (0.76, 0.56)), ((2.05, -0.14), (0.62, 0.5)), ((2.25, -0.08), (0.46, 0.42)),
        ((2.46, 0.02), (0.38, 0.36))]
BODY_TONES = ["body_dk", "body_dk", "body", "body", "body", "body", "body", "body", "body"]
# o gancho da crista: sobe do pescoco, enrola a frente e a ponta volta para baixo; a metade de fora e espuma
HOOK = [((2.46, 0.02), (0.38, 0.36)), ((2.74, 0.2), (0.36, 0.31)), ((2.92, 0.52), (0.33, 0.26)),
        ((2.9, 0.9), (0.29, 0.21)), ((2.7, 1.16), (0.24, 0.17)), ((2.44, 1.2), (0.18, 0.12)), ((2.28, 1.08), (0.05, 0.05))]
HOOK_TONES = ["body", "body", "body", "body", "foam", "foam"]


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
    bead("head", "foam", (0.0, 2.16, 1.1), 0.14)       # a gota presa na ponta do gancho


def pool():
    """Poca pequena e escura em lobos (nao e disco): o disco de time fica a vista em volta."""
    H.frustum("root", "deep", (0, 0.0, 0.0), (0, 0.07, 0.0), (0.84, 0.7), (0.74, 0.6), sides=10)
    H.frustum("root", "deep", (0.5, 0.0, 0.34), (0.5, 0.05, 0.34), (0.3, 0.26), (0.24, 0.2), sides=8)
    H.frustum("root", "deep", (-0.44, 0.0, -0.42), (-0.44, 0.045, -0.42), (0.32, 0.26), (0.26, 0.2), sides=8)
    H.frustum("root", "body_dk", (-0.3, 0.0, 0.62), (-0.3, 0.04, 0.62), (0.16, 0.13), (0.12, 0.1), sides=7)   # respingo


def jets():
    """Bracos: o ombro escorre num lobo grosso que cai ao lado do corpo e engorda na mao em gota, mais escura."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.chain(arm, "body", [(s * 0.56, 1.84, -0.1), (s * 0.86, 1.62, 0.02), (s * 0.98, 1.14, 0.14)],
                [(0.36, 0.38), (0.34, 0.34), (0.3, 0.3)], sides=10)
        H.chain(fore, "body", [(s * 0.98, 1.14, 0.14), (s * 1.0, 0.8, 0.24), (s * 0.98, 0.5, 0.3), (s * 0.96, 0.32, 0.32)],
                [(0.3, 0.3), (0.33, 0.32), (0.35, 0.33), (0.2, 0.19)], sides=10)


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
