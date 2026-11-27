"""Crusader (h03B): cavaleiro com cutelo sobre cavalo, medido em artifacts/model-sheets/refs/h03B/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h03B.py -- <out.glb>

Escala da prancha: ~408 px por metro (chao y=918 px, cavalo com o dorso a 1.26 m).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "horse": 0x9E7446, "horse_dk": 0x7E5A36, "mane": 0x2E2A2C, "mask": 0x4A4E57, "muzzle": 0x6B4A33,
    "eye": 0xC98B3C, "hoof": 0x35302F, "coat": 0x5E1D3A, "coat_dk": 0x47172E, "pad": 0xD9A030,     # casaco vinho (carmim lia vermelho de time)
    "leather": 0x5E4330, "breech": 0x5A4231, "boot": 0x2B2625, "iron": 0x8A8C92,
    "skin": 0xD0906E, "helmet": 0xCDD3DD, "steel_dk": 0x4A4E57, "wood": 0x6B4A33,
    "cream": 0xEADCB6, "cream_dk": 0xB9A478, "cross": 0x3A2230, "blade": 0xB4BAC4, "bevel": 0xE2E6EC, "spine": 0x55595F, "hem": 0x6E3A48,                # manta creme com cruz escura; cutelo claro
    "sock": 0x3E2C20, "mask_lt": 0x6A6E78,                                                          # canelas escuras (pés escuros), placa da testeira
}

BACK = 1.26                      # altura do dorso
HIND_Z, FORE_Z = -0.48, 0.5      # pernas
SEAT = (0.0, 1.25, 0.06)
# papel rider (idle_rider / walk_rider seguram os braços do cavaleiro no descanso): o braço direito é modelado NA POSE,
# arma erguida à frente; rider.arm.R / rider.forearm.R vão ao cotovelo e ao pulso por joints
ELBOW_R, HAND_R = (-0.57, 1.49, 0.0), (-0.52, 1.74, 0.3)
CROSS_Z = -0.4                   # a cruz da manta: uma faixa que passa por cima da garupa e desce os dois flancos


def neck_w(p):
    """O pescoco acompanha o tronco na base e a cabeca no topo."""
    w = min(1.0, max(0.0, (p[2] - 0.5) / 0.42))
    return {"spine.2": 1 - w, "head": w}


def mount():
    # tronco: garupa (spine.1) e peito fundo (spine.2)
    H.frustum("spine.1", "horse", (0, 0.97, -0.64), (0, 0.96, 0.02), (0.25, 0.29), (0.235, 0.3), sides=8)
    H.frustum("spine.1", "horse", (0, 0.99, -0.78), (0, 0.97, -0.62), (0.17, 0.2), (0.25, 0.29), sides=8)      # garupa arredondada
    H.frustum("spine.2", "horse", (0, 0.96, -0.02), (0, 0.95, 0.62), (0.235, 0.3), (0.22, 0.31), sides=8)
    H.frustum("spine.2", "horse", (0, 0.9, 0.5), (0, 0.9, 0.72), (0.2, 0.3), (0.12, 0.2), sides=8)
    # pescoço arqueado em dois troncos (fundo na base, fino na nuca), crina em crista
    for part in H.chain("spine.2", "horse", [(0, 1.02, 0.46), (0, 1.27, 0.76), (0, 1.43, 0.95)], [(0.17, 0.24), (0.12, 0.17), (0.09, 0.12)], sides=8):
        H.soft(part, neck_w)
    for part in H.chain("spine.2", "mane", [(0, 1.26, 0.36), (0, 1.47, 0.68), (0, 1.6, 0.92)], [(0.045, 0.07), (0.05, 0.08), (0.035, 0.05)], sides=4):
        H.soft(part, neck_w)
    # cauda preta pendurada
    H.frustum("tail.1", "mane", (0, 1.16, -0.6), (0, 0.9, -0.8), (0.07, 0.09), (0.09, 0.1), sides=6)
    H.frustum("tail.2", "mane", (0, 0.9, -0.8), (0, 0.5, -0.86), (0.09, 0.1), (0.05, 0.07), sides=6)
    horse_head()
    caparison()
    legs()


def horse_head():
    """Cabeça em dois troncos (crânio largo nos olhos, focinho que afina), ganacha por baixo, testeira de ferro em
    planos com a placa da testa um tom acima, narinas, orelhas."""
    poll, brow, nose = (0, 1.52, 0.93), (0, 1.39, 1.04), (0, 1.17, 1.2)
    H.chain("head", "horse", [poll, brow, nose], [(0.1, 0.12), (0.115, 0.135), (0.07, 0.09)], sides=6)
    H.frustum("head", "horse", (0, 1.36, 0.95), (0, 1.2, 1.1), (0.095, 0.1), (0.06, 0.05), sides=6)               # ganacha
    H.chain("head", "mask", [(0, 1.5, 0.95), (0, 1.395, 1.045), (0, 1.24, 1.155)], [(0.11, 0.13), (0.125, 0.145), (0.088, 0.108)], sides=6)
    H.frustum("head", "mask_lt", (0, 1.53, 1.0), (0, 1.3, 1.19), (0.07, 0.03), (0.045, 0.03), sides=4)            # placa da testa
    H.frustum("head", "muzzle", (0, 1.23, 1.16), (0, 1.13, 1.25), (0.088, 0.1), (0.07, 0.07), sides=6)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.12, 1.39, 1.03), (s * 0.135, 1.41, 1.05), (0.025, 0.03), (0.02, 0.025), sides=4)
        H.frustum("head", "horse", (s * 0.07, 1.51, 0.93), (s * 0.085, 1.74, 0.9), (0.045, 0.035), (0.012, 0.012), sides=4)
        H.frustum("head", "mane", (s * 0.045, 1.15, 1.23), (s * 0.05, 1.14, 1.26), (0.02, 0.025), (0.015, 0.02), sides=4)   # narina


def caparison():
    """Manta creme cobrindo a garupa, sem cantos de caixa: topo em octógono chanfrado, flancos em trapézio que afinam
    para a barra, cantos chanfrados, faixa de dobra um tom abaixo, barra vinho escura com um recorte no meio, traseira
    em bico. UMA cruz grande por lado (a haste passa por cima da garupa). Sela e manta da sela à frente."""
    H.frustum("spine.1", "cream", (0, BACK - 0.02, -0.4), (0, BACK + 0.08, -0.4), (0.37, 0.42), (0.27, 0.34), sides=8)
    H.frustum("spine.1", "cross", (0, BACK + 0.06, CROSS_Z), (0, BACK + 0.105, CROSS_Z), (0.29, 0.12), (0.27, 0.11), sides=4)
    H.frustum("spine.1", "cream_dk", (0, BACK + 0.04, -0.74), (0, 0.98, -0.8), (0.3, 0.03), (0.26, 0.03), sides=4)        # traseira
    H.frustum("spine.1", "hem", (0, 0.99, -0.8), (0, 0.8, -0.81), (0.26, 0.032), (0.08, 0.03), sides=4)                   # bico da traseira
    H.frustum("spine.2", "cream", (0, BACK - 0.015, 0.0), (0, BACK + 0.035, 0.0), (0.27, 0.32), (0.23, 0.28), sides=8)
    H.frustum("spine.2", "leather", (0, BACK + 0.025, -0.02), (0, BACK + 0.095, -0.02), (0.16, 0.21), (0.13, 0.18), sides=6)    # sela
    H.frustum("spine.2", "leather", (0, BACK + 0.06, -0.2), (0, BACK + 0.17, -0.24), (0.13, 0.04), (0.1, 0.03), sides=4)       # arção de trás
    for s in (-1, 1):
        H.frustum("spine.1", "cream", (s * 0.31, BACK + 0.05, -0.4), (s * 0.37, 0.86, -0.4), (0.03, 0.37), (0.03, 0.3), sides=4)        # flanco em trapézio
        H.frustum("spine.1", "cream_dk", (s * 0.325, 1.2, -0.4), (s * 0.34, 1.13, -0.4), (0.04, 0.355), (0.04, 0.345), sides=4)         # faixa de dobra
        for half in (-1, 1):        # barra escura em dois bicos (recorte no meio)
            z = -0.4 + half * 0.16
            H.frustum("spine.1", "hem", (s * 0.372, 0.9, z), (s * 0.385, 0.74, z + half * 0.02), (0.034, 0.15), (0.034, 0.05), sides=4)
        for z0, z1 in ((-0.77, -0.84), (-0.03, 0.04)):      # cantos chanfrados entre o flanco e a frente/traseira
            H.frustum("spine.1", "cream_dk", (s * 0.3, BACK + 0.04, z0), (s * 0.27, 0.98, z1), (0.06, 0.05), (0.03, 0.03), sides=4)
        H.frustum("spine.1", "cross", (s * 0.325, BACK + 0.07, CROSS_Z), (s * 0.378, 0.9, CROSS_Z), (0.03, 0.105), (0.03, 0.105), sides=4)    # haste
        H.frustum("spine.1", "cross", (s * 0.345, 1.1, CROSS_Z), (s * 0.362, 0.97, CROSS_Z), (0.036, 0.26), (0.036, 0.25), sides=4)           # braço
        H.frustum("spine.2", "cream_dk", (s * 0.255, 1.24, 0.0), (s * 0.27, 0.88, 0.0), (0.022, 0.3), (0.022, 0.2), sides=4)
        H.frustum("spine.2", "leather", (s * 0.262, 1.24, 0.0), (s * 0.266, 1.12, 0.0), (0.022, 0.3), (0.022, 0.3), sides=4)


def legs():
    """Pernas em cunhas com joelho/jarrete e boleto marcados; canelas em castanho escuro e cascos em carvão (pés
    escuros: antes eram de valor médio com casco claro)."""
    for s, front, hind in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z in ((front, FORE_Z), (hind, HIND_Z)):
            fwd = tag == front
            top = (0.1, 0.17) if fwd else (0.11, 0.24)
            x, bend = s * 0.13, (0.015 if fwd else -0.035)
            H.frustum(f"{tag}.upper", "horse", (s * 0.17, 1.02 if fwd else 1.08, z), (x, 0.52, z + bend), top, (0.06, 0.08), sides=6)
            H.frustum(f"{tag}.lower", "horse_dk", (x, 0.6, z + bend), (x, 0.46, z + bend), (0.068, 0.088), (0.06, 0.075), sides=6)     # joelho / jarrete
            H.frustum(f"{tag}.lower", "sock", (x, 0.5, z + bend), (x, 0.2, z), (0.058, 0.07), (0.048, 0.058), sides=6)                  # canela
            H.frustum(f"{tag}.lower", "sock", (x, 0.22, z), (x, 0.1, z + 0.01), (0.05, 0.06), (0.062, 0.075), sides=6)                  # boleto
            H.frustum(f"{tag}.lower", "hoof", (x, 0.1, z + 0.01), (x, 0.0, z + 0.02), (0.062, 0.075), (0.078, 0.1), sides=6)


def rider_body():
    """Tronco que afina dos ombros à cintura, cinto com fivela, bandoleira, gola; saia do casaco sobre a sela."""
    H.frustum("rider.spine", "coat", (0, 1.25, 0.06), (0, 1.5, 0.06), (0.2, 0.15), (0.2, 0.135), sides=8)
    H.frustum("rider.spine", "coat", (0, 1.5, 0.06), (0, 1.72, 0.06), (0.2, 0.135), (0.28, 0.16), sides=8)
    H.frustum("rider.spine", "coat", (0, 1.72, 0.06), (0, 1.8, 0.06), (0.28, 0.16), (0.15, 0.12), sides=8)        # ombros caídos
    H.frustum("rider.spine", "leather", (0, 1.37, 0.06), (0, 1.45, 0.06), (0.215, 0.158), (0.212, 0.152), sides=8)
    H.frustum("rider.spine", "pad", (0, 1.37, 0.21), (0, 1.45, 0.205), (0.05, 0.02), (0.05, 0.02), sides=4)        # fivela
    H.frustum("rider.spine", "leather", (0.2, 1.74, 0.2), (-0.17, 1.46, 0.2), (0.04, 0.025), (0.04, 0.025), sides=4)     # bandoleira
    H.frustum("rider.spine", "leather", (0.2, 1.74, -0.09), (-0.17, 1.46, -0.08), (0.04, 0.025), (0.04, 0.025), sides=4)
    H.frustum("rider.spine", "coat_dk", (0, 1.72, 0.06), (0, 1.86, 0.07), (0.15, 0.14), (0.12, 0.12), sides=8)
    # saia do casaco sobre a sela e os flancos, com barra de couro
    H.frustum("spine.2", "coat", (0, 1.3, 0.04), (0, 0.97, 0.04), (0.25, 0.2), (0.36, 0.27), sides=8)
    H.frustum("spine.2", "leather", (0, 1.0, 0.04), (0, 0.9, 0.04), (0.37, 0.275), (0.385, 0.29), sides=8)
    H.frustum("spine.2", "coat_dk", (0, 1.28, -0.16), (0, 0.98, -0.24), (0.05, 0.03), (0.07, 0.03), sides=4)       # racha de trás


def rider_head():
    """Capacete de aço em planos (aba, copa em dois degraus, guarda-nuca), rosto, barba em cunha, cabelo."""
    H.frustum("rider.head", "skin", (0, 1.76, 0.07), (0, 1.94, 0.07), (0.095, 0.105), (0.105, 0.115), sides=6)
    H.frustum("rider.head", "mane", (0, 1.87, 0.15), (0, 1.7, 0.2), (0.095, 0.045), (0.05, 0.03), sides=4)          # barba em cunha
    H.frustum("rider.head", "mane", (0, 1.94, -0.02), (0, 1.76, -0.05), (0.115, 0.07), (0.1, 0.05), sides=4)        # cabelo na nuca
    H.frustum("rider.head", "iron", (0, 1.96, -0.06), (0, 1.86, -0.16), (0.16, 0.05), (0.18, 0.03), sides=4)        # guarda-nuca
    H.frustum("rider.head", "helmet", (0, 1.9, 0.06), (0, 1.95, 0.06), (0.2, 0.22), (0.17, 0.185), sides=8)         # aba
    H.frustum("rider.head", "helmet", (0, 1.95, 0.06), (0, 2.04, 0.055), (0.16, 0.175), (0.12, 0.13), sides=8)      # copa
    H.frustum("rider.head", "helmet", (0, 2.04, 0.055), (0, 2.075, 0.055), (0.12, 0.13), (0.05, 0.06), sides=8)


def rider_arms():
    """Braços de cruzado de armadura (grossos: um terço do tronco cada), saindo de dentro das ombreiras ocre em cunha
    (sem quina de 90 graus), cotovelo marcado, mão direita fechada no cabo do cutelo, esquerda nas rédeas."""
    for s in (-1, 1):
        H.frustum("rider.spine", "pad", (s * 0.15, 1.83, 0.06), (s * 0.3, 1.76, 0.06), (0.05, 0.14), (0.11, 0.17), sides=6)
        H.frustum("rider.spine", "pad", (s * 0.3, 1.76, 0.06), (s * 0.4, 1.62, 0.06), (0.11, 0.17), (0.09, 0.13), sides=6)      # a ombreira desce sobre o braço
    H.frustum("rider.arm.R", "coat", (-0.29, 1.7, 0.06), ELBOW_R, (0.11, 0.115), (0.09, 0.095), sides=6)
    H.frustum("rider.arm.L", "coat", (0.29, 1.7, 0.06), (0.36, 1.33, 0.08), (0.11, 0.115), (0.09, 0.095), sides=6)
    H.frustum("rider.forearm.L", "coat", (0.37, 1.3, 0.06), (0.25, 1.38, 0.24), (0.095, 0.095), (0.075, 0.075), sides=6)
    H.frustum("rider.forearm.L", "leather", (0.26, 1.375, 0.22), (0.22, 1.395, 0.29), (0.08, 0.08), (0.078, 0.078), sides=6)
    H.frustum("rider.forearm.L", "skin", (0.22, 1.395, 0.29), (0.17, 1.41, 0.4), (0.07, 0.075), (0.055, 0.06), sides=5)
    H.frustum("rider.forearm.R", "coat", (-0.575, 1.46, -0.03), (-0.535, 1.66, 0.2), (0.095, 0.095), (0.075, 0.075), sides=6)
    H.frustum("rider.forearm.R", "leather", (-0.54, 1.64, 0.18), (-0.53, 1.69, 0.24), (0.08, 0.08), (0.078, 0.078), sides=6)
    H.frustum("rider.forearm.R", "skin", (-0.535, 1.67, 0.2), (-0.512, 1.775, 0.37), (0.075, 0.08), (0.07, 0.075), sides=5)     # punho fechado em volta do cabo
    for s in (-1, 1):       # rédeas: da mão esquerda à boca do cavalo
        rein = H.frustum("spine.2", "leather", (0.17, 1.41, 0.4), (s * 0.1, 1.22, 1.14), (0.018, 0.022), (0.014, 0.018), sides=4)
        H.soft(rein, neck_w)


def rider_legs():
    for s in (-1, 1):
        H.frustum("spine.2", "breech", (s * 0.17, 1.25, 0.0), (s * 0.28, 1.0, 0.22), (0.1, 0.12), (0.08, 0.09), sides=6)
        H.frustum("spine.2", "breech", (s * 0.28, 1.05, 0.2), (s * 0.285, 0.95, 0.24), (0.09, 0.1), (0.08, 0.09), sides=6)       # joelho
        H.frustum("spine.2", "boot", (s * 0.28, 1.02, 0.22), (s * 0.3, 0.7, 0.08), (0.08, 0.09), (0.065, 0.07), sides=6)
        H.frustum("spine.2", "boot", (s * 0.3, 0.7, 0.04), (s * 0.3, 0.66, 0.26), (0.07, 0.05), (0.055, 0.03), sides=4)
        H.frustum("spine.2", "iron", (s * 0.3, 0.63, 0.0), (s * 0.3, 0.63, 0.27), (0.075, 0.015), (0.065, 0.015), sides=4)


def cleaver():
    """Cutelo retangular largo, erguido à frente por cima do pescoço do cavalo, com a face quase deitada (a câmera de
    partida a vê larga dos dois lados): face em aço médio, bisel CLARO ao longo do fio, dorso escuro e grosso em
    relevo, furo perto da ponta. Não é mais uma laje de uma cor só."""
    p0, p1, wide = (-0.5, 1.8, 0.44), (-0.47, 2.02, 1.24), (-0.46, -0.13, 0.03)

    def off(p, k):
        return tuple(a + k * b for a, b in zip(p, wide))

    H.frustum("rider.forearm.R", "wood", (-0.538, 1.63, 0.12), p0, (0.04, 0.04), (0.045, 0.045), sides=4)
    H.frustum("rider.forearm.R", "spine", (-0.5, 1.785, 0.4), (-0.5, 1.81, 0.46), (0.07, 0.07), (0.07, 0.07), sides=4)      # guarda
    H.panel("rider.forearm.R", "blade", [p0, p1, off(p1, 0.72), off(p0, 0.72)], thickness=0.09)
    H.panel("rider.forearm.R", "bevel", [off(p0, 0.7), off(p1, 0.7), off(p1, 1.0), off(p0, 1.0)], thickness=0.05)           # bisel do fio
    H.frustum("rider.forearm.R", "spine", p0, p1, (0.06, 0.075), (0.05, 0.06), sides=4)                                     # dorso grosso
    hole = tuple(a + 0.86 * (b - a) + 0.3 * w for a, b, w in zip(p0, p1, wide))
    H.frustum("rider.forearm.R", "spine", (hole[0], hole[1] - 0.06, hole[2]), (hole[0], hole[1] + 0.06, hole[2]), (0.045, 0.045), (0.045, 0.045), sides=6)


def make():
    mount()
    with H.riding():
        rider_body()
        rider_head()
        rider_arms()
        rider_legs()
        with H.held():
            cleaver()


def joints():
    out = {"head": ((0, 1.3, 0.7), (0, 1.4, 1.1)),
           "tail.1": ((0, 1.16, -0.6), (0, 0.9, -0.8)), "tail.2": ((0, 0.9, -0.8), (0, 0.5, -0.86)),
           "rider.spine": (SEAT, (0, 1.74, 0.06)), "rider.head": ((0, 1.74, 0.06), (0, 2.08, 0.06))}
    for s, side, f, h in ((1, "L", "leg1", "leg3"), (-1, "R", "leg2", "leg4")):
        for tag, z in ((f, FORE_Z), (h, HIND_Z)):
            out[f"{tag}.upper"] = ((s * 0.17, 1.0, z), (s * 0.13, 0.55, z))
            out[f"{tag}.lower"] = ((s * 0.13, 0.55, z), (s * 0.13, 0.06, z))
        out[f"rider.arm.{side}"] = ((s * 0.27, 1.7, 0.06), (s * 0.34, 1.33, 0.06))
        out[f"rider.forearm.{side}"] = ((s * 0.34, 1.33, 0.06), (s * 0.34, 1.08, 0.06))
    out["rider.arm.R"] = ((-0.27, 1.7, 0.06), ELBOW_R)
    out["rider.forearm.R"] = (ELBOW_R, HAND_R)
    return out


# playtest alpha-19 ("humanoide muito pequeno" na montaria): o cavaleiro cresce 1.3x em volta do assento, a montaria não
RIDER_K = 1.3
# a pegada medida (anim_refresh.grips) pega o canto do FIO do cutelo largo, não a ponta do dorso: o golpe saía de lado
H.build("h03B", "mounted", PALETTE, make, joints(), rider=RIDER_K, hand="R:-0.08,0.75,0.18")
