"""Javali-Arame / Razormane (n02U), padrão de geometria v2: a mesma figura do original (javali em pé, bruto de ombros
enormes e barriga creme, couro laranja-ferrugem, juba vinho com leque de espinhos claros, presas creme, faixa dourada na
testa, rabo de tufo em chama, clava escura de dois aros deitada no ombro direito), mesmo esqueleto, pose, paleta e chaves.
É a forma sênior e em pé do n02V (Quillboar, quadrúpede): o mesmo couro ferrugem, a mesma crina vinho com espinhos
claros, focinho claro, presas creme viradas para cima e o rabo com tufo em chama.

    UNIT_SCRIPT=tools/v2/units/n02U.py OUT_ID=n02U-v2 tools/blender/hand_review.sh n02U biped

Tronco em pele única (barriga à frente, ombros largos), cabeça de javali em pele única do crânio ao focinho, presas e
espinhos em lâminas curvas, juba em massa sobre as costas, juntas sobre os pivôs, punhos em casco, clava torneada.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # laranja-ferrugem no lugar do areia; nada de preto chapado
    "skin": 0xC8642A, "skin_dk": 0xA04C1E, "belly": 0xEED2A4, "mane": 0x7A1424, "quill": 0xE2DCCC, "quill_dk": 0x8E6A58, "hoof": 0x3A2A26,
    "leg": 0x7A3E26, "snout": 0xDDA884, "tusk": 0xF6ECCC, "club": 0x3A2620, "band": 0xC6CAD2,
    "gold": 0xF2B41E, "flame": 0xFF7A1E, "ear": 0x8A4A2A,
    "skin_lt": 0xDC7A38, "mane_lt": 0x962030, "club_lt": 0x543A2E, "snout_dk": 0xB88868, "belly_dk": 0xCDAE82,
}
SKIN = ("skin_lt", "skin", "skin_dk")
MANE = ("mane_lt", "mane", "mane")
CLUB = ("club_lt", "club", "club")

SH, EL, WR = (0.6, 1.74, 0.0), (0.72, 1.2, 0.05), (0.62, 0.76, 0.12)
HIP, KNEE, ANKLE = 0.9, 0.46, 0.14
# clava no ombro direito: a mao a frente do ombro, a cabeca para tras e para cima (55 graus)
ELBOW_R, HAND = (-0.8, 1.3, 0.2), Vector((-0.72, 1.72, 0.52))
AIM = Vector((-0.34, 0.8, -0.46))      # clava inclinada para FORA: sai do leque de espinhos

# tronco: (altura, meia largura, meia profundidade a frente, atras); barriga a frente, ombro largo, pescoco recolhido
TRUNK = S.body([(0.66, 0.4, 0.34, 0.34), (0.8, 0.47, 0.42, 0.38), (1.0, 0.52, 0.52, 0.41), (1.22, 0.56, 0.58, 0.43),
                (1.45, 0.58, 0.54, 0.44), (1.7, 0.66, 0.48, 0.46), (1.88, 0.68, 0.44, 0.46), (2.0, 0.5, 0.38, 0.42),
                (2.08, 0.34, 0.3, 0.34)], origin=(0, 0, 0.04))


DIAMOND = [(1, 0), (0, 1), (-1, 0), (0, -1)]      # secao de lamina: gume dos dois lados, quina em cima e embaixo


def blade(bone, base, tip, half, thick, lift, tones):
    """Espinho ou presa em lamina curva: pele unica da raiz a ponta, a raiz num tom e a ponta noutro."""
    a, b = Vector(base), Vector(tip)
    up = Vector(lift)
    secs = [(a, half, thick), (a.lerp(b, 0.28) + up * 0.7, half * 0.94, thick), (a.lerp(b, 0.6) + up, half * 0.7, thick * 0.8), (b, 0.0, 0.0)]
    return S.sweep(bone, tones[1], secs, side=X, outline=DIAMOND, paint=lambda k, i: tones[0] if k == 0 else None)


def head():
    """Cabeca de javali: cranio e focinho numa pele so (o focinho claro), disco do nariz escuro, presas grossas curvas,
    orelhas em ponta, faixa dourada na testa e topete vinho."""
    skull = [((0, 2.08, -0.12), 0.2, 0.2, 0.2), ((0, 2.16, 0.12), 0.37, 0.3, 0.3), ((0, 2.14, 0.42), 0.38, 0.27, 0.33),
             ((0, 2.07, 0.66), 0.29, 0.2, 0.26), ((0, 2.0, 0.9), 0.26, 0.18, 0.21), ((0, 1.96, 1.0), 0.22, 0.15, 0.17)]
    S.sweep("head", SKIN, skull, side=X, sides=8,
            paint=lambda k, i: ("snout" if i < 4 else "snout_dk") if k >= 3 else None)
    S.lathe("head", "hoof", (0, 1.95, 0.98), (0, 1.935, 1.06), [(0.15, 0.0), (0.15, 0.5), (0.11, 1.0)], sides=6)
    # faixa da testa: placa dourada curva, bico no meio, abas descendo nas temporas
    brow = [(0, 2.43, 0.62), (0, 2.34, 0.66), (0, 2.46, 0.44)]
    brow += [(s * x, y, z) for s in (-1, 1) for x, y, z in ((0.3, 2.37, 0.58), (0.3, 2.28, 0.62), (0.42, 2.22, 0.52), (0.43, 2.3, 0.42),
                                                          (0.3, 2.42, 0.42))]
    S.hull("head", "gold", brow)
    # topete vinho: crista em quilha da testa a nuca
    S.loft("head", MANE, [((0, 2.38, 0.4), 0.0, 0.0), ((0, 2.5, 0.22), 0.15, 0.2), ((0, 2.5, -0.02), 0.19, 0.26), ((0, 2.3, -0.3), 0.0, 0.0)],
           sides=4, shape="point")
    for s in (-1, 1):
        tusk = [((s * 0.2, 1.9, 0.72), 0.16, 0.16), ((s * 0.44, 1.9, 0.95), 0.15, 0.15), ((s * 0.53, 2.16, 1.04), 0.11, 0.11),
                ((s * 0.48, 2.46, 1.0), 0.0, 0.0)]
        S.sweep("head", "tusk", tusk, fronts=[(s, 0, -1)] * 4, sides=5)
        # espinho da cabeca (claro) e orelha (couro escuro) em ponta
        blade("head", (s * 0.3, 2.22, 0.14), (s * 0.5, 2.7, -0.02), 0.13, 0.1, (s * 0.06, 0, 0), ("quill_dk", "quill"))
        S.box("head", "hoof", (s * 0.31, 2.2, 0.56), (0.1, 0.11, 0.16), bevel=0.025)                # olho fundo sob a faixa
        S.loft("head", "ear", [((s * 0.3, 2.28, 0.3), 0.07, 0.15), ((s * 0.42, 2.42, 0.28), 0.06, 0.13), ((s * 0.56, 2.56, 0.22), 0.0, 0.0)],
               sides=4, shape="point")


def torso():
    S.loft("pelvis", ("skin_dk", "skin_dk", "leg"), [TRUNK(t) for t in (0.66, 0.8, 1.02)], sides=12, **TRUNK.frame)
    S.loft("spine", ("skin", "skin_dk", "skin_dk"), [TRUNK(t) for t in (0.98, 1.22, 1.45, 1.7, 1.88, 2.0, 2.08)], sides=12, **TRUNK.frame)
    S.plate("spine", "belly", TRUNK, [(-0.24, 1.02), (0.24, 1.02), (0.38, 1.26), (0.36, 1.6), (-0.36, 1.6), (-0.38, 1.26)], lift=0.05)
    # juba vinho: corcova atras da nuca e escudo em ponta sobre as costas
    S.mass("spine", MANE, S.ball((0, 2.06, -0.26), (0.56, 0.26, 0.3), n=16), jitter=0.05, seed=3)
    S.plate("spine", "mane", TRUNK, [(-0.52, 2.0), (0.52, 2.0), (0.42, 1.5), (0.0, 1.06), (-0.42, 1.5)], face=-1, lift=0.12)
    # seis espinhos em lamina larga, raiz escura e ponta clara, abrindo para cima e para tras: 3 nos ombros, 2 e 1 abaixo
    for x, y, z, k in ((-0.42, 2.1, -0.3, 1.0), (0.0, 2.2, -0.36, 1.1), (0.42, 2.1, -0.3, 1.0), (-0.26, 1.66, -0.46, 0.95),
                       (0.26, 1.66, -0.46, 0.95), (0.0, 1.3, -0.46, 0.85)):
        tip = (x * 2.1, y + 0.5 * k, z - 0.66 * k)
        blade("spine", (x, y, z), tip, 0.24 * k, 0.09 * k, (0, 0.12 * k, 0), ("quill_dk", "quill"))
    # cinturao de couro, fivela e tanga em duas abas
    S.belt("pelvis", "club", TRUNK, 0.9, 1.08, lift=0.05)
    p, n = S.on(TRUNK, 0.0, 0.99)
    S.box("pelvis", "band", p + n * 0.05, (0.26, 0.22, 0.1), axes=(X, n.cross(X), n), bevel=0.03)
    for s in (-1, 1):
        S.loft("pelvis", "club", [((s * 0.2, 0.94, 0.44), 0.2, 0.06), ((s * 0.21, 0.74, 0.44), 0.18, 0.06), ((s * 0.22, 0.52, 0.42), 0.1, 0.04)],
               sides=4, shape="rect", axis=Y)
    tail = [((0, 0.95, -0.34), 0.1, 0.1), ((0, 0.85, -0.62), 0.09, 0.09), ((0, 0.55, -0.72), 0.08, 0.08), ((0, 0.36, -0.68), 0.07, 0.07)]
    S.sweep("pelvis", "skin_dk", tail, side=X, sides=5)
    S.loft("pelvis", "flame", [((0, 0.4, -0.68), 0.06, 0.06), ((0, 0.3, -0.67), 0.15, 0.13), ((0, 0.06, -0.6), 0.0, 0.0)],
           sides=4, shape="point", axis=Y)


def legs():
    for s, side in S.SIDES:
        x = s * 0.3
        hip, knee = Vector((s * 0.28, HIP + 0.06, 0)), Vector((x, KNEE, 0.04))
        S.joint(f"thigh.{side}", "skin_dk", hip, 0.33, 0.33, grow=1.0)
        S.limb(f"thigh.{side}", "skin_dk", hip, knee, (0.33, 0.34), (0.25, 0.26), swell=1.08)
        S.joint(f"shin.{side}", "leg", knee, 0.25, 0.25, grow=1.06)
        shin = [((x, KNEE + 0.04, 0.04), 0.24, 0.25), ((x, 0.34, 0.02), 0.21, 0.24, 0.2), ((x, 0.2, -0.02), 0.17, 0.18),
                ((x, 0.1, -0.02), 0.22, 0.22)]
        S.loft(f"shin.{side}", "leg", shin, sides=8, axis=Y)
        hoof = [((x, 0.1, -0.14), 0.16, 0.09, 0.1), ((x, 0.13, 0.04), 0.22, 0.14, 0.13), ((x, 0.1, 0.3), 0.2, 0.11, 0.1),
                ((x, 0.07, 0.46), 0.12, 0.05, 0.07)]
        S.loft(f"foot.{side}", "hoof", hoof, sides=6, side=X, front=Y, axis=Z)


def fist(bone, centre, axis, r=0.26):
    return S.hull(bone, "skin_dk", S.ball(centre, (r, r * 0.9, r * 1.05), n=14, axis=axis), jitter=0.04, seed=7)


def arms():
    for s, side in S.SIDES:
        sh = Vector(S.mirror(SH, s))
        S.joint(f"arm.{side}", SKIN, sh + Vector((-s * 0.05, 0.06, 0)), 0.34, 0.34, grow=1.0)
    # esquerdo: pende e balanca
    sh, el, wr = Vector(SH), Vector(EL), Vector(WR)
    S.limb("arm.L", SKIN, sh, el, 0.3, 0.24, swell=1.12, bend=(0.04, 0, -0.02))
    S.joint("forearm.L", "skin", el, 0.24, 0.24, grow=1.08)
    S.limb("forearm.L", "skin", el, wr, 0.24, 0.26, swell=1.1)
    fist("forearm.L", wr + Vector((0, -0.13, 0.02)), Y)
    # direito: dobrado, o punho a frente do ombro fechado no cabo da clava
    sh, el = Vector(S.mirror(SH, -1)), Vector(ELBOW_R)
    S.limb("arm.R", SKIN, sh, el, 0.3, 0.24, swell=1.12, bend=(-0.04, 0, -0.02))
    S.joint("forearm.R", "skin", el, 0.24, 0.24, grow=1.08)
    S.limb("forearm.R", "skin", el, el.lerp(HAND, 0.85), 0.24, 0.25, swell=1.08)
    fist("forearm.R", HAND, AIM, r=0.25)


def club():
    """Clava: cabo torneado com pomo, cabeca em barril e dois aros de aco. As pontas (pe do cabo e tampo da cabeca)
    sao as do original: a pega e medida nelas."""
    f = "forearm.R"

    def at(d):
        return HAND + AIM * d
    H.frustum(f, "club", at(-0.38), at(-0.2), (0.12, 0.12), (0.15, 0.15), sides=6)
    S.lathe(f, CLUB, at(-0.2), at(0.85), [(0.15, 0.0), (0.11, 0.12), (0.12, 0.7), (0.16, 1.0)], sides=6)
    S.lathe(f, CLUB, at(0.8), at(1.6), [(0.16, 0.0), (0.27, 0.1), (0.33, 0.45), (0.37, 0.8), (0.345, 1.0)], sides=8)
    H.frustum(f, "club", at(1.6), at(1.75), (0.345, 0.345), (0.36, 0.36), sides=8)
    for d, r in ((0.98, 0.31), (1.42, 0.385)):
        S.lathe(f, "band", at(d), at(d + 0.2), [(r - 0.04, 0.0), (r + 0.02, 0.2), (r + 0.03, 0.8), (r - 0.03, 1.0)], sides=8)


def make():
    head()
    torso()
    legs()
    arms()
    club()


def joints():
    out = {"pelvis": ((0, HIP - 0.05, 0), (0, 1.15, 0)), "spine": ((0, 1.15, 0), (0, 1.85, 0.1)),
           "head": ((0, 1.85, 0.2), (0, 2.2, 0.8))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * 0.28, HIP, 0), (s * 0.3, KNEE, 0.04))
        out[f"shin.{side}"] = ((s * 0.3, KNEE, 0.04), (s * 0.3, ANKLE, -0.02))
        out[f"foot.{side}"] = ((s * 0.3, ANKLE, -0.02), (s * 0.3, 0.06, 0.4))
    out["arm.L"], out["forearm.L"] = (SH, EL), (EL, WR)
    out["arm.R"], out["forearm.R"] = ((-SH[0], SH[1], SH[2]), ELBOW_R), (ELBOW_R, tuple(HAND))
    return out


def _warcry_spell(f, first, last, _hit):
    """Grito de guerra (spell): dobra o cotovelo esquerdo erguendo o punho bem alto para o ceu acima do ombro
    (nunca em meio T-pose rigido para o lado) enquanto ergue o focinho e levanta a clava no ombro direito."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-14.0, -10.0, 0.0),
        "head": sc(-18.0, 6.0, 0.0),
        "arm.L": sc(-146.0, -12.0, 22.0),
        "forearm.L": sc(-20.0, -10.0, -8.0),
        "arm.R": sc(12.0, 8.0, -14.0),
        "forearm.R": sc(10.0, 0.0, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_warcry_spell, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


H.build("n02U", "biped", PALETTE, make, joints(), hand="R:0.6,-0.82,1.43", own_arm=True, faced=True, keyed=animate)
