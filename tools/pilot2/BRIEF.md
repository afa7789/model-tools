# Pilot 2 brief (same text for every arm)

Goal: remodel ONE Castle Fight unit so it stops looking like a blockout of cubes, cylinders and prisms and
looks like a deliberately designed, professionally finished LOW-POLY game asset. Stylized, faceted, low-poly
stays. Not smooth, not high-poly.

## Quality standard (the user's words, condensed)
1. Refined geometry: intentional contours, tapering, chamfers and bevels; real thickness and volume; no crude
   boxes; no crude polygon intersections.
2. Connections: shoulders, elbows, wrists, knees, ankles and necks look constructed (overlapping plates,
   transition pieces, connectors, modelled joints), never separate primitives poking through each other; no gaps.
3. Sophisticated shapes: deliberate curved and angular surfaces, controlled asymmetry, designed armour plates,
   helmets, weapons and gear; no repeated primitive.
4. Keep the unit's identity, faction, proportions, palette and visual language.
5. Test for every component: does it look intentionally modelled, are its transitions convincing, is its
   silhouette defined, does it sit integrated in the model? A component that reads as a cube, cylinder or
   prism is redesigned, not subdivided.

## Hard constraints of the game
- Top-down match camera, pixel-art shader, the unit is about 20 px tall on screen. Blind reviewers judge at that
  size FIRST. In pilot 1 fine detail lost: thin crack networks and many small spikes turned to pixel noise.
  Prefer few, large, clean colour masses; a feature under ~0.24 m vanishes. Large shape quality (taper,
  chamfer, joint construction) still shows; micro detail does not.
- One texture: a palette atlas of flat tones (max 64). "Material" means choosing tones. Every piece is one tone
  and rigid on one bone (a few soft pieces may blend two bones).
- The skeleton, joints, pose and clips are fixed: copy `joints()` and the pose constants of the original script
  unchanged. For hfoo keep BUTT, TIP, ELBOW, WRIST (the rifle and hands must stay on that line, `other_hand_miss`
  must stay about 1.5 or lower).
- No triangle limit, but stay sane (a few thousand). No image-to-3D, no paid service.
- Never edit: tools/blender/hand_unit.py, tools/blender/units/*.py, tools/blender/eval_judge.py,
  tools/blender/eval_report.py, tools/blender/forma_bridge.py, anything in the game checkout. Never run
  hand_models_install.py. No git commit. No `make check`.

## Unit notes
- n000 "Infernal": hulking rock golem brute, BLACK rock (keep dark the dominant colour), glowing green lava,
  pale bone spikes, skull-like head. Reviewers of pilot 1: the original's even green hoops and visor face read
  as a striped robot; the Forma remake's thin veins turned to noise and its pale head stole focus. Wanted:
  boulder masses with few, wide, irregular lava seams that survive at 20 px, fewer and bigger spikes.
  Palette base: stone 0x2A2E24, stone_lt 0x414736, stone_dk 0x1B1E17, glow 0x9BFF2A, spike 0xEADFC0; add tones
  as needed. Concept sheet: artifacts/model-sheets/refs/n000/sheet.jpg. Rig family: biped.
- hfoo "Footman": WW1 trench infantryman, Brodie helmet, khaki tunic with X bandolier and pouches, puttees,
  bolt-action rifle with bayonet held low at guard. Reviewers: a pointed bayonet and a steel helmet with a thin
  gold band read best; a mostly yellow helmet reads as a hard hat; a blunt bayonet reads as a club; the rifle
  should read long, not stubby; a blue scarf collides with team colour (use a muted tone). No back tank.
  Concept sheet: artifacts/model-sheets/refs/hfoo/sheet.jpg. Rig family: biped. Palette: the original's.

## How to build and look at it
    UNIT_SCRIPT=<your script.py> OUT_ID=<your out id> tools/blender/hand_review.sh <unit> biped
writes artifacts/model-sheets/hand/<out id>/{model.glb,sheet.png,review.png,clips.png}. OUT_ID keeps it out of
the game. READ sheet.png (lower part: 6 views of the model) and review.png (silhouettes, match camera, true
size rows) after every build and iterate until the standard is met at true size AND close up; at least 3
build-look-fix rounds. The build must print a HAND_UNIT line with every clip (n000: 5 actions, hfoo: 6).

## Final reply (exact shape, nothing else)
script: <path(s)>
out: artifacts/model-sheets/hand/<out id>/
tris: <n>  pieces: <n>  rounds: <n>
what changed: <5 bullets max>
what the tool made easy: <2 bullets>
what the tool made hard: <2 bullets>
