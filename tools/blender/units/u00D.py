"""Lich Soberano (u00D, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/u00D.py OUT_ID=u00D-v2 tools/blender/hand_review.sh u00D biped

O desenho aprovado do original (tools/blender/units/u00D.py) fica: casaco branco-osso aberto com barra cinza-gelo,
ombreiras quadradas com cristais verdes, cupula de vidro verde-gelo com a caveira creme, aro dourado, costelas com
esterno dourado, cajado de botijao verde na mao direita, livro na esquerda. Muda a construcao: o casaco e uma pele
unica em C (aberta na frente), ombreiras em casco chanfrado, mangas com junta sobre o pivo e punho em sino, cupula e
cajado torneados, cranio e bacia em casco, botas com cano, gola e peito do pe. Juntas, pose e palavra de pega sao as
do original, sem mudanca.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # os tons do original; "boot_lt" e "gold_dk" sao um degrau de cada massa
    "bone": 0xE4D8B4, "bone_dk": 0xB8A87E, "coat": 0xC2C0B0, "coat_lt": 0xD2D0C2, "coat_dk": 0x8E9A9E, "ice": 0x74858C,
    "boot": 0x3A3134, "sole": 0x2C2628, "gold": 0xD0A23C, "brass": 0x9A8452, "skull": 0xE6D9A8, "glass": 0x8FDDBC,
    "glass_lt": 0xB4EFD4, "eye": 0x18E05A, "green": 0x12B866, "crystal": 0x2BE36A, "book": 0xDCCBA0, "cover": 0x3F7A74, "shaft": 0xC2A462,
    "boot_lt": 0x4E4346, "gold_dk": 0xA87E2A,
}
GOLD = ("gold", "gold", "gold_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.3, 0.8, 0.22, 0.18, 0.17, 0.2
WAIST, NECK, TOP = 1.55, 2.2, 2.72
SH_X, SH_Y = 0.5, 2.1
# pose do papel (idle_caster / walk_caster): cajado quase em pe a frente do flanco, na mao direita (ver o original)
FOOT, TIP = Vector((-0.74, 0.35, 0.3)), Vector((-0.63, 2.8, 0.76))
HAND_R = FOOT.lerp(TIP, 0.55)
ELBOW_R = (-0.76, 1.66, 0.08)
ELBOW_L, HAND_L = (0.7, 1.6, 0.06), (0.66, 1.3, 0.3)
BLADE = TIP - HAND_R

KEEL = [(1, 0), (0.82, 0.62), (0.3, 1), (-0.3, 1), (-0.82, 0.62), (-1, 0), (-0.7, -0.85), (0.7, -0.85)]      # costela: peito a frente
DSHAPE = [(1, 0), (0.78, 0.7), (0.3, 1), (-0.3, 1), (-0.78, 0.7), (-1, 0), (-0.92, -1), (0.92, -1)]        # bota: sola chata


def hem(p):
    if p[1] > 1.3:
        return {"pelvis": 1.0}
    return {"pelvis": 0.6, "thigh.L" if p[0] > 0 else "thigh.R": 0.4}


def flip(p, s):
    return (s * p[0], p[1], p[2])


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def coat_ring(y, w, f, b, slot, depth=-0.13):
    """Uma secao do casaco: C aberto na frente (lapelas chanfradas, cantos de tras chanfrados), fenda ate `depth`."""
    half = [(slot, f - 0.04), (slot + 0.08, f), (w - 0.1, f), (w, f - 0.13), (w, b + 0.15), (w - 0.13, b), (0.16, b - 0.03)]
    return ((0, y, 0), half + [(-x, z) for x, z in reversed(half)] + [(-slot, depth), (slot, depth)])


def head():
    """Cupula de vidro torneada (dois tons, o claro em cima), caveira creme em casco saindo pela frente, aro dourado."""
    a, b = (0, 2.2, -0.02), (0, 3.02, -0.02)
    dome = S.lathe("head", "glass", a, b, [(0.32, 0.0), (0.43, 0.244), (0.46, 0.56), (0.42, 0.74), (0.33, 0.88), (0.14, 1.0)], sides=10)
    S.split(dome, (0, 2.66, 0), (0, 1, 0), tone="glass_lt")
    skull = [(0.2, 2.8, 0.12), (0.19, 2.8, 0.38), (0.28, 2.66, 0.44), (0.24, 2.7, 0.52), (0.27, 2.5, 0.5), (0.26, 2.44, 0.36),
             (0.17, 2.34, 0.52), (0.18, 2.32, 0.3), (0.27, 2.6, 0.04), (0.22, 2.4, 0.04), (0, 2.84, 0.26), (0, 2.72, 0.55),
             (0, 2.36, 0.55)]
    S.hull("head", ("skull", "skull", "bone_dk"), both(skull))
    jaw = [(0.18, 2.37, 0.28), (0.17, 2.37, 0.5), (0.12, 2.2, 0.5), (0.12, 2.22, 0.28), (0, 2.17, 0.53), (0, 2.36, 0.54)]
    S.hull("head", "bone_dk", both(jaw))
    for s in (-1, 1):       # olhos inclinados (carranca), maiores que os do original
        eye = [(s * a, b) for a, b in ((0.03, -0.06), (0.19, -0.04), (0.2, 0.1), (0.04, 0.05))]
        S.profile("head", "eye", eye, 0.1, origin=(0, 2.56, 0.52), u=S.X, v=S.Y, bevel=0.012)
        socket = [(s * a, b) for a, b in ((0.015, -0.1), (0.22, -0.08), (0.235, 0.13), (0.02, 0.08))]     # orbita escura: o verde salta
        S.profile("head", "ice", socket, 0.06, origin=(0, 2.56, 0.515), u=S.X, v=S.Y)
    S.lathe("head", GOLD, (0, 2.1, 0), (0, 2.26, 0), [(0.33, 0.0), (0.4, 0.22), (0.4, 0.72), (0.35, 1.0)], sides=10)     # aro
    # gola alta atras: crescente que abraca a nuca da cupula
    rings = []
    for y, r, t in ((1.98, 0.42, 0.14), (2.3, 0.5, 0.1), (2.52, 0.53, 0.07)):
        arc = [math.radians(205 + 130 * i / 6) for i in range(7)]
        outer = [(r * math.cos(k), r * math.sin(k)) for k in arc]
        inner = [((r - t) * math.cos(k), (r - t) * math.sin(k)) for k in reversed(arc)]
        rings.append(((0, y, -0.02), outer + inner))
    S.loft("spine", "ice", rings, axis=S.Y)


def skeleton():
    S.loft("spine", "ice", [((0, 1.5, 0.0), 0.2, 0.12, 0.12), ((0, 2.12, 0.0), 0.23, 0.13, 0.12)], sides=6, axis=S.Y)   # vao escuro atras das costelas
    for y, w in ((1.7, 0.245), (1.87, 0.265), (2.03, 0.25)):       # tres costelas largas (quatro finas viravam chuvisco)
        S.loft("spine", ("bone", "bone", "bone_dk"),
               [((0, y - 0.075, 0.04), w * 0.86, 0.19, 0.15), ((0, y - 0.02, 0.04), w, 0.225, 0.16), ((0, y + 0.06, 0.04), w * 0.93, 0.21, 0.15)],
               outline=KEEL, axis=S.Y)
    sternum = [(-0.11, 2.1), (0.11, 2.1), (0.13, 1.96), (0.075, 1.7), (0, 1.6), (-0.075, 1.7), (-0.13, 1.96)]
    S.profile("spine", "gold", sternum, 0.12, origin=(0, 0, 0.25), u=S.X, v=S.Y, bevel=0.015)
    pelvis = [(0.31, 1.53, 0.08), (0.3, 1.53, -0.1), (0.29, 1.38, 0.17), (0.12, 1.2, 0.16), (0.14, 1.22, -0.1), (0, 1.16, 0.13),
              (0, 1.5, 0.15), (0.2, 1.57, 0.0)]
    S.hull("pelvis", ("bone", "bone", "bone_dk"), both(pelvis))
    cloth = [(-0.2, 1.3), (0.2, 1.3), (0.18, 0.94), (0, 0.76), (-0.18, 0.94)]                                # tanga cinza-gelo em ponta
    S.profile("pelvis", "ice", cloth, 0.1, origin=(0, 0, 0.1), u=S.X, v=S.Y, bevel=0.015)


def coat():
    """Casaco aberto: saia (bacia, barra macia nas coxas) e tronco (espinha), cada um uma pele em C; ombreiras
    quadradas chanfradas com os cristais verdes em cima."""
    skirt = S.loft("pelvis", "coat", [coat_ring(0.53, 0.57, 0.34, -0.33, 0.21), coat_ring(0.6, 0.6, 0.37, -0.36, 0.21),
                                      coat_ring(1.2, 0.56, 0.33, -0.32, 0.22), coat_ring(1.5, 0.53, 0.3, -0.29, 0.25)], axis=S.Y)
    top, low = S.split(skirt, (0, 1.2, 0), (0, -1, 0), tone="coat_dk")       # barra cinza-gelo: divisao desenhada
    H.soft(top, hem)
    H.soft(low, hem)
    S.loft("spine", "coat", [coat_ring(1.44, 0.54, 0.3, -0.29, 0.25), coat_ring(1.52, 0.56, 0.31, -0.3, 0.27),
                             coat_ring(2.08, 0.68, 0.3, -0.3, 0.31), coat_ring(2.2, 0.5, 0.24, -0.27, 0.26)], axis=S.Y)
    for s in (-1, 1):
        pad = [(0.2, 1.99, 0.3), (0.2, 1.99, -0.3), (0.8, 1.97, 0.35), (0.8, 1.97, -0.35), (0.89, 2.0, 0.2), (0.89, 2.0, -0.2),
               (0.92, 2.14, 0.17), (0.92, 2.14, -0.17), (0.84, 2.14, 0.36), (0.84, 2.14, -0.36),
               (0.3, 2.33, 0.25), (0.3, 2.33, -0.25), (0.76, 2.3, 0.28), (0.76, 2.3, -0.28), (0.85, 2.28, 0.15), (0.85, 2.28, -0.15)]
        S.hull("spine", "coat_lt", [flip(p, s) for p in pad])
        a, b = Vector((s * 0.6, 2.24, 0.0)), Vector((s * 0.71, 2.78, 0.02))
        S.loft("spine", "crystal", [(a, 0.15), (a.lerp(b, 0.22), 0.19), (a.lerp(b, 0.6), 0.13), (b, 0.0)], sides=5)
        a, b = Vector((s * 0.44, 2.24, -0.14)), Vector((s * 0.4, 2.57, -0.18))
        S.loft("spine", "green", [(a, 0.11), (a.lerp(b, 0.25), 0.14), (b, 0.0)], sides=4)


def leg(s, side):
    thigh, shin, foot = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, f = (s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0), s * FOOT_X
    S.joint(thigh, "bone", hip, 0.14, 0.13, grow=1.0)
    S.limb(thigh, "bone", hip, knee, 0.13, 0.115, swell=0.8, sides=6)                 # femur: fino no meio
    S.joint(shin, "bone_dk", (knee[0], knee[1], 0.02), 0.14, 0.13)                    # joelho sobre o pivo
    S.limb(shin, "bone", knee, (f, 0.4, 0), 0.115, 0.09, swell=0.85, sides=6)
    S.loft(shin, "boot", [((f, 0.14, 0), 0.17, 0.19), ((f, 0.3, 0), 0.175, 0.2), ((f, 0.46, 0), 0.2, 0.22)], sides=8, axis=S.Y)   # cano
    S.loft(shin, "boot_lt", [((f, 0.43, 0), 0.215, 0.235), ((f, 0.47, 0), 0.245, 0.265), ((f, 0.56, 0), 0.235, 0.255),
                             ((f, 0.58, 0), 0.19, 0.21)], sides=8, axis=S.Y)                                                      # gola dobrada
    S.loft(foot, "boot", [((f, 0.07, z), w, up, 0.04) for z, w, up in ((-0.2, 0.13, 0.12), (-0.12, 0.19, 0.27), (0.08, 0.2, 0.25),
                                                                       (0.3, 0.19, 0.15), (0.46, 0.16, 0.1), (0.52, 0.1, 0.05))],
           outline=DSHAPE, side=S.X, front=S.Y, axis=S.Z)                                                                         # calcanhar, peito, bico
    S.loft(foot, "sole", [((f, 0.03, z), w, 0.03) for z, w in ((-0.23, 0.13), (-0.16, 0.2), (0.32, 0.2), (0.54, 0.11))],
           shape="rect", side=S.X, front=S.Y, axis=S.Z)


def sleeve(side, sh, elbow, cuff):
    """Manga larga do casaco: bola no ombro (sob a ombreira), cotovelo sobre o pivo, antebraco cinza-gelo em sino."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    S.joint(up, "coat", sh, 0.25, 0.25, grow=1.0)
    S.limb(up, "coat", sh, elbow, (0.24, 0.26), (0.22, 0.23), sides=8)
    S.joint(fore, "coat_dk", elbow, 0.2, 0.21, grow=1.0, n=20)
    S.limb(fore, "coat_dk", elbow, cuff, 0.21, 0.27, sides=8)


def arm_l():
    elbow, hand = Vector(ELBOW_L), Vector(HAND_L)
    sleeve("L", Vector((SH_X, SH_Y, 0)), elbow, elbow.lerp(hand, 0.8))
    S.limb("forearm.L", "bone", elbow.lerp(hand, 0.7), hand, 0.13, 0.12, sides=6)
    S.joint("forearm.L", "bone", hand + Vector((0, -0.03, 0.03)), 0.16, 0.16, grow=1.0, n=12)                # punho ossudo sobre o livro
    c = Vector((hand[0] + 0.06, hand[1] - 0.1, hand[2] + 0.1))
    S.box("forearm.L", "book", c, (0.24, 0.52, 0.58), bevel=0.03)                                          # miolo creme
    S.box("forearm.L", "cover", c + Vector((0.14, 0, -0.01)), (0.07, 0.6, 0.66), bevel=0.02)               # capa de fora
    S.box("forearm.L", "cover", c + Vector((0.02, 0, -0.31)), (0.3, 0.6, 0.07), bevel=0.02)                # lombada


def arm_r():
    elbow = Vector(ELBOW_R)
    sleeve("R", Vector((-SH_X, SH_Y, 0)), elbow, elbow.lerp(HAND_R, 0.72))
    S.limb("forearm.R", "bone", elbow.lerp(HAND_R, 0.6), HAND_R, 0.14, 0.14, sides=6)
    d = BLADE.normalized()                                                                                # mao fechada em volta da haste
    S.hull("forearm.R", "bone", S.ring_points([(HAND_R - d * 0.15, 0.22), (HAND_R - d * 0.06, 0.27), (HAND_R + d * 0.08, 0.27),
                                               (HAND_R + d * 0.15, 0.22)], sides=6))


def cane():
    """Cajado torneado FOOT -> TIP, as medidas do original: haste grossa e clara, botijao verde entre tampas douradas
    largas, cristal na ponta."""
    at = lambda t: FOOT.lerp(TIP, t)        # noqa: E731
    a, b = at(0.0), at(1.0)
    S.lathe("forearm.R", "brass", a, b, [(0.16, 0.0), (0.22, 0.015), (0.21, 0.06), (0.17, 0.075)], sides=6)                 # ponteira
    S.lathe("forearm.R", "shaft", a, b, [(0.17, 0.05), (0.165, 0.3), (0.18, 0.5), (0.19, 0.63)], sides=6)
    S.lathe("forearm.R", GOLD, a, b, [(0.2, 0.6), (0.28, 0.625), (0.28, 0.68), (0.23, 0.705)], sides=8)
    S.lathe("forearm.R", "green", a, b, [(0.21, 0.69), (0.235, 0.74), (0.235, 0.88), (0.21, 0.93)], sides=8)                # botijao
    S.lathe("forearm.R", GOLD, a, b, [(0.23, 0.915), (0.28, 0.94), (0.27, 0.98), (0.2, 1.005)], sides=8)
    S.lathe("forearm.R", "crystal", a, b, [(0.14, 0.99), (0.16, 1.035), (0.0, 1.12)], sides=6)


def make():
    head()
    skeleton()
    coat()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_l()
    arm_r()
    cane()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    out["arm.L"], out["forearm.L"] = ((SH_X, SH_Y, 0), ELBOW_L), (ELBOW_L, HAND_L)
    out["arm.R"], out["forearm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R), (ELBOW_R, tuple(HAND_R))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chao ao lado do corpo
H.build("u00D", "biped", PALETTE, make, joints(), hand="R:%.2f,%.2f,%.2f" % (-BLADE.x, BLADE.z, BLADE.y), dropped=DROPPED, flat=True)
