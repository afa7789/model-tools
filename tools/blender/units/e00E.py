"""Gêmeos (e00E), padrão de geometria v2: a mesma figura única do original (a criança magra de máscara sorridente
abraçada ao livro-razão; a segunda figura da prancha é a unidade n02K), mesmo esqueleto, pose, paleta e chaves.

    UNIT_SCRIPT=tools/v2/units/e00E.py OUT_ID=e00E-v2 tools/blender/hand_review.sh e00E biped

Tronco e capuz em pele única com seções desenhadas, mantelete de ombro caído com bico na frente, máscara em casca
abaulada encaixada no capuz, sorriso e olhos em perfil (crescentes), juntas sobre os pivôs, sapato em cunha, livro
de blocos chanfrados com cinta âmbar.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # terno PRETO (carvão, nunca 0x000000); livro-razão creme; cinta âmbar = acento
    "suit": 0x1F1B1D, "suit_dk": 0x151214, "suit_lt": 0x2C2629, "suit_hi": 0x423A3F, "mask": 0xEDE3CF,
    "red": 0xB5202C, "brow": 0x2A2020, "book": 0xF4E8C8, "page": 0xD8CCAE, "spine": 0x151214, "halo": 0xFFB21E, "sole": 0x100E0F,
}
SUIT = ("suit_lt", "suit", "suit_dk")
CAPE = ("suit_hi", "suit_lt", "suit")

# criança alta e fina dentro da mesma altura (TOP 2,72): pernas 1,15x (quadril 0,86 -> 0,99), tronco mais curto
HIP, KNEE, ANKLE = 0.99, 0.55, 0.1
WAIST, NECK, TOP = 1.3, 1.84, 2.72
SH_X, SH_Y = 0.4, 1.74
LEG_X = 0.15
# pose do papel (stealth: os dois braços parados): o livro-razão abraçado no meio do peito, as duas mãos por baixo.
# Playtest alpha-19: livro 60% menor (0,4x: 0,39 m), as mãos chegam junto dele
BOOK = 0.4
BOOK_LO, BOOK_HI = ((0.0, 1.38 - 0.42 * BOOK, 0.675 + 0.245 * BOOK), (0.0, 1.38 + 0.42 * BOOK, 0.675 - 0.245 * BOOK))
ELBOW = {"L": (0.52, 1.3, 0.16), "R": (-0.52, 1.3, 0.16)}
WRIST = {"L": (0.27, 1.16, 0.66), "R": (-0.27, 1.16, 0.66)}

TRUNK = S.body([(0.86, 0.17, 0.15, 0.15), (0.94, 0.25, 0.2, 0.2), (1.08, 0.285, 0.225, 0.23), (1.3, 0.245, 0.2, 0.185),
                (1.56, 0.33, 0.255, 0.215), (1.74, 0.38, 0.25, 0.23), (1.86, 0.26, 0.2, 0.2), (1.95, 0.15, 0.15, 0.15)])
# contorno unitário do mantelete: bico na frente (v = 1), costas largas
BIB = [(1, 0), (0.86, 0.5), (0.5, 0.8), (0, 1.12), (-0.5, 0.8), (-0.86, 0.5), (-1, 0), (-0.8, -0.62), (-0.3, -0.98), (0.3, -0.98),
       (0.8, -0.62)]
# máscara (metros, em volta do centro): queixo fino, maçãs largas, testa alta
MASK = [(0, -0.34), (0.15, -0.3), (0.27, -0.15), (0.315, 0.05), (0.27, 0.23), (0.14, 0.33), (0, 0.355), (-0.14, 0.33),
        (-0.27, 0.23), (-0.315, 0.05), (-0.27, -0.15), (-0.15, -0.3)]
FACE_Y = 2.2
SMILE = [(-0.235, 0.02), (-0.12, -0.065), (0, -0.085), (0.12, -0.065), (0.235, 0.02), (0.17, -0.12), (0.08, -0.185), (0, -0.2),
         (-0.08, -0.185), (-0.17, -0.12)]
EYE = [(-0.105, -0.025), (-0.065, 0.05), (0, 0.08), (0.065, 0.05), (0.105, -0.025), (0.05, -0.02), (0, 0.005), (-0.05, -0.02)]


def head():
    # capuz: recua na altura do rosto (a máscara é a frente da cabeça, visível de perfil e de cima), bico caído atrás
    hood = [((0, 1.8, 0.0), 0.17, 0.17, 0.17), ((0, 1.92, -0.02), 0.27, 0.22, 0.26), ((0, 2.06, -0.04), 0.345, 0.22, 0.32),
            ((0, 2.26, -0.06), 0.39, 0.22, 0.36), ((0, 2.4, -0.09), 0.36, 0.22, 0.34), ((0, 2.5, -0.14), 0.25, 0.18, 0.26),
            ((0, 2.56, -0.22), 0.08, 0.07, 0.1)]
    S.loft("head", CAPE, hood, sides=10, axis=Y)
    # aba do capuz: moldura mais clara atrás da máscara
    S.loft("head", "suit_lt", [((0, FACE_Y + 0.01, z), [(a * k, b * k) for a, b in MASK]) for z, k in ((0.0, 1.06), (0.14, 1.12), (0.19, 1.05))],
           axis=Z)
    S.loft("head", "mask", [((0, FACE_Y, z), [(a * k, b * k) for a, b in MASK]) for z, k in ((0.1, 0.96), (0.3, 1.0), (0.37, 0.88), (0.4, 0.62))],
           axis=Z)
    S.profile("head", "red", SMILE, 0.1, origin=(0, FACE_Y - 0.03, 0.375), u=X, v=Y)
    for s in (-1, 1):
        S.profile("head", "brow", EYE, 0.1, origin=(s * 0.14, FACE_Y + 0.11, 0.37), u=X, v=Y)


def torso():
    S.loft("pelvis", "suit", [TRUNK(t) for t in (0.86, 0.94, 1.08, 1.3, 1.34)], sides=10, **TRUNK.frame)
    S.loft("spine", SUIT, [TRUNK(t) for t in (1.27, 1.3, 1.56, 1.74, 1.86, 1.95)], sides=10, **TRUNK.frame)
    # mantelete curto: ombro caído, bico na frente
    cape = [((0, 1.47, -0.02), 0.5, 0.29, 0.32), ((0, 1.52, -0.02), 0.56, 0.35, 0.37), ((0, 1.68, -0.02), 0.5, 0.31, 0.33),
            ((0, 1.82, -0.02), 0.4, 0.26, 0.28), ((0, 1.93, -0.02), 0.27, 0.2, 0.22), ((0, 1.99, -0.02), 0.17, 0.16, 0.17)]
    S.loft("spine", CAPE, cape, axis=Y, outline=BIB)


def leg(s, side):
    x0 = s * LEG_X
    hip, knee, ankle = Vector((x0, HIP, 0)), Vector((x0, KNEE, 0)), Vector((x0, ANKLE, 0))
    S.joint(f"thigh.{side}", "suit", hip + Vector((0, 0.02, 0)), 0.16, 0.17, grow=1.0)
    S.limb(f"thigh.{side}", "suit", hip, knee, (0.16, 0.17), (0.125, 0.135), swell=1.06, bend=(0, 0, 0.02))
    S.joint(f"shin.{side}", "suit", knee + Vector((0, 0, 0.02)), 0.125, 0.135, grow=1.08)
    S.limb(f"shin.{side}", "suit", knee, ankle, (0.12, 0.13), (0.1, 0.105), swell=1.1, bend=(0, 0, -0.025))
    S.joint(f"foot.{side}", "suit_lt", ankle + Vector((0, 0.04, 0)), 0.125, 0.125, axis=Y, squash=0.55)      # boca do sapato
    shoe = [((x0, 0.1, -0.15), 0.08, 0.05, 0.06), ((x0, 0.1, -0.08), 0.125, 0.1, 0.075), ((x0, 0.1, 0.08), 0.14, 0.085, 0.075),
            ((x0, 0.09, 0.26), 0.135, 0.04, 0.065), ((x0, 0.07, 0.38), 0.085, 0.01, 0.045)]
    S.loft(f"foot.{side}", "suit_dk", shoe, sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "sole", [((x0, 0.02, z), w, 0.02) for z, w in ((-0.17, 0.08), (-0.1, 0.135), (0.26, 0.145), (0.4, 0.09))],
           shape="rect", side=X, front=Y, axis=Z)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y + 0.02, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up, "suit", sh, 0.125, 0.125, grow=1.0)
    S.limb(up, "suit", sh, elbow, 0.13, 0.115, swell=1.04)
    S.joint(fore, "suit", elbow, 0.12, 0.125, grow=1.12)
    S.limb(fore, "suit", elbow, wrist, 0.125, 0.105, swell=1.08)
    run = (wrist - elbow).normalized()
    S.joint(fore, "suit_lt", wrist - run * 0.05, 0.115, 0.115, grow=1.12, axis=run, squash=0.45)        # punho
    palm = wrist + Vector((-s * 0.05, -0.015, 0.075))                                                   # luva por baixo do livro
    S.hull(fore, "suit_dk", S.ball(palm, (0.115, 0.075, 0.13), n=12, axis=Y))


def book():
    """Livro-razão creme (0,4x do antigo), à frente do peito e deitado 30 graus (a capa olha para cima e para a frente):
    miolo recuado entre duas capas chanfradas, lombada escura embaixo e cinta âmbar em volta; preso ao antebraço
    esquerdo."""
    lo, hi = Vector(BOOK_LO), Vector(BOOK_HI)
    along, up = (hi - lo).normalized(), Vector((0, 0.5, 0.866))
    mid, length = lo.lerp(hi, 0.5), (hi - lo).length
    axes = (X, along, up)
    S.box("forearm.L", "page", mid + along * 0.015, (0.36, length - 0.02, 0.13), bevel=0.01, axes=axes)
    for k in (-1, 1):
        S.box("forearm.L", "book", mid + up * (0.078 * k), (0.42, length + 0.03, 0.04), bevel=0.012, axes=axes)
    S.box("forearm.L", "spine", lo + along * 0.005, (0.43, 0.06, 0.205), bevel=0.015, axes=axes)
    S.box("forearm.L", "halo", mid + along * 0.03, (0.445, 0.1, 0.225), bevel=0.012, axes=axes)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    book()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.05, 0.4))
    return out


def _zap(f, first, last, hit):
    """Feitico de raio com a mao direita livre (o livro-razao segue abracado na esquerda): recolhe a mao direita a
    frente e um pouco para fora do peito (nunca atras do ombro/costas) e dispara num empurrao franco para a frente-fora."""
    hit = hit or first + round((last - first) * 0.42)
    t = f - hit
    tracks = {
        "spine": [(-10, (0, 0, 0)), (-5, (-8, -14, 0)), (-2, (-10, -16, 0)), (0, (12, 18, 0)), (4, (10, 14, 0)), (10, (0, 0, 0))],
        "head": [(-10, (0, 0, 0)), (-5, (4, 12, 0)), (-2, (6, 14, 0)), (0, (-6, -14, 0)), (4, (-4, -10, 0)), (10, (0, 0, 0))],
        "arm.R": [(-10, (0, 0, 0)), (-5, (-26, -16, -24)), (-2, (-30, -18, -28)), (0, (-88, 12, -26)), (4, (-84, 10, -24)), (10, (0, 0, 0))],
        "forearm.R": [(-10, (0, 0, 0)), (-5, (-44, 10, -12)), (-2, (-48, 12, -14)), (0, (24, -10, -8)), (4, (20, -8, -6)), (10, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def animate(arm):
    K.overlay(arm, {"attack": (_zap, ("spine", "head", "arm.R", "forearm.R"))})


H.build("e00E", "biped", PALETTE, make, joints(), hand="L:still;R:-", keyed=animate)
