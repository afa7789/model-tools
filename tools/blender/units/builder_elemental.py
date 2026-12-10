"""Elemental Golem Builder (builder_elemental, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_elemental.py OUT_ID=builder_elemental-v2 tools/blender/hand_review.sh builder_elemental biped

O mesmo golem do original (tools/blender/units/builder_elemental.py): atarracado, barriga de barro terracota em bola,
cabeca de pedregulho claro, a fenda de brasa em cruz no peito que sobe por cima da cabeca e dos ombros, ombros de
pedra, pes escuros, a picareta de aco claro na mao direita (x -) a frente do peito e a laje de pedra deitada no ombro
esquerdo (x +), que o braco esquerdo segura por baixo (laje e braco presos a coluna). Esqueleto, constantes de pose e
a chamada H.build (com a palavra `hand=`, que fixa a pega) sao os do original.

Linguagem dos elementais v2 (h034, h03V): cada pedra e o casco de pontos desenhados, cortado por planos em faces de
pedreira e tonalizado por faceta; a barriga e uma pele unica; uma massa sobre cada pivo.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # barro terracota, cabeça e laje em pedra clara (topo claro), pés escuros, brasa laranja, aço claro
    "clay": 0xB07A5E, "clay_dk": 0x8A5A44, "clay_leg": 0x74493A, "stone": 0xCFC4AC, "stone_dk": 0x8A8070,
    "foot": 0x45342C, "slab": 0xBDB198, "glow": 0xFF8A14, "wood": 0x6B4A32, "pick": 0xA4B0BC, "pick_dk": 0x7C8894,
    # v2: tons de faceta das mesmas massas
    "clay_lt": 0xC48C6C, "leg_dk": 0x5E3A2E, "stone_lt": 0xE2D8C2, "stone_md": 0xA89E8A, "slab_lt": 0xD6CBB2,
    "slab_dk": 0x978C78, "foot_lt": 0x5A463C, "glow_hi": 0xFFB030, "wood_dk": 0x553A28, "pick_lt": 0xC2CDD6,
}
CLAY = ("clay_lt", "clay", "clay_dk")
ARM = ("clay", "clay", "clay_dk")
LEG = ("clay_leg", "clay_leg", "leg_dk")
STONE = ("stone_lt", "stone", "stone_md")
DARK = ("stone_md", "stone_dk", "stone_dk")
SLAB = ("slab_lt", "slab", "slab_dk")
FOOT = ("foot_lt", "foot", "foot")
STEEL = ("pick_lt", "pick", "pick_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.58, 0.36, 0.14, 0.3, 0.4
WAIST, NECK, TOP = 0.8, 1.5, 2.02
EL_R, WR_R = (-0.76, 1.02, 0.08), (-0.68, 0.86, 0.44)
GRIP, PICK = (-0.68, 0.8, 0.3), (-0.46, 1.42, 0.9)      # cabo: do punho direito para a frente e para cima

# a barriga: bola de barro, mais cheia à frente, que fecha para o pescoço (altura, meia largura, frente, costas)
BELLY = S.body([(0.46, 0.24, 0.22), (0.6, 0.41, 0.37, 0.35), (0.8, 0.53, 0.47, 0.42), (1.0, 0.59, 0.51, 0.46),
                (1.22, 0.58, 0.49, 0.45), (1.4, 0.46, 0.39, 0.38), (1.54, 0.26, 0.24)])
BELT = 0.97         # altura da fenda horizontal


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def rock(bone, tones, points, jitter=0.05, seed=0, cuts=()):
    """A quarried block: the hull of the points, sliced by the planes in cuts = [(point, normal)], toned by facet."""
    piece = S.hull(bone, tones[1], points, jitter=jitter, seed=seed)
    for point, normal in cuts:
        S.cut(piece, point, normal)
    return S.tritone(piece, tones)


def knob(bone, tones, centre, r, axis, sides=6):
    """A joint stone on a pivot: a faceted barrel across `axis` (the limb's line), wider at its middle; clean facets
    where a ball of few points came out as a crown of spikes."""
    c, d = Vector(centre), Vector(axis).normalized()
    pts = S.ring_points([(c - d * r * 0.8, r * 0.72), (c - d * r * 0.25, r), (c + d * r * 0.3, r), (c + d * r * 0.8, r * 0.7)],
                        sides=sides, axis=d)
    return rock(bone, tones, pts, jitter=0.0)


def head():
    """Pedregulho claro sobre o corpo (queixo estreito, testa cortada em face de pedreira), pescoço de pedra escura
    sobre o pivô e a fenda de brasa por cima, da testa à nuca."""
    c = Vector((0, 1.72, 0.1))
    rock("head", STONE, S.ball(c, (0.33, 0.27, 0.32), n=18), jitter=0.05, seed=4,
         cuts=[(c + Vector((0.2, 0.1, 0.24)), (0.5, 0.25, 1)), (c + Vector((-0.24, 0.12, 0.1)), (-1, 0.5, 0.35)),
               (c + Vector((0, -0.22, 0)), (0, -1, 0.1))])
    rock("head", DARK, S.ring_points([((0, 1.4, 0.06), 0.2, 0.2), ((0, 1.48, 0.07), 0.25, 0.24), ((0, 1.56, 0.08), 0.2, 0.2)], sides=8, axis=Y), jitter=0.0)
    S.sweep("head", "glow", [((0, 1.6, 0.4), 0.1, 0.07), ((0, 1.76, 0.4), 0.14, 0.07), ((0, 1.93, 0.3), 0.14, 0.07),
                             ((0, 1.99, 0.1), 0.14, 0.06), ((0, 1.92, -0.12), 0.14, 0.07), ((0, 1.7, -0.2), 0.11, 0.07)],
            side=X, sides=4)


def crack(path, side, w, d=0.065):
    """Fenda de brasa deitada na barriga: uma pele que segue os pontos da superfície, meio afundada."""
    secs = []
    for i, (x, t) in enumerate(path):
        p, n = S.on(BELLY, x, t)
        k = 0.6 if i in (0, len(path) - 1) else 1.0
        secs.append((p - n * 0.02, w * k, d))
    S.sweep("spine", "glow", secs, side=side, sides=4)


def torso():
    """Barriga de barro em pele única (topo claro, baixo escuro pela faceta), a rachadura de brasa em cruz com a
    estrela clara no cruzamento, e os ombros de pedra com a brasa por cima."""
    S.loft("spine", CLAY, [BELLY(t) for t in (0.46, 0.6, 0.8, 1.0, 1.22, 1.4, 1.54)], sides=8, **BELLY.frame)
    crack([(0, t) for t in (0.6, 0.78, 0.97, 1.16, 1.34, 1.48)], X, 0.12)
    crack([(x, BELT) for x in (-0.55, -0.42, -0.22, 0.0, 0.22, 0.42, 0.55)], Y, 0.1)
    p, n = S.on(BELLY, 0, BELT)
    S.hull("spine", "glow_hi", [p + n * 0.075, p - n * 0.1, *(S.on(BELLY, x, BELT + t)[0] + n * 0.03
                                                           for x, t in ((0.23, 0), (-0.23, 0), (0, 0.27), (0, -0.27)))])
    for s in (-1, 1):       # pedregulho do ombro: abre para fora, topo cortado que desce para fora
        c = Vector((s * 0.63, 1.36, 0.0))
        rock("spine", STONE if s < 0 else ("stone", "stone", "stone_md"), S.ball(c, (0.3, 0.27, 0.31), n=16), jitter=0.06,
             seed=9 if s > 0 else 14,
             cuts=[(c + Vector((s * 0.2, 0.14, 0)), (s * 0.8, 1, 0.15)), (c + Vector((0, 0, 0.26)), (s * 0.2, 0.2, 1)),
                   (c + Vector((s * 0.02, -0.2, 0)), (s * 0.2, -1, 0))])
        rock("spine", ("glow_hi", "glow", "glow"), S.ring_points([((s * 0.52, 1.52, 0.0), 0.18, 0.19), ((s * 0.5, 1.62, 0.0), 0.16, 0.17), ((s * 0.48, 1.69, 0.0), 0.07, 0.08)], sides=6, axis=Y), jitter=0.0)


def legs():
    """Coxa de barro escuro que afina para o joelho, canela curta que abre no tornozelo, pé em laje escura (a sola
    desce a -0,16 como a do original: a caixa de descanso, que dá a escala no jogo, fica igual)."""
    for s, side in S.SIDES:
        kx = s * KNEE_X
        hip, knee = Vector((s * LEG_X, HIP + 0.08, 0)), Vector((kx, KNEE, 0.0))
        S.limb(f"thigh.{side}", LEG, hip, knee, (0.3, 0.28), (0.23, 0.23), sides=6)
        knob(f"shin.{side}", ("clay_leg", "clay_leg", "clay_leg"), knee, 0.26, Y)
        S.loft(f"shin.{side}", LEG, [((kx, KNEE, 0), 0.22, 0.22), ((kx, 0.22, 0), 0.21, 0.21), ((kx, 0.08, 0), 0.26, 0.26)],
               sides=6, axis=Y)
        pts = []
        for o in (-1, 1):
            k = 1.0 if o == s else 0.85
            pts += [(kx + o * 0.3 * k, -0.16, -0.22), (kx + o * 0.27 * k, 0.15, -0.2), (kx + o * 0.31 * k, -0.16, 0.12),
                    (kx + o * 0.27 * k, 0.18, 0.06), (kx + o * 0.27 * k, -0.16, 0.4), (kx + o * 0.2 * k, 0.04, 0.4)]
        rock(f"foot.{side}", FOOT, pts, jitter=0.0)


def pick_arm():
    """Direito (x -): braço grosso, cotovelo de pedra sobre o pivô, punho de pedra clara fechado no cabo; a picareta
    vai à frente do peito, o bico longo e curvo para dentro, a ponta curta para fora: um arco em T sobre o cabo."""
    sh = (-0.56, 1.4, 0.0)
    S.limb("arm.R", ARM, sh, EL_R, 0.23, 0.19, swell=1.08, sides=7)
    knob("forearm.R", DARK, EL_R, 0.24, Vector(WR_R) - Vector(sh) + X * 0.4)
    S.limb("forearm.R", ARM, EL_R, lerp(EL_R, WR_R, 0.85), 0.19, 0.21, sides=7)
    rock("forearm.R", STONE, S.ball(lerp(EL_R, WR_R, 1.12), (0.24, 0.23, 0.25), n=20), jitter=0.03, seed=8)       # punho claro no cabo
    butt = lerp(GRIP, PICK, -0.25)
    S.lathe("forearm.R", ("wood", "wood", "wood_dk"), butt, PICK, [(0.1, 0.0), (0.13, 0.06), (0.12, 0.4), (0.13, 0.8), (0.12, 1.0)], sides=6)
    x, y, z = PICK
    run = (Vector(PICK) - Vector(GRIP)).normalized()
    # olho grosso no cabo
    S.lathe("forearm.R", "pick_dk", Vector(PICK) - run * 0.16, Vector(PICK) + run * 0.14, [(0.17, 0.0), (0.22, 0.2), (0.22, 0.8), (0.16, 1.0)], sides=6)
    # cabeça em pele única, seção quadrada: ponta curta, corpo grosso no olho, bico que curva para baixo e afina em ponta
    S.sweep("forearm.R", STEEL, [((x - 0.5, y - 0.12, z + 0.02), 0.07, 0.08), ((x - 0.34, y + 0.02, z + 0.02), 0.15, 0.17),
                                 ((x - 0.14, y + 0.08, z + 0.02), 0.2, 0.23), ((x + 0.12, y + 0.09, z + 0.02), 0.2, 0.23),
                                 ((x + 0.36, y + 0.04, z + 0.02), 0.17, 0.2), ((x + 0.6, y - 0.1, z + 0.0), 0.13, 0.15),
                                 ((x + 0.79, y - 0.37, z - 0.04), 0.0, 0.0)],
            side=Z, sides=4)


def slab_arm():
    """Esquerdo (x +): laje de pedreira deitada no ombro, sobrando para trás, ponta quebrada; o braço dobrado a segura
    por baixo (tudo na coluna)."""
    sh, el, wr = (0.56, 1.4, 0.0), (0.86, 1.16, 0.14), (0.84, 1.42, 0.2)
    S.limb("spine", ARM, sh, el, 0.2, 0.2, sides=7)
    knob("spine", DARK, el, 0.25, (1, -0.6, 0.3))
    S.limb("spine", ARM, el, wr, 0.2, 0.18, sides=7)
    rock("spine", ("clay", "clay_dk", "clay_dk"), S.ring_points([((0.84, 1.4, 0.2), 0.19, 0.19), ((0.83, 1.5, 0.2), 0.23, 0.23), ((0.82, 1.58, 0.2), 0.2, 0.2)], sides=7, axis=Y), jitter=0.0)   # a mão sob a laje
    a, b = Vector((0.74, 1.6, 0.34)), Vector((0.76, 2.08, -0.6))
    pts = S.ring_points([(a, 0.2, 0.1), (a.lerp(b, 0.16), 0.32, 0.13), (a.lerp(b, 0.78), 0.3, 0.13), (b, 0.12, 0.08)], sides=6)
    rock("spine", SLAB, pts, jitter=0.02, seed=12, cuts=[(a.lerp(b, 0.9) + X * 0.2, (0.9, 0.3, -0.6))])


def make():
    head()
    torso()
    legs()
    pick_arm()
    slab_arm()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.08), (0, TOP, 0.08)),
           "arm.L": ((0.55, 1.4, 0), (0.55, 1.05, 0)), "forearm.L": ((0.72, 1.06, 0.06), (0.72, 0.6, 0.06)),
           "arm.R": ((-0.55, 1.4, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.4))
    return out


H.build("builder_elemental", "biped", PALETTE, make, joints(), hand="R:-0.22,0.62,0.6")     # o cabo aponta (a medida pegava a cabeça de lado)
