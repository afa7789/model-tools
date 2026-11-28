"""Troll Trapper (n01O): measured on artifacts/model-sheets/refs/n01O/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01O.py -- <out.glb>

Troll alto, magro e curvado na pose do papel fwd: dois cutelos nivelados à frente, um por punho (forearm.L / forearm.R),
lâminas deitadas; crista alta em faixas creme e carmim; boleadeira de três pesos pendurada no punho esquerdo; rede
enrolada nas costas.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # pele roxa, colete petróleo (o azul-marinho lia azul de time), ombreiras claras, crista creme e carmim
    "skin": 0x8A5A92, "skin_dk": 0x5E3C66, "chest": 0xB78FC9, "vest": 0x2B4048, "pauldron": 0x8E84A0, "trim": 0xC8A040,
    "sash": 0xC8561E, "wrap": 0xB5A173, "brace": 0x3A3A44, "brace_lt": 0x9C9EA8, "mohawk": 0xC0203C, "stripe": 0xEFE4C4,
    "eye": 0xFF9A1C, "tusk": 0xE6DCC0, "blade": 0xA4A8B4, "blade_dk": 0xE2DFD2, "grip": 0x3A3034, "rust": 0x8A4A2A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X, KNEE_Z = 1.2, 0.66, 0.22, 0.19, 0.24, 0.29, 0.07
WAIST, NECK, TOP = 1.46, 2.12, 2.76
SH_X, SH_Y = 0.5, 2.0
# pose do papel (idle_fwd / walk_fwd): os dois cutelos nivelados à frente, um em cada punho, lâminas deitadas (a câmera
# de partida vê a face larga); a boleadeira de três pesos pende do punho esquerdo
ELBOW = {"L": (0.66, 1.56, 0.02), "R": (-0.66, 1.56, 0.02)}
WRIST = {"L": (0.5, 1.5, 0.5), "R": (-0.5, 1.5, 0.5)}
CREST = [(0, 2.44, 0.36), (0, 2.9, 0.3), (0, 3.18, 0.08), (0, 3.14, -0.18), (0, 2.84, -0.4), (0, 2.42, -0.5)]
SKIRT_MID = 1.15


def hem(p):
    """A barra da tanga acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.frustum("head", "skin_dk", (0, 1.98, 0.08), (0, 2.2, 0.12), (0.18, 0.19), (0.15, 0.16), sides=6)    # pescoço fino, à frente
    H.frustum("head", "skin", (0, 2.12, 0.13), (0, 2.32, 0.13), (0.16, 0.19), (0.22, 0.23), sides=8)     # queixo -> maçãs
    H.frustum("head", "skin", (0, 2.32, 0.13), (0, 2.52, 0.1), (0.22, 0.23), (0.17, 0.19), sides=8)      # crânio que afina
    H.frustum("head", "skin_dk", (0, 2.4, 0.28), (0, 2.44, 0.38), (0.2, 0.05), (0.17, 0.03), sides=4)    # sobrancelha em aba
    H.frustum("head", "skin", (0, 2.34, 0.3), (0, 2.16, 0.52), (0.08, 0.08), (0.05, 0.05), sides=4)      # nariz longo de troll
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.1, 2.35, 0.3), (s * 0.11, 2.36, 0.36), (0.055, 0.03), (0.045, 0.025), sides=4)
        H.frustum("head", "tusk", (s * 0.1, 2.14, 0.3), (s * 0.13, 2.32, 0.4), (0.05, 0.05), (0.015, 0.015), sides=4)
        H.chain("head", "skin", [(s * 0.18, 2.4, 0.08), (s * 0.36, 2.5, 0.0), (s * 0.54, 2.62, -0.04)],
                [(0.08, 0.06), (0.06, 0.04), (0.02, 0.02)], sides=4)                                    # pointed ears
    # crista alta e larga em faixas creme e carmim (a peça de identidade: no centro, lê dos dois lados)
    radii = [(0.16, 0.1), (0.2, 0.19), (0.13, 0.21), (0.13, 0.21), (0.2, 0.18), (0.14, 0.1)]      # leque: larga na base, afina no alto
    for i, tone in enumerate(("stripe", "mohawk", "stripe", "mohawk", "stripe")):
        H.frustum("head", tone, CREST[i], CREST[i + 1], radii[i], radii[i + 1], sides=4)


def torso():
    """Tronco magro em cunha, inclinado à frente: colete petróleo aberto em V, gola alta, rede enrolada nas costas."""
    H.frustum("spine", "vest", (0, WAIST - 0.04, 0), (0, 1.98, 0.09), (0.25, 0.2), (0.47, 0.28), sides=8)
    H.frustum("spine", "vest", (0, 1.98, 0.09), (0, 2.18, 0.1), (0.47, 0.28), (0.25, 0.21), sides=8)
    H.frustum("spine", "chest", (0, 1.62, 0.22), (0, 2.1, 0.3), (0.05, 0.07), (0.19, 0.07), sides=4)        # open V of the chest
    for s in (-1, 1):       # lapelas do colete, um tom acima
        H.frustum("spine", "pauldron", (s * 0.1, 1.64, 0.25), (s * 0.27, 2.12, 0.32), (0.04, 0.04), (0.06, 0.05), sides=4)
    # rede enrolada atravessada nas costas, com duas amarras (enfeite das costas; o caçador de redes)
    H.frustum("spine", "wrap", (-0.36, 1.72, -0.3), (0.36, 1.96, -0.27), (0.13, 0.12), (0.13, 0.12), sides=6)
    for t in (0.25, 0.75):
        p = lerp((-0.36, 1.72, -0.3), (0.36, 1.96, -0.27), t)
        H.frustum("spine", "rust", lerp(p, (0.36, 1.96, -0.27), -0.08), lerp(p, (0.36, 1.96, -0.27), 0.08), (0.15, 0.14), (0.15, 0.14), sides=6)


def hips():
    H.frustum("pelvis", "sash", (0, WAIST - 0.14, 0), (0, WAIST + 0.06, 0), (0.3, 0.25), (0.28, 0.23), sides=8)
    H.frustum("pelvis", "skin", (0, 1.06, 0), (0, WAIST - 0.1, 0), (0.27, 0.22), (0.25, 0.21), sides=8)
    H.soft(H.frustum("pelvis", "vest", (0.02, 0.84, 0.24), (0, WAIST - 0.1, 0.2), (0.08, 0.03), (0.22, 0.045), sides=4), hem)      # loincloth front
    H.soft(H.frustum("pelvis", "vest", (-0.03, 0.82, -0.24), (0, WAIST - 0.1, -0.2), (0.12, 0.03), (0.25, 0.045), sides=4), hem)
    H.frustum("pelvis", "sash", (0, WAIST - 0.12, 0.25), (0, WAIST + 0.04, 0.24), (0.1, 0.05), (0.08, 0.04), sides=6)             # nó
    H.frustum("pelvis", "sash", (0.07, WAIST - 0.1, 0.27), (0.11, 1.12, 0.29), (0.06, 0.03), (0.035, 0.02), sides=4)              # knot tail
    H.frustum("pelvis", "sash", (-0.05, WAIST - 0.1, 0.27), (-0.1, 1.2, 0.28), (0.05, 0.03), (0.03, 0.02), sides=4)


def leg(s, side):
    """Perna longa e fina com joelho marcado, canela enfaixada e pé grande de dois dedos (escuro)."""
    hip, knee, ankle = (s * LEG_X, HIP + 0.06, 0), (s * KNEE_X, KNEE, KNEE_Z), (s * FOOT_X, ANKLE, 0)
    H.frustum(f"thigh.{side}", "skin", knee, hip, (0.125, 0.135), (0.18, 0.19), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (knee[0], KNEE - 0.09, KNEE_Z + 0.04), (knee[0], KNEE + 0.09, KNEE_Z + 0.05), (0.13, 0.11), (0.115, 0.09), sides=6)   # joelho
    H.frustum(f"shin.{side}", "wrap", lerp(ankle, knee, 0.2), lerp(ankle, knee, 0.92), (0.12, 0.125), (0.15, 0.155), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", lerp(ankle, knee, -0.1), lerp(ankle, knee, 0.24), (0.1, 0.105), (0.105, 0.11), sides=6)
    f = s * FOOT_X
    H.frustum(f"foot.{side}", "skin_dk", (f, 0.02, -0.12), (f, ANKLE + 0.02, -0.03), (0.15, 0.15), (0.12, 0.13), sides=6)       # calcanhar
    H.frustum(f"foot.{side}", "skin_dk", (f, 0.1, 0.0), (f, 0.07, 0.34), (0.15, 0.1), (0.2, 0.07), sides=6)                  # peito do pé
    for t in (-1, 1):
        H.frustum(f"foot.{side}", "skin_dk", (f + t * 0.1, 0.07, 0.3), (f + t * 0.13, 0.05, 0.54), (0.09, 0.07), (0.05, 0.04), sides=4)   # dedos


def arm(s, side):
    """Braço fino em duas cunhas com cotovelo marcado, ombreira em cunha caída, braçadeira em três faixas e mão grande."""
    elbow, wrist = ELBOW[side], WRIST[side]
    H.frustum(f"arm.{side}", "pauldron", (s * 0.2, 2.3, 0.06), (s * 0.63, 1.98, 0.02), (0.14, 0.22), (0.22, 0.27), sides=6)        # ombreira em cunha caída
    H.frustum(f"arm.{side}", "trim", (s * 0.63, 1.98, 0.02), (s * 0.7, 1.87, 0.02), (0.22, 0.28), (0.16, 0.22), sides=6)
    H.frustum(f"arm.{side}", "skin", (s * SH_X, SH_Y - 0.02, 0.02), elbow, (0.16, 0.17), (0.11, 0.12), sides=6)
    H.frustum(f"forearm.{side}", "skin", lerp(elbow, wrist, -0.16), lerp(elbow, wrist, 0.3), (0.13, 0.135), (0.12, 0.125), sides=6)   # cotovelo
    for i, tone in enumerate(("brace", "brace_lt", "brace")):                # braçadeira em três faixas largas
        r = 0.16 - i * 0.008
        H.frustum(f"forearm.{side}", tone, lerp(elbow, wrist, 0.25 + i * 0.2), lerp(elbow, wrist, 0.45 + i * 0.2), (r, r + 0.005), (r - 0.008, r - 0.003), sides=6)
    x, y, z = wrist
    H.frustum(f"forearm.{side}", "skin", (x, y, z - 0.08), (x, y - 0.01, z + 0.2), (0.17, 0.155), (0.15, 0.14), sides=6)            # punho fechado no cabo
    H.frustum(f"forearm.{side}", "skin_dk", (x - s * 0.1, y + 0.13, z - 0.02), (x - s * 0.08, y + 0.12, z + 0.2), (0.06, 0.05), (0.045, 0.04), sides=4)   # polegar


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def cleaver(s, side):
    """Cutelo/machete deitado: cabo escuro curto, lâmina larga afinada com gume chanfrado claro e ponta afiada."""
    x, y, z = WRIST[side]
    bone = "cleaver" if side == "R" else f"forearm.{side}"      # o direito é o arremessado (osso próprio)
    H.frustum(bone, "grip", (x, y + 0.02, z - 0.16), (x, y - 0.02, z + 0.3), (0.068, 0.062), (0.065, 0.058), sides=4)
    H.frustum(bone, "rust", (x - s * 0.09, y + 0.04, z + 0.2), (x - s * 0.22, y + 0.09, z + 0.22), (0.042, 0.036), (0.036, 0.030), sides=4)
    bx = x + s * 0.12
    H.frustum(bone, "blade", (bx, y - 0.02, z + 0.28), (bx, y - 0.09, z + 0.95), (0.19, 0.030), (0.25, 0.022), sides=4)
    H.frustum(bone, "blade_dk", (bx + s * 0.23, y - 0.02, z + 0.30), (bx + s * 0.29, y - 0.09, z + 0.95), (0.065, 0.016), (0.07, 0.011), sides=4)   # gume fino
    H.frustum(bone, "blade", (bx - s * 0.02, y - 0.09, z + 0.94), (bx - s * 0.09, y - 0.10, z + 1.05), (0.23, 0.020), (0.09, 0.008), sides=4)       # ponta chanfrada
    H.frustum(bone, "blade_dk", (bx + s * 0.27, y - 0.09, z + 0.94), (bx + s * 0.05, y - 0.10, z + 1.06), (0.065, 0.011), (0.035, 0.006), sides=4)


def bolas():
    """Boleadeira: três pesos creme grandes em gota, pendurados do punho esquerdo, para fora do vulto do corpo."""
    x, y, z = WRIST["L"]
    for dx, dz, drop in ((0.5, -0.1, 0.5), (0.36, -0.42, 0.72), (0.62, -0.5, 0.98)):
        H.frustum("forearm.L", "wrap", (x + 0.1, y - 0.1, z - 0.1), (x + dx, y - drop, z + dz), (0.04, 0.04), (0.04, 0.04), sides=4)
        H.frustum("forearm.L", "stripe", (x + dx, y - drop - 0.26, z + dz), (x + dx, y - drop - 0.1, z + dz), (0.11, 0.11), (0.17, 0.17), sides=6)
        H.frustum("forearm.L", "stripe", (x + dx, y - drop - 0.1, z + dz), (x + dx, y - drop + 0.06, z + dz), (0.17, 0.17), (0.08, 0.08), sides=6)


def make():
    head()
    torso()
    hips()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
        cleaver(s, side)
    bolas()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


THROWN = [("cleaver", "forearm.R", WRIST["R"], (WRIST["R"][0], WRIST["R"][1], WRIST["R"][2] + 0.6))]
H.build("n01O", "biped", PALETTE, make, joints(), extras=THROWN, thrown="cleaver", hand="L:still;R:0.1,1,-0.1")        # as lâminas apontam à frente; a boleadeira não é a arma
