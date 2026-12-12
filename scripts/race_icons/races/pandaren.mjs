// Pandaren Empire — barril de comércio com duas espadas cruzadas atrás.
//   node scripts/race_icons/render.mjs --race pandaren
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento justifica a existência
//   · massa encostada no fundo leva `cut` creme (chave de silhueta)
//   · duas cores de massa (Laca tom 0, Jade tom 1) + acento Terracota tom 2
//
// Conceito novo (aprovado): barril rechonchudo visto de frente; duas espadas
// cruzadas em X ATRÁS dele — lâminas claras (papel) atingindo os cantos
// superiores, cabos de latão (tom 2) surgindo nas laterais inferiores, e uma
// moeda de latão na face do barril. Sem caldeirão, sem vapor, sem chá.
//
// Ordem das chapas do motor: tom 0 → 1 → 2 → papel → tinta. As espadas ficam
// ATRÁS do barril seguindo o padrão human.mjs (clube atrás do pavês): cada
// espada é desenhada em SEGMENTOS que terminam na silhueta do barril. O
// cruzamento central fica escondido por trás da massa; as bases das lâminas
// param logo acima da tampa e os cabos ficam fora da silhueta, nas laterais
// inferiores. Lâminas claras em papel têm `cut` creme; hilts e moeda em tom 2
// (latão/terracota) são o único acento saturado.

export const meta = {
  subject: 'barril de comércio com duas espadas cruzadas atrás',
  subjectEn: 'a trade barrel with two crossed swords behind it',
  construction: 'A stout trade barrel seen front-on; two swords cross behind it, their bright blades reaching to the upper corners and brass hilts showing at the lower sides; a brass coin on the barrel face.',
};

export function draw(h) {
  const cx = 512;

  // ---- 1. corpo do barril (tom 0, Laca Imperial): massa única bojuda -------
  // Subido ~90px para centralizar o barril no ícone (antes ficava baixo).
  h.poly([
    [314, 380], [286, 510], [276, 640], [312, 812],
    [712, 812], [748, 640], [738, 510], [710, 380],
  ], {tone: 0, ink: 14, cut: 20, jitter: 2.8});

  // ---- 2. aros (tom 1, Jade de Comércio): três faixas grossas (só isso) -----
  h.poly([[301, 448], [722, 448], [722, 488], [301, 488]], {tone: 1, ink: 12, jitter: 2.4});
  h.poly([[270, 622], [750, 622], [750, 658], [270, 658]], {tone: 1, ink: 12, jitter: 2.4});
  h.poly([[303, 750], [721, 750], [721, 786], [303, 786]], {tone: 1, ink: 12, jitter: 2.4});

  // ---- 3. borda da boca (tom 1): elipse da tampa por cima do corpo ---------
  h.ellipse(cx, 378, 198, 30, {tone: 1, ink: 14, jitter: 1.2, wobble: 1.5});

  // ---- 4. moeda de latão (tom 2, Terracota — o acento): único detalhe ------
  h.circle(cx, 558, 60, {tone: 2, ink: 14, jitter: 2.2});
  h.rect(cx - 18, 540, 36, 36, {tone: 'ink', ink: 0, jitter: 1.4}); // furo quadrado
  h.circle(cx, 558, 30, {tone: 0, ink: 0, jitter: 1.6});            // botão central

  // ---- 5. hilts de latão (tom 2) rente às laterais inferiores do barril ----
  // O eixo de cada espada passa por trás do barril e deságua no canto inferior
  // oposto. Aqui só o segmento inferior (cabo), colado na silhueta: o ombro da
  // lâmina toca a borda do barril (a tinta do contorno o enterra, "atrás") e a
  // empunhadura + botão de latão estendem-se para fora nas laterais inferiores.
  // --- espada A (lado inferior esquerdo) ---
  h.poly([[300, 724], [274, 702], [236, 746], [260, 768]], {tone: 2, ink: 12, cut: 14, jitter: 2.4});
  h.line(290, 734, 224, 792, {tone: 2, width: 34, cut: 12, jitter: 2.4});
  h.line(260, 760, 216, 796, {tone: 2, width: 30, cut: 12, jitter: 2.4});
  h.circle(214, 800, 30, {tone: 2, ink: 12, cut: 12, jitter: 2.2});
  // --- espada B (lado inferior direito, espelho) ---
  h.poly([[724, 724], [750, 702], [788, 746], [764, 768]], {tone: 2, ink: 12, cut: 14, jitter: 2.4});
  h.line(734, 734, 800, 792, {tone: 2, width: 34, cut: 12, jitter: 2.4});
  h.line(764, 760, 808, 796, {tone: 2, width: 30, cut: 12, jitter: 2.4});
  h.circle(810, 800, 30, {tone: 2, ink: 12, cut: 12, jitter: 2.2});

  // ---- 6. lâminas claras (papel) aos cantos superiores ----------------------
  // Desenhadas POR ÚLTIMO (chapa de papel sobre todas as tintas). Cada lâmina é
  // um triângulo largo com a base assentada no arco superior da boca do barril
  // (590,350)-(690,365) — o contorno de tinta da boca fecha a junção e a lâmina
  // passa atrás. Sem `cut`: lâmina clara sobre fundo escuro não precisa de chave.
  // --- espada A: ponta no canto superior-direito ---
  h.poly([[580, 350], [700, 367], [905, 175], [915, 115]],
    {tone: 'paper', ink: 12, cut: 0, jitter: 2.2});
  // --- espada B: ponta no canto superior-esquerdo ---
  h.poly([[444, 350], [324, 367], [119, 175], [109, 115]],
    {tone: 'paper', ink: 12, cut: 0, jitter: 2.2});

  // ---- 7. guardas escuras sobre as lâminas --------------------------------
  // Tinta imprime por último, então a guarda cruza a lâmina clara: sem essa
  // barra a lâmina é só uma tira creme e lê como "orelha", não como espada.
  h.line(660, 230, 760, 340, {tone: 'ink', width: 28, jitter: 2.2});
  h.line(364, 230, 264, 340, {tone: 'ink', width: 28, jitter: 2.2});
}
