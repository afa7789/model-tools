// CLI dos ícones de raça.
//
//   node scripts/race_icons/render.mjs                # as 14 raças → SVG + PNG + folha de contato + prompts
//   node scripts/race_icons/render.mjs --race human   # só uma raça
//   node scripts/race_icons/render.mjs --race _example
//   node scripts/race_icons/render.mjs --no-png       # só SVG (rápido)
//   node scripts/race_icons/render.mjs --check        # confere os SVGs no disco byte a byte; RACE_ICONS_OK ou exit 1
import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {Sheet, CANVAS, EMBLEM} from './engine.mjs';
import {RACES, DEMOS, byKey, promptFor, STYLE_NEGATIVE, STYLE_HEAD, STYLE_TAIL} from './registry.mjs';
import {GAME_URL} from '../../tools/game_root.mjs';

const ROOT = GAME_URL; // the game checkout (tools/game_root.mjs)
const OUT = new URL('artifacts/race-icons/', ROOT);
const SIZES = [512, 64];

const argv = process.argv.slice(2);
const flag = (name, def) => {
  const i = argv.indexOf(`--${name}`);
  if (i < 0) return def;
  const next = argv[i + 1];
  return next && !next.startsWith('--') ? next : true;
};
const has = (name) => argv.includes(`--${name}`);

const only = flag('race', null);
const noPng = has('no-png');
const check = has('check');
const targets = only ? [byKey(String(only))] : RACES;

if (targets.some((t) => !t)) {
  console.error(`raça desconhecida: ${only}`);
  process.exit(2);
}

fs.mkdirSync(new URL('svg/', OUT), {recursive: true});

const built = [];
const problems = [];

for (const race of targets) {
  const mod = await import(`./races/${race.key}.mjs`);
  if (typeof mod.draw !== 'function') throw new Error(`races/${race.key}.mjs não exporta draw(h)`);
  const sheet = new Sheet(race);
  mod.draw(sheet, sheet.rng);
  const svg = sheet.toSVG();
  const b = sheet.bounds();
  if (!b) throw new Error(`${race.key}: nada foi desenhado`);
  const oob = sheet.outOfBounds();
  if (oob) {
    problems.push(`${race.key}: FORA DA CAIXA bbox=[${b.minX.toFixed(0)},${b.minY.toFixed(0)} .. ${b.maxX.toFixed(0)},${b.maxY.toFixed(0)}] seguro=[${EMBLEM.minX},${EMBLEM.minY} .. ${EMBLEM.maxX},${EMBLEM.maxY}]`);
  }
  built.push({race, svg, bbox: b, oob});
}

if (check) {
  let bad = 0;
  for (const {race, svg} of built) {
    const file = new URL(`svg/${race.key}.svg`, OUT);
    const disk = fs.existsSync(file) ? fs.readFileSync(file, 'utf8') : null;
    if (disk !== svg) {
      console.error(`DIVERGE ${race.key}`);
      bad++;
    }
  }
  for (const p of problems) console.error(p);
  if (bad || problems.length) process.exit(1);
  console.log(`RACE_ICONS_OK races=${built.length}`);
  process.exit(0);
}

for (const {race, svg, bbox, oob} of built) {
  fs.writeFileSync(new URL(`svg/${race.key}.svg`, OUT), svg);
  const flagTxt = oob ? ' FORA-DA-CAIXA' : '';
  console.log(`SVG ${race.key.padEnd(10)} bbox=[${bbox.minX.toFixed(0)},${bbox.minY.toFixed(0)} .. ${bbox.maxX.toFixed(0)},${bbox.maxY.toFixed(0)}] ${bbox.w.toFixed(0)}x${bbox.h.toFixed(0)}${flagTxt}`);
}

if (!noPng) {
  fs.mkdirSync(new URL('png/', OUT), {recursive: true});
  for (const {race} of built) {
    const src = path.join(new URL('svg/', OUT).pathname, `${race.key}.svg`);
    for (const size of SIZES) {
      execFileSync('inkscape', ['--export-type=png', `--export-filename=${path.join(new URL('png/', OUT).pathname, `${race.key}-${size}.png`)}`, `--export-width=${size}`, src], {stdio: 'ignore'});
    }
  }
  console.log(`PNG ${built.length} × ${SIZES.join('/')}`);
}

if (!only) {
  const sheet = ['<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Ícones de raça — Castle Fight</title>',
    '<style>body{background:#121110;color:#e8d7ae;font:14px/1.4 Lato,sans-serif;margin:24px}',
    'h1{font-size:20px;letter-spacing:.1em;text-transform:uppercase}',
    'ul{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:18px;list-style:none;padding:0}',
    'li{background:#1c1a17;border:1px solid #33302a;padding:10px}',
    'img{width:100%;display:block}small{color:#b9a97e;display:block;margin-top:6px}',
    '.row{display:flex;gap:8px;align-items:flex-end;margin-top:6px}.row img{width:64px}</style></head><body>',
    '<h1>Castle Fight — 14 ícones de raça (dieselpunk)</h1><ul>'];
  for (const race of RACES) {
    sheet.push(`<li><img src="svg/${race.key}.svg" alt="${race.name}"><div class="row"><img src="png/${race.key}-64.png" alt="64px"></div>`
      + `<small>${race.name} — ${race.subject}</small>`
      + `<small>${race.tones.map((t) => `<span style="color:${t.hex}">■</span> ${t.hex} ${t.name}`).join(' · ')}</small></li>`);
  }
  sheet.push('</ul></body></html>');
  fs.writeFileSync(new URL('index.html', OUT), sheet.join('\n'));

  const md = ['# Ícones de raça — 14 prompts (dieselpunk "Século do Óleo")', '',
    'Estilo compartilhado (o "1 prompt" da família), aplicado a todos os 14:', '',
    `> ${STYLE_HEAD} ${STYLE_TAIL.replace('{TONES}', 'the three race inks')}`, '',
    `**Prompt negativo (todos):** ${STYLE_NEGATIVE}`, '',
    '---', ''];
  RACES.forEach((race, i) => {
    md.push(`## ${i + 1}. ${race.name} — ${race.archetype}`, '');
    md.push(`- **Objeto:** ${race.subject}`);
    md.push(`- **3 tons:** ${race.tones.map((t) => `\`${t.hex}\` ${t.name}`).join(' · ')}`);
    md.push(`- **Lore:** \`${race.doc}\``, '');
    md.push('```text');
    md.push(promptFor(race));
    md.push('```', '');
    md.push(`**Negative:** ${STYLE_NEGATIVE}`, '');
  });
  fs.writeFileSync(new URL('prompts.md', OUT), md.join('\n'));
  console.log(`HTML ${new URL('index.html', OUT).pathname}`);
  console.log(`MD   ${new URL('prompts.md', OUT).pathname}`);
}

if (problems.length) {
  console.error(problems.join('\n'));
  process.exit(1);
}
