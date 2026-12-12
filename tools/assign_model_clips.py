#!/usr/bin/env python3
"""Fill data/models.tsv's clip_attack (the combo, "2,5,7") and clip_spell from the unit
registry (data/unit_anim.tsv: each unit's attack combo and spell motion) and the clips each
downloaded GLB really has; for a model we built, clip_idle, clip_walk and clip_death too.

    CF_GAME=<castle_fight> python3 tools/assign_model_clips.py   # rewrite data/models.tsv (in the game: make model-clips)
    ... --check    # exit 1 if it would change (skips without assets/models; in the game: make model-clips-check)
    ... --check --require-assets   # CI: missing assets fail too

A model built by the lowpoly-pipeline repo (its tools/blender/build_unit.py and hand_unit.py) carries
its combo as attack, attack2, attack3, its spell as spell and idle, walk, death by those names (its
tools/blender/anim_refresh.py can change how many attacks it has); a downloaded one that its
tools/inject_clips.py completed carries cf_attack, cf_attack2, cf_attack3, cf_spell and cf_death
(the death only fills an empty clip_death).
Otherwise a motion finds its clip by name: the KayKit names first, then the model's own clips
of the same kind (melee, ranged, spell) in a fixed order of preference.
When a melee unit's motions are not found by name and its model has several strikes of its
own, the combo grows to up to three of them (Attack1/2/3, Punch_Left/Right...). A unit with
no match keeps the clip it had (if still in range). The spell is never one of the attacks.
Clip numbers are glTF animations[] indices, the order raylib loads them in.

clip_spin and clip_swing (the whirl of Wild Swings/Whirlwind, the wide arc of a cleave: src/render/ProcClips.cpp) point
at the unit's own clip for the first motion of PROC_MOTIONS the registry lists in its combo or as its spell; -1 = the
unit's whole body whirls/sweeps in the game instead. Needs no GLB: the clip numbers are the ones already in the row.

clip_weapon2 is the clip a two-weapon unit strikes with when it uses its SECOND weapon (the Goliath's missile rack on
flyers: Entity::weapon == 1), played in place of the combo: the model's own clip named attack_air; -1 = the combo.
"""
import json
import pathlib
import re
import struct
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "blender"))
import game_paths  # noqa: E402

ROOT = game_paths.game()  # the game checkout: CF_GAME, else ./game, else ../castle_fight
MODELS = ROOT / "data/models.tsv"
GAME_COPY = ROOT / "assets/models/manifest.tsv"
REGISTRY = ROOT / "data/unit_anim.tsv"
ASSETS = ROOT / "assets/models"

# our motion -> KayKit clip names (Adventurers pack, then Character Animations pack)
KAYKIT = {
    "chop": "1H_Melee_Attack_Chop", "jump_chop": "1H_Melee_Attack_Jump_Chop",
    "slice_diagonal": "1H_Melee_Attack_Slice_Diagonal", "slice_horizontal": "1H_Melee_Attack_Slice_Horizontal",
    "stab": "1H_Melee_Attack_Stab", "chop_2h": "2H_Melee_Attack_Chop", "slice_2h": "2H_Melee_Attack_Slice",
    "spin_2h": "2H_Melee_Attack_Spin", "stab_2h": "2H_Melee_Attack_Stab", "dual_chop": "Dualwield_Melee_Attack_Chop",
    "dual_slice": "Dualwield_Melee_Attack_Slice", "dual_stab": "Dualwield_Melee_Attack_Stab",
    "punch": "Unarmed_Melee_Attack_Punch_A", "kick": "Unarmed_Melee_Attack_Kick", "shield_bash": "Block_Attack",
    "shoot_1h": "1H_Ranged_Shoot", "burst_1h": "1H_Ranged_Shooting", "shoot_2h": "2H_Ranged_Shoot",
    "burst_2h": "2H_Ranged_Shooting", "bow": "2H_Ranged_Shoot", "bow_up": "2H_Ranged_Shoot", "throw": "Throw",
    "cast_raise": "Spellcast_Raise", "cast_shoot": "Spellcast_Shoot", "cast_long": "Spellcast_Long",
    "cast_channel": "Spellcasting", "summon": "Spellcast_Summon", "cheer": "Cheer",
}
# the model's own clips by kind, best first (names after the armature prefix); running attacks and
# breath are left out: standing in combat they read as running in place / yawning
MELEE = ["Sword_Slash", "Female_SwordSlash", "Sword", "Attack", "Attack1", "Attack2", "Attack3", "Attack01",
         "Attack02", "Attack03", "attack", "attack1", "attack2", "Attack.001", "Dagger_Attack", "Dagger_Attack2",
         "Staff_Attack", "Punch", "Punch_Right", "Punch_Left", "Female_Punch", "Robot_Punch", "Bite_Front",
         "Headbutt", "Attack_Headbutt", "Attack_Kick", "Kick", "Kick_Right", "Kick_Left", "Weapon", "Sting",
         "Spider_Attack", "Spider_Attack_1", "Spider_Attack_2", "Snake_Attack", "Rat_Attack", "Frog_Attack",
         "Dragon_Attack", "Dragon_Attack2", "Tentacle_Attack", "Tentacle_Attack2", "Idle_Attack",
         "attack-melee-right", "attack-melee-left", "attack-kick-right", "Attack Combo", "Area Attack", "ATAC",
         "loopAttack", "loopAttackCombo", "3_Attack", "Apatosaurus_Attack", "Stegosaurus_Attack",
         "Triceratops_Attack", "Parasaurolophus_Attack"]
RANGED = ["Shoot", "Shoot_Big", "Shoot_Small", "Gun_Shoot", "Idle_Gun_Shoot", "Idle_Shoot", "2H_Ranged_Shoot",
          "1H_Ranged_Shoot", "holding-both-shoot", "holding-right-shoot", "Throw", "Spellcast_Shoot", "Spell1",
          "Dragon_Attack2"]
SPELL = ["Spellcast_Raise", "Spellcast_Long", "Spellcasting", "Spellcast_Summon", "Spell2", "Spell1", "Cheer", "Roar"]
# our motions that attack from a distance (whole names; the rest strike in melee)
RANGED_MOTIONS = re.compile(r"^(bow|bow_up|shoot|shoot_1h|shoot_2h|shoot_braced|shoot_big|shoot_small|burst_1h|burst_2h|throw|"
                            r"cast_\w+|spit|breath|pulse|keyed_(spit|shoot|fire|pulse|strafe|bomb|recoil))$")


PROC_TABLE = ROOT / "data/proc_clips.tsv"
# proc column -> our motions that serve it, best first (the unit's own combo/spell clip of that motion is reused)
PROC_MOTIONS = {r["column"]: r["motions"].split(",") for r in
                (dict(zip(PROC_TABLE.read_text().splitlines()[0].split("\t"), line.split("\t")))
                 for line in PROC_TABLE.read_text().splitlines()[1:])}


def clean_name(name):
    """A clip's own name inside the armature prefixes some exporters stack and truncate:
    "Rig|Walk" -> "Walk", "CharacterArmature|CharacterArmature|...|Punch|CharacterArmature|Pun"
    -> "Punch", "Bip001|Bip001|Take 001|BaseLayer" -> "Take 001"."""
    parts = name.split("|")
    if len(parts) == 1:
        return name
    own = [p for p in parts[1:] if p and p != parts[0] and "Armature" not in p]
    return own[0] if own else next((p for p in reversed(parts) if p), "")


def _json(glb):
    with open(glb, "rb") as fh:
        fh.read(12)
        length, _ = struct.unpack("<I4s", fh.read(8))
        return json.loads(fh.read(length))


def clip_names(glb):
    """animations[] names of a GLB, cleaned of armature prefixes (clean_name)."""
    return [clean_name(a.get("name", "")) for a in _json(glb).get("animations", [])]


def registry_row(picks, unit_id, glb):
    """The unit's registry row; a model lowpoly-pipeline's tools/rig_static.py rigged "like" another unit takes
    that one's."""
    if unit_id in picks or not glb.exists():
        return picks.get(unit_id)
    return picks.get(_json(glb).get("extras", {}).get("cf_rig", {}).get("row"))


def _first(names, wanted, used):
    for w in wanted:
        for i, n in enumerate(names):
            if n == w and i not in used:
                return i
    return None


def exact(names, motion):
    """Index of the KayKit clip named for one of our motions, or None."""
    wanted = KAYKIT.get(motion)
    return _first(names, [wanted], set()) if wanted else None


def find(names, motion, used):
    """Index of the clip for one of our motions, preferring clips not yet in the combo."""
    i = exact(names, motion)
    if i is not None:
        return i
    kind = RANGED if RANGED_MOTIONS.match(motion) else MELEE
    fresh = _first(names, kind, used)
    return fresh if fresh is not None else _first(names, kind, set())


def _taken(names, out):
    """Indices already in the combo plus every clip sharing a name with one of them (a GLB can
    carry "Attack" twice, with and without its armature prefix)."""
    used = {names[i] for i in out}
    return {i for i, n in enumerate(names) if n in used}


def _own(names):
    """A model from the lowpoly-pipeline repo (tools/blender/build_unit.py): its actions are named after the slots."""
    return {"idle", "walk", "attack"} <= set(names)


# Clipes de ataque fora do rodízio: o jogo tem um ponto de lançamento por unidade (data/unit_muzzle.tsv), e o
# arremesso com a mão esquerda do Incubus soltaria o projétil da direita.
SKIP_ATTACK = {"h04I": {"attack2"}}

INJECTED = "cf_"                   # clips lowpoly-pipeline's tools/inject_clips.py appended to a downloaded model


def combo(names, motions):
    if _own(names):                         # attack, attack2, attack3: the combo it was built with
        return [names.index(n) for n in ("attack", "attack2", "attack3") if n in names]
    if INJECTED + "attack" in names:        # our library, retargeted onto the model's own skeleton
        return [names.index(INJECTED + n) for n in ("attack", "attack2", "attack3") if INJECTED + n in names]
    out = []
    for motion in motions:
        i = find(names, motion, _taken(names, out))
        if i is not None and names[i] not in {names[j] for j in out}:
            out.append(i)
    named = any(exact(names, m) is not None for m in motions)   # the registry's own strikes were found
    melee = out and not named and not any(RANGED_MOTIONS.match(m) for m in motions)
    while melee and len(out) < 3:              # a model with its own strikes: +1 kind of attack
        i = _first(names, MELEE, _taken(names, out))
        if i is None:
            break
        out.append(i)
    return out


def spell(names, motion, attack=()):
    """The cast clip: by name, else the model's own spells; never one of its attack clips."""
    if _own(names):
        return names.index("spell") if "spell" in names else None
    if INJECTED + "spell" in names:
        return names.index(INJECTED + "spell")
    taken = {names[i] for i in attack}
    i = exact(names, motion)
    if i is not None and names[i] not in taken:
        return i
    return _first(names, [n for n in SPELL if n not in taken], set())


def rows(path):
    lines = path.read_text().splitlines()
    head = lines[0].split("\t")
    out = []
    for n, line in enumerate(lines[1:], start=2):
        cells = line.split("\t")
        if not line:
            continue
        if len(cells) != len(head):
            raise ValueError(f"{path.name}:{n}: {len(cells)} cells, header has {len(head)}")
        out.append(dict(zip(head, cells)))
    return head, out


def motion_clips(row, unit):
    """motion -> the clip the row plays it with: the combo in the registry's order, then the spell."""
    motions = unit["attack"].split("+")
    combo = [int(c) for c in row["clip_attack"].split(",") if c != "-1"]
    found = dict(zip(motions, combo)) if len(motions) == len(combo) else {}
    spell_clip = int(row.get("clip_spell", "-1"))
    if spell_clip >= 0:
        found.setdefault(unit["spell"].split("+")[0], spell_clip)
    return found


def proc_clips(row, unit, names=()):
    """clip_spin / clip_swing for a row: the clip of its own named for the proc ("spin", "swing": the registry's spin / swing
    column holds a motion of the pipeline's proc clips) when the model has one, else the clip of the combo/spell motion that
    serves it, "-1" when its registry row has none."""
    found = motion_clips(row, unit) if unit else {}
    out = {}
    for column, motions in PROC_MOTIONS.items():
        own = column[len("clip_"):]
        if unit and unit.get(own, "-") != "-" and own in names:
            out[column] = str(names.index(own))
        else:
            out[column] = str(next((found[m] for m in motions if m in found), -1))
    return out


WEAPON2 = ("clip_weapon2", "attack_air")       # column, the clip of a model of ours for its second weapon


def weapon2_clip(names):
    """clip_weapon2 for a model's clip names: its own second-weapon clip, "-1" when it has none."""
    return str(names.index(WEAPON2[1])) if WEAPON2[1] in names else "-1"


def widen(head):
    """The columns models.tsv gained after it was first written, inserted where they belong when missing: clip_spell after
    clip_death, then the proc motions in their table order, then the second weapon's clip."""
    if "clip_spell" not in head:
        head.insert(head.index("clip_death") + 1, "clip_spell")
    for k, column in enumerate((*PROC_MOTIONS, WEAPON2[0])):
        if column not in head:
            head.insert(head.index("clip_spell") + 1 + k, column)


def assign():
    head, models = rows(MODELS)
    _, registry = rows(REGISTRY)
    picks = {r["unit_id"]: r for r in registry}
    widen(head)
    for row in models:
        row.setdefault("clip_spell", "-1")
        row.setdefault(WEAPON2[0], "-1")
        glb = ASSETS / f"{row['unit_id']}.glb"
        unit = registry_row(picks, row["unit_id"], glb)
        if unit is None or not glb.exists():
            continue
        names = clip_names(glb)
        attack = [i for i in combo(names, unit["attack"].split("+"))
                  if names[i] not in SKIP_ATTACK.get(row["unit_id"], ())]
        before = [int(c) for c in row["clip_attack"].split(",") if 0 <= int(c) < len(names)]
        # same clip name as before: keep the index already tested
        attack = [next((b for b in before if b < len(names) and names[b] == names[i]), i) for i in attack]
        if attack:
            row["clip_attack"] = ",".join(str(i) for i in attack)
        elif not before:                    # an old index past the model's clips: none
            row["clip_attack"] = "-1"
        cast = spell(names, unit["spell"].split("+")[0], [int(c) for c in row["clip_attack"].split(",") if c != "-1"])
        if row["clip_death"] == "-1" and INJECTED + "death" in names:
            row["clip_death"] = str(names.index(INJECTED + "death"))
        row["clip_spell"] = str(cast) if cast is not None else "-1"
        if _own(names):                     # idle, walk, death by name: a re-key can change the clip count
            row.update({column: str(names.index(name)) for column, name in (("clip_idle", "idle"), ("clip_walk", "walk"), ("clip_death", "death"))
                        if name in names})
    for row in models:      # after the loop above settled every clip_attack / clip_spell
        glb = ASSETS / f"{row['unit_id']}.glb"
        names = clip_names(glb) if glb.exists() else ()
        row.update(proc_clips(row, registry_row(picks, row["unit_id"], glb), names))
        if glb.exists():
            row[WEAPON2[0]] = weapon2_clip(names)
    return "\t".join(head) + "\n" + "".join("\t".join(r[h] for h in head) + "\n" for r in models)


def main():
    if not ASSETS.exists():
        if "--require-assets" in sys.argv[1:]:
            sys.exit("assign_model_clips: no assets/models (run make assets)")
        print("assign_model_clips: no assets/models (run make assets); skipped, data/models.tsv NOT checked")
        return
    text = assign()
    if "--check" in sys.argv[1:]:
        if text != MODELS.read_text() or text != GAME_COPY.read_text():
            sys.exit("MODEL_CLIPS_STALE: run make model-clips (in the game)")
        print("MODEL_CLIPS_OK")
        return
    MODELS.write_text(text)
    GAME_COPY.write_text(text)      # the copy the game reads (fetch_models.mjs wrote it before the clips moved)
    print("MODEL_CLIPS_WROTE", MODELS.relative_to(ROOT))


if __name__ == "__main__":
    main()
