"""Guerreiro Esqueleto (u002, biped), padrão de geometria v2: o mesmo esqueleto do original
(tools/blender/units/u002.py): capacete de aba em aço claro com a faixa verde, trapos de sobretudo em carvão nos ombros
e nas costas, escudo de placa à frente no antebraço esquerdo, clava de cravos deitada no ombro direito.

    UNIT_SCRIPT=tools/v2/units/u002.py OUT_ID=u002-v2 tools/blender/hand_review.sh u002 biped

É a base da família de esqueletos (u00B, n00C, n01M, arqueiros n00D/n01L, magos u00A/u003): o corpo é feito de funções
de pontos e tons (skull, ribcage, pelvis, arm_bones, hand, leg_bones, foot), sem estado do módulo além do kit. Osso em
três tons (BONE) mais um tom de sombra (`dark`) nos vãos: ossos grossos e poucos, juntas em nó sobre os pivôs.
joints() e as constantes de pose são as do original. As peças das pontas da clava (ponteira do cabo, último anel da
cabeça, os cinco cravos) e as duas abas do escudo também: a pega é medida nelas.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, mais: topo do osso, sombra do osso, topo do trapo, topo da madeira
    "bone": 0xE6DFC6, "bone_dk": 0xB0A282, "helmet": 0xA6ABB2, "helmet_dk": 0x74797F, "rag": 0x474B50, "rag_dk": 0x35383D,
    "eye": 0x35E04A, "band": 0x35E04A, "wood": 0x7A4A2C, "wood_dk": 0x55331E, "plate": 0x8C9199,
    "plate_lt": 0xBFC4CA, "plate_dk": 0x5C6168, "strap": 0x4A3A34, "socket": 0x2C2A2E,
    "bone_lt": 0xF1EBD6, "bone_sh": 0x857860, "rag_lt": 0x595E64,
}
BONE = ("bone_lt", "bone", "bone_dk")
RAG = ("rag_lt", "rag", "rag_dk")
STEEL = ("plate_lt", "helmet", "helmet_dk")
PLATE = ("plate_lt", "plate", "plate_dk")
WOOD = ("wood", "wood_dk", "wood_dk")      # cabeça da clava escura: separa do capacete claro

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.25, 0.68, 0.14, 0.26, 0.28
WAIST, NECK, TOP = 1.45, 2.1, 2.72
SH_X, SH_Y = 0.52, 2.02
# pose do papel (idle_shield / walk_shield): o antebraço esquerdo vai à frente com o escudo diante do corpo; a mão direita
# segura a clava à frente do ombro, a clava deita no ombro e aponta para trás e para cima (os dois braços ficam parados)
ELBOW = {"L": (0.56, 1.66, 0.16), "R": (-0.68, 1.56, 0.08)}
HAND = {"L": (0.3, 1.6, 0.5), "R": (-0.62, 2.02, 0.4)}
AIM = (0.08, 0.5, -0.86)
SHIELD = (0.08, 1.24, 0.68)      # (revisor r1) escudo mais baixo: costelas e caveira aparecem por cima

KEEL = [(1, 0), (0.82, 0.62), (0.3, 1), (-0.3, 1), (-0.82, 0.62), (-1, 0), (-0.7, -0.85), (0.7, -0.85)]     # seção da caixa torácica
# caixa torácica: (altura, meia largura, frente, costas, tom da faixa acima: None = osso, "gap" = vão em sombra)
RIBS = ((1.50, 0.16, 0.13, 0.11, None), (1.55, 0.26, 0.20, 0.16, None), (1.66, 0.29, 0.23, 0.17, "gap"),
        (1.67, 0.24, 0.18, 0.14, "gap"), (1.72, 0.26, 0.20, 0.15, "gap"), (1.73, 0.31, 0.25, 0.18, None),
        (1.85, 0.33, 0.26, 0.19, "gap"), (1.86, 0.28, 0.21, 0.16, "gap"), (1.91, 0.29, 0.22, 0.16, "gap"),
        (1.92, 0.34, 0.26, 0.19, None), (2.04, 0.33, 0.24, 0.18, None), (2.11, 0.16, 0.12, 0.12, None))
FOLDS = 5                                           # o sobretudo: 2 * FOLDS arestas de pano, mais duas de forro na abertura
TEAR = (0.0, 0.16, 0.03, 0.0, 0.2, 0.04, 0.12, 0.0, 0.18, 0.02, 0.0, 0.0)      # a barra rasgada: poucas pontas, grandes


def at(d):
    return tuple(HAND["R"][i] + AIM[i] * d for i in range(3))


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def both(pts):
    return [(s * q[0], q[1], q[2]) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def hem(p):
    if p[1] > 1.2:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


# ---------------------------------------------------------------------------------------------------- o esqueleto
def skull(c, tones=BONE, dark="socket", eye="eye", k=1.0, bone="head"):
    """Caveira esculpida em volta de c (centro do crânio), escala k: crânio, arcada saliente, uma máscara de sombra
    funda com as duas órbitas e o osso do nariz no meio, maçãs e maxila numa massa, a mandíbula um tom abaixo com a
    fileira de dentes clara. `eye` None = órbitas vazias."""
    c = Vector(c)

    def p(q):
        return c + Vector(q) * k

    cranium = S.ball(p((0, 0.04, -0.03)), (0.27 * k, 0.24 * k, 0.29 * k), n=18)
    cranium += [p(q) for q in both([(0.21, 0.0, 0.23), (0.19, -0.14, 0.22), (0.16, -0.2, -0.1), (0, -0.12, -0.3)])]
    S.mass(bone, tones, cranium)
    brow = [(0.27, 0.1, 0.18), (0.27, -0.01, 0.2), (0.25, -0.01, 0.31), (0.23, 0.11, 0.3), (0, -0.02, 0.34), (0, 0.13, 0.32)]
    S.hull(bone, tones[0], [p(q) for q in both(brow)])
    S.box(bone, dark, p((0, -0.085, 0.22)), (0.45 * k, 0.17 * k, 0.1 * k), bevel=0.015)                      # as órbitas
    S.limb(bone, tones[1], p((0, 0.0, 0.3)), p((0, -0.14, 0.31)), 0.05 * k, 0.045 * k, sides=5)               # osso do nariz
    cheeks = [(0.26, -0.14, 0.12), (0.25, -0.15, 0.28), (0.15, -0.27, 0.31), (0.17, -0.26, 0.1), (0, -0.16, 0.33),
              (0, -0.27, 0.34), (0.23, -0.24, 0.2)]
    S.mass(bone, tones, [p(q) for q in both(cheeks)])
    S.box(bone, dark, p((0, -0.2, 0.325)), (0.09 * k, 0.08 * k, 0.04 * k), bevel=0.012)                       # cavidade do nariz
    jaw = [(0.21, -0.2, 0.04), (0.2, -0.31, 0.08), (0.15, -0.38, 0.3), (0.14, -0.27, 0.31), (0, -0.39, 0.35),
           (0, -0.28, 0.33), (0.21, -0.24, 0.2)]
    S.hull(bone, tones[2], [p(q) for q in both(jaw)])
    S.box(bone, tones[0], p((0, -0.285, 0.325)), (0.25 * k, 0.065 * k, 0.05 * k), bevel=0.012)                # dentes
    if eye:
        for s in (-1, 1):
            S.box(bone, eye, p((s * 0.12, -0.085, 0.255)), (0.09 * k, 0.075 * k, 0.06 * k), bevel=0.012)


def neck(a, b, tones=BONE, r=0.095, bone="head"):
    """Coluna do pescoço de a (entre os ombros) até b (base do crânio): um fuste com um nó no meio."""
    a, b = Vector(a), Vector(b)
    S.loft(bone, tones[2], [(a, r), (a.lerp(b, 0.4), r * 1.25), (a.lerp(b, 0.6), r * 1.25), (b, r)], sides=6)


def ribcage(rows, tones=BONE, dark="bone_sh", cz=0.04, bone="spine", lumbar=None):
    """A caixa torácica numa massa só (seção com quilha): três costelas largas, os vãos entre elas recuados e pintados
    em `dark`, o esterno por cima; `lumbar` = (ponto de baixo, raio): a coluna até a bacia, com um nó."""
    rings = [S.ring_points([((0, y, cz), w, f, b)], axis=Y, outline=KEEL) for y, w, f, b, _ in rows]
    band = [dark if r[4] else None for r in rows]
    S.skin(bone, tones, rings, paint=lambda k, i: band[k])
    low, top = rows[1], rows[-2]
    f = max(r[2] for r in rows)
    sternum = [(-0.09, top[0] + 0.03), (0.09, top[0] + 0.03), (0.115, top[0] - 0.1), (0.07, low[0] + 0.08), (0, low[0] + 0.01),
               (-0.07, low[0] + 0.08), (-0.115, top[0] - 0.1)]
    S.profile(bone, tones[0], sternum, 0.14, origin=(0, 0, cz + f), u=X, v=Y, bevel=0.015)
    if lumbar:
        a, r = Vector(lumbar[0]), lumbar[1]
        b = Vector((0, rows[0][0] + 0.04, cz - 0.04))
        S.loft(bone, tones[2], [(a, r), (a.lerp(b, 0.35), r * 1.3), (a.lerp(b, 0.6), r * 1.3), (b, r)], sides=6)


def clavicles(sh, y, tones=BONE, bone="spine"):
    """A canga das clavículas: uma barra de ombro a ombro (sh = meia largura), mais grossa no meio."""
    bar = [(sh, y - 0.04, -0.02), (sh, y + 0.06, 0.0), (sh - 0.06, y - 0.02, 0.12), (0.1, y + 0.0, 0.22), (0.1, y + 0.1, 0.18),
           (0.12, y + 0.1, -0.04), (0.14, y - 0.04, -0.02)]
    S.mass(bone, tones, both(bar))


def pelvis(hip, waist, x, tones=BONE, dark="bone_sh", bone="pelvis"):
    """A bacia: duas asas (ílio) que sobem do púbis até a crista, o sacro em sombra entre elas."""
    for s in (-1, 1):
        wing = [(0.1, hip - 0.15, 0.15), (0.02, hip - 0.06, 0.12), (x + 0.11, waist + 0.03, 0.0), (x + 0.05, waist + 0.07, 0.15),
                (x - 0.03, waist + 0.05, -0.17), (x + 0.09, hip + 0.06, 0.13), (x + 0.05, hip - 0.08, -0.07), (0.05, waist - 0.05, -0.17),
                (0.11, waist - 0.08, 0.03)]
        S.mass(bone, tones, [S.mirror(q, s) for q in wing])
    S.hull(bone, dark, both([(0.13, waist + 0.0, 0.03), (0.1, hip - 0.1, 0.1), (0.1, hip - 0.1, -0.12), (0.13, waist + 0.02, -0.14)]))


def arm_bones(side, sh, el, wr, tones=BONE, knob="bone_dk", r=0.13):
    """Úmero e antebraço como dois fustes afilados (raio r), com nó no ombro e um nó grande no cotovelo, sobre os
    pivôs; o antebraço acaba pouco antes de wr, onde entra hand()."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(sh), Vector(el), Vector(wr)
    S.joint(up, tones[1], sh, r * 1.2, r * 1.2, n=10)
    S.limb(up, tones, sh, el, r, r * 0.84, sides=6)
    S.joint(fore, knob, el, r * 1.3, r * 1.3, grow=1.1, n=12)
    S.limb(fore, tones, el, el.lerp(wr, 0.86), r * 0.96, r * 0.82, sides=6)


def hand(bone, c, haft, knuckles=(0, 0, 1), tones=BONE, r=0.22):
    """Punho de osso fechado num cabo que passa por c ao longo de `haft`: um bloco facetado mais largo nos nós dos
    dedos (que apontam para `knuckles`) e o polegar deitado sobre o cabo. Tudo a menos de 0,3 m de c (além de 0,5 m
    do osso a medida da pega lê arma)."""
    c, haft, kn = Vector(c), Vector(haft).normalized(), Vector(knuckles).normalized()
    side = haft.cross(kn).normalized()
    block = S.ring_points([(c - side * r * 0.92, r * 0.72, r * 0.8), (c - side * r * 0.3, r * 1.0, r * 1.12),
                           (c + side * r * 0.4, r * 1.0, r * 1.12), (c + side * r * 0.92, r * 0.7, r * 0.78)], sides=6, side=haft, front=kn)
    S.mass(bone, tones, block)
    k = c + kn * r * 0.98
    S.limb(bone, tones[2], k - haft * r * 0.7, k + haft * r * 0.9, (r * 0.44, r * 0.36), (r * 0.28, r * 0.24), sides=5)


def leg_bones(side, hip, knee, ankle, tones=BONE, knob="bone_dk", r=0.14):
    """Fêmur e tíbia como dois fustes afilados (raio r), a cabeça do fêmur na bacia, o joelho e o tornozelo em nó
    sobre os pivôs."""
    t, sh = f"thigh.{side}", f"shin.{side}"
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    S.joint(t, tones[1], hip, r * 1.15, r * 1.15, n=10)
    S.limb(t, tones, hip, knee, r, r * 0.86, bend=(0, 0, 0.025), sides=6)
    S.joint(sh, knob, knee + Z * 0.04, r * 1.3, r * 1.3, grow=1.15, n=12)
    S.limb(sh, tones, knee, ankle + Y * 0.02, r * 0.92, r * 0.78, sides=6)
    S.joint(sh, knob, ankle + Y * 0.04, r, r, grow=1.12, n=10)


def foot(side, x, z=0.0, tones=BONE, w=0.2, length=0.54):
    """Pé de osso numa pele só: calcanhar, peito do pé e uma pá larga de dedos; a sola um tom abaixo."""
    sec = [((x, 0.1, z - 0.13), w * 0.6, 0.1, 0.08), ((x, 0.13, z), w * 0.8, 0.15, 0.1), ((x, 0.1, z + length * 0.5), w, 0.1, 0.07),
           ((x, 0.07, z + length), w * 0.92, 0.055, 0.05)]
    S.loft(f"foot.{side}", (tones[1], tones[1], tones[2]), sec, sides=8, side=X, front=Y, axis=Z)


# ---------------------------------------------------------------------------------------------------- equipamento
def helmet(a, b, tones=STEEL, brim="helmet_dk", band="band"):
    """Capacete de aba torneado de a (borda) até b (alto), tombado para trás: aba que cai, a faixa verde, a cúpula."""
    S.lathe("head", brim, a, b, [(0.2, 0.0), (0.44, -0.05), (0.45, 0.0), (0.37, 0.13), (0.3, 0.15)], sides=8)
    S.lathe("head", band, a, b, [(0.3, 0.12), (0.36, 0.14), (0.348, 0.315), (0.28, 0.335)], sides=8)
    S.lathe("head", tones, a, b, [(0.28, 0.295), (0.338, 0.315), (0.315, 0.56), (0.25, 0.8), (0.12, 0.96), (0.0, 1.0)], sides=8)


def coat_ring(y, w, front, back, gap, apex=0.3, cz=-0.06, tear=None):
    pts = S.pleated(w, front, back, folds=FOLDS, gap=gap, apex=apex)
    return [(u, y - (tear[i] if tear else 0.0), cz + v) for i, (u, v) in enumerate(pts)]


def coat(tones=RAG, lining="rag_dk"):
    """Os trapos do sobretudo: tronco (spine) e saia (pelvis, mole nas coxas), cada um numa pele só, aberta à frente
    (as costelas e a bacia saem pela abertura); manto largo nos ombros, gola um tom abaixo, barra rasgada."""
    n = 2 * FOLDS

    def paint(bands):
        return lambda k, i: lining if i >= n else bands[k]

    top = [coat_ring(1.5, 0.45, 0.08, 0.29, 46), coat_ring(1.76, 0.5, 0.09, 0.31, 46), coat_ring(1.95, 0.62, 0.13, 0.33, 46),
           coat_ring(2.12, 0.47, 0.13, 0.29, 46), coat_ring(2.27, 0.3, 0.12, 0.23, 46)]
    S.skin("spine", tones, top, paint=paint((None, None, None, lining)))
    low = [coat_ring(1.56, 0.45, 0.08, 0.29, 60), coat_ring(1.12, 0.5, 0.1, 0.32, 60), coat_ring(0.94, 0.53, 0.11, 0.335, 60),
           coat_ring(0.76, 0.55, 0.12, 0.35, 60, tear=TEAR)]
    for part in S.skin("pelvis", tones, low, paint=paint((None, None, lining))):
        H.soft(part, hem)


def shoulder_rag(side, sh, tones=RAG):
    """O ombro de trapo sobre o pivô do braço: uma massa que cobre o nó do ombro e acaba numa ponta rasgada."""
    s = 1 if side == "L" else -1
    c = Vector(sh) + Vector((s * 0.03, 0.05, 0))
    pts = S.ball(c, (0.21, 0.18, 0.22), n=12) + [Vector((s * 0.69, sh[1] - 0.25, 0.08)), Vector((s * 0.64, sh[1] - 0.22, -0.14))]
    S.mass(f"arm.{side}", (tones[1], tones[2], tones[2]), pts)


def club():
    """Clava de trincheira deitada no ombro: cabo que engrossa, cabeça grossa de madeira escura com três cravos grossos. A
    ponteira do cabo, o último anel da cabeça e os cravos são os do original (a pega é medida neles)."""
    f = "forearm.R"
    H.chain(f, "wood_dk", [at(-0.3), at(-0.2), at(0.3), at(0.6)], [(0.1, 0.1), (0.135, 0.135), (0.125, 0.125), (0.13, 0.13)])
    head = H.chain(f, "wood", [at(0.6), at(0.74), at(1.2), at(1.45)], [(0.18, 0.18), (0.24, 0.24), (0.2576, 0.2576), (0.29, 0.29)])
    for piece in head:
        S.tritone(piece, WOOD)
    # três cravos (eram cinco), mais grossos na base e em ferro médio; as pontas são as do original
    for d, off in ((1.25, (0, 0.86, 0.5)), (1.3, (-1, -0.2, -0.1)), (1.3, (1, -0.2, -0.1))):
        c = at(d)
        H.frustum(f, "plate", c, tuple(c[i] + off[i] * 0.52 for i in range(3)), (0.17, 0.17), (0.03, 0.03), sides=4)


def shield():
    """Escudo de placa à frente do corpo: a placa do meio com quilha, afinando para baixo, a borda de cima clara, a
    nervura escura; as duas abas dobradas para trás são as do original (a pega é medida nos cantos delas)."""
    f = "forearm.L"
    x, y, z = SHIELD
    h = 0.84
    mid = [(0, 0.4, 0.13), (0, -0.42, 0.1), (0.33, 0.4, 0.05), (0.33, -0.26, 0.05), (0.21, -0.42, 0.04), (0.33, 0.4, -0.09),
           (0.33, -0.26, -0.09), (0.21, -0.42, -0.08)]
    S.mass(f, PLATE, [(x + a, y + b, z + c) for a, b, c in both(mid)])
    for s in (-1, 1):
        H.panel(f, "plate_dk", [(x + s * 0.32, y - h / 2, z + 0.06), (x + s * 0.32, y + h / 2, z + 0.06),
                                (x + s * 0.56, y + h / 2 - 0.1, z - 0.22), (x + s * 0.56, y - h / 2 + 0.16, z - 0.22)], thickness=0.16)
    S.box(f, "plate_lt", (x, y + h / 2 - 0.03, z - 0.02), (0.76, 0.15, 0.32), bevel=0.04)
    S.box(f, "plate_dk", (x, y - 0.06, z + 0.09), (0.26, 0.5, 0.12), bevel=0.04)
    S.box(f, "strap", lerp(HAND["L"], (x, y + 0.1, z), 0.5), (0.2, 0.12, 0.2), bevel=0.03)


def make():
    c = (0, 2.4, 0.05)
    skull(c, k=1.05)
    neck((0, 1.98, -0.02), (0, 2.22, 0.0))
    helmet((0, 2.5, 0.04), (0, 2.9, -0.05))
    ribcage(RIBS, lumbar=((0, WAIST - 0.08, -0.03), 0.095))
    clavicles(0.48, 2.02)
    pelvis(HIP, WAIST, LEG_X)
    coat()
    for s, side in ((1, "L"), (-1, "R")):
        leg_bones(side, (s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        foot(side, s * KNEE_X)
        sh = (s * SH_X, SH_Y + 0.02, 0)
        arm_bones(side, sh, ELBOW[side], HAND[side])
        shoulder_rag(side, sh)
    hand("forearm.R", HAND["R"], AIM)
    hand("forearm.L", HAND["L"], (1, 0, 0))
    club()
    shield()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], HAND[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("u002", "biped", PALETTE, make, joints())
