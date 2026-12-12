// Nightelf — glaive atravessando o crescente lunar.
//   node scripts/race_icons/render.mjs --race nightelf
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · o glaive passa ATRÁS do chifre inferior (placa do tom 1 cobre a do tom 0)

export const meta = {
  subject: 'glaive atravessando o crescente lunar',
  subjectEn: 'a glaive blade crossing a crescent moon',
  construction: 'A slender blade-thin crescent moon with a long curved glaive passing through it diagonally; a few stars and a low mist band at the bottom.',
};

export function draw(h) {
  // ---- 1. crescente lunar (tom 1): dois círculos iguais deslocados ------
  // fora do círculo interno, dentro do externo → banda de largura uniforme
  // que afina até as pontas em (497, 121) e (497, 709).
  const moon = [];
  const aTip = Math.acos(57.5 / 300); // ângulo da ponta no círculo externo
  for (let a = aTip; a <= 2 * Math.PI - aTip + 1e-9; a += 0.12) {
    moon.push([440 + 300 * Math.cos(a), 415 + 300 * Math.sin(a)]);
  }
  const bTip = Math.PI - aTip; // ângulo da ponta no círculo interno
  for (let a = -bTip; a >= -2 * Math.PI + bTip - 1e-9; a -= 0.12) {
    moon.push([555 + 300 * Math.cos(a), 415 + 300 * Math.sin(a)]);
  }
  h.poly(moon, {tone: 1, ink: 14, cut: 20, jitter: 2.6});

  // ---- 2. glaive (tom 0): haste + lâmina curva, montada sobre a haste --

  // haste: sobe da névoa, passa por trás do chifre inferior do crescente
  h.line(150, 880, 645, 425, {tone: 0, width: 40, cut: 18, jitter: 2.6});

  // lâmina: faca curva com o gume convexo para o alto-esquerda e ponta no
  // canto; a base cobre a ponta da haste (chave creme faz a emenda)
  h.poly(
    [
      [576, 449], [620, 326], [688, 227], [798, 172], [935, 145],
      [850, 226], [768, 311], [690, 398], [620, 495],
    ],
    {tone: 0, ink: 14, cut: 20, jitter: 2.2},
  );

  // gume lunar (tom 2): filete saturado seguindo o fio curvo da lâmina,
  // só onde a lâmina tem largura — a ponta continua ferro
  h.line(638, 345, 706, 246, {tone: 2, width: 30, jitter: 2});
  h.line(706, 246, 808, 196, {tone: 2, width: 30, jitter: 2});

  // ---- 3. estrelas (tom 2): duas marcas de quatro pontas ----------------

  const star = (cx, cy, ro, ri) => {
    const pts = [];
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * Math.PI * 2 - Math.PI / 2;
      const r = i % 2 ? ri : ro;
      pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]);
    }
    return pts;
  };
  h.poly(star(640, 620, 74, 30), {tone: 2, ink: 10, cut: 14, jitter: 1.8});
  h.poly(star(155, 125, 72, 30), {tone: 2, ink: 10, cut: 14, jitter: 1.8});

  // ---- 4. névoa baixa (tom 0): uma faixa larga, chave creme -------------

  h.poly([[88, 876], [330, 850], [620, 872], [942, 846], [942, 952], [88, 952]], {tone: 0, ink: 12, cut: 20, jitter: 3});
}
