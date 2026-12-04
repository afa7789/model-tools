"""Lanca-Glaives / Glaive Thrower (e002), geometry standard v2: a winged griffin chariot that spins a three-bladed
moon glaive on a mast and throws it.

    UNIT_SCRIPT=tools/v2/units/e002.py OUT_ID=e002-v2 tools/blender/hand_review.sh e002 vehicle

Against the Balista (e005: a boat under a crossbow, blue fletching) this one is read by the glaive: three wide white
sickle blades on a gold hub, level over the deck, the largest light mass from the match camera, and by the two swept
teal wings. The hull is one lofted boat skin with a gold gunwale and a flat gold tail; the griffin is a lofted neck, a
hull skull and a hooked beak drawn in profile; each wing is two drawn plates (brown primaries, teal coverts) behind a
gold leading edge, swept clear of the glaive's disc; each axle hangs from a drawn yoke.

Skeleton, joints, extras and the keyed clips are the original's (tools/blender/units/e002.py), unchanged. rotor()
keeps the original's piece order (mast, collar, hub, three blades: projectiles.py takes pieces 2-5 as the thrown
glaive); what it adds comes after them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # the original's tones
    "gold": 0xE0AA2C, "gold_dk": 0xB07F1C, "brown": 0x6B4527, "brown_dk": 0x4E321B, "teal": 0x2E9C84,
    "white": 0xE9E9E4, "red": 0x9A2A1A,
    # facet steps and the parts that must read apart
    "gold_lt": 0xF2C650, "brown_lt": 0x8A5C36, "teal_dk": 0x1F7566, "steel": 0xB4C0C4, "feather": 0x7A4E2C,
}
GOLD = ("gold_lt", "gold", "gold_dk")
WOOD = ("brown_lt", "brown", "brown_dk")

R = 0.36                                    # raio do pneu
WX0, WX1 = 0.58, 0.82                       # face interna / externa (lado esquerdo)
AXLES = (("wheel1", "wheel2", 0.7), ("wheel3", "wheel4", -0.7))
HUB = (0.0, 1.0, 0.42)                      # pe do mastro do rotor
ROTOR_Y, ROTOR_R = 2.06, 1.25

# the boat's stations: (z, half width at the sheer, keel height, sheer height)
STATIONS = ((0.96, 0.16, 0.7, 0.98), (0.62, 0.46, 0.5, 1.0), (0.1, 0.6, 0.44, 1.02), (-0.6, 0.6, 0.46, 1.02),
            (-1.0, 0.44, 0.56, 1.04), (-1.3, 0.18, 0.76, 1.06))
SPLAY, RAKE = 0.42, 0.22                    # a wing leans out with height and opens toward the stern


def station(w, keel, sheer):
    """A boat section in metres: sheer, side, bilge, flat keel; the deck is the face across the top."""
    h = sheer - keel
    half = [(w, sheer), (w * 0.94, keel + 0.55 * h), (w * 0.56, keel + 0.15 * h), (w * 0.14, keel)]
    return half + [(-a, b) for a, b in reversed(half)]


def body():
    skin = S.loft("hull", "brown", [((0, 0, z), station(w, k, s)) for z, w, k, s in STATIONS], axis=Z, side=X, front=Y)
    S.tritone(skin, WOOD, under=-0.62)
    for s in (-1, 1):                                                                              # gunwale
        S.loft("hull", GOLD, [((s * (w - 0.01), sh + 0.01, z), 0.05, 0.065) for z, w, _, sh in STATIONS], shape="rect",
               side=X, front=Y)
    S.box("hull", "gold", (0, 1.03, 0.42), (0.86, 0.1, 0.5), bevel=0.03)                             # mast step
    # tail: one flat gold blade drawn in plan, a spear point aft
    S.loft("hull", GOLD, [((0, 0.96, -1.1), 0.17, 0.1), ((0, 1.0, -1.36), 0.22, 0.09), ((0, 1.0, -1.62), 0.12, 0.07),
                          ((0, 0.98, -1.88), 0.0)], sides=4, shape="point", side=X, front=Y)
    moon = [(0.36, 0.78), (0.86, 0.7), (1.2, 0.82), (1.36, 1.12), (1.3, 1.46), (1.0, 1.76), (1.12, 1.42), (1.12, 1.18),
            (0.98, 1.0), (0.7, 0.96), (0.36, 1.0)]
    for s in (-1, 1):                                                                              # moon horns at the stern
        S.profile("hull", GOLD, moon, 0.2, origin=(0, 0, -1.02), u=X * s, v=Y, bevel=0.035)
    # each axle hangs from a yoke drawn across the keel
    yoke = [(-0.6, 0.27), (-0.6, 0.46), (-0.36, 0.5), (-0.2, 0.66), (0.2, 0.66), (0.36, 0.5), (0.6, 0.46), (0.6, 0.27),
            (0.4, 0.3), (0.24, 0.44), (-0.24, 0.44), (-0.4, 0.3)]
    for _, _, z in AXLES:
        S.profile("hull", "brown_dk", yoke, 0.22, origin=(0, 0, z), u=X, v=Y, bevel=0.03)


def griffin():
    S.loft("hull", GOLD, [((0, 0.58, 0.7), 0.3, 0.26, 0.3), ((0, 0.88, 0.86), 0.38, 0.34, 0.3), ((0, 1.16, 1.0), 0.3, 0.27, 0.28),
                          ((0, 1.42, 1.1), 0.23, 0.22, 0.24)], sides=8, side=X, front=Z)           # breast and neck
    skull = [(s * x, y, z) for s in (-1, 1) for x, y, z in ((0.2, 1.36, 0.9), (0.25, 1.66, 0.94), (0.16, 1.8, 1.12),
                                                            (0.22, 1.66, 1.36), (0.24, 1.42, 1.34), (0.13, 1.3, 1.2))]
    S.hull("hull", GOLD, skull)
    beak = [(1.26, 1.7), (1.5, 1.66), (1.68, 1.5), (1.72, 1.2), (1.58, 1.34), (1.44, 1.38), (1.26, 1.36)]
    S.profile("hull", "gold_dk", beak, 0.27, u=Z, v=Y, bevel=0.04)
    S.profile("hull", "gold_lt", [(1.1, 1.74), (0.7, 2.02), (0.82, 1.7), (0.62, 1.68), (0.9, 1.4)], 0.2, u=Z, v=Y,
              bevel=0.03)                                                                          # crest
    for s in (-1, 1):
        S.box("hull", "red", (s * 0.225, 1.6, 1.24), (0.07, 0.1, 0.14), bevel=0.015)                # eyes


def wing(s):
    """A wing is flat in its own leaning plane: two drawn plates and a gold leading edge, read from (y up, z front)."""
    u, v = Vector((-s * RAKE, 0, 1)), Vector((s * SPLAY, 1, 0))
    origin = Vector((s * (0.3 - SPLAY), 0, 0))

    def pt(y, z):
        return origin + v * y + u * z

    def plate(tone, outline, thick):
        return S.profile("hull", tone, [(z * u.length, y * v.length) for y, z in outline], thick, origin=origin, u=u, v=v)

    lead = [(1.02, 0.44), (1.5, 0.06), (1.95, -0.6), (2.45, -1.06), (2.98, -1.44)]      # clear of the glaive's disc at 2.06
    plate("feather", lead + [(2.6, -1.34), (2.44, -1.76), (2.12, -1.3), (1.94, -1.74), (1.62, -1.26), (1.44, -1.66),
                             (1.18, -1.2), (1.02, -1.34), (1.02, -0.9)], 0.07)            # primaries: three long tips aft
    plate("teal", lead[:-1] + [(2.56, -1.2), (2.3, -1.4), (2.06, -1.0), (1.84, -1.32), (1.6, -0.9), (1.4, -1.18),
                               (1.2, -0.72), (1.02, -0.72)], 0.15)                        # coverts
    S.loft("hull", GOLD, [(pt(y, z), r, r * 1.2) for (y, z), r in zip(lead, (0.1, 0.12, 0.11, 0.09, 0.0))], sides=6)


def blade(tone, deg, outline, y, thick):
    a = math.radians(deg)
    return S.profile("glaive", tone, outline, thick, origin=(HUB[0], y, HUB[2]), u=(math.sin(a), 0, math.cos(a)),
                     v=(math.cos(a), 0, -math.sin(a)))


def rotor():
    """O mastro no osso head (pe no cubo: inclina como braco de lancamento); o cubo dourado e as tres laminas no osso
    proprio `glaive` (de pe no centro do rotor): gira, e e ele que sai no tiro (projectiles.py: pecas 2-5 daqui)."""
    cx, cy, cz = HUB
    top = (cx, ROTOR_Y - 0.1, cz)
    S.lathe("head", "brown_dk", HUB, top, [(0.2, 0.0), (0.2, 0.08), (0.11, 0.2), (0.09, 0.84), (0.13, 1.0)], sides=6)
    S.lathe("head", "teal", (cx, ROTOR_Y - 0.28, cz), top, [(0.13, 0), (0.17, 0.3), (0.17, 1)], sides=6)
    S.lathe("glaive", "gold", top, (cx, ROTOR_Y + 0.2, cz), [(0.2, 0), (0.27, 0.3), (0.27, 0.62), (0.14, 0.9), (0.0, 1.0)], sides=8)
    sickle = [(0.1, 0.2), (0.45, 0.36), (0.8, 0.33), (1.08, 0.16), (ROTOR_R, -0.26), (1.0, -0.1), (0.75, -0.03), (0.45, -0.08),
              (0.1, -0.17)]
    for deg in (0, 125, 235):
        blade("white", deg, sickle, ROTOR_Y, 0.08)
    spine = [(0.1, 0.0), (0.45, 0.1), (0.78, 0.11), (1.03, -0.02), (1.0, -0.1), (0.75, -0.03), (0.45, -0.08), (0.1, -0.17)]
    for deg in (0, 125, 235):                                                             # the blade's second value
        blade("steel", deg, spine, ROTOR_Y, 0.11)


def wheel(bone, s, z):
    a, b = Vector((s * WX0, R, z)), Vector((s * WX1, R, z))
    S.lathe(bone, "gold", a, b, [(R * 0.82, 0), (R, 0.18), (R, 0.82), (R * 0.84, 1)], sides=12)                # tyre
    S.lathe(bone, "brown", a, b, [(R * 0.72, 0.9), (R * 0.72, 1.14), (R * 0.5, 1.2)], sides=10)                # wooden face
    S.lathe(bone, "white", a, b, [(0.13, 1.1), (0.13, 1.34), (0.09, 1.5), (0.0, 2.4)], sides=6)                # hub and spike
    for i in range(5):                                                                                        # lugs: the turn reads
        t = 2 * math.pi * i / 5
        out, along = Vector((0, math.cos(t), math.sin(t))), Vector((0, -math.sin(t), math.cos(t)))
        S.box(bone, "gold_dk", a.lerp(b, 0.5) + out * R, (0.2, 0.09, R * 0.36), bevel=0.02, axes=(X, out, along))


def make():
    body()
    griffin()
    for s in (-1, 1):
        wing(s)
    rotor()
    for bl, br, z in AXLES:
        wheel(bl, 1, z)
        wheel(br, -1, z)


def joints():
    out = {"head": (HUB, (HUB[0], HUB[1], HUB[2] + 0.5))}       # o pe do mastro: o tiro o inclina inteiro
    for bl, br, z in AXLES:
        out[bl] = ((WX0, R, z), (WX1, R, z))
        out[br] = ((-WX0, R, z), (-WX1, R, z))
    return out


EXTRAS = [("glaive", "head", (HUB[0], ROTOR_Y, HUB[2]), (HUB[0], ROTOR_Y + 0.4, HUB[2]))]


# ---------------------------------------------------------------- os clipes daqui (unit_keys.overlay)
# Arfagem positiva: o topo vai a frente. O mastro (head) e a glaive sao daqui no ataque; o resto e o keyed_fire.
def attack(f, first, last, hit):
    """O mastro se inclina para tras enquanto a glaive acelera o giro, chicoteia a frente no golpe e a solta (some no
    quadro do golpe: o jogo lanca a dele dali); a carroca so da um tranco; outra glaive cresce no fim e gira devagar."""
    u = min(1.0, (f - first) / max(hit - first, 1))
    mast = [(first, (0.0,)), (hit - 4, (-22.0,)), (hit - 1, (-26.0,)), (hit, (18.0,)), (hit + 3, (8.0,)),
            (first + round((last - first) * 0.6), (-3.0,)), (last, (0.0,))]
    hull = [(first, (0.0,)), (hit - 1, (2.0,)), (hit + 1, (-5.0,)), (hit + 4, (2.0,)), (hit + 9, (0.0,))]
    spin = 240.0 * u * u if f <= hit else 240.0 + 30.0 * (f - hit)
    pose = {"head": (K.ease(mast, f)[0], 0, 0), "hull": (K.ease(hull, f)[0], 0, 0), "root": (), "glaive": (0, spin, 0)}
    return pose, {"glaive": K.thrown(f, first, last, hit)}


def spinning(turns):
    """A glaive girando `turns` voltas no laco (o laco fecha: voltas inteiras)."""
    def pose_at(f, first, last, hit):
        return {"glaive": (0, 360.0 * turns * (f - first) / max(last - first, 1), 0)}, {}
    return pose_at


def animate(arm):
    K.overlay(arm, {"attack": (attack, ("head", "hull", "root", "glaive")), "idle": (spinning(1), ("glaive",)),
                    "walk": (spinning(1), ("glaive",)), "spell": (spinning(2), ("glaive",))})


H.build("e002", "vehicle", PALETTE, make, joints(), extras=EXTRAS, keyed=animate)
