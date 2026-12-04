"""Catapulta (o001, familia vehicle), padrao de geometria v2.

    UNIT_SCRIPT=tools/v2/units/o001.py OUT_ID=o001-v2 tools/blender/hand_review.sh o001 vehicle

Mesma identidade do original (tools/blender/units/o001.py): maquina de cerco orc a diesel que ainda le catapulta.
Chassi de vigas sobre quatro rodas grandes de aro de ferro, motor na proa (grade com brasa, duas chamines), guincho,
cavalete com o eixo do braco, braco de arremesso deitado para tras com o cesto de ferro e a pedra em chamas na popa,
presas de orc no para-choque, saia vermelha de guerra. Juntas, extras (osso `arm` no eixo) e a chamada H.build sao os
do original.

Construcao: longarinas e bochechas do cavalete em perfis desenhados e chanfrados, motor e ariete em cascos de pontos
(tres tons por faceta), rodas, chamines, guincho e cesto torneados, braco numa pele unica que afina ate o cesto, presas
e labaredas em peles curvas que fecham em ponta, pedra em casco irregular.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {     # madeira e ferro de guerra, saia vermelho-orc, brasa e pedra em chamas = acento
    "wood": 0x7A4A2C, "wood_dk": 0x4E3020, "deck": 0x523224, "wood_lt": 0x96623A, "beam_hi": 0xC08C54, "beam": 0xA47240, "beam_dk": 0x7C5430,
    "iron_lt": 0x7E7A82, "iron": 0x56525A, "iron_dk": 0x3C383E, "rust": 0x9A4A2A, "rust_dk": 0x733624,
    "red_lt": 0xB23A2E, "red": 0x982C26, "red_dk": 0x74221E,
    "tyre": 0x4A4448, "cleat": 0x55505A, "face": 0x8E5E36, "orange": 0xFF7A1E, "yellow": 0xFFC845, "soot": 0x2C2829,
    "hide": 0xC8AE7E, "rope": 0xD2B67A, "tusk": 0xEFE4C4, "tusk_dk": 0xC9BB98, "stone": 0x62564E, "chain": 0x8A8690,
}
IRON = ("iron_lt", "iron", "iron_dk")
RED = ("red_lt", "red", "red_dk")
BEAM = ("beam_hi", "beam", "beam_dk")

R = 0.42                                    # raio das rodas
WX0, WX1 = 0.66, 0.9                        # face interna e externa das rodas
AXLES = (("wheel1", "wheel2", 0.78), ("wheel3", "wheel4", -0.8))
RAIL_X, RAIL_Y = 0.52, (0.5, 0.7)           # vigas laterais do chassi
PIVOT = (0.0, 1.58, -0.08)                  # eixo do braço, no alto do cavalete
CUP = (0.0, 1.0, -1.42)                     # cesto, deitado atrás e embaixo (carregado)
STOP = (1.9, 0.2)                           # trava do braço (y, z), nos cornos do cavalete
WINCH = (0.84, -0.42)                       # tambor do guincho (y, z), atrás do cavalete


def plan(y, pts):
    """Points of a level outline at height y, mirrored: pts = (half width, z)."""
    return [(s * x, y, z) for x, z in pts for s in (-1, 1)]


def tyre(bone, tone, s, z, r_in, r_out, segments=12):
    """Open iron tyre (a faceted ring round the wheel's axis, chamfered shoulders): the kit's lathe cannot leave the
    hole the spokes need."""
    sec = [(r_in, 0.0), (r_out - 0.04, 0.0), (r_out, 0.2), (r_out, 0.8), (r_out - 0.04, 1.0), (r_in, 1.0)]
    bm = bmesh.new()
    rings = []
    for i in range(segments):
        t = i * 2 * math.pi / segments
        rings.append([bm.verts.new(S.K((s * (WX0 + (WX1 - WX0) * k), R + r * math.cos(t), z + r * math.sin(t)))) for r, k in sec])
    for i in range(segments):
        p, q = rings[i], rings[(i + 1) % segments]
        for k in range(len(sec)):
            j = (k + 1) % len(sec)
            bm.faces.new((p[k], p[j], q[j], q[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return S._done(bm, bone, tone)


def wheel(bone, s, z):
    """Thick open tyre, four fat wooden spokes (two crossed beams) and an iron hub: the turn reads, the ground shows
    through."""
    tyre(bone, "tyre", s, z, R * 0.72, R)
    mid = s * (WX0 + WX1) / 2
    for k in range(2):
        t = k * math.pi / 2 + math.pi / 4
        along, across = (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t))
        S.box(bone, "face", (mid, R, z), (0.14, R * 1.52, 0.15), bevel=0.025, axes=(X, along, across))
    S.lathe(bone, "iron_lt", (s * (WX0 + 0.02), R, z), (s * WX1, R, z), [(0.15, 0), (0.15, 1.0), (0.12, 1.3), (0.06, 1.42)], sides=6)


def chassis():
    """Low ladder frame: two slim rails, a thin dark floor (the team disc must not show through), a stern cross-beam, a
    slim red war plate per side between the wheels."""
    rail = [(-1.2, 0.6), (-1.2, 0.5), (-1.12, 0.44), (1.1, 0.44), (1.24, 0.52), (1.24, 0.62), (-1.14, 0.62)]
    for s in (-1, 1):
        S.profile("hull", ("wood", "wood_dk", "wood_dk"), rail, 0.17, origin=(s * RAIL_X, 0, 0), bevel=0.03)
        S.box("hull", RED, (s * (RAIL_X + 0.1), 0.53, -0.02), (0.07, 0.28, 0.8), bevel=0.02)
    S.box("hull", "deck", (0, 0.54, 0.02), (2 * RAIL_X, 0.1, 2.3), bevel=0.02)                               # assoalho baixo
    S.box("hull", "wood_dk", (0, 0.55, -1.14), (2 * RAIL_X + 0.2, 0.17, 0.17), bevel=0.04)                   # travessa de popa
    for _, _, z in AXLES:
        S.lathe("hull", "iron", (-0.7, R, z), (0.7, R, z), [(0.07, 0), (0.07, 1)], sides=6)                  # eixos


def engine():
    """Motor a diesel na proa, baixo e estreito (o cavalete manda na silhueta): bloco de capô inclinado, grade com
    brasa, duas chaminés curtas, ariete em V com as presas."""
    S.hull("hull", IRON, plan(0.62, [(0.32, 0.56), (0.32, 1.14)]) + plan(0.9, [(0.35, 0.54), (0.35, 1.17)])
           + plan(1.08, [(0.26, 0.58), (0.22, 1.0)]))
    S.box("hull", "rust", (0, 0.8, 1.17), (0.58, 0.3, 0.07), bevel=0.03)                                     # moldura da grade
    S.box("hull", "orange", (0, 0.8, 1.2), (0.42, 0.17, 0.05), bevel=0.01)                                   # brasa
    for s in (-1, 1):
        a, b = (s * 0.2, 1.0, 0.74), (s * 0.3, 1.5, 0.66)
        S.lathe("hull", "iron_dk", a, b, [(0.13, 0), (0.13, 0.12), (0.1, 0.2), (0.1, 0.68), (0.14, 0.9), (0.14, 1.0)], sides=8)
        S.lathe("hull", "soot", a, b, [(0.1, 0.99), (0.1, 1.01)], sides=8)                                   # boca
    S.hull("hull", IRON, plan(0.46, [(0.5, 1.2), (0.46, 1.28), (0.1, 1.36)]) + plan(0.68, [(0.52, 1.18), (0.48, 1.28), (0.1, 1.38)])
           + plan(0.57, [(0.12, 1.42)]))
    for s in (-1, 1):
        S.loft("hull", ("tusk", "tusk", "tusk_dk"), [((s * 0.38, 0.58, 1.2), 0.13), ((s * 0.44, 0.68, 1.4), 0.11),
                                                    ((s * 0.5, 0.86, 1.54), 0.065), ((s * 0.53, 1.04, 1.6), 0.0)], sides=5)


def beam(tone, a, b, w, t=0.16, bevel=0.035):
    """A chamfered timber from a to b in the y-z plane (a and b share x), w wide, t thick across."""
    d = (0, b[1] - a[1], b[2] - a[2])
    n = math.hypot(d[1], d[2])
    along, across = (0, d[1] / n, d[2] / n), (0, -d[2] / n, d[1] / n)
    mid = tuple((p + q) / 2 for p, q in zip(a, b))
    return S.box("hull", tone, mid, (t, n, w), bevel=bevel, axes=(X, along, across))


def frame():
    """Cavalete aberto: por bordo duas pernas grossas chanfradas que se encontram no eixo (vão de verdade entre elas),
    corno da trava à frente; eixo de ferro atravessado com tampas de mancal claras por fora; trava acolchoada."""
    _, py, pz = PIVOT
    wood = ("wood", "wood", "wood_dk")
    for s in (-1, 1):
        x = s * 0.43
        beam(wood, (x, 0.5, 0.4), (x, py + 0.1, pz - 0.05), 0.19)                                           # perna da frente
        beam(wood, (x, 0.5, -0.7), (x, py + 0.1, pz + 0.06), 0.19)                                          # perna de trás
        beam(wood, (x, py - 0.05, pz + 0.02), (x, STOP[0] + 0.1, STOP[1] + 0.02), 0.17, t=0.15)             # corno
        S.lathe("hull", "iron_lt", (s * 0.5, py, pz), (s * 0.66, py, pz), [(0.2, 0), (0.2, 0.45), (0.1, 1)], sides=8)       # mancal
    S.lathe("hull", "iron_dk", (-0.5, py, pz), (0.5, py, pz), [(0.085, 0), (0.085, 1)], sides=8)             # eixo
    S.box("hull", "wood_dk", (0, STOP[0], STOP[1]), (1.0, 0.17, 0.17), bevel=0.04)                           # trava
    S.box("hull", "hide", (0, STOP[0], STOP[1] - 0.08), (0.42, 0.21, 0.12), bevel=0.04)                      # almofada


def winch():
    """Guincho atrás do cavalete, debaixo do braço: tambor entre duas flanges de ferro, corda clara enrolada."""
    a, b = (-0.36, WINCH[0], WINCH[1]), (0.36, WINCH[0], WINCH[1])
    S.lathe("hull", "rust", a, b, [(0.14, 0), (0.24, 0.03), (0.24, 0.16), (0.12, 0.2), (0.12, 0.8), (0.24, 0.84), (0.24, 0.97), (0.14, 1)],
            sides=8)
    S.lathe("hull", "rope", a, b, [(0.15, 0.22), (0.19, 0.3), (0.19, 0.7), (0.15, 0.78)], sides=8)
    for s in (-1, 1):                                                                                        # mancais sobre a travessa
        S.box("hull", "wood_dk", (s * 0.4, 0.68, WINCH[1]), (0.1, 0.24, 0.26), bevel=0.03, taper=0.7)


def flame(c):
    """Three orange tongues leaning out round a taller yellow core: the accent, no larger than the original's."""
    cx, cy, cz = c
    for dx, dz, h in ((-0.17, 0.1, 0.42), (0.18, 0.06, 0.36), (0.0, -0.18, 0.46)):
        S.loft("arm", "orange", [((cx + dx, cy, cz + dz), 0.17), ((cx + dx * 1.3, cy + h * 0.45, cz + dz * 1.3), 0.14),
                                 ((cx + dx * 1.2, cy + h * 0.8, cz + dz * 1.5), 0.07), ((cx + dx * 0.8, cy + h, cz + dz), 0.0)],
               sides=5)
    S.loft("arm", "yellow", [((cx, cy, cz), 0.17), ((cx + 0.02, cy + 0.26, cz), 0.15), ((cx - 0.03, cy + 0.46, cz + 0.02), 0.08),
                             ((cx + 0.02, cy + 0.62, cz), 0.0)], sides=5)


def arm():
    """Braço de arremesso no osso próprio arm: cubo de ferro no eixo, viga clara numa pele só que afina muito até o
    cesto, cinta de ferro, corda do guincho, cesto torneado com a pedra em chamas."""
    _, py, pz = PIVOT
    cx, cy, cz = CUP
    S.lathe("arm", "rust", (-0.19, py, pz), (0.19, py, pz), [(0.14, 0), (0.2, 0.15), (0.2, 0.85), (0.14, 1)], sides=8)   # cubo
    path = [((0, py + 0.08, pz + 0.24), 0.1, 0.1), ((0, py + 0.05, pz), 0.14, 0.17), ((0, 1.5, -0.4), 0.12, 0.14), ((0, 1.36, -0.78), 0.1, 0.11),
            ((0, cy + 0.2, cz + 0.36), 0.075, 0.08)]
    S.loft("arm", BEAM, path, sides=6, side=X, front=Y)
    S.lathe("arm", "iron", (0, 1.4, -0.66), (0, 1.34, -0.82), [(0.16, 0), (0.16, 1)], sides=6)              # cinta
    S.loft("arm", "rope", [((0, WINCH[0] + 0.12, WINCH[1]), 0.06), ((0, 1.4, -0.6), 0.06)], sides=4)        # corda
    a, b = (cx, cy - 0.2, cz), (cx, cy + 0.14, cz)
    S.lathe("arm", "iron_dk", a, b, [(0.12, 0), (0.3, 0.25), (0.4, 0.7), (0.42, 0.9)], sides=10)             # cesto
    S.lathe("arm", "rust", a, b, [(0.45, 0.78), (0.45, 1.0), (0.36, 1.04)], sides=10)                        # borda
    S.hull("arm", "stone", S.ball((cx, cy + 0.2, cz), (0.31, 0.22, 0.31), n=12), jitter=0.12, seed=4)        # pedra
    flame((cx, cy + 0.3, cz))


def make():
    chassis()
    engine()
    frame()
    winch()
    arm()
    for bl, br, z in AXLES:
        wheel(bl, 1, z)
        wheel(br, -1, z)


def joints():
    out = {"hull": ((0, 0.55, -1.0), (0, 0.6, 1.0))}
    for bl, br, z in AXLES:
        out[bl] = ((WX0, R, z), (WX1, R, z))
        out[br] = ((-WX0, R, z), (-WX1, R, z))
    return out


ARM = [("arm", "hull", PIVOT, (PIVOT[0], PIVOT[1], PIVOT[2] + 0.5))]        # o braço de arremesso (rig_motions "lob")
H.build("o001", "vehicle", PALETTE, make, joints(), extras=ARM)
