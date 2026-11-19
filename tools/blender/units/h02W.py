"""Lesser Elemental Of Water (h02W): medido em artifacts/model-sheets/refs/h02W/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02W.py -- <out.glb>

Escala da prancha: 0.00343 m por pixel (prancha mostrada a 1932 px; figura de ~2.45 m); frente = direita no perfil.
Camera de partida: so a onda (sem tronco musculoso, sem anel de base), crista alta que quebra a frente em espuma,
bracos em clava longos. Verde-agua claro: o mais claro dos tres de agua (h02X medio e cinza, h02Y escuro).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # verde-agua claro, fora do azul de time; topo em espuma quase branca, clavas e pe mais escuros
    "body": 0x7FE8CC, "body_dk": 0x3DB8A4, "foot": 0x12A07E, "club": 0x12A07E, "foam": 0xF1FAF2, "curl": 0x00C878,
    "lt": 0xC9F7E6,
}

SH_X = 0.66
ARM_Z = 0.0

# a onda de perfil: (y, z) e (meia largura, meia espessura) de cada anel; sobe, arqueia e quebra a frente
WAVE = [((0.0, 0.0), (0.52, 0.46)), ((0.34, 0.0), (0.42, 0.4)), ((0.8, -0.04), (0.38, 0.38)),
        ((1.3, -0.14), (0.48, 0.36)), ((1.75, -0.2), (0.58, 0.36)), ((2.1, -0.16), (0.52, 0.32)),
        ((2.36, 0.0), (0.44, 0.26)), ((2.42, 0.36), (0.4, 0.22)), ((2.32, 0.66), (0.36, 0.19)),
        ((2.02, 0.9), (0.28, 0.14))]
WAVE_BONES = ["base", "base", "spine", "spine", "head", "head", "head", "head", "head"]
WAVE_TONES = ["foot", "body_dk", "body", "curl", "curl", "curl", "body", "body", "body"]     # lombo esmeralda: acento


def wave():
    """O corpo inteiro e a onda: pe escuro, fita larga que sobe, crista em balanco a frente."""
    for i, (bone, tone) in enumerate(zip(WAVE_BONES, WAVE_TONES)):
        (ya, za), ra = WAVE[i]
        (yb, zb), rb = WAVE[i + 1]
        H.frustum(bone, tone, (0, ya, za), (0, yb, zb), ra, rb, sides=8)
    H.frustum("spine", "lt", (0, 0.85, 0.28), (0, 1.7, 0.12), (0.14, 0.05), (0.26, 0.05), sides=4)    # veio claro
    H.frustum("head", "curl", (0, 2.2, 0.2), (0, 1.9, 0.72), (0.3, 0.1), (0.22, 0.1), sides=6)        # oco da crista


def foam():
    """Espuma grossa: labio em cima da crista e o rolo largo que quebra a frente, passando do corpo."""
    H.chain("head", "foam", [(0, 2.47, 0.05), (0, 2.43, 0.62), (0, 2.1, 1.04), (0, 1.66, 1.02)],
            [(0.32, 0.13), (0.46, 0.2), (0.48, 0.26), (0.3, 0.17)], sides=6)


def wake():
    """Esteira para tras: diz para onde ela vai e poe o corpo no meio do disco."""
    H.chain("base", "body_dk", [(0, 0.5, -0.2), (0, 0.3, -0.6), (0, 0.14, -0.95), (0, 0.06, -1.25)],
            [(0.36, 0.3), (0.32, 0.22), (0.2, 0.12), (0.03, 0.03)], sides=6)


def arms():
    """Bracos em clava: ombro fino que sai da fita e engrossa ate a ponta, quase no chao."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.chain(arm, "body", [(s * 0.46, 1.74, -0.1), (s * 0.7, 1.42, 0.08), (s * 0.8, 1.05, 0.2)],
                [(0.2, 0.2), (0.19, 0.19), (0.18, 0.18)], sides=6)
        H.chain(fore, "club", [(s * 0.8, 1.08, 0.2), (s * 0.88, 0.62, 0.42), (s * 0.88, 0.2, 0.56)],
                [(0.2, 0.2), (0.34, 0.34), (0.26, 0.28)], sides=6)


def make():
    wave()
    foam()
    wake()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.6, ARM_Z), (s * SH_X, 1.05, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.05, ARM_Z), (s * SH_X, 0.55, ARM_Z))
    return out


# grip: as clavas pendem a frente e medem como laminas; dito "maos nuas", o soco volta a passar o attack_gate
H.build("h02W", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
