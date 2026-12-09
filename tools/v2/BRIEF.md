# v2 rollout brief (one unit per agent)

You remodel ONE Castle Fight unit to the v2 geometry standard. Work in this repo (model-tools: Blender 5.2
headless; units are scripts on tools/blender/hand_unit.py).

Read, in this order:
1. docs/GEOMETRY-STANDARD-V2.md (the standard and what the pilot taught: READ ALL OF IT).
2. docs/MODEL-IMPROVE-METHOD.md (what reads at match size, and the user's rules).
3. tools/blender/hand_shapes.py (the shape kit: loft, lathe, limb, joint, hull, box, wedge, profile, cut, split,
   tritone, body, band, belt, on, membrane, sheet) and tools/blender/hand_shapes_demo.py (every helper used once).
4. Your unit's current script tools/blender/units/<id>.py (and any hand_parts_*.py it imports) and its concept
   sheet artifacts/model-sheets/refs/<id>/sheet.jpg (if it exists).
5. One approved example of the same kind, for the level expected: tools/pilot2/{n000,hfoo,n00I}_blender.py
   (bipeds), h06T_blender.py (vehicle), n017_blender.py (quadruped), n001_blender.py (winged).

## Rules
- Write your script as tools/v2/units/<id>.py (sys.path must include tools/blender). Use hand_shapes first; add
  your own bmesh helper in your file only for what it lacks (list it in your reply under "kit gaps").
- The H.build call keeps the original's family, joints, extras and every keyword argument. Copy joints() and the
  pose constants unchanged. The HAND_UNIT line of your build must show the same actions as the original's, and
  grip / other_hand_miss / strike_arc equal or better (grip is measured from the geometry on the forearm bones:
  a visual change there changes the animation input).
- Keep identity: faction, proportions, palette, weapon, silhouette type, role. Improve construction, not concept.
  Locomotion stays visible. No black outline, flat tone per piece, palette atlas <= 64 tones. No pure black.
  Body off saturated team blue and team red.
- Low-poly faceted. No triangle limit but stay sane (1.5k to 4.5k). A feature under ~0.24 m (on a 2.7 m biped)
  vanishes at match size: few, large, clean colour masses; every part that must read apart gets its own value.
- Never edit: tools/blender/hand_unit.py, tools/blender/hand_shapes.py, tools/blender/units/*.py,
  tools/blender/eval_judge.py, tools/blender/eval_report.py, tools/pilot2/*, other units' files, anything in the
  game checkout. Never run hand_models_install.py. No git commit. No `make check`. No Forma.

- Temporary files: only under artifacts/model-sheets/hand/<id>-v2/work/ (other agents share the scratchpad and
  overwrite files there).
- Batch 1 lesson: the one v2 that lost its blind review (n02I) lost on "many small parts turn to noise, less of the
  identity colour". Merge small parts, keep the identity colour's share of the surface, and do not shrink the
  unit's signature shapes. If yours only wins close up, simplify until it also wins in the true-size rows.
- Other flaws reviewers named in batch 1: a saturated accent (halo, moss, lime patch) that dominates at true size;
  an all-dark body that becomes a blob (give it a lighter top tone); a canopy or hat hiding the face from the
  match camera; a membrane drifting away from the unit's identity hue.

- Kit notes from batch 2: `S.profile` with bevel pulls a pointed tip back (extend the outline if a grip depends on
  it); `S.band` over a strongly curved belly comes out ridged (use `S.box` or a hull plate); `S.cut` on a hull and
  `S.limb` with `bend` can leave degenerate faces (run `python3.14 tools/blender/mesh_lint.py <glb>` if it exists
  and fix by building the part as a hull of ring points). A unit without its own sheet: prefix the loop commands
  with SHEET_ID=<the id whose sheet the original uses>.
- Do not git add or commit; another process commits. Ignore git status noise from other agents' files.

- Shapes the kit lacks, with a working example to copy into your file: closed ring/torus `ring()` in
  tools/v2/units/n02K.py and `hoop()` in h00W.py; skin swept along a coiling path `sweep()` and serrated `crest()`
  in n00S.py; fluted off-centre skirt sections in h07B.py and `pleated()` in n014.py; coat open at the front
  `notched()` in h00W.py; two-tone feather fan in n01Y.py; toothed saw `crown()` in n01T.py; stitched patch on a
  body surface in n00E.py. `S.membrane` spikes when two consecutive rim points line up with the hub; do not
  `S.split` a membrane.
- When a grip depends on exact end vertices of a staff or weapon (check the original's HAND_UNIT), keep the
  original's end pieces (`H.frustum` ferrule, same tip point) and design between them.

- Upgrade chains (user rule): a unit that is the upgrade of another must read as the same kind of creature or
  machine as its predecessor (same species, material and palette family; the upgrade is the more senior, heavier
  or more ornate form). tools/v2/predecessors.json maps unit id (lower case) to predecessor id. If yours has one,
  read the predecessor's script (tools/blender/units/<pred>.py) and its sheet under
  artifacts/model-sheets/hand/<pred>/ or <pred>-v2/ before designing, and say in your reply how the two relate.
  This is about keeping the original's kinship, not a licence to redesign the unit.
- Grip is a hard gate (three agents changed it on their own judgment and had to redo the weapon): every grip vector
  of your HAND_UNIT line must match the original's within 0.03 per component. A "cleaner" or "more symmetric" axis
  is NOT "better": the attack clips were tuned on the original measure. The measure reads the far vertices of the
  geometry on the forearm bones (anything past ~0.5 m from the bone counts as weapon), so keep the original's far
  end pieces (tip, head corners, spark) exactly and design between or inside them; never add a pommel, longer
  blade or new prop on a forearm bone. Compare the two lines after EVERY build, not only the first.
- Keep the original's read (three remakes lost to the original for this: n028 tufts then even bands, n01B lightened
  body): list the 3-4 colour masses that carry the original at true size and keep each at least as large and as
  saturated in your true-size tiles (count pixels against `<id>-base`). No raised tufts, shards or relief stripes;
  markings are few, large and irregular, painted flat on the skin. Improve construction, not the colour scheme.
- Do not add props or concept elements the original script does not have (a prompt may describe the unit loosely;
  the original script and sheet are the truth).

- Kit additions (each called once in `hand_shapes_demo.py`), use them instead of a local copy: `S.ring` for any
  closed ring with a hole (halo, hand wheel, hoop; `outline=` for an open tyre with a drawn section); `S.skin` for
  one closed skin through rings of points you computed yourself (torn hem, veil to a point), with
  `paint=lambda k, i: ...` for a tone per band or per section edge and `weights=[{bone: w}, ...]` per ring for a
  soft skin; `S.sweep` for a skin along a bending path (trunk from tail to skull, coil, hose, horn), with `fronts=`
  when the path leaves a plane or coils past 180 degrees, same `paint`/`weights`; `S.ridge` for the point, tangent
  and outward on a sweep's front line where a fin or dorsal plate stands; `S.plate` for a plate with a drawn
  outline on a body surface (lapel, bib, patch; convex, two plates for a notch); `S.pleated` for a section outline
  of a skirt or robe, with `gap=`/`apex=` for a coat or collar open in a V; `S.mass` for hull + cuts + tritone in
  one call (boulder, armour slab, skull). `skin`, `sweep` and `mass` return a list of parts of one solid: do not
  `cut` or `split` them. Still local (copy from the named file): serrated crest (n00S.py), gores with a crease
  (h07B.py), banded feather fan (n01Y.py, h016.py), saw `crown()` (n01T.py), multi-tone butterfly membrane
  (e000.py), shaggy fur collar `shag()` (n016.py).

## Loop
    OUT_ID=<id>-base tools/blender/hand_review.sh <id> <family>                                   # once: the original
    UNIT_SCRIPT=tools/v2/units/<id>.py OUT_ID=<id>-v2 tools/blender/hand_review.sh <id> <family>   # yours
Each writes artifacts/model-sheets/hand/<out id>/{model.glb,sheet.png,review.png,clips.png}; if it prints
nothing read work/build.log there. After every build READ sheet.png (lower part: the 6 model views) and
review.png (silhouettes, match camera, TRUE SIZE rows: judge these first), and clips.png once near the end (no
gaps at joints, nothing passing through the body). At least 3 build-look-fix rounds; stop when every component
passes the standard's test both at true size and close up, and yours clearly beats <id>-base.

## Final reply (exact shape, nothing else)
unit: <id>  script: <path>  out: artifacts/model-sheets/hand/<id>-v2/
tris: <n>  pieces: <n>  rounds: <n>
HAND_UNIT original: <grip-related fields and actions, trimmed>
HAND_UNIT v2: <same fields>
what changed: <4 bullets max>
weakest point left: <1 line>
kit gaps: <helpers you had to write yourself, or none>
