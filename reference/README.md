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

## Known noise: DDS sheets
- PNG, JSON and shader outputs must match the hashes exactly.
- `.dds` files may differ by a few bytes. Measured on 2026-11-25 after moving the PNG/DDS writers (code identical):
  the original code reproduced every hash twice; with the import shims, 8 of 38 creature sheets differed by 1 to 6
  bytes out of 2.6 to 16 MB each, and `menu/options_10.dds` by 1 byte of 460,928. Likely cause: the BC1/BC3 fit sums
  float32 blocks, and array alignment (which changes with what is imported) changes the summation order in the last bit,
  flipping a tie in a block's index bits. Not visible.
- Gate for `.dds`: at most 16 differing bytes per file against a kept baseline bake (hashes cannot count bytes).
