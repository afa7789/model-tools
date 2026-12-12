// Undead — crânio com respirador improvisado.
//   node scripts/race_icons/render.mjs --race undead
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · partes de máquina em couro (tom 1), nunca preto absoluto sobre o fundo

export const meta = {
  subject: 'crânio com respirador improvisado',
  subjectEn: 'a skull wearing an improvised gas respirator',
  construction: 'A frontal skull with a riveted leather respirator strapped over the jaw, a black resin-filled crack across the cranium, and a glass vial of green ectoplasm hanging at the side.',
};

export function draw(h) {
  const cx = 505;

  // ---- 1. crânio (osso, tom 0): duas massas grandes ---------------------

  h.ellipse(cx, 360, 236, 226, {tone: 0, ink: 14, jitter: 2.6});
  h.poly([[318, 430], [692, 430], [674, 588], [615, 710], [395, 710], [336, 588]], {tone: 0, ink: 14, jitter: 2.8});

  // ---- 2. órbitas e nariz (tinta): formas grandes e chapadas ------------

  h.poly([[358, 318], [462, 296], [506, 362], [472, 442], [392, 454], [344, 384]], {tone: 'ink', ink: 0, jitter: 2});
  h.poly([[652, 318], [548, 296], [504, 362], [538, 442], [618, 454], [666, 384]], {tone: 'ink', ink: 0, jitter: 2});
  h.poly([[505, 408], [442, 516], [568, 516]], {tone: 'ink', ink: 0, jitter: 1.8});

  // ---- 3. fissura de resina: um traço só, grosso ------------------------

  h.line(618, 168, 552, 258, {tone: 'ink', width: 32, jitter: 3});
  h.line(552, 258, 640, 330, {tone: 'ink', width: 32, jitter: 3});

  // ---- 4. respirador de couro (tom 1): massa única + chave creme ---------

  h.poly([[330, 512], [680, 512], [716, 608], [650, 732], [360, 732], [294, 608]], {tone: 1, ink: 14, cut: 22, jitter: 2.8});
  // alças grossas subindo pelas têmporas
  h.line(350, 530, 258, 398, {tone: 1, width: 36, cut: 18, jitter: 2.4});
  h.line(660, 530, 752, 398, {tone: 1, width: 36, cut: 18, jitter: 2.4});

  // válvula central: duas formas grandes, nada mais
  h.circle(505, 622, 82, {tone: 'paper', ink: 14, jitter: 2.2});
  h.circle(505, 622, 24, {tone: 'ink', ink: 0});

  // ---- 5. frasco de ectoplasma (tom 2): sólido, sem miudezas ------------

  h.rect(738, 536, 62, 56, {tone: 1, ink: 12, cut: 14, jitter: 1.8});
  h.ellipse(770, 672, 70, 92, {tone: 2, ink: 14, cut: 20, jitter: 2.4});
}
