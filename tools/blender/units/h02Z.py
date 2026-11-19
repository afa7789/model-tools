"""Elemental Of Fire (h02Z): corpo de chama, refeito a pedido do usuario em 2026-11-19 (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02Z.py -- <out.glb>

Chama que escorre: miolo amarelo em gota, linguas de fogo em cunha afilada e curva que sobem e dobram para tras
(amarelo -> laranja -> vermelho profundo so nas pontas), gotas de lava descendo ate uma poca pequena e escura.
Sem rocha, placas nem mascara. Os bracos sao duas linguas que arqueiam a frente e acabam em chama aberta.
E o menor dos dois de fogo (u00F: mais linguas, mais altas, mais laranja). O miolo e as linguas sao pesados por
altura entre base, spine e head: a chama ondula nos clipes da familia.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # miolo amarelo vivo, linguas laranja, pontas vermelho profundo; poca vinho-carvao (fora do vermelho de time)
    "core": 0xFFE23A, "core_hi": 0xFFF29A, "mid": 0xFF9A1E, "dk": 0xF06A12, "tip": 0xB8301C, "lava": 0xD9540F,
    "crust": 0x5A2E30, "eye": 0x4A2026,
}

SH_X = 0.78
ARM_Z = 0.1

# o miolo de perfil: (y, z) e (meia largura, meia espessura) de cada anel; gota que vira a lingua central
CORE = [((0.08, 0.0), (0.3, 0.26)), ((0.4, 0.0), (0.5, 0.42)), ((0.9, 0.02), (0.58, 0.48)), ((1.4, 0.04), (0.5, 0.42)),
        ((1.8, 0.02), (0.4, 0.34)), ((2.1, -0.05), (0.28, 0.24)), ((2.42, -0.2), (0.15, 0.13)), ((2.68, -0.44), (0.02, 0.02))]
CORE_TONES = ["dk", "mid", "core", "core", "core_hi", "mid", "tip"]
# linguas: (x, y, z) do pe, abertura para o lado, altura, raio, varrida para tras
TONGUES = [(0.4, 1.0, -0.05, 0.5, 1.25, 0.27, 0.55), (-0.4, 1.0, -0.05, -0.5, 1.25, 0.27, 0.55),
           (0.2, 0.9, -0.3, 0.2, 1.55, 0.25, 0.75), (-0.22, 0.8, -0.3, -0.22, 1.35, 0.25, 0.8),
           (0.0, 0.5, -0.32, 0.0, 0.95, 0.26, 0.95)]


def flow(p):
    """Peso por altura: a chama dobra inteira, da base as pontas, em vez de girar em blocos."""
    y = p[1]
    if y < 0.6:
        return {"base": 1.0}
    if y < 1.5:
        t = (y - 0.6) / 0.9
        return {"base": 1 - t, "spine": t}
    if y < 2.3:
        t = (y - 1.5) / 0.8
        return {"spine": 1 - t, "head": t}
    return {"head": 1.0}


def lick(tones, pts, radii, sides=4):
    """Lingua de fogo: cunhas em cadeia, um tom por trecho, pesada por altura."""
    for i, tone in enumerate(tones):
        H.soft(H.frustum("spine", tone, pts[i], pts[i + 1], radii[i], radii[i + 1], sides=sides), flow)


def tongue(x, y, z, lean, height, r, back):
    """Cunha afilada que sobe abrindo para o lado, volta para dentro e dobra para tras na ponta vermelha."""
    # curva de lambida em 5 trechos: abre para o lado, volta para dentro e enrola para trás; 6 lados, grossa até perto do fim e ponta curta arredondada (não tubo de tampa chata)
    ts = (0.0, 0.22, 0.45, 0.66, 0.85, 1.0)
    pts = [(x + lean * (math.sin(math.pi * t) * 0.85 + 0.35 * t), y + height * t ** 0.85, z - back * t * t) for t in ts]
    radii = [(max(r * (1 - t) ** 0.55, 0.085), max(r * 0.75 * (1 - t) ** 0.55, 0.07)) for t in ts[:-1]] + [(0.04, 0.035)]
    lick(["mid", "mid", "dk", "dk", "tip"], pts, radii, sides=6)


def core():
    pts = [(0, y, z) for (y, z), _ in CORE]
    lick(CORE_TONES, pts, [r for _, r in CORE], sides=8)
    for s in (-1, 1):       # dois olhos escuros: a frente
        H.soft(H.frustum("spine", "eye", (s * 0.18, 1.5, 0.4), (s * 0.24, 1.68, 0.34), (0.11, 0.06), (0.07, 0.05), sides=4), flow)


def pool():
    """Poca de lava pequena e escura em lobos (nao e disco), duas manchas acesas, e gotas de lava descendo o corpo."""
    H.frustum("root", "crust", (0, 0.0, -0.05), (0, 0.07, -0.05), (0.6, 0.5), (0.52, 0.42), sides=7)
    H.frustum("root", "crust", (0.4, 0.0, 0.3), (0.4, 0.05, 0.3), (0.3, 0.26), (0.24, 0.2), sides=6)
    H.frustum("root", "crust", (-0.38, 0.0, -0.4), (-0.38, 0.045, -0.4), (0.3, 0.24), (0.24, 0.18), sides=6)
    H.frustum("root", "lava", (0.4, 0.05, 0.3), (0.4, 0.08, 0.3), (0.16, 0.13), (0.1, 0.08), sides=5)
    for x, y, z, r in ((0.44, 0.75, 0.22, 0.14), (-0.46, 0.6, 0.14, 0.15), (0.1, 0.62, 0.46, 0.13), (-0.3, 0.7, -0.36, 0.14)):
        H.chain("base", "lava", [(x * 0.9, y + 0.3, z * 0.9), (x, y, z), (x * 0.98, y - 0.3, z * 0.98)],
                [(r * 0.6, r * 0.6), (r * 1.2, r * 1.2), (r * 0.6, r * 0.6)], sides=6)        # gotas gordas, sem ponta


def arms():
    """Bracos: linguas que saem do miolo, arqueiam a frente e abrem numa chama amarela que lambe para cima."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        # o braço nasce dentro do miolo e desce para fora a 45 graus (ombro caído, sem vão), grosso até a mão menor
        H.chain(arm, "mid", [(s * 0.24, 1.74, 0.02), (s * 0.66, 1.46, 0.12), (s * 0.9, 1.14, 0.3)],
                [(0.32, 0.3), (0.26, 0.24), (0.21, 0.21)], sides=6)
        H.frustum(fore, "dk", (s * 0.9, 1.14, 0.3), (s * 0.88, 0.92, 0.52), (0.21, 0.21), (0.2, 0.2), sides=6)
        H.chain(fore, "core", [(s * 0.88, 0.94, 0.5), (s * 0.86, 0.82, 0.8), (s * 0.85, 1.08, 1.0)],
                [(0.2, 0.2), (0.25, 0.24), (0.16, 0.15)], sides=6)
        H.frustum(fore, "mid", (s * 0.85, 1.06, 1.0), (s * 0.84, 1.4, 0.98), (0.16, 0.15), (0.02, 0.02), sides=4)


def make():
    core()
    for t in TONGUES:
        tongue(*t)
    pool()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * SH_X, 1.1, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.1, ARM_Z), (s * SH_X, 0.6, ARM_Z))
    return out


H.build("h02Z", "wraith", PALETTE, make, joints())
