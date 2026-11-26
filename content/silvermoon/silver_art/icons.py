"""Item, evidence, sole and portrait art: one model family, one light."""

import math

import numpy as np

from . import bake, beast, carving, counters, decals, emblems, farm, forge, hunting, motion, nature, people, pixel, png, raiders, ranch, records, wild
from . import projection as pj
from .geom import Mesh, rot_z
from .rig import Rig
from .stage import OUTPUT

SIZE = 96
PORTRAIT = 160
FACTOR = 4
RIM = np.array([0.07, 0.065, 0.06], dtype=np.float32)

THREE_QUARTER = np.eye(3)
FACING_VIEWER = np.stack([pj.RIGHT, pj.DOWN, pj.TOWARD_CAMERA], axis=1)
POINTING_UP = np.stack([-pj.DOWN, pj.RIGHT, pj.TOWARD_CAMERA], axis=1)


def coins(metal, name):
    """r1-purse: a short stack of struck money, one more lying beside it, a raised boss on the top face."""
    m = Mesh(f"icon coin {name}")
    for i, nudge in enumerate((0.0, 0.03, -0.02, 0.015)):
        z = i * 0.11
        m.tube([(nudge, -nudge, z), (nudge, -nudge, z + 0.09)], [0.4, 0.4], metal, sides=14, shade=0.86 + 0.05 * i)
    m.tube([(0.56, 0.42, 0.0), (0.56, 0.42, 0.09)], [0.34, 0.34], metal, sides=14, shade=0.8)
    m.ball((0.0, 0.0, 0.44), (0.17, 0.17, 0.025), metal, detail=1, shade=1.15)
    return m


ITEMS = {
    "wood": (emblems.wood, THREE_QUARTER),
    "food": (emblems.food, THREE_QUARTER),
    "iron": (emblems.iron, THREE_QUARTER),
    "silver": (emblems.silver, THREE_QUARTER),
    "spear": (lambda: emblems.upright("spear"), FACING_VIEWER),
    "silver_spear": (lambda: emblems.upright("silver"), FACING_VIEWER),
    "torch": (lambda: emblems.upright("torch"), FACING_VIEWER),
    "trap": (lambda: nature.trap(False), THREE_QUARTER),
    "axe": (lambda: emblems.tool("axe"), FACING_VIEWER),
    "pick": (lambda: emblems.tool("pick"), FACING_VIEWER),
    "shovel": (lambda: emblems.tool("shovel"), FACING_VIEWER),
    "rod": (lambda: emblems.tool("rod"), FACING_VIEWER),
    "bait": (emblems.bait, THREE_QUARTER),
    # r2-fishing: the mod's catch tables, day then night; the designer bait, the enclosure and the diving mask.
    "fish_shell": (emblems.shell, THREE_QUARTER),
    "fish_starfish": (emblems.starfish, THREE_QUARTER),
    "fish_blue": (lambda: emblems.fish("blue"), THREE_QUARTER),
    "fish_green": (lambda: emblems.fish("green"), THREE_QUARTER),
    "fish_hermit_crab": (lambda: emblems.crab("hermit_crab"), THREE_QUARTER),
    "fish_king_crab": (lambda: emblems.crab("king_crab"), THREE_QUARTER),
    "fish_lobster": (emblems.lobster, THREE_QUARTER),
    "fish_bones": (emblems.bones, THREE_QUARTER),
    "fish_jellyfish": (emblems.jellyfish, THREE_QUARTER),
    "fish_red": (lambda: emblems.fish("red"), THREE_QUARTER),
    "fish_blood": (lambda: emblems.fish("blood"), THREE_QUARTER),
    "fish_head_crab": (lambda: emblems.crab("head_crab"), THREE_QUARTER),
    "fish_squid": (emblems.squid, THREE_QUARTER),
    "fish_isopod": (emblems.isopod, THREE_QUARTER),
    "bait_special": (lambda: emblems.bait(True), THREE_QUARTER),
    "enclosure": (emblems.enclosure, THREE_QUARTER),
    "diving_mask": (emblems.diving_mask, THREE_QUARTER),
    # r2-digging: the mod's herbs and wood alcohol.
    "lemongrass": (emblems.lemongrass, THREE_QUARTER),
    "jasmine": (emblems.jasmine, THREE_QUARTER),
    "hops": (emblems.hops, THREE_QUARTER),
    "cinnamon": (emblems.cinnamon, THREE_QUARTER),
    "wood_alcohol": (emblems.wood_alcohol, THREE_QUARTER),
    "meat": (emblems.meat, THREE_QUARTER),
    "hide_small": (lambda: emblems.hide("small"), THREE_QUARTER),
    "hide_deer": (lambda: emblems.hide("deer"), THREE_QUARTER),
    "berries": (wild.icon_berries, THREE_QUARTER),
    "mushroom": (lambda: wild.icon_mushroom(False), THREE_QUARTER),
    "mushroom_rare": (wild.icon_mushroom_rare, THREE_QUARTER),
    "mushroom_bad": (lambda: wild.icon_mushroom(True), THREE_QUARTER),
    "acorns": (wild.icon_acorns, THREE_QUARTER),
    "nugget": (wild.icon_nugget, THREE_QUARTER),
    # r2-farming: the eight seeds, then what each crop drops.
    **{f"seed_{crop}": ((lambda crop=crop: farm.pouch(crop)), THREE_QUARTER) for crop in farm.CROPS},
    **{crop: (farm.ICONS[crop], THREE_QUARTER) for crop in farm.CROPS},
    "jar": (emblems.jar, THREE_QUARTER),
    "water": (lambda: emblems.jar(True), THREE_QUARTER),
    # r2-brewing: the cauldron's drinks.
    "beer": (lambda: emblems.mug("wheat", "beer", top="bone"), THREE_QUARTER),
    "jasmine_tea": (lambda: emblems.cup("grass_dry", "jasmine tea"), THREE_QUARTER),
    "brewed_coffee": (lambda: emblems.mug("soot", "brewed coffee"), THREE_QUARTER),
    "elderflower_cordial": (lambda: emblems.bottle("wheat", "elderflower cordial"), THREE_QUARTER),
    "lemon_elixir": (lambda: emblems.flask("brass", "lemon elixir"), THREE_QUARTER),
    "rose_brew": (lambda: emblems.flask("berry", "rose brew"), THREE_QUARTER),
    "irish_coffee": (lambda: emblems.mug("leather_dark", "irish coffee", glass=True, top="linen"), THREE_QUARTER),
    "tulip_extract": (lambda: emblems.flask("moon", "tulip extract"), THREE_QUARTER),
    "molotov": (lambda: emblems.bottle("russet", "molotov", lit=True), THREE_QUARTER),
    "toxic_mix": (lambda: emblems.flask("grass", "toxic mix"), THREE_QUARTER),
    "smoke_bomb": (emblems.smoke_bomb, THREE_QUARTER),
    "fire_oil": (emblems.fire_oil, THREE_QUARTER),
    "helm": (emblems.helm, THREE_QUARTER),
    "mail": (emblems.mail, THREE_QUARTER),
    "shield": (emblems.shield, FACING_VIEWER),
    "dummy": (emblems.dummy_icon, THREE_QUARTER),
    "cloak": (emblems.cloak, THREE_QUARTER),
    "satchel": (emblems.satchel, THREE_QUARTER),
    "powder": (emblems.powder, THREE_QUARTER),
    "net": (emblems.net, THREE_QUARTER),
    "knife": (emblems.knife, THREE_QUARTER),
    "egg": (emblems.egg, THREE_QUARTER),
    # The animals' shop rows: the body at rest, seen as the world sees it. r2-livestock: the sheep and the pig.
    "sheep": (ranch.ANIMALS["sheep"].mesh, THREE_QUARTER),
    "pig": (ranch.ANIMALS["pig"].mesh, THREE_QUARTER),
    "hen": (ranch.ANIMALS["hen"].mesh, THREE_QUARTER),
    "trophy_wolf": (lambda: raiders.trophy("wolf"), THREE_QUARTER),
    "trophy_bear": (lambda: raiders.trophy("bear"), THREE_QUARTER),
    # r1-purse: money, in the palette's copper-red, silver and brass.
    "coin_copper": (lambda: coins("rust_ore", "copper"), THREE_QUARTER),
    "coin_silver": (lambda: coins("silver", "silver"), THREE_QUARTER),
    "coin_gold": (lambda: coins("brass", "gold"), THREE_QUARTER),
    # r2-hunting: the lodge's goods.
    "spear_bundle": (lambda: hunting.spear_bundle(3), FACING_VIEWER),
    "spear_bundle_big": (lambda: hunting.spear_bundle(15), FACING_VIEWER),
    "hide_raccoon": (lambda: hunting.pelt("raccoon"), THREE_QUARTER),
    "hide_boar": (lambda: hunting.pelt("boar"), THREE_QUARTER),
    "hide_wolf": (lambda: hunting.pelt("wolf"), THREE_QUARTER),
    "hide_bear": (lambda: hunting.pelt("bear"), THREE_QUARTER),
    "tracking_scope": (lambda: hunting.scope(False), THREE_QUARTER),
    "tracking_mastery": (lambda: hunting.scope(True), THREE_QUARTER),
    "lure": (hunting.lure, THREE_QUARTER),
    "collar": (hunting.collar, THREE_QUARTER),
    "canopy_tent": (hunting.canopy_tent, THREE_QUARTER),
    "hunter_hire": (hunting.hunter_hire, THREE_QUARTER),
    # r2-counters: the throwing dagger, the urn and the mob torch.
    "throwing_dagger": (counters.throwing_dagger, THREE_QUARTER),
    "urn": (counters.urn, THREE_QUARTER),
    "mob_torch": (counters.mob_torch, FACING_VIEWER),
    # r2-woodcraft: what the carving knife makes, and the hunter's boots.
    "acorn_bomb": (carving.acorn_bomb, THREE_QUARTER),
    "hide_drum": (carving.hide_drum, THREE_QUARTER),
    "horn": (carving.horn, THREE_QUARTER),
    "boots": (carving.boots, THREE_QUARTER),
    "wolf_boots": (lambda: carving.boots(True), THREE_QUARTER),
    "scale_armor": (carving.scale_armor, THREE_QUARTER),
    "gambler_kit": (carving.gambler_kit, THREE_QUARTER),
    # r2-mining-forge: the miner's maul.
    "maul": (forge.maul, FACING_VIEWER),
    "evidence_bag": (emblems.evidence_bag, THREE_QUARTER),
    "evidence": (lambda: emblems.evidence_bag(True), THREE_QUARTER),
    "lost_pack": (nature.contract_pack, THREE_QUARTER),
}
CLUES = {
    "boot": (decals.boot, POINTING_UP),
    "paw": (decals.paw, POINTING_UP),
    "transform_ash": (decals.transform_ash, FACING_VIEWER),
    "wool": (decals.wool, THREE_QUARTER),
    "blood": (decals.blood, FACING_VIEWER),
    "body": (decals.shroud, THREE_QUARTER),
    "bones": (decals.bones, THREE_QUARTER),
    "gate_damage": (emblems.gate_damage, FACING_VIEWER),
    "swept": (emblems.broom, FACING_VIEWER),
    "ritual": (decals.ritual, FACING_VIEWER),
    "claw_mark": (decals.claw_mark, POINTING_UP),
}


def build(stage):
    for name, (make, turn) in ITEMS.items():
        _icon(stage, name, make(), turn)
    for name, (make, turn) in CLUES.items():
        _icon(stage, f"clue_{name}", make(), turn)
    for name in emblems.SOLES:
        _icon(stage, f"sole_{name}", emblems.sole(name), FACING_VIEWER)
    _portraits(stage)
    records.save("icons", {"count": len(ITEMS) + len(CLUES) + len(emblems.SOLES) + 9})


def _icon(stage, name, mesh, turn):
    verts = mesh.array() @ turn.T
    flat = np.stack([verts @ pj.RIGHT, verts @ pj.DOWN], axis=1)
    lo, hi = flat.min(0), flat.max(0)
    ppu = (SIZE - 12) / float((hi - lo).max())
    centre = (lo + hi) / 2 * ppu
    stage.clear()
    stage.frame(centre[0] - SIZE / 2, centre[1] - SIZE / 2, SIZE, SIZE, FACTOR, ppu)
    stage.add(verts, mesh)
    png.write(OUTPUT / f"icons/{name}.png", pixel.smooth(_rimmed(stage.render(), 6), FACTOR))


def _rimmed(render, reach):
    """A dark painted contour, so a shape reads on iron and on paper."""
    solid = render[..., 3] > 0.5
    grown = solid.copy()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
        for step in range(2, reach + 1, 2):
            distance = step if dx == 0 or dy == 0 else int(step * 0.75)
            grown |= pixel.shifted(solid, dy * distance, dx * distance)
    out = render.copy()
    edge = grown & ~solid
    out[edge, :3] = RIM
    out[edge, 3] = 1.0
    return out


def _bust_turn(yaw, above):
    """Stands a model up on screen, seen from slightly above."""
    c, s = math.cos(above), math.sin(above)
    front = pj.TOWARD_CAMERA * c + pj.DOWN * s
    up = pj.TOWARD_CAMERA * s - pj.DOWN * c
    return np.stack([front, -pj.RIGHT, up], axis=1) @ rot_z(yaw)


def _portraits(stage):
    rig = Rig(stage, "busts", people.BONES)
    turn = _bust_turn(0.38, 0.2)
    for seat, look in enumerate(people.NEIGHBOURS):
        mesh = people.body(look, seed=f"villager {seat}")
        skinned = rig.skin(mesh)
        rig.pose(motion.idle(0))
        _bust(stage, f"portrait_{seat}", rig.deformed(skinned), mesh, turn, (0.06, 0, 1.7), 0.84)
    creature = beast.mesh()
    hunter = Rig(stage, "bust beast", beast.BONES)
    skinned = hunter.skin(creature)
    hunter.pose(beast.snarl())
    verts = hunter.deformed(skinned)
    head = [i for i, w in enumerate(creature.weights) if "head" in w]
    with beast.firelit(stage):
        _bust(stage, "portrait_beast", verts, creature, _bust_turn(0.62, 0.12), verts[head].mean(0), 1.3)


def _bust(stage, name, verts, mesh, turn, focus, span):
    ppu = PORTRAIT / span
    middle = turn @ np.asarray(focus)
    stage.clear()
    stage.frame(middle @ pj.RIGHT * ppu - PORTRAIT / 2, middle @ pj.DOWN * ppu - PORTRAIT / 2, PORTRAIT, PORTRAIT, FACTOR, ppu)
    stage.add(verts @ turn.T, mesh)
    png.write(OUTPUT / f"icons/{name}.png", pixel.smooth(_rimmed(stage.render(), 4), FACTOR))
