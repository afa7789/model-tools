"""Nature Mushroom Builder (builder_nature): homem-arvore com chapeu de cogumelo, balde na mao direita,
braco esquerdo enrolado em cipo com uma torneira.

    blender -b --factory-startup -P tools/blender/units/builder_nature.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "bark": 0x6B4426, "bark_dk": 0x553520, "bark_lt": 0x805434, "moss": 0x6A8A3E, "moss_dk": 0x557030,
    # chapéu dourado mais saturado com borda clara e pintas creme no topo (o que a câmera vê); olhos castanhos
    "cap": 0xD2A22A, "cap_dk": 0xA87C22, "rim": 0xF0E2A0, "spot": 0xFAF0CC, "glow": 0xEEF59A, "eye": 0x3A2414,
    "vine": 0xB09A50, "brass": 0xF2C83C, "bucket": 0xD2B06A, "bucket_dk": 0x9A7A40, "iron": 0x4E4A46,
}
HIP, KNEE, ANKLE, NECK, TOP = 1.0, 0.5, 0.15, 1.95, 2.75
LEG_X, SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.33, 0.62, 1.92, 0.8, 1.3, 0.85
FZ = 0.34       # antebraços e balde à frente do tronco: o perfil ganha frente e costas


def cap():
    """Chapéu 0,85x inclinado para trás (26 graus) e recuado: o rosto de nó e o musgo dos ombros ficam à frente, a descoberto."""
    tilt = math.radians(26)
    axis, front, base = Vector((0, math.cos(tilt), -math.sin(tilt))), Vector((0, math.sin(tilt), math.cos(tilt))), Vector((0, 2.2, -0.28))
    rings = ((0.0, 0.66, "glow"), (0.12, 0.71, "rim"), (0.2, 0.65, "cap"), (0.36, 0.48, "cap"), (0.47, 0.2, None))
    for (h0, r0, tone), (h1, r1, _) in zip(rings, rings[1:]):
        H.frustum("head", tone, base + axis * h0, base + axis * h1, (r0, r0), (r1, r1), sides=8)
    spots = [(math.radians(a), 0.28, 0.5) for a in (90, 210, 330)] + [(0.0, 0.47, 0.0)]       # 3 no cone, 1 no topo
    for angle, h, r in spots:
        radial = Vector((1, 0, 0)) * math.cos(angle) + front * math.sin(angle)
        centre = base + axis * h + radial * r
        normal = (radial * (0.6 if r else 0.0) + axis * 0.8).normalized()
        H.frustum("head", "spot", centre - normal * 0.04, centre + normal * 0.08, (0.19, 0.19), (0.14, 0.14), sides=6)


def head():
    H.frustum("head", "bark", (0, 1.9, 0.08), (0, 2.25, 0.04), (0.34, 0.3), (0.3, 0.27), sides=8)
    H.frustum("head", "bark_lt", (0, 1.96, 0.3), (0, 2.22, 0.3), (0.24, 0.12), (0.22, 0.12), sides=6)      # rosto de nó
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.12, 2.1, 0.36), (s * 0.12, 2.1, 0.44), (0.08, 0.08), (0.07, 0.07), sides=6)
    # nariz de galho claro apontando para a frente: diz para onde ele olha no perfil
    H.frustum("head", "bark_lt", (0, 2.04, 0.36), (0, 2.12, 0.86), (0.13, 0.13), (0.07, 0.07), sides=6)
    cap()


def torso():
    H.frustum("spine", "bark", (0, 1.3, 0), (0, 1.8, 0), (0.46, 0.38), (0.64, 0.42), sides=8)
    H.frustum("spine", "bark", (0, 1.8, 0), (0, 2.0, 0), (0.64, 0.42), (0.4, 0.32), sides=8)
    H.frustum("spine", "bark_lt", (0, 1.45, 0.3), (0, 1.75, 0.34), (0.2, 0.12), (0.26, 0.14), sides=6)
    H.frustum("pelvis", "bark", (0, 0.85, 0), (0, 1.35, 0), (0.58, 0.42), (0.5, 0.38), sides=8)
    for x, z in ((-0.3, 0.36), (0.34, 0.33), (-0.22, -0.38), (0.26, -0.37)):      # sulcos da casca: planos nítidos no tronco
        H.frustum("spine", "bark_dk", (x, 1.36, z * 0.92), (x * 1.25, 1.84, z), (0.06, 0.05), (0.04, 0.04), sides=4)
    H.frustum("pelvis", "vine", (0, 1.28, 0), (0, 1.38, 0), (0.52, 0.4), (0.5, 0.39), sides=8)                # cinta de cipó
    P.pouch("pelvis", "bucket_dk", "bucket", (0.36, 1.2, 0.26), 0.11)                                       # bolsa de sementes
    for s in (-1, 1):       # musgo nos ombros, tufos empilhados
        H.frustum("spine", "moss_dk", (s * 0.66, 1.8, 0.12), (s * 0.66, 2.04, 0.14), (0.3, 0.32), (0.4, 0.38), sides=8)
        H.frustum("spine", "moss", (s * 0.66, 2.04, 0.14), (s * 0.64, 2.22, 0.16), (0.4, 0.38), (0.22, 0.22), sides=8)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "bark", (x * 1.1, KNEE - 0.05, 0), (x, HIP + 0.05, 0), (0.34, 0.34), (0.4, 0.38), sides=6)
    H.frustum(f"shin.{side}", "bark", (x * 1.1, ANKLE + 0.05, 0), (x * 1.1, KNEE + 0.05, 0), (0.34, 0.32), (0.31, 0.31), sides=6)
    P.cap(f"shin.{side}", "bark_lt", (x * 1.1, KNEE, 0.26), 0.17)                                           # nó do joelho
    H.frustum(f"foot.{side}", "bark_dk", (x * 1.1, 0.02, 0), (x * 1.1, 0.24, 0), (0.5, 0.46), (0.33, 0.31), sides=8)   # base de raiz
    for dx, dz in ((-0.34, 0.1), (0.3, 0.2), (0, 0.46)):       # raizes abertas
        H.frustum(f"foot.{side}", "bark_dk", (x * 1.1, 0.1, 0), (x * 1.1 + dx, 0.05, dz + 0.1), (0.13, 0.1), (0.07, 0.04), sides=4)


def arm_bucket():
    P.limb("arm.R", "bark", (-SH_X, SH_Y + 0.05, 0), (-EL_X, EL_Y, -0.04), (0.26, 0.26), (0.2, 0.2))            # galho: engrossa e afina
    P.cap("forearm.R", "bark_lt", (-EL_X, EL_Y, -0.04), 0.17, front=(0, 0, -1))                              # nó do cotovelo
    P.limb("forearm.R", "bark", (-EL_X, EL_Y, -0.04), (-EL_X, WR_Y + 0.16, FZ), (0.2, 0.2), (0.17, 0.17), swell=1.2, at=0.3)
    P.fist("forearm.R", "bark_lt", (-EL_X, 0.98, FZ), (1, 0, 0), 0.17, knuckles=(0, 0, 1))                     # mão fechada na alça do balde
    H.frustum("forearm.R", "bucket", (-EL_X, 0.28, FZ), (-EL_X, 0.74, FZ), (0.28, 0.28), (0.38, 0.38), sides=8)
    H.frustum("forearm.R", "bucket_dk", (-EL_X, 0.28, FZ), (-EL_X, 0.3, FZ), (0.28, 0.28), (0.28, 0.28), sides=8)
    H.chain("forearm.R", "iron", [(-EL_X - 0.34, 0.72, FZ), (-EL_X - 0.12, 0.98, FZ), (-EL_X + 0.12, 0.98, FZ), (-EL_X + 0.34, 0.72, FZ)],
            [(0.06, 0.06)] * 4, sides=4)


def arm_vine():
    P.limb("arm.L", "bark", (SH_X, SH_Y + 0.05, 0), (EL_X, EL_Y, -0.04), (0.26, 0.26), (0.21, 0.21))
    P.cap("forearm.L", "bark_lt", (EL_X, EL_Y, -0.04), 0.17, front=(0, 0, -1))
    P.limb("forearm.L", "bark", (EL_X, EL_Y, -0.04), (EL_X, WR_Y + 0.1, FZ), (0.21, 0.21), (0.18, 0.18), swell=1.2, at=0.3)
    P.mitten("forearm.L", "bark_lt", (EL_X, WR_Y + 0.12, FZ), (EL_X, WR_Y - 0.2, FZ + 0.08), 0.17, thumb=(0, 0, 1), curl=0.06)
    for dx in (-0.1, 0.02, 0.13):                                                                           # dedos de graveto
        H.frustum("forearm.L", "bark_dk", (EL_X + dx, WR_Y - 0.14, FZ + 0.1), (EL_X + dx * 1.5, WR_Y - 0.42, FZ + 0.2), (0.05, 0.05), (0.015, 0.015), sides=4)
    for y in (1.0, 1.14, 1.28):         # voltas do cipo no antebraco
        z = FZ * (EL_Y - y) / (EL_Y - WR_Y)
        H.frustum("forearm.L", "vine", (EL_X, y, z), (EL_X, y + 0.07, z), (0.24, 0.24), (0.24, 0.24), sides=8)
    for y in (1.46, 1.62, 1.78):
        H.frustum("arm.L", "vine", (SH_X + 0.04 + (1.9 - y) * 0.27, y, 0), (SH_X + 0.04 + (1.9 - y) * 0.27, y + 0.07, 0), (0.27, 0.27), (0.27, 0.27), sides=8)
    H.frustum("forearm.L", "brass", (EL_X + 0.2, 1.1, FZ * 0.5), (EL_X + 0.5, 1.1, FZ * 0.5), (0.11, 0.11), (0.1, 0.1), sides=6)  # bico da torneira
    H.frustum("forearm.L", "brass", (EL_X + 0.42, 1.1, FZ * 0.5), (EL_X + 0.48, 1.26, FZ * 0.5), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "brass", (EL_X + 0.3, 1.26, FZ * 0.5), (EL_X + 0.6, 1.28, FZ * 0.5), (0.1, 0.06), (0.12, 0.06), sides=4)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_bucket()
    arm_vine()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.35, 0)), "spine": ((0, 1.35, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, -0.04))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, -0.04), (s * EL_X, WR_Y, FZ))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X * 1.1, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X * 1.1, KNEE, 0), (s * LEG_X * 1.1, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X * 1.1, ANKLE, 0), (s * LEG_X * 1.1, 0.06, 0.5))
    return out


H.build("builder_nature", "biped", PALETTE, make, joints())
