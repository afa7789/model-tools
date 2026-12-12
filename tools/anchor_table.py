#!/usr/bin/env python3
"""Write assets/unit_anchors.tsv: where on each unit model the body particles of an anchor hang, as a point glued
to a joint of the skin (render/UnitAnchors.hpp), so the cloud follows the animated pose (a sword swing, a hydra's
three heads) instead of a fixed spot beside the body.

    CF_GAME=<castle_fight> python3 tools/anchor_table.py   # rewrite assets/unit_anchors.tsv (in the game: make anchors)
    ... --check   # exit 1 if a row is stale (in the game: make anchors-check)

The game ships the cooked models without joint names (CookedRig keeps only indices), so the names are resolved
here, from the GLB the game loads (assets/models/<id>.glb, same joint order as the .rig/.cook). A point is measured
from the vertices that the joint drives the most, in the skin's bind space (what the palette poses):
  head   = centroid of the head (the rider's on a mount; each neck tip of a hydra: one point per head)
  top    = above the head (top of its vertices + 8% of the model's height)
  front  = front of the head (snout, mouth, visor): the head's forward-most extent, +z
  weapon = tip of what the weapon arm holds (the forearm that drives more geometry, tie = right): the vertex
           farthest from the elbow and highest (staff top, spear point, bow tip)
  hands  = the fist of each forearm (centroid of its last quarter along the bone, near the bone line)
  wings  = centroid of each outer wing
  chest  = centroid of the torso (rider.spine > spine > spine.2 > spine.1 > body)
  muzzle = where a shot leaves when it is not the weapon hand nor the mouth: the row of data/unit_muzzle.tsv
           (unit_id, joint, pick) names the joint and which end of its geometry (front = forward-most, top =
           highest, far = farthest from the joint, fist = the joint's fist, as in `hands`: a bow's grip); a vehicle (hull joint) without a row fires from the front
           of its turret ("head" joint: the barrel's end). The numbers are always measured here, never typed.
  release = seconds into the attack clip at which a thrown weapon leaves the hand: the instant a joint's scale
           collapses in the model's `attack` animation (the prop bone of a spear, an axe, a crescent: the tool
           that builds the model hides it there). The game launches the projectile at that instant, so the weapon
           is never both in the hand and in the air. `-` = nothing is thrown (the game's default release).
  contact = `clip:seconds` (joined by `;`) for each attack clip (attack, attack2, attack3) that carries its contact
           frame (the animation's `extras.contact`, written by the tool that builds the model): the instant of that
           clip at which the blow lands or the shot leaves. The game starts the clip that much BEFORE the sim's hit
           (render/ClipPlayer), so the wind-up is seen and the contact falls on the hit. `-` = unknown (a downloaded
           model): the clip starts on the hit.
Vehicles (a hull joint) and rigs without the joint keep the fixed spot (no cell) for the particle anchors. A cell
is `-` or `joint:x,y,z` points joined by `;`.

The table records each model's sha256 (data/models.tsv): --check fails when a model changed since, so the table is
regenerated with the model, never silently wrong; regenerating refuses while assets/models holds a GLB of another
sha (its <id>.glb.sha256 stamp), so a row is never stamped with a model it was not measured from.
"""
import argparse
import json
import math
import pathlib
import struct
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "blender"))
import game_paths  # noqa: E402

ROOT = game_paths.game()  # the game checkout: CF_GAME, else ./game, else ../castle_fight
MODELS = ROOT / "data/models.tsv"
INSTALLED = ROOT / "assets/models"
TABLE = ROOT / "assets/unit_anchors.tsv"  # vai no pacote (data/ não vai)
ANCHORS = ("head", "top", "front", "weapon", "hands", "wings", "chest", "muzzle")
MUZZLES = ROOT / "data/unit_muzzle.tsv"  # unit_id, joint, pick (front | top | far | fist), note
HEADER = "unit_id\tsha256\t" + "\t".join(ANCHORS) + "\trelease\tcontact"
FPS = 24.0       # the model tool keys its clips at 24 frames a second (a glTF key's time = its frame / FPS)
SAMPLE = 0.017   # raylib's glTF loader resamples a clip every 17 ms and holds a key until the next one's time
GAME_FPS = 60.0  # the game shows sample int(clip seconds * 60) (render/UnitModels kAnimFps)


def game_time(seconds):
    """The game's clip time at which the key at glTF time `seconds` is on screen: the MIDDLE of the first 17 ms sample at
    or after it. The game draws sample int(clip seconds * 60) and the cell is written with 3 decimals: the sample's own
    start (23/60 written 0.383) truncated to the sample BEFORE (22: the weapon 2% short of a blade's contact key, 13% of
    a bow's), which is the pose a hit-stop froze on."""
    return (math.ceil(seconds / SAMPLE - 1e-6) + 0.5) / GAME_FPS
GONE = 0.5       # release: a joint scaled below this is a thrown weapon that left the hand
TOP_PAD = 0.08   # top = head top + this fraction of the model height
FIST = 0.75      # hands: vertices past this fraction of the forearm's length along the bone
NEAR_BONE = 0.1  # ... and within this fraction of the model height from the bone line


# ---------------------------------------------------------------- glb
def read_glb(path):
    data = path.read_bytes()
    size = struct.unpack_from("<I", data, 12)[0]
    doc = json.loads(data[20:20 + size])
    at = 20 + size
    return doc, data[at + 8:at + 8 + struct.unpack_from("<I", data, at)[0]]


_FMT = {5126: "f", 5123: "H", 5125: "I", 5121: "B"}
_COMPONENTS = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def accessor(doc, blob, index):
    acc = doc["accessors"][index]
    view = doc["bufferViews"][acc["bufferView"]]
    fmt, count = _FMT[acc["componentType"]], _COMPONENTS[acc["type"]]
    stride = view.get("byteStride", struct.calcsize(fmt) * count)
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    return [struct.unpack_from("<" + fmt * count, blob, start + k * stride) for k in range(acc["count"])]


# ---------------------------------------------------------------- 4x4 (row-major lists, column vectors)
def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def apply(m, p):
    return tuple(m[i][0] * p[0] + m[i][1] * p[1] + m[i][2] * p[2] + m[i][3] for i in range(3))


def inverse(m):
    a = [list(row) + [1.0 if i == j else 0.0 for j in range(4)] for i, row in enumerate(m)]
    for c in range(4):
        pivot = max(range(c, 4), key=lambda r: abs(a[r][c]))
        a[c], a[pivot] = a[pivot], a[c]
        div = a[c][c]
        a[c] = [v / div for v in a[c]]
        for r in range(4):
            if r != c and a[r][c] != 0.0:
                k = a[r][c]
                a[r] = [v - k * w for v, w in zip(a[r], a[c])]
    return [row[4:] for row in a]


def from_gltf(m16):
    return [[m16[0], m16[4], m16[8], m16[12]], [m16[1], m16[5], m16[9], m16[13]],
            [m16[2], m16[6], m16[10], m16[14]], [0.0, 0.0, 0.0, 1.0]]


def local_of(node):
    if "matrix" in node:
        return from_gltf(node["matrix"])
    x, y, z, w = node.get("rotation", [0, 0, 0, 1])
    sx, sy, sz = node.get("scale", [1, 1, 1])
    t = node.get("translation", [0, 0, 0])
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return [[r[i][0] * sx, r[i][1] * sy, r[i][2] * sz, t[i]] for i in range(3)] + [[0.0, 0.0, 0.0, 1.0]]


class Skin:
    """Joints (in the skin's order = the palette's), their rest worlds and the bind-space vertices each one
    drives the most."""

    def __init__(self, doc, blob):
        nodes = doc["nodes"]
        self.parent = {c: i for i, n in enumerate(nodes) for c in n.get("children", [])}
        self.world = {}
        for i in range(len(nodes)):
            self._world(nodes, i)
        skin = doc["skins"][0]
        self.joints = skin["joints"]
        self.names = [nodes[j].get("name", "") for j in self.joints]
        ibm = accessor(doc, blob, skin["inverseBindMatrices"]) if "inverseBindMatrices" in skin else None
        self.bind = [inverse(from_gltf(ibm[k])) if ibm else [[float(i == j) for j in range(4)] for i in range(4)]
                     for k in range(len(self.joints))]
        self.verts = {k: [] for k in range(len(self.joints))}
        for index, node in enumerate(nodes):
            if "mesh" in node:
                self._add_mesh(doc, blob, index, node)

    def _world(self, nodes, i):
        if i not in self.world:
            m = local_of(nodes[i])
            self.world[i] = mul(self._world(nodes, self.parent[i]), m) if i in self.parent else m
        return self.world[i]

    def _add_mesh(self, doc, blob, index, node):
        rigid = self._rigid_joint(index)
        for prim in doc["meshes"][node["mesh"]]["primitives"]:
            at = prim["attributes"]
            pos = accessor(doc, blob, at["POSITION"])
            if "JOINTS_0" in at:
                for p, js, ws in zip(pos, accessor(doc, blob, at["JOINTS_0"]), accessor(doc, blob, at["WEIGHTS_0"])):
                    self.verts[js[max(range(4), key=lambda q: ws[q])]].append(p)
            elif rigid is not None:
                # bind-space point that the joint's palette poses like the rigid child: bind · restWorld⁻¹ · mesh
                to_bind = mul(self.bind[rigid], mul(inverse(self.world[self.joints[rigid]]), self.world[index]))
                self.verts[rigid].extend(apply(to_bind, p) for p in pos)

    def held_by(self, k):
        """Joint k and the prop joints right under it: a weapon on its own bone (a thrown spear) is still the hand's."""
        node = self.joints[k]
        return [k] + [j for j, n in enumerate(self.joints) if self.parent.get(n) == node and self.verts[j]]

    def _rigid_joint(self, index):
        at = self.parent.get(index)
        while at is not None and at not in self.joints:
            at = self.parent.get(at)
        return None if at is None else self.joints.index(at)

    def find(self, *names):
        for name in names:
            if name in self.names and self.verts[self.names.index(name)]:
                return self.names.index(name)
        return None

    def axis(self, k):
        """The bone's direction (+y of the joint, head to tail) and its head, in bind space."""
        w = self.bind[k]
        return (w[0][1], w[1][1], w[2][1]), (w[0][3], w[1][3], w[2][3])


def centroid(points):
    n = len(points)
    return tuple(sum(p[i] for p in points) / n for i in range(3))


def height_of(skin):
    ys = [p[1] for vs in skin.verts.values() for p in vs]
    return max(ys) - min(ys) if ys else 0.0


# ---------------------------------------------------------------- the rules
def heads(skin):
    """The head joints: the rider's, the creature's, or every neck tip (hydra)."""
    one = skin.find("rider.head", "head")
    if one is not None:
        return [one]
    tips = {}
    for k, name in enumerate(skin.names):
        if name.startswith("neck") and "." in name and skin.verts[k]:
            chain, seg = name.split(".", 1)
            if seg.isdigit() and int(seg) > tips.get(chain, (0, -1))[0]:
                tips[chain] = (int(seg), k)
    return [k for _, k in sorted(tips.values(), key=lambda t: abs(centroid(skin.verts[t[1]])[0]))]


def head_points(skin, _height):
    return [(k, centroid(skin.verts[k])) for k in heads(skin)]


def top_points(skin, height):
    out = []
    for k in heads(skin):
        c = centroid(skin.verts[k])
        out.append((k, (c[0], max(p[1] for p in skin.verts[k]) + TOP_PAD * height, c[2])))
    return out


def front_points(skin, _height):
    out = []
    for k in heads(skin):
        c = centroid(skin.verts[k])
        out.append((k, (c[0], c[1], max(p[2] for p in skin.verts[k]))))
    return out


def forearms(skin):
    return [k for k in (skin.find("rider.forearm.R", "forearm.R"), skin.find("rider.forearm.L", "forearm.L"))
            if k is not None]


def extent(points):
    return sum((max(p[i] for p in points) - min(p[i] for p in points)) ** 2 for i in range(3))


def weapon_points(skin, _height):
    arms = forearms(skin)
    if not arms:
        return []
    held = {a: [(j, p) for j in skin.held_by(a) for p in skin.verts[j]] for a in arms}
    k = max(arms, key=lambda a: (extent([p for _, p in held[a]]), a == arms[0]))
    _, elbow = skin.axis(k)
    # a ponta: longe do cotovelo e para cima (o topo do cajado, a ponta da lança, o arco), não o pé do cajado; presa ao
    # osso que a leva (a lança arremessada tem osso próprio sob o antebraço)
    return [max(held[k], key=lambda jp: distance(jp[1], elbow) + jp[1][1] - elbow[1])]


def distance(a, b):
    return sum((a[i] - b[i]) ** 2 for i in range(3)) ** 0.5


def fist(skin, k, height):
    """Centroid of the forearm's last quarter, only the vertices near the bone line (the arm and fist, not the
    staff or shield it holds)."""
    axis, head = skin.axis(k)
    along = []
    for p in skin.verts[k]:
        d = tuple(p[i] - head[i] for i in range(3))
        a = sum(d[i] * axis[i] for i in range(3))
        perp = sum((d[i] - a * axis[i]) ** 2 for i in range(3)) ** 0.5
        along.append((a, perp, p))
    near = [t for t in along if t[1] <= NEAR_BONE * height]
    near = near if len(near) >= 8 else along
    lo, hi = min(t[0] for t in near), max(t[0] for t in near)
    cut = lo + FIST * (hi - lo)
    return centroid([p for a, _, p in near if a >= cut])


def hands_points(skin, height):
    return [(k, fist(skin, k, height)) for k in forearms(skin)]


def wings_points(skin, _height):
    return [(k, centroid(skin.verts[k])) for k in (skin.find("wing1.lower"), skin.find("wing2.lower")) if k is not None]


def chest_points(skin, _height):
    k = skin.find("rider.spine", "spine", "spine.2", "spine.1", "body")
    return [] if k is None else [(k, centroid(skin.verts[k]))]


RULES = (head_points, top_points, front_points, weapon_points, hands_points, wings_points, chest_points)
PICKS = {"front": lambda p, head: p[2], "top": lambda p, head: p[1], "far": lambda p, head: distance(p, head)}


def muzzles():
    if not MUZZLES.exists():
        return {}
    rows = (line.split("\t") for line in MUZZLES.read_text().splitlines()[1:] if line and not line.startswith("#"))
    return {r[0]: (r[1], r[2]) for r in rows}


def muzzle_points(skin, unit_id, table, height):
    """The end of the named joint's geometry: the mean of the vertices within 12% of the extreme along the pick;
    "fist" is the joint's fist instead (a bow: the arrow leaves the grip, not the tip of the upper limb)."""
    joint, pick = table.get(unit_id, ("head", "front") if "hull" in skin.names else (None, None))
    k = skin.find(joint) if joint else None
    if k is None:
        return []
    if pick == "fist":
        return [(k, fist(skin, k, height))]
    _, head = skin.axis(k)
    score = [PICKS[pick](p, head) for p in skin.verts[k]]
    lo, hi = min(score), max(score)
    return [(k, centroid([p for p, v in zip(skin.verts[k], score) if v >= hi - 0.12 * (hi - lo)]))]


MUZZLE_TABLE = muzzles()


def release_cell(doc, blob):
    """Seconds into the `attack` animation (the game's clip time) at which a joint's scale is first below GONE;
    `-` when no joint collapses."""
    clip = next((a for a in doc.get("animations", []) if a.get("name") == "attack"), None)
    best = None
    for channel in clip["channels"] if clip else []:
        if channel["target"].get("path") != "scale":
            continue
        sampler = clip["samplers"][channel["sampler"]]
        times = [t[0] for t in accessor(doc, blob, sampler["input"])]
        sizes = [max(s) for s in accessor(doc, blob, sampler["output"])]
        for (t0, s0), (t1, s1) in zip(zip(times, sizes), zip(times[1:], sizes[1:])):
            if s0 >= GONE > s1:
                at = game_time(t1)      # the key that hides it: no blend on the way to it
                best = at if best is None else min(best, at)
                break
    return "-" if best is None else f"{best:.3f}"


def contact_cell(doc):
    """`index:seconds` of every attack clip whose animation carries its contact frame."""
    out = [f"{i}:{game_time(a['extras']['contact'] / FPS):.3f}" for i, a in enumerate(doc.get("animations", []))
           if a.get("name", "").startswith("attack") and (a.get("extras") or {}).get("contact", 0) > 0]
    return ";".join(out) or "-"


def cell(points):
    if not points:
        return "-"
    return ";".join(f"{k}:{p[0]:.3f},{p[1]:.3f},{p[2]:.3f}" for k, p in points)


def unit_row(unit_id, sha):
    path = INSTALLED / f"{unit_id}.glb"
    if not path.exists():
        return None
    doc, blob = read_glb(path)
    if not doc.get("skins"):
        return None
    skin = Skin(doc, blob)
    height = height_of(skin)
    # veículo (casco rígido): o ponto fixo serve para as partículas; só a boca do tiro tem célula
    cells = ["-"] * len(RULES) if "hull" in skin.names else [cell(rule(skin, height)) for rule in RULES]
    cells.append(cell(muzzle_points(skin, unit_id, MUZZLE_TABLE, height)))
    if all(c == "-" for c in cells):
        return None
    return "\t".join([unit_id, sha, *cells, release_cell(doc, blob), contact_cell(doc)])


def model_rows():
    lines = MODELS.read_text().splitlines()
    cols = lines[0].split("\t")
    for line in lines[1:]:
        r = dict(zip(cols, line.split("\t")))
        yield r["unit_id"], r["sha256"]


def check():
    """Every row's sha256 is still the model's (a changed GLB needs the table regenerated)."""
    shas = dict(model_rows())
    stale = sorted({line.split("\t")[0] for line in TABLE.read_text().splitlines()[1:]
                    if shas.get(line.split("\t")[0]) != line.split("\t")[1]})
    if stale:
        print(f"anchor_table: modelos mudaram desde a tabela: {' '.join(stale)}; rode make anchors (no jogo)")
        return 1
    print("ANCHORS_OK")
    return 0


def stale_installs():
    """Ids whose installed GLB (assets/models/<id>.glb.sha256: "<sha da origem> material-vN rig-vN") is not the
    model data/models.tsv names: measuring it would stamp the row with a sha it was not read from."""
    out = []
    for unit_id, sha in model_rows():
        stamp = INSTALLED / f"{unit_id}.glb.sha256"
        if stamp.exists() and stamp.read_text().split()[:1] != [sha]:
            out.append(unit_id)
    return out


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    if parser.parse_args(argv).check:
        return check()
    stale = stale_installs()
    if stale:
        print(f"anchor_table: assets/models não é o de data/models.tsv: {' '.join(stale)}; rode make assets antes "
              "(a tabela não mudou)")
        return 1
    rows = [r for r in (unit_row(u, sha) for u, sha in model_rows()) if r is not None]
    if not rows:
        print("anchor_table: nenhum modelo instalado em assets/models (rode make assets); a tabela não mudou")
        return 1
    TABLE.write_text("\n".join([HEADER, *rows]) + "\n")
    print(f"anchor_table: {len(rows)} unidades")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
