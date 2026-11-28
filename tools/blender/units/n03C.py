"""Ghost of Sorrow (n03C): modelo próprio na família wraith (deixou de ser a Banshee u001 com tint).

    blender -b --factory-startup -P tools/blender/units/n03C.py -- <out.glb>

Mortalha clara com capuz (sem chapéu), barra rasgada em tiras, rosto oco com dois olhos âmbar brilhantes (ícone) e os
dois braços caídos à frente com mangas em farrapo. Mesma escala da prancha do u001 (0.0026 m por pixel).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # creme-osso pálido (nem o teal da Banshee nem branco puro), dobras cinza-pedra, rosto oco carvão-ameixa
    "shroud": 0xD6CCB0, "shroud_lt": 0xE6DEC6, "fold": 0xA69C86, "rag": 0x7C766C, "tail": 0x5E5C62, "void": 0x3A3440,
    "eye": 0xFFB21E,
}

# braços caídos à frente (o idle e o walk da família os erguem a partir daqui): ombro, cotovelo, pulso e ponta dos dedos do lado esquerdo (+x)
SHOULDER, ELBOW, WRIST, TIP = (0.36, 1.96, 0.0), (0.48, 1.6, 0.24), (0.44, 1.22, 0.52), (0.42, 0.98, 0.66)


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def shroud():
    """Mortalha que alarga até a barra, rasga em tiras desiguais e afina numa cauda escura."""
    H.frustum("spine", "shroud", (0, 1.25, 0), (0, 2.0, 0), (0.36, 0.28), (0.42, 0.28), sides=8)
    H.frustum("spine", "fold", (0, 1.3, 0.2), (0, 1.9, 0.22), (0.1, 0.08), (0.14, 0.08), sides=4)        # dobra do peito
    H.frustum("base", "fold", (0, 0.8, 0), (0, 1.28, 0), (0.56, 0.46), (0.36, 0.28), sides=8)
    H.frustum("base", "rag", (0, 0.5, -0.02), (0, 0.84, 0), (0.3, 0.26), (0.48, 0.4), sides=8)
    H.frustum("base", "tail", (0, 0.2, -0.06), (0, 0.54, -0.02), (0.14, 0.14), (0.3, 0.26), sides=6)
    H.frustum("base", "tail", (0, 0.0, -0.14), (0, 0.24, -0.06), (0.03, 0.03), (0.14, 0.14), sides=4)
    for k, (length, tone) in enumerate(((0.7, "rag"), (0.5, "tail"), (0.76, "rag"), (0.5, "tail"), (0.7, "rag"), (0.56, "tail"))):
        a = math.tau * (k + 0.5) / 6                                                                    # tiras da barra
        x, z = math.sin(a), math.cos(a)
        H.frustum("base", tone, (x * 0.44, 0.9, z * 0.36), (x * 0.66, 0.9 - length, z * 0.54), (0.2, 0.17), (0.06, 0.05), sides=4)


def head():
    """Capuz da própria mortalha, com o rosto oco aberto à frente e os dois olhos largos que dobram para o lado."""
    H.frustum("head", "shroud", (0, 1.9, -0.02), (0, 2.2, -0.02), (0.32, 0.28), (0.34, 0.32), sides=8)
    H.frustum("head", "shroud_lt", (0, 2.18, -0.02), (0, 2.46, -0.04), (0.34, 0.32), (0.26, 0.26), sides=8)
    H.frustum("head", "shroud_lt", (0, 2.44, -0.04), (0, 2.6, -0.12), (0.26, 0.26), (0.08, 0.1), sides=8)
    H.frustum("head", "fold", (0, 1.96, 0.1), (0, 2.46, 0.08), (0.3, 0.2), (0.33, 0.2), sides=6)           # borda do capuz
    H.frustum("head", "void", (0, 2.0, 0.2), (0, 2.42, 0.17), (0.22, 0.15), (0.26, 0.15), sides=6)         # rosto oco
    H.frustum("head", "void", (0, 1.84, 0.22), (0, 2.02, 0.2), (0.07, 0.08), (0.2, 0.14), sides=4)         # boca caída
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.15, 2.16, 0.3), (s * 0.2, 2.38, 0.28), (0.13, 0.12), (0.1, 0.1), sides=6)
    H.frustum("head", "fold", (0, 2.2, -0.26), (0, 1.5, -0.34), (0.26, 0.08), (0.12, 0.05), sides=4)       # véu rasgado nas costas


def arms():
    """Manga larga estendida à frente e caída; punho e farrapos escuros pendem do antebraço."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        sh, el, wr, tp = (mir(p, s) for p in (SHOULDER, ELBOW, WRIST, TIP))
        H.frustum(arm, "shroud", sh, el, (0.18, 0.19), (0.21, 0.21), sides=6)
        H.frustum(fore, "shroud", el, lerp(el, wr, 0.55), (0.21, 0.21), (0.24, 0.22), sides=6)
        H.frustum(fore, "rag", lerp(el, wr, 0.5), wr, (0.25, 0.23), (0.28, 0.24), sides=6)
        H.frustum(fore, "tail", lerp(el, wr, 0.9), tp, (0.16, 0.12), (0.06, 0.05), sides=4)
        for t, drop in ((0.35, 0.46), (0.8, 0.56)):                                                        # farrapos da manga
            a = lerp(el, wr, t)
            H.frustum(fore, "rag", (a[0], a[1], a[2] - 0.1), (a[0], a[1] - 0.1, a[2] - drop), (0.18, 0.15), (0.05, 0.05), sides=4)


def make():
    shroud()
    head()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mir(SHOULDER, s), mir(ELBOW, s))
        out[f"forearm.{side}"] = (mir(ELBOW, s), mir(WRIST, s))
    return out


def hover_walk(f, first, last, hit):
    """Voo espectral legivel na camera de partida: inclinacao a frente, flutuacao vertical, zig-zag lateral do corpo
    e mortalha, e mangas compridas balancando alternadas para tras."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, s2 = math.sin(a), math.sin(2 * a)
    bob = 0.22 * (1 - math.cos(2 * a)) / 2
    return {
        "base": (18 + 6 * s2, 14 * s, 12 * s, 0.16 * s, bob, 0.10 * s2),
        "spine": (6 * math.sin(2 * a - 0.5), -10 * math.sin(a - 0.5), -10 * math.sin(a - 0.6)),
        "head": (-14 - 4 * math.sin(2 * a - 0.5), -4 * s, -4 * s),
        "arm.L": (14 + 22 * s, 10 * s, 14 + 10 * s),
        "arm.R": (14 - 22 * s, 10 * s, -14 + 10 * s),
        "forearm.L": (12 + 16 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
        "forearm.R": (12 - 16 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
    }, {}


def animate(arm):
    K.overlay(arm, {"walk": (hover_walk, ("base", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


H.build("n03C", "wraith", PALETTE, make, joints(), hand="L:-", keyed=animate)      # mãos vazias: os farrapos da manga mediam como lâmina
