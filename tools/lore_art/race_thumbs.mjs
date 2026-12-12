// Cartazes de raça (assets/ui/race, 600x800, 64 cores): troca SÓ os personagens para baterem com os nossos modelos,
// mantendo cenário, enquadramento, paleta e traço (usuário 2026-12-10: "em geral tá certo os thumbs, mas os
// personagens deles não"). O cartaz atual entra como referência; o texto pede a mesma imagem com outra figura.
// Gateway ppq ($CF_IMAGE_MODEL / $CF_IMAGE_QUALITY, padrão gpt-image-2.5-sunburst low). Chave nunca impressa.
//   node tools/lore_art/race_thumbs.mjs gen [--only orc,naga] [--variants 2]
//        -> artifacts/lore-art/thumbs/<raça>.<n>.png (nunca sobrescreve; numera depois do último)
//   node tools/lore_art/race_thumbs.mjs cook <raça>.<n> [...]  -> assets/ui/race/<raça>.png (600x800, 64 cores)
// O original fica no git (503df4e4) e em ../castle_fight-lembrancas/race-thumbs-v1.
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { GAME } from '../game_root.mjs';

const root = GAME; // the game checkout (tools/game_root.mjs)
const THUMBS = path.join(root, 'assets', 'ui', 'race');
const OUT = path.join(root, 'artifacts', 'lore-art', 'thumbs');
const ENDPOINT = 'https://api.ppq.ai/v1/images/generations';
const MODEL = process.env.CF_IMAGE_MODEL || 'gpt-image-2.5-sunburst';
const QUALITY = process.env.CF_IMAGE_QUALITY || 'low';
const args = process.argv.slice(2);
const opt = (name, dflt) => {
  const i = args.indexOf(`--${name}`);
  return i < 0 ? dflt : (args[i + 1] ?? dflt);
};

// Quem entra no lugar dos personagens de hoje, descrito pelos modelos da raça
// (artifacts/review/lore-models/<raça>-unidades.jpg). Só humanos podem ter cara de 1ª Guerra.
const CHARACTERS = {
  chaos:
    'the big gas-masked soldier becomes one SMALLER satyr, a company operator of the Furnace Company, about two thirds of the old figure size, hunched over the same valve: a plain black work jumpsuit buttoned to the neck with one grey belt and a wrench hanging from it, no coat, no straps; head covered by a BONE-WHITE goat-skull mask (white like porcelain, the brightest shape in the picture) with two round dark goggle lenses and two SHORT curved horns, no face visible; his legs and feet hidden behind the barrels; one small grey case with red vials set on the barrel beside him. No helmet, no gas mask, no long coat, no plate armour, no bare muscles.',
  desert:
    'the three robed riders on horses become two gnolls and one ogre walking on foot in single file: lanky, skinny and hunched, thin wiry limbs, long narrow hyena heads with pointed ears and long snouts, ragged hide straps, a big pack on each back; the two gnolls must NOT be twins: the first walks forward holding his crossbow low, the second is shorter, turns his head to look back over his shoulder at the viewer and rests his crossbow on his shoulder; the LAST figure of the file is not a gnoll but one big hulking ogre with a heavy club, twice their bulk, his whole face a solid black void in shadow under a hide hood, no eyes, no nose, no mouth, leading one spiked boar on a rope. The gnolls are scrawny scavengers, NOT muscular, NOT bulky; only the ogre is big. Draw them exactly like the old riders: big flat stencil shapes in two or three tones, simple bold silhouettes, no fine hatching, no fur strokes, no small rendered detail, eyes not drawn. No horses, no rifles, no robes, no turbans.',
  elf:
    'the hooded figure with goggles becomes one academy wizard in a long pale coat with a tall stiff collar and a blue hem, the whole head sealed inside a tall faceted blue crystal dome with the face dark inside it, holding the same brass instrument. No hood, no goggles.',
  naga:
    'the two divers in brass helmets become two nagas: human upper body in verdigris scale armour with a finned crest on the head, face in shadow, and a long ringed serpent tail instead of legs, coiled around the valve pipe, both turning the same wheel. No diving helmets, no diving suits, no legs.',
  orc:
    'the figure in the closed bucket helm becomes one hulking green-skinned orc grunt in a horned iron helmet with bare muscular green arms, his whole face a solid black void under the helmet, no jaw, no mouth, no tusks visible, holding the same torch and hammer. No closed knight helm, no gas mask.',
  pandaren:
    'the pink-armoured soldier becomes one big round panda brewmaster under a wide conical straw hat, his whole face solid black in the shadow of the brim, a keg strapped on his back, a cloth apron; the merchant at the stall is also a panda in a conical straw hat. No steel helmet, no armour, no swords.',
  undead:
    'the clerk in the steel helmet becomes one tall pale undead noble in a long dark coat with a high collar, his whole face a solid black void in the shadow of a hood or high collar, no eyes, no nose, no mouth, reading the same ledger; the queue of skeletons in gas masks becomes a queue of shambling zombies with burlap sack hoods over their heads and bare skeletons. No steel helmets, no gas masks.',
};

const prompt = (race) =>
  'Edit the attached poster. Keep EVERYTHING else identical: the same composition and framing, the same background, smoke, ' +
  'derricks, buildings and props, the same colours, the same flat silkscreen inks, thick dark keylines and paper grain, ' +
  `the same portrait 3:4 format. Change ONLY the characters: ${CHARACTERS[race]} ` +
  'The new characters take exactly the place, size and pose of the old ones. No text, no letters, no numbers.';

function apiKey() {
  if (process.env.PPQ_API_KEY) return process.env.PPQ_API_KEY;
  const cfg = path.join(os.homedir(), '.config', 'opencode', 'opencode.json');
  return JSON.parse(fs.readFileSync(cfg, 'utf8')).provider.ppq.options.apiKey;
}

async function genOne(race, n) {
  const ref = `data:image/png;base64,${fs.readFileSync(path.join(THUMBS, `${race}.png`)).toString('base64')}`;
  const body = JSON.stringify({ model: MODEL, quality: QUALITY, prompt: prompt(race), aspect_ratio: '3:4', resolution: '1K', n: 1, image_url: ref });
  const headers = { Authorization: `Bearer ${apiKey()}`, 'Content-Type': 'application/json' };
  const res = await fetch(ENDPOINT, { method: 'POST', body, headers, signal: AbortSignal.timeout(280000) });
  const text = await res.text();
  if (!res.ok) throw new Error(`${race}.${n}: HTTP ${res.status}: ${text.slice(0, 200)}`);
  const item = JSON.parse(text).data?.[0];
  const img = item?.b64_json ? Buffer.from(item.b64_json, 'base64') : Buffer.from(await (await fetch(item.url)).arrayBuffer());
  fs.writeFileSync(path.join(OUT, `${race}.${n}.png`), img, { flag: 'wx' });
  fs.writeFileSync(path.join(OUT, `${race}.${n}.txt`), `${prompt(race)}\n`);
  console.log(`ok   ${race}.${n}  cost=${JSON.parse(text).cost ?? '?'}`);
}

function nextFree(race) {
  let n = 1;
  while (fs.existsSync(path.join(OUT, `${race}.${n}.png`))) n += 1;
  return n;
}

async function gen() {
  fs.mkdirSync(OUT, { recursive: true });
  const races = opt('only', Object.keys(CHARACTERS).join(',')).split(',');
  const count = Number(opt('variants', 2));
  const jobs = races.flatMap((race) => Array.from({ length: count }, (_, i) => [race, nextFree(race) + i]));
  const results = await Promise.allSettled(jobs.map(([race, n]) => genOne(race, n)));
  for (const r of results) if (r.status === 'rejected') console.error(`FALHA ${r.reason.message}`);
}

// Mesmo formato do cartaz original: 600x800 recortado ao centro, PNG de 64 cores.
function cook(picks) {
  for (const pick of picks) {
    const race = pick.split('.')[0];
    const src = path.join(OUT, `${pick}.png`);
    const dst = path.join(THUMBS, `${race}.png`);
    execFileSync('magick', [src, '-resize', '600x800^', '-gravity', 'center', '-extent', '600x800', '-colors', '64', `PNG8:${dst}`]);
    console.log(`cozido ${dst}`);
  }
}

const cmd = args[0];
if (cmd === 'gen') await gen();
else if (cmd === 'cook') cook(args.slice(1));
else console.log('uso: race_thumbs.mjs gen [--only a,b] [--variants 2] | cook <raça>.<n> ...');
