// Folha de contato lado a lado do piloto v2. Colunas por id: ícone de raça (padrão) | v1 gerado | v2 bruto | v2 pós.
// Cada linha mostra o bloco a 128 px e o mesmo a 64 px. 12 linhas por coluna de folha, duas colunas.
// Uso: node tools/icon_art/contact_v2.mjs artifacts/icons-v2/round-1 [out.png]
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fromGame } from '../game_root.mjs';
const { abilitySpecs, allSpecs, relOf, root } = await fromGame('tools/icon_art/specs.mjs');
const { refPath } = await fromGame('tools/icon_art/prompt_v2.mjs');

const dir = path.resolve(process.argv[2]);
const out = path.resolve(process.argv[3] ?? `${dir}.png`);
// Folhas em .../history/ são histórico: nunca sobrescreve.
if (out.split(path.sep).includes('history') && fs.existsSync(out)) throw new Error(`recusa sobrescrever histórico: ${out}`);
const specs = new Map([...abilitySpecs(), ...allSpecs()].map((s) => [s.id, s])); // um ícone por skill: `skill.<rawcode>`
const ids = fs.readdirSync(path.join(dir, 'raw')).filter((f) => f.endsWith('.png')).map((f) => f.slice(0, -4)).sort();
const BGC = '#2a2a2a';
const FONT = '/System/Library/Fonts/Supplemental/Arial.ttf';
const LABELS = (process.env.CONTACT_LABELS ?? 'raça,v1,v2 cru,v2 pós').split(','); // folhas: CONTACT_LABELS='raça,atual,folha,folha pós'
const text = (t, w, h, pt) => ['(', '-size', `${w}x${h}`, `xc:${BGC}`, '-font', FONT, '-pointsize', pt, '-fill', '#e8d7ae', '-gravity', 'center', '-annotate', '+0+0', t, ')'];
const PX = [128, 64, 44]; // 44 = altura da célula do command card (HudLayout kContextCellH)
const header = () => ['(', ...text('', 150, 22, 12), ...PX.flatMap((px) => LABELS.flatMap((t) => text(px === 128 ? `${t} ${px}` : px === 64 ? t : t.replace('v2 ', ''), px + 4, 22, px === 128 ? 13 : 9))), '+append', '+repage', ')'];

const cell = (file, px) => ['(', file, '-background', '#121110', '-flatten', '-filter', 'Lanczos', '-resize', `${px}x${px}!`, '-bordercolor', BGC, '-border', '2', ')'];
function row(id) {
  const s = specs.get(id);
  // 1ª coluna: o ícone de raça (padrão) ou, com CONTACT_PREV=<dir>, o pós de uma rodada anterior (comparação A x B)
  const prevPost = process.env.CONTACT_PREV ? path.join(path.resolve(process.env.CONTACT_PREV), 'post', `${id}.png`) : null;
  const race = prevPost ? (fs.existsSync(prevPost) ? prevPost : 'xc:#121110[128x128]') : refPath(s.race ? s.key : 'mech');
  // "atual" = o PNG instalado; skill sem ícone próprio mostra o da FAMÍLIA (o que a HUD usa hoje); sem nenhum, vazio
  const png = (x) => path.join(root, 'assets', 'icons', 'png', x.cat, `${x.id.slice(x.cat.length + 1)}.png`);
  const old = [png(s), ...(s.family ? [png({ cat: 'skill', id: s.family })] : [])].find((f) => fs.existsSync(f)) ?? 'xc:#121110[128x128]';
  const files = [race, old, path.join(dir, 'raw', `${id}.png`), path.join(dir, 'post', `${id}.png`)];
  const block = (px) => ['(', ...files.flatMap((f) => cell(f, px)), '+append', '+repage', '-background', BGC, '-gravity', 'center', '-extent', `${4 * (px + 4)}x132`, ')'];
  return ['(', ...text(s.ability ? `${id}\n${s.name}` : id, 150, 132, 13), ...PX.flatMap(block), '+append', '+repage', ')'];
}
const groups = [];
for (let i = 0; i < ids.length; i += 13) groups.push(ids.slice(i, i + 13));
const args = groups.flatMap((g) => ['(', ...header(), ...g.flatMap(row), '-append', '+repage', ')']);
execFileSync('magick', [...args, '+append', '+repage', '-background', BGC, '-depth', '8', out], { maxBuffer: 1 << 26 });
console.log(`sheet ${out}: ${ids.length} ids (ordem:\n${ids.join(' ')})`);
