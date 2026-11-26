"""Animated sheets: one render per clip, every direction and frame at once."""

import numpy as np

from . import bake, bear, beast, dds, deer, hound, motion, parts, people, pixel, png, rabbit, raiders, ranch, records, shelves, wolf
from . import projection as pj
from .geom import Mesh
from .rig import Rig
from .stage import OUTPUT

PEOPLE_CELL, PEOPLE_ANCHOR = (184, 164), (92, 112)
# Texels per logical pixel: one to one on Retina.
PEOPLE_DENSITY = 2
# Figures are pulled off the ground they stand on: scenery sinks, people do not.
FIGURE_GAIN = 1.28
ANIMAL_DENSITY = 2
# The beast's fur widens every frame; a wider atlas keeps it well under the 8192 the loader takes.
ANIMAL_ATLAS = {"beast": 8192}
GHOST_CELL, GHOST_ANCHOR = (112, 128), (56, 88)
PEOPLE_SCALE = motion.PEOPLE_SCALE
BEAST_CELL, BEAST_ANCHOR = (304, 272), (152, 178)
HOUND_CELL, HOUND_ANCHOR = (96, 88), (48, 58)
RABBIT_CELL, RABBIT_ANCHOR = (84, 88), (42, 58)
DEER_CELL, DEER_ANCHOR = (240, 224), (120, 150)
# P2: threats.
WOLF_CELL, WOLF_ANCHOR = (200, 168), (100, 116)
GIANT_WOLF_CELL, GIANT_WOLF_ANCHOR = (312, 256), (156, 168)
GIANT_BEAR_CELL, GIANT_BEAR_ANCHOR = (296, 248), (148, 164)
FIRE_CELL, FIRE_ANCHOR, FIRE_FRAMES = (56, 80), (28, 62), 8

BASE_CLIPS = (
    ("idle", 4, 4, motion.idle),
    ("walk", motion.WALK_FRAMES, 30, motion.walk),
    ("work", 6, 7, motion.work),
    ("attack", 5, 14, motion.attack),
    ("down", 1, 1, motion.down),
)
# Each trade looks like itself, with its own tool in the hand.
TOOL_CLIPS = (
    ("chop", 6, 8, motion.chop),
    ("mine", 6, 7, motion.mine),
    ("gather", 6, 6, motion.gather),
    ("dig", 6, 7, motion.dig),
    ("fish", 6, 4, motion.fish),
)
TOOLS = {"chop": "axe", "mine": "pick", "dig": "shovel", "fish": "rod"}
PEOPLE_CLIPS = BASE_CLIPS + TOOL_CLIPS
GUARD_CLIPS = tuple(c for c in BASE_CLIPS if c[0] != "work")
# The village's troops: what the guard does, and a fall that lies flat (the game asks for `die`).
TROOP_CLIPS = tuple(c for c in BASE_CLIPS if c[0] in ("idle", "walk", "attack")) + (("die", 1, 1, motion.down),)
# Name, look, what the hand holds.
TROOPS = (
    ("spearman", people.SPEARMAN, "spear"),
    ("archer", people.ARCHER, "bow"),
    ("torchbearer", people.TORCHBEARER, "torch"),
    ("conjurer", people.CONJURER, "staff"),
)
GHOST_CLIPS = (("idle", 4, 4, motion.float_by), ("walk", 4, 6, motion.float_by))


def standing_lift(rig, skinned, clips, solid=slice(None)):
    """How far each pose must rise so the lowest point rests on the ground. Hairs do not hold a body up."""
    out = {}
    for name, frames, _, pose in clips:
        for frame in range(frames):
            stance = pose(frame, frames)
            if stance.planted:
                continue
            rig.pose(stance)
            out[(name, frame)] = -float(rig.deformed(skinned)[solid, 2].min())
    return out


class Sheet:
    def __init__(self, stage, rig, cell, anchor, scale=1.0, density=1, across=shelves.ATLAS_WIDTH):
        self.stage, self.rig, self.cell, self.anchor, self.scale, self.density, self.across = stage, rig, cell, anchor, scale, density, across

    def posed(self, meshes, clip, lift, tools=None):
        """meshes(frame) gives the meshes worn in that frame. Returns one row per direction."""
        name, frames, _, pose = clip
        tool = (tools or {}).get(name)
        flat = []
        for frame in range(frames):
            mesh = _joined(meshes(frame) + ([people.held(tool, frame)] if tool else []))
            skinned = self.rig.skin(mesh)
            self.rig.pose(pose(frame, frames))
            verts = self.rig.deformed(skinned)
            verts[:, 2] += lift.get((name, frame), 0.0)
            verts *= self.scale
            flat.append((verts, mesh))
            _forget(skinned)
        return [[(verts @ bake.facing(d).T, mesh) for verts, mesh in flat] for d in range(8)]

    def build(self, name, clips, meshes, lift, shadow=True, outline=True, opacity=1.0, tools=None):
        width, height = (side * self.density for side in self.cell)
        columns = max(frames for _, frames, _, _ in clips)
        sheet = np.zeros((height * 8 * len(clips), width * columns, 4), dtype=np.float32)
        entries = []
        for i, clip in enumerate(clips):
            rows = self.posed(meshes, clip, lift, tools)
            image = bake.grid(self.stage, rows, self.cell, self.anchor, shadow, outline, density=self.density)
            image[..., :3] = np.minimum(image[..., :3] * FIGURE_GAIN, 1)
            image[..., 3] *= opacity
            _check_room(name, clip, image, (width, height))
            top = i * 8 * height
            sheet[top: top + image.shape[0], : image.shape[1]] = image
            entries.append(records.clip(clip[0], i * 8, 8, clip[1], clip[2]))
        file = f"creatures/{name}.dds"
        atlas, crops = shelves.pack(sheet, (width, height), self.across)
        dds.write(OUTPUT / file, atlas)
        return records.sprite(name, file, (width, height), [a * self.density for a in self.anchor], entries, self.density, crops)


def _joined(meshes):
    if len(meshes) == 1:
        return meshes[0]
    out = Mesh("joined")
    for mesh in meshes:
        out.merge(mesh)
    return out


def _forget(obj):
    import bpy

    data = obj.data
    bpy.data.objects.remove(obj)
    bpy.data.meshes.remove(data)


def _check_room(name, clip, image, cell):
    width, height = cell
    solid = image[..., 3] > 0.99
    columns, rows = image.shape[1] // width, image.shape[0] // height
    touching = np.zeros_like(solid)
    touching[::height] = touching[height - 1::height] = True
    touching[:, ::width] = touching[:, width - 1::width] = True
    for y, x in zip(*np.nonzero(solid & touching)):
        print(f"ART_CLIPPED {name} {clip[0]} dir={y // height} frame={x // width} of {rows}x{columns}")
        return


def build(stage):
    folk = Rig(stage, "neighbours", people.BONES)
    made = _neighbours(stage, folk) + _troops(stage, folk) + _others(stage, folk) + _animals(stage) + _menace(stage, folk)
    made.append(_fire(stage))
    records.save("creatures", {"sprites": made})


def _neighbours(stage, folk):
    sheet = Sheet(stage, folk, PEOPLE_CELL, PEOPLE_ANCHOR, PEOPLE_SCALE, PEOPLE_DENSITY)
    lift = standing_lift(folk, folk.skin(people.body(people.GENERIC)), PEOPLE_CLIPS)
    out = []
    for seat, look in enumerate(people.NEIGHBOURS):
        assert look.cloak == people.WOOLS[seat], "cloaks must follow src/sim/setup.zig"
        mesh = people.body(look, seed=f"villager {seat}")
        out.append(sheet.build(f"villager_{seat}", PEOPLE_CLIPS, lambda f, m=mesh: [m], lift, tools=TOOLS))
    hidden = people.body(people.GENERIC, kind="holdout")
    for item in ("torch", "spear", "silver"):
        worn = lambda f, i=item: [people.held(i, f), hidden]
        # At work the hand holds the trade's tool, not this.
        out.append(sheet.build(f"hand_{item}", BASE_CLIPS, worn, lift, shadow=False))
    mesh = _joined([people.body(people.GUARD, seed="guard"), people.held("halberd")])
    out.append(sheet.build("guard", GUARD_CLIPS, lambda f: [mesh], lift))
    pedlar = people.body(people.PEDDLER, seed="peddler")
    out.append(sheet.build("peddler", GUARD_CLIPS, lambda f: [pedlar], lift))
    return out


def _troops(stage, folk):
    sheet = Sheet(stage, folk, PEOPLE_CELL, PEOPLE_ANCHOR, PEOPLE_SCALE, PEOPLE_DENSITY)
    lift = standing_lift(folk, folk.skin(people.body(people.GENERIC)), TROOP_CLIPS)
    out = []
    for name, look, weapon in TROOPS:
        body = people.body(look, seed=name)
        meshes = (lambda f, b=body, w=weapon: [b, people.held(w, f)]) if weapon else (lambda f, b=body: [b])
        out.append(sheet.build(name, TROOP_CLIPS, meshes, lift))
    return out + _household(stage, folk, lift)


# S2: the child is this much smaller; src/core/config.zig family.child_scale must say the same.
CHILD_SCALE = 0.8


def _household(stage, folk, lift):
    """The wanderer, a spouse and a child on the people rig: standing, walking and lying down."""
    out = []
    for name, look, scale in (("wanderer", people.WANDERER, 1.0), ("spouse", people.SPOUSE, 0.96), ("child", people.CHILD, CHILD_SCALE)):
        mesh = people.body(look, seed=name)
        sheet = Sheet(stage, folk, PEOPLE_CELL, PEOPLE_ANCHOR, PEOPLE_SCALE * scale, PEOPLE_DENSITY)
        out.append(sheet.build(name, GUARD_CLIPS, lambda f, m=mesh: [m], lift))
    return out


def rebake_troops(stage):
    """The troops again; everything else as it was baked."""
    folk = Rig(stage, "neighbours", people.BONES)
    fresh = {s["id"]: s for s in _troops(stage, folk)}
    meta = records.load("creatures")
    kept = [fresh.pop(s["id"], s) for s in meta["sprites"]]
    meta["sprites"] = kept + list(fresh.values())
    records.save("creatures", meta)


def _others(stage, folk):
    ghost = Sheet(stage, folk, GHOST_CELL, GHOST_ANCHOR, PEOPLE_SCALE)
    spectre = people.spectre()
    return [
        ghost.build("ghost", GHOST_CLIPS, lambda f: [spectre], {}, shadow=False, outline=False, opacity=0.6),
        _captive(stage, folk),
    ]


def _captive(stage, folk):
    body = people.body(people.CAPTIVE, seed="captive")
    skinned = folk.skin(body)
    folk.pose(motion.kneel())
    verts = folk.deformed(skinned)
    verts[:, 2] -= verts[:, 2].min()
    _forget(skinned)
    scene = Mesh("captive")
    body.verts = list(verts @ bake.facing(1).T)
    scene.merge(body)
    scene.tube([(-0.42, -0.42, 0), (-0.45, -0.45, 1.5)], [0.11, 0.08], "weathered")
    for z in (0.5, 0.62, 0.74):
        ring = [(-0.42 + 0.3, -0.42 + 0.02, z), (-0.5, -0.5, z + 0.03), (-0.1, -0.42, z)]
        scene.tube(ring, 0.035, "linen", sides=4)
    image, anchor = bake.still(stage, scene, shadow=True)
    file = "world/captive.png"
    png.write(OUTPUT / file, image)
    return records.sprite("captive", file, (image.shape[1], image.shape[0]), anchor, [records.clip("still")])


def _animals(stage):
    return [_animal(stage, name) for name in ANIMALS]


ANIMALS = {
    "beast": (beast, BEAST_CELL, BEAST_ANCHOR, beast.SCALE),
    "dog": (hound, HOUND_CELL, HOUND_ANCHOR, 1.0),
    "rabbit": (rabbit, RABBIT_CELL, RABBIT_ANCHOR, rabbit.SCALE),
    "deer": (deer, DEER_CELL, DEER_ANCHOR, deer.SCALE),
    # What a seat keeps (ranch.py); each sheet is the same kind as the game's.
    **{name: (animal, *ranch.CELLS[name], animal.SCALE) for name, animal in ranch.ANIMALS.items()},
    "wolf": (wolf.WOLF, WOLF_CELL, WOLF_ANCHOR, wolf.WOLF.SCALE),
    "giant_wolf": (wolf.GIANT, GIANT_WOLF_CELL, GIANT_WOLF_ANCHOR, wolf.GIANT.SCALE),
    "giant_bear": (bear.BEAR, GIANT_BEAR_CELL, GIANT_BEAR_ANCHOR, bear.SCALE),
}


def _animal(stage, name):
    module, cell, anchor, scale = ANIMALS[name]
    rig = Rig(stage, name, module.BONES)
    mesh = module.mesh()
    lift = standing_lift(rig, rig.skin(mesh), module.CLIPS, mesh.solid())
    return Sheet(stage, rig, cell, anchor, scale, density=ANIMAL_DENSITY, across=ANIMAL_ATLAS.get(name, shelves.ATLAS_WIDTH)).build(name, module.CLIPS, lambda f, m=mesh: [m], lift)


# The people-shaped threats walk, run (the same stride, quicker), strike and fall.
MENACE_CLIPS = (
    ("idle", 4, 4, motion.idle),
    ("walk", motion.WALK_FRAMES, 30, motion.walk),
    ("run", motion.WALK_FRAMES, 30, motion.walk),
    ("attack", 5, 14, motion.attack),
    ("die", 1, 1, motion.down),
)
STONE_CLIPS = (("idle", 1, 1, lambda f, n: motion.idle(0, 4)),)


def _menace(stage, folk):
    """Raiders, pirates, the statue asleep and awake, the spirit hunter and the pirates' boat."""
    sheet = Sheet(stage, folk, PEOPLE_CELL, PEOPLE_ANCHOR, PEOPLE_SCALE, PEOPLE_DENSITY)
    lift = standing_lift(folk, folk.skin(people.body(people.GENERIC)), MENACE_CLIPS)
    out = []
    for name, mesh, clips in (
        ("raider", raiders.raider(raiders.RAIDER, "raider"), MENACE_CLIPS),
        ("pirate", raiders.raider(raiders.PIRATE, "pirate"), MENACE_CLIPS),
        ("statue", raiders.statue(False), STONE_CLIPS),
        ("statue_awake", raiders.statue(True), MENACE_CLIPS),
    ):
        out.append(sheet.build(name, clips, lambda f, m=mesh: [m], lift))
    ghost = Sheet(stage, folk, GHOST_CELL, GHOST_ANCHOR, PEOPLE_SCALE)
    spirit = raiders.hunter()
    out.append(ghost.build("spirit_hunter", GHOST_CLIPS, lambda f: [spirit], {}, shadow=False, outline=False, opacity=0.7))
    out.append(_boat(stage))
    return out


def _boat(stage):
    image, anchor = bake.still(stage, raiders.boat(), shadow=True)
    file = "world/boat.png"
    png.write(OUTPUT / file, image)
    return records.sprite("boat", file, (image.shape[1], image.shape[0]), anchor, [records.clip("still")])


def rebake_people(stage):
    """The eight neighbours, the held overlays and the guard again; animals and others as they were."""
    folk = Rig(stage, "neighbours", people.BONES)
    fresh = {s["id"]: s for s in _neighbours(stage, folk)}
    meta = records.load("creatures")
    known = {s["id"] for s in meta["sprites"]}
    meta["sprites"] = [fresh.get(s["id"], s) for s in meta["sprites"]] + [s for i, s in fresh.items() if i not in known]
    records.save("creatures", meta)


def rebake_household(stage):
    """The wanderer, spouse and child alone; everything else as it was baked."""
    folk = Rig(stage, "neighbours", people.BONES)
    lift = standing_lift(folk, folk.skin(people.body(people.GENERIC)), PEOPLE_CLIPS)
    fresh = {s["id"]: s for s in _household(stage, folk, lift)}
    meta = records.load("creatures")
    meta["sprites"] = [fresh.get(s["id"], s) for s in meta["sprites"] if s["id"] not in fresh or True]
    meta["sprites"] += [s for i, s in fresh.items() if i not in {t["id"] for t in meta["sprites"]}]
    records.save("creatures", meta)


def rebake_menace(stage):
    """The threats of P2 only (wolves, the bear, raiders, statues, the spirit, the boat); every other sheet as it was baked."""
    folk = Rig(stage, "neighbours", people.BONES)
    fresh = [_animal(stage, name) for name in ("wolf", "giant_wolf", "giant_bear")] + _menace(stage, folk)
    meta = records.load("creatures")
    kept = [s for s in meta["sprites"] if s["id"] not in {f["id"] for f in fresh}]
    meta["sprites"] = kept + fresh
    records.save("creatures", meta)


def rebake(stage, name):
    """One creature again, the others kept as they were baked."""
    meta = records.load("creatures")
    meta["sprites"] = [_animal(stage, name) if s["id"] == name else s for s in meta["sprites"]]
    records.save("creatures", meta)


def _fire(stage):
    row = []
    for frame in range(FIRE_FRAMES):
        m = Mesh(f"fire {frame}")
        parts.flames(m, 0, 0, 0.05, 1.25, count=5, phase=frame / FIRE_FRAMES)
        for i in range(4):
            rise = (frame / FIRE_FRAMES + i / 4) % 1
            spot = pj.RIGHT * (0.22 * (-1) ** i * rise) + np.array([0, 0, 0.7 + 0.9 * rise])
            m.ball(spot, 0.05 * (1 - rise) + 0.02, "flame", detail=0, kind="glow")
        row.append((m.array(), m))
    image = bake.grid(stage, [row], FIRE_CELL, FIRE_ANCHOR, shadow=False, outline=False)
    png.write(OUTPUT / "creatures/fire.png", image)
    return records.sprite("fire", "creatures/fire.png", FIRE_CELL, FIRE_ANCHOR, [records.clip("burn", frames=FIRE_FRAMES, fps=10)])
