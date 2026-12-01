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
    # feixes carmim e carmim-claro sobre vaos de sangue escuro (a fibra le pelos vaos); o vermelho continua a cor principal
    "muscle": 0xB42A3C, "muscle_lt": 0xD6525E, "wine": 0x8A1E32, "recess": 0x2E0E18, "hoof": 0x2A1218,
    "tendon": 0xDCC3A4, "tendon_dk": 0xB89A82, "bone": 0xEADFC4, "eye": 0xFFD23C,
    "blood": 0x6C000E, "heart": 0xFF5A1E, "heart_dk": 0xC2301A,
}

HIP, KNEE_Y, ANKLE, WAIST, NECK, TOP = 1.1, 0.64, 0.17, 1.36, 2.0, 2.5
# pose do papel: ombro largo, cotovelo um pouco à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco
# 16 graus em torno da cintura, o que traz os punhos para trás e para baixo: por isso ficam altos e bem à frente aqui)
# Leva seq, direcao escolhida pelo usuario (2026-11-19): "listras de musculo" e "nao deixe o braco tao forte".
# Bracos magros e nervosos: ombro estreito, braco fino, antebraco LONGO ate garras; nada de braco de fisiculturista
SHOULDER, ELBOW, WRIST, FIST = (0.66, 1.98, 0.05), (0.8, 1.46, 0.26), (0.8, 0.9, 0.74), (0.8, 0.6, 0.92)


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
    H.frustum("spine", "recess", (s * 0.7, 2.2, 0.06), (s * 0.76, 1.82, 0.1), (0.16, 0.22), (0.1, 0.14), sides=6)
    for dx, dz, tone, r in ((0.02, 0.2, "muscle_lt", 0.12), (0.2, 0.02, "muscle", 0.13), (0.0, -0.18, "wine", 0.11)):     # larguras desiguais
        bulb("spine", tone, (s * (0.68 + dx * 0.6), 2.3, 0.06 + dz * 0.7), (s * (0.76 + dx * 0.6), 1.76, 0.1 + dz * 0.7), (r, r))


def torso():
    # V-taper atletico: cintura estreita e seca alargando para dorsais/ombros largos, sem barriga nem volume excessivo atras
    H.frustum("spine", "recess", (0, WAIST - 0.04, 0), (0, 1.74, 0.02), (0.28, 0.21), (0.44, 0.27), sides=8)
    for s in (-1, 1):                                                                                    # oblíquos enxutos
        bulb("spine", "muscle", (s * 0.22, WAIST - 0.04, 0.06), (s * 0.42, 1.78, 0.08), (0.14, 0.22))
        bulb("spine", "muscle_lt", (s * 0.13, WAIST, 0.22), (s * 0.18, 1.56, 0.28), (0.12, 0.09))       # reto do abdome
    H.frustum("spine", "tendon", (0, WAIST, 0.18), (0, 1.56, 0.24), (0.055, 0.06), (0.065, 0.06), sides=4)   # linha alba
    H.frustum("spine", "recess", (0, 1.66, 0.02), (0, 2.1, 0.06), (0.44, 0.27), (0.58, 0.31), sides=8)      # fundo escuro do peito
    H.frustum("spine", "recess", (0, 2.1, 0.06), (0, 2.3, 0.04), (0.58, 0.31), (0.34, 0.23), sides=8)
    fangs()
    for s in (-1, 1):
        bulb("spine", "muscle_lt", (s * 0.08, 2.2, 0.34), (s * 0.62, 2.12, 0.28), (0.14, 0.13))       # peitoral superior
        bulb("spine", "muscle", (s * 0.08, 2.02, 0.38), (s * 0.58, 1.92, 0.3), (0.1, 0.11))           # peitoral inferior
        # trapezio enxuto em leque do pescoco ao ombro (rente ao tronco, sem projetar corcova atras)
        for z0, z1, tone, r in ((0.14, 0.18, "muscle_lt", 0.12), (-0.02, -0.02, "muscle", 0.11), (-0.16, -0.18, "muscle_lt", 0.11)):
            bulb("spine", tone, (s * 0.08, 2.36, z0), (s * 0.62, 2.20, z1), (r, r * 0.85))
        shoulder(s)
    H.frustum("pelvis", "recess", (0, 0.9, 0), (0, WAIST, 0), (0.28, 0.22), (0.28, 0.21), sides=8)
    H.frustum("pelvis", "wine", (0, 1.06, 0.16), (0, 1.3, 0.18), (0.11, 0.05), (0.18, 0.06), sides=4)


def back_muscles():
    """Costas musculosas em V (dorsais largos afunilando para cintura seca, escapulas e trapezio inferior esculpidos,
    sulco espinhal limpo com vertebras de tendao e coracao encaixado rente entre as omoplatas — sem corcova/lump)."""
    # sulco escuro da espinha para destacar o relevo dos musculos laterais
    H.frustum("spine", "recess", (0, WAIST - 0.02, -0.16), (0, 2.18, -0.24), (0.12, 0.08), (0.16, 0.10), sides=6)
    for s in (-1, 1):
        # dorsais (latissimus dorsi) em V marcante da cintura estreita ate sob as axilas
        bulb("spine", "muscle_lt", (s * 0.24, WAIST + 0.02, -0.14), (s * 0.58, 2.00, -0.12), (0.15, 0.11))
        bulb("spine", "muscle", (s * 0.15, WAIST + 0.06, -0.20), (s * 0.44, 1.92, -0.22), (0.13, 0.10))
        # escapulas / infraespinal e redondo maior: relevo atletico na parte superior das costas
        bulb("spine", "muscle_lt", (s * 0.18, 2.04, -0.26), (s * 0.56, 2.14, -0.14), (0.12, 0.09))
        bulb("spine", "wine", (s * 0.14, 1.88, -0.26), (s * 0.48, 2.02, -0.20), (0.11, 0.09))
        # trapezio inferior fechando em V para o centro da espinha
        bulb("spine", "muscle", (s * 0.34, 2.22, -0.22), (s * 0.09, 1.82, -0.27), (0.10, 0.08))
        # eretores da espinha (duas colunas lombares ladeando o sulco central)
        bulb("spine", "wine", (s * 0.12, WAIST - 0.06, -0.20), (s * 0.13, 1.78, -0.25), (0.095, 0.085))
    # crista vertebral segmentada no sulco central (curva anatomica enxuta)
    verts = ((1.38, -0.23, 0.045), (1.54, -0.26, 0.05), (1.70, -0.29, 0.055), (1.86, -0.31, 0.055), (2.02, -0.31, 0.05))
    for y, z, r in verts:
        H.frustum("spine", "tendon", (0, y - 0.04, z + 0.02), (0, y + 0.05, z - 0.03), (r, r * 0.8), (r * 0.5, r * 0.5), sides=4)
    # coracao demoniaco encaixado rente entre as omoplatas (acento laranja sem formar caroço/lump)
    H.frustum("spine", "heart_dk", (0, 2.12, -0.22), (0, 2.26, -0.22), (0.13, 0.11), (0.17, 0.13), sides=8)
    H.frustum("spine", "heart", (0, 2.24, -0.22), (0, 2.38, -0.20), (0.17, 0.13), (0.09, 0.08), sides=8)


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
    """Mao magra: punho pequeno, tres nos de osso e tres garras LONGAS de osso; um fio de sangue grosso pende do punho."""
    b = f"forearm.{side}"
    H.frustum(b, "muscle", (wr[0], wr[1] - 0.06, wr[2] + 0.03), fi, (0.15, 0.16), (0.19, 0.2), sides=8)     # punho
    H.frustum(b, "wine", fi, (fi[0], fi[1] - 0.1, fi[2] + 0.04), (0.19, 0.2), (0.14, 0.15), sides=8)
    for dx in (-0.14, 0.0, 0.14):
        H.frustum(b, "bone", (fi[0] + dx, fi[1] + 0.06, fi[2] + 0.16), (fi[0] + dx, fi[1] - 0.02, fi[2] + 0.22), (0.07, 0.07), (0.06, 0.06), sides=5)   # no do dedo
        H.chain(b, "bone", [(fi[0] + dx, fi[1] - 0.04, fi[2] + 0.2), (fi[0] + dx * 1.3, fi[1] - 0.36, fi[2] + 0.42), (fi[0] + dx * 1.5, fi[1] - 0.62, fi[2] + 0.5)],
                [(0.09, 0.1), (0.08, 0.08), (0.035, 0.035)], sides=4)                                       # garra longa
    drip(b, fi[0] + s * 0.2, fi[1] + 0.04, fi[2] + 0.04, drop=0.7, r=0.16)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
        a, b = f"arm.{side}", f"forearm.{side}"
        # largura do braco (regra do usuario): metade da anterior, feixes finos; nada de braco de bruto
        H.frustum(a, "recess", sh, el, (0.1, 0.1), (0.09, 0.09), sides=6)                                   # sulco entre os feixes
        bulb(a, "muscle_lt", (sh[0], sh[1] + 0.04, sh[2] + 0.08), (el[0], el[1] + 0.04, el[2] + 0.07), (0.12, 0.12))   # bíceps magro
        bulb(a, "wine", (sh[0], sh[1] + 0.04, sh[2] - 0.09), (el[0], el[1], el[2] - 0.08), (0.11, 0.11))               # tríceps
        H.frustum(a, "tendon", (el[0], el[1] + 0.07, el[2] - 0.02), el, (0.11, 0.12), (0.11, 0.12), sides=6)           # tendão do cotovelo
        # gota grande pendendo ABAIXO do cotovelo, por trás, e o fio grosso que desce por fora do braço até ela
        drip(a, el[0] + s * 0.04, el[1] + 0.02, el[2] - 0.16, drop=0.7, r=0.15)                              # fio de sangue pendurado do cotovelo
        H.frustum(b, "recess", el, wr, (0.09, 0.1), (0.1, 0.11), sides=6)
        bulb(b, "muscle", (el[0] - s * 0.07, el[1] + 0.04, el[2] - 0.02), (wr[0] - s * 0.07, wr[1], wr[2]), (0.1, 0.14))
        bulb(b, "muscle_lt", (el[0] + s * 0.07, el[1] + 0.04, el[2] - 0.02), (wr[0] + s * 0.07, wr[1], wr[2]), (0.09, 0.13))
        H.frustum(b, "tendon", wr, (wr[0], wr[1] - 0.07, wr[2] + 0.03), (0.13, 0.14), (0.13, 0.14), sides=6)
        # sangue escuro e brilhante escorrendo no sulco de cima do antebraço (rosa-cru dos dois lados do fio)
        hand(side, s, wr, fi)


def make():
    head()
    torso()
    back_muscles()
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
