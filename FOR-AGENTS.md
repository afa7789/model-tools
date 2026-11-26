# FOR-AGENTS: how games use model-tools

model-tools is one engine with several tools on top. A game never forks it: it adds a profile and calls a tool.
This file is the contract for coding agents working in a game that uses it. State of the migration is in the
table at the end; read it before assuming a command works.

## The pieces
| Piece | What it does | Where |
|---|---|---|
| `mt lowpoly` | procedural low-poly models, rig families and clips, exported as GLB | today: `tools/blender/` (hand scripts in `tools/blender/units/`) |
| `mt sprite` | bakes pixel sprites from 3D with the game's camera: frames, pixel pass, atlas, manifest | today: Silvermoon's `tools/art_pipeline/silver_art/` |
| `mt check` | the gates the profile declares (projection, footing, silhouette, mesh lint) | today: each game's own check |
| `mt profile` | prints a profile as the engine reads it | `model_tools/cli.py` (works) |
| engine | profile reader, camera projection, headless Blender runner, PNG/DDS writers, output adapters | `model_tools/core`, `model_tools/pack`, `model_tools/adapters` |

Run from this repo: `python3 -m model_tools.cli <tool> --profile profiles/<game>.toml [stage args]`.

## The profile is the only place a game lives
`profiles/<game>.toml` (moves to `<game>/art/profile.toml` when the migration ends):
- `[project]` name and `home` (the game checkout, relative to the profile).
- `[camera]` projection, yaw, pitch, pixels per unit, directions. Sprites are baked with exactly this camera.
- `[pixel]`, `[palette]` the pixel pass and the palette module or atlas.
- `[output]` the adapter that writes what the game reads (`silvermoon_manifest`, `castle_fight_install`) and its root.
- `[gates]` what `mt check` enforces.

Rule: no game name, path, camera number or palette in `model_tools/`. If you need one, it goes in the profile or in
an adapter under `model_tools/adapters/`.

## Silvermoon (pixel sprites from 3D)
- Profile: `profiles/silvermoon.toml` (ortho, yaw 45, pitch 55, 40 px/m, 8 directions, adapter `silvermoon_manifest`).
- Bake today: in the Silvermoon checkout, `tools/art_pipeline/build.sh [group ...]`. Its `render.py` puts model-tools
  on `sys.path`: the sibling checkout `../model-tools`, or `MODEL_TOOLS=<path>` (needed in git worktrees).
- Already served from here: `silver_art/png.py` and `silver_art/dds.py` are import shims over `model_tools/pack/`.
- Silvermoon's production rule still applies: no bake while coding features; bakes run in the art cycle.

## Castle Fight (rigged low-poly GLBs)
- Profile: `profiles/castle_fight.toml` (adapter `castle_fight_install`; camera is unverified, see the file).
- Build and review today: `make link CF_GAME=<castle_fight>`, then `tools/blender/hand_review.sh <id> <family>`;
  install with `make install CF_GAME=<castle_fight>`. Art rules: `.claude/rules/art-profile.md`.
- Nothing of this flow has moved yet; `mt lowpoly` answers "not migrated".

## How to move a piece (the only allowed way)
1. Copy the generic code into `model_tools/` with no game constant in it.
2. Leave an import shim at the old path, so callers do not change.
3. Re-bake and compare with `reference/` (see `reference/README.md`): PNG, JSON and shaders must match the hashes
   exactly; `.dds` may differ by at most 16 bytes per file against a kept baseline bake.
4. `make test` and `make lint` here, plus the game's own build.
5. One commit here and one in the game. To undo, restore the old module in place of the shim.

## Do not
- Do not edit a game's output folder by hand; adapters write it.
- Do not change a profile's camera to fix a sprite: the game's renderer and picking read the same numbers.
- Do not start Blender in a check or a test; bakes are explicit.
- Do not touch another agent's uncommitted files in a shared checkout; work in a worktree.

## Commands that work today
```bash
python3 -m model_tools.cli profile --profile profiles/silvermoon.toml
python3 -m model_tools.cli sprite  --profile profiles/silvermoon.toml bake icons ground   # into the game's assets/sprites
python3 -m model_tools.cli sprite  --profile profiles/silvermoon.toml --out /tmp/try bake icons   # anywhere else
python3 -m model_tools.cli sprite  --profile profiles/silvermoon.toml check
python3 -m model_tools.cli lowpoly --profile profiles/castle_fight.toml review <id> <family>
python3 -m model_tools.cli lowpoly --profile profiles/castle_fight.toml install [id ...]     # writes into the game
```
`mt sprite` runs the copy of Silvermoon's pipeline in `content/silvermoon/` with the game folder, sprite folder and run
folder taken from the profile (`MT_HOME`, `MT_OUT`, `MT_RUNS`). `mt lowpoly` runs this repo's own scripts with
`CF_GAME` set from the profile. The games' old entry points still exist and still work: nothing was removed.

## Migration state (2026-11-26)
| Piece | State |
|---|---|
| profile reader, projection, Blender runner, adapters registry, `mt profile` | done, tested |
| PNG and DDS writers | in `model_tools/pack`; Silvermoon's old tree uses them through shims |
| `mt sprite bake/check` for Silvermoon | works from `content/silvermoon/`; icons baked through it match the reference (142 files); other groups not re-run yet |
| `mt lowpoly review/install` for Castle Fight | wired to the existing scripts; not run yet (install writes into the game) |
| reference hashes | Silvermoon: 600 files; Castle Fight: not taken yet |
| old folders | kept: Silvermoon `tools/art_pipeline/`, this repo's `tools/blender/`. Remove only after a full bake through `mt` matches |
| game constants still inside `content/silvermoon/silver_art` (camera, palette, sun) | to be read from the profile |
| rig and animation behind one interface, output adapters, `mt check` for lowpoly | not started |
| second-case chapter in `paper/` | not started |
