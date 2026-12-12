// Motor de desenho dos ícones de raça — SVG dieselpunk dark-fantasy ("Século do Óleo").
//
// Contrato CONGELADO: 14 módulos em `races/<key>.mjs` desenham o emblema chamando os
// primitivos da classe `Sheet`. O motor cuida de tudo que dá o estilo:
//   · fundo escuro (near-black) — sem texto, sem moldura, foco total no emblema
//   · cada tinta é uma CHAPA com desregistro próprio (misregistration) e impressão dupla
//   · contornos re-traçados (a linha preta nunca casa com o preenchimento)
//   · grão/irregularidade de impressão aplicados ao próprio desenho
// Determinístico: mesma `key` → mesmos bytes. Só builtins do Node.
//
// O emblema é CENTRADO E ESCALADO automaticamente para preencher o quadrado
// (auto-fit em toSVG): o módulo desenha em qualquer escala/posição dentro de EMBLEM.

import {createHash} from 'node:crypto';

export const CANVAS = 1024;
export const PAPER = '#E8D7AE'; // tinta clara de knockout (não é mais o fundo)
export const BG = '#121110'; // fundo do ícone: near-black
export const INK = '#171717';
// Caixa segura do desenho: margem mínima (32px) para o emblema usar quase todo o
// quadrado — cada pixel de margem é pixel roubado da legibilidade a 64px.
export const EMBLEM = {minX: 32, maxX: 992, minY: 32, maxY: 992, cx: 512, cy: 512};

const TONE_KEYS = ['0', '1', '2', '3'];
// Escala de auto-fit do exemplar aprovado (undead.mjs): o peso visual do traço de
// toda a família é travado nesta escala, ver Sheet::_strokes.
const STROKE_REF = 1.5;

export function seedOf(str) {
  return parseInt(createHash('sha1').update(str).digest('hex').slice(0, 8), 16) >>> 0;
}

export function makeRng(seed) {
  let s = seed >>> 0;
  const f = () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  return {
    f,
    range: (a, b) => a + f() * (b - a),
    int: (a, b) => Math.floor(a + f() * (b - a + 1)),
    pick: (arr) => arr[Math.floor(f() * arr.length)],
    chance: (p) => f() < p,
  };
}

const r1 = (n) => Math.round(n * 10) / 10;

// Quebra cada segmento em passos de ~`seg` px e desloca os pontos — é o que transforma
// uma reta matemática em traço de mão. Pontos são deslocados sempre (inclusive o 1º).
function roughen(pts, rng, amt, seg) {
  if (amt <= 0) return pts.map(([x, y]) => [x, y]);
  const out = [];
  const n = pts.length;
  const last = pts[n - 1][0] === pts[0][0] && pts[n - 1][1] === pts[0][1] ? n - 1 : n;
  for (let i = 0; i < last; i++) {
    const [x1, y1] = pts[i];
    const [x2, y2] = pts[(i + 1) % n];
    const steps = Math.max(2, Math.round(Math.hypot(x2 - x1, y2 - y1) / seg));
    for (let k = 0; k < steps; k++) {
      const t = k / steps;
      out.push([x1 + (x2 - x1) * t + rng.range(-amt, amt), y1 + (y2 - y1) * t + rng.range(-amt, amt)]);
    }
  }
  if (last === n) out.push([pts[n - 1][0] + rng.range(-amt, amt), pts[n - 1][1] + rng.range(-amt, amt)]);
  return out;
}

function pathOf(pts, close) {
  const body = pts.map(([x, y], i) => `${i ? 'L' : ''}${r1(x)} ${r1(y)}`).join(' ');
  return `M${body}${close ? 'Z' : ''}`;
}

function polylinePoints(cx, cy, rx, ry, a0, a1, steps, wobble, rng) {
  const out = [];
  for (let i = 0; i <= steps; i++) {
    const a = a0 + ((a1 - a0) * i) / steps;
    const w = wobble ? rng.range(-wobble, wobble) : 0;
    out.push([cx + Math.cos(a) * (rx + w), cy + Math.sin(a) * (ry + w)]);
  }
  return out;
}

/**
 * Um ícone dieselpunk. Ordem de impressão: fundo escuro → chapas de tinta (0,1,2) →
 * knockouts claros → chapa preta → grão. Sem moldura, sem texto: só o emblema.
 */
export class Sheet {
  constructor(spec) {
    this.spec = spec;
    this.rng = makeRng(seedOf(spec.key));
    const r = this.rng;
    this.plateOff = [0, 1, 2, 3].map(() => [r.range(-7, 7), r.range(-7, 7)]);
    this.inkOff = [r.range(-2, 2), r.range(-2, 2)];
    this.groups = {0: [], 1: [], 2: [], 3: [], paper: [], ink: []};
    this.defs = [];
    this.bbox = {minX: Infinity, minY: Infinity, maxX: -Infinity, maxY: -Infinity};
  }

  color(tone) {
    if (tone === 'ink') return INK;
    if (tone === 'paper') return PAPER;
    const t = this.spec.tones[tone];
    if (!t) throw new Error(`${this.spec.key}: tom inexistente ${tone}`);
    return t.hex;
  }

  _track(pts) {
    for (const [x, y] of pts) {
      if (x < this.bbox.minX) this.bbox.minX = x;
      if (x > this.bbox.maxX) this.bbox.maxX = x;
      if (y < this.bbox.minY) this.bbox.minY = y;
      if (y > this.bbox.maxY) this.bbox.maxY = y;
    }
  }

  _push(tone, markup) {
    const key = tone === 'ink' ? 'ink' : tone === 'paper' ? 'paper' : String(tone);
    if (!TONE_KEYS.includes(key) && key !== 'ink' && key !== 'paper') {
      throw new Error(`${this.spec.key}: tom inválido ${tone}`);
    }
    this.groups[key].push(markup);
  }

  /** Contorno preto re-traçado sobre os mesmos pontos (nunca casa com o preenchimento). */
  _outline(points, o) {
    const width = o.ink ?? 0;
    if (!width) return;
    const pts = roughen(points, this.rng, o.jitter ?? 3.2, o.seg ?? 26);
    this._push('ink', `<path d="${pathOf(pts, o.close ?? true)}" fill="none" stroke="${INK}" stroke-width="${r1(width)}" stroke-linejoin="round" stroke-linecap="round"/>`);
  }

  /** Polígono fechado preenchido (o primitivo principal dos emblemas).
   *  `cut: largura` desenha uma chave creme por baixo do preenchimento. Obrigatório
   *  em massa escura encostada no fundo: sem ela some no near-black a 64px. */
  poly(points, o = {}) {
    const pts = roughen(points, this.rng, o.jitter ?? 3.2, o.seg ?? 26);
    this._track(pts);
    const d = pathOf(pts, true);
    if (o.cut) this._push(o.tone ?? 0, `<path d="${d}" fill="none" stroke="${PAPER}" stroke-width="${r1(o.cut)}" stroke-linejoin="round"/>`);
    this._push(o.tone ?? 0, `<path d="${d}" fill="${this.color(o.tone ?? 0)}"/>`);
    this._outline(points, {...o, close: true});
    return this;
  }

  circle(cx, cy, r, o = {}) {
    const steps = Math.max(16, Math.round(r * 0.8));
    const pts = polylinePoints(cx, cy, r, r, 0, Math.PI * 2, steps, o.wobble ?? r * 0.035, this.rng);
    return this.poly(pts, {tone: 0, ink: 3, jitter: 1.1, seg: 60, ...o});
  }

  ellipse(cx, cy, rx, ry, o = {}) {
    const steps = Math.max(16, Math.round(Math.max(rx, ry) * 0.8));
    const pts = polylinePoints(cx, cy, rx, ry, 0, Math.PI * 2, steps, o.wobble ?? Math.max(rx, ry) * 0.035, this.rng);
    return this.poly(pts, {tone: 0, ink: 3, jitter: 1.1, seg: 60, ...o});
  }

  /** Anel traçado (não preenchido). */
  ring(cx, cy, r, o = {}) {
    const steps = Math.max(16, Math.round(r * 0.8));
    const pts = polylinePoints(cx, cy, r, r, 0, Math.PI * 2, steps, o.wobble ?? r * 0.03, this.rng);
    this._track(pts);
    const d = pathOf(pts, false);
    const w = r1(o.width ?? 8);
    if (o.cut) this._push(o.tone ?? 'ink', `<path d="${d}" fill="none" stroke="${PAPER}" stroke-width="${r1(w + o.cut)}" stroke-linecap="round"/>`);
    this._push(o.tone ?? 'ink', `<path d="${d}" fill="none" stroke="${this.color(o.tone ?? 'ink')}" stroke-width="${w}" stroke-linecap="round"/>`);
    return this;
  }

  line(x1, y1, x2, y2, o = {}) {
    const pts = roughen([[x1, y1], [x2, y2]], this.rng, o.jitter ?? 2.6, o.seg ?? 24);
    this._track(pts);
    const d = pathOf(pts, false);
    const w = r1(o.width ?? 8);
    if (o.cut) this._push(o.tone ?? 'ink', `<path d="${d}" fill="none" stroke="${PAPER}" stroke-width="${r1(w + o.cut)}" stroke-linecap="round"/>`);
    this._push(o.tone ?? 'ink', `<path d="${d}" fill="none" stroke="${this.color(o.tone ?? 'ink')}" stroke-width="${w}" stroke-linecap="round"/>`);
    return this;
  }

  rect(x, y, w, h, o = {}) {
    return this.poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], o);
  }

  /** Arco traçado, ângulos em radianos (0 = direita, sentido horário na tela). */
  arc(cx, cy, r, a0, a1, o = {}) {
    const steps = Math.max(8, Math.round((Math.abs(a1 - a0) * r) / 22));
    const pts = polylinePoints(cx, cy, r, r, a0, a1, steps, o.wobble ?? 1.2, this.rng);
    this._track(pts);
    const d = pathOf(pts, false);
    const w = r1(o.width ?? 8);
    if (o.cut) this._push(o.tone ?? 'ink', `<path d="${d}" fill="none" stroke="${PAPER}" stroke-width="${r1(w + o.cut)}" stroke-linecap="round"/>`);
    this._push(o.tone ?? 'ink', `<path d="${d}" fill="none" stroke="${this.color(o.tone ?? 'ink')}" stroke-width="${w}" stroke-linecap="round"/>`);
    return this;
  }

  /** Fatia de pizza preenchida (aceita `cut` como o poly). */
  wedge(cx, cy, r, a0, a1, o = {}) {
    const steps = Math.max(8, Math.round((Math.abs(a1 - a0) * r) / 22));
    const pts = [[cx, cy], ...polylinePoints(cx, cy, r, r, a0, a1, steps, o.wobble ?? 1.4, this.rng)];
    this._track(pts);
    const d = pathOf(pts, true);
    if (o.cut) this._push(o.tone ?? 0, `<path d="${d}" fill="none" stroke="${PAPER}" stroke-width="${r1(o.cut)}" stroke-linejoin="round"/>`);
    this._push(o.tone ?? 0, `<path d="${d}" fill="${this.color(o.tone ?? 0)}"/>`);
    this._outline(pts, {...o, close: true, jitter: o.jitter ?? 2.4});
    return this;
  }

  /** Hachura de mão dentro de um retângulo (recortada por clipPath). */
  hatch(x, y, w, h, o = {}) {
    const gap = o.gap ?? 14;
    const angle = ((o.angle ?? 35) * Math.PI) / 180;
    const cx = x + w / 2;
    const cy = y + h / 2;
    const diag = Math.hypot(w, h);
    const n = Math.max(2, Math.round(diag / gap));
    const id = `h${this.defs.length}`;
    this.defs.push(`<clipPath id="${id}"><rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}"/></clipPath>`);
    const lines = [];
    for (let i = -n; i <= n; i++) {
      const t = i * gap;
      const p = [
        [cx + Math.cos(angle + Math.PI / 2) * t - Math.cos(angle) * diag, cy + Math.sin(angle + Math.PI / 2) * t - Math.sin(angle) * diag],
        [cx + Math.cos(angle + Math.PI / 2) * t + Math.cos(angle) * diag, cy + Math.sin(angle + Math.PI / 2) * t + Math.sin(angle) * diag],
      ];
      const pts = roughen(p, this.rng, o.jitter ?? 2.2, 22);
      // não entra no bbox: a hachura é recortada pelo clipPath do retângulo
      lines.push(`<path d="${pathOf(pts, false)}" fill="none" stroke="${this.color(o.tone ?? 'ink')}" stroke-width="${r1(o.width ?? 3.5)}" stroke-linecap="round"/>`);
    }
    this._push(o.tone ?? 'ink', `<g clip-path="url(#${id})">${lines.join('')}</g>`);
    return this;
  }

  /** Caixa ocupada pelo desenho (só o emblema). */
  bounds() {
    const b = this.bbox;
    return Number.isFinite(b.minX) ? {...b, w: b.maxX - b.minX, h: b.maxY - b.minY} : null;
  }

  outOfBounds() {
    const b = this.bounds();
    if (!b) return false;
    return b.minX < EMBLEM.minX || b.maxX > EMBLEM.maxX || b.minY < EMBLEM.minY || b.maxY > EMBLEM.maxY;
  }

  // ---- montagem ----------------------------------------------------------

  _plate(tone, rng) {
    const body = this.groups[tone].join('');
    if (!body) return '';
    const [dx, dy] = this.plateOff[tone];
    const ghost = `<g transform="translate(${r1(dx * 1.8)},${r1(dy * 1.8)})" opacity="0.4">${body}</g>`;
    return `<g opacity="0.94"><g transform="translate(${r1(dx)},${r1(dy)})">${body}</g>${ghost}</g>`;
  }

  _inkPlate() {
    const body = this.groups.ink.join('');
    if (!body) return '';
    const [dx, dy] = this.inkOff;
    return `<g transform="translate(${r1(dx)},${r1(dy)})">${body}</g>`;
  }

  /**
   * Auto-fit: centra o emblema em EMBLEM e o escala uniformemente para preencher a
   * caixa (máx. 1.6×). O desenho vira o ícone inteiro, sem moldura e sem texto.
   */
  _fit() {
    const b = this.bounds();
    if (!b) return {open: '', close: '', s: 1};
    const bw = Math.max(b.w, 1);
    const bh = Math.max(b.h, 1);
    const boxW = EMBLEM.maxX - EMBLEM.minX;
    const boxH = EMBLEM.maxY - EMBLEM.minY;
    const s = Math.min(boxW / bw, boxH / bh, 1.6);
    const tx = EMBLEM.cx - s * (b.minX + b.maxX) / 2;
    const ty = EMBLEM.cy - s * (b.minY + b.maxY) / 2;
    return {open: `<g transform="translate(${r1(tx)} ${r1(ty)}) scale(${s.toFixed(4)})">`, close: '</g>', s};
  }

  /**
   * Peso de traço travado na escala do exemplar (STROKE_REF). Sem isto, o mesmo
   * `ink: 14` sai grosso no módulo que desenha apertado e fino no que desenha
   * grande — a família não casa. Todo stroke-width é multiplicado por REF/s.
   */
  _strokes(body, k) {
    return body.replace(/stroke-width="([\d.]+)"/g, (m, w) => `stroke-width="${r1(parseFloat(w) * k)}"`);
  }

  toSVG() {
    const seed = seedOf(`${this.spec.key}/grain`) % 9999;
    const fit = this._fit();
    const k = fit.s > 0 ? STROKE_REF / fit.s : 1;
    const defs = `<defs>`
      + `<filter id="grain" x="0" y="0" width="100%" height="100%">`
      + `<feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="${seed}" result="n"/>`
      + `<feColorMatrix in="n" type="saturate" values="0"/>`
      + `<feComponentTransfer><feFuncA type="linear" slope="0.34" intercept="0"/></feComponentTransfer>`
      + `</filter>`
      + this.defs.join('')
      + `</defs>`;
    const out = [
      `<svg xmlns="http://www.w3.org/2000/svg" width="${CANVAS}" height="${CANVAS}" viewBox="0 0 ${CANVAS} ${CANVAS}">`,
      defs,
      `<g style="isolation:isolate">`,
      `<rect width="${CANVAS}" height="${CANVAS}" fill="${BG}"/>`,
      fit.open,
      this._strokes(this._plate(0), k),
      this._strokes(this._plate(1), k),
      this._strokes(this._plate(2), k),
      this._strokes(this._plate(3), k),
      this.groups.paper.length ? `<g>${this._strokes(this.groups.paper.join(''), k)}</g>` : '',
      this._strokes(this._inkPlate(), k),
      fit.close,
      `<rect width="${CANVAS}" height="${CANVAS}" filter="url(#grain)" style="mix-blend-mode:multiply" opacity="0.5"/>`,
      `</g>`,
      `</svg>`,
      '',
    ];
    return out.filter((x) => x !== '').join('\n');
  }
}
