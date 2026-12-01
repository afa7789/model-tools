"""Cloud Ship (h07S): medido em artifacts/model-sheets/refs/h07S/sheet.jpg (perfil ~0.005 m por pixel).

    blender -b --factory-startup -P tools/blender/units/h07S.py -- <out.glb>
"""
import math
import pathlib
import sys

import bmesh

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "wood": 0x4F312C, "wood_lt": 0x6A453B, "copper": 0xC8693A, "copper_lt": 0xE0894F, "sail": 0xE08A30,
    "dark": 0x4A2A26, "batten": 0x4E2A22, "teal": 0x1E6B78, "deck": 0xC8A868, "bamboo": 0xCFB46C, "puff": 0xE2DED6,
    "smoke": 0x4A4644, "cargo": 0xB5502E, "black": 0x3A3230,
    "cloud_hi": 0xF7FAFF, "cloud": 0xE4ECF6, "cloud_sh": 0xB8C7DA,
}

YC = 1.1                      # eixo do barril
# (z, meia largura) do barril, da proa à popa; a meia altura é 0.82 dela
BARREL = ((1.3, 0.4), (1.0, 0.6), (0.4, 0.69), (-0.4, 0.69), (-1.0, 0.6), (-1.3, 0.42))
SAIL_T = (-1.0, -1 / 3, 1 / 3, 1.0)
SAIL_BILLOW = (0.0, 0.25, 0.25, 0.0)
SAIL_SPAN = (0.4, 1.45)       # meia extensão em x e z: vela quase na linha da quilha, para os dois times verem a face ocre


def ring(bone, tone, z0, z1, r0, r1, y=YC, x=0.0, sides=8):
    H.frustum(bone, tone, (x, y, z0), (x, y, z1), (r0, r0), (r1, r1), sides)


def barrel():
    for (z0, r0), (z1, r1) in zip(BARREL, BARREL[1:]):
        H.frustum("hull", "wood", (0, YC, z0), (0, YC, z1), (r0, r0 * 0.82), (r1, r1 * 0.82), 10)
    for z in (0.90, -0.90):
        H.frustum("hull", "copper", (0, YC, z - 0.06), (0, YC, z + 0.06), (0.70, 0.58), (0.70, 0.58), 10)
    H.frustum("hull", "copper", (0, YC, 1.3), (0, YC, 1.36), (0.43, 0.36), (0.43, 0.36), 10)      # aro da proa
    H.frustum("hull", "wood_lt", (0, YC, 1.34), (0, YC, 1.4), (0.3, 0.25), (0.3, 0.25), 10)        # tampa
    H.frustum("hull", "wood_lt", (0, YC, -1.3), (0, YC, -1.36), (0.44, 0.36), (0.4, 0.33), 10)
    H.frustum("hull", "deck", (0, 1.52, 0), (0, 1.68, 0), (0.6, 1.25), (0.58, 1.2), 8)             # convés


def spout():
    pts = ((0, 1.0, 1.25), (0, 1.15, 1.55), (0, 1.36, 1.78), (0, 1.62, 1.92))
    H.chain("hull", "copper", pts, ((0.3, 0.3), (0.22, 0.22), (0.12, 0.12), (0.2, 0.2)), 8)
    H.frustum("hull", "black", (0, 1.62, 1.92), (0, 1.64, 1.96), (0.15, 0.15), (0.15, 0.15), 8)


def chimney():
    pts = ((0, 1.6, -0.95), (0, 1.85, -1.2), (0, 2.12, -1.5))
    H.chain("rudder", "copper", pts, ((0.17, 0.17), (0.13, 0.13), (0.2, 0.2)), 8)
    H.frustum("rudder", "black", (0, 2.12, -1.5), (0, 2.16, -1.54), (0.14, 0.14), (0.14, 0.14), 8)
    for i, (y, z, s) in enumerate(((2.3, -1.62, 0.26), (2.5, -1.78, 0.3), (2.62, -1.95, 0.3), (2.85, -2.1, 0.28))):
        H.box("rudder", "smoke", (0.04 * (-1) ** i, y, z), (s, s, s))                              # fumaça em blocos


def sail():
    def at(t, y, push):
        return (-SAIL_SPAN[0] * t + 0.7 * push, y, SAIL_SPAN[1] * t + 0.7 * push)
    tops, bots = [3.8 + 0.55 * t for t in SAIL_T], [2.35 + 0.55 * t for t in SAIL_T]
    for i in range(3):
        quad = [at(SAIL_T[i], tops[i], SAIL_BILLOW[i]), at(SAIL_T[i + 1], tops[i + 1], SAIL_BILLOW[i + 1]),
                at(SAIL_T[i + 1], bots[i + 1], SAIL_BILLOW[i + 1]), at(SAIL_T[i], bots[i], SAIL_BILLOW[i])]
        H.panel("sail", "sail", quad, 0.05)
    for s in (0.0, 1 / 3, 2 / 3, 1.0):                                     # quatro ripas escuras, grossas, atravessando a vela (leem dos dois lados)
        pts = [at(t, b + (a - b) * s, o) for t, a, b, o in zip(SAIL_T, tops, bots, SAIL_BILLOW)]
        H.chain("sail", "batten", pts, [(0.055, 0.055)] * 4, 4)
    H.frustum("hull", "dark", (0, 1.7, 0), (0, 4.15, 0), (0.07, 0.07), (0.05, 0.05), 6)               # mastro
    H.box("hull", "teal", (0, 1.82, 0.05), (0.58, 0.5, 0.52))                                         # casa da máquina
    ring("hull", "dark", 0.3, 0.72, 0.07, 0.07, y=1.9, sides=6)


def rails():
    for s in (-1, 1):
        for z0, z1 in ((0.7, 1.15), (-1.15, -0.65)):
            H.box("hull", "bamboo", (0.5 * s, 1.84, (z0 + z1) / 2), (0.05, 0.05, z1 - z0))
            for z in (z0, z1):
                H.box("hull", "bamboo", (0.5 * s, 1.76, z), (0.05, 0.2, 0.05))
    H.box("hull", "bamboo", (0, 1.84, 1.15), (1.0, 0.05, 0.05))
    H.box("hull", "bamboo", (0, 1.84, -1.15), (1.0, 0.05, 0.05))


GUN_Y, GUN_Z = 1.16, (0.58, 0.0, -0.58)  # tres canhoes de cada bordo (3 tiros)
GUN_X0, GUN_X1 = 0.5, 1.24               # de dentro do barril ate a boca


def cannons():
    """Canhoes de bordo: tres de bambu claro ornamentados com anel de ferro e boca de cobre de cada lado (6 ao todo);
    os da esquerda (+x) ficam no osso guns.L com 3 puffs de disparo escalonados."""
    for s, bone in ((1, "guns.L"), (-1, "guns.R")):
        for z in GUN_Z:
            H.frustum(bone, "copper", (s * 0.56, GUN_Y, z), (s * 0.70, GUN_Y, z), (0.155, 0.155), (0.14, 0.14), 8)
            H.frustum(bone, "bamboo", (s * GUN_X0, GUN_Y, z), (s * (GUN_X1 - 0.08), GUN_Y, z), (0.12, 0.12), (0.105, 0.105), 8)
            H.frustum(bone, "dark", (s * 0.86, GUN_Y, z), (s * 0.92, GUN_Y, z), (0.135, 0.135), (0.135, 0.135), 8)
            H.frustum(bone, "copper_lt", (s * (GUN_X1 - 0.10), GUN_Y, z), (s * (GUN_X1 + 0.03), GUN_Y, z), (0.15, 0.15), (0.165, 0.165), 8)
            H.frustum(bone, "black", (s * (GUN_X1 + 0.03), GUN_Y, z), (s * (GUN_X1 + 0.045), GUN_Y, z), (0.095, 0.095), (0.095, 0.095), 8)
    for i, z in enumerate(GUN_Z, 1):    # fumaca do tiro: bolinha escondida no tubo, sai e cresce no golpe (3 tiros)
        H.frustum(f"puff.{i}", "puff", (GUN_X1 - 0.1, GUN_Y - 0.06, z), (GUN_X1 - 0.1, GUN_Y + 0.06, z), (0.07, 0.07), (0.07, 0.07), 6)


def cloud_lobe(bone, tone, centre, radii, subdiv=2):
    """Smooth billowy cumulus cloud lobe (ellipsoidal icosphere, smooth shaded)."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1.0)
    cx, cy, cz = centre
    rx, ry, rz = radii
    for v in bm.verts:
        v.co = H.to_blender((cx + v.co.x * rx, cy + v.co.y * ry, cz + v.co.z * rz))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return H.rounded(H._piece(bm, bone, tone))


# Berco de nuvens cumulus volumosas sob/em volta do casco + tufos menores flutuando na esteira (abaixo da linha dos canhoes)
CLOUD_BANK = (
    # grandes almofadas cumulus na proa, flancos e popa
    ("cloud_sh", (0.0, 0.36, 0.92), (0.58, 0.22, 0.44), 2),
    ("cloud", (0.0, 0.50, 1.12), (0.48, 0.26, 0.38), 2),
    ("cloud_hi", (0.0, 0.62, 1.24), (0.34, 0.22, 0.30), 2),
    ("cloud_sh", (0.0, 0.38, -1.28), (0.72, 0.26, 0.54), 2),
    ("cloud", (0.0, 0.58, -1.48), (0.64, 0.34, 0.50), 2),
    ("cloud_hi", (0.0, 0.74, -1.60), (0.46, 0.28, 0.40), 2),
    ("cloud", (0.0, 0.56, -1.96), (0.44, 0.28, 0.38), 2),
    # tufos pequenos de bruma/nuvem na proa e esteira (mantendo os detalhes leves)
    ("cloud_hi", (0.28, 0.68, -2.28), (0.22, 0.16, 0.22), 1),
    ("cloud", (-0.34, 0.54, -2.22), (0.20, 0.15, 0.20), 1),
    ("cloud_hi", (0.0, 0.46, 1.54), (0.20, 0.14, 0.18), 1),
)
CLOUD_SIDE = (
    # bancos cumulus grandes nos dois bordos, abracando o barril abaixo dos canhoes (y <= 0.90)
    ("cloud_sh", (0.78, 0.38, 0.44), (0.42, 0.24, 0.42), 2),
    ("cloud", (0.86, 0.56, 0.50), (0.42, 0.28, 0.40), 2),
    ("cloud_hi", (0.74, 0.70, 0.66), (0.30, 0.22, 0.30), 2),
    ("cloud_sh", (0.86, 0.36, -0.24), (0.46, 0.24, 0.48), 2),
    ("cloud", (0.94, 0.56, -0.20), (0.46, 0.30, 0.46), 2),
    ("cloud_hi", (0.88, 0.72, -0.10), (0.32, 0.22, 0.34), 2),
    ("cloud_sh", (0.74, 0.42, -0.96), (0.48, 0.26, 0.46), 2),
    ("cloud", (0.78, 0.64, -1.04), (0.46, 0.32, 0.44), 2),
    ("cloud_hi", (0.66, 0.80, -1.12), (0.34, 0.24, 0.34), 2),
    # pequenos tufos perifericos soltos na borda das nuvens maiores
    ("cloud_hi", (1.28, 0.64, -0.58), (0.20, 0.16, 0.20), 1),
    ("cloud", (1.22, 0.54, 0.34), (0.18, 0.14, 0.18), 1),
    ("cloud_hi", (0.88, 0.68, -1.66), (0.24, 0.18, 0.24), 1),
)


def clouds():
    """Nuvens cumulus grandes e fofas abracando o casco inferior e a popa, mais nuvenzinhas satelite."""
    for tone, pos, rad, sub in CLOUD_BANK:
        cloud_lobe("hull", tone, pos, rad, subdiv=sub)
    for s in (-1, 1):
        for tone, (x, y, z), rad, sub in CLOUD_SIDE:
            cloud_lobe("hull", tone, (s * x, y, z), rad, subdiv=sub)


def basket():
    H.frustum("gondola", "bamboo", (0, 0.2, 0), (0, 0.55, 0), (0.28, 0.3), (0.42, 0.42), 8)
    for x, z in ((-0.13, -0.1), (0.12, 0.08), (0, 0.15)):
        H.box("gondola", "cargo", (x, 0.64, z), (0.22, 0.14, 0.22))
    for sx in (-1, 1):
        for sz in (-1, 1):
            H.frustum("gondola", "bamboo", (0.38 * sx, 0.55, 0.38 * sz), (0.28 * sx, 0.95, 0.28 * sz), (0.025, 0.025), (0.025, 0.025), 4)


def make():
    barrel()
    spout()
    chimney()
    sail()
    rails()
    cannons()
    basket()
    clouds()


JOINTS = {"hull": ((0, YC, -0.4), (0, YC, 0.4)), "gondola": ((0, YC, -0.9), (0, YC, -0.1)),
          "rudder": ((0, 1.6, -0.95), (0, 2.1, -1.5)), "prop": ((0, YC, -1.4), (0, YC, -1.7))}
EXTRAS = [("sail", "hull", (0, 1.7, 0), (0, 2.4, 0)),
          ("guns.L", "hull", (GUN_X0, GUN_Y, 0.05), (GUN_X1, GUN_Y, 0.05)),
          ("guns.R", "hull", (-GUN_X0, GUN_Y, 0.05), (-GUN_X1, GUN_Y, 0.05)),
          *((f"puff.{i}", "hull", (GUN_X1 - 0.1, GUN_Y, z), (GUN_X1 - 0.1, GUN_Y + 0.3, z)) for i, z in enumerate(GUN_Z, 1))]
PUFFS = tuple(e[0] for e in EXTRAS if e[0].startswith("puff"))


# ---------------------------------------------------------------- os clipes daqui (unit_keys.overlay)
# (arfagem: o topo vai a frente, guinada: a frente vira para a esquerda (+x), rolagem: o lado esquerdo sobe, dx, dy, dz)
def broadside(f, first, last, hit):
    """Bordada: o navio gira 72 graus e apresenta o bordo esquerdo ao alvo, os canhões disparam (fumaça na boca, o
    bordo que atira sobe e o navio é empurrado para trás), segura e volta a apontar a proa."""
    yaw = [(first, (0.0,)), (hit - 1, (-72.0,)), (hit + 12, (-72.0,)), (last - 2, (0.0,))]
    kick = [(first, (0, 0, 0, 0)), (hit, (0, 0, 0, 0)), (hit + 2, (3, 11, -0.28, 0.06)), (hit + 9, (0, 0, -0.1, 0)),
            (last, (0, 0, 0, 0))]
    p, r, back, up = K.ease(kick, f)
    y = K.ease(yaw, f)[0]
    bob = 0.04 * math.sin(2 * math.pi * (f - first) / max(last - first, 1))
    pose = {"root": (p, y, 0, 0, up + bob, back), "hull": (0, 0, r), "gondola": ()}
    sizes = {}
    for i, name in enumerate(PUFFS):
        t = f - hit - i     # um quadro de atraso por canhão
        grow = [(0, (1.0, 0.0, 0.0)), (2, (3.4, 0.22, 0.1)), (5, (3.0, 0.3, 0.3)), (8, (1.0, 0.0, 0.0))]
        size, out, rise = K.ease(grow, t) if t >= 0 else (1.0, 0.0, 0.0)
        pose[name] = (0, 0, 0, out, rise, 0)
        sizes[name] = size
    return pose, sizes


def cruise(f, first, last, hit):
    """Voo: a proa um pouco baixa, sobe e desce duas vezes no laço, balança de bordo, a vela panda e a fumaça abana."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    return {"root": (5 + 2 * math.sin(2 * a), 4 * math.sin(a + 0.4), 6 * math.sin(a), 0, 0.09 * math.sin(2 * a), 0),
            "sail": (4 * math.sin(2 * a + 0.6), 10 * math.sin(a + 1.0), 0), "rudder": (0, 15 * math.sin(a + 0.5), 0)}, {}


def drift(f, first, last, hit):
    """Parado no ar: a vela e a fumaça mexem um pouco."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    return {"sail": (0, 4 * math.sin(a), 0), "rudder": (0, 7 * math.sin(a + 0.8), 0)}, {}


def animate(arm):
    K.overlay(arm, {"attack": (broadside, ("root", "hull", "gondola", *PUFFS)), "walk": (cruise, ("root", "sail", "rudder")),
                    "idle": (drift, ("sail", "rudder"))})


H.build("h07S", "aircraft", PALETTE, make, JOINTS, extras=EXTRAS, keyed=animate)
