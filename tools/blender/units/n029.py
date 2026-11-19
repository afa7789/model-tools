"""Bear (n029), quadruped: measured on artifacts/model-sheets/refs/n029/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n029.py -- <out.glb>

Scale read off the profile: 350 px per metre (sheet shown at 1932 px), nose at z=+1.0, ground at y=0.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # rust-brown, darker and redder than the Ancient Bear's ochre (n02B)
    "fur": 0xA65A28, "fur_lt": 0xC07434, "fur_dk": 0x74401F, "mane": 0x47291A, "tan": 0x5E3620, "fang": 0xFBF3D8,
    "crest": 0xFFCC1E, "eye": 0xF0A020, "nose": 0x3E2C2A, "belly": 0x6A3C20, "muzzle": 0xD09A5A,
}
# the back, nape to rump: (z, top of the back there, half width of the dark dorsal strip)
BACK = ((0.56, 1.36, 0.1), (0.24, 1.75, 0.2), (-0.12, 1.73, 0.2), (-0.55, 1.37, 0.16), (-0.95, 1.15, 0.11), (-1.08, 1.0, 0.05))

FRONT = ((0.42, 0.95, 0.0), (0.4, 0.5, 0.1), (0.38, 0.1, 0.2))
HIND = ((0.4, 0.95, -0.75), (0.42, 0.5, -0.6), (0.4, 0.1, -0.72))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))


def mir(p, s):
    return (s * p[0], p[1], p[2])


def mane():
    """One dark dorsal strip in place of the small spikes, and the shaggy shoulder fur."""
    for (z0, y0, w0), (z1, y1, w1) in zip(BACK, BACK[1:]):
        H.frustum("spine.2" if z0 > 0 else "spine.1", "mane", (0, y0 - 0.02, z0), (0, y1 - 0.02, z1), (w0, 0.05), (w1, 0.05), sides=6)   # faixa rente ao lombo, afinando
    for s in (-1, 1):       # pelo do ombro colado ao corpo (não aba para o lado)
        H.frustum("spine.2", "fur_lt", (s * 0.5, 1.3, 0.22), (s * 0.66, 0.92, 0.12), (0.2, 0.34), (0.12, 0.2), sides=6)
        H.frustum("spine.1", "fur", (s * 0.42, 1.12, -0.62), (s * 0.5, 0.8, -0.8), (0.2, 0.3), (0.14, 0.2), sides=6)      # anca redonda


def trunk():
    H.frustum("spine.2", "fur", (0, 0.9, 0.52), (0, 1.04, 0.2), (0.36, 0.46), (0.7, 0.6))        # the hump
    H.chain("spine.2", "fur", [(0, 1.2, 0.56), (0, 1.4, 0.24), (0, 1.4, -0.12), (0, 1.2, -0.5)],
            [(0.2, 0.14), (0.46, 0.28), (0.48, 0.26), (0.3, 0.14)], sides=8)                         # corcunda dos ombros acima do lombo
    H.frustum("spine.2", "fur", (0, 1.04, 0.2), (0, 1.04, -0.1), (0.7, 0.6), (0.72, 0.6))
    H.frustum("spine.1", "fur", (0, 1.04, -0.1), (0, 0.9, -0.55), (0.72, 0.6), (0.58, 0.46))
    H.frustum("spine.1", "fur", (0, 0.9, -0.55), (0, 0.78, -0.95), (0.58, 0.46), (0.5, 0.36))
    H.frustum("spine.1", "fur", (0, 0.78, -0.95), (0, 0.74, -1.06), (0.5, 0.36), (0.32, 0.25))
    H.frustum("spine.1", "belly", (0, 0.62, -0.05), (0, 0.55, -0.8), (0.42, 0.12), (0.4, 0.1), sides=4)
    H.frustum("tail.1", "fur", (0, 0.85, -1.0), (0, 0.78, -1.22), (0.14, 0.13), (0.1, 0.1), sides=4)
    H.frustum("tail.2", "fur_dk", (0, 0.78, -1.2), (0, 0.6, -1.4), (0.1, 0.1), (0.02, 0.02), sides=4)
    mane()


NECK, TILT = (0.7, 0.6), math.radians(50)


def hd(p):
    """A point of the head as the idle shows it -> where it is modelled. The quadruped idle and walk carry the
    head about 50 degrees above its rest and the bites snap it down to the rest: the head is drawn low, as it
    idles, and turned down about the neck here."""
    dy, dz = p[1] - NECK[0], p[2] - NECK[1]
    return (p[0], NECK[0] + dy * math.cos(TILT) - dz * math.sin(TILT), NECK[1] + dy * math.sin(TILT) + dz * math.cos(TILT))


def crest():
    """A narrow amber fin on the midline behind the ears (the wide one hid the face); its tip stays the head's
    farthest point from the neck (the maul is read off it)."""
    for z, tip in ((0.72, 1.4), (0.58, 1.68), (0.44, 1.5)):
        H.frustum("head", "crest", hd((0, 1.04, z)), hd((0, tip, z - 0.05)), (0.115, 0.14), (0.03, 0.04), sides=4)


def face(s):
    H.frustum("head", "fur_lt", hd((s * 0.27, 0.84, 0.5)), hd((s * 0.2, 0.8, 0.8)), (0.12, 0.16), (0.06, 0.09), sides=6)     # bochecha
    H.frustum("head", "fur_dk", hd((s * 0.22, 1.06, 0.5)), hd((s * 0.3, 1.26, 0.46)), (0.14, 0.08), (0.09, 0.05), sides=6)   # orelha redonda
    H.frustum("head", "muzzle", hd((s * 0.24, 1.1, 0.53)), hd((s * 0.29, 1.22, 0.5)), (0.07, 0.04), (0.04, 0.03), sides=6)   # miolo da orelha
    H.frustum("head", "mane", hd((s * 0.2, 1.0, 0.7)), hd((s * 0.07, 0.96, 0.84)), (0.1, 0.05), (0.07, 0.04), sides=4)       # sobrancelha
    H.frustum("head", "eye", hd((s * 0.13, 0.93, 0.79)), hd((s * 0.13, 0.93, 0.85)), (0.045, 0.03), (0.04, 0.025), sides=4)
    # presas curtas, dentro da linha da mandíbula (as duas presas-sabre gigantes liam como dois blocos na boca)
    H.frustum("head", "fang", hd((s * 0.085, 0.71, 0.93)), hd((s * 0.09, 0.58, 0.95)), (0.04, 0.04), (0.008, 0.008), sides=4)


def head():
    """Carried low and forward: round skull, brow, wedge snout with a light muzzle, dark nose, lower jaw, short fangs."""
    H.frustum("spine.2", "fur", (0, 0.92, 0.44), hd((0, 0.9, 0.5)), (0.4, 0.42), (0.34, 0.32))                # pescoço grosso: sem vão
    H.chain("head", "fur", [hd((0, 0.88, 0.4)), hd((0, 0.9, 0.6)), hd((0, 0.86, 0.8))],
            [(0.3, 0.28), (0.36, 0.32), (0.25, 0.22)], sides=8)                                              # crânio
    H.frustum("head", "tan", hd((0, 0.86, 0.76)), hd((0, 0.82, 0.88)), (0.25, 0.2), (0.17, 0.14), sides=8)    # máscara escura dos olhos
    H.frustum("head", "muzzle", hd((0, 0.8, 0.84)), hd((0, 0.74, 1.04)), (0.16, 0.13), (0.1, 0.08), sides=8)  # focinho claro em cunha
    H.frustum("head", "belly", hd((0, 0.7, 0.6)), hd((0, 0.66, 0.96)), (0.15, 0.06), (0.08, 0.035), sides=6)   # mandíbula
    H.frustum("head", "nose", hd((0, 0.79, 1.0)), hd((0, 0.78, 1.07)), (0.07, 0.06), (0.05, 0.04), sides=4)
    for s in (-1, 1):
        face(s)
    crest()


def paw(bone, s, ank, reach):
    x, _, z = ank
    H.frustum(bone, "fur_dk", (s * x, 0.24, z), (s * x, 0.05, z + 0.08), (0.17, 0.16), (0.22, 0.2))
    H.frustum(bone, "fur_dk", (s * x, 0.07, z + 0.02), (s * x, 0.05, z + reach), (0.2, 0.08), (0.2, 0.06), sides=4)
    for k in (-1, 0, 1):
        H.frustum(bone, "fang", (s * (x + k * 0.08), 0.05, z + reach - 0.02), (s * (x + k * 0.1), 0.03, z + reach + 0.14), (0.035, 0.03), (0.008, 0.008), sides=4)


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    hind = geo is HIND
    H.frustum(up, "fur", (hip[0], hip[1] + 0.2, hip[2]), (hip[0], hip[1] - 0.15, hip[2]), (0.26, 0.3), (0.27, 0.29))
    H.frustum(up, "fur", (hip[0], hip[1] - 0.1, hip[2]), knee, (0.26, 0.27), (0.17, 0.17))
    H.frustum(lo, "fur" if hind else "fur_dk", knee, (ank[0], 0.25, ank[2]), (0.2, 0.19), (0.23, 0.22))
    paw(lo, s, geo[2], 0.24)


def make():
    trunk()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.9, -0.95), (0, 1.0, -0.1)), "spine.2": ((0, 1.0, -0.1), (0, 1.0, 0.5)),
        "head": ((0, 0.7, 0.6), (0, 0.6, 1.1)),     # low neck: the crest is the point farthest from it (the maul is read off it)
        "tail.1": ((0, 0.85, -1.0), (0, 0.78, -1.22)), "tail.2": ((0, 0.78, -1.22), (0, 0.6, -1.4)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n029", "quadruped", PALETTE, make, joints())
