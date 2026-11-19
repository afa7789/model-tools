"""Blood Fiend (n00L): medido em artifacts/model-sheets/refs/n00L/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00L.py -- <out.glb>

Papel brute (idle_brute / walk_brute): tronco largo, punhos pendendo à frente dos joelhos, cabeça afundada no peito.
Feito de músculo e sangue (pedido do usuário, 2026-11-19): feixes de músculo esfolado em cunhas (carmim escuro, vinho
nos recessos, tendões claros), sangue escorrendo pelos braços até gotas penduradas em cotovelos, garras e queixo, uma
sem poça (lia como pedaço solto). Espigão de osso no elmo, cabeças de osso nos ombros, coração exposto (o acento) no alto das costas.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # carne crua: salmão é a cor maior, faixas de fáscia creme-rosa, sulcos vinho finos; sangue = o mais escuro
    "meat": 0xE08078, "meat_dk": 0xC65C5E, "fascia": 0xF2D4C4, "groove": 0x5A1A28, "hoof": 0x33161C,
    "tendon_dk": 0xB89A82, "bone": 0xEADFC4, "eye": 0xFFD23C,
    "blood": 0x6C000E, "blood_hi": 0x8C0A18, "heart": 0xFF5A1E, "heart_dk": 0xC2301A,
}

HIP, KNEE_Y, ANKLE, WAIST, NECK, TOP = 1.1, 0.64, 0.17, 1.36, 2.0, 2.5
# pose do papel: ombro largo, cotovelo um pouco à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco
# 16 graus em torno da cintura, o que traz os punhos para trás e para baixo: por isso ficam altos e bem à frente aqui)
SHOULDER, ELBOW, WRIST, FIST = (0.8, 1.98, 0.05), (0.95, 1.46, 0.3), (0.92, 1.0, 0.72), (0.92, 0.68, 0.9)
HUMP_Z = -0.62


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def drip(bone, x, y, z, drop=0.4, r=0.17):
    """Uma gota gorda pendurada, presa à peça de cima: pescoço largo, barriga redonda, fundo rombudo (sem ponta)."""
    H.chain(bone, "blood", [(x, y, z), (x, y - drop * 0.3, z), (x, y - drop * 0.68, z), (x, y - drop * 0.92, z), (x, y - drop, z)],
            [(r * 0.62, r * 0.62), (r * 0.74, r * 0.74), (r, r), (r * 0.8, r * 0.8), (r * 0.42, r * 0.42)], sides=6)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def bulb(bone, tone, a, b, r, sides=8):
    """Feixe de músculo: fuso gordo no meio e fino nas pontas (bojudo, não placa); os vãos entre feixes são os sulcos."""
    H.chain(bone, tone, [a, lerp(a, b, 0.28), lerp(a, b, 0.66), b],
            [(r[0] * 0.5, r[1] * 0.5), r, (r[0] * 0.94, r[1] * 0.94), (r[0] * 0.42, r[1] * 0.42)], sides=sides)


def striped(bone, pts, radii, tones=("meat", "fascia", "meat", "fascia", "meat"), sides=8):
    """Massa de carne listrada: trechos em cadeia alternando salmão e fáscia clara (faixas de 0,2 m ou mais)."""
    for k in range(len(pts) - 1):
        H.frustum(bone, tones[k], pts[k], pts[k + 1], radii[k], radii[k + 1], sides=sides)


def head():
    H.frustum("head", "meat", (0, 1.98, 0.36), (0, 1.93, 0.86), (0.25, 0.22), (0.14, 0.11), sides=6)       # focinho
    H.frustum("head", "blood", (0, 1.84, 0.4), (0, 1.8, 0.8), (0.18, 0.11), (0.12, 0.08), sides=6)         # mandíbula ensanguentada
    H.frustum("head", "tendon_dk", (0, 2.2, 0.2), (0, 2.34, 0.18), (0.27, 0.25), (0.19, 0.18), sides=8)     # base do espigão
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.06, 0.66), (0.09, 0.06, 0.06))
        H.frustum("head", "bone", (s * 0.14, 2.14, 0.34), (s * 0.5, 2.24, 0.36), (0.08, 0.08), (0.11, 0.11), sides=6)  # chifre
    H.frustum("head", "bone", (0, 2.3, 0.18), (0, 2.92, 0.12), (0.23, 0.23), (0.05, 0.05), sides=6)        # espigão de osso
    drip("head", 0, 1.86, 0.86, drop=0.58, r=0.2)                                                         # gota do queixo


def fangs():
    """Mandíbula de presas em creme na placa do peito, mais larga que o focinho; o babador de sangue desce pelo meio."""
    H.frustum("spine", "bone", (0, 1.5, 0.36), (0, 1.7, 0.44), (0.5, 0.05), (0.58, 0.05), sides=4)
    for x in (-0.45, 0.45):
        H.frustum("spine", "bone", (x, 1.68, 0.44), (x, 1.98, 0.53), (0.13, 0.06), (0.03, 0.03), sides=4)
    # babador: sangue escuro do queixo para baixo, pelo peito e pela barriga, afinando
    H.chain("spine", "blood", [(0, 2.02, 0.5), (0, 1.74, 0.56), (0, 1.5, 0.48), (0, 1.3, 0.34)],
            [(0.3, 0.08), (0.34, 0.09), (0.26, 0.09), (0.14, 0.08)], sides=6)


def shoulder(s):
    """Deltoide: uma massa grande listrada que passa por cima do ombro, de dentro para fora e para baixo (as faixas
    correm de frente a trás: é o que a câmera de partida vê)."""
    pts = [(s * 0.46, 2.3, 0.05), (s * 0.66, 2.4, 0.05), (s * 0.86, 2.36, 0.06), (s * 1.04, 2.16, 0.08), (s * 1.08, 1.9, 0.1), (s * 1.0, 1.66, 0.12)]
    radii = [(0.14, 0.3), (0.2, 0.38), (0.22, 0.4), (0.24, 0.38), (0.24, 0.34), (0.14, 0.2)]
    striped("spine", pts, radii)


def torso():
    H.frustum("spine", "groove", (0, WAIST - 0.04, 0), (0, 1.74, 0.02), (0.31, 0.25), (0.44, 0.31), sides=8)
    for s in (-1, 1):                                                                                    # oblíquos listrados
        striped("spine", [(s * 0.24, WAIST - 0.04, 0.06), (s * 0.3, 1.5, 0.07), (s * 0.38, 1.66, 0.08), (s * 0.42, 1.8, 0.08)],
                [(0.12, 0.2), (0.18, 0.31), (0.18, 0.31), (0.14, 0.24)], tones=("meat_dk", "fascia", "meat_dk"))
    H.frustum("spine", "meat_dk", (0, 1.66, 0.02), (0, 2.1, 0.1), (0.5, 0.36), (0.72, 0.45), sides=8)     # peitoral 1,2x
    H.frustum("spine", "meat", (0, 2.1, 0.1), (0, 2.3, 0.1), (0.72, 0.45), (0.4, 0.3), sides=8)
    fangs()
    for s in (-1, 1):
        bulb("spine", "meat", (s * 0.08, 2.22, 0.34), (s * 0.72, 2.1, 0.3), (0.2, 0.2))               # peitoral bojudo
        # trapézio: faixa de fáscia larga do pescoço ao ombro, entre o peito e a corcova
        bulb("spine", "fascia", (s * 0.06, 2.44, 0.0), (s * 0.56, 2.34, 0.02), (0.16, 0.2))
        shoulder(s)
    H.frustum("pelvis", "groove", (0, 0.9, 0), (0, WAIST, 0), (0.3, 0.24), (0.33, 0.26), sides=8)
    H.frustum("pelvis", "meat_dk", (0, 1.0, 0.16), (0, 1.3, 0.2), (0.14, 0.06), (0.22, 0.07), sides=4)


def hump():
    """Corcova de carne nas costas (dois lobos listrados), a espinha em fáscia clara e o coração exposto no topo."""
    ys, rs = (1.56, 1.76, 1.92, 2.08, 2.26), (0.14, 0.27, 0.31, 0.3, 0.2)
    for s in (-1, 1):
        striped("spine", [(s * 0.22, y, HUMP_Z) for y in ys], [(r, r * 1.2) for r in rs], tones=("meat_dk", "fascia", "meat", "meat"), sides=6)
    H.frustum("spine", "fascia", (0, 1.62, HUMP_Z - 0.3), (0, 2.2, HUMP_Z - 0.34), (0.11, 0.09), (0.11, 0.09), sides=4)
    H.frustum("spine", "heart_dk", (0, 2.18, HUMP_Z + 0.06), (0, 2.34, HUMP_Z + 0.06), (0.2, 0.2), (0.27, 0.27), sides=8)
    H.frustum("spine", "heart", (0, 2.34, HUMP_Z + 0.06), (0, 2.52, HUMP_Z + 0.06), (0.27, 0.27), (0.14, 0.14), sides=8)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        # coxa: uma massa listrada (salmão, faixa de fáscia, salmão), joelho de fáscia, canela mais escura
        striped(f"thigh.{side}", [(s * 0.3, HIP + 0.14, 0.02), (s * 0.34, HIP - 0.06, 0.03), (s * 0.38, HIP - 0.26, 0.03), (s * 0.42, KNEE_Y + 0.06, 0.02)],
                [(0.2, 0.2), (0.3, 0.29), (0.29, 0.28), (0.2, 0.2)], tones=("meat", "fascia", "meat"))
        H.frustum(f"thigh.{side}", "fascia", (s * 0.42, KNEE_Y - 0.03, 0), (s * 0.42, KNEE_Y + 0.1, 0), (0.19, 0.19), (0.2, 0.2), sides=8)
        bulb(f"shin.{side}", "meat_dk", (s * 0.42, KNEE_Y + 0.02, -0.02), (s * 0.4, ANKLE - 0.02, 0), (0.21, 0.22))
        H.frustum(f"foot.{side}", "hoof", (s * 0.4, 0.03, -0.04), (s * 0.4, ANKLE + 0.04, -0.04), (0.18, 0.2), (0.14, 0.15), sides=6)
        H.frustum(f"foot.{side}", "hoof", (s * 0.4, 0.1, 0.0), (s * 0.4, 0.06, 0.5), (0.19, 0.14), (0.14, 0.05), sides=4)


def hand(side, s, wr, fi):
    """Punho inteiro no sangue escuro (luva mergulhada), garras de osso claras, gota grande por fora e abaixo dele."""
    b = f"forearm.{side}"
    H.frustum(b, "blood", (wr[0], wr[1] - 0.04, wr[2] + 0.02), fi, (0.25, 0.26), (0.31, 0.33), sides=8)
    H.frustum(b, "blood_hi", fi, (fi[0], fi[1] - 0.12, fi[2] + 0.04), (0.31, 0.33), (0.2, 0.22), sides=8)
    for dx in (-0.22, 0.0, 0.22):                                                                           # garras de osso
        H.frustum(b, "bone", (fi[0] + dx, fi[1] - 0.04, fi[2] + 0.2), (fi[0] + dx, fi[1] - 0.46, fi[2] + 0.34),
                  (0.11, 0.12), (0.04, 0.04), sides=4)
    H.frustum(b, "blood", (fi[0] + s * 0.16, fi[1] + 0.16, fi[2] + 0.12), (fi[0] + s * 0.34, fi[1] - 0.06, fi[2] + 0.06), (0.15, 0.15), (0.14, 0.14), sides=6)
    drip(b, fi[0] + s * 0.34, fi[1], fi[2] + 0.06, drop=0.62, r=0.21)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
        a, b = f"arm.{side}", f"forearm.{side}"
        H.frustum(a, "groove", sh, el, (0.16, 0.16), (0.14, 0.14), sides=6)                                 # sulco entre os feixes
        bulb(a, "meat", (sh[0], sh[1] + 0.04, sh[2] + 0.12), (el[0], el[1] + 0.04, el[2] + 0.1), (0.21, 0.2))          # bíceps
        bulb(a, "meat_dk", (sh[0], sh[1] + 0.04, sh[2] - 0.14), (el[0], el[1], el[2] - 0.12), (0.2, 0.2))              # tríceps
        # faixa larga de fáscia no cotovelo: a borda da "luva" de sangue
        H.frustum(a, "fascia", (el[0], el[1] + 0.2, el[2] - 0.06), (el[0], el[1] - 0.02, el[2] + 0.01), (0.24, 0.26), (0.23, 0.25), sides=8)
        drip(a, el[0] + s * 0.1, el[1] + 0.02, el[2] - 0.28, drop=0.62, r=0.2)                              # gota abaixo do cotovelo, por trás
        # antebraço inteiro no sangue escuro, dois feixes bojudos com um brilho mais claro no de fora
        bulb(b, "blood", (el[0] - s * 0.1, el[1] + 0.02, el[2] - 0.02), (wr[0] - s * 0.1, wr[1], wr[2]), (0.18, 0.25))
        bulb(b, "blood_hi", (el[0] + s * 0.1, el[1] + 0.02, el[2] - 0.02), (wr[0] + s * 0.1, wr[1], wr[2]), (0.18, 0.25))
        H.frustum(b, "blood", (el[0], el[1] - 0.04, el[2]), (wr[0], wr[1] - 0.02, wr[2] + 0.02), (0.17, 0.18), (0.22, 0.23), sides=6)
        hand(side, s, wr, fi)


def make():
    head()
    torso()
    hump()
    legs()
    arms()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * 0.27, HIP, 0), (s * 0.42, KNEE_Y, 0))
        out[f"shin.{side}"] = ((s * 0.42, KNEE_Y, 0), (s * 0.4, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.4, ANKLE, 0), (s * 0.4, 0.06, 0.5))
    return out


H.build("n00L", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus: a medida lia o punho como lâmina
