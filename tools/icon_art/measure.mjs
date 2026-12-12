// Mede o "quanto detalhe fino" de um conjunto de PNG, para comparar com os ícones de raça (padrão visual).
// Uso: node tools/icon_art/measure.mjs [--size 128] <rótulo>=<png,png,...|glob-dir> ...
//   ex.: node tools/icon_art/measure.mjs race=artifacts/race-icons/png/orc-512.png,... old=assets/icons/png/unit
// Métricas (todas em NxN após resize + desfoque 0.8 px, para o grão não contar como detalhe):
//   cores     bins de 16 níveis/canal com >= 0.5% dos pixels (quantas tintas distintas existem)
//   bordas%   pixels com gradiente de Sobel > 0.12 (densidade de borda por área)
//   hf        energia do laplaciano (média de |L|), proxy de alta frequência
//   traço%    mediana (em % da largura) das corridas horizontais curtas entre bordas: largura típica de traço/forma fina
//   fino%     fração das corridas entre bordas menores que 3% da largura (elementos que somem a 64 px)
// Só builtins do Node + ImageMagick (já usado pelo gerador).
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const si = args.indexOf('--size');
const N = si < 0 ? 128 : Number(args[si + 1]);
const groups = args.filter((a, i) => a.includes('=') && args[i - 1] !== '--size');

const raw = (f, cs) => execFileSync('magick', [f, '-background', '#121110', '-flatten', '-resize', `${N}x${N}!`, '-blur', '0x0.8', '-colorspace', cs, '-depth', '8', `${cs === 'gray' ? 'gray' : 'rgb'}:-`], { maxBuffer: 1 << 26 });

function measure(f) {
  const g = raw(f, 'gray');
  const c = raw(f, 'sRGB');
  const bins = new Map();
  for (let i = 0; i < N * N; i += 1) {
    const k = ((c[3 * i] >> 4) << 8) | ((c[3 * i + 1] >> 4) << 4) | (c[3 * i + 2] >> 4);
    bins.set(k, (bins.get(k) ?? 0) + 1);
  }
  const cores = [...bins.values()].filter((v) => v >= 0.005 * N * N).length;
  let edges = 0; let lap = 0;
  const at = (x, y) => g[y * N + x] / 255;
  const isEdge = new Uint8Array(N * N);
  for (let y = 1; y < N - 1; y += 1) {
    for (let x = 1; x < N - 1; x += 1) {
      const gx = at(x + 1, y - 1) + 2 * at(x + 1, y) + at(x + 1, y + 1) - at(x - 1, y - 1) - 2 * at(x - 1, y) - at(x - 1, y + 1);
      const gy = at(x - 1, y + 1) + 2 * at(x, y + 1) + at(x + 1, y + 1) - at(x - 1, y - 1) - 2 * at(x, y - 1) - at(x + 1, y - 1);
      if (Math.hypot(gx, gy) / 4 > 0.12) { edges += 1; isEdge[y * N + x] = 1; }
      lap += Math.abs(4 * at(x, y) - at(x - 1, y) - at(x + 1, y) - at(x, y - 1) - at(x, y + 1));
    }
  }
  const runs = [];
  for (let y = 0; y < N; y += 1) {
    let last = -1;
    for (let x = 0; x < N; x += 1) {
      if (!isEdge[y * N + x]) continue;
      if (last >= 0 && x - last > 1) runs.push(x - last);
      last = x;
    }
  }
  const short = runs.filter((r) => r <= 0.12 * N).sort((a, b) => a - b);
  const area = (N - 2) * (N - 2);
  return { cores, edges: (100 * edges) / area, hf: lap / area, trace: short.length ? (100 * short[short.length >> 1]) / N : 0, fino: runs.length ? (100 * runs.filter((r) => r < 0.03 * N).length) / runs.length : 0 };
}

const list = (spec) => (fs.existsSync(spec) && fs.statSync(spec).isDirectory() ? fs.readdirSync(spec).filter((f) => f.endsWith('.png')).map((f) => path.join(spec, f)) : spec.split(','));
const avg = (a, k) => a.reduce((s, m) => s + m[k], 0) / a.length;
console.log(`# tamanho de análise ${N}px`);
console.log('grupo\tn\tcores\tbordas%\thf\ttraco%\tfino%');
for (const g of groups) {
  const [label, spec] = g.split('=');
  const ms = list(spec).map(measure);
  console.log([label, ms.length, avg(ms, 'cores').toFixed(1), avg(ms, 'edges').toFixed(1), avg(ms, 'hf').toFixed(4), avg(ms, 'trace').toFixed(2), avg(ms, 'fino').toFixed(1)].join('\t'));
}
