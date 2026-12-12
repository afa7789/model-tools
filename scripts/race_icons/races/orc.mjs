// Orc — machado de guerra tribal em chamas cruzado com uma marreta industrial.
//   node scripts/race_icons/render.mjs --race orc
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · partes de máquina em tom médio (ferrugem), nunca preto absoluto sobre o fundo
//
// Composição em X: o machado sobe da esquerda para a direita (cabeça no alto à
// direita, maior e à frente) e a marreta sobe da direita para a esquerda (cabeça
// no alto à esquerda, atrás); os cabos magros se cruzam no centro e as quatro
// pontas ocupam os cantos. A marreta é industrial: bloco retangular com duas
// faces de pancada retas (as duas linhas de tinta marcam as faces usinadas) —
// o contraste de silhueta com o leque curvo do machado (reto vs. crescente).
// O fogo (tom 2) é o único acento: línguas GRANDES, poucas, para ler a 64px.
//
// Ordem das chapas no motor: 0 → 1 → 2 → papel → tinta. Os dois cabos são fuligem
// (tom 0) com `cut` creme — a única chave de silhueta contra o near-black. O cabo
// do machado é desenhado depois, então a chave creme dele marca o X e o põe à
// frente da marreta. As duas cabeças (ferrugem, tom 1) imprimem por cima e cobrem
// as pontas dos cabos. O fogo (brasa, tom 2) imprime por cima das cabeças com a
// base assentada nas bordas, então a chama nasce da lâmina e da marreta.

export const meta = {
  subject: 'machado de guerra tribal em chamas cruzado com uma marreta industrial',
  subjectEn: 'a flaming tribal war axe crossed with an industrial sledge hammer',
  construction: 'Two heavy weapons crossed in an X: a large tribal war axe with a slim haft rising diagonally, its broad rusted blade edged in flame, crossed by an industrial sledge hammer with a blocky rectangular head and machined faces; big flame tongues crown the blade and the hammer head.',
};

export function draw(h) {
  // ---- 1. cabo da marreta (tom 0): magro, diagonal da direita p/ esquerda --

  h.poly([[900, 934], [410, 324], [370, 357], [860, 967]],
    {tone: 0, ink: 14, cut: 22, jitter: 2.4});

  // ---- 2. cabo do machado (tom 0): magro, diagonal da esquerda p/ direita --
  //  desenhado por último: o `cut` creme dele marca o X e o põe à frente

  h.poly([[170, 967], [680, 357], [640, 323], [130, 933]],
    {tone: 0, ink: 14, cut: 22, jitter: 2.4});

  // ---- 3. cabeça da marreta (tom 1): bloco retangular industrial ----------
  //  duas faces de pancada retas; as linhas de tinta são as faces usinadas

  h.poly([[398, 199], [473, 293], [302, 431], [227, 337]],
    {tone: 1, ink: 16, cut: 18, jitter: 2.2});
  h.line(371, 221, 446, 315, {tone: 'ink', width: 18, jitter: 2});
  h.line(329, 409, 254, 315, {tone: 'ink', width: 18, jitter: 2});

  // ---- 4. cabeça do machado (tom 1): leque de fio convexo ------------------
  //  a aresta traseira coincide com a ponta do cabo; chifre alto e barba funda

  h.poly([[640, 323], [680, 357], [780, 470], [890, 420], [940, 300],
    [880, 180], [740, 150]],
    {tone: 1, ink: 16, cut: 20, jitter: 2.2});

  // ---- 5. chamas do machado (tom 2): massa grande engolindo o fio ----------
  //  cobre o fio e estoura para fora em quatro bicos grossos — é o volume,
  //  não o traço fino, que lê como fogo a 64px

  h.poly([[820, 125], [900, 55], [935, 170], [982, 240], [955, 315], [985, 400],
    [935, 455], [945, 530], [870, 470], [835, 545], [815, 440], [875, 360], [845, 245]],
    {tone: 2, ink: 14, cut: 0, jitter: 2.4});

  // ---- 6. chamas da marreta (tom 2): massa grande no topo do bloco --------
  //  base na aresta superior, três bicos altos para o alto

  h.poly([[255, 320], [300, 130], [355, 215], [405, 90], [450, 195], [495, 155],
    [470, 285], [398, 205], [320, 275], [227, 340]],
    {tone: 2, ink: 14, cut: 0, jitter: 2.4});
}
