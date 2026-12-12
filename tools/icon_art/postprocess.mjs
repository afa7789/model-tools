// Pós-processo determinístico (sem API) que empurra o raster da IA para o visual do motor de ícones de raça
// (scripts/race_icons/engine.mjs): quantiza na paleta da raça, engrossa/irregulariza a tinta escura, desloca as
// chapas de cor (desregistro + impressão dupla fantasma) e multiplica grão. Só ImageMagick (já usado pelo gerador).
// Mesma entrada + mesmo id => mesmos bytes (as sementes vêm do sha do id).
import { execFileSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const BG = '#121110';
const INK = '#171717';
const PAPER = '#E8D7AE';
const magick = (...a) => execFileSync('magick', a.map(String), { stdio: 'pipe' });
const seedOf = (id) => parseInt(crypto.createHash('sha1').update(id).digest('hex').slice(0, 8), 16);

// offsets pseudo-aleatórios determinísticos em [-amp, amp]
function offsets(id, n, amp) {
  let s = seedOf(`${id}/plates`);
  const next = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return (s / 4294967296) * 2 - 1; };
  return Array.from({ length: n }, () => [Math.round(next() * amp), Math.round(next() * amp)]);
}

const roll = (dx, dy) => ['-roll', `${dx >= 0 ? '+' : ''}${dx}${dy >= 0 ? '+' : ''}${dy}`];

/** Máscara (branco = pixel dessa cor) do raster já quantizado. */
function colorMask(q, hex, out) {
  magick(q, '-fuzz', '1%', '-fill', 'white', '-opaque', hex, '-fill', 'black', '+opaque', 'white', '-colorspace', 'gray', '-threshold', '50%', out);
}

/** Camada de tinta sólida recortada pela máscara, deslocada; opacidade `op`. */
function plate(mask, hex, dx, dy, op, out, size) {
  magick('(', '-size', `${size}x${size}`, `xc:${hex}`, ')', '(', mask, ...roll(dx, dy), ')', '-alpha', 'off', '-compose', 'CopyOpacity', '-composite', '-channel', 'A', '-evaluate', 'multiply', op, '+channel', out);
}

/**
 * @param {string} src   PNG da IA (512 px)
 * @param {string} dest  PNG pós-processado
 * @param {{id:string, inks:[string,string][]}} spec
 * @param {{thinOpen:number, thicken:number, grow:number, halo:number}} [stroke]  raios a 512 px (padrão = STROKE_V2)
 */
// Traço: `thinOpen` = o que é mais fino que isto é engrossado; `thicken` = quanto; `grow` = engorda geral do traço preto;
// `halo` = chave creme em volta das massas escuras. STROKE_V2 é o da arte instalada (halo de 8 px a 512 = 1 px a 64 px).
// STROKE_BOLD (`sheet --bold`) é ~1,5x mais grosso; num proxy sobre 105 ícones instalados o portão de traço foi de 33 para
// 39 aprovados só, então fica opcional até haver arte nova para medir (reports/icon-subject-audit-2026-11-18.md).
export const STROKE_V2 = { thinOpen: 8, thicken: 6, grow: 1.8, halo: 8 };
export const STROKE_BOLD = { thinOpen: 12, thicken: 9, grow: 3, halo: 14 };

export function postprocess(src, dest, spec, stroke = STROKE_V2) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'iconpost-'));
  const f = (n) => path.join(tmp, n);
  try {
    const size = 512;
    // tintas quase pretas (ex.: Fuligem do Orc) não se separam do fundo na quantização: viram a "massa escura",
    // desenhada com a própria cor e SEMPRE com chave creme por baixo (o `cut` do motor), como em `Sheet.poly`
    const isDark = (hex) => Math.max(...[1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16))) <= 0x30;
    const darkInk = spec.inks.map(([hex]) => hex).find(isDark) ?? INK;
    const plates = [...spec.inks.map(([hex]) => hex).filter((h) => !isDark(h)), PAPER];
    const sub = (a, b, out) => magick(a, b, '-compose', 'MinusSrc', '-composite', out);
    const rough = (m, out, grow, seed) => magick(m, ...(grow ? ['-morphology', 'Dilate', `Disk:${grow}`] : []), '-seed', seed, '-spread', 3, '-blur', '0x1.6', '-threshold', '50%', out);
    // 1. quantiza: borra o grão e remapeia para as tintas + o escuro (fundo/contorno/massa escura = mesma classe)
    magick(...[...plates, BG].map((h) => `xc:${h}`), '+append', f('pal.png'));
    magick(src, '-resize', `${size}x${size}!`, '-blur', '0x1.2', '-dither', 'None', '-remap', f('pal.png'), f('q.png'));
    // 2. separa o escuro: fundo externo (preenchimento por inundação a partir do canto) / massas (abertura morfológica) / traços
    colorMask(f('q.png'), BG, f('dark0.png'));
    magick(f('dark0.png'), '-fill', '#808080', '-draw', 'color 0,0 floodfill', '-fill', 'white', '-opaque', '#808080', '-fill', 'black', '+opaque', 'white', f('ext.png'));
    sub(f('dark0.png'), f('ext.png'), f('int.png'));
    magick(f('int.png'), '-morphology', 'Open', 'Disk:7', f('mass0.png'));
    sub(f('int.png'), f('mass0.png'), f('lines0.png'));
    colorMask(f('q.png'), PAPER, f('cream.png'));
    // traços engrossados e irregulares, sem nunca comer o creme (a chave creme não afina)
    // portão de traço mínimo: o que é mais fino que ~2% da largura (Open Disk:8 a 512 px, ~3% da largura) é engrossado, não apagado
    magick(f('lines0.png'), '-morphology', 'Open', `Disk:${stroke.thinOpen}`, f('open5.png'));
    sub(f('lines0.png'), f('open5.png'), f('thin.png'));
    magick(f('thin.png'), '-morphology', 'Dilate', `Disk:${stroke.thicken}`, f('thick.png'));
    magick(f('lines0.png'), f('thick.png'), '-compose', 'Lighten', '-composite', f('lines0b.png'));
    rough(f('lines0b.png'), f('lines1.png'), stroke.grow, seedOf(`${spec.id}/ink`) % 99999);
    // chave creme fina também engrossa, mas só para o lado escuro (nunca come uma chapa de cor)
    magick(f('cream.png'), '-morphology', 'Open', `Disk:${stroke.thinOpen}`, f('copen.png'));
    sub(f('cream.png'), f('copen.png'), f('cthin.png'));
    magick(f('cthin.png'), '-morphology', 'Dilate', `Disk:${stroke.thicken}`, f('dark0.png'), '-compose', 'Multiply', '-composite', f('cthick.png'));
    sub(f('lines1.png'), f('cream.png'), f('lines.png'));
    // massa escura: borda irregular + halo creme 8 px (chave) por cima das chapas vizinhas
    rough(f('mass0.png'), f('mass.png'), 0, seedOf(`${spec.id}/mass`) % 99999);
    magick(f('mass.png'), '-morphology', 'Dilate', `Disk:${stroke.halo}`, '-seed', 7, '-spread', 3, '-blur', '0x1.2', '-threshold', '50%', f('halo0.png'));
    magick(f('halo0.png'), f('cthick.png'), '-compose', 'Lighten', '-composite', f('halo.png'));
    // 3. chapas: cada tinta sai de uma máscara própria, deslocada (desregistro ±4 px a 512) + fantasma a 40%
    const off = offsets(spec.id, plates.length + 2, 4);
    const layers = [];
    plates.forEach((hex, i) => {
      const mask = f(`m${i}.png`);
      colorMask(f('q.png'), hex, mask);
      plate(mask, hex, off[i][0] * 1.8, off[i][1] * 1.8, 0.4, f(`g${i}.png`), size);
      plate(mask, hex, off[i][0], off[i][1], 0.94, f(`p${i}.png`), size);
      layers.push(f(`g${i}.png`), f(`p${i}.png`));
    });
    const n = plates.length;
    plate(f('halo.png'), PAPER, off[n][0], off[n][1], 1, f('halo-l.png'), size);
    plate(f('mass.png'), darkInk, off[n][0] / 2, off[n][1] / 2, 1, f('mass-l.png'), size);
    plate(f('lines.png'), INK, off[n + 1][0] / 2, off[n + 1][1] / 2, 1, f('ink.png'), size);
    // 4. monta: fundo → chapas (fantasma antes) → halo creme → massa escura → traço preto re-traçado; depois grão multiplicado
    magick('-size', `${size}x${size}`, `xc:${BG}`, ...[...layers, f('halo-l.png'), f('mass-l.png'), f('ink.png')].flatMap((l) => [l, '-compose', 'Over', '-composite']), f('flat.png'));
    magick('-size', `${size}x${size}`, 'xc:gray50', '-seed', seedOf(`${spec.id}/grain`) % 99999, '+noise', 'Random', '-colorspace', 'gray', '-blur', '0x0.7', '-auto-level', '-evaluate', 'multiply', 0.12, '-evaluate', 'add', '88%', f('grain.png'));
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    magick(f('flat.png'), f('grain.png'), '-compose', 'Multiply', '-composite', '-strip', dest);
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
}

if (process.argv[1] === new URL(import.meta.url).pathname) {
  // uso: node postprocess.mjs <src.png> <dest.png> <id> <#ink0,#ink1,#ink2>
  const [src, dest, id, inks] = process.argv.slice(2);
  postprocess(src, dest, { id, inks: inks.split(',').map((h) => [h]) });
}
