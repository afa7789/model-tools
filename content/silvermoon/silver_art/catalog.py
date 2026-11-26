"""Every static sprite id and the model that makes it."""

from functools import partial

from . import base, civic, decals, farm, nature, pieces_mod, village, wild

# Footprint-sized props from data/vale.json. ground.py bakes their shadows apart.
PROPS = {
    "hall": village.hall,
    "house_a": village.house_a,
    "house_b": village.house_b,
    "forge": village.forge,
    "hearth": village.hearth,
    "stockpile": village.stockpile,
    "bench": village.bench,
    "well": village.well,
    "bell": village.bell,
    "tower": village.tower,
    "kennel": village.kennel,
    "altar": village.altar,
    "cross": village.cross,
    "caravan": village.caravan,
    "tent": village.tent,
    "ruin_wall_x": village.ruin_wall,
    "ruin_wall_y": village.ruin_wall,
    "ruin_arch": village.ruin_arch,
    "palisade_x": lambda w, d: nature.palisade("x"),
    "palisade_y": lambda w, d: nature.palisade("y"),
    "fence_x": lambda w, d: nature.fence("x"),
    "fence_y": lambda w, d: nature.fence("y"),
    "cliff": nature.cliff,
    "cliff_low": nature.cliff_low,
    "pine_a": nature.pine_a,
    "pine_b": nature.pine_b,
    "oak": nature.oak,
    "birch": nature.birch,
    "dead_tree": nature.dead_tree,
    "bush": nature.bush,
}


# Stages of a shelter (four) and of a fence and gate (three): the first keeps its old names.
LEVELS = {1: "", 2: "_l2", 3: "_l3"}
HOUSE_LEVELS = {**LEVELS, 4: "_l4"}

# These tile into one mass; an outline on each tile would draw the grid.
SEAMLESS = ("cliff", "cliff_low")


def variants(rects, collapse):
    """Sprites that share a prop's footprint but replace it at run time."""
    out = {"tower_lit": partial(village.tower, *rects["tower"], True)}
    out["altar_doused"] = partial(village.altar, *rects["altar"], True)
    for name in ("bell", "tower", "kennel"):
        out[f"{name}_site"] = partial(village.build_site, f"{name}_site", *rects[name])
    out["rubble"] = partial(nature.rubble, *collapse)
    return out


def loose():
    """Things the simulation puts on the map; these carry their own shadow."""
    out = {}
    for axis in "xy":
        for state in nature.GATE_STATES:
            out[f"gate_{axis}_{state}"] = partial(nature.gate, axis, state)
    for empty, suffix in ((False, ""), (True, "_empty")):
        out[f"node_food{suffix}"] = partial(nature.node_food, empty)
        for kind in ("iron", "silver"):
            out[f"node_{kind}{suffix}"] = partial(nature.node_ore, kind, empty)
    out.update(pieces())
    out.update(wild.loose())
    for stage in ("sprout", "half"):
        out[f"node_food_{stage}"] = partial(farm.wild, stage)
    # The three stalls the market gained: placed at run time, so they carry their own shadow.
    for name, make in (("stall_hunter", village.stall_hunter), ("stall_herbs", village.stall_herbs), ("stall_timber", village.stall_timber)):
        out[name] = partial(make, 2, 2)
    out["contract_pack"] = nature.contract_pack
    out["bag"] = nature.dropped_bag
    out["bag_empty"] = nature.empty_sack
    out["evidence_peg"] = nature.evidence_peg
    out["grave"] = nature.grave
    out["job_done"] = nature.job_done
    out["trap"] = partial(nature.trap, False)
    out["trap_sprung"] = partial(nature.trap, True)
    out["ash_line"] = partial(nature.ash_line, False)
    out["ash_broken"] = partial(nature.ash_line, True)
    return out


def pieces():
    """What players raise on their plots."""
    out = {}
    for level, tag in HOUSE_LEVELS.items():
        for door in base.DOORS:
            suffix = "" if door == "s" else f"_{door}"
            out[f"shelter{tag}{suffix}"] = partial(base.shelter, door, False, level)
            out[f"shelter{tag}{suffix}_damaged"] = partial(base.shelter, door, True, level)
    out["shelter_scaffold"] = partial(base.foundation, "shelter_scaffold", 3, 3)
    out["piece_scaffold"] = partial(base.foundation, "piece_scaffold", 1, 1)
    for axis in "xy":
        for level, tag in LEVELS.items():
            out[f"fence_gate{tag}_{axis}_shut"] = partial(base.fence_gate, axis, "shut", level)
            out[f"fence_gate{tag}_{axis}_open"] = partial(base.fence_gate, axis, "open", level)
            out[f"fence_gate{tag}_{axis}_damaged"] = partial(base.fence_gate, axis, "broken", level)
        out[f"fence_{axis}_damaged"] = partial(base.fence_wrecked, axis)
        for level in (2, 3):
            out[f"fence_l{level}_{axis}"] = partial(base.fence_wall, axis, level)
            out[f"fence_l{level}_{axis}_damaged"] = partial(base.fence_wall, axis, level, True)
    out["pen"] = base.pen
    out["coop"] = base.coop
    out["pen_scaffold"] = partial(base.foundation, "pen_scaffold", 3, 3)
    out["coop_scaffold"] = partial(base.foundation, "coop_scaffold", 2, 2)
    out["chest"] = base.chest
    out["lantern_post"] = base.lantern_post
    out["canteiro"] = farm.bed
    for crop in farm.CROPS:
        for stage in farm.STAGES:
            out[f"canteiro_{crop}_{stage}"] = partial(farm.sown, crop, stage)
    for level in (1, 2, 3):
        out[f"cauldron_{level}"] = partial(base.cauldron, level)
    out["dummy"] = base.dummy
    out["refuge"] = base.refuge
    out["spikes"] = base.spikes
    out["watchtower"] = base.watchtower
    out["watchtower_scaffold"] = partial(base.foundation, "watchtower_scaffold", 2, 2)
    out.update(civic_works())
    # r1-catalog: the mod's buildings, the stone wall and the slanted walls and gates.
    out.update(pieces_mod.pieces())
    return out


# What the village raises together, by footprint in cells (see config.works).
WORKS = {
    "quartel": (civic.quartel, 4, 3),
    "templo": (civic.templo, 3, 3),
    "fonte": (civic.fonte, 2, 2),
    "porto": (civic.porto, 4, 2),
}


def civic_works():
    out = {name: partial(make, w, d) for name, (make, w, d) in WORKS.items()}
    for name, (_, w, d) in WORKS.items():
        out[f"{name}_site"] = partial(village.build_site, f"{name}_site", w, d)
    out["porto_boat"] = civic.boat
    out["ballista"] = civic.ballista
    return out


DECALS = {
    "clue_transform_ash": decals.transform_ash,
    "clue_wool": decals.wool,
    "clue_blood": decals.blood,
    "clue_body": decals.shroud,
    "clue_bones": decals.bones,
    "ground_dug": decals.dug,
    "clue_gate_damage": decals.gate_damage,
    "clue_swept": decals.swept,
    "clue_ritual": decals.ritual,
}

TURNED_DECALS = {"clue_boot": decals.boot, "clue_paw": decals.paw, "clue_claw_mark": decals.claw_mark}
