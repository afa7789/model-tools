// Northern — lampião de nevasca coberto de gelo.
//   node scripts/race_icons/render.mjs --race northern
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · ordem de camada do motor: tom 0 → tom 1 → tom 2 → papel → tinta;
//     por isso o gelo (tom 1) cobre o ferro e a grade de arame (tinta) fica por cima de tudo

export const meta = {
  subject: 'lampião de nevasca coberto de gelo',
  subjectEn: 'a snowstorm lantern crusted with ice',
  construction: 'A boxy railway lantern with a wire guard and a top handle, an amber flame inside the glass, ice shards growing from the base and one side, and a black oil stain beneath it.',
};

// Estilhaço de gelo: triângulo grosso que cresce de (x,y) na direção `ang`.
function shard(h, x, y, ang, len, w) {
  const tx = x + Math.cos(ang) * len;
  const ty = y + Math.sin(ang) * len;
  const px = -Math.sin(ang) * w;
  const py = Math.cos(ang) * w;
  h.poly([[x + px, y + py], [tx, ty], [x - px, y - py]], {tone: 1, ink: 12, cut: 18, jitter: 2.4});
}

export function draw(h) {
  // ---- 1. alça + capô + corpo (ferro, tom 0): massa única e pesada ------

  // alça em arco, pontas escondidas atrás do capô
  h.arc(512, 262, 122, Math.PI * 1.1, Math.PI * 1.9, {tone: 0, width: 42, cut: 18, jitter: 2.4});

  // capô do lampião
  h.poly([[375, 176], [649, 176], [704, 296], [320, 296]], {tone: 0, ink: 16, cut: 22, jitter: 2.8});

  // corpo da caixa com pé degrau — uma massa só
  h.poly([[320, 296], [704, 296], [704, 699], [754, 699], [754, 812], [270, 812], [270, 699], [320, 699]], {tone: 0, ink: 16, cut: 22, jitter: 2.8});

  // ---- 2. vidro gelado (tom 1): painel único dentro da caixa -------------

  h.poly([[385, 373], [639, 373], [639, 656], [385, 656]], {tone: 1, ink: 12, jitter: 2.2});

  // ---- 3. estilhaços de gelo (tom 1): dois na base, um no flanco ---------

  shard(h, 330, 795, -2.0, 198, 48);
  shard(h, 699, 795, -1.05, 210, 43);
  shard(h, 718, 570, -1.45, 192, 34);

  // ---- 4. chama âmbar (tom 2): o único acento saturado -------------------

  h.poly([[512, 368], [545, 440], [578, 530], [572, 596], [548, 634], [476, 634], [452, 596], [446, 530], [479, 440]], {tone: 2, ink: 12, jitter: 2.2});

  // ---- 5. grade de arame: dois montantes grossos, nada mais --------------

  h.line(418, 363, 418, 666, {tone: 'ink', width: 28, jitter: 2});
  h.line(606, 363, 606, 666, {tone: 'ink', width: 28, jitter: 2});
}
