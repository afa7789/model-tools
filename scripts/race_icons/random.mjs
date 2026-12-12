// Ícone do "Random" (raça sorteada): um "?" furta-cor no mesmo motor/gramática dos 14 emblemas de raça.
// NÃO é uma raça (fica fora de registry.RACES): os 14 ícones e o `render.mjs --check` não mudam.
//
//   node scripts/race_icons/random.mjs   # → artifacts/race-icons/{svg/random.svg, png/random-512.png, png/random-64.png}
//
// Furta-cor sem degradê (a família é chapada): quatro tintas em faixas (ciano → magenta → ouro → violeta)
// cortando o gancho do "?", mais faíscas creme de brilho. Mesmos contornos pretos, chave creme e grão.
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {Sheet} from './engine.mjs';
import {GAME_URL} from '../../tools/game_root.mjs';

const OUT = new URL('artifacts/race-icons/', GAME_URL);

export const RANDOM = {
  key: 'random',
  name: 'Random',
  tones: [
    {name: 'Ciano Furta-Cor', hex: '#22D3EE'},
    {name: 'Magenta Furta-Cor', hex: '#E040C8'},
    {name: 'Ouro Furta-Cor', hex: '#FFC93C'},
    {name: 'Violeta Furta-Cor', hex: '#7B4DE8'},
  ],
};

const PI = Math.PI;
const BAND = {ink: 14, cut: 0, jitter: 2.6};
const CX = 512;
const CY = 380;
const R_IN = 128;
const R_OUT = 252;

// Faixa do gancho entre dois ângulos (anel de R_IN a R_OUT).
function hookBand(h, a0, a1, tone) {
  const steps = 8;
  const at = (i, r) => {
    const a = a0 + ((a1 - a0) * i) / steps;
    return [CX + Math.cos(a) * r, CY + Math.sin(a) * r];
  };
  const pts = [];
  for (let i = 0; i <= steps; i++) pts.push(at(i, R_OUT));
  for (let i = steps; i >= 0; i--) pts.push(at(i, R_IN));
  h.poly(pts, {...BAND, tone, cut: tone === 3 ? 20 : 0});
}

// Faísca de brilho: estrela de 4 pontas creme.
function spark(h, x, y, r) {
  const k = r * 0.28;
  h.poly([[x, y - r], [x + k, y - k], [x + r, y], [x + k, y + k], [x, y + r], [x - k, y + k], [x - r, y], [x - k, y - k]],
    {tone: 'paper', ink: 9, jitter: 1.6});
}

export function draw(h) {
  // gancho do "?": do lado esquerdo, por cima, até o fundo do círculo (a haste continua na última faixa)
  hookBand(h, PI * 1.02, PI * 1.28, 3);
  hookBand(h, PI * 1.28, PI * 1.6, 0);
  hookBand(h, PI * 1.6, PI * 2.0, 1);
  hookBand(h, PI * 2.0, PI * 2.5, 2);
  // haste e ponto
  h.poly([[CX - 62, CY + 236], [CX + 62, CY + 236], [CX + 62, CY + 400], [CX - 62, CY + 400]], {...BAND, tone: 2});
  h.circle(CX, CY + 540, 76, {tone: 1, ink: 14, cut: 0, jitter: 2.2});
  // brilho
  spark(h, 800, 150, 78);
  spark(h, 215, 600, 54);
}

export function build() {
  const sheet = new Sheet(RANDOM);
  draw(sheet);
  fs.mkdirSync(new URL('svg/', OUT), {recursive: true});
  fs.mkdirSync(new URL('png/', OUT), {recursive: true});
  const svg = new URL('svg/random.svg', OUT);
  fs.writeFileSync(svg, sheet.toSVG());
  for (const size of [512, 64]) {
    execFileSync('inkscape', ['--export-type=png', `--export-filename=${new URL(`png/random-${size}.png`, OUT).pathname}`, `--export-width=${size}`, svg.pathname], {stdio: 'ignore'});
  }
}

if (import.meta.url === `file://${process.argv[1]}`) build();
