// Quadro de paletas das 14 raças — uma linha por raça, para comparar as cores lado a lado.
//
//   node scripts/race_icons/palette_board.mjs
//
// Gera `artifacts/race-icons/palette-board.svg` (+ PNG 512) direto do registry e imprime
// um relatório de colisão: pares de raça cujo sub-acento (tom 1) ou destaque (tom 2)
// ficam a menos de 14° de matiz OU a menos de ΔV 0.12 com matiz próximo.
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {RACES} from './registry.mjs';
import {GAME_URL} from '../../tools/game_root.mjs';

const OUT = new URL('artifacts/race-icons/', GAME_URL);

const hex2rgb = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255);
const rgb2hsv = ([r, g, b]) => {
  const max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min;
  let h = 0;
  if (d) {
    if (max === r) h = ((g - b) / d) % 6;
    else if (max === g) h = (b - r) / d + 2;
    else h = (r - g) / d + 4;
    h *= 60;
    if (h < 0) h += 360;
  }
  return [h, max ? d / max : 0, max];
};
const hsv = (hex) => rgb2hsv(hex2rgb(hex));

// ---- quadro SVG ----------------------------------------------------------

const light = process.argv.includes('--light');
const BG = light ? '#F2EFE6' : '#121110';
const FG = light ? '#171717' : '#E8D7AE';
const FG2 = light ? '#6B6255' : '#8C8378';

const W = 1630, ROW = 96, TOP = 88, PAD = 28;
const H = TOP + RACES.length * ROW + PAD;
const cols = [
  {x: 470, label: 'TOM 0 · massa dominante'},
  {x: 730, label: 'TOM 1 · sub-acento'},
  {x: 990, label: 'TOM 2 · destaque'},
  {x: 1250, label: 'TOM 3 · extra (elemental)'},
];
const out = [
  `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">`,
  `<rect width="${W}" height="${H}" fill="${BG}"/>`,
  `<text x="${PAD}" y="52" style="font-family:sans-serif;font-size:30px;font-weight:700" fill="${FG}">Castle Fight — paletas por raça (1 linha = 1 raça)</text>`,
];
for (const c of cols) {
  out.push(`<text x="${c.x}" y="${TOP - 18}" style="font-family:sans-serif;font-size:18px" fill="${FG2}">${c.label}</text>`);
}
RACES.forEach((race, i) => {
  const y = TOP + i * ROW;
  out.push(`<text x="${PAD}" y="${y + 44}" style="font-family:sans-serif;font-size:26px;font-weight:700" fill="${FG}">${race.name}</text>`);
  out.push(`<text x="${PAD}" y="${y + 70}" style="font-family:sans-serif;font-size:16px" fill="${FG2}">${race.archetype}</text>`);
  race.tones.forEach((t, j) => {
    const x = cols[j].x;
    out.push(`<rect x="${x}" y="${y + 12}" width="228" height="52" rx="8" fill="${t.hex}" stroke="${light ? '#C9C2B2' : '#0A0908'}" stroke-width="2"/>`);
    out.push(`<text x="${x + 8}" y="${y + 86}" style="font-family:sans-serif;font-size:15px" fill="${FG2}">${t.hex} ${t.name}</text>`);
  });
});
out.push('</svg>', '');
fs.mkdirSync(OUT, {recursive: true});
const tag = light ? 'palette-board-light' : 'palette-board-dark';
fs.writeFileSync(new URL(`${tag}.svg`, OUT), out.join('\n'));
execFileSync('inkscape', ['--export-type=png', `--export-filename=${new URL(`${tag}.png`, OUT).pathname}`, '--export-width=1630', new URL(`${tag}.svg`, OUT).pathname], {stdio: 'ignore'});
console.log(`BOARD ${new URL(`${tag}.png`, OUT).pathname}`);

// ---- relatório de colisão (sub-acento e destaque) ------------------------

const angDist = (a, b) => Math.min(Math.abs(a - b), 360 - Math.abs(a - b));
for (const [idx, label] of [[1, 'SUB-ACENTO (tom 1)'], [2, 'DESTAQUE (tom 2)']]) {
  console.log(`\n== ${label} ==`);
  const seen = [];
  let collisions = 0;
  for (const r of RACES) {
    const [h, s, v] = hsv(r.tones[idx].hex);
    let flagged = false;
    for (const o of seen) {
      const dH = angDist(h, o.h);
      if (dH < 14 || (dH < 30 && Math.abs(v - o.v) < 0.12)) {
        console.log(`COLISÃO ${r.name} ${r.tones[idx].hex} (H${h.toFixed(0)} V${v.toFixed(2)}) ~ ${o.name} ${o.hex} (H${o.h.toFixed(0)} V${o.v.toFixed(2)}) ΔH=${dH.toFixed(0)}°`);
        collisions++;
        flagged = true;
      }
    }
    if (!flagged) console.log(`ok       ${r.name.padEnd(18)} ${r.tones[idx].hex} H${String(h.toFixed(0)).padStart(3)}° S${s.toFixed(2)} V${v.toFixed(2)}`);
    seen.push({name: r.name, hex: r.tones[idx].hex, h, s, v});
  }
  console.log(`→ ${collisions} colisão(ões) em ${label}`);
}
