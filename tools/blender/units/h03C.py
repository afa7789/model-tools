"""Paladin (h03C): cavaleiro de capacete de aco, ombreiras de oliva, facao e estandarte nas costas, sobre cavalo robusto.

    blender -b --factory-startup -P tools/blender/units/h03C.py -- <out.glb>

Base de h03B (Crusader); cavalo mais fundo e grosso, cavaleiro aumentado alem da prancha (assento->capacete ~47 % da altura).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "horse": 0x7E5230, "horse_dk": 0x5E3C24, "mane": 0x2E2A2C, "muzzle": 0x5A3A26,
    "eye": 0xE0A040, "hoof": 0x302A28, "coat": 0x3F4529, "coat_dk": 0x30351F, "olive": 0x5E6234, "pad": 0xC9A23C,
    "leather": 0x5E4330, "boot": 0x2B2625, "iron": 0x8A8C92, "skin": 0xD0906E,
    "helmet": 0xB4BAC4, "steel": 0x9CA4B2, "bevel": 0xE4E8EE, "steel_dk": 0x4A4E57, "wood": 0x6B4A33, "wrap": 0x3E2C20,      # face da lâmina em aço médio (clara, fundia com a barda dourada clara no repouso), bisel claro no fio, dorso escuro
    "gold": 0xDC9C12, "gold_lt": 0xF0C234, "gold_dk": 0x8E5E12,       # barda dourada: o separador do par h03B/h03C
    "banner": 0x8B2BD6, "band": 0xF2D262,                              # pano do estandarte violeta (solta do dourado da barda), faixa ouro claro
}

BACK = 1.26
HIND_Z, FORE_Z = -0.5, 0.52
SEAT = (0.0, 1.22, 0.06)
TOP = 2.46
# papel rider (idle_rider / walk_rider seguram os braços do cavaleiro no descanso): o braço direito é modelado NA POSE,
# arma erguida à frente; rider.arm.R / rider.forearm.R vão ao cotovelo e ao pulso por joints
ELBOW_R, HAND_R = (-0.75, 1.56, -0.02), (-0.7, 1.84, 0.32)
POLE_Z = -0.46       # a haste do estandarte: atrás do guarda-nuca do cavaleiro crescido (RIDER_K), com folga para o aceno da cabeça


def neck_w(p):
    w = min(1.0, max(0.0, (p[2] - 0.5) / 0.42))
    return {"spine.2": 1 - w, "head": w}


def body():
    H.frustum("spine.1", "horse", (0, 0.98, -0.7), (0, 0.98, 0.0), (0.27, 0.31), (0.32, 0.34), sides=8)
    H.frustum("spine.1", "horse", (0, 1.0, -0.84), (0, 0.98, -0.68), (0.18, 0.21), (0.27, 0.31), sides=8)        # garupa arredondada
    H.frustum("spine.2", "horse", (0, 0.97, -0.02), (0, 0.97, 0.66), (0.32, 0.34), (0.27, 0.36), sides=8)
    H.frustum("spine.2", "horse", (0, 0.92, 0.5), (0, 0.95, 0.8), (0.27, 0.34), (0.15, 0.22), sides=8)
    # pescoço arqueado em dois troncos, coberto pelo crinete dourado; crista escura
    neck = [(0, 1.03, 0.46), (0, 1.28, 0.78), (0, 1.44, 0.97)]
    for part in H.chain("spine.2", "horse", neck, [(0.21, 0.28), (0.15, 0.2), (0.11, 0.14)], sides=8):
        H.soft(part, neck_w)
    crinet = [(0, 1.08, 0.48), (0, 1.31, 0.77), (0, 1.46, 0.95)]
    for part in H.chain("spine.2", "gold", crinet, [(0.225, 0.29), (0.165, 0.215), (0.125, 0.155)], sides=8):      # crinete
        H.soft(part, neck_w)
    for part in H.chain("spine.2", "gold_dk", [(0, 1.28, 0.38), (0, 1.5, 0.7), (0, 1.63, 0.92)], [(0.06, 0.08), (0.065, 0.09), (0.045, 0.06)], sides=4):
        H.soft(part, neck_w)
    H.frustum("spine.2", "gold", (0, 0.93, 0.46), (0, 0.96, 0.82), (0.3, 0.37), (0.17, 0.25), sides=8)                          # peitoral
    H.soft(H.frustum("spine.2", "gold_dk", (0, 1.0, 0.62), (0, 1.0, 0.72), (0.29, 0.36), (0.28, 0.36), sides=8), neck_w)


def head():
    """Cabeça em dois troncos com ganacha, testeira dourada em planos com placa clara na testa, narinas, orelhas."""
    poll, brow, nose = (0, 1.53, 0.94), (0, 1.39, 1.06), (0, 1.15, 1.24)
    H.chain("head", "horse", [poll, brow, nose], [(0.125, 0.145), (0.145, 0.165), (0.09, 0.115)], sides=6)
    H.frustum("head", "horse", (0, 1.36, 0.96), (0, 1.18, 1.12), (0.115, 0.12), (0.075, 0.06), sides=6)           # ganacha
    H.chain("head", "gold", [(0, 1.51, 0.96), (0, 1.395, 1.065), (0, 1.23, 1.19)], [(0.135, 0.155), (0.155, 0.175), (0.108, 0.13)], sides=6)
    H.frustum("head", "gold_lt", (0, 1.55, 1.01), (0, 1.3, 1.22), (0.085, 0.035), (0.055, 0.035), sides=4)        # placa da testa
    H.frustum("head", "muzzle", (0, 1.23, 1.19), (0, 1.1, 1.3), (0.105, 0.12), (0.085, 0.085), sides=6)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.15, 1.39, 1.05), (s * 0.165, 1.41, 1.07), (0.03, 0.036), (0.024, 0.03), sides=4)
        H.frustum("head", "horse", (s * 0.08, 1.52, 0.94), (s * 0.1, 1.78, 0.9), (0.055, 0.045), (0.014, 0.014), sides=4)
        H.frustum("head", "mane", (s * 0.055, 1.12, 1.28), (s * 0.06, 1.11, 1.31), (0.024, 0.03), (0.018, 0.024), sides=4)   # narina
    H.frustum("tail.1", "mane", (0, 1.16, -0.68), (0, 0.9, -0.9), (0.09, 0.11), (0.11, 0.12), sides=6)
    H.frustum("tail.2", "mane", (0, 0.9, -0.9), (0, 0.45, -0.98), (0.11, 0.12), (0.06, 0.08), sides=6)


def tack():
    """Barda dourada em PLACAS chanfradas (não lajes): garupeira em octógono com espinha, cada flanco em duas placas
    sobrepostas (a de cima ouro, a de baixo ouro escuro: a faixa de meio-tom) com barra em bicos, traseira em bico,
    manta dourada sob a sela."""
    H.frustum("spine.1", "gold_lt", (0, BACK + 0.01, -0.42), (0, BACK + 0.11, -0.42), (0.39, 0.42), (0.28, 0.33), sides=8)
    H.frustum("spine.1", "gold_dk", (0, BACK + 0.09, -0.42), (0, BACK + 0.14, -0.42), (0.08, 0.34), (0.05, 0.3), sides=4)       # espinha
    H.frustum("spine.1", "gold", (0, BACK + 0.07, -0.78), (0, 0.98, -0.86), (0.33, 0.03), (0.28, 0.03), sides=4)
    H.frustum("spine.1", "gold_dk", (0, 0.99, -0.86), (0, 0.78, -0.88), (0.28, 0.032), (0.08, 0.03), sides=4)                   # traseira em bico
    H.frustum("spine.2", "gold", (0, BACK - 0.01, -0.02), (0, BACK + 0.05, -0.02), (0.39, 0.4), (0.33, 0.34), sides=8)
    H.frustum("spine.2", "leather", (0, BACK + 0.03, -0.02), (0, BACK + 0.11, -0.02), (0.2, 0.24), (0.16, 0.2), sides=6)       # sela
    H.frustum("spine.2", "leather", (0, BACK + 0.07, -0.22), (0, BACK + 0.2, -0.27), (0.16, 0.045), (0.12, 0.035), sides=4)    # arção de trás
    for s in (-1, 1):
        H.frustum("spine.1", "gold", (s * 0.33, BACK + 0.09, -0.42), (s * 0.4, 1.02, -0.42), (0.035, 0.38), (0.045, 0.34), sides=4)    # placa de cima
        H.frustum("spine.1", "gold_dk", (s * 0.385, 1.06, -0.42), (s * 0.41, 0.86, -0.42), (0.035, 0.33), (0.035, 0.27), sides=4)      # placa de baixo: meio-tom
        for half in (-1, 1):        # barra em dois bicos
            z = -0.42 + half * 0.14
            H.frustum("spine.1", "gold", (s * 0.41, 0.88, z), (s * 0.425, 0.72, z + half * 0.02), (0.035, 0.13), (0.035, 0.04), sides=4)
        H.frustum("spine.1", "gold_lt", (s * 0.37, 1.16, -0.42), (s * 0.39, 1.16, -0.42), (0.03, 0.1), (0.03, 0.07), sides=6)          # rebite grande
        H.frustum("spine.2", "gold", (s * 0.34, 1.24, 0.0), (s * 0.4, 1.0, 0.0), (0.03, 0.34), (0.04, 0.3), sides=4)
        H.frustum("spine.2", "gold_dk", (s * 0.39, 1.03, 0.0), (s * 0.41, 0.82, 0.0), (0.03, 0.29), (0.03, 0.2), sides=4)


def legs():
    """Pernas em cunhas com joelho/jarrete e boleto marcados, faixas oliva na canela, cascos claros."""
    for s, front, hind in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z in ((front, FORE_Z), (hind, HIND_Z)):
            fwd = tag == front
            top = (0.17, 0.22) if fwd else (0.2, 0.3)
            x, bend = s * 0.15, (0.02 if fwd else -0.04)
            H.frustum(f"{tag}.upper", "horse", (s * 0.2, 1.05 if fwd else 1.1, z), (x, 0.52, z + bend), top, (0.08, 0.095), sides=6)
            H.frustum(f"{tag}.lower", "horse_dk", (x, 0.61, z + bend), (x, 0.46, z + bend), (0.09, 0.105), (0.078, 0.09), sides=6)     # joelho / jarrete
            H.frustum(f"{tag}.lower", "horse", (x, 0.5, z + bend), (x, 0.3, z), (0.078, 0.088), (0.066, 0.076), sides=6)
            H.frustum(f"{tag}.lower", "wrap", (x, 0.36, z), (x, 0.14, z), (0.085, 0.095), (0.095, 0.105), sides=6)
            H.frustum(f"{tag}.lower", "hoof", (x, 0.13, z), (x, 0.0, z + 0.02), (0.075, 0.085), (0.095, 0.12), sides=6)


def rider_body():
    """Tronco que afina dos ombros à cintura, ombros caídos, cinto com fivela dourada, gola; saia do casaco sobre a sela."""
    H.frustum("rider.spine", "coat", (0, 1.22, 0.06), (0, 1.56, 0.06), (0.27, 0.2), (0.26, 0.18), sides=8)
    H.frustum("rider.spine", "coat", (0, 1.56, 0.06), (0, 1.9, 0.06), (0.26, 0.18), (0.35, 0.21), sides=8)
    H.frustum("rider.spine", "coat", (0, 1.9, 0.06), (0, 2.0, 0.06), (0.35, 0.21), (0.2, 0.16), sides=8)
    H.frustum("rider.spine", "leather", (0, 1.42, 0.06), (0, 1.54, 0.06), (0.285, 0.21), (0.28, 0.2), sides=8)
    H.frustum("rider.spine", "gold", (0, 1.42, 0.265), (0, 1.54, 0.255), (0.07, 0.025), (0.07, 0.025), sides=4)       # fivela
    H.frustum("rider.spine", "coat_dk", (0, 1.9, 0.06), (0, 2.08, 0.07), (0.2, 0.18), (0.15, 0.15), sides=8)
    H.frustum("spine.2", "coat", (0, 1.34, 0.04), (0, 0.98, 0.04), (0.3, 0.24), (0.44, 0.33), sides=8)
    H.frustum("spine.2", "leather", (0, 1.0, 0.04), (0, 0.9, 0.04), (0.45, 0.335), (0.47, 0.35), sides=8)
    H.frustum("spine.2", "coat_dk", (0, 1.32, -0.2), (0, 0.99, -0.3), (0.06, 0.03), (0.09, 0.03), sides=4)            # racha de trás


def rider_head():
    """Capacete de aço em planos (aba, copa em dois degraus, guarda-nuca), rosto, barba em cunha."""
    H.frustum("rider.head", "skin", (0, 1.95, 0.08), (0, 2.2, 0.08), (0.125, 0.135), (0.135, 0.145), sides=6)
    H.frustum("rider.head", "mane", (0, 2.1, 0.19), (0, 1.9, 0.25), (0.115, 0.055), (0.06, 0.035), sides=4)           # barba em cunha
    H.frustum("rider.head", "iron", (0, 2.22, -0.08), (0, 2.08, -0.2), (0.2, 0.06), (0.22, 0.035), sides=4)           # guarda-nuca
    H.frustum("rider.head", "helmet", (0, 2.16, 0.07), (0, 2.23, 0.07), (0.25, 0.27), (0.21, 0.23), sides=8)          # aba
    H.frustum("rider.head", "helmet", (0, 2.23, 0.07), (0, 2.38, 0.07), (0.2, 0.215), (0.15, 0.16), sides=8)          # copa
    H.frustum("rider.head", "helmet", (0, 2.38, 0.07), (0, TOP, 0.07), (0.15, 0.16), (0.06, 0.07), sides=8)


def rider_arms():
    """Ombreiras oliva com placa dourada, braços de armadura (mais grossos no ombro, cotovelo marcado, menos de metade do
    tronco), luva direita fechada no cabo do facão, esquerda nas rédeas, que vão até a boca do cavalo."""
    for s in (-1, 1):
        H.frustum("rider.spine", "olive", (s * 0.18, 2.03, 0.06), (s * 0.42, 1.94, 0.06), (0.06, 0.18), (0.15, 0.23), sides=6)
        H.frustum("rider.spine", "olive", (s * 0.42, 1.94, 0.06), (s * 0.56, 1.72, 0.06), (0.15, 0.23), (0.12, 0.17), sides=6)      # a ombreira desce sobre o braço
        H.frustum("rider.spine", "pad", (s * 0.26, 2.07, 0.06), (s * 0.5, 1.97, 0.06), (0.04, 0.14), (0.06, 0.18), sides=6)
        H.frustum("rider.spine", "gold", (s * 0.56, 1.88, 0.2), (s * 0.57, 1.88, 0.26), (0.06, 0.06), (0.05, 0.05), sides=6)
    H.frustum("rider.arm.R", "iron", (-0.44, 1.8, 0.06), ELBOW_R, (0.16, 0.165), (0.125, 0.13), sides=6)
    H.frustum("rider.arm.L", "iron", (0.44, 1.8, 0.06), (0.5, 1.4, 0.08), (0.16, 0.165), (0.125, 0.13), sides=6)
    H.frustum("rider.forearm.L", "coat", (0.51, 1.37, 0.06), (0.34, 1.38, 0.29), (0.13, 0.13), (0.105, 0.105), sides=6)
    H.frustum("rider.forearm.L", "olive", (0.36, 1.38, 0.26), (0.3, 1.38, 0.34), (0.093, 0.093), (0.09, 0.09), sides=6)         # punho
    H.frustum("rider.forearm.L", "leather", (0.3, 1.38, 0.34), (0.25, 1.35, 0.52), (0.085, 0.09), (0.07, 0.075), sides=5)       # luva na rédea
    # antebraço direito erguido: do cotovelo para a frente e para cima, luva fechada no cabo
    H.frustum("rider.forearm.R", "coat", (-0.76, 1.52, -0.06), (-0.715, 1.75, 0.21), (0.13, 0.13), (0.105, 0.105), sides=6)
    H.frustum("rider.forearm.R", "olive", (-0.72, 1.73, 0.19), (-0.71, 1.78, 0.25), (0.093, 0.093), (0.09, 0.09), sides=6)      # punho
    H.frustum("rider.forearm.R", "leather", (-0.712, 1.76, 0.22), (-0.69, 1.89, 0.4), (0.095, 0.1), (0.09, 0.095), sides=5)     # luva fechada em volta do cabo
    H.frustum("rider.forearm.R", "leather", (-0.6, 1.82, 0.28), (-0.59, 1.88, 0.38), (0.035, 0.04), (0.028, 0.032), sides=4)    # polegar
    for s in (-1, 1):       # rédeas: da luva esquerda à boca do cavalo, uma de cada lado do pescoço
        rein = H.frustum("spine.2", "leather", (0.25, 1.36, 0.5), (s * 0.12, 1.2, 1.2), (0.022, 0.026), (0.016, 0.02), sides=4)
        H.soft(rein, neck_w)


def rider_legs():
    for s in (-1, 1):
        H.frustum("spine.2", "leather", (s * 0.22, 1.25, 0.0), (s * 0.36, 1.0, 0.24), (0.14, 0.16), (0.1, 0.11), sides=6)
        H.frustum("spine.2", "leather", (s * 0.36, 1.06, 0.22), (s * 0.37, 0.94, 0.27), (0.115, 0.125), (0.1, 0.11), sides=6)   # joelho
        H.frustum("spine.2", "boot", (s * 0.36, 1.04, 0.24), (s * 0.4, 0.7, 0.1), (0.1, 0.11), (0.08, 0.085), sides=6)
        H.frustum("spine.2", "boot", (s * 0.4, 0.72, 0.04), (s * 0.4, 0.66, 0.32), (0.09, 0.06), (0.07, 0.04), sides=4)
        H.frustum("spine.2", "iron", (s * 0.4, 0.63, 0.0), (s * 0.4, 0.63, 0.33), (0.09, 0.02), (0.08, 0.02), sides=4)


def machete():
    """Facão comprido e LARGO (1,45 m x 0,5 m: 3 pixels de jogo ou mais) de ponta chanfrada, erguido à frente por cima
    do pescoço do cavalo, face quase deitada: face em aço, bisel claro no fio, dorso escuro e grosso, guarda dourada."""
    p0, p1, wide = (-0.68, 1.9, 0.46), (-0.6, 2.24, 1.86), (-0.5, -0.14, 0.02)

    def off(p, k, t=1.0):
        return tuple(a + t * (b - a) + k * w for a, b, w in zip(p0, p, wide))

    H.frustum("rider.forearm.R", "steel_dk", (-0.71, 1.8, 0.26), p0, (0.07, 0.07), (0.1, 0.07), sides=4)
    H.frustum("rider.forearm.R", "gold", (-0.685, 1.885, 0.42), (-0.68, 1.91, 0.49), (0.14, 0.09), (0.14, 0.09), sides=4)       # guarda dourada
    H.panel("rider.forearm.R", "steel", [p0, p1, off(p1, 0.7, 0.86), off(p0, 0.7)], thickness=0.1)
    H.panel("rider.forearm.R", "bevel", [off(p0, 0.68), off(p1, 0.68, 0.86), off(p1, 1.0, 0.8), off(p0, 1.0)], thickness=0.05)   # bisel do fio
    H.frustum("rider.forearm.R", "steel_dk", p0, p1, (0.07, 0.08), (0.04, 0.05), sides=4)                                       # dorso escuro


def banner():
    """Estandarte alto, haste nas costas: o acento e a peça de identidade. Pano violeta VIVO (plano y-z, cai para trás),
    todo acima da linha do capacete, grande (0,76 x 0,62 m), em cunha com a barra em dois bicos e faixa ouro claro.
    A haste fica ATRÁS do guarda-nuca do cavaleiro crescido (em z = -0,2 atravessava o capacete em todos os clipes),
    presa às costas por dois suportes."""
    pz, cz = POLE_Z, POLE_Z - 0.06 - 0.38       # pano mais curto: deitado para trás na morte, a ponta do pano era o ponto mais baixo e erguia o cavalo do chão
    H.frustum("rider.spine", "steel_dk", (0, 1.42, pz), (0, 3.16, pz), (0.06, 0.06), (0.055, 0.055), sides=4)
    for y in (1.52, 1.8):       # suportes das costas à haste
        H.frustum("rider.spine", "leather", (0, y, -0.14), (0, y, pz), (0.07, 0.05), (0.06, 0.045), sides=4)
    H.frustum("rider.spine", "gold", (0, 3.12, pz), (0, 3.26, pz), (0.1, 0.1), (0.02, 0.02), sides=4)
    H.frustum("rider.spine", "gold", (0, 2.46, pz), (0, 2.52, pz), (0.08, 0.08), (0.08, 0.08), sides=4)                      # anel sob o pano
    H.frustum("rider.spine", "banner", (0, 3.14, cz), (0, 2.7, cz), (0.08, 0.38), (0.08, 0.38), sides=4)
    for half in (-1, 1):        # barra em dois bicos
        z = cz + half * 0.19
        H.frustum("rider.spine", "banner", (0, 2.71, z), (0, 2.52, z + half * 0.07), (0.08, 0.19), (0.07, 0.07), sides=4)
    H.frustum("rider.spine", "band", (0, 3.0, cz), (0, 2.86, cz), (0.095, 0.385), (0.095, 0.385), sides=4)


def make():
    body()
    head()
    tack()
    legs()
    with H.riding():
        rider_body()
        rider_head()
        rider_arms()
        rider_legs()
        with H.held():
            machete()
        with H.held():
            banner()


def joints():
    out = {"head": ((0, 1.3, 0.7), (0, 1.4, 1.1)),
           "tail.1": ((0, 1.16, -0.68), (0, 0.9, -0.9)), "tail.2": ((0, 0.9, -0.9), (0, 0.45, -0.98)),
           "rider.spine": (SEAT, (0, 1.95, 0.06)), "rider.head": ((0, 1.95, 0.06), (0, TOP, 0.06))}
    for s, side, f, h in ((1, "L", "leg1", "leg3"), (-1, "R", "leg2", "leg4")):
        for tag, z in ((f, FORE_Z), (h, HIND_Z)):
            out[f"{tag}.upper"] = ((s * 0.2, 1.05, z), (s * 0.15, 0.55, z))
            out[f"{tag}.lower"] = ((s * 0.15, 0.55, z), (s * 0.15, 0.06, z))
        out[f"rider.arm.{side}"] = ((s * 0.44, 1.8, 0.06), (s * 0.5, 1.4, 0.06))
        out[f"rider.forearm.{side}"] = ((s * 0.5, 1.4, 0.06), (s * 0.54, 1.1, 0.06))
    out["rider.arm.R"] = ((-0.44, 1.8, 0.06), ELBOW_R)
    out["rider.forearm.R"] = (ELBOW_R, HAND_R)
    return out


# playtest alpha-19 ("humanoide muito pequeno" na montaria): o cavaleiro cresce 1.3x em volta do assento, a montaria não
RIDER_K = 1.3
# a pegada medida (anim_refresh.grips) pega o canto do FIO do facão largo (23 graus fora do dorso): a linha do meio da lâmina
H.build("h03C", "mounted", PALETTE, make, joints(), rider=RIDER_K, hand="R:0.10,1.12,0.24")
