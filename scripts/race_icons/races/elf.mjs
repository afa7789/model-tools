// Elf — livro pesado com fecho de metal nobre e brasão.
//   node scripts/race_icons/render.mjs --race elf
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · partes de metal em latão (tom 0), nunca preto absoluto sobre o fundo
//
// Ordem das chapas do motor (0 → 1 → 2 → papel → tinta) manda na pilha:
// o fecho (latão, tom 0) é a banda larga que atravessa o livro todo — da
// lombada ao bloco de páginas — engrossando no centro no medalhão; a capa
// (tom 1) vem em duas peças, acima e abaixo do fecho, com entalhes nos
// cantos para as cantoneiras e arcos abraçando o medalhão — os contornos,
// impressos por último, fecham as junções e o latão passa por baixo da capa
// nas emendas. As cantoneiras (tom 0) envolvem os cantos do livro. A lombada
// de couro (tinta, com chave creme) fica entre as cantoneiras e o fecho. O
// bloco de páginas (papel) sai como duas lajes na borda direita; a face de
// esmalte azul do medalhão (tom 2) é o único acento saturado, com a coroa
// creme ao centro.

export const meta = {
  subject: 'livro pesado com fecho de metal nobre e brasão',
  subjectEn: 'a heavy tome with a noble metal clasp and crest',
  construction: 'A thick closed book seen front-on: a brass-bound cover with a dark leather spine and a broad strap, a large blue enamel medallion bearing a crown at the centre, a cream page block showing at the right edge, and brass corner fittings.',
};

export function draw(h) {
  // Geometria compartilhada: o medalhão engrossa o fecho no centro da capa;
  // a corda do fecho (dy = 60, arestas em y=455/575) corta o círculo nos
  // ângulos ±th. Os mesmos pontos de arco entram no fecho e na capa, então as
  // peças emendam exatamente.
  const cx = 480, cy = 515, r = 140, dy = 60;
  const th = Math.asin(dy / r);
  const arcPts = (a0, a1, n) => Array.from({length: n + 1}, (_, i) => {
    const a = a0 + (a1 - a0) * (i / n);
    return [cx + r * Math.cos(a), cy + r * Math.sin(a)];
  });
  const topArc = arcPts(th - Math.PI, -th, 10); // (353,455) → topo → (607,455)
  const bottomArc = arcPts(th, Math.PI - th, 10); // (607,575) → base → (353,575)

  // ---- 1. fecho com medalhão (tom 0): banda larga atravessando a lateral --
  // Vai da lombada até depois do bloco de páginas; o medalhão é o engrossamento
  // central, feito no mesmo polígono para não haver emenda pintada no metal.

  h.poly(
    [[175, 455], ...topArc, [880, 455], [880, 575], ...bottomArc, [175, 575]],
    {tone: 0, ink: 14, cut: 18, jitter: 2.6},
  );

  // ---- 2. cantoneiras (tom 0): quatro cantos envolvidos em latão ---------
  // Peças em L com braços de 80 que terminam exatamente na silhueta do livro;
  // o contorno da capa, impresso por último, fecha a junção.

  h.poly([[175, 95], [345, 95], [345, 175], [255, 175], [255, 265], [175, 265]],
    {tone: 0, ink: 12, cut: 18, jitter: 2.4});
  h.poly([[775, 95], [775, 265], [695, 265], [695, 175], [605, 175], [605, 95]],
    {tone: 0, ink: 12, cut: 18, jitter: 2.4});
  h.poly([[175, 930], [175, 765], [255, 765], [255, 855], [345, 855], [345, 930]],
    {tone: 0, ink: 12, cut: 18, jitter: 2.4});
  h.poly([[775, 930], [605, 930], [605, 855], [695, 855], [695, 765], [775, 765]],
    {tone: 0, ink: 12, cut: 18, jitter: 2.4});

  // ---- 3. capa (tom 1): duas peças em torno do fecho ---------------------
  // A capa escura encosta no fundo → cut creme; cada peça tem os entalhes das
  // cantoneiras e abraça o arco do medalhão na emenda do fecho.

  h.poly(
    [[345, 95], [605, 95], [605, 175], [695, 175], [695, 265], [775, 265], [775, 455], ...[...topArc].reverse(), [175, 455], [175, 265], [255, 265], [255, 175], [345, 175]],
    {tone: 1, ink: 14, cut: 22, jitter: 2.8},
  );
  h.poly(
    [[175, 575], ...[...bottomArc].reverse(), [775, 575], [775, 765], [695, 765], [695, 855], [605, 855], [605, 930], [345, 930], [345, 855], [255, 855], [255, 765], [175, 765]],
    {tone: 1, ink: 14, cut: 22, jitter: 2.8},
  );

  // ---- 4. lombada de couro (tinta): duas faixas entre cantoneiras e fecho -
  // Chave creme separa a lombada da capa e segura a silhueta contra o fundo.

  h.poly([[175, 265], [255, 265], [255, 455], [175, 455]], {tone: 'ink', ink: 14, cut: 14, jitter: 2.2});
  h.poly([[175, 575], [255, 575], [255, 765], [175, 765]], {tone: 'ink', ink: 14, cut: 14, jitter: 2.2});

  // ---- 5. bloco de páginas (papel): duas lajes na borda direita ----------

  h.poly([[775, 230], [880, 230], [880, 455], [775, 455]], {tone: 'paper', ink: 14, jitter: 2.4});
  h.poly([[775, 575], [880, 575], [880, 800], [775, 800]], {tone: 'paper', ink: 14, jitter: 2.4});

  // ---- 6. face de esmalte do medalhão (tom 2): o único acento saturado ---

  h.circle(cx, cy, 112, {tone: 2, ink: 14, jitter: 2});

  // ---- 7. coroa (papel): brasão em relevo ao centro do medalhão ----------

  h.poly([[405, 570], [405, 505], [437, 537], [480, 470], [523, 537], [555, 505], [555, 570]],
    {tone: 'paper', ink: 12, jitter: 1.8});
}
