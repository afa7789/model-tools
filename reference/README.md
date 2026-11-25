# Reference outputs

The migration rule: every step must reproduce these files byte for byte.

## silvermoon.sha256
- Source: silvermoon commit 1233cfd, `tools/art_pipeline/build.sh` (all groups), Blender 5.2.2 LTS, 2026-11-25, 27 min.
- world, creatures, icons and title came out identical to the committed assets.
- ground is deterministic (two runs match) but differs from the committed files: `dressing.png`, `palette.png` and
  `ground.fs` in git are older than the scripts (the committed `ground.fs` has hand-added frost lines the template lacks).
  These hashes are the scripts' output, not git's.
- The default build does not run the partial groups (hub, *_sheet, household), so `manifest.json` here lacks the 9 hub
  sprites (castle, exchange, fisher_hut, gargoyle, guard_tower, ...). Compare the manifest per group.
- `check` fails today with "walking feet slide" (known before the migration); it is not a migration gate until fixed.
- Verify: `cd <silvermoon> && shasum -a 256 -c <model-tools>/reference/silvermoon.sha256`.

## Known noise
- `assets/sprites/menu/options_10.dds` (one film frame of the title group, EEVEE): one byte of 460,928 flips when any
  Python module layout changes (seen with only the `png` shim in place, which that file does not use). The render
  itself is borderline there. Gate for this file: at most 8 differing bytes. Every other file must match exactly.
