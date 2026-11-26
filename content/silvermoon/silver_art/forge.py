"""r2-mining-forge: the miner's maul, in the icon family's light (icons.py lays it out)."""

from .geom import Mesh, rot_z


def maul():
    """A long oak haft with a leather grip, a heavy square iron head banded at both faces, leaning like the tools."""
    m = Mesh("icon maul")
    m.tube([(0, 0.95, 0), (0, -0.7, 0)], [0.06, 0.055], "oak_pale", sides=6)
    m.tube([(0, 0.95, 0), (0, 0.6, 0)], [0.07, 0.07], "leather_dark", sides=6)
    m.box((0, -0.78, 0), (0.62, 0.3, 0.3), "iron", bevel=0.03)
    for x in (-0.29, 0.29):
        m.box((x, -0.78, 0), (0.06, 0.34, 0.34), "iron_bright", bevel=0.015)
    m.box((0, -0.6, 0), (0.16, 0.08, 0.16), "iron_bright", bevel=0.015)
    out = Mesh("icon maul leaning")
    out.merge(m, turn=rot_z(0.6))
    return out
