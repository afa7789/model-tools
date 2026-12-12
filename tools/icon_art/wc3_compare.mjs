// Comparação LOCAL dos ícones genéricos com os do WC3. As imagens do WC3 (arte da Blizzard) ficam só em
// artifacts/icons-wc3-compare/wc3/ (fora do git, via .git/info/exclude) e NUNCA entram em commit nem em assets/.
// Entrada: artifacts/icons-wc3-compare/mapping.tsv (id → BTN do WC3 → família de acento), só texto.
// Uso:
//   node tools/icon_art/wc3_compare.mjs hues                 # matiz dominante de cada ícone WC3 (stdout TSV: id, btn, hue°, share)
//   node tools/icon_art/wc3_compare.mjs sheet [out.png]      # folha WC3 | v2 atual, 64 px, com rótulos (contém arte WC3: não commitar)
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fromGame } from '../game_root.mjs';
const { root } = await fromGame('tools/icon_art/specs.mjs');

const dir = path.join(root, 'artifacts', 'icons-wc3-compare');
const rows = fs.readFileSync(path.join(dir, 'mapping.tsv'), 'utf8').trim().split('\n').slice(1).map((l) => {
  const [id, btn, source, mapBtn, family] = l.split('\t');
  return { id, btn, source, mapBtn, family };
});
const wc3 = (r) => path.join(dir, 'wc3', `${r.btn}.png`);
const ours = (r) => path.join(root, 'assets', 'icons', 'png', `${r.id.split('.')[0]}`, `${r.id.slice(r.id.indexOf('.') + 1)}.png`);

// matiz dominante: histograma de 36 faixas ponderado por saturação*valor (ignora cinzas e escuros)
function dominantHue(file) {
  const buf = execFileSync('magick', [file, '-background', '#121110', '-flatten', '-resize', '64x64!', '-crop', '48x48+8+8', '+repage', '-depth', '8', 'rgb:-'], { maxBuffer: 1 << 22 });
  const bins = new Float64Array(36);
  let total = 0;
  for (let i = 0; i < buf.length; i += 3) {
    const [r, g, b] = [buf[i] / 255, buf[i + 1] / 255, buf[i + 2] / 255];
    const mx = Math.max(r, g, b); const d = mx - Math.min(r, g, b);
    if (mx < 0.25 || d / mx < 0.25) continue;
    let h = 0;
    if (mx === r) h = ((g - b) / d + 6) % 6; else if (mx === g) h = (b - r) / d + 2; else h = (r - g) / d + 4;
    const w = (d / mx) * mx;
    bins[Math.floor((h * 60) / 10) % 36] += w; total += w;
  }
  if (total === 0) return { hue: -1, share: 0 };
  const best = bins.reduce((bi, v, i, a) => (v > a[bi] ? i : bi), 0);
  return { hue: best * 10 + 5, share: bins[best] / total };
}

function sheet(out) {
  const BGC = '#2a2a2a'; const FONT = '/System/Library/Fonts/Supplemental/Arial.ttf';
  const text = (t, w, h, pt) => ['(', '-size', `${w}x${h}`, `xc:${BGC}`, '-font', FONT, '-pointsize', pt, '-fill', '#e8d7ae', '-gravity', 'West', '-annotate', '+4+0', t, ')'];
  const cell = (f) => ['(', f, '-background', '#121110', '-flatten', '-filter', 'Lanczos', '-resize', '64x64!', '-bordercolor', BGC, '-border', '2', ')'];
  const row = (r) => ['(', ...text(r.id, 150, 68, 12), ...cell(wc3(r)), ...cell(ours(r)), '+append', '+repage', ')'];
  const per = 29; const blocks = [];
  for (let i = 0; i < rows.length; i += per) {
    const head = ['(', ...text('id', 150, 20, 11), ...text('WC3', 68, 20, 11), ...text('v2', 68, 20, 11), '+append', '+repage', ')'];
    blocks.push('(', ...head, ...rows.slice(i, i + per).flatMap(row), '-append', '+repage', ')');
  }
  execFileSync('magick', [...blocks, '+append', '+repage', '-background', BGC, out], { maxBuffer: 1 << 26 });
}

// Folha do piloto de acento: "WC3 | v2 atual | v2 com acento" a 128/64/44 px, 12 linhas por coluna. Com --no-wc3 sai só
// "v2 atual | v2 com acento" (sem arte da Blizzard: é essa a que pode ir para o git).
function pilot(accentDir, out, withWc3) {
  const BGC = '#2a2a2a'; const FONT = '/System/Library/Fonts/Supplemental/Arial.ttf';
  const byId = new Map(rows.map((r) => [r.id, r]));
  const ids = fs.readdirSync(path.join(accentDir, 'post')).filter((f) => f.endsWith('.png')).map((f) => f.slice(0, -4)).sort();
  const labels = withWc3 ? ['WC3', 'v2 atual', 'v2 acento'] : ['v2 atual', 'v2 acento'];
  const text = (t, w, h, pt) => ['(', '-size', `${w}x${h}`, `xc:${BGC}`, '-font', FONT, '-pointsize', pt, '-fill', '#e8d7ae', '-gravity', 'West', '-annotate', '+4+0', t, ')'];
  const cell = (f, px) => ['(', f, '-background', '#121110', '-flatten', '-filter', 'Lanczos', '-resize', `${px}x${px}!`, '-bordercolor', BGC, '-border', '2', ')'];
  const PX = [128, 64, 44];
  const files = (id) => [...(withWc3 ? [wc3(byId.get(id))] : []), ours(byId.get(id)), path.join(accentDir, 'post', `${id}.png`)];
  const header = ['(', ...text('', 150, 22, 12), ...PX.flatMap((px) => labels.flatMap((t) => text(`${t} ${px}`, px + 4, 22, px === 128 ? 12 : 8))), '+append', '+repage', ')'];
  const row = (id) => ['(', ...text(id, 150, 132, 12), ...PX.flatMap((px) => ['(', ...files(id).flatMap((f) => cell(f, px)), '+append', '+repage', '-background', BGC, '-gravity', 'center', '-extent', `${labels.length * (px + 4)}x132`, ')']), '+append', '+repage', ')'];
  const cols = [];
  for (let i = 0; i < ids.length; i += 12) cols.push('(', ...header, ...ids.slice(i, i + 12).flatMap(row), '-append', '+repage', ')');
  execFileSync('magick', [...cols, '+append', '+repage', '-background', BGC, out], { maxBuffer: 1 << 26 });
}

const cmd = process.argv[2];
if (cmd === 'hues') {
  for (const r of rows) { const h = dominantHue(wc3(r)); console.log([r.id, r.btn, h.hue, h.share.toFixed(2)].join('\t')); }
} else if (cmd === 'sheet') {
  const out = path.resolve(process.argv[3] ?? path.join(dir, 'wc3-compare.png'));
  sheet(out); console.log(`sheet ${out}: ${rows.length} ids`);
} else if (cmd === 'pilot') {
  const [accentDir, out] = [path.resolve(process.argv[3]), path.resolve(process.argv[4])];
  const noWc3 = process.argv.includes('--no-wc3');
  if (!noWc3 && !path.basename(out).startsWith('wc3-')) throw new Error('folha com arte WC3 tem de se chamar wc3-*.png (untracked)');
  if (out.split(path.sep).includes('history') && fs.existsSync(out)) throw new Error(`recusa sobrescrever histórico: ${out}`);
  pilot(accentDir, out, !noWc3); console.log(`pilot ${out}`);
} else { console.error('uso: wc3_compare.mjs hues | sheet [out.png] | pilot <dir-acento> <out.png> [--no-wc3]'); process.exit(1); }
