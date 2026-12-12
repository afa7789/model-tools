// Corrupted — cogumelo pútrido com um olho de resina.
//   node scripts/race_icons/render.mjs --race corrupted
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · a seiva é quase preta (tom 1): sempre com `cut`, senão some no fundo

export const meta = {
  subject: 'cogumelo pútrido com um olho de resina no meio do chapéu',
  subjectEn: 'a rotting mushroom whose cap carries a single amber resin eye',
  construction: 'A wide irregular cap over a short gnarled stem, gill lines under the cap, one amber eye set in the middle of the cap and black sap dripping from the rim.',
};

export function draw(h) {
  const cx = 512;

  // ---- 1. chapéu (tom 0): uma massa larga e irregular -------------------

  h.poly([[178, 458], [222, 318], [330, 232], [cx, 200], [690, 228], [800, 312], [848, 452],
    [760, 500], [640, 470], [cx, 508], [386, 476], [268, 505]], {tone: 0, ink: 14, cut: 28, jitter: 2.8});

  // ---- 2. tronco curto e nodoso (tom 1 = seiva negra) -------------------
  //  Menor que o chapéu: o feedback pedia caule menor e chave creme maior.

  h.poly([[452, 500], [572, 500], [556, 566], [578, 624], [552, 714], [468, 720], [446, 644], [462, 568]],
    {tone: 1, ink: 14, cut: 28, jitter: 2.8});

  // ---- 3. guelras: dois traços grossos no flanco do chapéu --------------

  h.line(398, 424, 386, 488, {tone: 'ink', width: 26, jitter: 3});
  h.line(626, 420, 638, 484, {tone: 'ink', width: 26, jitter: 3});

  // ---- 4. olho de resina (tom 2): uma lente grande, pupila e brilho -----

  h.poly([[378, 336], [452, 256], [572, 254], [646, 334], [568, 418], [450, 416]],
    {tone: 2, ink: 14, cut: 16, jitter: 2.2});
  h.circle(cx, 336, 44, {tone: 'ink', ink: 0});
  h.circle(462, 288, 20, {tone: 'paper', ink: 0});

  // ---- 5. seiva escorrendo da aba (tom 1, com chave creme) --------------

  h.poly([[292, 462], [348, 458], [340, 570], [320, 648], [300, 572]],
    {tone: 1, ink: 12, cut: 26, jitter: 2.2});
  h.poly([[688, 452], [744, 456], [736, 556], [716, 626], [696, 560]],
    {tone: 1, ink: 12, cut: 26, jitter: 2.2});
}
