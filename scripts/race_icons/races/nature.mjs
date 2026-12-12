// Nature — "A Floresta que Metaboliza".
//   node scripts/race_icons/render.mjs --race nature
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · partes de máquina em tom médio quente (musgo/latão), nunca preto absoluto

export const meta = {
  subject: 'tronco vivo sangrado por um espigão, com cogumelo-lampião',
  subjectEn: 'a living tree trunk tapped by a spigot, with a glowing mushroom lamp',
  construction:
    'A thick upright trunk section with two sawn branches, a metal spigot driven into the bark dripping bright sap into a small bucket, and a luminous mushroom growing from the base.',
};

export function draw(h) {
  // ---- 1. tronco (casca, tom 0): massa única, base mais larga ------------

  h.poly([[352, 152], [592, 152], [620, 520], [670, 905], [330, 905], [340, 520]], {tone: 0, ink: 14, cut: 20, jitter: 2.8});

  // ---- 2. galhos serrados: dois tocos grossos + face de corte creme ------

  h.poly([[415, 265], [243, 136], [183, 216], [355, 345]], {tone: 0, ink: 14, cut: 18, jitter: 2.6});
  h.line(243, 136, 183, 216, {tone: 'paper', width: 34, jitter: 1.6});

  h.poly([[538, 241], [725, 125], [779, 213], [592, 329]], {tone: 0, ink: 14, cut: 18, jitter: 2.6});
  h.line(725, 125, 779, 213, {tone: 'paper', width: 34, jitter: 1.6});

  // ---- 3. mancha de musgo (tom 1): transborda a borda da casca -----------

  h.poly([[288, 436], [360, 400], [438, 410], [478, 468], [466, 546], [398, 588], [330, 574], [286, 508]], {tone: 1, ink: 10, cut: 16, jitter: 2.4});

  // ---- 4. espigão de metal (tom 1): silhueta única — punho em T, barril
  //         e espela virada para baixo -------------------------------------

  h.poly(
    [[585, 492], [668, 492], [668, 424], [620, 424], [620, 374], [768, 374], [768, 424], [720, 424], [720, 492], [802, 492], [802, 636], [732, 636], [732, 564], [585, 564]],
    {tone: 1, ink: 12, cut: 16, jitter: 2}
  );

  // ---- 5. fenda de casca: um traço zigzague, grosso (como a fissura) -----

  h.line(455, 615, 415, 715, {tone: 'ink', width: 30, jitter: 2.8});
  h.line(415, 715, 462, 822, {tone: 'ink', width: 30, jitter: 2.8});

  // ---- 6. seiva (tom 2): o acento — pinga grossa da espela --------------

  h.poly([[746, 630], [792, 630], [788, 700], [800, 748], [769, 782], [738, 748], [750, 700]], {tone: 2, ink: 12, cut: 14, jitter: 1.8});

  // ---- 7. balde (tom 1) + nível de seiva (tom 2) -------------------------

  h.poly([[690, 782], [892, 782], [866, 922], [716, 922]], {tone: 1, ink: 12, cut: 18, jitter: 2.2});
  h.poly([[698, 790], [884, 790], [876, 830], [706, 830]], {tone: 2, ink: 8, jitter: 1.6});

  // ---- 8. cogumelo-lampião na base: cúpula (tom 2) + haste clara --------

  h.poly([[120, 812], [134, 764], [172, 726], [215, 714], [258, 726], [296, 764], [310, 812]], {tone: 2, ink: 14, cut: 18, jitter: 2.4});
  h.poly([[185, 812], [245, 812], [256, 938], [174, 938]], {tone: 'paper', ink: 12, cut: 14, jitter: 2});
}
