// Mech — engrenagem pesada atravessada por uma broca de perfuração.
//   node scripts/race_icons/render.mjs --race mech
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · ordem de camada do motor: tom 0 → tom 1 → tom 2 → papel → tinta;
//     por isso o miolo de fuligem (tom 0) só aparece no FURO do aro de latão
//     (o aro é um anel de verdade, com furo) e a broca vai em tinta, por cima de tudo.
//   · a chaminé entra no tom 1 ANTES do aro: sobe de trás da engrenagem.

export const meta = {
  subject: 'engrenagem pesada atravessada por uma broca de perfuração',
  subjectEn: 'a heavy gear crossed by a drilling bit',
  construction: 'A thick toothed gear ring studded with rivets, a conical drill bit passing through its centre at an angle, and a small sooted chimney at the upper right.',
};

const TAU = Math.PI * 2;

export function draw(h) {
  const cx = 480;
  const cy = 520;
  const rTip = 336;
  const rRoot = 278;
  const rBore = 176;
  const STEP = TAU / 8;
  const PHASE = (-82 * Math.PI) / 180; // um vértice do aro cai exatamente no eixo da broca (225°)

  // ---- 1. miolo de fuligem (tom 0): fica no furo do aro, sobre o latão ----

  h.circle(cx, cy, 215, {tone: 0, ink: 14, jitter: 2.4});

  // ---- 2. chaminé de latão: sobe de trás da engrenagem -------------------

  h.poly([[760, 430], [866, 430], [870, 262], [788, 262]], {tone: 1, ink: 14, cut: 18, jitter: 2.4});

  // ---- 3. aro dentado (tom 1): UMA chapa — contorno externo + furo -------
  // Sentido inverso no furo → fill nonzero abre o vão. As emendas do caminho
  // caem no eixo da broca (y = x + 40), então não aparecem.

  const pts = [];
  for (const i of [7, 0, 1, 2, 3, 4, 5, 6]) {
    const a = PHASE + i * STEP;
    for (const [d, r] of [[-0.14, rTip], [0.14, rTip], [0.22, rRoot], [0.57, rRoot]]) {
      pts.push([cx + Math.cos(a + d) * r, cy + Math.sin(a + d) * r]);
    }
  }
  const a0 = PHASE + 7 * STEP - 0.14;
  for (let i = 0; i <= 28; i++) {
    const a = a0 - (i / 28) * TAU;
    pts.push([cx + Math.cos(a) * rBore, cy + Math.sin(a) * rBore]);
  }
  h.poly(pts, {tone: 1, ink: 14, cut: 18, jitter: 2.4});

  // ---- 4. rebites (três, grandes): pontos escuros com aro creme ----------

  for (const deg of [150, 195, 265]) {
    const a = (deg * Math.PI) / 180;
    h.circle(cx + Math.cos(a) * 230, cy + Math.sin(a) * 230, 26, {tone: 'ink', cut: 14});
  }

  // ---- 5. broca (tom 2, CLARA): uma massa só, haste + ponta --------------
  //  Haste e ponta são UM polígono — antes eram dois e o contorno de tinta entre
  //  eles partia a broca em duas hastes pretas. O tom 2 é o tom claro da
  //  paleta; o detalhe interno (as flautas) vai em papel, por cima.

  h.poly([[167, 272], [567, 672], [770, 810], [632, 607], [232, 207]],
    {tone: 2, ink: 14, cut: 16, jitter: 2.6});
  h.poly([[153, 287], [194, 328], [288, 234], [247, 193]],
    {tone: 2, ink: 14, cut: 16, jitter: 2.6});

  // ---- 5b. flautas (papel): o detalhe interno em tom claro ----------------

  h.line(214, 226, 614, 626, {tone: 'paper', width: 14, jitter: 1.8});
  h.line(186, 254, 586, 654, {tone: 'paper', width: 14, jitter: 1.8});

  // ---- 6. aro de fuligem no topo da chaminé (tinta, por cima do fuste) ---

  h.poly([[780, 262], [878, 262], [874, 226], [784, 226]], {tone: 'ink', ink: 12, cut: 16, jitter: 2.2});

  // ---- 7. chama-piloto (tom 2): o único acento saturado ------------------

  h.poly([[800, 224], [858, 224], [848, 176], [829, 140], [810, 176]], {tone: 2, ink: 14, cut: 18, jitter: 2.2});
}
