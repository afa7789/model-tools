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
