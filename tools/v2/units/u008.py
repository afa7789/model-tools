"""Carniçal Maior (u008), padrão de geometria v2: o carniçal do u004 (tools/v2/units/u004.py) na forma sênior, mais
largo e pesado, com o equipamento do próprio u008 (tools/blender/units/u008.py): corpo creme-rosado com a corcunda mais
escura, o colar de aço grosso em volta da caveira pequena (um anel visto de cima), as duas correntes de aço cruzadas em
X por cima da corcunda, o cinto castanho e as manoplas de couro com três garras ocre. O parentesco com o u004 é a
construção do corpo (tronco numa pele só, juntas sobre os pivôs, braços de quem anda sobre os punhos, pé de três
garras); o u008 original não tem espinhos no dorso nem placa no braço, então aqui também não.
As partes são funções de pontos e tons (trunk, skull, collar, chain, arm, gauntlet, leg, foot), para o u00E sair daqui.

    UNIT_HEIGHT=0.88 UNIT_SCRIPT=tools/v2/units/u008.py OUT_ID=u008-v2 tools/blender/hand_review.sh u008 biped

Esqueleto, joints() e constantes de pose são os do original, sem mudança. Na manopla, o aro de baixo e a ponta de cada
garra são os troncos de cone do original (mesma linha, mesmo fim): a pega é medida neles.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, sem mudança
    "bone": 0xE0C4A6, "bone_dk": 0xB89878, "brown": 0x6A4630, "brown_dk": 0x4A2F20, "claw": 0xB48C5A,
    "eye": 0x2FF08A, "skull": 0xF0E8D2, "steel": 0x8E97A2, "steel_lt": 0xCCD4DC, "steel_dk": 0x4E5662, "pit": 0x3C3038,
}
BODY = ("bone", "bone", "bone_dk")
DARK = ("bone_dk", "bone_dk", "bone_dk")
STEEL = ("steel", "steel_dk", "steel_dk")     # o colar: a face em aço médio, a parede de fora escura

PEL, SPN = (0, 0.95, -0.5), (0, 1.38, -0.45)
NECK, TOP = (0, 1.95, -0.05), (0, 2.25, -0.2)
SH, EL, WR = (0.5, 1.95, -0.1), (0.76, 1.15, 0.1), (0.74, 0.72, 0.4)
HIP, KNEE, ANK, TOE = (0.26, 1.05, -0.5), (0.3, 0.58, -0.25), (0.3, 0.15, -0.5), (0.3, 0.06, 0.0)

N = 12          # lados do tronco; as arestas HUMP da seção são o dorso (a corcunda mais escura)
HUMP = (1, 2, 3)
BELT = 2        # a faixa do tronco pintada de cinto
# o tronco do assento à nuca: (centro, meia largura, alcance para o dorso, para a barriga), e o osso de cada seção
TRUNK = (((0, 0.8, -0.5), 0.3, 0.27, 0.25), ((0, 1.0, -0.5), 0.4, 0.34, 0.31), ((0, 1.19, -0.47), 0.46, 0.38, 0.35),
         ((0, 1.38, -0.44), 0.46, 0.39, 0.35), ((0, 1.56, -0.37), 0.42, 0.38, 0.33), ((0, 1.8, -0.27), 0.58, 0.5, 0.38),
         ((0, 2.02, -0.16), 0.6, 0.5, 0.36), ((0, 2.1, -0.04), 0.4, 0.24, 0.26), ((0, 2.08, 0.1), 0.24, 0.18, 0.18))
TRUNK_BONES = ({"pelvis": 1.0}, {"pelvis": 1.0}, {"pelvis": 1.0}, {"pelvis": 0.5, "spine": 0.5}, {"spine": 1.0},
               {"spine": 1.0}, {"spine": 1.0}, {"spine": 1.0}, {"spine": 1.0})
# uma corrente (lado esquerdo; a outra é o espelho): nós (posição ao longo das seções do tronco, ângulo em volta dele:
# 0 = flanco esquerdo, 90 = dorso, 180 = flanco direito, negativo = barriga)
CHAIN_BACK = ((6.3, 8), (6.42, 58), (5.4, 122), (4.95, 144), (4.45, 158), (4.0, 168))
CHAIN_FRONT = ((6.3, 8), (6.1, -22), (5.8, -48), (5.4, -76), (5.0, -104), (4.6, -130))


# ---------------------------------------------------------------------------------------------------- tronco
def trunk(sections, bones, skin=BODY, hump="bone_dk", belt="brown", top=5):
    """O tronco numa pele só, curvado do assento à nuca: quadril, cinto pintado numa faixa, cintura recolhida,
    costelas largas e a corcunda (o dorso das faixas de cima, num tom mais escuro)."""
    def paint(k, i):
        if k == BELT:
            return belt
        return hump if k >= top and i in HUMP else None

    return S.sweep("spine", skin, sections, sides=N, paint=paint, weights=list(bones))


def on_trunk(sections, k, deg):
    """(ponto, normal) na pele do tronco: k ao longo das seções (fracionário), deg em volta (ver CHAIN_BACK)."""
    i = min(int(k), len(sections) - 2)
    f = k - i
    a, b = sections[i], sections[i + 1]
    c = Vector(a[0]).lerp(Vector(b[0]), f)
    w, back, belly = (a[j] + (b[j] - a[j]) * f for j in (1, 2, 3))
    _, _, v = S.ridge(sections, k)
    co, si = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    reach = back if si > 0 else belly
    return c + X * (w * co) + v * (reach * si), (X * (co / w) + v * (si / reach)).normalized()


def chain_spots(sections, nodes, s, count):
    """count + 1 pontos (ponto, normal) a distâncias iguais ao longo do caminho dos nós, sobre a pele do tronco."""
    fine = [(a[0] + (b[0] - a[0]) * t / 8, a[1] + (b[1] - a[1]) * t / 8)
            for a, b in zip(nodes, nodes[1:], strict=False) for t in range(8)] + [nodes[-1]]
    spots = [on_trunk(sections, k, deg if s > 0 else 180 - deg) for k, deg in fine]
    reach = [0.0]
    for (p, _), (q, _) in zip(spots, spots[1:], strict=False):
        reach.append(reach[-1] + (q - p).length)
    out = []
    for e in range(count + 1):
        want = reach[-1] * e / count
        i = max(j for j, r in enumerate(reach[:-1]) if r <= want + 1e-9)
        f = (want - reach[i]) / (reach[i + 1] - reach[i])
        out.append((spots[i][0].lerp(spots[i + 1][0], f), spots[i][1].lerp(spots[i + 1][1], f).normalized()))
    return out


def chain(sections, nodes, s, count=5, width=0.46, tone="steel_dk", gap="pit", bone="spine"):
    """Uma corrente deitada sobre o tronco: uma fileira de `count` elos ovais grandes e separados, um deitado (com o
    furo escuro no meio) e o seguinte de pé, atravessado nele."""
    spots = chain_spots(sections, nodes, s, count)
    for i, ((p, n), (q, m)) in enumerate(zip(spots, spots[1:], strict=False)):
        normal = (n + m).normalized()
        along = (q - p).normalized()
        across = normal.cross(along).normalized()
        mid = (p + q) / 2
        run = (q - p).length
        # o oval do elo: (ao longo, de lado ou para cima), deitado na pele ou de pé sobre ela
        oval = [(math.cos(a) * run * (0.56 if i % 2 else 0.47), math.sin(a)) for a in (k * math.pi / 4 for k in range(8))]
        if i % 2:
            pts = [mid + along * a + normal * (0.1 + b * 0.16) + across * (e * width * 0.16) for a, b in oval for e in (-1, 1)]
        else:
            pts = [mid + along * a + across * (b * width * 0.5) + normal * (0.06 + e * 0.06) for a, b in oval for e in (-1, 1)]
        S.hull(bone, tone, pts)
        if not i % 2:      # o furo do elo deitado
            S.box(bone, gap, mid + normal * 0.09, (width * 0.36, run * 0.42, 0.1), bevel=0.03, axes=(across, along, normal))


# ---------------------------------------------------------------------------------------------------- cabeça
def collar(c, axis, radius=0.45, tones=STEEL, rim="steel_lt", pit="pit"):
    """O colar de aço grosso: um anel de seção chanfrada, o friso claro na quina de fora da face, e o miolo escuro de
    onde sai a caveira."""
    c, axis = Vector(c), Vector(axis).normalized()
    section = [(-0.1, -0.12), (0.13, -0.13), (0.19, -0.02), (0.15, 0.1), (0.02, 0.14), (-0.1, 0.09)]
    S.ring("head", tones, c, axis, radius, 0.16, segments=10, outline=section, phase=0.5)
    lip = [(0.06, 0.06), (0.2, -0.03), (0.17, 0.11), (0.07, 0.15)]
    S.ring("head", rim, c, axis, radius, 0.16, segments=10, outline=lip, phase=0.5)
    S.lathe("head", pit, c - axis * 0.12, c + axis * 0.08, [(radius - 0.02, 0.0), (radius - 0.04, 1.0)], sides=10)


def skull(c, face, tones=("skull", "skull", "bone"), jaw_tone="bone_dk", dark="pit", eye="eye", neck=None):
    """Caveira pequena esculpida em volta de c, olhando para `face`: crânio, arcada pesada, órbitas fundas numa sombra
    só com os olhos acesos DENTRO dela (sob a arcada, não saltados), maxilar com a fileira de dentes e a queixada."""
    c, f = Vector(c), Vector(face).normalized()
    t = (Y - f * f.dot(Y)).normalized()

    def at(*ps):
        return [c + X * a + t * b + f * e for a, b, e in ps]

    if neck:
        S.limb("head", jaw_tone, neck, c - t * 0.1, 0.2, 0.17, sides=6)
    cranium = S.ball(c + t * 0.04 - f * 0.04, (0.25, 0.22, 0.27), n=16, axis=t)
    cranium += at((0.16, 0.11, 0.15), (-0.16, 0.11, 0.15), (0, 0.13, 0.2))                      # arcada
    cranium += at((0.24, -0.1, 0.12), (-0.24, -0.1, 0.12), (0.14, -0.2, -0.04), (-0.14, -0.2, -0.04), (0, -0.06, -0.3))
    S.mass("head", tones, cranium)
    S.box("head", dark, at((0, -0.03, 0.17))[0], (0.48, 0.2, 0.12), bevel=0.02, axes=(X, t, f))   # órbitas: uma sombra
    for s in (-1, 1):
        S.box("head", eye, at((s * 0.14, -0.03, 0.2))[0], (0.19, 0.17, 0.09), bevel=0.02, axes=(X, t, f))
    S.box("head", tones[1], at((0, -0.02, 0.22))[0], (0.075, 0.2, 0.1), bevel=0.02, axes=(X, t, f))   # osso do nariz: duas órbitas
    S.hull("head", tones[1], at((0.17, -0.09, 0.1), (-0.17, -0.09, 0.1), (0.11, -0.09, 0.31), (-0.11, -0.09, 0.31),
                                (0.13, -0.23, 0.31), (-0.13, -0.23, 0.31), (0.19, -0.23, 0.06), (-0.19, -0.23, 0.06),
                                (0, -0.05, 0.34), (0, -0.03, 0.2)))                                # maxilar
    S.box("head", dark, at((0, -0.15, 0.31))[0], (0.09, 0.1, 0.08), bevel=0.02, axes=(X, t, f))    # cavidade do nariz
    S.hull("head", jaw_tone, at((0.2, -0.22, -0.02), (-0.2, -0.22, -0.02), (0.21, -0.33, 0.06), (-0.21, -0.33, 0.06),
                                (0.16, -0.38, 0.3), (-0.16, -0.38, 0.3), (0.15, -0.27, 0.34), (-0.15, -0.27, 0.34),
                                (0, -0.41, 0.26), (0, -0.28, 0.37)))                               # queixada


# ---------------------------------------------------------------------------------------------------- braços
def gauntlet(bone, wr, leather=("brown", "brown_dk"), claw="claw", spread=0.19):
    """Manopla de couro em volta do punho wr (tudo relativo a ele): punho virado, bloco largo que desce abrindo, a
    placa dos nós na face de cima e da frente (virada para a câmera de partida) e três garras grossas. O aro de baixo
    e a ponta de cada garra são os do original (mesmos pontos): a pega é medida neles."""
    def at(a, b, e):
        return (wr[0] + a, wr[1] + b, wr[2] + e)

    S.lathe(bone, leather[0], at(0, 0.18, -0.07), at(0, 0.02, -0.02), [(0.27, 0.0), (0.33, 0.35), (0.33, 0.75), (0.29, 1.0)], sides=8)
    rows = [(at(0, 0.08, -0.04), 0.28, 0.28), (at(0, -0.14, 0.03), 0.33, 0.32), (at(0, -0.36, 0.1), 0.3, 0.3)]
    S.loft(bone, leather[1], rows, sides=8)
    H.frustum(bone, leather[0], at(0, -0.38, 0.1), at(0, -0.5, 0.14), (0.35, 0.33), (0.3, 0.28), sides=6)       # aro (original)
    S.hull(bone, leather[0], [at(*q) for q in ((-0.3, -0.12, 0.22), (0.3, -0.12, 0.22), (-0.32, -0.36, 0.32),
                                               (0.32, -0.36, 0.32), (-0.3, -0.42, 0.1), (0.3, -0.42, 0.1),
                                               (-0.26, -0.16, 0.05), (0.26, -0.16, 0.05), (0.0, -0.2, 0.36))])
    for dx in (-spread * 1.2, 0.0, spread * 1.2):
        a, b = Vector(at(dx, -0.28, 0.3)), Vector(at(dx, -0.62, 0.64))
        mid = a.lerp(b, 0.45)
        H.frustum(bone, claw, at(dx, -0.22, 0.24), mid, (0.12, 0.13), (0.085, 0.085), sides=4)       # raiz grossa
        H.frustum(bone, claw, mid, b, (0.085, 0.085), (0.04, 0.04), sides=4)                         # ponta (original)


def arm(s, side, sh, el, wr, tones=BODY, dark="bone_dk"):
    """Braço de gorila: ombro largo sobre o pivô, braço com ventre, cotovelo, antebraço que engrossa até a manopla."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(sh), Vector(el), Vector(wr)
    S.joint(up, tones, sh + Vector((s * 0.02, 0.02, -0.02)), 0.33, 0.33, grow=1.0)
    S.limb(up, tones, sh, el, (0.29, 0.29), (0.21, 0.21), swell=1.12, bend=(s * 0.04, 0, -0.03))
    S.joint(fore, dark, el + Vector((0, 0, -0.02)), 0.22, 0.22, grow=1.08)
    S.limb(fore, tones, el, wr + Vector((0, 0.08, -0.03)), (0.2, 0.2), (0.24, 0.24), swell=1.08)
    gauntlet(fore, wr)


# ---------------------------------------------------------------------------------------------------- pernas
def leg(s, side, hip, knee, ankle, tones=BODY, low=DARK):
    """Perna curta dobrada, nua: coxa grossa, joelho sobre o pivô, canela mais escura."""
    t, sh = f"thigh.{side}", f"shin.{side}"
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    S.joint(t, tones[1], hip, 0.27, 0.27, grow=1.0)
    S.limb(t, tones, hip, knee, (0.27, 0.27), (0.2, 0.2), swell=1.1)
    S.joint(sh, low[1], knee + Z * 0.02, 0.2, 0.2, grow=1.08)
    S.limb(sh, low, knee, ankle, (0.19, 0.2), (0.13, 0.13), swell=1.1, bend=(0, 0, -0.03))
    S.joint(sh, low[1], ankle, 0.13, 0.13, grow=1.12, n=10)


def foot(side, x, z, tone="bone_dk", claw="brown_dk"):
    """Pé descalço comprido (z = o tornozelo): calcanhar, peito do pé largo e três garras."""
    f = f"foot.{side}"
    rows = [((x, 0.13, z - 0.1), 0.11, 0.1, 0.09), ((x, 0.16, z + 0.04), 0.16, 0.13, 0.11), ((x, 0.11, z + 0.26), 0.2, 0.1, 0.08),
            ((x, 0.08, z + 0.46), 0.21, 0.06, 0.05)]
    S.loft(f, tone, rows, sides=8, side=X, front=Y, axis=Z)
    for dx in (-0.13, 0.0, 0.13):
        S.limb(f, claw, (x + dx, 0.08, z + 0.4), (x + dx * 1.15, 0.03, z + 0.7), 0.075, 0.02, sides=4)


def make():
    trunk(TRUNK, TRUNK_BONES)
    for s in (1, -1):
        chain(TRUNK, CHAIN_BACK, s)
        chain(TRUNK, CHAIN_FRONT, s, count=4, width=0.34)
    axis = Vector((0, 0.85, 0.53))
    collar((0, 2.08, 0.19), axis)
    skull((0, 2.31, 0.33), (0, 0.68, 0.73), neck=(0, 2.06, 0.16))
    for s, side in ((1, "L"), (-1, "R")):
        m = lambda p: (s * p[0], p[1], p[2])  # noqa: E731
        leg(s, side, m(HIP), m(KNEE), m(ANK))
        foot(side, s * ANK[0], ANK[2])
        arm(s, side, m(SH), m(EL), m(WR))


def joints():
    out = {"pelvis": (PEL, SPN), "spine": (SPN, NECK), "head": ((0, 1.95, 0.1), (0, 2.3, 0.5))}
    for s, side in ((1, "L"), (-1, "R")):
        m = lambda p: (s * p[0], p[1], p[2])  # noqa: E731
        out[f"arm.{side}"] = (m(SH), m(EL))
        out[f"forearm.{side}"] = (m(EL), m(WR))
        out[f"thigh.{side}"] = (m(HIP), m(KNEE))
        out[f"shin.{side}"] = (m(KNEE), m(ANK))
        out[f"foot.{side}"] = (m(ANK), m(TOE))
    return out


H.build("u008", "biped", PALETTE, make, joints(), flat=True)
