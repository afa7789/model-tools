"""Gryphon Rider (h016, familia mounted_flyer): grifo de cabeca de aguia e corpo de leao, piloto de aviador com garfo de tempestade.

    blender -b --factory-startup -P tools/blender/units/h016.py -- <out.glb>

Montaria na escala da prancha (x1.5); piloto ~36 % da altura (assento -> capacete); garfo grosso e alto, longe das asas
(asas abertas para os lados e varridas para tras, cada uma uma superficie continua presa ao ombro).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "tan": 0xC99A5B, "tan_dk": 0x9A6E3C, "cream": 0xF2E6D0, "ivory": 0xF4E7BE, "ivory_dk": 0xE3CB8C, "beak": 0xE0A920, "eye": 0xFFD020,
    "red": 0x84321E, "dark": 0x2E2C38, "jacket": 0x30303C, "pants": 0x6A7690, "boot": 0x2A2526,
    "helmet": 0x6B4430, "gold": 0xD9A82E, "steel": 0x8795AD, "copper": 0xB8703F, "skin": 0xD9A890, "strap": 0x7A4B2D,
    "cyan": 0x2FE3F2,        # pontas do garfo: o acento saturado no alto
}


# Montaria na escala da prancha (x S); piloto menor (x R) sentado no dorso, arma exagerada (coordenadas locais do piloto).
S, R = 1.5, 1.05          # piloto 0,9 -> 1,05: a 20 pixels de jogo ele e o garfo tinham 1-2 px (o topo do garfo não subiu)
MOUNT = {"k": S, "piv": (0.0, 0.0, 0.0), "org": (0.0, 0.0, 0.0)}
RIDER = {"k": R, "piv": (0.0, 1.25, 0.0), "org": (0.0, 1.25 * S, 0.0)}
XF = dict(MOUNT)


def use(xf):
    XF.update(xf)


def T(p, xf=None):
    xf = xf or XF
    return tuple(o + xf["k"] * (c - v) for c, v, o in zip(p, xf["piv"], xf["org"]))


def rad(r):
    return tuple(v * XF["k"] for v in r)


def fr(bone, tone, a, b, ra, rb, sides=8):
    ra, rb = (ra, ra) if isinstance(ra, float) else ra, (rb, rb) if isinstance(rb, float) else rb
    H.frustum(bone, tone, T(a), T(b), rad(ra), rad(rb), sides)


def chain(bones, tone, pts, radii):
    H.chain(bones, tone, [T(p) for p in pts], [rad(r) for r in radii])


def panel(bone, tone, pts, thickness):
    return H.panel(bone, tone, [T(p) for p in pts], thickness=thickness * XF["k"])


def torso():
    fr("spine.1", "tan", (0, 0.95, -0.9), (0, 0.95, -0.1), (0.4, 0.4), (0.52, 0.5))
    fr("spine.2", "tan", (0, 0.95, -0.15), (0, 1.0, 0.62), (0.52, 0.5), (0.5, 0.54))
    fr("spine.2", "cream", (0, 0.88, 0.4), (0, 1.1, 0.88), (0.34, 0.38), (0.3, 0.3))
    fr("spine.1", "tan_dk", (0, 1.3, -0.7), (0, 1.36, -0.1), (0.2, 0.06), (0.22, 0.06), sides=4)


def neck_head():
    fr("neck.1", "ivory_dk", (0, 1.05, 0.6), (0, 1.4, 0.85), (0.38, 0.36), (0.32, 0.32))
    fr("neck.1", "cream", (0, 0.85, 0.82), (0, 1.4, 1.0), (0.3, 0.2), (0.22, 0.14))
    fr("neck.2", "ivory_dk", (0, 1.35, 0.8), (0, 1.74, 0.98), (0.32, 0.32), (0.28, 0.28))
    # cabeça de águia em planos: nuca cheia, crânio que afina até a base do bico, sobrancelhas inclinadas (cenho),
    # penas da bochecha para trás, bico em gancho com cera e mandíbula
    chain("head", "ivory", [(0, 1.74, 0.82), (0, 1.75, 1.02), (0, 1.73, 1.32)], [(0.24, 0.24), (0.3, 0.3), (0.2, 0.22)])
    chain("head", "beak", [(0, 1.74, 1.22), (0, 1.7, 1.5), (0, 1.54, 1.68), (0, 1.38, 1.65)],
            [(0.15, 0.16), (0.12, 0.14), (0.07, 0.08), (0.02, 0.02)])
    fr("head", "eye", (0, 1.76, 1.26), (0, 1.74, 1.36), (0.17, 0.17), (0.15, 0.16), sides=6)            # cera do bico
    fr("head", "tan_dk", (0, 1.58, 1.26), (0, 1.52, 1.52), (0.1, 0.06), (0.04, 0.03), sides=4)          # mandíbula
    for s in (-1, 1):
        fr("head", "tan_dk", (s * 0.12, 1.96, 0.98), (s * 0.2, 1.86, 1.34), (0.12, 0.05), (0.07, 0.04), sides=4)     # sobrancelha
        fr("head", "eye", (s * 0.2, 1.8, 1.2), (s * 0.27, 1.8, 1.3), (0.06, 0.05), (0.04, 0.04), sides=6)
        fr("head", "ivory", (s * 0.16, 1.95, 0.95), (s * 0.24, 2.18, 0.85), (0.06, 0.05), (0.01, 0.01), sides=4)
        fr("head", "ivory_dk", (s * 0.26, 1.66, 1.0), (s * 0.36, 1.56, 0.74), (0.06, 0.14), (0.02, 0.05), sides=4)   # penas da bochecha


def legs():
    for s, f, h in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z, thigh in ((f, 0.47, 0.22), (h, -0.47, 0.27)):
            x = s * 0.34
            fr(f"{tag}.upper", "tan", (x, 1.08, z), (x + s * 0.02, 0.55, z + 0.03), (thigh, thigh + 0.02), (0.13, 0.14))
            fr(f"{tag}.lower", "tan_dk", (x + s * 0.02, 0.58, z + 0.03), (x + s * 0.02, 0.16, z + 0.03), (0.14, 0.14), (0.09, 0.1))
            fr(f"{tag}.lower", "tan_dk", (x + s * 0.02, 0.18, z + 0.03), (x + s * 0.02, 0.04, z + 0.2), (0.1, 0.1), (0.15, 0.07))
            fr(f"{tag}.lower", "beak", (x + s * 0.02, 0.06, z + 0.2), (x + s * 0.02, 0.0, z + 0.4), (0.12, 0.03), (0.07, 0.01), sides=6)


TAIL = [(0, 0.98, -0.75), (0, 0.95, -1.15), (0, 0.92, -1.55), (0, 0.9, -1.95)]


def tail():
    chain(("tail.1", "tail.2", "tail.3"), "tan", TAIL, [(0.2, 0.2), (0.14, 0.14), (0.1, 0.1), (0.07, 0.07)])
    fr("tail.3", "beak", (0, 0.9, -1.9), (0, 0.9, -2.35), (0.12, 0.05), (0.01, 0.01), sides=4)


# asa (lado +x): borda de ataque SH -> WR -> TIP, borda de fuga ROOT -> TM -> TT. Varrida para trás e AFILADA (a ponta é
# mais estreita e mais baixa que antes: o garfo do piloto fica acima do contorno das asas); faixas mais finas; a borda
# de fuga é recortada em penas (FEATHERS cunhas por segmento), não uma laje de ponta quadrada. SH e WR não mudam (ossos).
SH, WR, TIP = (0.5, 1.5, 0.1), (1.3, 2.6, -0.1), (2.42, 2.95, -1.2)
BACK = [(0.45, 1.2, -0.75), (1.35, 1.65, -1.45), (2.3, 2.68, -1.7)]
BANDS = ((0.0, 0.36, "red"), (0.36, 0.44, "cream"), (0.44, 0.58, "red"), (0.58, 0.66, "cream"), (0.66, 0.78, "dark"))
FEATHERS, FEATHER_FROM, FEATHER_TO = 2, 0.76, 1.12


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def weigh(p):
    low = min(max((abs(p[0]) / S - 0.55) / 0.75, 0.0), 1.0)
    return {"low": low, "up": 1.0 - low}


def wing_point(lead, back, i, u, c):
    """Ponto da asa: fração u ao longo do segmento i (raiz -> ponta), fração c da corda (ataque -> fuga)."""
    return lerp(lerp(lead[i], lead[i + 1], u), lerp(back[i], back[i + 1], u), c)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    lead = [flip(p, s) for p in (SH, WR, TIP)]
    back = [flip(p, s) for p in BACK]

    def blend(p, up=up, low=low):
        return {low: weigh(p)["low"], up: weigh(p)["up"]}

    fr(up, "dark", lead[0], lead[1], (0.17, 0.15), (0.12, 0.11), sides=6)
    fr(low, "dark", lead[1], lead[2], (0.11, 0.1), (0.04, 0.04), sides=6)
    for i in range(2):
        for s0, s1, tone in BANDS:
            quad = [lerp(lead[i], back[i], s0), lerp(lead[i + 1], back[i + 1], s0),
                    lerp(lead[i + 1], back[i + 1], s1), lerp(lead[i], back[i], s1)]
            H.soft(panel(up, tone, quad, 0.05), blend)
        for k in range(FEATHERS):       # penas da borda de fuga: cunhas que apontam para trás e para a ponta
            u0, u1 = k / FEATHERS, (k + 1) / FEATHERS
            tri = [wing_point(lead, back, i, u0, FEATHER_FROM), wing_point(lead, back, i, u1, FEATHER_FROM),
                   wing_point(lead, back, i, min(1.0, u1 + 0.08), FEATHER_TO)]
            H.soft(panel(up, "cream" if (i * FEATHERS + k) % 2 else "dark", tri, 0.05), blend)
    tip = [wing_point(lead, back, 1, 0.82, 0.0), lerp(lead[2], back[2], 1.0), lerp(lead[2], lerp(lead[1], lead[2], 1.1), 1.0)]
    H.soft(panel(up, "dark", tip, 0.05), blend)      # pena da ponta: a asa acaba em bico


def wing_roots():
    """Ombro da asa: um músculo que liga o tronco à raiz de cada asa (a raiz saía seca da quina do tronco) e uma
    fileira de penas creme sobre ele. As asas em si não mudam."""
    for s in (-1, 1):
        fr("spine.2", "tan_dk", (s * 0.3, 1.22, -0.02), (s * 0.54, 1.5, 0.08), (0.26, 0.32), (0.17, 0.2), sides=6)
        fr("spine.2", "cream", (s * 0.4, 1.42, -0.1), (s * 0.5, 1.32, -0.5), (0.14, 0.06), (0.06, 0.03), sides=4)


def rider_body():
    """Piloto: tronco que alarga da cintura aos ombros, jaqueta carvão com gola de pele, cinto com fivela, correias em X
    nas costas; touca de aviador em planos (copa em dois degraus, abas das orelhas), faixa dourada, óculos, barba."""
    fr("rider.spine", "pants", (0, 1.25, 0.0), (0, 1.7, 0.0), (0.4, 0.34), (0.36, 0.29))
    fr("rider.spine", "jacket", (0, 1.65, 0.0), (0, 2.4, 0.0), (0.36, 0.29), (0.53, 0.35))
    fr("rider.spine", "jacket", (0, 2.4, 0.0), (0, 2.56, 0.0), (0.53, 0.35), (0.34, 0.28))                # ombros caídos
    fr("rider.spine", "strap", (0, 1.66, 0.0), (0, 1.8, 0.0), (0.385, 0.31), (0.39, 0.315))               # cinto
    fr("rider.spine", "gold", (0, 1.66, 0.31), (0, 1.8, 0.31), (0.1, 0.03), (0.1, 0.03), sides=4)         # fivela
    fr("rider.spine", "strap", (0.28, 2.4, -0.32), (-0.28, 1.8, -0.32), (0.06, 0.04), (0.06, 0.04), sides=4)
    fr("rider.spine", "strap", (-0.28, 2.4, -0.32), (0.28, 1.8, -0.32), (0.06, 0.04), (0.06, 0.04), sides=4)
    fr("rider.spine", "cream", (0, 2.46, 0.0), (0, 2.66, 0.02), (0.4, 0.34), (0.3, 0.28))
    fr("rider.head", "skin", (0, 2.62, 0.02), (0, 2.95, 0.04), (0.27, 0.27), (0.3, 0.3), sides=6)
    fr("rider.head", "cream", (0, 2.9, 0.22), (0, 2.6, 0.34), (0.2, 0.08), (0.1, 0.05), sides=4)          # barba em cunha
    fr("rider.head", "helmet", (0, 2.86, 0.02), (0, 3.08, 0.02), (0.34, 0.33), (0.3, 0.29))
    fr("rider.head", "helmet", (0, 3.08, 0.02), (0, 3.22, 0.0), (0.3, 0.29), (0.14, 0.15))
    fr("rider.head", "gold", (0, 2.9, 0.04), (0, 3.0, 0.04), (0.36, 0.35), (0.36, 0.35))
    for s in (-1, 1):
        fr("rider.head", "helmet", (s * 0.31, 2.92, -0.02), (s * 0.34, 2.64, 0.0), (0.06, 0.16), (0.05, 0.1), sides=4)     # aba da orelha
        fr("rider.head", "cyan", (s * 0.13, 2.96, 0.3), (s * 0.13, 2.96, 0.4), (0.11, 0.11), (0.1, 0.1), sides=6)         # lentes acesas


def rider_legs():
    for s in (-1, 1):
        fr("spine.2", "pants", (s * 0.26, 1.5, 0.0), (s * 0.62, 1.3, 0.38), (0.2, 0.22), (0.16, 0.16), sides=6)
        fr("spine.2", "pants", (s * 0.62, 1.32, 0.38), (s * 0.7, 0.9, 0.3), (0.17, 0.17), (0.13, 0.13), sides=6)
        fr("spine.2", "boot", (s * 0.7, 0.95, 0.3), (s * 0.72, 0.65, 0.4), (0.12, 0.13), (0.17, 0.12), sides=6)


def arms():
    # direito (x-): erguido com o garfo; esquerdo: na rédea, a frente
    # braços com menos de metade da largura do tronco, ombro mais grosso que o cotovelo, cotovelo marcado, luva fechada
    fr("rider.arm.R", "jacket", (-0.5, 2.42, 0.0), (-0.95, 2.85, 0.1), (0.25, 0.25), (0.19, 0.19), sides=6)
    fr("rider.forearm.R", "jacket", (-1.0, 2.78, 0.08), (-0.86, 3.14, 0.19), (0.21, 0.21), (0.17, 0.17), sides=6)
    fr("rider.forearm.R", "strap", (-0.87, 3.08, 0.18), (-0.855, 3.16, 0.2), (0.185, 0.185), (0.18, 0.18), sides=6)       # punho da luva
    fr("rider.forearm.R", "boot", (-0.855, 3.14, 0.2), (-0.85, 3.4, 0.2), (0.22, 0.22), (0.2, 0.2), sides=6)              # luva fechada na haste
    fr("rider.forearm.R", "boot", (-0.66, 3.2, 0.26), (-0.64, 3.36, 0.28), (0.06, 0.08), (0.05, 0.06), sides=4)           # polegar
    fr("rider.arm.L", "jacket", (0.5, 2.42, 0.0), (0.72, 1.95, 0.22), (0.25, 0.25), (0.19, 0.19), sides=6)
    fr("rider.forearm.L", "jacket", (0.76, 2.0, 0.18), (0.54, 1.66, 0.47), (0.21, 0.21), (0.17, 0.17), sides=6)
    fr("rider.forearm.L", "strap", (0.56, 1.69, 0.45), (0.52, 1.63, 0.5), (0.185, 0.185), (0.18, 0.18), sides=6)
    fr("rider.forearm.L", "boot", (0.52, 1.64, 0.5), (0.45, 1.5, 0.62), (0.19, 0.19), (0.15, 0.15), sides=6)              # luva na rédea
    for s in (-1, 1):       # rédeas: da luva esquerda ao peitoral do grifo
        fr("spine.2", "strap", (0.45, 1.5, 0.62), (s * 0.3, 1.3, 1.0), (0.04, 0.05), (0.035, 0.04), sides=4)


def fork():
    """Garfo de tempestade (a peça de identidade): haste de aço comprida e gorda que sobe bem acima da cabeça do piloto
    e do contorno das asas, bobina dourada, travessa na diagonal, duas pontas e a centelha em ciano vivo (3 pixels de
    jogo cada ponta)."""
    x, z = -0.85, 0.2
    fr("rider.forearm.R", "steel", (x, 2.84, z), (x, 3.88, z), (0.19, 0.19), (0.22, 0.22), sides=6)
    fr("rider.forearm.R", "gold", (x, 2.78, z), (x, 2.86, z), (0.23, 0.23), (0.21, 0.21), sides=6)        # pomo
    fr("rider.forearm.R", "gold", (x, 3.54, z), (x, 3.72, z), (0.3, 0.3), (0.3, 0.3), sides=6)            # bobina
    # travessa na diagonal (x e z): as duas pontas se separam tanto de frente como de perfil
    dx, dz = 0.38, 0.32
    fr("rider.forearm.R", "gold", (x - dx * 1.3, 3.9, z - dz * 1.3), (x + dx * 1.3, 3.9, z + dz * 1.3), (0.17, 0.12), (0.17, 0.12), sides=6)
    for s in (-1, 1):       # pontas gordas em ciano vivo
        px, pz = x + s * dx, z + s * dz
        fr("rider.forearm.R", "steel", (px, 3.94, pz), (px, 4.04, pz), (0.2, 0.2), (0.23, 0.23), sides=6)
        chain("rider.forearm.R", "cyan", [(px, 4.02, pz), (px + s * 0.03, 4.16, pz + s * 0.02), (px + s * 0.05, 4.33, pz + s * 0.04)],
              [(0.23, 0.23), (0.39, 0.39), (0.07, 0.07)])
    chain("rider.forearm.R", "cyan", [(x, 3.96, z), (x, 4.08, z), (x, 4.24, z)], [(0.1, 0.1), (0.17, 0.17), (0.04, 0.04)])   # centelha entre as pontas


def make():
    use(MOUNT)
    torso()
    neck_head()
    legs()
    tail()
    wing(1, 1)
    wing(-1, 2)
    wing_roots()
    use(RIDER)
    rider_body()
    rider_legs()
    arms()
    fork()


def joints():
    m = {"spine.1": ((0, 0.95, -0.7), (0, 1.0, 0.0)), "spine.2": ((0, 1.0, 0.0), (0, 1.0, 0.6)),
         "neck.1": ((0, 1.05, 0.6), (0, 1.4, 0.85)), "neck.2": ((0, 1.4, 0.85), (0, 1.74, 0.98)),
         "head": ((0, 1.74, 0.98), (0, 1.74, 1.6))}
    r = {"rider.spine": ((0, 1.25, 0.0), (0, 2.5, 0.0)), "rider.head": ((0, 2.5, 0.0), (0, 3.2, 0.0)),
         "rider.arm.R": ((-0.55, 2.4, 0.0), (-0.55, 1.9, 0.0)), "rider.forearm.R": ((-0.95, 2.85, 0.1), (-0.95, 2.35, 0.1)),
         "rider.arm.L": ((0.55, 2.4, 0.0), (0.55, 1.9, 0.0)), "rider.forearm.L": ((0.72, 1.95, 0.22), (0.72, 1.45, 0.22))}
    for i in range(3):
        m[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 1), (-1, 2)):
        m[f"wing{n}.upper"] = (flip(SH, s), flip((SH[0] + 0.9, SH[1] + 0.35, SH[2] - 0.14), s))
        m[f"wing{n}.lower"] = (flip(WR, s), flip((WR[0] + 0.9, WR[1] - 0.22, WR[2] - 0.35), s))
    out = {k: tuple(T(p, MOUNT) for p in v) for k, v in m.items()}
    out.update({k: tuple(T(p, RIDER) for p in v) for k, v in r.items()})
    return out


H.build("h016", "mounted_flyer", PALETTE, make, joints())
