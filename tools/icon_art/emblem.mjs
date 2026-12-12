// Modo EMBLEMA (pedido do usuário, 2026-11-18: "ESTA é a estética que eu quero", mostrando os 14 ícones de raça): cada
// ícone é UM objeto-símbolo centrado, contorno creme torto por fora com linha preta por dentro (adesivo recortado),
// chapas planas, 3-5 tintas apagadas + UM acento saturado pequeno, fundo preto liso, sem moldura de célula.
// Só as partes puras (sem rede, sem ImageMagick); a chamada fica em gen_icon_art.mjs (`emblem`).
import fs from 'node:fs';
import path from 'node:path';
import { simplifySubject } from './sheet.mjs';
import { fromGame } from '../game_root.mjs';
const { hexToRgb, toOklab } = await fromGame('tools/icon_art/oklab.mjs');
const { root } = await fromGame('tools/icon_art/specs.mjs');

export const emblemSubjectsFile = path.join(root, 'assets', 'icons', 'emblem_subjects.tsv');
export const EMBLEM_BG = '#121110';
// tintas apagadas do corpo (as mesmas famílias dos ícones de raça: osso, couro, ardósia, oliva)
export const MUTED = [['#D8D0BC', 'bone'], ['#6E4A34', 'leather brown'], ['#55595E', 'slate grey'], ['#5E6B3A', 'olive']];

/** id → { accent:[hex, nome], subject } de assets/icons/emblem_subjects.tsv (ordem do arquivo = ordem das folhas). */
export function readEmblemSubjects(file = emblemSubjectsFile) {
  return new Map(fs.readFileSync(file, 'utf8').split('\n').slice(1).filter(Boolean).map((l) => { const [id, hex, name, subject] = l.split('\t'); return [id, { accent: [hex, name], subject }]; }));
}

/** Folhas QUADRADAS de n x n (o gateway devolve quadrado quando há imagem de referência). */
export function emblemSheets(ids, n = 4) {
  const out = [];
  for (let i = 0; i < ids.length; i += n * n) out.push(ids.slice(i, i + n * n));
  // a última folha não fica com 1-2 ícones órfãos: divide as duas últimas ao meio
  if (out.length > 1 && out.at(-1).length < n) { const all = [...out.at(-2), ...out.at(-1)]; const h = Math.ceil(all.length / 2); out.splice(-2, 2, all.slice(0, h), all.slice(h)); }
  return out;
}

/**
 * Tintas do CORPO de uma folha: as tintas apagadas da raça (as saturadas ficam de fora: saturado é só o acento) mais
 * osso, couro e ardósia. raceInks: [[hex, nome]] de iconInks(); sem raça = só as genéricas.
 */
export function bodyInks(raceInks = []) {
  const chroma = (hex) => { const [, a, b] = toOklab(hexToRgb(hex)); return Math.hypot(a, b); };
  const own = raceInks.filter(([hex]) => chroma(hex) < 0.09).slice(0, 2).map(([hex]) => [hex, 'faction ink']);
  return [...own, ...MUTED.filter(([hex]) => !own.some(([o]) => o === hex))].slice(0, 5);
}

// figurantes do sujeito descritivo ("... over three small figures"): o emblema é só o objeto
const WHO = '(?:figures?|soldiers?|all(?:y|ies)|enem(?:y|ies)|targets?|victims?|birds?|shields?|towers?)';
const EXTRAS = new RegExp(`(?:,| and| that| which| while)?\\s+(?:(?:falling|landing|splashing|bursting|sweeping|jumping|arcing|pouring|striking|hitting|cast(?:ing)?|thrown|fired|released|radiating|spreading|looming|pointing|blowing|roaring|firing|throwing|pulling|touching|draining|catching|wrapping|circling|outlining|standing)\\s+)?(?:over|onto|on|through|at|into|toward|towards|around|under|above|behind|beside|from|out of|in front of|to|with|among|across)\\s+(?:(?:a|an|one|two|three|four|five|its|the|each|every|several|small|big|marked|fallen|slowed|stunned|frozen|allied|cowering|nearby|wide|ring|row|group|of|\\w+ed)\\s+)*${WHO}\\b.*$`, 'i');

/** Sujeito de emblema tirado do sujeito descritivo de subjects.tsv (quem não tem linha em emblem_subjects.tsv). */
export function autoEmblemSubject(subject, kind) {
  if (kind === 'building') return subject.split(' ').slice(0, 30).join(' '); // o prédio inteiro: precisa lembrar o modelo
  const cut = simplifySubject(subject, kind).replace(/^(a |the )?bust of /, '');
  if (kind !== 'generic') return cut;
  const lone = cut.replace(EXTRAS, '').replace(/[,;:]?\s*$/, '');
  return lone.split(' ').length >= 3 ? lone : cut;
}

/**
 * Grade SEM moldura: cada divisa nominal (k*size/n) vai para a faixa mais vazia (mais pixels de fundo) a até 30% de
 * célula dali; empate fica na mais próxima da nominal. hits[i] = nº de pixels de fundo na coluna/linha i.
 */
export function snapBoundaries(hits, n) {
  const size = hits.length; const cell = size / n;
  const out = [0];
  for (let k = 1; k < n; k += 1) {
    const mid = Math.round(k * cell); let best = mid;
    for (let d = 0; d <= Math.round(cell * 0.3); d += 1) for (const x of [mid - d, mid + d]) if (x > 0 && x < size && hits[x] > hits[best]) best = x;
    out.push(best);
  }
  return [...out, size];
}

/** Caixas das `count` primeiras células (ordem de leitura) pelas divisas de X e de Y. */
export function gridCells(xs, ys, count) {
  const n = xs.length - 1;
  return Array.from({ length: count }, (_, i) => ({ x: xs[i % n], y: ys[Math.floor(i / n)], w: xs[(i % n) + 1] - xs[i % n], h: ys[Math.floor(i / n) + 1] - ys[Math.floor(i / n)] }));
}

/**
 * Caixas dos emblemas pelas MANCHAS da folha: o modelo nem sempre respeita a grade (folha de 2-3 emblemas sai com eles
 * maiores que a célula). mask[y*W+x] = 1 onde não é fundo; a máscara é reduzida por `step` e as manchas juntam vizinhos
 * a até 2 células (peça solta do mesmo emblema: fumaça, gota, auréola). Devolve `count` caixas em ordem de leitura, ou
 * null quando o nº de manchas grandes não bate com `count` (aí vale a grade de snapBoundaries).
 */
export function blobBoxes(mask, W, H, count, step = 8) {
  const w = Math.ceil(W / step); const h = Math.ceil(H / step);
  const on = new Uint8Array(w * h);
  for (let i = 0; i < W * H; i += 1) if (mask[i]) on[Math.floor(Math.floor(i / W) / step) * w + Math.floor((i % W) / step)] = 1;
  const seen = new Uint8Array(w * h); const blobs = [];
  for (let s = 0; s < w * h; s += 1) {
    if (!on[s] || seen[s]) continue;
    const b = { x0: w, y0: h, x1: 0, y1: 0, n: 0 }; const stack = [s]; seen[s] = 1;
    while (stack.length) {
      const i = stack.pop(); const x = i % w; const y = (i - x) / w;
      b.n += 1; b.x0 = Math.min(b.x0, x); b.x1 = Math.max(b.x1, x); b.y0 = Math.min(b.y0, y); b.y1 = Math.max(b.y1, y);
      for (let ny = Math.max(0, y - 2); ny <= Math.min(h - 1, y + 2); ny += 1) for (let nx = Math.max(0, x - 2); nx <= Math.min(w - 1, x + 2); nx += 1) {
        const j = ny * w + nx;
        if (on[j] && !seen[j]) { seen[j] = 1; stack.push(j); }
      }
    }
    blobs.push(b);
  }
  const big = blobs.filter((b) => b.n * step * step > W * H * 0.002).sort((a, b) => (a.y0 + a.y1) - (b.y0 + b.y1));
  if (big.length !== count) return null;
  const rows = [];
  for (const b of big) { const r = rows.at(-1); if (r && (b.y0 + b.y1) / 2 < r.bottom) { r.items.push(b); r.bottom = Math.max(r.bottom, b.y1); } else rows.push({ bottom: b.y1, items: [b] }); }
  return rows.flatMap((r) => r.items.sort((a, b) => a.x0 - b.x0)).map((b) => {
    const x = Math.max(0, (b.x0 - 1) * step); const y = Math.max(0, (b.y0 - 1) * step);
    return { x, y, w: Math.min(W, (b.x1 + 2) * step) - x, h: Math.min(H, (b.y1 + 2) * step) - y };
  });
}

/**
 * Migalhas do vizinho dentro da caixa de um emblema: manchas de tinta que encostam na borda da caixa e têm menos de
 * `maxShare` da tinta da caixa (a ponta da asa do emblema ao lado). Devolve os índices (y*box.w + x, relativos à caixa)
 * a apagar. O próprio emblema, mesmo encostado na borda, é grande demais para cair aqui.
 */
export function borderCrumbs(ink, W, box, maxShare = 0.05) {
  const at = (x, y) => ink[(box.y + y) * W + box.x + x];
  let total = 0;
  for (let y = 0; y < box.h; y += 1) for (let x = 0; x < box.w; x += 1) total += at(x, y);
  const seen = new Uint8Array(box.w * box.h); const out = [];
  const flood = (sx, sy) => {
    const blob = [sy * box.w + sx]; seen[blob[0]] = 1;
    for (let k = 0; k < blob.length; k += 1) {
      const x = blob[k] % box.w; const y = (blob[k] - x) / box.w;
      for (let ny = Math.max(0, y - 1); ny <= Math.min(box.h - 1, y + 1); ny += 1) for (let nx = Math.max(0, x - 1); nx <= Math.min(box.w - 1, x + 1); nx += 1) {
        const j = ny * box.w + nx;
        if (at(nx, ny) && !seen[j]) { seen[j] = 1; blob.push(j); }
      }
    }
    if (blob.length < total * maxShare) out.push(...blob);
  };
  const edge = (x, y) => { if (at(x, y) && !seen[y * box.w + x]) flood(x, y); };
  for (let x = 0; x < box.w; x += 1) { edge(x, 0); edge(x, box.h - 1); }
  for (let y = 0; y < box.h; y += 1) { edge(0, y); edge(box.w - 1, y); }
  return out;
}

/** Prompt de UMA folha de emblemas. cells: [{ subject, accent:[hex, nome] }]; refs = nº de emblemas na imagem de referência. */
const KIND_RULE = {
  unit: 'These emblems stand for CHARACTERS: for a person or humanoid creature draw ONLY its head with its headgear, mask or helmet, seen from the front, like a skull-with-gas-mask badge: no shoulders, no body, no arms. For a beast draw only its head; for a vehicle or machine, its whole simple silhouette. Use the first one or two features of the text and drop the rest.',
  building: 'These emblems are BUILDINGS of one faction: draw THE BUILDING ITSELF, whole, as its text describes it (its real silhouette and its signature shapes: roof, tower, chimney, gate, crane...), in a simple front or three-quarter view filling its grid square. It must be recognisable as that building and as a building of this faction (same materials and motifs as the reference buildings). Not an abstract symbol, not a single object. No ground, no surroundings, no brick-by-brick or plank-by-plank lines.',
  generic: 'These emblems stand for ABILITIES: draw only the ONE main object of the text as a symbol (a weapon, a hand, a flask, a rune, a head). Leave out every small figure, victim, target, ally or crowd the text mentions. NO people at all: never draw human figures, riders, soldiers or little person icons; a head, a hand or a mask alone is fine. No scene.',
};

export function buildEmblemPrompt({ n, cells, refs = 0, kind = null, inks = MUTED }) {
  if (cells.length > n * n) throw new Error(`folha ${n}x${n} não comporta ${cells.length} emblemas`);
  const json = cells.map((c, i) => ({ cell: i + 1, row: Math.floor(i / n) + 1, col: (i % n) + 1, accent: `${c.accent[0]} (${c.accent[1]})`, emblem: c.subject }));
  const empty = n * n - cells.length;
  return [
    `A square SHEET of ${n * n} game icon EMBLEMS arranged in an invisible, perfectly even grid of ${n} columns by ${n} rows on one plain flat black background (${EMBLEM_BG}). There are NO cell frames, NO borders, NO boxes, NO grid lines, NO panels: only black between the emblems. Each emblem sits centred in its own grid square with a clear black margin all around, never touching or crossing into a neighbour's square. Nothing is written anywhere: no letters, no numbers, no labels.`,
    ...(refs && kind === 'building' ? ['REFERENCE image: its TOP-LEFT picture is the faction emblem: copy its drawing style exactly (brushy cream outline, black inner line, flat fills, muted inks, one small accent, black background). The other pictures are older icons of buildings of this same faction: keep the same kind of architecture, materials and motifs, but redraw nothing from them and use the emblem drawing style. Draw only the buildings listed below.']
      : refs ? [`STYLE REFERENCE: the attached image shows ${refs} existing emblems of this game. Copy their drawing style exactly (line, fills, colours, flatness). Do NOT copy their subjects and do NOT redraw them: draw only the new emblems listed below.`] : []),
    ...(kind ? [KIND_RULE[kind]] : []),
    '',
    'Style: each icon is an EMBLEM, not an illustration: ONE object-symbol alone, centred, like a cut-out sticker or a stencil insignia. Never a character in a scene, never a full-body figure, no background, no ground, no scenery, no small props.',
    'Outline: every emblem has a hand-drawn, slightly wobbly CREAM (#E8D7AE) outer outline all around its silhouette, and a black (#171717) line just inside it and between its parts, like a hand-cut sticker. The lines are painted by hand with a loaded brush: they wobble, swell and thin, corners overshoot a little and shapes are slightly lopsided, like a rough linocut or a child-steady hand; never a clean, even, regular, vector-like line.',
    'Fills: completely FLAT colour fills. No shading, no gradients, no highlights, no texture, no brick or wood-grain lines, no glow, no 3D, no perspective. Few big simple shapes (3 to 6 per emblem); no tiny details, no thin lines; it must read at 44 pixels.',
    `Colours: the body of every emblem uses only 3 or 4 MUTED inks: ${inks.map(([h, name]) => `${h} (${name})`).join(', ')}, plus cream and black. Each emblem also has exactly ONE small saturated ACCENT, in the accent colour given for its cell, covering only ONE small part (the part its text names as the accent; if it names none, pick the eyes, a flame, a gem, a liquid or the effect itself), about a tenth of the emblem. Nothing else is saturated.`,
    '',
    `Emblems in reading order (row by row, left to right), as a JSON array; draw exactly cell N's emblem in grid square N with cell N's accent colour:`,
    JSON.stringify(json, null, 1),
    ...(empty ? [`The last ${empty} grid square(s) stay empty: plain black.`] : []),
    '',
    'Avoid: frames, borders, boxes, rounded squares, grid lines, text, letters, numbers, watermark, scenes, full-body characters, crowds, shading, gradients, highlights, glow, photo, 3D render, fine detail, thin lines, bright saturated bodies.',
  ].join('\n');
}
