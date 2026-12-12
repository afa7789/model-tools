// Modo folha dos ícones por IA: MUITOS ícones numa imagem só (uma chamada por folha), depois recorte por célula.
// Partes puras (sem rede, sem ImageMagick): grupos, grade, prompt da folha, detecção da grade, caixas de recorte e
// manifesto. Quem chama a API, recorta e pós-processa é tools/icon_art/gen_icon_art.mjs (`sheet`).
//
// Uma paleta por folha (é o que mantém a folha coerente e barata de pedir). TUDO de uma raça sai nas 3 tintas de ícone
// dela, um tipo de enquadramento por folha (`--group undead` = os três grupos da raça):
//   - `<raça>-units`      unidades + builder da raça;
//   - `<raça>-buildings`  prédios da raça;
//   - `<raça>-skills`     um ícone por skill das unidades e prédios da raça (`skill.<rawcode>`, specs.mjs abilitySpecs);
//   - `skills-shared`     skills que aparecem em mais de uma raça (tintas neutras);
//   - `summon`            invocados + builder.ultimate (figuras sem raça, tintas neutras ferro/latão/creme);
//   - `fx-<família>`      genéricos (skill, status, perk, item, comando, armadura, ataque, recurso) pela família de
//                         ACENTO de assets/icons/generic_accents.tsv: ferro + latão + o acento da família. O prefixo
//                         separa a família `nature` (acento) da raça `nature`: os dois nomes existem.
// tools/icon_art/effect_families.mjs agrupa Effect → ícone, não cor: por isso o agrupamento dos genéricos é o do acento.
import { fromGame } from '../game_root.mjs';
const { sha } = await fromGame('tools/icon_art/specs.mjs');

export const CELL_BG = '#121110'; // fundo de cada célula = fundo do ícone (pós-processo e portões partem dele)
export const GUTTER = '#808080'; // fundo da folha: cinza médio chapado, longe do fundo da célula e do creme
export const MAX_CELLS = 30;

const racePart = (s) => `${s.key}-${s.cat === 'building' ? 'buildings' : s.cat === 'skill' ? 'skills' : 'units'}`;

/** specs (já com prompt v2/acentos) → Map(grupo → specs), na ordem do catálogo. `families`: id → família de acento. */
export function sheetGroups(specs, families) {
  const groups = new Map();
  const add = (g, s) => { if (!groups.has(g)) groups.set(g, []); groups.get(g).push(s); };
  for (const s of specs) {
    if (s.fixed) continue; // emblemas de raça e selos: arte fixa, NUNCA regenerada
    if (s.cat === 'summon' || (s.cat === 'builder' && !s.race)) add('summon', s); // builder.ultimate: figura sem raça, tintas neutras
    else if (s.race) add(racePart(s), s);
    else if (s.ability) add('skills-shared', s);
    else add(`fx-${families.get(s.id) ?? 'physical'}`, s);
  }
  return groups;
}

/** `--group`: `all`, um grupo exato, ou uma raça (`undead` = undead-units + undead-buildings + undead-skills). */
export function pickGroups(groups, want) {
  if (want === 'all') return [...groups.keys()];
  return want.split(',').flatMap((w) => {
    const hit = groups.has(w) ? [w] : ['units', 'buildings', 'skills'].map((k) => `${w}-${k}`).filter((g) => groups.has(g));
    if (!hit.length) throw new Error(`grupo desconhecido: ${w} (existem: ${[...groups.keys()].join(', ')})`);
    return hit;
  });
}

export const kindOf = (group) => (group.endsWith('-buildings') ? 'building' : group.endsWith('-units') || group === 'summon' ? 'unit' : 'generic');

/**
 * n células numa grade de no máximo cols x rows por folha. Grupo pequeno encolhe a grade (célula maior = traço mais
 * grosso a 64 px) em vez de deixar a folha quase vazia. Devolve [{ cols, rows, count, aspect }] por folha.
 */
export function layoutSheets(n, cols = 5, rows = 6) {
  // Piloto 2026-11-18: o gateway só devolve 1024x1024 (1:1) e 1024x768 (pedindo 3:2 OU 2:3). Grade mais alta que larga
  // sai com célula deitada e o recorte quadrado corta os lados: a grade nunca tem mais linhas que colunas, e o grupo
  // que não cabe é repartido em folhas de tamanho parecido (célula maior, traço mais grosso).
  const cap = cols * Math.min(rows, cols);
  const sheets = Math.ceil(n / cap);
  const out = [];
  for (let k = 0, left = n; k < sheets; k += 1) {
    const count = Math.ceil(left / (sheets - k));
    left -= count;
    const c = Math.min(cols, Math.ceil(Math.sqrt(count)));
    const r = Math.ceil(count / c);
    const ratio = c / r;
    out.push({ cols: c, rows: r, count, aspect: ratio > 1.2 ? '3:2' : '1:1' });
  }
  return out;
}

const FRAMING = {
  unit: 'Each cell is a CHARACTER EMBLEM of one creature or machine: ONE big head-and-shoulders bust (or the whole body for beasts and vehicles) filling the cell. The subject text identifies the character: draw its head or main mass and only its ONE or TWO most recognisable features (the headgear or mask, and the one weapon); leave out every other listed item.',
  building: 'Each cell is ONE building as an emblem: one bold simplified three-quarter view of the whole structure filling the cell. Draw its main mass and only its ONE or TWO most recognisable features; leave out every other listed item, no ground scenery.',
  generic: 'Each cell is ONE action pictogram: the single main thing its subject says, huge, filling the cell. Reduce the subject to at most TWO or THREE big shapes; where it lists several small figures or items, keep one. Where a subject shows a creature, draw the creature of this faction as described, never a generic human.',
};

// Simplificado depois do piloto Undead (usuário, 2026-11-18: "menos detalhes, pequeno não dá para ver"): 2-3 formas por ícone.
export const SHEET_STYLE = [
  'Silkscreen / stencil print game icons, like a bold stencil INSIGNIA or a road sign: each icon must read instantly at 44 pixels.',
  'ONE main subject per icon as one big bold silhouette that fills the cell edge to edge, built from at most 2 or 3 large simple shapes. Few large flat colour masses. No small props, no background scenery, no ground, no tiny figures, no interior detail, no texture, no hatching, no rivets, no highlights.',
  'VERY thick outlines only: every outline is at least 8% of the cell width. A line or gap thinner than 6% of the cell width is forbidden, and so is any shape smaller than a tenth of the cell.',
  'Flat opaque inks only, no gradients, no blending, no soft shading, no glow. Slight plate misregistration and chipped ragged edges like a hand-cut linocut; matte, flat 2D, no perspective, no 3D look.',
].join(' ');

export const SHEET_NEGATIVE = 'photo, photorealistic, 3D render, glossy, gradients, soft shading, glow, lens flare, fine detail, intricate detail, hairlines, thin outlines, small props, tiny figures, crowds, background scenery, rivets, bolts, hatching, stippling, texture, text, letters, numbers, labels, captions, watermark, signature, merged cells, missing cells, extra cells, uneven grid, icons crossing a cell edge, perspective, scene, landscape, every icon in the same colour, Warcraft, Blizzard';

/**
 * Prompt de UMA folha: o bloco de estilo uma vez, a regra da grade, a regra de cor (moldura da raça + cor dominante
 * POR célula) e um array JSON com o sujeito e a cor de cada célula (ordem de leitura: linha a linha, da esquerda).
 * @param {{cols:number, rows:number, kind:'unit'|'building'|'generic', frame:[string,string], cells:{id:string, subject:string, colour:[string,string]}[]}} sheet
 */
export function buildSheetPrompt(sheet) {
  const { cols, rows, cells, frame } = sheet;
  if (cells.length > cols * rows) throw new Error(`folha ${cols}x${rows} não comporta ${cells.length} células`);
  const json = cells.map((c, i) => ({ cell: i + 1, row: Math.floor(i / cols) + 1, col: (i % cols) + 1, colour: `${c.colour[0]} (${c.colour[1]})`, subject: simplifySubject(c.subject, sheet.kind) }));
  const empty = cols * rows - cells.length;
  return [
    `A game ICON SHEET: a strict grid of exactly ${cols} columns by ${rows} rows = ${cols * rows} square cells, seen flat and straight on.`,
    `Grid rules: every cell is the same size, a dark rounded square filled with ${CELL_BG}, with a thin border. The cells are separated by a straight, even gutter and the whole sheet has a margin of the same width, all in one flat mid-grey (${GUTTER}): gutter and margin are plain, empty and never touched by an icon. Each icon stays fully inside its own cell with a small margin. Nothing is written anywhere: no numbers, no labels.`,
    FRAMING[sheet.kind],
    '',
    SHEET_STYLE,
    `Colour rules. FRAME ink of this sheet: ${frame[0]} (${frame[1]}): the thick OUTER keyline around every icon's silhouette and the thin cell border are painted in it, the same on every cell, so the whole sheet reads as one faction. INSIDE the keyline every icon has ITS OWN dominant colour, given per cell as "colour": paint the icon's big masses in that colour (a light and a darker tone of it), with cream #E8D7AE for the lightest parts and near-black ink #171717 for inner outlines. Do NOT tint the whole sheet in one colour: neighbouring icons must clearly differ in hue, exactly as their "colour" says. Every ink is clearly lighter than the cell background.`,
    '',
    `Cells in reading order (row by row, left to right), as a JSON array; draw exactly cell N's subject in cell N, in cell N's colour:`,
    JSON.stringify(json, null, 1),
    ...(empty ? [`The last ${empty} cell(s) stay empty: plain dark rounded squares with nothing inside.`] : []),
    '',
    `Negative prompt: ${SHEET_NEGATIVE}`,
    '',
  ].join('\n');
}

/**
 * Sujeito CURTO para a folha: subjects.tsv descreve o modelo inteiro (serve para conferir), mas tudo que é citado o
 * modelo de imagem desenha. Unidade = quem é + as 2 primeiras feições; o resto = a primeira ideia (até ~16 palavras).
 */
export function simplifySubject(subject, kind) {
  const colon = subject.indexOf(': ');
  if (kind === 'unit' && colon > 0) return `${subject.slice(0, colon)}: ${subject.slice(colon + 2).split(', ').slice(0, 2).join(', ')}`;
  const words = subject.split(' ');
  if (words.length <= 16) return subject;
  const head = words.slice(0, 16).join(' ');
  const comma = head.lastIndexOf(',');
  if (comma > head.length * 0.45) return head.slice(0, comma);
  let cut = head;
  for (;;) { const next = cut.replace(/\s+(a|an|the|with|and|of|in|on|to|its|one|two|three|from|by|into|over|under|that|whose|like|as|for|at|out|down|up|is|are)$/, ''); if (next === cut) return cut; cut = next; }
}

export const promptHash = (prompt) => sha(prompt).slice(0, 16);

// ---------- detecção da grade ----------
const median = (a) => { const s = [...a].sort((x, y) => x - y); return s[s.length >> 1]; };

/** Cor do fundo da folha: mediana (por canal) do anel de borda de 2 px: o modelo nunca acerta o hex pedido. */
export function borderColour(rgb, W, H) {
  const ch = [[], [], []];
  const take = (x, y) => { for (let c = 0; c < 3; c += 1) ch[c].push(rgb[3 * (y * W + x) + c]); };
  for (let x = 0; x < W; x += 1) for (const y of [0, 1, H - 2, H - 1]) take(x, y);
  for (let y = 2; y < H - 2; y += 1) for (const x of [0, 1, W - 2, W - 1]) take(x, y);
  return ch.map(median);
}

// faixas [início, fim) de células ao longo de um eixo: o que sobra entre as linhas que são (quase) só fundo da folha
function spans(isGutter, n, want) {
  const out = [];
  let start = -1;
  for (let i = 0; i <= n; i += 1) {
    const g = i === n || isGutter[i];
    if (!g && start < 0) start = i;
    if (g && start >= 0) { out.push([start, i]); start = -1; }
  }
  const real = out.filter(([a, b]) => b - a >= 0.4 * (n / want)); // descarta lascas (ruído, borda da célula)
  return real.length === want ? real : null;
}

const nominal = (n, want) => Array.from({ length: want }, (_, i) => [Math.round((i * n) / want), Math.round(((i + 1) * n) / want)]);

/**
 * Acha a grade pelas calhas: uma coluna/linha é calha quando >= `fill` dos seus pixels estão a <= `tol` (por canal) do
 * fundo da folha. Eixo sem exatamente cols/rows faixas cai na grade nominal (divisão igual), marcado em `detected`.
 * @param {Uint8Array|Buffer} rgb  RGB de 8 bits, W*H*3
 * @returns {{ bg:number[], detected:{x:boolean, y:boolean}, cells:{x:number, y:number, w:number, h:number}[] }}
 */
export function detectGrid(rgb, W, H, cols, rows, { tol = 40, fill = 0.85 } = {}) {
  const bg = borderColour(rgb, W, H);
  const colHit = new Uint32Array(W);
  const rowHit = new Uint32Array(H);
  for (let y = 0; y < H; y += 1) for (let x = 0; x < W; x += 1) {
    const i = 3 * (y * W + x);
    if (Math.abs(rgb[i] - bg[0]) <= tol && Math.abs(rgb[i + 1] - bg[1]) <= tol && Math.abs(rgb[i + 2] - bg[2]) <= tol) { colHit[x] += 1; rowHit[y] += 1; }
  }
  const xs = spans(Array.from(colHit, (v) => v >= fill * H), W, cols);
  const ys = spans(Array.from(rowHit, (v) => v >= fill * W), H, rows);
  const cells = [];
  for (const [y0, y1] of ys ?? nominal(H, rows)) for (const [x0, x1] of xs ?? nominal(W, cols)) cells.push({ x: x0, y: y0, w: x1 - x0, h: y1 - y0 });
  return { bg, detected: { x: !!xs, y: !!ys }, cells };
}

/**
 * Caixa de recorte de uma célula: o maior quadrado centrado, encolhido em `inset` (fração do lado) para deixar de fora
 * a borda fina e a maior parte do canto arredondado. O resto do canto é repintado por quem recorta (gen_icon_art).
 */
export function cropBox(cell, inset = 0.05) {
  const side = Math.min(cell.w, cell.h);
  const s = Math.max(1, Math.round(side * (1 - 2 * inset)));
  return { x: cell.x + Math.round((cell.w - s) / 2), y: cell.y + Math.round((cell.h - s) / 2), s };
}

/** Cantos (0 = cima-esq, 1 = cima-dir, 2 = baixo-esq, 3 = baixo-dir) da caixa que ainda mostram o fundo da folha. */
export function gutterCorners(rgb, W, box, bg, tol = 40) {
  const pts = [[box.x, box.y], [box.x + box.s - 1, box.y], [box.x, box.y + box.s - 1], [box.x + box.s - 1, box.y + box.s - 1]];
  return pts.flatMap(([x, y], k) => ([0, 1, 2].every((c) => Math.abs(rgb[3 * (y * W + x) + c] - bg[c]) <= tol) ? [k] : []));
}

/** Manifesto de uma folha: célula → id, hash do prompt, custo real do gateway (rateado por célula no `cost_per_icon`). */
export function sheetManifest({ sheet, group, model, quality, cols, rows, aspect, prompt, cost, grid, cells, frame, hue }) {
  return {
    sheet, group, model, quality, cols, rows, aspect, ...(frame ? { frame: frame[0], hue_max_share: hue } : {}),
    prompt_hash: promptHash(prompt),
    cost_usd: cost,
    cost_per_icon_usd: cells.length ? Number((cost / cells.length).toFixed(6)) : 0,
    grid_detected: grid.detected,
    cells: cells.map((c, i) => ({ cell: i + 1, row: Math.floor(i / cols) + 1, col: (i % cols) + 1, id: c.id, ...(c.colour ? { dominant: c.colour[0], hue: c.colour[1] } : {}), subject_hash: sha(c.subject).slice(0, 16), box: cropBox(grid.cells[i]), ...(c.gate ? { gate: c.gate } : {}) })),
  };
}
