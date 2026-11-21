"""Raised Tentacle (n01C): medido em artifacts/model-sheets/refs/n01C/sheet.jpg (familia pod).

    blender -b --factory-startup -P tools/blender/units/n01C.py -- <out.glb>

Escala da prancha: 0.0058 m por pixel (tronco de ~2.4 m); frente = esquerda no perfil, o gancho aponta para a frente.
A grade de bueiro da prancha vai junto (osso root): quadrada em planta, de ferro, mais larga que o tronco; e a peca
que a camera de partida ve. A ponta enrolada e 1,3x a da prancha e leva uma veia verde larga por cima.
O tronco e cortado em pecas por osso (body / stalk.1 / stalk.2) e o gancho vai todo no stalk.2 (a familia so tem
duas hastes); os dois cachos laterais vao nas cadeias tendril1 e tendril3, que o 'lash' chicoteia.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "bark": 0x5E5A2E, "bark_dk": 0x453F22, "bark_lt": 0x77723A, "glow": 0x6FFF2A, "black": 0x2E2C1C,
    "iron": 0x8A9096, "iron_dk": 0x3B3E44,
}
GRATE = 0.86        # meia largura da grade

# curl lateral: 4 pontos (x do lado +); primeiros dois segmentos no .1, o ultimo no .2
CURL = [(0.2, 0.85, 0.0), (0.5, 1.2, 0.04), (0.7, 1.3, 0.1), (0.82, 1.1, 0.16)]


def trunk():
    """Tronco: raiz que abre no chao, fuste grosso que afina de leve ate o gancho."""
    rings = [(0.0, (0.46, 0.42)), (0.25, (0.34, 0.3)), (0.6, (0.28, 0.26)), (1.0, (0.3, 0.27)), (1.3, (0.26, 0.24))]
    for (ya, ra), (yb, rb) in zip(rings, rings[1:]):
        H.frustum("body", "bark", (0, ya, 0), (0, yb, 0), ra, rb, sides=8)
    H.frustum("stalk.1", "bark", (0, 1.25, 0), (0, 1.6, 0), (0.26, 0.24), (0.25, 0.23), sides=8)
    H.frustum("stalk.1", "bark_lt", (0, 1.55, 0), (0, 1.9, 0), (0.25, 0.23), (0.24, 0.22), sides=8)
    H.frustum("stalk.2", "bark", (0, 1.85, 0), (0, 2.15, 0.02), (0.24, 0.22), (0.23, 0.21), sides=8)


def grate():
    """Grade de bueiro: laje escura, moldura e barras de ferro claro por cima (quadrado em planta, cantos vivos)."""
    H.box("root", "iron_dk", (0, 0.04, 0), (2 * GRATE - 0.1, 0.08, 2 * GRATE - 0.1))
    for z in (-GRATE + 0.09, GRATE - 0.09):
        H.box("root", "iron", (0, 0.08, z), (2 * GRATE, 0.16, 0.18))
    for x in (-GRATE + 0.09, GRATE - 0.09):
        H.box("root", "iron", (x, 0.08, 0), (0.18, 0.16, 2 * GRATE))
    for z in (-0.42, -0.14, 0.14, 0.42):
        H.box("root", "iron", (0, 0.07, z), (2 * GRATE - 0.3, 0.12, 0.13))


def hook():
    """O gancho: o topo se curva para a frente e a ponta enrola para baixo e para dentro, grossa para chicotear."""
    pts = [(0, 2.1, 0.02), (0, 2.3, 0.12), (0, 2.4, 0.42), (0, 2.3, 0.76), (0, 2.02, 0.96), (0, 1.7, 0.9), (0, 1.58, 0.68)]
    radii = [(0.23, 0.21), (0.23, 0.21), (0.22, 0.2), (0.2, 0.18), (0.17, 0.15), (0.13, 0.11), (0.05, 0.05)]
    tones = ("bark", "bark", "bark", "bark_dk", "bark_dk", "black")
    for seg, tone in zip(H.chain("stalk.2", "bark", pts, radii, sides=8), tones):
        seg["tone"] = tone
    H.frustum("stalk.2", "black", (0, 2.0, 0.1), (0, 2.26, 0.3), (0.12, 0.05), (0.14, 0.05), sides=4)
    # veia verde viva por cima da curva: fica do lado de fora do gancho, virada para a camera de partida
    out = []
    for i, (p, r) in enumerate(zip(pts, radii)):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        dy, dz = b[1] - a[1], b[2] - a[2]
        n = (dy * dy + dz * dz) ** 0.5
        out.append((0, p[1] + dz / n * r[1] * 0.85, p[2] - dy / n * r[1] * 0.85))
    H.chain("stalk.2", "glow", out[:-1], [(0.11, 0.05)] * 4 + [(0.09, 0.05), (0.06, 0.04)], sides=4)


def veins():
    """Veias verdes que brilham na frente e nas costas do tronco."""
    for f in (1, -1):
        H.chain(["body", "body", "stalk.1", "stalk.1"], "glow",
                [(0, 0.1, f * 0.4), (0.04, 0.7, f * 0.29), (-0.03, 1.4, f * 0.27), (0, 1.8, f * 0.25)],
                [(0.05, 0.03), (0.05, 0.03), (0.05, 0.03), (0.04, 0.03)])
        for s in (-1, 1):
            H.chain("body", "glow", [(s * 0.3, 0.1, f * 0.38), (s * 0.12, 0.45, f * 0.31), (0, 0.8, f * 0.28)],
                    [(0.04, 0.03), (0.04, 0.03), (0.035, 0.03)])


def curls():
    """Dois cachos que saem do tronco para os lados e dobram no fim, nas cadeias tendril1 (direita) e tendril3 (esquerda)."""
    for s, n in ((1, 3), (-1, 1)):
        pts = [(s * x, y, z) for x, y, z in CURL]
        bones = [f"tendril{n}.1", f"tendril{n}.1", f"tendril{n}.2"]
        H.chain(bones, "bark", pts, [(0.2, 0.18), (0.17, 0.15), (0.12, 0.11), (0.05, 0.05)], sides=6)
        H.frustum(f"tendril{n}.2", "glow", (s * 0.6, 1.3, 0.1), (s * 0.78, 1.2, 0.14), (0.03, 0.03), (0.03, 0.03), sides=4)


def make():
    grate()
    trunk()
    hook()
    veins()
    curls()


def joints():
    out = {"body": ((0, 0.3, 0), (0, 1.3, 0)), "stalk.1": ((0, 1.3, 0), (0, 1.85, 0)),
           "stalk.2": ((0, 1.85, 0), (0, 2.4, 0.1))}
    for s, n in ((1, 3), (-1, 1)):
        p = [(s * x, y, z) for x, y, z in CURL]
        out[f"tendril{n}.1"], out[f"tendril{n}.2"] = (p[0], p[2]), (p[2], p[3])
    return out


H.build("n01C", "pod", PALETTE, make, joints())
