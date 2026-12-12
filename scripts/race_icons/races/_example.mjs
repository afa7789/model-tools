// MÓDULO DE REFERÊNCIA (não é uma raça): mostra todos os primitivos do motor no estilo da casa.
// Os 14 módulos `races/<key>.mjs` devem copiar daqui a gramática: massa escura → massa média →
// acento saturado, contorno preto em tudo, detalhe por hachura, tudo dentro da caixa do emblema.
//
//   node scripts/race_icons/render.mjs --race _example
//
// API do Sheet (h): h.poly(pontos, o) · h.circle(cx,cy,r,o) · h.ellipse(cx,cy,rx,ry,o) ·
// h.ring(cx,cy,r,o) · h.line(x1,y1,x2,y2,o) · h.rect(x,y,w,h,o) · h.arc(cx,cy,r,a0,a1,o) ·
// h.wedge(cx,cy,r,a0,a1,o) · h.hatch(x,y,w,h,o) · h.rng (range/int/pick/chance)
//
// o = {tone: 0|1|2|'ink'|'paper', ink: largura do contorno preto (0 = sem), cut: chave
//      creme por baixo da forma (obrigatória em massa escura encostada no fundo),
//      jitter, width (traço), gap/angle (hachura)}
//
// Regra de legibilidade: detalhe mínimo ~30px (lê a 64px); massa escura sobre o fundo
// near-black SEMPRE com `cut` — contorno preto some no fundo.

export const meta = {
  subject: 'exemplo de referência (bússola sobre engrenagem)',
  subjectEn: 'reference sample (compass rose over a gear)',
  construction: 'Gear ring, compass rose, hatch shading, arcs and a paper knockout.',
};

export function draw(h) {
  const cx = 512;
  const cy = 444;

  // 1. massa de fundo: engrenagem (dentes por wedge) em tom 0
  const teeth = 16;
  for (let i = 0; i < teeth; i++) {
    const a = (i / teeth) * Math.PI * 2;
    h.wedge(cx, cy, 296, a - 0.08, a + 0.08, {tone: 0, ink: 3, jitter: 2.2});
  }
  h.circle(cx, cy, 264, {tone: 0, ink: 4});

  // 2. massa média: disco interno em tom 1, com hachura por cima
  h.circle(cx, cy, 216, {tone: 1, ink: 3});
  h.hatch(cx - 200, cy - 200, 400, 400, {angle: 35, gap: 20, tone: 1, width: 4, jitter: 2});

  // 3. knockout de papel: estrela de 8 pontas (bússola) vazada na tinta
  const star = [];
  for (let i = 0; i < 16; i++) {
    const a = (i / 16) * Math.PI * 2 - Math.PI / 2;
    const r = i % 2 ? 74 : 196;
    star.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]);
  }
  h.poly(star, {tone: 'paper', ink: 3, jitter: 2.6});

  // 4. acento saturado: agulha + arcos
  h.line(cx, cy - 240, cx, cy + 240, {tone: 2, width: 10, jitter: 2});
  h.arc(cx, cy, 150, Math.PI * 0.15, Math.PI * 0.55, {tone: 2, width: 7});
  h.arc(cx, cy, 150, Math.PI * 1.15, Math.PI * 1.55, {tone: 2, width: 7});
  h.circle(cx, cy, 26, {tone: 2, ink: 3});

  // 5. rebites (detalhe pequeno, ritmo regular)
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2 + 0.2;
    h.circle(cx + Math.cos(a) * 240, cy + Math.sin(a) * 240, 11, {tone: 1, ink: 2.5, wobble: 0.6});
  }

  // 6. nada de texto: o ícone é só o emblema (sem legenda, sem nome da raça)
}
