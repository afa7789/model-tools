"""Naga Siren (n00S): medido em artifacts/model-sheets/refs/n00S/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00S.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # orquídea, coral e creme. p3b r2: o violeta afundava no disco azul: tronco lavanda-rosado claro, cauda magenta-ameixa
    "skin": 0xCE8EDC, "skin_dk": 0xA862BC, "claw": 0xF4E6C0, "tail": 0xC06CC8, "tail_dk": 0x8C3C98, "hood": 0xE6C0F0,
    "belly": 0xF0DEAE, "belly_dk": 0xDCC690, "hair": 0xFF8468, "hair_dk": 0xE8644E, "snake": 0xF4E6C0,
    "horn": 0xF4E6C0, "fin": 0xEBC8F4, "collar": 0xC89A3A, "eye": 0xFFD23C,
}

RING_R, RING_Z = 0.52, -0.46              # a cauda enrola no chão num anel atrás do tronco
TAIL_RAD = [0.27, 0.26, 0.25, 0.22, 0.19, 0.14, 0.06]
SH_Y, EL_Y, WR_Y = 1.74, 1.33, 1.0


def cz(y):
    """z do eixo do tronco na altura y (perfil em S, a barriga avança na base)."""
    return -min(y, 1.0) * 0.15 if y < 1.0 else -0.15 + (y - 1.0) * 0.07


def tail_points():
    pts = []
    for i in range(7):
        a = math.radians(45 * i)
        pts.append((RING_R * math.sin(a), TAIL_RAD[i] * 0.9 + (0.1 if i == 6 else 0), RING_Z + RING_R * math.cos(a)))
    return pts


def tail():
    pts = tail_points()
    bones = [f"tail.{i}" for i in range(1, 7)]
    H.chain(bones, "tail", pts, [(r, r) for r in TAIL_RAD], sides=8)
    for i in range(1, 6):       # nadadeira dorsal lilás, em serrilha
        a, b = pts[i], pts[i + 1]
        m = [(a[k] + b[k]) / 2 for k in range(3)]
        H.frustum(bones[i], "fin", (m[0], m[1] + TAIL_RAD[i] * 0.7, m[2]), (m[0], m[1] + TAIL_RAD[i] + 0.26, m[2]), (0.1, 0.12), (0.03, 0.03), sides=4)


def column():
    H.frustum("root", "tail_dk", (0, 0.25, 0.0), (0, 0.8, cz(0.8)), (0.36, 0.32), (0.32, 0.28), sides=8)        # barra escura
    H.frustum("spine", "tail", (0, 0.7, cz(0.7)), (0, 1.3, cz(1.3)), (0.32, 0.28), (0.24, 0.2), sides=8)
    for y, tone in ((0.4, "belly"), (0.6, "belly_dk"), (0.8, "belly"), (1.0, "belly_dk"), (1.18, "belly")):    # placas do ventre
        bone = "root" if y < 0.75 else "spine"
        w = 0.25 - 0.1 * max(y - 0.7, 0)
        H.frustum(bone, tone, (0, y - 0.11, cz(y) + 0.2 - 0.12 * max(y - 0.8, 0)), (0, y + 0.11, cz(y + 0.1) + 0.2 - 0.12 * max(y - 0.8, 0)), (w, 0.07), (w, 0.07), sides=4)
    for y in (0.5, 0.8, 1.1):       # crista dorsal
        H.frustum("spine" if y > 0.75 else "root", "fin", (0, y, cz(y) - 0.2), (0, y - 0.1, cz(y) - 0.5), (0.09, 0.12), (0.03, 0.03), sides=4)


def torso():
    # p3b r2: tronco mais largo (era uma lasca sob a coroa) e capelo de naja lavanda atrás dos ombros
    H.frustum("spine", "skin", (0, 1.22, cz(1.22)), (0, 1.62, cz(1.62)), (0.24, 0.19), (0.39, 0.24), sides=8)
    H.frustum("spine", "skin", (0, 1.58, cz(1.58)), (0, 1.78, cz(1.78)), (0.4, 0.24), (0.2, 0.15), sides=8)       # ombros
    H.chain("spine", "hood", [(0, 1.3, cz(1.3) - 0.2), (0, 1.7, cz(1.7) - 0.22), (0, 2.02, cz(2.0) - 0.26)],
            [(0.24, 0.05), (0.52, 0.07), (0.34, 0.05)], sides=6)
    H.frustum("spine", "skin_dk", (0, 1.4, cz(1.4) + 0.1), (0, 1.58, cz(1.58) + 0.14), (0.19, 0.08), (0.26, 0.07), sides=6)   # busto


def head():
    zc = cz(1.8) + 0.04
    H.frustum("head", "skin", (0, 1.7, zc), (0, 1.88, zc), (0.1, 0.1), (0.09, 0.09), sides=6)                    # pescoço
    H.frustum("head", "collar", (0, 1.78, zc), (0, 1.9, zc), (0.17, 0.15), (0.14, 0.13), sides=8)                # gargantilha
    H.frustum("head", "skin", (0, 1.84, zc + 0.03), (0, 2.0, zc + 0.04), (0.1, 0.11), (0.14, 0.14), sides=6)     # queixo
    H.frustum("head", "skin", (0, 1.98, zc + 0.03), (0, 2.26, zc), (0.14, 0.14), (0.15, 0.14), sides=8)          # rosto
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.08, 2.1, zc + 0.17), (0.08, 0.06, 0.04))
        # dois chifres curvos em creme, grossos, para cima e para a frente
        H.chain("head", "horn", [(s * 0.12, 2.26, zc + 0.04), (s * 0.24, 2.5, zc + 0.08), (s * 0.2, 2.74, zc + 0.24)],
                [(0.1, 0.1), (0.08, 0.08), (0.02, 0.02)], sides=6)
    H.frustum("head", "hair", (0, 2.0, zc - 0.12), (0, 2.34, zc - 0.1), (0.24, 0.2), (0.3, 0.26), sides=8)       # volume de cabelo
    H.frustum("head", "hair_dk", (0, 2.34, zc - 0.1), (0, 2.5, zc - 0.1), (0.3, 0.26), (0.16, 0.14), sides=8)


def snake(ang, reach, y0):
    """Cobra do cabelo: sai do alto da cabeça no rumo `ang` (graus em planta, 0 = frente), deita para fora e ergue a
    cabeça creme na ponta. Grossa: lê de cima como raio de uma coroa."""
    zc = cz(2.0) - 0.08
    a = math.radians(ang)
    dx, dz = math.sin(a), math.cos(a)
    pts = [(dx * reach * t, y0 + lift, zc + dz * reach * t) for t, lift in ((0.22, 0.0), (0.55, 0.06), (0.85, -0.06), (1.0, 0.08))]
    H.chain("head", "hair" if ang % 90 else "hair_dk", pts[:3], [(0.12, 0.11), (0.11, 0.1), (0.1, 0.09)], sides=6)
    H.frustum("head", "snake", pts[2], pts[3], (0.13, 0.11), (0.06, 0.05), sides=6)


def hair_snakes():
    """Coroa de medusa em planta: oito cobras em estrela, as dos lados as mais longas, as da frente curtas (o rosto fica)."""
    for ang, reach, y0 in ((45, 0.6, 2.4), (-45, 0.6, 2.4), (90, 0.95, 2.3), (-90, 0.95, 2.3), (135, 0.85, 2.3), (-135, 0.85, 2.3),
                           (180, 0.7, 2.34), (0, 0.42, 2.5)):
        snake(ang, reach, y0)


def arm(side, s):
    # p3b: braço fino de conjuradora em cunhas (ombro -> cotovelo marcado -> punho fino), mão grande com polegar e garras
    x_sh, x_el, x_wr = s * 0.34, s * 0.5, s * 0.58
    zs, ze, zw = cz(SH_Y), cz(EL_Y) + 0.04, cz(WR_Y) + 0.18
    el, wr = (x_el, EL_Y, ze), (x_wr, WR_Y + 0.04, zw)
    H.frustum(f"arm.{side}", "skin", (x_sh - s * 0.03, SH_Y + 0.06, zs), (x_sh + s * 0.04, SH_Y - 0.1, zs), (0.1, 0.12), (0.125, 0.125), sides=6)     # ombro
    P.limb(f"arm.{side}", "skin", (x_sh, SH_Y - 0.04, zs), el, (0.12, 0.12), (0.09, 0.09))
    P.cap(f"forearm.{side}", "skin_dk", el, 0.09, front=(s * 0.5, 0, -0.85))
    P.limb(f"forearm.{side}", "skin", el, wr, (0.1, 0.1), (0.075, 0.07), swell=1.25, at=0.3)
    H.frustum(f"forearm.{side}", "collar", (x_wr - s * 0.012, WR_Y + 0.13, zw - 0.02), wr, (0.095, 0.09), (0.09, 0.085), sides=6)         # bracelete
    palm = (x_wr + s * 0.03, WR_Y - 0.22, zw + 0.08)
    P.mitten(f"forearm.{side}", "skin", wr, palm, 0.15, thumb=(-s * 0.9, 0, 0.45))                                                    # mão grande
    for k, dx in enumerate((-0.09, 0.0, 0.09)):
        tip = (palm[0] + s * (0.04 + 0.04 * k) + dx * 0.4, palm[1] - 0.3, palm[2] + 0.14 + 0.02 * k)
        H.frustum(f"forearm.{side}", "claw", (palm[0] + dx, palm[1] + 0.03, palm[2]), tip, (0.07, 0.06), (0.015, 0.015), sides=4)


def staff():
    """Leva seq: faltava um foco e uma arma. Cajado de coral claro na mao direita, plantado a frente e inclinado, com um
    orbe dourado grande no alto (o acento, visto de cima) abracado por duas pontas de coral."""
    x, zw = -0.6, cz(WR_Y) + 0.3
    foot, top = (x - 0.02, 0.06, zw - 0.06), (x - 0.1, 2.5, zw + 0.5)
    H.frustum("forearm.R", "horn", foot, top, (0.14, 0.14), (0.15, 0.15), sides=6)      # rodada 2: haste 3 px
    ox, oy, oz = top[0], top[1] + 0.24, top[2] + 0.05
    H.chain("forearm.R", "eye", [(ox, oy - 0.26, oz), (ox, oy, oz), (ox, oy + 0.26, oz)], [(0.13, 0.13), (0.27, 0.27), (0.12, 0.12)], sides=8)
    for s in (-1, 1):
        H.chain("forearm.R", "hair", [(ox + s * 0.12, oy - 0.3, oz), (ox + s * 0.36, oy, oz), (ox + s * 0.22, oy + 0.34, oz)],
                [(0.07, 0.07), (0.07, 0.07), (0.03, 0.03)], sides=4)


def make():
    staff()
    tail()
    column()
    torso()
    head()
    hair_snakes()
    arm("L", 1)
    arm("R", -1)


def joints():
    pts = tail_points()
    out = {"spine": ((0, 0.55, cz(0.55)), (0, 1.76, cz(1.76))), "head": ((0, 1.76, cz(1.76)), (0, 2.4, cz(2.4)))}
    start = (0, TAIL_RAD[0] * 0.9, 0.0)
    out["tail.1"] = (start, pts[1])
    for i in range(2, 7):
        out[f"tail.{i}"] = (pts[i - 1], pts[i])
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * 0.34, SH_Y, cz(SH_Y)), (s * 0.5, EL_Y, cz(EL_Y) + 0.04))
        out[f"forearm.{side}"] = ((s * 0.5, EL_Y, cz(EL_Y) + 0.04), (s * 0.58, WR_Y, cz(WR_Y) + 0.18))
    return out


H.build("n00S", "naga", PALETTE, make, joints())
