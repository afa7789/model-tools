# Wing flap of the flying families

Code: `tools/blender/hand_unit.py` (`FLAP`, `_flap`, `_stroke`, `_wing_pose`, `_bobbed`). It runs in every unit
build right after the family clips are keyed, on the `idle` and `walk` actions of the families in `FLAP`:
drake, mounted_flyer, wyrm (heavy), bird, bird_rider (light). Sources are also listed in castle_fight
`docs/references.md` ("Batida de asa dos voadores").

## Why it is keyed per unit

Playtest 2026-12: dragons flapped "with a small angle, and only vertically". Measured on the built GLBs (posed
mesh, shoulder to wing tip):

| unit, clip | arc | fore-aft sweep | span min/max | L/R mirror error |
|---|---|---|---|---|
| n001 walk (before) | 15° | 23° | 0.81 | 0.16 m |
| n001 idle (before) | 22° | 36° | 0.71 | 0.26 m, tip under the floor |
| perk_bird walk (before) | 33° | (tip swung forward past the shoulder) | 0.93 | 0.14 m |

Causes:
1. The family clips turn the wing bones in the FAMILY's bone frames (retargeted from the CC0 dragon's
   `Dragon_Flying`). Every unit's `joints()` models its wings elsewhere: the drakes' upper wing bone rests 36–86°
   up and up to 65° swept back, against the family's 21° and 9°. The same local turn then acts about other axes on
   the unit, and differently on the two sides.
2. The drake loops then damped that beat to 55% (idle) and 32% (walk) about its first pose, because the full
   reference stroke stabbed the tips below the feet or folded them forward past the snout.
3. A bone-direction retarget carries no twist, and the elbow kept its angle: no pronation, no fold.
4. Three drakes (n01B, n02A, u000) keyed their own walk wings: a 60–70° roll about the forward axis plus a small
   yaw, also with no fold or twist.

## The stroke

All angles are in the body's axes (x out on wing1, -y forward, z up) and act on the unit's own rest bones, so
every unit gets the same stroke whatever its modelled wing pose.

- **Arc.** The shoulder→tip line runs from `top` 80° down to `bottom` -45°. `bottom` rises in 5° steps until no
  wing vertex, checked over the whole stroke, comes under the floor. When `bottom` rises, `top` rises with it, up to
  vertical, to keep `arc` 100°. For reference, birds sweep about 120° of total arc and pigeons 176–203° (Hedrick 2012,
  Berg & Biewener 2010).
- **Floor.** Every unit of these families flies, the perk bird included. The game draws it `Config::UnitFlyLift`
  (0.9 u) above the ground, with the rest pose's lowest point on that lift. In `UnitModels.cpp` (`NormalizeModel`,
  `DrawInstance`) a model metre is `1.1 * size * scale / bodySize` u, and size is at most 1.5. So the ground is at
  least 0.55 `bodySize` below the rest pose's lowest point. The floor is `FLAP_BELOW` = 0.5 `bodySize` below that
  point. A flyer's tips do pass under its feet on the downstroke, which reverses the old drake note about wings
  "stabbing below the feet": that note was judged on review renders standing on a floor. A flyer netted to the
  ground (lift 0) shows the dip.
- **Fore-aft sweep.** The line sweeps 24° forward on the downstroke and 24° back on the upstroke, around the wing's
  own sweep clamped to -30..-5°. The walk sweeps 12° more back, as in gliding flight. The fold adds a lot more
  sweep on the upstroke. The match camera looks down 56°, so the vertical part is foreshortened. The sweep and the
  fold are what read from it (top view: wings wide on the downstroke, tucked on the upstroke).
- **Downstroke:** extended and pronated. The elbow opens 25° past rest, and the wing pronates 20° (leading edge
  down) about the span line (Riskin 2012). The dove pronates at mid-downstroke (Deetjen 2024).
- **Upstroke:** folded and supinated. The elbow flexes until the span is `fold` 0.55 of the open span (at most 75°
  past rest, never under 30° inside). Measured from the camera this is 0.46–0.59. House martins fold to 0.31–0.41
  (Rosén 2007) and bats shorten the span up to 35% (Ingersoll 2018). We use 0.55 so the membranes stay whole and
  the wing still reads as a wing.
- **Overlap:** the root leads and the tips lag (animation craft, Newton 2015). The elbow's fold and the lower bone's
  twist run `lag` 0.6 rad behind the shoulder. The lower bone keeps `tip` 0.5 of the shoulder's elevation change late.
- **Timing.** The downstroke takes `down` of each beat: 0.5 for heavy flyers, 0.42 for light ones. Measured values
  are 0.41→0.32 with speed (Rosén 2007) and 0.42–0.45 (Muijres 2012). A heavy, slow dragon at 0.5 is a judgement,
  not a measurement. A beat lasts `beat` frames: 28 (1.17 s) for heavy flyers, 14 for light ones. Frequency goes as
  m^-1/6 (Jensen 2024), so big dragons beat slower and deeper. Each clip holds a whole number of beats: drake idle 3,
  walk 1.
- **Body counter-bob.** The root rises as the wings go down: it is lowest with the wings up and highest with them
  down. Its amplitude is 0.07× the tip's vertical half-travel (Muijres 2012). The drakes whose walk keys its own root
  (n01B, n02A, u000) have their bob re-phased to match.
- **Loop.** The game plays frames first..last and wraps to first (`frame % frameCount`), so the phase period is
  `last - first + 1`. The action names and frame ranges stay the family's.

Attacks, spells and deaths keep their own wing keys. Excluded: harpy (its own upright out-and-back beat,
`rig_motions._harpy_loop`), ray (fins) and shard (its "wings" are blades).

## Check

The checks are scratch scripts, not in the repo. Both are run with `blender -b -P <script> -- <glb> ...`:
- `/private/tmp/claude-501/s/089253193159/scratchpad/flapcheck.py` (`-- <glb> idle,walk [--assert]`) samples the
  posed mesh every frame and measures:
  - the shoulder→tip arc, fore-aft sweep and span;
  - the membrane chord's pitch at mid-downstroke against mid-upstroke;
  - the lowest wing vertex against the rest pose's lowest point and the game's ground (in `bodySize`);
  - how close the wing comes to the midline, the left/right mirror error, and the wrap step against the mean step.
- `/private/tmp/claude-501/s/089253193159/scratchpad/flapstrip.py` (`-- <glb> <clip> <png> <n> <px>`) renders side,
  match-camera (56°) and top strips.

The pronation sign was checked directly: at mid-downstroke, `pronate` 20 drops a forward vector's tip from z -0.11
to -0.42 on both sides.

Results on the promoted units (2026-12-11):

| unit | arc idle / walk | sweep range walk | span min | wing low (bodySize) |
|---|---|---|---|---|
| n001 | 113 / 102° | 82° | 0.47 | 0 |
| n01D | 109 / 102° | 85° | 0.56 | -0.16 |
| n01B | 111 / 112° | 61° | 0.64 | +0.08 |
| n02A | 110 / 105° | 79° | 0.48 | -0.09 |
| e000 | 104 / 97° | 42° | 0.50 | -0.50 |
| n010 | 115 / 111° | 86° | 0.61 | -0.33 |
| u000 | 111 / 106° | 67° | 0.37 | -0.43 |
| h016 | 113 / 110° | 56° | 0.65 | -0.50 |
| o009 | 110 / 110° | 48° | 0.56 | -0.30 |
| n00H | 105 / 94° | 64° | 0.52 | -0.26 |
| perk_bird | 92 / 86° | 89° | 0.59 | +0.01 |
| n01Y | 109 / 105° | 76° | 0.52 | -0.19 |

The game's ground is at least 0.55 `bodySize` down, so no wing reaches it while the unit is airborne. On every unit
the wrap step matches the mean step, so the loop is seamless. On a still body the mirror error is 0; on n00H it comes
from the body's serpentine weave. perk_bird's walk arc (86°) is short because its short wings fold toward the body.

Known limits:
- **Membrane root.** The part of the membrane behind the shoulder swings in under the belly at the bottom of the
  stroke, up to about a shoulder width past the midline on o009. It is hidden by the body from the match camera.
  Clamping the forward sweep and `top` against it was tried, and cut the arc to 51–56°, so it was dropped.
- **Netted flyers.** A flyer the net holds on the ground (lift 0) shows its tips under its feet.
- **Other clips.** Attack, spell and death keep the family-frame wing keys. The game does not blend clips, so the
  wings snap when a unit enters or leaves those clips.
- **Excluded.** Harpies (`_harpy_loop`), the ray and the shards have their own wing motion and are not changed.
