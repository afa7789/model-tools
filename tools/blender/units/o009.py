"""Wyvern Rider (o009, familia mounted_flyer): goblin de capacete de cranio com fuzil de baioneta sobre leao alado de asas de morcego.

    blender -b --factory-startup -P tools/blender/units/o009.py -- <out.glb>

Montaria na escala da prancha (x1.5); piloto ~36 % da altura; fuzil grande a frente, bem acima da cabeca do leao.
Asas abertas para os lados e para tras (membrana presa ao ombro), sem cobrir o piloto.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "tan": 0xC99A5B, "tan_dk": 0x9A6E3C, "belly": 0xE0B98A, "mane": 0x4A2A1A, "spot": 0x6B3F22, "red": 0x9A4A24,
    "red_dk": 0x6E2C1A, "finger": 0xD05A2A, "tail": 0x5A1E2E, "skin": 0x5BAA3C, "skin_dk": 0x3F7F2A,
    "skull": 0xE8DDC8, "feather": 0xF2EEE0, "vest": 0x6B4A2E, "wood": 0x6B3F26, "metal": 0x7A7C80,
    "steel": 0xB0B4BA, "claw": 0x4A2E2A, "eye": 0xFFC010, "wrap": 0xA88458, "venom": 0xA8FF2A, "tuft": 0xF4C41E,
}


# Montaria na escala da prancha (x S); piloto menor (x R) sentado no dorso, fuzil exagerado (coordenadas locais do piloto).
S, R = 1.5, 0.9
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
    fr("spine.1", "tan", (0, 0.95, -0.9), (0, 0.95, -0.1), (0.38, 0.4), (0.5, 0.5))
    fr("spine.2", "tan", (0, 0.95, -0.15), (0, 1.0, 0.62), (0.5, 0.5), (0.48, 0.52))
    fr("spine.2", "belly", (0, 0.7, 0.2), (0, 0.8, 0.8), (0.34, 0.3), (0.3, 0.3), sides=6)
    for s, z, bone in ((1, -0.5, "spine.1"), (-1, -0.2, "spine.1"), (1, 0.3, "spine.2"), (-1, 0.1, "spine.2")):
        fr(bone, "spot", (s * 0.4, 1.0, z), (s * 0.55, 1.05, z), (0.12, 0.1), (0.1, 0.08), sides=6)


def neck_head():
    fr("neck.1", "tan", (0, 1.05, 0.6), (0, 1.4, 0.85), (0.38, 0.36), (0.32, 0.32))
    fr("neck.2", "mane", (0, 1.25, 0.65), (0, 1.8, 0.85), (0.6, 0.55), (0.5, 0.46))
    fr("neck.2", "mane", (0, 1.0, 0.6), (0, 1.5, 0.75), (0.5, 0.4), (0.62, 0.5))
    fr("head", "tan", (0, 1.62, 0.95), (0, 1.62, 1.38), (0.38, 0.38), (0.32, 0.33))
    fr("head", "tan", (0, 1.55, 1.3), (0, 1.5, 1.75), (0.26, 0.24), (0.2, 0.17), sides=6)
    fr("head", "claw", (0, 1.56, 1.72), (0, 1.56, 1.82), (0.11, 0.08), (0.1, 0.07), sides=6)
    for s in (-1, 1):
        fr("head", "eye", (s * 0.2, 1.74, 1.2), (s * 0.27, 1.74, 1.3), (0.05, 0.04), (0.035, 0.03), sides=6)
        fr("head", "mane", (s * 0.22, 1.9, 0.95), (s * 0.27, 2.05, 0.95), (0.1, 0.08), (0.07, 0.06), sides=6)


def legs():
    for s, f, h in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z, thigh in ((f, 0.47, 0.22), (h, -0.47, 0.27)):
            x = s * 0.36
            fr(f"{tag}.upper", "tan", (x, 1.08, z), (x, 0.55, z + 0.03), (thigh, thigh + 0.02), (0.13, 0.14))
            fr(f"{tag}.lower", "tan_dk", (x, 0.58, z + 0.03), (x, 0.16, z + 0.03), (0.14, 0.14), (0.09, 0.1))
            fr(f"{tag}.lower", "tan_dk", (x, 0.18, z + 0.03), (x, 0.04, z + 0.2), (0.1, 0.1), (0.15, 0.07))
            fr(f"{tag}.lower", "claw", (x, 0.06, z + 0.2), (x, 0.0, z + 0.4), (0.12, 0.03), (0.07, 0.01), sides=6)


TAIL = [(0, 0.98, -0.75), (0, 0.95, -1.15), (0, 0.92, -1.55), (0, 0.9, -1.95)]


def tail():
    chain(("tail.1", "tail.2", "tail.3"), "tail", TAIL, [(0.2, 0.2), (0.14, 0.14), (0.1, 0.1), (0.07, 0.07)])
    fr("tail.3", "claw", (0, 0.9, -1.9), (0, 0.9, -2.35), (0.12, 0.05), (0.01, 0.01), sides=4)


SH, WR = (0.45, 1.5, 0.1), (1.6, 2.7, -0.15)
TIPS = [(2.7, 2.9, -0.5), (2.55, 1.6, -0.9), (1.9, 1.1, -1.3), (1.2, 1.0, -1.55)]
ROOT = (0.4, 1.05, -0.7)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SH, s), flip(WR, s), flip(ROOT, s)
    tips = [flip(t, s) for t in TIPS]
    fr(up, "tan", sh, wr, (0.18, 0.16), (0.12, 0.11), sides=6)
    for i, t in enumerate(tips):
        fr(low, "finger" if i else "tan", wr, t, (0.09, 0.08) if i == 0 else (0.06, 0.05), (0.02, 0.02), sides=4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        scallop = lerp(lerp(a, b, 0.5), wr, 0.18)
        panel(low, "red" if i % 2 == 0 else "red_dk", [wr, a, scallop, b], 0.04)
    inner = panel(up, "red", [sh, wr, tips[3], root], 0.04)
    key = [(T(wr), 1.0), (T(tips[3]), 1.0), (T(sh), 0.0), (T(root), 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)
    fr(low, "claw", tips[0], (tips[0][0] + s * 0.05, tips[0][1] + 0.25, tips[0][2] + 0.05), (0.05, 0.05), (0.01, 0.01), sides=4)


def rider_body():
    """Orc em cunha (quadril -> cintura -> peito largo -> ombros caídos), colete aberto, cinto; cabeça em planos sob o
    crânio-elmo com tufo amarelo (o topo claro, igual)."""
    fr("rider.spine", "wrap", (0, 1.25, 0.0), (0, 1.6, 0.0), (0.4, 0.34), (0.34, 0.28))
    fr("rider.spine", "skin", (0, 1.55, 0.0), (0, 2.14, 0.0), (0.32, 0.27), (0.52, 0.34))
    fr("rider.spine", "skin", (0, 2.14, 0.0), (0, 2.34, 0.02), (0.52, 0.34), (0.28, 0.24))                 # ombros caídos
    fr("rider.spine", "vest", (0, 1.7, -0.03), (0, 2.14, -0.03), (0.35, 0.3), (0.54, 0.36))
    fr("rider.spine", "vest", (0, 2.14, -0.03), (0, 2.3, -0.01), (0.54, 0.36), (0.32, 0.27))
    fr("rider.spine", "skin", (0, 1.74, 0.3), (0, 2.24, 0.33), (0.07, 0.05), (0.2, 0.05), sides=4)           # colete aberto no peito
    fr("rider.spine", "mane", (0, 1.54, 0.0), (0, 1.68, 0.0), (0.37, 0.31), (0.35, 0.29))                    # cinto
    fr("rider.spine", "steel", (0, 1.54, 0.3), (0, 1.68, 0.29), (0.09, 0.03), (0.075, 0.025), sides=4)       # fivela
    fr("rider.head", "skin_dk", (0, 2.26, 0.04), (0, 2.42, 0.06), (0.24, 0.23), (0.22, 0.22), sides=6)       # pescoço
    fr("rider.head", "skin", (0, 2.34, 0.07), (0, 2.56, 0.08), (0.28, 0.27), (0.4, 0.35))                    # queixo -> maçãs
    fr("rider.head", "skin", (0, 2.56, 0.08), (0, 2.8, 0.08), (0.4, 0.35), (0.4, 0.35))
    fr("rider.head", "skull", (0, 2.66, 0.08), (0, 2.86, 0.08), (0.57, 0.52), (0.52, 0.48))       # crânio-elmo 1,3x
    fr("rider.head", "skull", (0, 2.86, 0.08), (0, 3.06, 0.06), (0.52, 0.48), (0.3, 0.3))
    fr("rider.head", "tuft", (0, 3.02, 0.0), (0, 3.3, -0.3), (0.16, 0.2), (0.03, 0.03), sides=4)   # tufo amarelo do ícone, no eixo
    fr("rider.head", "claw", (0, 2.45, 0.38), (0, 2.62, 0.46), (0.17, 0.08), (0.21, 0.08), sides=4)
    for s in (-1, 1):
        fr("rider.head", "skin", (s * 0.3, 2.5, 0.05), (s * 0.7, 2.62, 0.0), (0.08, 0.06), (0.012, 0.012), sides=4)
        fr("rider.head", "eye", (s * 0.16, 2.55, 0.38), (s * 0.18, 2.55, 0.46), (0.06, 0.04), (0.04, 0.03), sides=4)
        fr("rider.head", "feather", (s * 0.14, 2.36, 0.36), (s * 0.18, 2.52, 0.46), (0.05, 0.05), (0.015, 0.015), sides=4)   # presas
        fr("rider.spine", "skin", (s * 0.32, 2.32, 0.0), (s * 0.58, 2.14, 0.0), (0.17, 0.21), (0.2, 0.22), sides=6)        # deltoide


def rider_legs():
    """Coxa e canela em cunha com joelho; bota escura com bico (presas ao dorso do wyvern)."""
    for s in (-1, 1):
        fr("spine.2", "wrap", (s * 0.26, 1.5, 0.0), (s * 0.62, 1.3, 0.38), (0.2, 0.22), (0.16, 0.16), sides=6)
        fr("spine.2", "wrap", (s * 0.62, 1.38, 0.38), (s * 0.64, 1.24, 0.44), (0.17, 0.17), (0.15, 0.15), sides=6)        # joelho
        fr("spine.2", "skin", (s * 0.62, 1.32, 0.38), (s * 0.7, 0.96, 0.3), (0.16, 0.17), (0.12, 0.13), sides=6)
        fr("spine.2", "mane", (s * 0.69, 1.04, 0.3), (s * 0.7, 0.92, 0.3), (0.16, 0.17), (0.14, 0.15), sides=6)           # cano dobrado
        fr("spine.2", "claw", (s * 0.7, 0.96, 0.3), (s * 0.72, 0.7, 0.34), (0.13, 0.14), (0.14, 0.15), sides=6)
        fr("spine.2", "claw", (s * 0.72, 0.76, 0.36), (s * 0.73, 0.68, 0.66), (0.14, 0.09), (0.1, 0.05), sides=4)          # bico


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def limb(bones, shoulder, elbow, wrist):
    """Braço de orc em duas cunhas (0,40 m no ombro contra 1,04 m de tronco, era 0,54), cotovelo marcado, braçadeira."""
    upper, fore = bones
    fr(upper, "skin", shoulder, elbow, (0.2, 0.2), (0.16, 0.16), sides=6)
    fr(fore, "skin", lerp(elbow, wrist, -0.18), lerp(elbow, wrist, 0.3), (0.17, 0.17), (0.16, 0.16), sides=6)     # cotovelo
    fr(fore, "mane", lerp(elbow, wrist, 0.25), lerp(elbow, wrist, 0.8), (0.175, 0.175), (0.15, 0.15), sides=6)
    fr(fore, "skin", lerp(elbow, wrist, 0.78), wrist, (0.135, 0.135), (0.14, 0.14), sides=6)


def arms():
    """Direito erguido com a lança no punho fechado (polegar por baixo do cabo); esquerdo à frente, mão fechada na juba."""
    limb(("rider.arm.R", "rider.forearm.R"), (-0.5, 2.15, 0.0), (-0.6, 2.2, 0.35), (-0.45, 2.75, 0.6))
    fr("rider.forearm.R", "skin_dk", (-0.45, 2.94, 0.52), (-0.45, 2.96, 0.84), (0.18, 0.18), (0.16, 0.16), sides=6)   # punho em volta do cabo
    fr("rider.forearm.R", "skin", (-0.3, 2.84, 0.56), (-0.3, 2.85, 0.8), (0.06, 0.06), (0.045, 0.045), sides=4)       # polegar
    limb(("rider.arm.L", "rider.forearm.L"), (0.5, 2.15, 0.0), (0.55, 1.85, 0.45), (0.32, 1.76, 0.9))
    fr("rider.forearm.L", "skin_dk", (0.34, 1.77, 0.84), (0.28, 1.75, 1.02), (0.17, 0.16), (0.15, 0.13), sides=6)
    fr("rider.forearm.L", "skin", (0.22, 1.9, 0.86), (0.18, 1.87, 1.0), (0.055, 0.055), (0.04, 0.04), sides=4)        # polegar


def spear():
    """Lança de arremesso no lugar do fuzil (ícone Poisoned Spears): haste grossa nivelada à frente, por cima da cabeça
    do leão, com a ponta larga em lima envenenada (o acento)."""
    x = -0.45
    fr("rider.forearm.R", "wood", (x, 2.9, -1.1), (x, 3.04, 2.4), (0.13, 0.13), (0.13, 0.13), sides=6)
    fr("rider.forearm.R", "metal", (x, 3.03, 2.3), (x, 3.04, 2.5), (0.2, 0.2), (0.2, 0.2), sides=6)
    fr("rider.forearm.R", "venom", (x, 3.04, 2.45), (x, 3.08, 3.65), (0.34, 0.16), (0.03, 0.03), sides=4)
    fr("rider.forearm.R", "feather", (x, 2.9, -1.1), (x, 2.88, -1.45), (0.2, 0.06), (0.1, 0.03), sides=4)      # penas do contrapeso


def make():
    use(MOUNT)
    torso()
    neck_head()
    legs()
    tail()
    wing(1, 1)
    wing(-1, 2)
    use(RIDER)
    rider_body()
    rider_legs()
    arms()
    spear()


def joints():
    m = {"spine.1": ((0, 0.95, -0.7), (0, 1.0, 0.0)), "spine.2": ((0, 1.0, 0.0), (0, 1.0, 0.6)),
         "neck.1": ((0, 1.05, 0.6), (0, 1.4, 0.85)), "neck.2": ((0, 1.4, 0.85), (0, 1.7, 0.98)),
         "head": ((0, 1.7, 0.98), (0, 1.7, 1.6))}
    r = {"rider.spine": ((0, 1.25, 0.0), (0, 2.3, 0.0)), "rider.head": ((0, 2.3, 0.0), (0, 2.95, 0.0)),
         # papel rider: os ossos dos braços seguem o cotovelo e o punho modelados (ficam parados no descanso)
         "rider.arm.R": ((-0.5, 2.15, 0.0), (-0.6, 2.2, 0.35)), "rider.forearm.R": ((-0.6, 2.2, 0.35), (-0.45, 2.9, 0.68)),
         "rider.arm.L": ((0.5, 2.15, 0.0), (0.55, 1.85, 0.45)), "rider.forearm.L": ((0.55, 1.85, 0.45), (0.3, 1.75, 0.98))}
    for i in range(3):
        m[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 1), (-1, 2)):
        m[f"wing{n}.upper"] = (flip(SH, s), flip((SH[0] + 0.9, SH[1] + 0.35, SH[2] - 0.14), s))
        m[f"wing{n}.lower"] = (flip(WR, s), flip((WR[0] + 0.9, WR[1] - 0.22, WR[2] - 0.35), s))
    out = {k: tuple(T(p, MOUNT) for p in v) for k, v in m.items()}
    out.update({k: tuple(T(p, RIDER) for p in v) for k, v in r.items()})
    return out


H.build("o009", "mounted_flyer", PALETTE, make, joints())
