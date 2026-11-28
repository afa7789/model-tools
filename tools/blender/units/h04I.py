"""Incubus (h04I, familia harpy): medido em artifacts/model-sheets/refs/h04I/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h04I.py -- <out.glb>

Demonio violeta de mascara e chifres em lira (1,4x mais abertos, pontas creme, aro verde entre as pontas), orelhas
pontudas longas, capa nas costas. Crescentes das maos 1,5x em creme. Sem olhos na mascara (menos de 2 px na partida). As laminas em crescente da prancha (que pendem ao lado do
corpo e varrem para a frente) sao as armas: uma em cada mao, presa ao antebraco (cabo no punho, gancho para a
frente): chapa fina creme com dorso escuro e guarda sob o punho, para ler como lamina e nao como cauda. A da
direita e arremessada de lado (throw_side: o braco abre ao lado, nunca atras da cabeca, e solta a frente).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "skin": 0x7A52A0, "skin_dk": 0x573A7A, "skin_lt": 0x9068B4, "mask": 0xB09848, "mask_dk": 0x7A682E,
    "horn": 0x3C2C3E, "cloak": 0x5A5230, "fur": 0x3E3824, "blade": 0xECE0C2, "blade_dk": 0xB8A982,
    "gem": 0x44F03C, "cord": 0x40303A,
}

# metros do biped; 0,0034 m por pixel na frente e no perfil da prancha
LEG_X, HIP, KNEE, ANKLE = 0.24, 1.18, 0.58, 0.14
WAIST, NECK, TOP = 1.4, 2.16, 2.72
SH = (0.5, 2.05, 0.0)
EL = (0.72, 1.62, 0.02)        # bracos finos caidos ao lado do corpo, cotovelo dobrado: as laminas vao a frente dos quadris
HAND = (0.84, 1.26, 0.3)
HALO_Y, HALO_Z, HALO_R, HALO_TUBE = 3.1, -0.04, 0.39, 0.07   # playtest 2026-11-24: aro fino com brilho (era octógono de blocos 0,15 m)


THROWN = "crescent"


def mx(p, s):
    return (p[0] * s, p[1], p[2])


def head():
    H.frustum("head", "skin", (0, 2.18, 0.0), (0, 2.5, 0.04), (0.2, 0.21), (0.21, 0.21), sides=8)
    H.frustum("head", "skin", (0, 2.5, 0.04), (0, 2.68, 0.02), (0.21, 0.21), (0.16, 0.17), sides=8)
    H.frustum("head", "mask", (0, 2.24, 0.2), (0, 2.5, 0.2), (0.07, 0.07), (0.19, 0.08), sides=6)   # queixo da mascara
    H.frustum("head", "mask", (0, 2.5, 0.2), (0, 2.74, 0.12), (0.19, 0.08), (0.14, 0.07), sides=6)
    H.frustum("head", "mask_dk", (0, 2.3, 0.26), (0, 2.5, 0.27), (0.03, 0.03), (0.04, 0.03), sides=4)  # nariz
    for s in (-1, 1):
        H.frustum("head", "skin_lt", (s * 0.17, 2.48, 0.0), (s * 0.66, 2.66, -0.06), (0.1, 0.09), (0.015, 0.015), sides=4)   # orelha longa
        horn = [(0.15, 2.66, 0.0), (0.58, 2.82, -0.06), (0.72, 3.06, -0.12)]
        H.chain("head", "horn", [mx(p, s) for p in horn], [(0.13, 0.13), (0.12, 0.12), (0.1, 0.1)], sides=6)
        H.frustum("head", "blade", mx((0.72, 3.06, -0.12), s), mx((0.6, 3.46, -0.18), s), (0.11, 0.11), (0.025, 0.025), sides=6)   # ponta creme
    # aro verde deitado entre os chifres, fino e redondo como o halo do Holy Warrior (h074: tubo de 0,14 m, o mais
    # fino que ainda lê no zoom de partida). Fica onde o jogo acende o aro de luz (ring: em assets/unit_juice.tsv):
    # na linha do pino head, a 28% do caminho do pino head ao top, com a borda de fora logo dentro do raio da luz
    # (14% da altura do modelo).
    ring = [(HALO_R * math.sin(i * math.pi / 8), HALO_Y, HALO_Z + HALO_R * math.cos(i * math.pi / 8)) for i in range(17)]
    H.chain("head", "gem", ring, [(HALO_TUBE, HALO_TUBE)] * 17, sides=6)


def cape_w(p):
    """Capa macia: ombros na spine, barra na pelvis para nao virar uma tabua rigida quando o tronco inclina no arremesso."""
    if p[1] >= 1.95:
        return {"spine": 1.0}
    if p[1] <= 1.45:
        return {"pelvis": 1.0}
    t = (p[1] - 1.45) / 0.5
    return {"spine": t, "pelvis": 1.0 - t}


def torso():
    H.frustum("pelvis", "skin_dk", (0, 0.98, 0.0), (0, 1.3, 0.0), (0.33, 0.23), (0.3, 0.22), sides=8)
    H.frustum("pelvis", "skin", (0, 1.3, 0.0), (0, 1.52, 0.0), (0.3, 0.22), (0.31, 0.22), sides=8)
    H.frustum("spine", "skin", (0, 1.5, 0.0), (0, 1.82, 0.02), (0.31, 0.22), (0.42, 0.26), sides=8)
    H.frustum("spine", "skin", (0, 1.8, 0.02), (0, 2.1, 0.03), (0.42, 0.26), (0.5, 0.27), sides=8)
    H.frustum("spine", "skin_lt", (0, 2.08, 0.03), (0, 2.24, 0.04), (0.5, 0.26), (0.2, 0.2), sides=8)    # trapezios
    H.frustum("spine", "fur", (0, 2.1, 0.0), (0, 2.34, 0.04), (0.38, 0.32), (0.22, 0.2), sides=8)       # gola de pele
    H.frustum("spine", "skin_lt", (0, 1.78, 0.2), (0, 1.9, 0.22), (0.3, 0.06), (0.36, 0.06), sides=4)    # peito
    H.box("spine", "gem", (0, 1.9, 0.27), (0.16, 0.2, 0.08))
    # capa segmentada em 3 faixas para dobrar com pelvis sem esticar como prancha no throw_side
    rows = [(2.18, 0.38, -0.2), (1.65, 0.42, -0.26), (1.15, 0.46, -0.32), (0.72, 0.48, -0.36)]
    for (y0, w0, z0), (y1, w1, z1) in zip(rows, rows[1:]):
        H.soft(H.panel("spine", "cloak", [(-w0, y0, z0), (w0, y0, z0), (w1, y1, z1), (-w1, y1, z1)], 0.05), cape_w)
    for s in (-1, 1):   # abas laterais curtas
        H.soft(H.panel("spine", "cloak", [(s * 0.34, 1.98, 0.0), (s * 0.46, 1.9, 0.0), (s * 0.46, 0.82, -0.34), (s * 0.38, 0.88, -0.26)], 0.04), cape_w)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.02, 0.02), (x * 0.92, HIP + 0.08, 0.0), (0.12, 0.13), (0.21, 0.21), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (x, KNEE - 0.06, 0.03), (x, KNEE + 0.08, 0.04), (0.12, 0.13), (0.13, 0.14), sides=6)      # joelho
    H.frustum(f"shin.{side}", "skin_dk", (x, 0.4, -0.02), (x, KNEE, 0.02), (0.14, 0.15), (0.12, 0.13), sides=6)                 # panturrilha
    H.frustum(f"shin.{side}", "skin_dk", (x, ANKLE, 0.0), (x, 0.42, -0.02), (0.085, 0.09), (0.14, 0.15), sides=6)
    H.frustum(f"foot.{side}", "horn", (x, 0.14, -0.1), (x, 0.05, 0.36), (0.13, 0.1), (0.1, 0.04), sides=4)                      # casco em cunha
    H.frustum(f"foot.{side}", "horn", (x, 0.2, -0.06), (x, 0.02, -0.14), (0.1, 0.08), (0.08, 0.05), sides=4)                    # salto


def arms(s, side):
    sh, el, hd = mx(SH, s), mx(EL, s), mx(HAND, s)
    H.frustum(f"arm.{side}", "skin_lt", (sh[0] - s * 0.04, sh[1] + 0.12, 0.0), (sh[0] + s * 0.1, sh[1] - 0.1, 0.01), (0.15, 0.16), (0.13, 0.13), sides=6)    # ombro
    H.frustum(f"arm.{side}", "skin", (sh[0] + s * 0.06, sh[1] - 0.04, 0.0), el, (0.125, 0.125), (0.09, 0.09), sides=6)
    H.frustum(f"forearm.{side}", "skin", (el[0], el[1] + 0.04, el[2] - 0.02), hd, (0.1, 0.1), (0.075, 0.075), sides=6)
    H.frustum(f"forearm.{side}", "cord", (hd[0], hd[1] + 0.12, hd[2] - 0.1), (hd[0], hd[1] + 0.02, hd[2] - 0.02), (0.1, 0.1), (0.09, 0.09), sides=6)        # bracelete
    H.frustum(f"forearm.{side}", "skin_lt", (hd[0], hd[1] + 0.04, hd[2] - 0.03), (hd[0], hd[1] - 0.12, hd[2] + 0.1), (0.09, 0.09), (0.1, 0.07), sides=6)    # punho fechado no cabo
    H.frustum(f"forearm.{side}", "skin_lt", (hd[0] - s * 0.07, hd[1] - 0.02, hd[2] + 0.06), (hd[0] - s * 0.1, hd[1] - 0.12, hd[2] + 0.14), (0.04, 0.04), (0.03, 0.03), sides=4)   # polegar


def blade(s, side):
    """Crescente na mao (1,5x, creme): o cabo atravessa o punho, a lamina desce, curva para a frente e sobe em gancho."""
    bone, hd = THROWN if side == "R" else f"forearm.{side}", mx(HAND, s)      # a da direita é a arremessada
    x, y, z = hd[0], hd[1] - 0.05, hd[2] + 0.04
    pts = [(x, y + 0.14, z - 0.08), (x, y - 0.26, z + 0.04), (x, y - 0.56, z + 0.16), (x, y - 0.78, z + 0.42), (x, y - 0.78, z + 0.76), (x, y - 0.5, z + 1.04)]
    widths = [0.07, 0.11, 0.16, 0.18, 0.14, 0.02]
    H.chain(bone, "blade", pts, [(0.04, w) for w in widths], sides=4)                  # chapa fina: lâmina, não cauda
    out = [(0.0, -0.1), (-0.05, -0.12), (-0.13, -0.1), (-0.16, 0.02), (-0.1, 0.13)]     # dorso escuro por fora da curva
    spine = [(x, py + dy, pz + dz) for (_, py, pz), (dy, dz) in zip(pts[1:], out)] + [pts[5]]
    H.chain(bone, "horn", spine, [(0.055, 0.05)] * 5 + [(0.02, 0.02)], sides=4)
    H.frustum(bone, "horn", (x, y - 0.14, z - 0.2), (x, y - 0.1, z + 0.2), (0.07, 0.05), (0.07, 0.05), sides=4)        # guarda sob o punho
    H.frustum(bone, "cord", (x, y + 0.2, z - 0.1), (x, y - 0.1, z - 0.01), (0.07, 0.07), (0.065, 0.065), sides=6)      # cabo
    H.frustum(bone, "blade_dk", (x, y - 0.5, z + 0.16), (x, y - 0.76, z + 0.22), (0.06, 0.08), (0.03, 0.03), sides=4)   # espora


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
        blade(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(SH, s), mx(EL, s))
        out[f"forearm.{side}"] = (mx(EL, s), mx(HAND, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def calm_throw(arm):
    """Acalma o mergulho de 20 graus da spine no throw_side (na camera de partida fazia o corpo alto parecer encolher)."""
    import bpy
    from mathutils import Quaternion
    act = bpy.data.actions.get("attack")
    if not act:
        return
    arm.animation_data.action = act
    first, last = (int(round(v)) for v in act.frame_range)
    pb = arm.pose.bones["spine"]
    qs = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        qs[f] = Quaternion((1, 0, 0, 0)).slerp(pb.rotation_quaternion.copy(), 0.45)
    for f, q in qs.items():
        pb.rotation_quaternion = q
        pb.keyframe_insert("rotation_quaternion", frame=f)
    pb.rotation_quaternion = (1, 0, 0, 0)
    arm.animation_data.action = None


def _spell_seduction(f, first, last, _hit):
    """Abre os dois braços em leque assimétrico na sedução (cast_staff levantava ambos simétricos à frente, empilhando
    as crescentes de perfil e alinhando a direita de topo sobre o tronco na câmera de partida)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-12, 10, 0), "head": sc(10, -10, 0),
        "arm.L": sc(-48, 12, 48), "forearm.L": sc(-34, 10, 18),
        "arm.R": sc(-10, -28, -82), "forearm.R": sc(-14, -22, -26),
    }, {}


def animate(arm):
    calm_throw(arm)
    K.overlay(arm, {"spell": (_spell_seduction, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


# ataca à distância (5,2) arremessando a crescente da mão direita: osso próprio, some depois do golpe e volta no fim
# do clipe (hand_unit._thrown); a esquerda fica na mão (throw_side usa free=stance, spell abre ambas as lâminas)
THROW = [(THROWN, "forearm.R", mx(HAND, -1), tuple(c + d for c, d in zip(mx(HAND, -1), (0.0, -0.3, 0.52))))]
H.build("h04I", "harpy", PALETTE, make, joints(), extras=THROW, thrown=THROWN,
        hand="R:0.00,1.08,-0.55;L:0.00,0.95,-0.48", keyed=animate)
