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

PALETTE = {
    "muscle": 0xB23040, "muscle_lt": 0xD0606A, "wine": 0x8E2236, "recess": 0x3C1620, "hoof": 0x33161C,
    "tendon": 0xDCC3A4, "tendon_dk": 0xB89A82, "bone": 0xEADFC4, "eye": 0xFFD23C,
    "blood": 0x6C000E, "heart": 0xFF5A1E, "heart_dk": 0xC2301A,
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


def head():
    H.frustum("head", "muscle_lt", (0, 1.98, 0.36), (0, 1.93, 0.86), (0.25, 0.22), (0.14, 0.11), sides=6)    # focinho
    H.frustum("head", "wine", (0, 1.84, 0.4), (0, 1.8, 0.78), (0.16, 0.1), (0.1, 0.06), sides=6)            # mandíbula
    H.frustum("head", "tendon_dk", (0, 2.2, 0.2), (0, 2.34, 0.18), (0.27, 0.25), (0.19, 0.18), sides=8)     # base do espigão
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.06, 0.66), (0.09, 0.06, 0.06))
        H.frustum("head", "bone", (s * 0.14, 2.14, 0.34), (s * 0.5, 2.24, 0.36), (0.08, 0.08), (0.11, 0.11), sides=6)  # chifre
    H.frustum("head", "bone", (0, 2.3, 0.18), (0, 2.92, 0.12), (0.23, 0.23), (0.05, 0.05), sides=6)        # espigão de osso
    drip("head", 0, 1.86, 0.84, drop=0.56, r=0.19)                                                                 # gota do queixo


def fangs():
    """Mandíbula de presas em creme na placa do peito, mais larga que o focinho."""
    H.frustum("spine", "bone", (0, 1.5, 0.36), (0, 1.7, 0.44), (0.5, 0.05), (0.58, 0.05), sides=4)
    for x in (-0.45, -0.17, 0.17, 0.45):
        H.frustum("spine", "bone", (x, 1.68, 0.44), (x, 1.98, 0.53), (0.13, 0.06), (0.03, 0.03), sides=4)


def shoulder(s):
    """Cabeça do úmero em osso (pequena) e três feixes bojudos do deltoide, alternando o tom, sobre um fundo escuro."""
    H.frustum("spine", "recess", (s * 0.86, 2.24, 0.06), (s * 0.92, 1.8, 0.1), (0.22, 0.3), (0.14, 0.2), sides=6)
    H.frustum("spine", "bone", (s * 0.84, 2.3, 0.06), (s * 0.88, 2.46, 0.06), (0.17, 0.17), (0.1, 0.1), sides=6)
    for dx, dz, tone in ((0.02, 0.27, "muscle_lt"), (0.25, 0.02, "muscle"), (0.0, -0.24, "wine")):
        bulb("spine", tone, (s * (0.82 + dx * 0.6), 2.36, 0.06 + dz * 0.7), (s * (0.92 + dx * 0.6), 1.7, 0.1 + dz * 0.7), (0.2, 0.2))


def torso():
    H.frustum("spine", "recess", (0, WAIST - 0.04, 0), (0, 1.74, 0.02), (0.33, 0.26), (0.46, 0.32), sides=8)
    for s in (-1, 1):                                                                                    # oblíquos
        bulb("spine", "muscle", (s * 0.24, WAIST - 0.04, 0.06), (s * 0.42, 1.78, 0.08), (0.17, 0.3))
        bulb("spine", "muscle_lt", (s * 0.14, WAIST, 0.26), (s * 0.18, 1.56, 0.32), (0.13, 0.1))       # reto do abdome
    H.frustum("spine", "tendon", (0, WAIST, 0.2), (0, 1.56, 0.27), (0.06, 0.07), (0.07, 0.07), sides=4)   # linha alba
    H.frustum("spine", "wine", (0, 1.66, 0.02), (0, 2.1, 0.1), (0.5, 0.36), (0.72, 0.45), sides=8)        # peitoral 1,2x
    H.frustum("spine", "recess", (0, 2.1, 0.1), (0, 2.3, 0.1), (0.72, 0.45), (0.4, 0.3), sides=8)
    fangs()
    for s in (-1, 1):
        # peitoral: um feixe carmim grosso de cada lado da cabeça, tendão claro na borda de fora
        bulb("spine", "muscle_lt", (s * 0.1, 2.22, 0.34), (s * 0.78, 2.1, 0.3), (0.2, 0.2))          # peitoral bojudo
        # trapézio: dois feixes do pescoço ao ombro, por cima (o que a câmera de partida vê)
        bulb("spine", "muscle", (s * 0.1, 2.42, 0.12), (s * 0.76, 2.26, 0.2), (0.17, 0.17))
        bulb("spine", "wine", (s * 0.1, 2.42, -0.14), (s * 0.76, 2.26, -0.18), (0.17, 0.17))
        shoulder(s)
    H.frustum("pelvis", "recess", (0, 0.9, 0), (0, WAIST, 0), (0.3, 0.24), (0.33, 0.26), sides=8)
    H.frustum("pelvis", "wine", (0, 1.06, 0.18), (0, 1.3, 0.2), (0.12, 0.05), (0.2, 0.06), sides=4)


def hump():
    """Corcova de músculo nas costas (dois lobos estriados), a espinha em tendão claro e o coração exposto no topo."""
    ys, rs = (1.56, 1.76, 2.02, 2.26), (0.14, 0.27, 0.31, 0.2)
    for s in (-1, 1):
        H.chain("spine", "wine", [(s * 0.22, y, HUMP_Z) for y in ys[:3]], [(r, r * 1.2) for r in rs[:3]], sides=6)
        H.chain("spine", "muscle", [(s * 0.22, y, HUMP_Z) for y in ys[2:]], [(r, r * 1.2) for r in rs[2:]], sides=6)
    H.frustum("spine", "tendon", (0, 1.62, HUMP_Z - 0.3), (0, 2.2, HUMP_Z - 0.34), (0.08, 0.08), (0.08, 0.08), sides=4)
    H.frustum("spine", "heart_dk", (0, 2.18, HUMP_Z + 0.06), (0, 2.34, HUMP_Z + 0.06), (0.2, 0.2), (0.27, 0.27), sides=8)
    H.frustum("spine", "heart", (0, 2.34, HUMP_Z + 0.06), (0, 2.52, HUMP_Z + 0.06), (0.27, 0.27), (0.14, 0.14), sides=8)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "recess", (s * 0.42, KNEE_Y, 0.0), (s * 0.3, HIP + 0.06, 0.0), (0.18, 0.18), (0.24, 0.22), sides=6)
        bulb(f"thigh.{side}", "muscle", (s * 0.3, HIP + 0.14, 0.12), (s * 0.4, KNEE_Y - 0.02, 0.12), (0.2, 0.2))
        bulb(f"thigh.{side}", "muscle_lt", (s * 0.48, HIP + 0.1, 0.02), (s * 0.56, KNEE_Y, 0.02), (0.17, 0.2))
        bulb(f"thigh.{side}", "wine", (s * 0.34, HIP + 0.1, -0.14), (s * 0.44, KNEE_Y, -0.12), (0.2, 0.18))
        H.frustum(f"thigh.{side}", "tendon", (s * 0.42, KNEE_Y - 0.01, 0), (s * 0.42, KNEE_Y + 0.1, 0), (0.17, 0.17), (0.17, 0.17), sides=8)
        bulb(f"shin.{side}", "wine", (s * 0.42, KNEE_Y + 0.06, -0.02), (s * 0.4, ANKLE - 0.02, 0), (0.21, 0.22))
        H.frustum(f"foot.{side}", "hoof", (s * 0.4, 0.03, -0.04), (s * 0.4, ANKLE + 0.04, -0.04), (0.18, 0.2), (0.14, 0.15), sides=6)
        H.frustum(f"foot.{side}", "hoof", (s * 0.4, 0.1, 0.0), (s * 0.4, 0.06, 0.5), (0.19, 0.14), (0.14, 0.05), sides=4)


def hand(side, s, wr, fi):
    b = f"forearm.{side}"
    H.frustum(b, "muscle", (wr[0], wr[1] - 0.08, wr[2] + 0.03), fi, (0.24, 0.25), (0.3, 0.32), sides=8)     # punho
    H.frustum(b, "muscle", fi, (fi[0], fi[1] - 0.12, fi[2] + 0.04), (0.3, 0.32), (0.2, 0.22), sides=8)
    for dx in (-0.22, 0.0, 0.22):                                                                           # garras de osso
        H.frustum(b, "bone", (fi[0] + dx, fi[1] - 0.04, fi[2] + 0.2), (fi[0] + dx, fi[1] - 0.46, fi[2] + 0.34),
                  (0.11, 0.12), (0.04, 0.04), sides=4)
    # o fio passa por cima do punho; a gota grande e escura pende ABAIXO do punho, atrás das garras (quebra o vulto)
    H.frustum(b, "blood", (wr[0], wr[1] + 0.14, wr[2] + 0.22), (fi[0] + s * 0.2, fi[1] + 0.14, fi[2] + 0.2), (0.15, 0.09), (0.15, 0.09), sides=4)
    H.frustum(b, "blood", (fi[0] + s * 0.2, fi[1] + 0.2, fi[2] + 0.2), (fi[0] + s * 0.34, fi[1] - 0.06, fi[2] + 0.06), (0.14, 0.14), (0.14, 0.14), sides=6)
    drip(b, fi[0] + s * 0.34, fi[1], fi[2] + 0.06, drop=0.62, r=0.21)        # por fora do punho, pendendo abaixo dele


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
        a, b = f"arm.{side}", f"forearm.{side}"
        H.frustum(a, "recess", sh, el, (0.16, 0.16), (0.14, 0.14), sides=6)                                 # sulco entre os feixes
        bulb(a, "muscle_lt", (sh[0], sh[1] + 0.04, sh[2] + 0.12), (el[0], el[1] + 0.04, el[2] + 0.1), (0.21, 0.2))     # bíceps
        bulb(a, "wine", (sh[0], sh[1] + 0.04, sh[2] - 0.14), (el[0], el[1], el[2] - 0.12), (0.2, 0.2))                 # tríceps
        H.frustum(a, "tendon", (el[0], el[1] + 0.07, el[2] - 0.02), el, (0.17, 0.18), (0.17, 0.18), sides=6)           # tendão do cotovelo
        # gota grande pendendo ABAIXO do cotovelo, por trás, e o fio grosso que desce por fora do braço até ela
        drip(a, el[0] + s * 0.08, el[1] + 0.02, el[2] - 0.26, drop=0.62, r=0.2)
        H.frustum(a, "blood", (sh[0] + s * 0.14, sh[1] - 0.16, sh[2] - 0.08), (el[0] + s * 0.1, el[1] + 0.04, el[2] - 0.24),
                  (0.09, 0.11), (0.1, 0.12), sides=4)
        H.frustum(b, "recess", el, wr, (0.15, 0.16), (0.16, 0.17), sides=6)
        bulb(b, "muscle", (el[0] - s * 0.11, el[1] + 0.04, el[2] - 0.02), (wr[0] - s * 0.11, wr[1], wr[2]), (0.17, 0.24))
        bulb(b, "muscle_lt", (el[0] + s * 0.11, el[1] + 0.04, el[2] - 0.02), (wr[0] + s * 0.11, wr[1], wr[2]), (0.17, 0.24))
        H.frustum(b, "tendon", wr, (wr[0], wr[1] - 0.07, wr[2] + 0.03), (0.2, 0.21), (0.2, 0.21), sides=6)
        # sangue escuro e brilhante escorrendo no sulco de cima do antebraço (rosa-cru dos dois lados do fio)
        H.frustum(b, "blood", (el[0], el[1] + 0.15, el[2] + 0.17), (wr[0], wr[1] + 0.17, wr[2] + 0.25), (0.15, 0.09), (0.15, 0.09), sides=4)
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
