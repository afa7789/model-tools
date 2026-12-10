# Chaos v3: Furnace Company uniform (user 2026-12-10)

User request: "esses guerreiros do chaos poderiam ser melhorados um pouco p/ ficar mais parecidos com a roupa do
pessoal, tipo sátiro e os gêmeos, da corporação; súcubo também um pouco de preto, tipo calça e roupa; as armas dos
do chaos poderiam ter uma melhoria também". Also: "o Chaos está errado, lê a lore, é tipo corporativo, soldados
mesmo mas não são humanoides normais 100%; sátiro é tipo um operador da empresa". And for the satyr: white mask.

Lore (game repo docs/lore.md, Caos): the Chaos faction is the Furnace Company, a corporation. Demons sit on the
board, satyrs work in the office as operators, succubi do sales and advertising, blood fiends collect debts, and
the line is contracted mercenaries of several peoples (warrior, champion). Tier = job grade. Buildings look like
refineries (derrick, dome, red valve). Nothing in Calderra is more organized.

House look, taken from the Twins (e00E) and the satyr sheet (artifacts/model-sheets/refs/n00A/sheet.jpg): black
work uniform or suit (a dark charcoal, never pure black: give it a lighter top tone so it does not blob), one grey
belt, few bright accents. Non-human bodies stay non-human (horns, red skin, hooves, claws, wings).

This is a concept change the user asked for, so it overrides the brief's "keep palette / improve construction,
not concept" for the clothing only. Everything else in tools/v2/BRIEF.md holds, above all the grip hard gate:
weapon far-end pieces (tip, head corners) stay exactly where they are; improve the weapon's shape between them.

Per unit:
- n009 Guerreiro do Caos (mercenary, base tier): swap the plum armour for the Company uniform: charcoal jumpsuit or
  fitted work coat, grey belt, a small red valve emblem on the chest; keep his conical helm with the red T visor
  (the read at match size) and the horns/demon traits he has. Better weapon (cleaner, meaner blade shape).
- n00Z Campeão do Caos (upgrade of n009: same kind of creature, more senior): red-orange demon body, same horned
  helm; armour plates become fewer and read as a Company officer's uniform (charcoal with gold trim kept), belt,
  red valve emblem. Weapon (user 2026-12-10, with reference images): no pole glaive; a big curved sword on a short
  wrapped hilt, guard spur hooking forward, broad crescent blade curving up to a long point, small back hook near
  the guard, ~1.2 m blade, held in the right hand. Grip gate waived for this weapon; attack clips get recast to
  sword slashes in the game (data/unit_anim.tsv) after install.
- n008 Súcubo (sales): add black clothing: charcoal fitted trousers and a black top/jacket over the current body,
  keep her magenta/purple identity colours on wings, hair, accents. Better weapon.
- n00A Sátiro (operator): keep jumpsuit; make the goat-skull mask bone white (the brightest mass of the unit, like
  the Twins' masks); better weapon (spear) and tool props.

Output: script tools/v2/units/<id>.py (edit in place; git keeps the installed version), OUT_ID=<id>-v3.
Base for comparison: OUT_ID=<id>-base (the installed model).

## Round 2 (user 2026-12-10, after v3 install): "os guerreiros estão ruins ainda, tem que tá mais humanoide"
The v3 n009/n00Z still read as squat armoured blocks: hunched, giant pauldrons, no neck, short heavy legs. Target:
Company mercenary SOLDIERS: humanoid build first, demon second.
- Proportions like a trained human soldier (see hfoo Footman and the satyr n00A at true size): upright stance,
  visible neck, head ~1/7 of height, shoulders about 2 heads wide, long legs (hip at ~half height), slim waist,
  arms that hang to mid-thigh. No hunch.
- Armour small and fitted: no giant pauldrons (one small shoulder plate at most, n00Z a slightly larger officer's
  epaulette), a fitted Company uniform (charcoal jacket/jumpsuit, grey belt, red valve emblem), boots.
- Demon traits stay but small: orange skin on hands/face area, horns (n009 short dark, n00Z cream and wider),
  helm with the red T visor (n009) / horned gold-browed helm (n00Z) sized to the head, not a bucket.
- n00Z = the same soldier species, taller (~+8%) and more senior: officer coat with gold trim, the curved
  short-hilt crescent sword of round 1 (keep it).
- Waived for this round: "copy joints() and pose constants unchanged" and the grip gate, for these two units
  only. Attack clips are re-keyed from data/unit_anim.tsv at build (n009 slice_diagonal+slice_horizontal, n00Z
  slice_diagonal+slice_horizontal+chop); read clips.png every round: the blade must sweep forward, nothing tears.
Output: OUT_ID=<id>-v4.
- Body reference from the user (2026-12-10, image of two businessmen): POSTURE ONLY, not a suit ("não precisa ser
  terno, digo só a postura do corpo"). Straight upright spine, chest up, level shoulders, relaxed hanging arms,
  legs straight under the hips. "Cabeça tá muito para frente": head stacked on the neck over shoulders and hips
  (ear over shoulder in side view), no forward jut. Clothing stays the Company uniform of Round 2.
- User 2026-12-10: n009 "postura, como está segurando a arma" still bad: no sickle held flat across the belly;
  rest pose = sickle in the relaxed right hand at the side, blade forward/down at the thigh, left arm relaxed.
- User 2026-12-10: n00Z blade "pode ser esverdeada": deep ichor-green blade body, brighter jade edge, not neon.
- User 2026-12-10: horns too big and angled wrong: ~55-60% size, swept BACK over the head (tips behind the head in side view).

## Round 3 (user 2026-12-10, approved concept sheets): brutes from the new sheets
New sheets (approved by the user, old ones in refs/<id>/old-2026-10/): artifacts/model-sheets/refs/n009/sheet.jpg and
refs/n00Z/sheet.jpg. They supersede Rounds 1-2 wherever they differ. The sheet is the truth: model what it shows.
- Both: hulking brutes ("brutamontes") with an UPRIGHT posture (head stacked on the neck, no hunch, no forward
  jut), barrel chest, thick arms, orange-red bare forearms and hands, charcoal work tunic with rolled sleeves,
  charcoal trousers, tall dark boots, plain grey belt. NO valve emblems anywhere. Few details.
- n009: round iron helm with a red T visor, two short horns curling BACK like ram horns, one small iron plate on
  the left shoulder; weapon: big one-hand hooked crescent sword in the relaxed right hand at the thigh, blade
  forward/down. Clips: slice_diagonal+slice_horizontal.
- n00Z: bigger than n009 (about +12% height and broader), gold epaulettes and gold details on the helm only (no
  gold on clothes), green eye slits, horns swept back; weapon: long-hafted crescent great-axe (haft about full
  body height, huge crescent head with ichor-green blade and lighter green edge line) held upright in the right
  hand at the side; left hand an empty fist. Attack clips will be cast as two-hand axe blows (chop_2h+slice_2h).
- Rules waived for these two: joints/pose constants and the grip gate (new weapons and posture). Keep H.build's
  family and actions. Output OUT_ID=<id>-v5.
