// Pranchas de lore dos livros da Library: 14 raças e os 19 eventos do Registro (Chronicles) + 5 momentos do
// Strategikon. O estilo é o das thumbnails de raça (assets/ui/race): serigrafia/estêncil de cartaz de 1914, tinta
// chapada, contorno grosso, rosto escondido, desenho simples. As thumbnails são a referência e são SÓ LEITURA:
// entram como imagem em cada pedido e nunca são escritas aqui.
// Gateway ppq com o modelo barato da casa ($CF_IMAGE_MODEL / $CF_IMAGE_QUALITY, padrão gpt-image-2.5-sunburst low).
// NENHUM texto na imagem. A chave NUNCA é impressa nem gravada (PPQ_API_KEY, senão
// provider.ppq.options.apiKey em ~/.config/opencode/opencode.json).
//
//   node tools/lore_art/gen.mjs gen [--only race-human,event-castle] [--variants 2] [--more] [--max-cost 1]
//        (bruto escolhido que sumiu NÃO é pedido de novo sem --replace-missing: seria outra arte)
//        -> artifacts/lore-art/raw/<id>.<n>.png + prompts/<id>.<n>.txt. Prancha com `pick` só pede essa versão;
//           o que já existe não é pedido de novo; --more pede versões novas com o número seguinte (nunca sobrescreve)
//   node tools/lore_art/gen.mjs cook [--only ...]
//        -> assets/ui/library/lore/<id>.png a partir da versão `pick` (determinístico)
//   node tools/lore_art/gen.mjs list | prompt
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { GAME } from '../game_root.mjs';

const root = GAME; // the game checkout (tools/game_root.mjs)
const work = path.join(root, 'artifacts', 'lore-art');
export const THUMBS = path.join(root, 'assets', 'ui', 'race');
const OUT_DIR = path.join(root, 'assets', 'ui', 'library', 'lore');
export const ENDPOINT = 'https://api.ppq.ai/v1/images/generations';
export const MODEL = process.env.CF_IMAGE_MODEL || 'gpt-image-2.5-sunburst';
export const QUALITY = process.env.CF_IMAGE_QUALITY || 'low';
const COST = 0.0098; // estimativa por imagem (low); o que vale é o `cost` do gateway
const args = process.argv.slice(2);
const opt = (name, dflt) => {
  const i = args.indexOf(`--${name}`);
  return i < 0 ? dflt : (args[i + 1] ?? true);
};

// O papel da página (render/LibraryView.cpp kPaperColor): o branco e o creme das tintas viram ele.
const PAPER = 'rgb(233,220,190)';
// 2x a prancha de 328 x 218 px lógicos; 64 cores, como as thumbnails.
const SIZE = [656, 436];

// O miolo é a receita original das 14 thumbnails de raça.
const STYLE =
  'A horizontal book illustration for a dieselpunk fantasy strategy game, silkscreen / stencil print in the EXACT rendering style of the attached ' +
  'placards (two separate examples, style only: same artist, same line weight, same simplicity. Draw ONE new WIDE scene in landscape format, ' +
  'never a diptych or two panels, do not copy their compositions). Only flat opaque inks, no gradients, no soft shading, no gloss, no 3D rendering. ' +
  'Thick wobbly hand-cut dark keylines (#171717), deliberate plate misregistration with a faint ghost double print, chipped stencil edges, ' +
  'fine matte film grain. Big simple shapes readable as a silhouette, strong diagonal composition. Faces hidden or in shadow. Draw each faction only as described in the scene, never as generic soldiers. ' +
  'SIMPLE drawing, as simple as the placards or simpler: at most THREE main shapes in the whole scene, large empty areas of flat black and cream, ' +
  'no clutter, no small props, no fine texture, no scales or bricks drawn one by one, not realistic, not high definition. PG-12, menacing, no gore. ' +
  'All designs original, resembling no existing game, film or franchise.';
const EDGE =
  'BOOK LAYOUT: there is no placard rectangle. The scene forms ONE compact hand-cut stencil shape with chunky, chipped, angular edges, printed ' +
  'alone on pure solid white #FFFFFF paper, with white margin on all four sides. The whole outer edge of that shape is near-black ink: ' +
  'cream areas are always enclosed by black and never touch the white paper. No soft vignette, no brush strokes, no splatter. ' +
  'No text, no letters, no numbers, no border, no frame.';

// A atmosfera é da cena: fumaça e horizonte baixo só onde cabem.
const AIR = {
  open: 'Heavy black smoke column, low horizon.',
  still: 'Outdoors, low horizon, still air: broad flat cream sky bands and black cloud.',
  night: 'Outdoors at night: a flat black sky, low horizon, very little cream.',
  sea: 'Entirely underwater on the sea bed: no sky, no smoke, no horizon; a flat black sea, a few big simple bubbles.',
  room: 'Indoors: no sky, no smoke column, no horizon; one cone of cream light cut out of a flat black room.',
  earth: 'Underground in cross-section: flat black earth, no sky except one narrow cream band.',
};

// Tintas das thumbnails: [massa dominante, segunda, acento].
export const INKS = {
  chaos: ['#15110F soot black', '#4A4444 iron', '#D6001C live blood red'],
  corrupted: ['#4A4B2E sick olive', '#17130F black sap', '#39FF14 toxic resin green'],
  desert: ['#C2B280 sand', '#6F5C42 canvas brown', '#FF9218 flare orange'],
  elemental: ['#5C4033 bedrock brown', '#D3D3D3 ash grey', '#00FFFF static cyan'],
  elf: ['#8A6B32 workshop brass', '#124545 plant ink teal', '#1FA8E8 gauge blue'],
  human: ['#4D5D53 staff olive', '#454A50 rifle steel', '#2E52E8 insignia blue'],
  mech: ['#42484D boiler iron', '#8C6B33 brass', '#FFE600 pilot flame yellow'],
  naga: ['#131210 abyss black', '#4E8C86 verdigris', '#1CC8B4 pressure teal'],
  nature: ['#4A3B2C bark brown', '#5C6B3E moss green', '#8ECC2D sap green'],
  nightelf: ['#3B3550 dusk violet', '#8B939B oxidised silver', '#B14DE6 moon purple'],
  northern: ['#39434E permafrost slate', '#A6DCF2 ice blue', '#FFB224 blizzard lamp amber'],
  orc: ['#1A1716 soot black', '#7E3420 tribal rust', '#FF5E12 ember orange'],
  pandaren: ['#E84D8E lacquer pink', '#00A86B jade green', '#C64E3D terracotta'],
  undead: ['#D8D0BC raw bone', '#6E4A34 grave brown', '#0B8055 ecto green'],
  war: ['#454A50 iron grey', '#171717 soot', '#FF5E12 fire orange'],
  crude: ['#454A50 iron grey', '#171717 soot black', '#D6001C Ichor blood red'],
  table: ['#6E4A34 tea-house brown', '#171717 soot', '#E84D8E lacquer pink'],
};

// Cada prancha: refs (as duas thumbnails de referência; a primeira manda), inks (padrão = a primeira ref), air e o
// assunto, sem estilo. `pick` = a versão escolhida em artifacts/lore-art/raw.
const PLATES = {
  // --- Chronicles: uma por raça (cena diferente da thumbnail da raça) ---
  'race-chaos': {
    refs: ['chaos', 'mech'],
    air: 'room',
    subject: 'two masked heirs of the Company in plain skin-tight soot-black suits, faces hidden behind smooth pale masks (one slim heir with a wide red painted grin, a black ledger clutched to the chest; one stout heir with a weeping mask, gripping a red valve wheel), standing on either side of one tall empty iron-grey chair on a dais, both reaching for its back; the round red split-valve emblem of the first placard on the chair. No helmets, no gas masks, no trench coats, no soldiers.',
    pick: 3,
  },
  'race-corrupted': {
    refs: ['corrupted', 'human'],
    air: 'still',
    subject: 'one captive tree with a hollow face and one glowing toxic-green resin eye, staggering forward on its roots, a company valve bolted into its trunk, glowing green sap running from it, a lean tarhound of bark at its foot.',
    pick: 1,
  },
  'race-desert': {
    refs: ['desert', 'mech'],
    air: 'still',
    subject: 'one lean gnoll seen from behind in three-quarter view, head bowed and face in shadow, tall pointed ears, a long pale muzzle in profile, a shaggy mane down the back, a scarf at the neck and a big crossbow slung on its back, tipping one stolen barrel upside down so its dark Ichor pours into a round sunken basin of sand, beside one tall crooked wooden pole topped by a flare-orange flame. No hood, no robe, no rifle, no horse, no helmet, no gas mask.',
    pick: 3,
  },
  'race-elemental': {
    refs: ['elemental', 'desert'],
    air: 'earth',
    subject: 'one colossal fist of fractured bedrock, a layer of the sleeping giant woken by the drill, bursting upward through a seam and crushing a huge drill bit, a single bolt of cyan static.',
    pick: 1,
  },
  'race-elf': {
    refs: ['elf', 'desert'],
    air: 'room',
    subject: 'one academy wizard in a long pale coat with a tall stiff collar and a blue hem, the whole head sealed inside a tall faceted blue crystal dome with the face dark inside it, holding one brass armillary sphere, reading one big blue gauge on one tall brass seal-patching machine: a gantry of brass beams and pipes bolted over a cracked stone slab, one sealed cask feeding it; the plain crown crest of the first placard on the machine; every machine surface plain and unmarked, no writing, no tally marks, no glyphs. No hood, no goggles.',
    pick: 6,
  },
  'race-human': {
    refs: ['human', 'desert'],
    air: 'open',
    subject: 'one faceless infantryman in Brodie helmet, gas mask and greatcoat kneeling behind a tall riveted olive steel shield that carries exactly the emblem of the first placard (a short cream cross with a solid blue disc at its centre), rifle and bayonet ready, at a sandbag trench, a siren tower and a plain chapel spire far behind.',
    pick: 1,
  },
  'race-mech': {
    refs: ['mech', 'elemental'],
    air: 'earth',
    subject: 'one small lanky goblin machinist with long pointed ears, a miner\'s cap with a round brass lamp, round goggles, a long dark leather apron and one oversized black gauntlet gripping a big wrench, kneeling on the chest of one huge ancient iron golem husk dug half out of the earth: a barrel-shaped boiler-iron body banded in brass, a brass plate on its chest, a short chimney stack for a head, one heavy fist; the machinist tightens a bolt on the chest plate and the chimney top lights pilot-flame yellow, the husk waking. No top hat, no helmet, no gas mask.',
    pick: 4,
  },
  'race-naga': {
    refs: ['naga', 'desert'],
    air: 'sea',
    subject: 'one naga siren, a long heavy robe falling into a coiled serpent tail, a bare head crowned with a few branching coral fins, head bowed in black shadow, coiled on the top step of a sunken stepped stone pyramid crowned by one big valve wheel, holding high one tall staff topped with a teal lamp-stone and leading one limp drowned sailor by the hand down into the deep, the sailor face-down in a plain shirt. No diving helmet.',
    pick: 4,
  },
  'race-nature': {
    refs: ['nature', 'desert'],
    air: 'still',
    subject: 'one grove steward, a hulking figure of dark bark with plates of moss on its shoulders and forearms, a deer-skull mask for a face lost in shadow, wide branching antlers hung with two small glowing sap-green lanterns, a sap-green crack down its chest, standing beside one old ancient: a felled tree stump walking on splayed roots, a flat mossy top with one big mushroom cap; the stump\'s roots swallow one rusted rail line into the ground, the iron sprouting small green shoots.',
    pick: 3,
  },
  'race-nightelf': {
    refs: ['nightelf', 'desert'],
    air: 'night',
    subject: 'one hooded huntress on a roof ridge raising one tall vesper lantern that glows moon purple, the only light in a flat black sky under one small pale moon, a glaive on her back.',
    pick: 1,
  },
  'race-northern': {
    refs: ['northern', 'elemental'],
    air: 'still',
    subject: 'one short stout hrimthrusa hunter in a long shaggy golden fur coat with a pointed fur hood, face in shadow with two long walrus tusks hanging from it, an ice axe on his shoulder and one amber whale-oil lamp, standing guard at the foot of a glacier wall; locked inside the ice one huge dim armoured warrior of a forgotten ancient army, faceless; nothing else on the ice: ONE hunter and ONE frozen warrior, no other creature. No helmet, no gas mask, no greatcoat, no derrick.',
    pick: 5,
  },
  'race-orc': {
    refs: ['orc', 'desert'],
    air: 'open',
    subject: 'one hulking ORC raider, clearly not human: broad green-skinned brute with two big lower tusks jutting up from a heavy underbite, bare muscular arms, a horned iron helmet with two curved horns and a cheek guard, face in shadow but tusks visible, a crude cleaver axe on the belt and a round hide shield on the back, dragging a crooked sledge of plunder taken from a well garrison uphill by a chain over the shoulder, that well burning behind like a torch. No boiler-pot or bucket helmet, no gas mask, no greatcoat, no human soldier.',
    pick: 4,
  },
  'race-pandaren': {
    refs: ['pandaren', 'nature'],
    air: 'room',
    subject: 'one big round panda brewmaster under a wide conical straw hat, his whole face solid black in the shadow of the brim, no eyes, no mouth visible, one keg strapped on his back, stirring one squat round copper still of the dregs others throw away with a long paddle, the brew glowing jade green; behind, one tiered pagoda still with a curved copper neck pipe; one barrel with the coin emblem of the first placard. Restrained colour: mostly black and one muted lacquer pink, jade green ONLY on the brew, terracotta only on the still. No helmet, no swords, no armour.',
    pick: 6,
  },
  'race-undead': {
    refs: ['undead', 'desert'],
    air: 'night',
    subject: 'one necromancer foreman in an improvised respirator and flat cap raising a green lamp and a ledger at an open grave in a gassed field, a single skeletal hand reaching up out of it to report for work; flat black sky.',
    pick: 1,
  },

  // --- Chronicles: o Registro, um por linha datada, em ordem ---
  'event-first-bleeding': {
    refs: ['elemental', 'desert'],
    inks: 'crude',
    air: 'still',
    subject: '0 A.R., The Rift: the cracked ground splits in one long jagged fissure and warm LIQUID blood-red Ichor wells up from it; one veiled woman in a plain long robe lies face-down across the fissure, closing it with her own body, the red seeping round her; one small silhouette of a stone bastion far off. No derrick, no fire, no soldiers, no helmets.',
    pick: 6,
  },
  'event-fire-reply': {
    refs: ['elemental', 'mech'],
    inks: 'war',
    air: 'earth',
    subject: '2 A.R., The Fire Reply: cross-section, one long drill string from one tiny lattice derrick above cuts down through one thick band of layered rock, and from the cut one fire elemental climbs up the bore shaft toward the surface: a body of big jagged fire-orange flame shards with two horn-like flame spikes on its head and two blocky fists, no legs, its lower body a tapering tongue of flame, no face. The rock band stays dark and still: the giant keeps sleeping. No giant face, no eyes.',
    pick: 3,
  },
  'event-first-torch': {
    refs: ['orc', 'elemental'],
    air: 'open',
    subject: '20 A.R., The First Torch: one hulking bare-armed blood shaman seen from behind, a bird-skull mask with a long beak hiding the face, a sash across the back and a black cauldron strapped there, head bowed, putting his staff topped by a burning brazier to one funeral pyre of the Horde\'s own dead wrapped in plain cloth; beyond, one rust-red lattice derrick already burning like a torch. No helmet, no gas mask, no hammer.',
    pick: 2,
  },
  'event-roster-decree': {
    refs: ['undead', 'elemental'],
    air: 'night',
    subject: '24 A.R., The Roster Decree: among the tombstones, one tall vampire lord with big bat wings folded high, curved horns and long claws, face in shadow, hands a rolled lease to one Company satyr in a long dark coat with a horned skull mask; behind them one file of hunched ragged zombies, a green crystal shard on each shoulder, climbs out of the open graves with pitchforks. Flat black sky. No flat caps, no gas masks, no helmets.',
    pick: 3,
  },
  'event-grey-ledger': {
    refs: ['elf', 'desert'],
    air: 'room',
    subject: '4 A.R., The Grey Ledger: one small hooded elf clerk on a ladder before one gigantic open blank ledger as tall as the room, pressing a blue licence seal onto its page, while one second ledger lies shut under an iron chain and padlock at the foot of the ladder.',
    pick: 1,
  },
  'event-black-tide': {
    refs: ['naga', 'mech'],
    air: 'sea',
    subject: '11 A.R., The Black Tide: seen from below, the riveted iron lattice leg of one Barony sea platform, banded in brass, plunges down to the sea bed with its drill pipe, a black cloud leaking from the bore; one drowned sailor floats limp above, a bare silhouette, face turned away; one armoured naga guardian with a long dark serpent tail ringed by bronze bands, heavy shoulder plates and a fin crest on a bare reptile head, head bowed in shadow, coils its tail round the leg and drags the platform down with a barbed harpoon.',
    pick: 4,
  },
  'event-patient-field': {
    refs: ['northern', 'elemental'],
    air: 'still',
    subject: '13 A.R., The Patient Field: one tall Ice Queen in a long floor-length robe with a broad pale fur collar and hem, a tall open crown of amber spikes, her whole face lost in black shadow under the crown, no nose, no mouth, no features visible at all, one gloved hand raised, the other holding a staff topped by one big ice crystal; beside her one steel lattice derrick filled from base to crown by one twisted spire of ice; one white frost wolf in a harness at her feet. No helmet, no gas mask.',
    pick: 4,
  },
  'event-cauldron-accord': {
    refs: ['pandaren', 'human'],
    air: 'still',
    subject: '6 A.R., The Cauldron Accord: one stout armoured masked brewer with two crossed swords on the back, behind one big cauldron under a tavern awning, impartially holding out two full cans, one to a soldier on the left and one to a rival raider on the right, both in black silhouette.',
    pick: 2,
  },
  'event-blood-bourse': {
    refs: ['chaos', 'mech'],
    air: 'room',
    subject: '8 A.R., The Blood Bourse: one lone hunched satyr clerk with a pale horned goat skull for a face (hollow eye sockets, two curved horns), a lean soot-black body with a belt and cloven hooves, seated behind a low iron counter topped by one red valve wheel on a cross pipe, sliding a small stack of blank paper share certificates across with a low hand, beside one giant balance whose pan holds a barrel dripping warm red Ichor. Nobody else in the picture: no crowd, no podium, no raised arm. No coat, no helmet, no gas mask.',
    pick: 6,
  },
  'event-great-shift': {
    refs: ['undead', 'orc'],
    air: 'still',
    subject: '18 A.R., The Great Silence: an empty no-man\'s-land drowned in one low flat bank of pale gas glowing faint ecto green; in it one Crown soldier in a round steel helmet, gas mask and long greatcoat and one tusked orc in a horned helmet lie still side by side; between them one dead figure rises stiffly out of the gas, a sack tied over its head with a dangling breathing hose, long claw hands. No bell.',
    pick: 3,
  },
  'event-green-refinery': {
    refs: ['nature', 'mech'],
    air: 'earth',
    subject: '15 A.R., The Green Scar: cross-section, one whole Barony drilling tower, a grey riveted lattice derrick banded in brass on an iron engine house, tilting and sinking into the ground, huge living roots coiled round its legs and drill string pulling it down into the earth, moss and leaves already sprouting on the rusted iron; in the narrow band of sky above, one old ancient stump on splayed roots with one mushroom cap, the roots its own. No oil, no pipes, no flowing liquid.',
    pick: 3,
  },
  'event-ghostwood-turn': {
    refs: ['corrupted', 'nature'],
    air: 'still',
    subject: '28 A.R., The Grove Turn: one old ancient stump of the Wood split down the middle: the left half still alive, mossy and in leaf, the right half dead grey wood breaking into tall jagged splinter spikes with one toxic-green crystal eye opening in it; at its roots one Company bleeding tap, a tall thin iron spire on a round iron base, is driven into the soil, the roots drinking from it glow toxic green; one long blank contract pinned to the trunk by a spike.',
    pick: 4,
  },
  'event-cadence': {
    refs: ['human', 'chaos'],
    air: 'open',
    subject: '19 A.R., The Cadence: one faceless Crown officer in a rimmed steel helmet and long olive greatcoat cranking the big brass horn siren on top of a wooden watchtower, while three identical helmeted soldiers in olive greatcoats march off in step with rifles, the first carrying a tall riveted steel shield with a short cream cross and a solid blue disc at its centre, toward one distant small chapel with a steep roof and a bell turret over a well, its roof now topped by a foreign black steel lattice derrick with a valve wheel and ringed with barbed wire.',
    pick: 4,
  },
  'event-blackroot-contract': {
    refs: ['chaos', 'corrupted'],
    air: 'night',
    subject: '27 A.R., The Blackroot Contract: over one barrel of red Ichor, one hunched satyr clerk of the Company, two short curved horns on a bare head, face hidden behind a pale goat-skull mask, holds out one long contract and a pen; across from him one dryad with the body of a deer, long leafy hair falling over her bowed face, signs it, her spear lowered; far off on the horizon one thin line of fire, the torch they fear. Flat black sky. No helmets, no gas masks.',
    pick: 3,
  },
  'event-dark-shift': {
    refs: ['nightelf', 'desert'],
    air: 'night',
    subject: '32 A.R., The Dark Shift: one hooded huntress with a glaive reaching up to pinch out the flame of a soldier\'s field lamp on a post, a row of already dark lamp posts receding along a trench line behind her, far off the charred stumps of a burnt silver clearing; the only purple is the small lantern on her belt. Flat black sky.',
    pick: 2,
  },
  'event-sand-signature': {
    refs: ['desert', 'mech'],
    air: 'still',
    subject: '9 A.R., The Sand Signature: one long riveted iron pipeline on low trestles crossing cracked, dried-out ground to the horizon, still sucking the deep; tiny on the horizon at its far end, one small blocky goblin light tank with a long gun rolls away; in front, one lean gnoll seen from behind, face hidden, tall pointed ears and a scarf, sits on the cracked ground, staying, one hand on one bristling boar with a row of tall bone spikes down its spine lying beside it. Low flare-orange sun. No hood, no robe, no rifle, no horse, no helmet.',
    pick: 3,
  },
  'event-rupture': {
    refs: ['naga', 'mech'],
    air: 'sea',
    subject: '41 A.R., The Rupture: seen side-on, one huge broken iron drill probe plunges straight down from above through the lower tiers of one stepped stone pyramid of plain stacked blocks, a dark cloud edged in teal escaping from the hole, the sea bed shuddering in cracks; on the top tier, apart from the drill, one naga guardian in black silhouette, head bowed, serpent head with a spiky fin crest, plated scale armour on the chest and shoulders and a long coiled ringed serpent tail, hauls round the big valve wheel on the pyramid\'s summit to lock the sluice. The naga does not touch the drill. No diving helmet, no diver suit, no columns, no carvings, no pipework.',
    pick: 5,
  },
  'event-thaw-rumor': {
    refs: ['northern', 'mech'],
    air: 'still',
    subject: '45 A.R., The Thaw Rumor: one steel lattice derrick filled by a twisted spire of ice, the ice sweating and dripping long icicles into dark puddles; against it one squat Company boiler on sledge runners, a horizontal riveted iron cylinder with one short chimney and one handwheel valve, standing ALONE with no harness, no rope and nothing pulling it, blowing a jet of amber flame onto the ice; on the far side of the derrick one lone white frost wolf, free, no harness, backing away snarling. No people. No helmets, no gas masks.',
    pick: 6,
  },
  'event-current-turn': {
    refs: ['pandaren', 'elemental'],
    inks: 'table',
    air: 'room',
    subject: '47 A.R., The Current Turn: exactly three rival envoys as big plain silhouettes round one bare map table under one hanging lantern (a tusked orc in a horned helmet, a vampire lord with bat wings folded high, a Company heir in a black suit with a blank white mask and a flat briefcase), leaning in, none at peace; a tremor jolts the room, the lantern swings and one long crack runs across the floor and through the blank map of one round continent. Empty walls, nothing else on the table.',
    pick: 4,
  },

  // --- Strategikon ---
  'event-castle': {
    refs: ['orc', 'desert'],
    inks: 'war',
    air: 'open',
    subject: 'a riveted iron-and-stone fortress with factory chimneys, its tall tower cracked at the base and toppling into one big smoke cloud, fire in the gate, one small soldier silhouette with a plain torn flag in front.',
    pick: 1,
  },
  'event-caging': {
    refs: ['human', 'mech'],
    air: 'open',
    subject: 'Caging: seen from slightly above, three plain bunker-like buildings touch to form a closed pen, and one tight squad of helmeted soldiers waits shut inside it, smoke of battle outside.',
    pick: 2,
  },
  'event-rescue': {
    refs: ['orc', 'human'],
    inks: 'war',
    air: 'open',
    subject: 'Rescue Strike: one vertical column of orange fire slams down into a wide perfect ring of shockwave on the ground, a few enemy silhouettes thrown outward, one castle gate safe behind.',
    pick: 1,
  },
  'event-draft': {
    refs: ['human', 'undead'],
    air: 'room',
    subject: 'The perk draft: one faceless commander in greatcoat and peaked cap behind a bare table, holding up exactly two big cards, each with one plain geometric sign: a solid blue circle on one, a solid black triangle on the other.',
    pick: 1,
  },
  'event-clock': {
    refs: ['human', 'desert'],
    inks: 'war',
    air: 'still',
    subject: 'When the clock decides: one huge iron clock tower with two hands almost at the top and plain tick marks instead of numerals, standing between two identical small castles on the horizon, both still whole.',
    pick: 2,
  },
};

const only = opt('only', null) ? new Set(String(opt('only')).split(',')) : null;
const ids = Object.keys(PLATES).filter((id) => !only || only.has(id));

function paletteOf(plate) {
  const [mass, second, accent] = INKS[plate.inks ?? plate.refs[0]];
  return (
    `Palette ONLY: background near-black #121110, ${mass} as the dominant mass, ${second} as the secondary tone, cream paper #E8D7AE ` +
    `for highlights and light, and ${accent} as the single saturated accent on less than 15 percent of the area. No other colours.`
  );
}

function promptOf(id) {
  const p = PLATES[id];
  return [STYLE, AIR[p.air], `Subject: ${p.subject}`, paletteOf(p), EDGE].join('\n\n');
}

export function apiKey() {
  if (process.env.PPQ_API_KEY) return process.env.PPQ_API_KEY;
  const cfg = path.join(os.homedir(), '.config', 'opencode', 'opencode.json');
  if (fs.existsSync(cfg)) return JSON.parse(fs.readFileSync(cfg, 'utf8')).provider.ppq.options.apiKey;
  throw new Error('sem PPQ_API_KEY no ambiente e sem opencode.json');
}

// O gateway copia o formato da referência: duas thumbnails 3:4 lado a lado dão uma prancha deitada.
function referenceOf(plate) {
  const files = plate.refs.map((race) => path.join(THUMBS, `${race}.png`));
  const jpg = execFileSync('magick', [...files, '+append', '-quality', '88', 'jpg:-'], { maxBuffer: 8e6 });
  return `data:image/jpeg;base64,${jpg.toString('base64')}`;
}

async function callApi(prompt, reference) {
  const body = JSON.stringify({ model: MODEL, quality: QUALITY, prompt, aspect_ratio: '3:2', resolution: '1K', n: 1, image_url: reference });
  const headers = { Authorization: `Bearer ${apiKey()}`, 'Content-Type': 'application/json' };
  const res = await fetch(ENDPOINT, { method: 'POST', body, headers, signal: AbortSignal.timeout(280000) });
  const text = await res.text();
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${text.slice(0, 200)}`);
  const r = JSON.parse(text);
  const item = r.data?.[0];
  const img = item?.b64_json
    ? Buffer.from(item.b64_json, 'base64')
    : Buffer.from(await (await fetch(item.url, { signal: AbortSignal.timeout(120000) })).arrayBuffer());
  return { img, cost: Number(r.cost ?? COST) };
}

const rawPath = (id, n) => path.join(work, 'raw', `${id}.${n}.png`);

// As versões a pedir: a escolhida (se falta), as N primeiras (sem escolha) ou as N seguintes (--more).
function missingVariants(id) {
  const count = Number(opt('variants', 2));
  const range = (from) => Array.from({ length: count }, (_, i) => from + i);
  if (args.includes('--more')) {
    let next = 1;
    while (fs.existsSync(rawPath(id, next))) next += 1;
    return range(next);
  }
  const { pick } = PLATES[id];
  if (!pick) return range(1).filter((n) => !fs.existsSync(rawPath(id, n)));
  if (fs.existsSync(rawPath(id, pick))) return [];
  if (args.includes('--replace-missing')) return [pick];
  // um pedido novo com o número aprovado trocaria a arte aprovada no cook seguinte, sem ninguém ver
  console.log(`FALTA o bruto escolhido de ${id} (.${pick}): copie de ../castle_fight-lembrancas/lore-art-v3/lote/raw; --replace-missing pede OUTRA arte`);
  return [];
}

async function genOne(id, n) {
  const prompt = promptOf(id);
  const r = await callApi(prompt, referenceOf(PLATES[id]));
  fs.writeFileSync(rawPath(id, n), r.img, { flag: 'wx' });
  fs.writeFileSync(path.join(work, 'prompts', `${id}.${n}.txt`), `${prompt}\n[refs ${PLATES[id].refs.join(' + ')}]\n`);
  fs.appendFileSync(path.join(work, 'cost.tsv'), `${new Date().toISOString()}\t${id}.${n}\t${MODEL}-${QUALITY}\t${r.cost}\n`);
  console.log(`ok   ${id}.${n}  cost=${r.cost}`);
  return r.cost;
}

async function gen() {
  for (const d of ['raw', 'prompts']) fs.mkdirSync(path.join(work, d), { recursive: true });
  const maxCost = Number(opt('max-cost', 1));
  const queue = ids.flatMap((id) => missingVariants(id).map((n) => [id, n]));
  if (queue.length * COST > maxCost) {
    console.log(`PAROU antes de gastar: ${queue.length} imagens passam do teto US$${maxCost}`);
    process.exitCode = 1;
    return;
  }
  let spent = 0;
  let failed = 0;
  const worker = async () => {
    while (queue.length) {
      const [id, n] = queue.shift();
      try {
        const cost = await genOne(id, n);
        spent += cost; // não somar com o await na mesma linha: os jobs em paralelo se perderiam
      } catch (e) {
        failed += 1;
        console.log(`ERRO ${id}.${n}: ${e.message}`);
      }
    }
  };
  await Promise.all(Array.from({ length: Number(opt('jobs', 8)) }, worker));
  console.log(`GEN_DONE modelo=${MODEL}-${QUALITY} falhas=${failed} custo=US$${spent.toFixed(4)}`);
}

// Encaixe centrado no formato da prancha, o creme das tintas igualado ao papel, tinta chapada em poucas cores
// (sem dither) e o branco de fora virando o papel exato da página: imagem opaca, sem recorte e sem halo.
function cookOne(id) {
  const pick = PLATES[id].pick;
  if (!pick || !fs.existsSync(rawPath(id, pick))) {
    console.log(`sem bruto escolhido: ${id}`);
    return;
  }
  const [w, h] = SIZE;
  const out = path.join(OUT_DIR, `${id}.png`);
  if (fs.existsSync(out) && fs.lstatSync(out).isSymbolicLink()) throw new Error(`${out} é symlink`);
  execFileSync('magick', [rawPath(id, pick),
    '-fuzz', '6%', '-trim', '+repage', '-filter', 'Lanczos', '-resize', `${w - 8}x${h - 8}`,
    '-background', 'white', '-gravity', 'center', '-extent', `${w}x${h}`, '-type', 'TrueColor', '-depth', '8',
    '-fuzz', '9%', '-fill', PAPER, '-opaque', '#EAD3A8', '-write', 'mpr:printed',
    '-dither', 'None', '-colors', '63', '-type', 'TrueColor',
    '(', '-size', `${w}x${h}`, `xc:${PAPER}`, ')',
    '(', 'mpr:printed', '-separate', '-evaluate-sequence', 'min', '-level', '78%,96%', ')',
    '-composite', '-dither', 'None', '-colors', '64',
    '-define', 'png:exclude-chunks=date,time', '-strip', `PNG8:${out}`]);
  console.log(`cozido ${path.relative(root, out)} (${(fs.statSync(out).size / 1024).toFixed(0)} KB)`);
}

function cook() {
  fs.mkdirSync(OUT_DIR, { recursive: true });
  for (const id of ids) cookOne(id);
}

if (args[0] === 'gen') await gen();
else if (args[0] === 'cook') cook();
else if (args[0] === 'list') for (const id of ids) console.log(`${id}\t${PLATES[id].pick ?? '-'}\t${PLATES[id].subject.slice(0, 90)}`);
else if (args[0] === 'prompt') for (const id of ids) console.log(`${id}\n${promptOf(id)}\n`);
else if (process.argv[1] === fileURLToPath(import.meta.url))
  console.log('uso: node tools/lore_art/gen.mjs gen|cook|list|prompt [--only a,b] [--variants 2] [--more] [--max-cost 1] [--jobs 8]');
