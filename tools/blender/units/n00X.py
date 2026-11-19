"""Naga Royal Guard (n00X): medido em artifacts/model-sheets/refs/n00X/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00X.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # verde-jade (o petróleo sumia no disco azul); topo = ouro das ombreiras + leque lima
    "scale": 0x2F8A58, "scale_lt": 0x48A86C, "scale_dk": 0x236E48, "gold": 0xE8B83C, "gold_dk": 0xB88A2A,
    "fin": 0xB4F03C, "fin_dk": 0x74B82E, "ring": 0x4E7A52, "shaft": 0x5A3620, "blade": 0xFFDC64, "ochre": 0xA87826, "ochre_dk": 0x8A6020,
    "eye": 0xFFD23C, "gem": 0x3CE0A8, "fang": 0xF1E3B5, "tabard": 0xF4E8C4,
}

CX = 0.0                        # z da base da coluna


def cz(y):
    """z do eixo do corpo na altura y: a coluna se inclina para trás até o peito (perfil em S)."""
    return -min(max(y - 0.5, 0.0), 1.2) * 0.33

SH_Y, EL_Y, WR_Y = 1.66, 1.10, 0.62
TAIL_Z = [CX, -0.18, -0.36, -0.54, -0.7, -0.82, -0.9]       # cauda mais curta e mais reta: fica dentro do disco
TAIL_X = [0, 0, 0.0, 0.03, 0.08, 0.16, 0.26]
TAIL_Y = [0.28, 0.25, 0.22, 0.19, 0.16, 0.13, 0.09]
TAIL_R = [0.33, 0.3, 0.27, 0.23, 0.19, 0.15, 0.09]           # p3b r2: afina de verdade, um cone que flui (eram caixas iguais)


def tail():
    pts = [(TAIL_X[i], TAIL_Y[i], TAIL_Z[i]) for i in range(7)]
    radii = [(r, r * 0.82) for r in TAIL_R]
    bones = [f"tail.{i}" for i in range(1, 7)]
    H.chain(bones, "scale_dk", pts, radii, sides=10)                # a base escurece
    for i in range(1, 6):       # faixa dourada sob a cauda, em cunhas que afinam com ela
        a, b = pts[i], pts[i + 1]
        H.frustum(bones[i], "gold", (a[0], 0.04, a[2]), (b[0], 0.04, b[2]), (TAIL_R[i] * 0.85, 0.04), (TAIL_R[i + 1] * 0.85, 0.04), sides=6)
    for i in range(0, 5):       # serrilha dorsal lima: uma cunha por segmento, deitada para trás (liga os segmentos)
        a, b = pts[i], pts[i + 1]
        top = TAIL_R[i] * 0.78
        H.frustum(bones[i], "fin_dk", (a[0], a[1] + top - 0.04, a[2] - 0.02), (b[0], b[1] + top + 0.1, b[2] - 0.04), (0.07, 0.1), (0.015, 0.02), sides=4)
    tip = pts[6]        # a ponta da cauda abre numa nadadeira lima deitada
    H.frustum("tail.6", "fin_dk", (tip[0], 0.1, tip[2]), (tip[0] + 0.12, 0.08, tip[2] - 0.32), (0.1, 0.06), (0.28, 0.04), sides=4)


def P(x, y, dz=0.0):
    return (x, y, cz(y) + dz)


def girth(y):
    """Meia largura do corpo na altura y: quadril largo, cintura fina, peito largo."""
    pts = ((0.3, 0.37), (0.72, 0.29), (0.98, 0.22), (1.2, 0.27), (1.5, 0.42), (1.72, 0.47))
    for (y0, w0), (y1, w1) in zip(pts, pts[1:]):
        if y <= y1:
            return w0 + (w1 - w0) * max(y - y0, 0.0) / (y1 - y0)
    return pts[-1][1]


def column():
    # p3b r2: quadril > cintura < peito numa coluna só que flui (eram dois cilindros e quatro caixas de ventre)
    H.frustum("root", "scale_dk", P(0, 0.26), P(0, 0.72), (girth(0.3), girth(0.3) * 0.9), (girth(0.72), girth(0.72) * 0.9), sides=10)
    H.chain("spine", "scale", [P(0, 0.68), P(0, 0.98), P(0, 1.2)], [(girth(y), girth(y) * 0.9) for y in (0.68, 0.98, 1.2)], sides=10)
    for i, y in enumerate((0.38, 0.58, 0.78, 0.97, 1.15)):      # escudos do ventre: cunhas sobrepostas que seguem a cintura
        w = girth(y + 0.08) * 0.78
        H.frustum("root" if y < 0.7 else "spine", "ochre" if i % 2 else "ochre_dk", P(0, y - 0.12, girth(y) * 0.72), P(0, y + 0.11, girth(y + 0.1) * 0.72),
                  (w * 0.7, 0.05), (w, 0.1), sides=6)


def torso():
    H.chain("spine", "scale", [P(0, 1.15), P(0, 1.5), P(0, 1.72)], [(0.27, 0.25), (0.42, 0.32), (0.47, 0.34)], sides=10)
    H.frustum("spine", "ochre", P(0, 1.28, 0.15), P(0, 1.76, 0.12), (0.32, 0.2), (0.4, 0.18), sides=6)       # peitoral
    H.frustum("spine", "tabard", P(0, 1.16, 0.3), P(0, 1.62, 0.3), (0.2, 0.05), (0.26, 0.05), sides=4)      # tabardo creme com cruz
    H.box("spine", "scale", P(0, 1.4, 0.34), (0.1, 0.36, 0.05))
    H.box("spine", "scale", P(0, 1.46, 0.34), (0.3, 0.1, 0.05))
    H.frustum("spine", "gold", P(0, 1.6, -0.16), P(0, 1.78, -0.14), (0.42, 0.2), (0.32, 0.16), sides=6)  # placa das costas
    H.frustum("spine", "scale_lt", P(0, 1.2, -0.28), P(0, 1.6, -0.3), (0.26, 0.1), (0.34, 0.1), sides=6)     # escamas das costas
    H.frustum("spine", "scale_lt", P(0, 1.7), P(0, 1.9, 0.08), (0.36, 0.28), (0.22, 0.22), sides=6)          # ombros/pescoço


def fan():
    """Crista em leque radial com membrana lima atrás da cabeça: sete cunhas num plano deitado 50 graus para trás
    (semicírculo em planta: a câmera de partida vê a face do leque)."""
    base, tilt = (0, 2.05, -0.2), math.radians(50)       # r2: leque 5 cm mais baixo e 4% mais curto (a estocada é medida em alturas do corpo)
    for i, deg in enumerate((-66, -44, -22, 0, 22, 44, 66)):        # sem raios deitados: o pescoço aparece entre leque e ombro
        a, ln = math.radians(deg), 0.88 - 0.1 * abs(deg) / 66
        d = (math.sin(a), math.cos(a) * math.cos(tilt), -math.cos(a) * math.sin(tilt))
        tip = tuple(base[k] + d[k] * ln for k in range(3))
        H.frustum("head", "fin" if i % 2 == 0 else "fin_dk", base, tip, (0.08, 0.07), (0.17, 0.05), sides=4)
    for k, (z, h) in enumerate(((-0.5, 0.5), (-0.56, 0.4), (-0.56, 0.3))):       # barbatana das costas
        y = 1.7 - 0.24 * k
        H.frustum("spine", "fin_dk", (0, y, z + 0.2), (0, y + h * 0.5, z - h * 0.6), (0.1, 0.2), (0.03, 0.05), sides=4)


def head():
    pescoco = [(0, 1.62, cz(1.62)), (0, 1.84, -0.24), (0, 1.94, -0.06)]
    H.chain("head", "scale", pescoco, [(0.25, 0.22), (0.2, 0.19), (0.2, 0.18)], sides=8)
    H.frustum("head", "gold", (0, 1.7, -0.2), (0, 1.88, 0.0), (0.17, 0.08), (0.14, 0.07), sides=6)            # papo
    H.frustum("head", "scale", (0, 1.9, -0.2), (0, 1.93, 0.2), (0.26, 0.2), (0.23, 0.18), sides=8)           # crânio
    H.frustum("head", "scale_lt", (0, 1.88, 0.18), (0, 1.8, 0.62), (0.23, 0.18), (0.13, 0.1), sides=6)        # focinho
    H.frustum("head", "gold_dk", (0, 1.76, 0.1), (0, 1.71, 0.52), (0.14, 0.05), (0.09, 0.04), sides=4)       # mandíbula
    # elmo de guarda em ouro: calota em cunha e nasal largo sobre o focinho (grande elmo de trincheira)
    H.frustum("head", "gold", (0, 2.0, -0.12), (0, 2.2, -0.16), (0.3, 0.3), (0.15, 0.16), sides=8)
    H.frustum("head", "gold", (0, 2.06, 0.1), (0, 1.94, 0.5), (0.12, 0.06), (0.08, 0.05), sides=4)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.16, 1.97, 0.3), (0.09, 0.08, 0.1))
        H.frustum("head", "fang", (s * 0.09, 1.8, 0.4), (s * 0.09, 1.56, 0.46), (0.05, 0.05), (0.01, 0.01), sides=4)


SZ, EZ = -0.3, -0.12            # z do ombro e do cotovelo
# sem papel: o braço pende como o da família. p3b: mesmo rumo, braço 11% mais longo (punho na altura do esquerdo):
# com a lâmina à frente a estocada media 0,48 H; o curso cresce com o braço
# punho mais à frente (antebraço a 31 graus da haste; era 42): o braço estende mais na estocada
R_EL, R_WR = (-0.63, 1.08, -0.12), (-0.653, 0.655, 0.165)


def pauldron(side, s):
    H.frustum(f"arm.{side}", "gold", (s * 0.28, 1.94, SZ), (s * 0.6, 1.62, SZ), (0.12, 0.26), (0.24, 0.32), sides=6)      # ombro em rampa
    H.frustum(f"arm.{side}", "gold_dk", (s * 0.56, 1.64, SZ), (s * 0.66, 1.36, SZ + 0.05), (0.23, 0.3), (0.13, 0.22), sides=6)


def glaive(base, tip):
    """Glaive dourada serrilhada: haste de bronze e lâmina larga deitada (a largura abre em x: a câmera de cima a vê)."""
    d = (tip - base).normalized()
    sx = (Vector((1, 0, 0)) - d * d.x).normalized()
    hilt = base.lerp(tip, 0.58)
    H.frustum("forearm.R", "shaft", base, hilt, (0.15, 0.15), (0.14, 0.14), sides=6)
    H.frustum("forearm.R", "gold_dk", base - d * 0.02, base + d * 0.24, (0.16, 0.16), (0.11, 0.11), sides=6)     # contrapeso
    H.frustum("forearm.R", "gold_dk", hilt - d * 0.06, hilt + d * 0.1, (0.26, 0.13), (0.26, 0.13), sides=6)      # guarda
    H.frustum("forearm.R", "blade", hilt + d * 0.06, hilt + d * 0.6, (0.18, 0.08), (0.28, 0.07), sides=4)        # lâmina larga
    H.frustum("forearm.R", "blade", hilt + d * 0.6, tip, (0.28, 0.07), (0.02, 0.02), sides=4)
    for t in (0.2, 0.45):        # serrilha: dentes grossos dos dois lados
        a = hilt + d * (0.06 + t)
        for k in (-1, 1):
            H.frustum("forearm.R", "gold_dk", a + sx * 0.16 * k, a + sx * 0.44 * k - d * 0.14, (0.09, 0.06), (0.02, 0.02), sides=4)


GL_BASE, GL_TIP = Vector((-0.803, 1.140, -0.789)), Vector((-0.492, 0.132, 1.193))       # a haste passa pelo punho direito
GL_DIR = tuple((GL_TIP - GL_BASE).normalized())


def arm_right():
    s = -1
    pauldron("R", s)
    PP.limb("arm.R", "scale", (s * 0.48, 1.64, SZ), R_EL, (0.18, 0.19), (0.145, 0.155))
    PP.cap("forearm.R", "gold_dk", R_EL, 0.15, front=(0, 0, -1))                                             # cotoveleira
    PP.limb("forearm.R", "gold", (R_EL[0], R_EL[1] + 0.04, R_EL[2]), (R_WR[0], R_WR[1] + 0.1, R_WR[2]), (0.17, 0.18), (0.14, 0.15), swell=1.2, at=0.3)
    # direção medida no idle/walk da família: 27 graus para baixo no descanso = nivelada à frente no idle e a que
    # menos varre no walk; mais erguida, a estocada perdia curso (0,44 a 0,49 H no attack_gate)
    # mais curta (2,3 m; era 2,7) na mesma linha: menos glaive fora do disco no walk (com 2,0 m o slice_2h caía a 0,56 H)
    # p3b: a mesma glaive transladada para a linha passar PELO punho (era 0,3 m ao lado dele): o punho fecha na
    # haste e a segunda mão dos ataques de duas mãos (0,45 antebraço atrás do punho, na linha da arma) cai nela
    glaive(GL_BASE, GL_TIP)
    PP.fist("forearm.R", "scale", R_WR, GL_DIR, 0.2, knuckles=(-1, 0, 0))


def arm_left():
    s = 1
    pauldron("L", s)
    PP.limb("arm.L", "scale", (s * 0.46, 1.62, SZ), (s * 0.6, EL_Y + 0.02, EZ), (0.18, 0.19), (0.145, 0.155))
    H.frustum("arm.L", "ring", (s * 0.66, 1.64, SZ), (s * 0.76, 1.64, SZ), (0.17, 0.17), (0.17, 0.17), sides=8)      # disco do ombro
    PP.cap("forearm.L", "gold_dk", (s * 0.6, EL_Y, EZ), 0.15, front=(0, 0, -1))
    PP.limb("forearm.L", "scale", (s * 0.6, EL_Y + 0.04, EZ), (s * 0.6, WR_Y + 0.06, EZ + 0.1), (0.17, 0.18), (0.14, 0.15), swell=1.2, at=0.3)
    H.frustum("forearm.L", "gold", (s * 0.6, EL_Y - 0.12, EZ + 0.03), (s * 0.6, WR_Y + 0.12, EZ + 0.09), (0.19, 0.2), (0.16, 0.17), sides=6)   # braçal
    PP.fist("forearm.L", "scale", (s * 0.6, WR_Y - 0.06, EZ + 0.12), GL_DIR, 0.19, knuckles=(1, 0, 0))            # punho fechado: vai à haste nos ataques


def make():
    tail()
    column()
    torso()
    head()
    fan()
    arm_right()
    arm_left()


def joints():
    out = {"spine": ((0, 0.55, cz(0.55)), (0, 1.62, cz(1.62))), "head": ((0, 1.7, cz(1.7)), (0, 2.1, -0.05)),
           "tail.1": ((0, 0.28, CX), (TAIL_X[1], 0.26, TAIL_Z[1]))}
    for i in range(2, 7):
        out[f"tail.{i}"] = ((TAIL_X[i - 1], TAIL_Y[i - 1], TAIL_Z[i - 1]), (TAIL_X[i], TAIL_Y[i], TAIL_Z[i]))
    out["arm.L"] = ((0.48, 1.66, SZ), (0.6, EL_Y, EZ))
    out["forearm.L"] = ((0.6, EL_Y, EZ), (0.6, WR_Y, EZ + 0.1))
    out["arm.R"] = ((-0.48, 1.66, SZ), R_EL)
    out["forearm.R"] = (R_EL, R_WR)
    return out


# a lâmina é a ponta que golpeia (a medida lia o contrapeso, mais alto que o punho no descanso)
H.build("n00X", "naga", PALETTE, make, joints(), hand="R:-0.16,1.03,-0.52")
