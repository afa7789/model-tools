"""Efeito 3D do Summon (SkillFxKind::Summon): círculo no chão e fumaça fina na borda, onde a invocação nasce.

    blender -b --python tools/blender/fx_summon.py

Grava assets/fx3d/summon.glb. Autorado em claro (branco e cinza): o motor multiplica pela cor da raça de quem invoca
(render/SkillFx3d, `tint`). Tudo fica no CHÃO ou na BORDA do círculo (raio 0,9): dois anéis (o de fora gira), clarão rasteiro, bolinhas de
fumaça baixas e quatro fiapos finos de até ~1 u. Nada no centro acima do chão: as nuvens grandes no meio e o clarão
em esfera cobriam quem invocava e a unidade recém-nascida por ~1 s (os "blocos brancos"). Termina antes de 1 s.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # o Blender não põe a pasta do script no caminho
from fx_rig import TINY, Fx, annulus, blob, disc, rgb

R = 0.9  # raio do círculo: pouco maior que o corpo de uma unidade comum


def build():
    fx = Fx("summon")
    fx.begin("plate")  # um segundo anel fino por dentro: o disco cheio pintava o chão inteiro sob quem nascia
    fx.revolve(annulus(R * 0.5, R * 0.6, 0.03, 0.01), rgb(0.6, 0.62, 0.68), rgb(0.8, 0.82, 0.88), sides=10)
    fx.anim("plate", [(0, 0.4), (0.15, 1.0), (0.6, 1.0), (0.9, TINY)])
    fx.begin("flash")  # clarão: um disco claro no chão que abre e some (era uma esfera na altura do peito)
    fx.revolve(disc(0.55, 0.03, 0.02), rgb(1.0, 1.0, 1.0), rgb(0.8, 0.82, 0.86), sides=8, flat=True)
    fx.anim("flash", [(0, 0.3), (0.08, 1.5), (0.22, 1.1), (0.3, TINY)])
    fx.begin("rim", head=(0, 0, 0.05))
    fx.revolve(annulus(R - 0.16, R, 0.06, 0.05), rgb(0.85, 0.87, 0.92), rgb(1.0, 1.0, 1.0), sides=12)
    fx.anim("rim", [(0, 0.3, 1, 0), (0.2, 1.0, 1, 0.5), (0.7, 1.0, 1, 1.5), (0.95, TINY, 1, 1.8)])

    fx.begin("puffs")  # fumaça baixa: bolinhas na borda que escorrem para fora
    for i in range(8):
        a = i * math.pi / 4 + 0.2
        fx.revolve(blob(0.13), rgb(0.5, 0.52, 0.58), rgb(0.9, 0.91, 0.95),
                   at=(math.cos(a) * R * 0.85, math.sin(a) * R * 0.85, 0.14), sides=6, jitter=0.15)
    fx.anim("puffs", [(0, 0.5, 0.4), (0.2, 1.0, 1.0), (0.5, 1.2, 1.2), (0.75, 1.3, 0.6), (0.9, TINY)])

    fx.begin("wisps")  # fiapos finos que sobem da borda (nunca do centro)
    for i in range(4):
        a = i * math.pi / 2 + 0.6
        fx.revolve([(0, 0), (0.06, 0), (0.04, 0.55), (0, 0.9)], rgb(0.7, 0.72, 0.78), rgb(1.0, 1.0, 1.0),
                   at=(math.cos(a) * R * 0.8, math.sin(a) * R * 0.8, 0.0), sides=5, jitter=0.1)
    fx.anim("wisps", [(0, 1, TINY), (0.1, 1.0, 0.5), (0.3, 1.0, 1.0), (0.5, 0.9, 1.15), (0.62, TINY)])
    return fx


build().export()
