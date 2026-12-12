// Portões mensuráveis dos ícones (além de measure.mjs): traço mínimo e contraste.
//   traço   : máscara de "linha" = tinta escura interna (fora do fundo externo) + creme, a tamanho real da HUD (64 e 44 px,
//             44 = altura da célula do command card, src/render/HudLayout.hpp kGridCellH 46 / kContextCellH 44).
//             Abertura morfológica com quadrado de lado k = round(FRAC da largura), FRAC = 3%: 2 px a 64 e 1 px a 44
//             (k = 1 não apaga nada: a 44 px o portão nunca falha; só o de 64 px decide);
//             `perda` = fração da tinta que a abertura apaga (o que some por aliasing). Falha se > LOSS_MAX.
//             Medido em 2026-11-18 (reports/icon-subject-audit-2026-11-18.md): nos PNGs instalados o creme é ~0% da
//             máscara (mediana; a causa não foi isolada), então a perda mede só o traço PRETO interno, que o motor de
//             raça desenha a ~2% da largura: 12 dos 15 ícones de raça falham.
//   fundo   : pixels "quase fundo" (OKLab L entre 0.215 e 0.298: mais escuros que uma tinta legal, claros demais para
//             serem o fundo) > AMBIG_MAX da imagem => tinta confundida com o fundo.
//   vizinho : cores dominantes (>= 2% dos pixels) que se tocam com ΔL < 0.08 (exceto classe escura/fundo) => falha.
// Uso: node tools/icon_art/gates.mjs [--verbose] [--fails] <rótulo>=<png,png|dir> ...
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fromGame } from '../game_root.mjs';
const { toOklab, hexToRgb } = await fromGame('tools/icon_art/oklab.mjs');

export const SIZES = (process.env.SIZES ?? '64,44').split(',').map(Number);
export const FRAC = Number(process.env.FRAC ?? 0.03);
export const LOSS_MAX = Number(process.env.LOSS_MAX ?? 0.35);
export const AMBIG_MAX = 0.02;
const BG_L = toOklab(hexToRgb('#121110'))[0];
const PAPER = toOklab(hexToRgb('#E8D7AE'));
const DARK_L = BG_L + 0.12; // abaixo disto o pixel é fundo/tinta preta (o piso de uma tinta legal)
const BAND_LO = BG_L + 0.06; // abaixo: classe fundo/tinta preta (contorno), coberta pela chave creme, não conta

function load(f, S) {
  const rgb = execFileSync('magick', [f, '-background', '#121110', '-flatten', '-filter', 'Triangle', '-resize', `${S}x${S}!`, '-depth', '8', 'rgb:-'], { maxBuffer: 1 << 24 });
  const lab = new Float32Array(S * S * 3);
  for (let i = 0; i < S * S; i += 1) lab.set(toOklab([rgb[3 * i], rgb[3 * i + 1], rgb[3 * i + 2]]), 3 * i);
  return lab;
}

function flood(dark, S) {
  const ext = new Uint8Array(S * S);
  const stack = [];
  const push = (x, y) => { const i = y * S + x; if (dark[i] && !ext[i]) { ext[i] = 1; stack.push(i); } };
  for (let k = 0; k < S; k += 1) { push(k, 0); push(k, S - 1); push(0, k); push(S - 1, k); }
  while (stack.length) {
    const i = stack.pop(); const x = i % S; const y = (i / S) | 0;
    if (x > 0) push(x - 1, y);
    if (x < S - 1) push(x + 1, y);
    if (y > 0) push(x, y - 1);
    if (y < S - 1) push(x, y + 1);
  }
  return ext;
}

// abertura com quadrado k x k (erosão + dilatação, separáveis)
function open(mask, S, k) {
  const pass = (src, horizontal, all) => {
    const out = new Uint8Array(S * S);
    for (let y = 0; y < S; y += 1) for (let x = 0; x < S; x += 1) {
      let acc = all ? 1 : 0;
      for (let d = 0; d < k; d += 1) {
        const xx = horizontal ? (all ? x + d : x - d) : x;
        const yy = horizontal ? y : (all ? y + d : y - d);
        const v = xx >= 0 && xx < S && yy >= 0 && yy < S ? src[yy * S + xx] : 0;
        acc = all ? acc & v : acc | v;
      }
      out[y * S + x] = acc;
    }
    return out;
  };
  const eroded = pass(pass(mask, true, true), false, true);
  return pass(pass(eroded, true, false), false, false);
}


// Contraste nos pixels "planos" (vizinhos de cor igual): descarta a transição suavizada pelo reescalonamento.
function colourGates(lab, S) {
  const n = S * S;
  const at = (i) => [lab[3 * i], lab[3 * i + 1], lab[3 * i + 2]];
  const de = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]);
  const flat = new Uint8Array(n);
  for (let y = 1; y < S - 1; y += 1) for (let x = 1; x < S - 1; x += 1) {
    const i = y * S + x; const c = at(i);
    flat[i] = [i - 1, i + 1, i - S, i + S].every((j) => de(c, at(j)) < 0.03) ? 1 : 0;
  }
  const bins = new Map();
  const key = (c) => ((Math.round(c[0] * 12) << 12) | (Math.round((c[1] + 0.5) * 12) << 6) | Math.round((c[2] + 0.5) * 12));
  for (let i = 0; i < n; i += 1) {
    if (!flat[i]) continue;
    const c = at(i); const k = key(c); const e = bins.get(k) ?? { c: 0, m: [0, 0, 0] };
    e.c += 1; e.m = e.m.map((v, d) => v + c[d]); bins.set(k, e);
  }
  // cores dominantes (>= 1.5% dos pixels) e fusão das que são a mesma tinta (ΔE < 0.06)
  const cl = [];
  for (const [k, e] of [...bins].filter(([, e]) => e.c >= 0.015 * n).sort((a, b) => b[1].c - a[1].c)) {
    const m = e.m.map((v) => v / e.c);
    const hit = cl.find((q) => de(q.m, m) < 0.06);
    if (hit) { hit.c += e.c; hit.keys.add(k); } else cl.push({ m, c: e.c, keys: new Set([k]) });
  }
  const idOf = (i) => (flat[i] ? cl.findIndex((q) => q.keys.has(key(at(i)))) : -1);
  const ids = Int16Array.from({ length: n }, (_, i) => idOf(i));
  const ambig = cl.filter((q) => q.m[0] > BAND_LO && q.m[0] < DARK_L).reduce((a, q) => a + q.c, 0) / n;
  const pairs = new Map();
  for (let y = 0; y < S - 3; y += 1) for (let x = 0; x < S - 3; x += 1) {
    const i = y * S + x;
    for (const j of [i + 3, i + 3 * S]) {
      const [p, q] = [ids[i], ids[j]];
      if (p < 0 || q < 0 || p === q) continue;
      const k = p < q ? `${p},${q}` : `${q},${p}`;
      pairs.set(k, (pairs.get(k) ?? 0) + 1);
    }
  }
  let adj = 0;
  for (const [k, c] of pairs) {
    const [p, q] = k.split(',').map(Number);
    if (c >= 0.3 * S && cl[p].m[0] >= DARK_L && cl[q].m[0] >= DARK_L && Math.abs(cl[p].m[0] - cl[q].m[0]) < 0.08) adj += 1;
  }
  return { ambig, adj };
}

export function gate(f) {
  const res = { thin: {}, ambig: 0, adj: 0 };
  for (const S of SIZES) {
    const lab = load(f, S);
    const n = S * S;
    const dark = new Uint8Array(n); const line = new Uint8Array(n);
    for (let i = 0; i < n; i += 1) {
      const [L, a, b] = [lab[3 * i], lab[3 * i + 1], lab[3 * i + 2]];
      dark[i] = L < DARK_L ? 1 : 0;
      const cream = Math.hypot(L - PAPER[0], a - PAPER[1], b - PAPER[2]) < 0.07;
      line[i] = cream ? 1 : 0;
    }
    const ext = flood(dark, S);
    for (let i = 0; i < n; i += 1) if (dark[i] && !ext[i]) line[i] = 1;
    const total = line.reduce((s, v) => s + v, 0);
    const k = Math.max(1, Math.round(FRAC * S));
    const kept = open(line, S, k).reduce((s, v) => s + v, 0);
    res.thin[S] = total ? 1 - kept / total : 0;
    if (S === SIZES[0]) Object.assign(res, colourGates(lab, S));
  }
  res.failThin = SIZES.some((S) => res.thin[S] > LOSS_MAX);
  res.failBg = res.ambig > AMBIG_MAX;
  res.failAdj = res.adj > 0;
  return res;
}

export const list = (spec) => (fs.existsSync(spec) && fs.statSync(spec).isDirectory() ? fs.readdirSync(spec).filter((f) => f.endsWith('.png')).sort().map((f) => path.join(spec, f)) : spec.split(','));

if (process.argv[1] === new URL(import.meta.url).pathname) {
  const verbose = process.argv.includes('--verbose');
  console.log(`# portões: perda de traço <= ${LOSS_MAX} (64 e 44 px), quase-fundo <= ${AMBIG_MAX * 100}%, vizinhos ΔL >= 0.08`);
  console.log(`grupo\tn\tpassa_traco\tpassa_fundo\tpassa_vizinho\tpassa_todos\t${SIZES.map((S) => `perda${S}_med`).join('\t')}`);
  for (const g of process.argv.slice(2).filter((a) => a.includes('='))) {
    const [label, spec] = g.split('=');
    const rows = list(spec).map((f) => [f, gate(f)]);
    const c = (fn) => rows.filter(([, r]) => fn(r)).length;
    const med = (S) => rows.map(([, r]) => r.thin[S]).sort((a, b) => a - b)[rows.length >> 1].toFixed(2);
    console.log([label, rows.length, c((r) => !r.failThin), c((r) => !r.failBg), c((r) => !r.failAdj), c((r) => !r.failThin && !r.failBg && !r.failAdj), ...SIZES.map(med)].join('\t'));
    if (process.argv.includes('--fails')) console.log(`FAILS ${rows.filter(([, r]) => r.failThin || r.failBg || r.failAdj).map(([f]) => path.basename(f, '.png')).join(',')}`);
    if (verbose) for (const [f, r] of rows) console.log(`  ${path.basename(f)}\tthin=${SIZES.map((S) => r.thin[S].toFixed(2)).join('/')} ambig=${(r.ambig * 100).toFixed(1)}% adj=${r.adj}${r.failThin ? ' FALHA-TRACO' : ''}${r.failBg ? ' FALHA-FUNDO' : ''}${r.failAdj ? ' FALHA-VIZINHO' : ''}`);
  }
}
