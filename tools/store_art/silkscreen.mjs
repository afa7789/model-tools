// Serigrafias da arte da loja (tasks/arte-loja.md): Calderra, a vertical capsule e a library capsule da Steam.
// Mesmo gateway, modelo e chave das pranchas da Library (tools/lore_art/gen.mjs: a chave NUNCA é impressa nem
// gravada); as thumbnails de raça entram só como referência de estilo (SÓ LEITURA). Arte em sangria total (sem
// a margem de livro das pranchas) e sem texto: a logo entra depois, no capsules.sh.
//   node tools/store_art/silkscreen.mjs <id>[,<id>...] [--max-cost 0.5]
//        -> artifacts/store-art/v2/raw/<id>.<n>.png + .txt; custo em artifacts/store-art/v2/raw/cost.tsv
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

import { ENDPOINT, INKS, MODEL, QUALITY, THUMBS, apiKey } from '../lore_art/gen.mjs';
import { GAME } from '../game_root.mjs';

const root = GAME; // the game checkout (tools/game_root.mjs)
const RAW = path.join(root, 'artifacts', 'store-art', 'v2', 'raw');
const COST = 0.0098; // estimativa por imagem (low) para o teto; o que vale é o `cost` do gateway
const args = process.argv.slice(2);
const opt = (name, dflt) => {
  const i = args.indexOf(`--${name}`);
  return i < 0 ? dflt : args[i + 1];
};

// O miolo do STYLE das pranchas, sem "livro" nem "paisagem": cada peça diz o formato dela.
const STYLE =
  'Store key art for a dieselpunk fantasy strategy game, silkscreen / stencil print in the EXACT rendering style of the attached ' +
  'placards (style only: same artist, same line weight, same simplicity; draw ONE new scene, never a diptych, do not copy their ' +
  'compositions). Only flat opaque inks, no gradients, no soft shading, no gloss, no 3D rendering. Thick wobbly hand-cut dark keylines ' +
  '(#171717), slight plate misregistration, chipped stencil edges, fine matte film grain. Big simple shapes readable as a silhouette even ' +
  'as a tiny thumbnail. Faces hidden or in shadow. Draw each faction only as described, never as generic soldiers, no helmets, no gas ' +
  'masks, no greatcoats. PG-12, playful but menacing, no gore. All designs original, resembling no existing game, film or franchise. ' +
  'The art fills the whole canvas edge to edge (full bleed). No text, no letters, no numbers, no logo, no border, no frame.';

const PIECES = {
  calderra: {
    refs: ['elemental', 'nightelf'],
    aspect: '16:9',
    inks: 'crude',
    subject:
      'Wide cross-section of a continent at night. A thin crust of land runs across the upper third: a few tiny squat stone bastions ' +
      'and small lattice well derricks along it. Beneath, filling the lower two thirds, one colossal giant of layered bedrock sleeps ' +
      'curled on his side, eyes closed, face calm and in shadow. From every derrick a thin thread of LIQUID blood-red Ichor runs down ' +
      'through the earth into his body like veins, and red pools well up at the wells. In the flat black sky above: ONE pale moon, and ' +
      'beside it only a faint broken ring of rubble where a second moon used to be. No people.',
  },
  vertical: {
    refs: ['elemental'],
    aspect: '3:4',
    inks: 'crude',
    subject:
      'Tall vertical cross-section, three stacked bands. TOP band: flat empty cream sky (room for a title), then one squat dark ' +
      'stone bastion fortress with round towers on a hill crest, a plain flag on it. MIDDLE band: a field of lattice well derricks and ' +
      'pipes, barrels catching LIQUID blood-red Ichor. BOTTOM band, underground in flat black earth: the curled sleeping giant of ' +
      'layered bedrock, eyes closed, red veins rising from his body up into every well. No people.',
  },
  library: {
    refs: ['pandaren'],
    aspect: '3:4',
    inks: 'crude',
    subject:
      'Night, flat black sky, ONE small pale moon. One tall narrow stone bastion tower rises from the bottom to near the top, a big ' +
      'red valve wheel on its battlements. A comic race up the wall: near the top a small lanky goblin with long pointed ears, round ' +
      'goggles and a top hat scrambles up a rope reaching for the valve; below him a hulking orc raider in a boiler-pot helmet hauls ' +
      'himself up a chain; a naga with a long coiled serpent tail and coral fins on her head winds up around the tower; at the bottom a ' +
      'big round panda brewmaster in a wide conical straw hat climbs a wooden ladder with a keg on his back. The TOP FIFTH of the image ' +
      'is empty flat black sky (room for a title).',
  },
};

function paletteOf(piece) {
  const [mass, second, accent] = INKS[piece.inks];
  return (
    `Palette ONLY: near-black #121110, ${mass}, ${second}, cream paper #E8D7AE for highlights and sky, and ${accent} as the single ` +
    'saturated accent. No other colours.'
  );
}

function referenceOf(piece) {
  const files = piece.refs.map((race) => path.join(THUMBS, `${race}.png`));
  const jpg = execFileSync('magick', [...files, '+append', '-quality', '88', 'jpg:-'], { maxBuffer: 8e6 });
  return `data:image/jpeg;base64,${jpg.toString('base64')}`;
}

async function genOne(id) {
  const piece = PIECES[id];
  const prompt = [STYLE, `Subject: ${piece.subject}`, paletteOf(piece)].join('\n\n');
  const body = JSON.stringify({ model: MODEL, quality: QUALITY, prompt, aspect_ratio: piece.aspect, resolution: '1K', n: 1,
    image_url: referenceOf(piece) });
  const headers = { Authorization: `Bearer ${apiKey()}`, 'Content-Type': 'application/json' };
  const res = await fetch(ENDPOINT, { method: 'POST', body, headers, signal: AbortSignal.timeout(280000) });
  const text = await res.text();
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${text.slice(0, 200)}`);
  const r = JSON.parse(text);
  const item = r.data?.[0];
  const img = item?.b64_json
    ? Buffer.from(item.b64_json, 'base64')
    : Buffer.from(await (await fetch(item.url, { signal: AbortSignal.timeout(120000) })).arrayBuffer());
  let n = 1;
  while (fs.existsSync(path.join(RAW, `${id}.${n}.png`))) n += 1;
  const out = path.join(RAW, `${id}.${n}.png`);
  fs.writeFileSync(out, img, { flag: 'wx' });
  fs.writeFileSync(out.replace(/\.png$/, '.txt'), `${prompt}\n[refs ${piece.refs.join(' + ')}; ${MODEL} ${QUALITY} ${piece.aspect}]\n`);
  const cost = Number(r.cost ?? COST);
  fs.appendFileSync(path.join(RAW, 'cost.tsv'), `${new Date().toISOString()}\t${id}.${n}\t${MODEL}-${QUALITY}\t${cost}\n`);
  console.log(`ok ${id}.${n} cost=${cost}`);
}

const ids = (args[0] ?? '').split(',').filter((id) => PIECES[id]);
if (!ids.length) {
  console.log(`uso: node tools/store_art/silkscreen.mjs <${Object.keys(PIECES).join('|')}>[,...] [--max-cost 0.5]`);
} else if (ids.length * COST > Number(opt('max-cost', 0.5))) {
  console.log(`PAROU antes de gastar: ${ids.length} imagens passam do teto`);
  process.exitCode = 1;
} else {
  fs.mkdirSync(RAW, { recursive: true });
  await Promise.all(ids.map((id) => genOne(id).catch((e) => console.log(`ERRO ${id}: ${e.message}`))));
}
