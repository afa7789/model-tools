// Kit da UI desenhado por código, pixel a pixel ("estêncil pintado": as formas, a paleta e o traço dos ícones de
// raça — chapas grandes, traço escuro, filete creme — com cada preenchimento sombreado em 3 degraus duros, luz de
// cima-esquerda, sem pontilhado). Gera assets/ui/skin0.png + skin.tsv. 1 pixel de arte = 2 px lógicos da UI
// (kSkinScale no UiSkinView.cpp). Sem dependências além do zlib do node. Mesma entrada => mesmos bytes.
//   CF_GAME=<castle_fight> node tools/ui_skin/draw_kit.mjs [--check] [--preview arquivo.png]   (no jogo: make ui-skin[-check])
// skin.tsv: id page x y w h left top right bottom tile outset
//   tile = 1: bordas e miolo do 9-slice repetem em vez de esticar; outset = sobra (px de arte) para fora do
//   retângulo pedido (arame de foco).
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { GAME } from '../game_root.mjs';

const root = GAME; // the game checkout (tools/game_root.mjs)
const outDir = path.join(root, 'assets', 'ui');

// --- paleta única (tons dos ícones de raça + rampas de 3 degraus) ---
const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16), 255];
const P = {
  none: [0, 0, 0, 0],
  ink: hex('#171717'),
  pit: hex('#0E0D0C'), deep: hex('#161514'),
  ironL: hex('#4A4744'), iron: hex('#2B2B2A'), ironD: hex('#1E1D1C'),
  brassL: hex('#B89048'), brass: hex('#8C6B33'), brassD: hex('#5A4420'),
  creamL: hex('#F4E9C8'), cream: hex('#E8D7AE'), creamD: hex('#C4AE7E'), creamX: hex('#9C8758'),
  amberL: hex('#FFD06A'), amber: hex('#FFB224'), amberD: hex('#C07E12'),
  steelL: hex('#7F9FCE'), steel: hex('#4C6FA4'), steelD: hex('#2D4874'), steelX: hex('#1B2A44'),
  rust: hex('#7E3420'), timberL: hex('#8A7352'), timber: hex('#6F5C42'), timberD: hex('#4A3C2A'),
  // peças tingidas pelo código (arame, preenchimento de barra, braçadeira): tons de cinza, o tema multiplica
  w3: hex('#FFFFFF'), w2: hex('#CFCFCF'), w1: hex('#8E8E8E'),
};

class Canvas {
  constructor(w, h) { this.w = w; this.h = h; this.d = new Uint8Array(w * h * 4); }
  px(x, y, c) {
    if (x < 0 || y < 0 || x >= this.w || y >= this.h) return this;
    this.d.set(c, (y * this.w + x) * 4);
    return this;
  }
  rect(x, y, w, h, c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.px(x + i, y + j, c); return this; }
  frame(x, y, w, h, c) { return this.rect(x, y, w, 1, c).rect(x, y + h - 1, w, 1, c).rect(x, y, 1, h, c).rect(x + w - 1, y, 1, h, c); }
  // chapa com 3 degraus: luz em cima/esquerda, sombra embaixo/direita, traço por fora
  slab(x, y, w, h, [l, m, d], cut = 0) {
    this.rect(x, y, w, h, P.ink).rect(x + 1, y + 1, w - 2, h - 2, m);
    this.rect(x + 1, y + 1, w - 2, 1, l).rect(x + 1, y + 1, 1, h - 2, l);
    this.rect(x + 1, y + h - 2, w - 2, 1, d).rect(x + w - 2, y + 1, 1, h - 2, d);
    for (let k = 0; k < cut; k++) for (const [cx, cy] of [[x + k, y], [x, y + k], [x + w - 1 - k, y], [x + w - 1, y + k], [x + k, y + h - 1], [x, y + h - 1 - k], [x + w - 1 - k, y + h - 1], [x + w - 1, y + h - 1 - k]]) this.px(cx, cy, P.none);
    return this;
  }
  bolt(x, y, [l, m, d]) { return this.rect(x, y, 3, 3, P.ink).px(x + 1, y + 1, m).px(x + 1, y, l).px(x, y + 1, l).px(x + 2, y + 1, d).px(x + 1, y + 2, d); }
  blit(src, x, y) { for (let j = 0; j < src.h; j++) for (let i = 0; i < src.w; i++) { const o = (j * src.w + i) * 4; if (src.d[o + 3]) this.px(x + i, y + j, src.d.subarray(o, o + 4)); } return this; }
}

const IRON = [P.ironL, P.iron, P.ironD];
const BRASS = [P.brassL, P.brass, P.brassD];
const CREAM = [P.creamL, P.cream, P.creamD];
const AMBER = [P.amberL, P.amber, P.amberD];
const TIMBER = [P.timberL, P.timber, P.timberD];
const WHITE = [P.w3, P.w2, P.w1];

const pieces = [];
const add = (id, canvas, insets = [0, 0, 0, 0], tile = 0, outset = 0) => pieces.push({ id, canvas, insets, tile, outset });
const alias = (id, of) => { const p = pieces.find((q) => q.id === of); pieces.push({ ...p, id }); };

// --- molduras ---
// Pesada: chapa de ferro de 5 px com grampo de latão grande em cada canto; miolo escuro liso (texto legível).
function heavyFrame(fill) {
  const s = 28, c = new Canvas(s, s);
  c.rect(0, 0, s, s, P.ink).rect(1, 1, s - 2, s - 2, P.iron);
  c.rect(1, 1, s - 2, 1, P.ironL).rect(1, 1, 1, s - 2, P.ironL).rect(1, s - 2, s - 2, 1, P.ironD).rect(s - 2, 1, 1, s - 2, P.ironD);
  c.rect(4, 4, s - 8, s - 8, P.ink).rect(5, 5, s - 10, s - 10, fill);
  if (fill !== P.none) c.rect(5, 5, s - 10, 1, P.pit).rect(5, 5, 1, s - 10, P.pit); // sombra interna do rebaixo
  for (const [x, y] of [[0, 0], [s - 9, 0], [0, s - 9], [s - 9, s - 9]]) { c.slab(x, y, 9, 9, BRASS, 1); c.bolt(x + 3, y + 3, IRON); }
  return c;
}
add('panel.dialog', heavyFrame(P.deep), [10, 10, 10, 10], 1);
alias('panel.selection', 'panel.dialog');
alias('menu.panel', 'panel.dialog');
add('frame.hollow', heavyFrame(P.none), [10, 10, 10, 10], 1);

// Fina: para células pequenas da HUD (recursos, tooltip, pílulas): traço, filete de latão, traço.
function thinFrame(rim, fill) {
  const s = 12, c = new Canvas(s, s);
  c.rect(0, 0, s, s, P.ink).rect(1, 1, s - 2, s - 2, rim[1]);
  c.rect(1, 1, s - 2, 1, rim[0]).rect(1, 1, 1, s - 2, rim[0]).rect(1, s - 2, s - 2, 1, rim[2]).rect(s - 2, 1, 1, s - 2, rim[2]);
  c.rect(2, 2, s - 4, s - 4, P.ink).rect(3, 3, s - 6, s - 6, fill);
  return c;
}
add('panel.band', thinFrame(IRON, P.deep), [4, 4, 4, 4], 1);
add('panel.tooltip', thinFrame(BRASS, P.deep), [4, 4, 4, 4], 1);
alias('panel.pill', 'panel.tooltip');
add('chip', thinFrame(IRON, P.iron), [4, 4, 4, 4], 1);
add('row.band', thinFrame([P.ironD, P.ironD, P.pit], P.ironD), [4, 4, 4, 4], 1);

// Papel: encarte creme com cantos cortados, luz em cima e sombra dupla embaixo (folha solta sobre o ferro).
function paper() {
  const s = 16, c = new Canvas(s, s);
  c.slab(0, 0, s, s, CREAM, 2);
  c.rect(2, s - 3, s - 4, 1, P.creamD).rect(s - 3, 2, 1, s - 4, P.creamD);
  return c;
}
add('panel.paper', paper(), [5, 5, 5, 5], 1);
alias('tooltip.slip', 'panel.paper');

// --- botões (3 degraus + parafuso em cada ponta) ---
function plate(ramp, boltRamp, pressed = false) {
  const w = 24, h = 14, c = new Canvas(w, h);
  c.slab(0, 0, w, h, pressed ? [ramp[2], ramp[1], ramp[0]] : ramp, 1);
  if (!pressed) c.rect(1, h - 3, w - 2, 1, ramp[2]);
  c.bolt(3, 5, boltRamp).bolt(w - 6, 5, boltRamp);
  return c;
}
add('menu.button', plate(CREAM, [P.creamX, P.creamX, P.ink]), [8, 4, 8, 5], 0);
// Principal: laje âmbar pesada (traço de 2 px de arte, lábio de sombra de 3 px embaixo, 4 rebites de latão nos
// cantos, dentro das células de canto do 9-slice para não esticarem). Mínimo 28 px lógicos de altura; a tela
// da raça usa 56+. `ramp` / `seam`: o esmalte e o friso acima do lábio (âmbar e ferrugem; aço no Jogar online).
function slabPlate([l, m, d] = AMBER, seam = P.rust) {
  const w = 28, h = 18, c = new Canvas(w, h);
  c.rect(0, 0, w, h, P.ink);
  for (const [x, y] of [[0, 0], [w - 1, 0], [0, h - 1], [w - 1, h - 1]]) c.px(x, y, P.none);
  c.rect(2, 2, w - 4, h - 4, m).rect(2, 2, w - 4, 2, l).rect(2, 2, 2, h - 6, l);
  c.rect(w - 4, 4, 2, h - 8, d).rect(2, h - 6, w - 4, 1, seam).rect(2, h - 5, w - 4, 3, d);
  for (const [x, y] of [[4, 3], [w - 7, 3], [4, h - 8], [w - 7, h - 8]]) c.bolt(x, y, BRASS);
  return c;
}
add('menu.primary', slabPlate(), [10, 6, 10, 8], 0);
add('button.secondary', plate(IRON, BRASS), [8, 4, 8, 5], 0);
add('button.down', plate(CREAM, [P.creamX, P.creamX, P.ink], true), [8, 4, 8, 5], 0);

// --- slots do command card (poço rebaixado com aro) ---
function slot(rim, hatch = false) {
  const s = 22, c = new Canvas(s, s);
  c.slab(0, 0, s, s, rim, 1).rect(3, 3, s - 6, s - 6, P.ink).rect(4, 4, s - 8, s - 8, P.deep);
  c.rect(4, 4, s - 8, 1, P.pit).rect(4, 4, 1, s - 8, P.pit);
  if (hatch) for (let k = -s; k < s; k += 4) for (let i = 0; i < s; i++) { const x = 4 + i, y = 4 + i + k; if (x < s - 4 && y >= 4 && y < s - 4) c.px(x, y, P.iron); }
  return c;
}
add('slot.idle', slot(IRON));
add('slot.empty', slot([P.iron, P.ironD, P.pit]));
add('slot.selected', slot(AMBER));
add('slot.disabled', slot([P.iron, P.ironD, P.pit], true));
alias('button.square', 'slot.idle');

// --- barras ---
{ // calha com tampa de latão nas pontas
  const c = new Canvas(20, 10);
  c.rect(0, 1, 20, 8, P.ink).rect(1, 2, 18, 6, P.pit);
  c.slab(0, 0, 5, 10, BRASS).slab(15, 0, 5, 10, BRASS);
  add('bar.frame', c, [5, 2, 5, 2], 1);
}
{ // preenchimento em blocos (cinza: o tema tinge), com luz em cima e sombra embaixo
  const c = new Canvas(6, 6);
  c.rect(0, 0, 5, 6, P.w2).rect(0, 0, 5, 1, P.w3).rect(0, 5, 5, 1, P.w1).rect(4, 1, 1, 4, P.w1);
  add('bar.fill', c, [0, 0, 0, 0], 1);
}
{ // cápsula de bala: ponto cheio (cinza, tingido pelo código) / vazio das barras de 0 a 10
  const shell = (ramp, on) => {
    const c = new Canvas(6, 11);
    c.rect(1, 0, 4, 11, P.ink).rect(0, 8, 6, 3, P.ink);
    if (on) c.rect(2, 1, 2, 7, ramp[1]).px(2, 1, ramp[0]).rect(2, 2, 1, 5, ramp[0]).rect(3, 6, 1, 2, ramp[2]).rect(1, 9, 4, 1, ramp[2]).px(1, 9, ramp[0]);
    else c.rect(2, 1, 2, 7, P.deep).rect(1, 9, 4, 1, P.deep);
    return c;
  };
  add('pip.full', shell(WHITE, true)); // cinza: o código tinge com a cor da raça
  add('pip.empty', shell(BRASS, false));
}

// --- arame farpado (cinza: tingido pelo tema; âmbar no foco, cor da raça no jogo) ---
// Uma farpa: nó de 3x3 no fio com quatro pontas em X.
function barb(c, x, y) {
  c.rect(x - 1, y - 1, 3, 3, P.w3).px(x, y, P.w2);
  for (const [dx, dy] of [[-2, -2], [2, -2], [-2, 2], [2, 2]]) c.px(x + dx, y + dy, P.w3);
  for (const [dx, dy] of [[-3, -3], [3, 3]]) c.px(x + dx, y + dy, P.w2);
  return c;
}
{ // moldura de foco: fio no meio de uma faixa de 7 px, farpa a cada 12, nó em cada canto
  const band = 7, tile = 12, s = band * 2 + tile, c = new Canvas(s, s), m = 3;
  c.rect(m, m, s - 2 * m, 1, P.w2).rect(m, s - 1 - m, s - 2 * m, 1, P.w2).rect(m, m, 1, s - 2 * m, P.w2).rect(s - 1 - m, m, 1, s - 2 * m, P.w2);
  barb(c, band + tile / 2, m); barb(c, band + tile / 2, s - 1 - m); barb(c, m, band + tile / 2); barb(c, s - 1 - m, band + tile / 2);
  for (const [x, y] of [[m, m], [s - 1 - m, m], [m, s - 1 - m], [s - 1 - m, s - 1 - m]]) c.rect(x - 2, y - 2, 5, 5, P.ink).rect(x - 1, y - 1, 3, 3, P.w3).px(x, y, P.w1);
  add('wire.focus', c, [band, band, band, band], 1, 4);
}
{ // filete: fio horizontal repetível com farpa, e a estaca das pontas
  const c = new Canvas(28 + 2 * 6, 9); // farpa a cada 28 px de arte: poucas e legíveis
  c.rect(0, 4, c.w, 1, P.w2);
  barb(c, 6 + 14, 4);
  for (const x of [0, c.w - 6]) { c.rect(x, 0, 6, 9, P.none); }
  const cap = (x) => c.rect(x + 1, 0, 4, 9, P.ink).rect(x + 2, 1, 2, 7, P.w2).px(x + 2, 1, P.w3).rect(x + 2, 2, 1, 5, P.w3).rect(x + 3, 6, 1, 2, P.w1);
  cap(0); cap(c.w - 6);
  add('wire.rule', c, [6, 0, 6, 0], 1);
}
{ const c = new Canvas(7, 7); barb(c, 3, 3); add('marker.barb', c); }

// --- controles ---
{ // chave-faca: base de madeira, lâmina de latão deitada (off) ou levantada no contato (on)
  const sw = (on) => {
    const c = new Canvas(22, 12);
    c.slab(0, 4, 22, 8, TIMBER, 1).bolt(2, 6, BRASS).bolt(17, 6, BRASS);
    if (on) c.rect(4, 6, 14, 3, P.ink).rect(5, 7, 12, 1, P.amberL).px(18, 7, P.amber);
    else { for (let i = 0; i < 12; i++) c.rect(4 + i, 8 - Math.floor(i / 2), 2, 2, P.ink); for (let i = 0; i < 11; i++) c.px(5 + i, 8 - Math.floor(i / 2), P.brassL); }
    return c;
  };
  add('toggle.on', sw(true));
  add('toggle.off', sw(false));
}
{ // trilho e botão do controle deslizante
  const c = new Canvas(12, 6); c.rect(0, 1, 12, 4, P.ink).rect(1, 2, 10, 2, P.iron).rect(1, 2, 10, 1, P.ironL);
  add('slider.track', c, [2, 0, 2, 0], 1);
  const k = new Canvas(7, 12); k.slab(0, 0, 7, 12, BRASS, 1).rect(3, 3, 1, 6, P.ink);
  add('slider.knob', k);
}
{ // barra de rolagem: cano vertical e volante de válvula
  const c = new Canvas(8, 12); c.rect(1, 0, 6, 12, P.ink).rect(2, 0, 4, 12, P.ironD).rect(2, 0, 1, 12, P.iron);
  add('scroll.track', c, [0, 2, 0, 2], 1);
  const v = new Canvas(8, 14); v.slab(0, 0, 8, 14, BRASS, 1).rect(2, 4, 4, 1, P.ink).rect(2, 6, 4, 1, P.ink).rect(2, 8, 4, 1, P.ink);
  add('scroll.thumb', v, [0, 3, 0, 3], 0);
}
{ // braçadeira de time / jogador (cinza: tingida)
  const c = new Canvas(8, 8); c.slab(0, 0, 8, 8, WHITE);
  add('swatch', c);
}
{ // lâmpada de estado
  const lamp = (ramp) => { const c = new Canvas(8, 8); c.slab(0, 0, 8, 8, BRASS, 2).rect(2, 2, 4, 4, P.ink).rect(3, 3, 2, 2, ramp[1]).px(3, 3, ramp[0]); return c; };
  add('lamp.on', lamp(AMBER));
  add('lamp.off', lamp([P.iron, P.ironD, P.pit]));
}
{ // selo de cera do carimbo
  const c = new Canvas(12, 12);
  c.slab(1, 1, 10, 10, [P.amberL, P.rust, P.ink], 2).rect(4, 4, 4, 4, P.rust).frame(3, 3, 6, 6, P.amberD);
  add('badge.seal', c);
}
{ // riscos de giz (1 a 5) para contagens
  for (let n = 1; n <= 5; n++) {
    const c = new Canvas(12, 10);
    for (let i = 0; i < Math.min(n, 4); i++) c.rect(1 + i * 3, 1, 1, 8, P.cream).px(1 + i * 3, 1, P.creamD);
    if (n === 5) for (let i = 0; i < 12; i++) c.px(i, 7 - Math.floor(i / 2), P.creamL);
    add(`tally.${n}`, c);
  }
}
{ // cartão de ponto (progresso do carregamento): papel com faixa e furos; o furo cheio é desenhado pelo código
  const c = new Canvas(40, 22);
  c.slab(0, 0, 40, 22, CREAM, 2).rect(2, 3, 36, 3, P.rust).rect(2, 3, 36, 1, P.amberD);
  for (let i = 0; i < 8; i++) c.rect(4 + i * 4, 12, 2, 5, P.creamD);
  add('card.timecard', c);
  const hole = new Canvas(2, 5); hole.rect(0, 0, 2, 5, P.ink);
  add('card.punch', hole);
}
{ // cursor: seta creme com traço
  const c = new Canvas(11, 14);
  const rows = ['#..........', '##.........', '#o#........', '#oo#.......', '#ooo#......', '#oooo#.....', '#ooooo#....', '#oooooo#...', '#ooooooo#..', '#oooo#####.', '#oo#oo#....', '#o#.#oo#...', '##..#oo#...', '.....##....'];
  rows.forEach((r, y) => [...r].forEach((ch, x) => { if (ch === '#') c.px(x, y, P.ink); if (ch === 'o') c.px(x, y, x < 2 ? P.creamL : P.cream); }));
  add('cursor', c);
  const g = new Canvas(11, 14); rows.forEach((r, y) => [...r].forEach((ch, x) => { if (ch === '#') g.px(x, y, P.ink); if (ch === 'o') g.px(x, y, x < 2 ? P.amberL : P.amber); }));
  add('cursor.shop', g);
}

// --- marcas da tela de fim: coroa do vencedor e medalhas de 1º/2º/3º (no fim da lista: o resto do atlas não
// muda de lugar) ---
const pix = (rows, ink) => {
  const c = new Canvas(rows[0].length, rows.length);
  rows.forEach((r, y) => [...r].forEach((ch, x) => { if (ink[ch]) c.px(x, y, ink[ch]); }));
  return c;
};
const GOLD = { L: hex('#F6DA82'), M: hex('#D9A93C'), D: hex('#8C6B33') };
{ // coroa: três pontas, faixa com três pedras
  const rows = [
    '.#....#....#.',
    '#L#..#L#..#L#',
    '#M#..#M#..#M#',
    '#MM##MLM##MD#',
    '#MMMMMMMMMMD#',
    '#LLLLLLLLLLD#',
    '#MrMMMrMMMrD#',
    '#DDDDDDDDDDD#',
    '.###########.',
  ];
  add('mark.crown', pix(rows, { '#': P.ink, L: GOLD.L, M: GOLD.M, D: GOLD.D, r: hex('#B8322E') }));
}
{ // medalha: fita listrada (ferrugem e creme) e o disco em 3 degraus com o relevo de uma estrela
  const rows = [
    '.########.',
    '.#rrccrr#.',
    '.#rrccrr#.',
    '..#rccr#..',
    '...#cc#...',
    '..######..',
    '.#LLLMMM#.',
    '#LLMLLMMD#',
    '#LMLLLLMD#',
    '#LMMLLMMD#',
    '#MMLMMLDD#',
    '.#MMMDDD#.',
    '..######..',
  ];
  const medal = (L, M, D) => pix(rows, { '#': P.ink, L: hex(L), M: hex(M), D: hex(D), r: P.rust, c: P.cream });
  add('mark.medal1', medal('#F6DA82', '#D9A93C', '#8C6B33'));
  add('mark.medal2', medal('#ECEAE4', '#B4B2AC', '#6E6C68'));
  add('mark.medal3', medal('#E8A878', '#B0703E', '#6E3E20'));
}

// A laje principal em aço (Jogar online: a mesma peça do Jogar, sem o âmbar, que é um por tela). No fim da lista:
// as peças de antes não mudam de lugar no atlas.
add('menu.primary.steel', slabPlate([P.steelL, P.steel, P.steelD], P.steelX), [10, 6, 10, 8], 0);

// --- empacota ---
function crc32(buf) { let c, crc = ~0; for (let n = 0; n < buf.length; n++) { c = (crc ^ buf[n]) & 0xff; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; crc = (crc >>> 8) ^ c; } return ~crc >>> 0; }
function png(canvas) {
  const chunk = (type, data) => { const len = Buffer.alloc(4); len.writeUInt32BE(data.length); const body = Buffer.concat([Buffer.from(type), data]); const crc = Buffer.alloc(4); crc.writeUInt32BE(crc32(body)); return Buffer.concat([len, body, crc]); };
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(canvas.w, 0); ihdr.writeUInt32BE(canvas.h, 4); ihdr[8] = 8; ihdr[9] = 6;
  const raw = Buffer.alloc((canvas.w * 4 + 1) * canvas.h);
  for (let y = 0; y < canvas.h; y++) Buffer.from(canvas.d.buffer, y * canvas.w * 4, canvas.w * 4).copy(raw, y * (canvas.w * 4 + 1) + 1);
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', ihdr), chunk('IDAT', zlib.deflateSync(raw, { level: 9 })), chunk('IEND', Buffer.alloc(0))]);
}

function build() {
  const W = 256, PAD = 2, placed = new Map();
  let x = PAD, y = PAD, shelf = 0;
  for (const p of pieces) {
    if (placed.has(p.canvas)) continue;
    if (x + p.canvas.w + PAD > W) { x = PAD; y += shelf + PAD; shelf = 0; }
    placed.set(p.canvas, [x, y]);
    x += p.canvas.w + PAD; shelf = Math.max(shelf, p.canvas.h);
  }
  const H = 2 ** Math.ceil(Math.log2(y + shelf + PAD));
  const atlas = new Canvas(W, H);
  for (const [c, [ax, ay]] of placed) atlas.blit(c, ax, ay);
  const head = ['# Atlas de skin da UI (gerado por tools/ui_skin/draw_kit.mjs do model-tools, make ui-skin no jogo; não editar à mão).', '# id\tpage\tx\ty\tw\th\tleft\ttop\tright\tbottom\ttile\toutset', '#page 0 skin0.png'];
  const rows = pieces.map((p) => [p.id, 0, ...placed.get(p.canvas), p.canvas.w, p.canvas.h, ...p.insets, p.tile, p.outset].join('\t'));
  return { png: png(atlas), tsv: [...head, ...rows, ''].join('\n'), atlas };
}

const sha = (b) => crypto.createHash('sha1').update(b).digest('hex');
const out = build();
const args = process.argv.slice(2);
if (args.includes('--check')) {
  const bad = [['skin0.png', out.png], ['skin.tsv', Buffer.from(out.tsv)]].filter(([f, b]) => !fs.existsSync(path.join(outDir, f)) || sha(fs.readFileSync(path.join(outDir, f))) !== sha(b));
  if (bad.length) { console.error(`skin desatualizada: ${bad.map(([f]) => f).join(', ')} (rode make ui-skin no jogo)`); process.exit(1); }
  console.log('skin ok');
} else {
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(path.join(outDir, 'skin0.png'), out.png);
  fs.writeFileSync(path.join(outDir, 'skin.tsv'), out.tsv);
  const at = args.indexOf('--preview');
  if (at >= 0) fs.writeFileSync(args[at + 1], out.png);
  console.log(`skin: ${pieces.length} peças, ${out.atlas.w}x${out.atlas.h} -> ${path.relative(root, outDir)}`);
}
