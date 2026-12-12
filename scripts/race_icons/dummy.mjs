// Ícone do "Dummy" (Training Grounds, alpha15): boneco de treino de palha num poste, com alvo no peito, no mesmo
// motor/gramática dos 14 emblemas de raça. NÃO é uma raça (fica fora de registry.RACES): os 14 ícones e o
// `render.mjs --check` não mudam. Arte paramétrica própria (a geração por IA não teve crédito em 2026-11-14);
// troque por arte gerada quando houver: o id é `training.dummy` (tools/icon_art/specs.mjs).
//
//   node scripts/race_icons/dummy.mjs   # → artifacts/race-icons/{svg/dummy.svg, png/dummy-512.png, png/dummy-64.png}
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {Sheet} from './engine.mjs';
import {GAME_URL} from '../../tools/game_root.mjs';

const OUT = new URL('artifacts/race-icons/', GAME_URL);

export const DUMMY = {
  key: 'dummy',
  name: 'Dummy',
  tones: [
    {name: 'Palha', hex: '#D9A441'},
    {name: 'Madeira', hex: '#7A4B25'},
    {name: 'Alvo Vermelho', hex: '#C8321E'},
    {name: 'Aço', hex: '#8A9099'},
  ],
};

const CX = 512;

// X creme dos olhos costurados.
function stitch(h, x, y, r) {
  h.line(x - r, y - r, x + r, y + r, {tone: 'paper', width: 14, jitter: 1.2});
  h.line(x - r, y + r, x + r, y - r, {tone: 'paper', width: 14, jitter: 1.2});
}

export function draw(h) {
  // base de tábuas e poste
  h.poly([[300, 880], [724, 880], [770, 980], [254, 980]], {tone: 1, ink: 16, cut: 18, jitter: 2.4});
  h.poly([[CX - 44, 724], [CX + 44, 724], [CX + 44, 890], [CX - 44, 890]], {tone: 1, ink: 14, cut: 0, jitter: 2});
  // travessa dos braços, com tufos de palha nas pontas
  h.poly([[170, 400], [854, 400], [854, 476], [170, 476]], {tone: 1, ink: 14, cut: 16, jitter: 2.2});
  h.poly([[120, 380], [200, 350], [190, 430], [150, 500], [110, 460]], {tone: 0, ink: 12, cut: 0, jitter: 2.6});
  h.poly([[904, 380], [824, 350], [834, 430], [874, 500], [914, 460]], {tone: 0, ink: 12, cut: 0, jitter: 2.6});
  // corpo: saco de palha, cinto de aço e alvo
  h.poly([[342, 372], [682, 372], [716, 730], [308, 730]], {tone: 0, ink: 16, cut: 22, jitter: 2.8});
  h.poly([[314, 676], [710, 676], [714, 716], [310, 716]], {tone: 3, ink: 12, cut: 0, jitter: 2});
  h.circle(CX, 566, 104, {tone: 2, ink: 14, cut: 0, jitter: 1.4});
  h.ring(CX, 566, 66, {tone: 'paper', width: 24});
  // flecha cravada no peito
  h.line(596, 610, 800, 510, {tone: 3, width: 20, jitter: 1.6});
  h.poly([[790, 480], [870, 470], [830, 540], [790, 530]], {tone: 2, ink: 10, cut: 0, jitter: 1.4});
  // cabeça de pano com cara costurada
  h.circle(CX, 250, 112, {tone: 0, ink: 16, cut: 22, jitter: 2});
  stitch(h, 468, 232, 22);
  stitch(h, 556, 232, 22);
  h.line(458, 306, 566, 306, {tone: 'paper', width: 14, jitter: 1.2});
}

export function build() {
  const sheet = new Sheet(DUMMY);
  draw(sheet);
  fs.mkdirSync(new URL('svg/', OUT), {recursive: true});
  fs.mkdirSync(new URL('png/', OUT), {recursive: true});
  const svg = new URL('svg/dummy.svg', OUT);
  fs.writeFileSync(svg, sheet.toSVG());
  for (const size of [512, 64]) {
    execFileSync('inkscape', ['--export-type=png', `--export-filename=${new URL(`png/dummy-${size}.png`, OUT).pathname}`, `--export-width=${size}`, svg.pathname], {stdio: 'ignore'});
  }
}

if (import.meta.url === `file://${process.argv[1]}`) build();
