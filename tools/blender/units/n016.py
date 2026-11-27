"""Magnataur (n016), centaur family: measured on artifacts/model-sheets/refs/n016/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n016.py -- <out.glb>

Scale off the profile panel: 210 px per metre, ground y=0, head top at 3.0. A white goat body (back at 1.8) with
an anvil on it, a hunched blue walrus-faced torso, long ivory tusks, a war hammer in the right hand.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: juba creme (a peça mais clara, no topo), corpo cinza-gelo (nada de branco puro:
    # some no gelo), braços e cabeça em pelo cinza-ardósia (o azul vivo sumia no disco azul), carvão no lugar do preto
    "fur": 0xB4BAC6, "fur_lt": 0x8E98A8, "blue": 0x5A6474, "blue_dk": 0x464E5E, "steel": 0x7C8492,
    "steel_dk": 0x45464E, "ivory": 0xF6EED2, "black": 0x35323C, "gold": 0xB08A2E, "orange": 0xFF9A14,
    "belt": 0x3A3842, "muzzle": 0x8FA0B0, "wood": 0x5C4434, "mane": 0xEAD9AC,
}
ARM_X, SH_Z = 0.92, 0.9
# hip, knee, hoof (x, y, z) of the +x leg of each leg pair; the legs stand vertical on the bones
FRONT = ((0.42, 1.35, 0.9), (0.42, 0.75, 0.9), (0.42, 0.08, 0.9))
HIND = ((0.42, 1.4, -0.72), (0.42, 0.75, -0.72), (0.42, 0.08, -0.72))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))


def trunk():
    H.frustum("spine.1", "fur", (0, 1.3, -1.0), (0, 1.4, -0.4), (0.4, 0.32), (0.56, 0.4))
    H.frustum("spine.1", "fur", (0, 1.4, -0.4), (0, 1.42, 0.0), (0.56, 0.4), (0.58, 0.4))
    H.frustum("spine.2", "fur", (0, 1.42, 0.0), (0, 1.4, 0.55), (0.58, 0.4), (0.55, 0.4))
    H.frustum("spine.2", "fur", (0, 1.4, 0.55), (0, 1.35, 1.1), (0.55, 0.4), (0.48, 0.36))
    H.frustum("spine.1", "fur_lt", (0, 1.08, -0.8), (0, 1.08, 0.0), (0.46, 0.1), (0.5, 0.1), sides=4)
    H.frustum("spine.2", "fur_lt", (0, 1.08, 0.0), (0, 1.08, 0.9), (0.5, 0.1), (0.44, 0.1), sides=4)
    H.chain(["tail.1", "tail.2"], "fur", [(0, 1.45, -1.0), (0, 1.3, -1.25), (0, 1.0, -1.42)],
            [(0.12, 0.12), (0.1, 0.1), (0.02, 0.02)], sides=6)
    H.frustum("tail.2", "fur_lt", (0, 1.15, -1.3), (0, 0.95, -1.45), (0.1, 0.07), (0.02, 0.02), sides=4)


def anvil():
    H.frustum("spine.1", "steel_dk", (0, 1.76, -0.2), (0, 1.9, -0.2), (0.32, 0.26), (0.2, 0.14))
    H.frustum("spine.1", "steel", (0, 1.9, -0.2), (0, 2.0, -0.2), (0.2, 0.14), (0.2, 0.16))
    H.frustum("spine.1", "steel", (0, 2.0, -0.2), (0, 2.16, -0.2), (0.3, 0.3), (0.4, 0.44))
    H.frustum("spine.1", "steel_dk", (0, 2.08, 0.2), (0, 2.1, 0.5), (0.2, 0.12), (0.06, 0.05), sides=4)


def torso():
    H.frustum("spine.3", "fur", (0, 1.5, 0.85), (0, 2.0, 0.95), (0.5, 0.42), (0.6, 0.42))
    H.frustum("spine.3", "fur", (0, 2.0, 0.95), (0, 2.5, 1.02), (0.6, 0.42), (0.52, 0.38))
    H.frustum("spine.3", "belt", (0, 1.6, 0.85), (0, 1.74, 0.9), (0.55, 0.46), (0.56, 0.46))
    H.frustum("spine.3", "orange", (0, 1.8, 1.38), (0, 2.0, 1.38), (0.06, 0.03), (0.11, 0.03), sides=4)          # placa em cunha
    mane()


def mane():
    """Juba creme desgrenhada: gola larga sobre os ombros, corcova, e mechas em cunha para os lados e para trás."""
    # rodada 2: a juba cobria a cabeca na camera de partida. 0,65x, mais baixa e ATRAS da cabeca (gola nos ombros e
    # nuca), sem as mechas sobre a cabeca: a cabeca de carvao com as presas fica sozinha a frente
    H.frustum("spine.3", "mane", (0, 2.1, 0.5), (0, 2.56, 0.62), (0.7, 0.4), (0.46, 0.32))
    H.frustum("spine.3", "mane", (0, 2.5, 0.5), (0, 2.78, 0.56), (0.42, 0.28), (0.22, 0.16))
    H.frustum("spine.3", "mane", (0, 2.5, 0.35), (0, 2.1, -0.15), (0.26, 0.22), (0.05, 0.04), sides=4)
    for s in (-1, 1):
        H.frustum("spine.3", "mane", (s * 0.55, 2.42, 0.45), (s * 0.95, 2.08, 0.36), (0.22, 0.22), (0.05, 0.05), sides=4)


def head():
    H.frustum("head", "black", (0, 2.62, 0.95), (0, 2.62, 1.45), (0.36, 0.36), (0.4, 0.36))       # cabeca 1,2x
    H.frustum("head", "black", (0, 2.58, 1.45), (0, 2.48, 1.76), (0.36, 0.32), (0.28, 0.24))
    H.frustum("head", "muzzle", (0, 2.44, 1.62), (0, 2.34, 1.8), (0.22, 0.15), (0.2, 0.14))
    for s in (-1, 1):
        H.frustum("head", "orange", (s * 0.16, 2.74, 1.48), (s * 0.16, 2.7, 1.64), (0.1, 0.06), (0.09, 0.05), sides=4)
        H.chain("head", "ivory", [(s * 0.22, 2.4, 1.66), (s * 0.42, 2.0, 1.84), (s * 0.54, 1.6, 1.93), (s * 0.5, 1.3, 1.9)],
                [(0.17, 0.17), (0.17, 0.17), (0.14, 0.14), (0.05, 0.05)], sides=6)      # presas grossas, abertas para fora


def arm(s, side):
    x, a, f = s * ARM_X, f"arm.{side}", f"forearm.{side}"
    H.frustum(a, "mane", (s * 0.4, 2.7, SH_Z + 0.05), (x, 2.42, SH_Z), (0.3, 0.32), (0.37, 0.37), sides=8)
    P.limb(a, "blue", (x, 2.5, SH_Z), (x, 1.76, SH_Z), (0.33, 0.34), (0.25, 0.26), sides=8)                       # braço grosso que afina
    P.cap(f, "blue_dk", (x, 1.75, SH_Z), 0.25, front=(0, 0, -1))                                              # cotovelo
    P.limb(f, "blue", (x, 1.78, SH_Z + 0.02), (x, 1.2, SH_Z + 0.06), (0.25, 0.26), (0.24, 0.24), sides=8, swell=1.24, at=0.3)
    H.frustum(f, "belt", (x, 1.36, SH_Z + 0.05), (x, 1.16, SH_Z + 0.06), (0.27, 0.27), (0.3, 0.29), sides=8)      # braçal
    if side == "L":         # punho livre: nós largos e polegar
        H.chain(f, "blue_dk", [(x, 1.18, SH_Z + 0.06), (x, 1.02, SH_Z + 0.1), (x, 0.86, SH_Z + 0.12)],
                [(0.24, 0.22), (0.32, 0.28), (0.24, 0.18)], sides=6)
        H.frustum(f, "blue_dk", (x - 0.26, 1.14, SH_Z + 0.12), (x - 0.3, 0.94, SH_Z + 0.24), (0.1, 0.1), (0.06, 0.06), sides=4)
    else:                   # punho fechado no cabo do martelo
        P.fist(f, "blue_dk", GRIP, AIM, 0.27, knuckles=(-1, 0, 0))


# playtest alpha-19: o martelo deitado no ombro com a cabeça para trás lia "segurando o martelo ao contrário" (na
# partida a cabeça ficava sempre atrás do corpo). Ele vem à frente do ombro direito, atravessado no plano do golpe com
# a face de bater (aço escuro) virada para a frente: o chop desce a face no alvo. O cabo sobe 30 graus para a frente
# (eram 45: a cabeça do martelo ficava na altura do rosto e, de lado, sumia dentro da cabeça e das presas em todo
# quadro do idle e na volta de cada golpe); agora ela fica à frente do focinho, abaixo dele
GRIP, AIM, ACROSS = (-ARM_X, 1.0, SH_Z + 0.08), (-0.08, 0.5, 0.86), (0.0, -0.86, 0.5)


def hammer():
    """Martelo-bigorna grosso na mão direita: cabo em pé à frente do ombro, cabeça grande atravessada no alto."""
    def at(t, up=0.0):
        return tuple(g + d * t + n * up for g, d, n in zip(GRIP, AIM, ACROSS))

    H.frustum("forearm.R", "wood", at(-0.4), at(1.2), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "steel", at(1.25, -0.46), at(1.25, 0.46), (0.3, 0.3), (0.32, 0.32), sides=4)
    H.frustum("forearm.R", "steel_dk", at(1.25, 0.44), at(1.25, 0.56), (0.36, 0.36), (0.36, 0.36), sides=4)
    H.frustum("forearm.R", "steel_dk", at(-0.4), at(-0.56), (0.14, 0.14), (0.14, 0.14), sides=6)


def leg(s, geo, n):
    hip, knee, hoof = ((s * p[0], p[1], p[2]) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    back = geo is HIND
    top = (hip[0], hip[1] + 0.12, hip[2] + (0.08 if back else -0.05))
    # leva seq: na partida era uma mancha cinza. Pernas em ardosia escura (separam do corpo claro) e cabeca em carvao
    # com presas 1,4x: tres blocos de valor (juba creme, corpo cinza-gelo, pernas e cabeca escuras)
    H.frustum(up, "blue_dk", (knee[0], knee[1] + 0.05, knee[2]), top, (0.19, 0.22), (0.3, 0.34), sides=6)
    H.frustum(lo, "blue_dk", (knee[0], 0.55, knee[2]), (knee[0], knee[1] + 0.05, knee[2]), (0.17, 0.19), (0.19, 0.22), sides=6)
    H.frustum(lo, "black", (hoof[0], 0.17, hoof[2]), (knee[0], 0.58, knee[2]), (0.15, 0.17), (0.18, 0.19), sides=6)
    H.frustum(lo, "gold", (hoof[0], 0.0, hoof[2] + 0.03), (hoof[0], 0.18, hoof[2]), (0.19, 0.22), (0.15, 0.17), sides=6)


def make():
    trunk()
    anvil()
    torso()
    head()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
    hammer()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 1.35, -1.0), (0, 1.4, 0.0)), "spine.2": ((0, 1.4, 0.0), (0, 1.4, 0.85)),
        "spine.3": ((0, 1.5, 0.85), (0, 2.3, 0.95)), "head": ((0, 2.4, 1.1), (0, 2.95, 1.3)),
        "tail.1": ((0, 1.45, -1.0), (0, 1.3, -1.25)), "tail.2": ((0, 1.3, -1.25), (0, 1.0, -1.42)),
    }
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * ARM_X, 2.45, SH_Z), (s * ARM_X, 1.75, SH_Z))
        out[f"forearm.{side}"] = ((s * ARM_X, 1.75, SH_Z), (s * ARM_X, 1.1, SH_Z))
    for s, geo, n in LEGS:
        hip, knee, hoof = ((s * p[0], p[1], p[2]) for p in geo)
        out[f"leg{n}.upper"], out[f"leg{n}.lower"] = (hip, knee), (knee, hoof)
    return out


H.build("n016", "centaur", PALETTE, make, joints())
