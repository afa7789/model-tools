// Naga — âncora de almirantado fundida a uma válvula, gotejando luz verde.
//   node scripts/race_icons/render.mjs --race naga
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · o Breu (tom 0) é quase preto e a chapa 0 imprime DEBAIXO do tom 1:
//     os detalhes escuros sobre a massa do tom 1 são tinta (ink), como no undead
//   · Verde-Válvula (tom 2) é o único acento saturado: a goteira na flâmula

export const meta = {
  subject: 'âncora de almirantado fundida a uma válvula, gotejando luz verde',
  subjectEn: 'an admiralty anchor fused with a pipe valve, dripping green light',
  construction: 'A rusted admiralty anchor with a ring at the top of the shank, a pipe valve welded across the crown, small coral growth and a drip of glowing green at the fluke.',
};

export function draw(h) {
  const cx = 512;

  // ---- 1. argola do topo (tom 1): anel grosso, chaveado ----------------

  h.ring(cx, 196, 88, {tone: 1, width: 40, cut: 18, jitter: 2.4});

  // ---- 2. cano/cabo vertical (tom 1) + colar de solda (tinta) ----------

  h.poly([[462, 262], [562, 262], [562, 700], [462, 700]], {tone: 1, ink: 14, cut: 22, jitter: 2.6});
  h.rect(452, 254, 120, 46, {tone: 'ink', ink: 0, cut: 16, jitter: 1.8});

  // ---- 3. coroa + braços com flâmulas pontudas: uma massa só -----------

  h.poly([
    [208, 424], [276, 512], [352, 572], [436, 616], [cx, 640],
    [588, 616], [672, 572], [748, 512], [816, 424],
    [776, 544], [704, 618], [616, 682], [cx, 730],
    [408, 682], [320, 618], [248, 544],
  ], {tone: 1, ink: 14, cut: 22, jitter: 2.8});

  // ---- 4. válvula soldada na coroa (tinta): cano + volante -------------

  h.line(352, 605, 436, 605, {tone: 'ink', width: 40, cut: 14, jitter: 2});
  h.line(588, 605, 672, 605, {tone: 'ink', width: 40, cut: 14, jitter: 2});
  h.ring(cx, 605, 84, {tone: 'ink', width: 34, cut: 16, jitter: 2});
  h.circle(cx, 605, 22, {tone: 'paper', ink: 12, jitter: 1.6});

  // ---- 5. goteira de luz verde na flâmula esquerda (tom 2) -------------

  h.poly([[212, 418], [252, 468], [258, 512], [236, 552], [212, 568], [186, 548], [172, 506], [180, 460]], {tone: 2, ink: 14, cut: 20, jitter: 2.2});
  h.circle(206, 648, 28, {tone: 2, ink: 12, cut: 16, jitter: 1.8});
}
