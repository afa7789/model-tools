// Chaos — válvula industrial aberta como ferida, com cruz invertida ao centro.
//   node scripts/race_icons/render.mjs --race chaos
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · partes de máquina em ferro (tom 1), nunca preto absoluto sobre o fundo
//
// Os dois primeiros tons (fuligem/ferro) quase casam com o fundo: a leitura vem
// das chaves creme (`cut`) e do acento de brasa (tom 2) correndo pela costura.
// Ordem das chapas no motor: 0 → 1 → 2 → papel → tinta. A ferida é VAIO de fundo
// (o corpo é desenhado em duas metades) — qualquer placa por cima do vão mataria
// a cruz invertida, que precisa ser a massa de ferro no meio da ferida.

export const meta = {
  subject: 'válvula industrial aberta como ferida, com cruz invertida ao centro',
  subjectEn: 'an industrial pressure valve split open like a wound, an inverted cross at its centre',
  construction: 'A circular valve body with four bolt flanges, split by a vertical wound-shaped gap; a heavy inverted cross stands inside the gap and a thin ember glow leaks from the seam.',
};

export function draw(h) {
  const cx = 512;
  const cy = 512;
  const R = 350;

  // ---- 1. corpo da válvula (tom 0): duas metades rasgadas pela ferida ----
  // lábios irregulares: o vão abre no meio e fecha nas pontas, que rompem a
  // borda em entalhes — o corpo está rachado de ponta a ponta
  const lipL = [[500, 162], [466, 238], [442, 322], [430, 412], [424, 512], [430, 600], [440, 664], [434, 744], [466, 808], [504, 862]];
  const lipR = [[524, 162], [556, 244], [578, 330], [588, 412], [586, 510], [578, 602], [568, 672], [576, 752], [550, 812], [520, 862]];
  // arco da borda sem os extremos (as pontas já vêm dos lábios)
  const rim = (a0, a1) => {
    const pts = [];
    for (let i = 1; i <= 13; i++) {
      const a = a0 + ((a1 - a0) * i) / 14;
      pts.push([cx + Math.cos(a) * R, cy + Math.sin(a) * R]);
    }
    return pts;
  };
  h.poly([...lipL, ...rim(Math.PI / 2, Math.PI * 1.5)], {tone: 0, ink: 14, cut: 22, jitter: 2.8});
  h.poly([...lipR, ...rim(Math.PI / 2, -Math.PI / 2)], {tone: 0, ink: 14, cut: 22, jitter: 2.8});

  // ---- 2. orelhas de flange (tom 1): quatro porcas pesadas na diagonal --
  for (let i = 0; i < 4; i++) {
    const a = Math.PI / 4 + (i * Math.PI) / 2;
    const lx = cx + Math.cos(a) * 372;
    const ly = cy + Math.sin(a) * 372;
    const pts = [];
    for (let k = 0; k < 6; k++) {
      const t = a + (k * Math.PI) / 3;
      pts.push([lx + Math.cos(t) * 94, ly + Math.sin(t) * 94]);
    }
    h.poly(pts, {tone: 1, ink: 14, cut: 20, jitter: 2.4});
  }

  // ---- 3. face usinada (tom 1): anel interrompido pela ferida ------------
  h.arc(cx, cy, 215, 1.93, 4.4, {tone: 1, width: 64, cut: 18, jitter: 2.2});
  h.arc(cx, cy, 215, -1.29, 1.28, {tone: 1, width: 64, cut: 18, jitter: 2.2});

  // ---- 4. cruz invertida (tom 1): haste longa para cima, travessa baixa -
  // haste presa nas pontas da ferida, travessa abraçando a rachadura por fora
  h.poly(
    [[466, 214], [558, 214], [558, 585], [642, 585], [642, 675], [558, 675],
      [558, 796], [466, 796], [466, 675], [382, 675], [382, 585], [466, 585]],
    {tone: 1, ink: 14, cut: 22, jitter: 2.4},
  );

  // ---- 5. brasa na costura (tom 2): filetes grossos escapando da ferida --
  // rente aos lábios, por cima do ferro, parando onde a travessa fecha o vão
  // (a chapa 2 imprime acima da cruz: a brasa lambe o ferro, não cobre a cruz)
  h.poly([[454, 238], [430, 322], [418, 412], [412, 512], [415, 560], [371, 560], [368, 512], [374, 412], [386, 322], [410, 238]],
    {tone: 2, ink: 10, jitter: 2});
  h.poly([[568, 244], [590, 330], [600, 412], [598, 510], [594, 560], [638, 560], [642, 510], [644, 412], [634, 330], [612, 244]],
    {tone: 2, ink: 10, jitter: 2});
  h.poly([[425, 700], [422, 744], [454, 808], [410, 808], [378, 744], [381, 700]],
    {tone: 2, ink: 10, jitter: 2});
  h.poly([[582, 700], [588, 752], [562, 812], [606, 812], [632, 752], [626, 700]],
    {tone: 2, ink: 10, jitter: 2});
}
