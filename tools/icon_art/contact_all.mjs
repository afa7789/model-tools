// Folha de contato compacta de UMA rodada de folhas: todos os ícones pós-processados, na ordem dos manifestos
// (<dir>/sheets/*.json), uma faixa por grupo, a 64 px e a 44 px (os tamanhos da HUD).
// Uso: node tools/icon_art/contact_all.mjs <dir da rodada> <saída.png>     (não sobrescreve arquivo existente)
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const dir = path.resolve(process.argv[2]);
const out = path.resolve(process.argv[3]);
if (fs.existsSync(out)) throw new Error(`recusa sobrescrever: ${out}`);
const BGC = '#2a2a2a';
const FONT = '/System/Library/Fonts/Supplemental/Arial.ttf';
const COLS = 20;
const groups = new Map();
for (const f of fs.readdirSync(path.join(dir, 'sheets')).filter((x) => x.endsWith('.json')).sort()) {
  const m = JSON.parse(fs.readFileSync(path.join(dir, 'sheets', f), 'utf8'));
  const ids = m.cells.map((c) => c.id).filter((id) => fs.existsSync(path.join(dir, 'post', `${id}.png`)));
  groups.set(m.group, [...(groups.get(m.group) ?? []), ...ids]);
}
const tmp = fs.mkdtempSync(path.join(path.dirname(out), '.contact-'));
const strips = [];
let n = 0;
for (const [g, ids] of groups) {
  if (!ids.length) continue; // folha com manifesto e sem pós (recorte pendente)
  n += ids.length;
  const strip = path.join(tmp, `${strips.length}.png`);
  const rows = [];
  for (let i = 0; i < ids.length; i += COLS) rows.push(ids.slice(i, i + COLS));
  const block = (px) => rows.flatMap((r) => ['(', ...r.flatMap((id) => ['(', path.join(dir, 'post', `${id}.png`), '-filter', 'Lanczos', '-resize', `${px}x${px}!`, '-bordercolor', BGC, '-border', '2', ')']), '+append', '+repage', ')']);
  execFileSync('magick', ['(', '-size', `${COLS * 68}x20`, `xc:${BGC}`, '-font', FONT, '-pointsize', '13', '-fill', '#e8d7ae', '-gravity', 'west', '-annotate', '+4+0', `${g} (${ids.length})`, ')',
    '(', '(', ...block(64), '-background', BGC, '-append', '+repage', ')', '(', ...block(44), '-background', BGC, '-append', '+repage', ')', '-background', BGC, '-gravity', 'north', '+append', '+repage', ')',
    '-background', BGC, '-gravity', 'west', '-append', '+repage', '-depth', '8', strip], { maxBuffer: 1 << 26 });
  strips.push(strip);
}
execFileSync('magick', [...strips, '-background', BGC, '-gravity', 'west', '-append', '+repage', '-depth', '8', out]);
fs.rmSync(tmp, { recursive: true, force: true });
console.log(`contact ${out}: ${n} ícones em ${groups.size} grupos`);
