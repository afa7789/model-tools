// Human — pavês de aço com cruz stencil vazada.
//   node scripts/race_icons/render.mjs --race human
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · partes de máquina em aço (tom 1), nunca preto absoluto sobre o fundo
//
// Correção de feedback: o ícone tinha muito espaço vazio. O pavês agora ocupa
// quase a caixa segura (topo 312..712, ponta em 880), a cruz engrossou junto e
// o clube encostou na silhueta — a massa preenche o quadrado em vez de flutuar.
//
// Camadas (ordem de impressão do motor: tom 0 → 1 → 2 → papel → tinta):
//   o clube (tom 1) é impresso POR CIMA do pavês (tom 0), então ele vem em dois
//   pedaços que terminam exatamente na silhueta do escudo — a tinta do contorno
//   do pavês, impressa por último, fecha a junção e o clube "passa atrás".
//   papel é impresso POR CIMA do tom 2, então a cruz vem em quatro braços com
//   ponta em arco abraçando o boss — o anel de tinta do boss, impresso por
//   último, fecha a junção e o latão fica por cima do cruzamento.

export const meta = {
  subject: 'pavês de aço com cruz stencil vazada',
  subjectEn: 'a tall steel pavise shield bearing a stencil cross',
  construction: 'A tall heater-shaped shield seen front-on with a riveted border and a broad stencil cross knocked out of the plate; a short trench club crosses behind the shield.',
};

export function draw(h) {
  const cx = 512;

  // ---- 1. pavês (tom 0): massa alta em bico, chave creme -----------------

  h.poly([[312, 196], [712, 196], [730, 430], [664, 690], [cx, 880], [360, 690], [294, 430]],
    {tone: 0, ink: 16, cut: 22, jitter: 2.8});

  // ---- 2. clube de trincheira (tom 1): atrás do pavês, em dois pedaços ---
  //  os pedaços terminam na silhueta do escudo; a tinta do escudo fecha tudo

  h.line(716, 320, 830, 205, {tone: 1, width: 46, cut: 14, jitter: 2.4});
  h.line(368, 678, 196, 832, {tone: 1, width: 46, cut: 14, jitter: 2.4});
  h.circle(856, 178, 54, {tone: 1, ink: 12, cut: 18, jitter: 2.2});

  // ---- 3. cruz stencil vazada (papel): quatro braços grossos, cada ponta
  //         um arco de raio ~80 abraçando o boss (centro em 512, 520) --------

  h.poly([[452, 300], [572, 300], [572, 452], [512, 430], [452, 452]],
    {tone: 'paper', ink: 12, jitter: 2.4});
  h.poly([[572, 588], [572, 740], [452, 740], [452, 588], [512, 610]],
    {tone: 'paper', ink: 12, jitter: 2.4});
  h.poly([[352, 460], [452, 460], [430, 520], [452, 580], [352, 580]],
    {tone: 'paper', ink: 12, jitter: 2.4});
  h.poly([[572, 460], [672, 460], [672, 580], [572, 580], [594, 520]],
    {tone: 'paper', ink: 12, jitter: 2.4});

  // ---- 4. boss de latão (tom 2): o único acento saturado, no cruzamento --

  h.circle(cx, 520, 80, {tone: 2, ink: 14, jitter: 2.2});

  // ---- 5. rebites da borda: seis pontos grossos, nada mais --------------

  const rivets = [[344, 262], [680, 262], [352, 628], [672, 628], [470, 772], [554, 772]];
  for (const [x, y] of rivets) h.circle(x, y, 18, {tone: 'ink', ink: 0, jitter: 1.4});
}
