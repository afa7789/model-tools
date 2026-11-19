"""Greater Elemental Of Fire (u00F): corpo de chama, refeito a pedido do usuario em 2026-11-19 (familia wraith).

    blender -b --factory-startup -P tools/blender/units/u00F.py -- <out.glb>

Irmao maior do h02Z, a fogueira grande: miolo amarelo mais alto e esguio, coroa de nove linguas de fogo em cunha
afilada e curva (o h02Z tem cinco), varridas para tras, laranja fundo com pontas vermelho profundo; gotas de lava
descendo ate uma poca pequena e escura. Sem rocha, placas nem caveira. Os bracos sao linguas grossas que acabam em
punho de chama. O miolo e as linguas sao pesados por altura entre base, spine e head: a chama ondula nos clipes.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # miolo amarelo, linguas laranja fundo (mais escuro que o h02Z), pontas vermelho profundo; poca vinho-carvao
    "core": 0xFFD21E, "core_hi": 0xFFEE7A, "mid": 0xF57C10, "dk": 0xD9520C, "tip": 0xA8281C, "lava": 0xC4440C,
    "crust": 0x54282E, "eye": 0x45202A,
}

SH_X = 0.78
ARM_Z = 0.1

# o miolo de perfil: (y, z) e (meia largura, meia espessura) de cada anel; gota alta que vira a lingua central
CORE = [((0.08, 0.0), (0.3, 0.26)), ((0.45, 0.0), (0.52, 0.44)), ((1.0, 0.02), (0.6, 0.5)), ((1.6, 0.04), (0.52, 0.44)),
        ((2.1, 0.02), (0.42, 0.36)), ((2.5, -0.05), (0.3, 0.26)), ((2.85, -0.22), (0.16, 0.14)), ((3.15, -0.5), (0.02, 0.02))]
CORE_TONES = ["dk", "mid", "core", "core", "core_hi", "mid", "tip"]
# linguas: (x, y, z) do pe, abertura para o lado, altura, raio, varrida para tras
TONGUES = [(0.45, 1.2, -0.05, 0.6, 1.5, 0.3, 0.6), (-0.45, 1.2, -0.05, -0.6, 1.5, 0.3, 0.6),
           (0.25, 1.5, -0.2, 0.3, 1.5, 0.26, 0.7), (-0.25, 1.4, -0.2, -0.32, 1.4, 0.26, 0.75),
           (0.3, 0.9, -0.35, 0.35, 1.6, 0.27, 0.9), (-0.3, 0.8, -0.35, -0.38, 1.5, 0.27, 0.95),
           (0.5, 0.6, -0.1, 0.5, 1.0, 0.24, 0.5), (-0.5, 0.6, -0.1, -0.5, 0.9, 0.24, 0.55),
           (0.0, 0.6, -0.4, 0.0, 1.2, 0.28, 1.1)]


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
    pts = [(x, y, z), (x + lean * 0.6, y + height * 0.42, z - back * 0.12),
           (x + lean, y + height * 0.78, z - back * 0.5), (x + lean * 0.7, y + height, z - back)]
    lick(["mid", "dk", "tip"], pts, [(r, r * 0.75), (r * 0.85, r * 0.6), (r * 0.5, r * 0.36), (0.02, 0.02)])


def core():
    pts = [(0, y, z) for (y, z), _ in CORE]
    lick(CORE_TONES, pts, [r for _, r in CORE], sides=8)
    for s in (-1, 1):       # dois olhos escuros: a frente
        H.soft(H.frustum("spine", "eye", (s * 0.19, 1.72, 0.42), (s * 0.26, 1.92, 0.36), (0.12, 0.06), (0.08, 0.05), sides=4), flow)


def pool():
    """Poca de lava pequena e escura em lobos (nao e disco), duas manchas acesas, e gotas de lava descendo o corpo."""
    H.frustum("root", "crust", (0, 0.0, -0.05), (0, 0.07, -0.05), (0.64, 0.54), (0.56, 0.46), sides=7)
    H.frustum("root", "crust", (0.44, 0.0, 0.32), (0.44, 0.05, 0.32), (0.32, 0.28), (0.26, 0.22), sides=6)
    H.frustum("root", "crust", (-0.4, 0.0, -0.42), (-0.4, 0.045, -0.42), (0.32, 0.26), (0.26, 0.2), sides=6)
    H.frustum("root", "lava", (0.44, 0.05, 0.32), (0.44, 0.08, 0.32), (0.17, 0.14), (0.1, 0.08), sides=5)
    for x, y, z, r in ((0.46, 0.8, 0.24, 0.15), (-0.48, 0.64, 0.16, 0.16), (0.1, 0.66, 0.48, 0.14), (-0.32, 0.74, -0.38, 0.15)):
        H.chain("base", "lava", [(x * 0.9, y + 0.32, z * 0.9), (x, y, z), (x * 0.98, y - 0.32, z * 0.98)],
                [(r * 0.4, r * 0.4), (r, r), (0.03, 0.03)], sides=5)


def arms():
    """Bracos: linguas grossas que saem do miolo, arqueiam a frente e fecham num punho de chama que lambe para cima."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.chain(arm, "mid", [(s * 0.42, 1.7, 0.02), (s * 0.86, 1.62, 0.14), (s * 0.96, 1.16, 0.3)],
                [(0.28, 0.26), (0.24, 0.22), (0.2, 0.2)], sides=6)
        H.frustum(fore, "dk", (s * 0.96, 1.16, 0.3), (s * 0.92, 0.9, 0.52), (0.2, 0.2), (0.2, 0.2), sides=6)
        H.chain(fore, "core", [(s * 0.92, 0.92, 0.5), (s * 0.9, 0.74, 0.82), (s * 0.88, 1.06, 1.06)],
                [(0.2, 0.2), (0.36, 0.34), (0.2, 0.18)], sides=6)
        H.frustum(fore, "mid", (s * 0.88, 1.04, 1.06), (s * 0.87, 1.46, 1.02), (0.2, 0.18), (0.02, 0.02), sides=4)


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


# grip: os punhos de chama adiantados medem como laminas; dito "maos nuas", o soco passa o attack_gate
H.build("u00F", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
