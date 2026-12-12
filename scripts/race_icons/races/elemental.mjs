// Elemental — as quatro massas primordiais.
//   node scripts/race_icons/render.mjs --race elemental
//
// Gramática da casa (legível a 64px):
//   · contornos grossos (ink ≥ 12) e massas grandes
//   · pouquíssimos detalhes — cada elemento precisa justificar a existência
//   · massa escura encostada no fundo leva `cut` creme (chave de silhueta)
//   · quatro massas, uma por elemento, cada uma na sua cor:
//       rocha    #5C4033 (tom 0) — âncora da base
//       vento    #D3D3D3 (tom 1) — faixa prateada que circula a rocha
//       elétrico #00FFFF (tom 2) — raio que desce no centro
//       fogo     #FFD700 (tom 3) — coroa de chamas no topo da rocha
//
// Ordem das chapas do motor: 0 → 1 → 2 → 3 → papel → tinta. Por isso a rocha
// imprime primeiro (é o fundo do emblema), o vento circula por cima dela, o raio
// cruza o vento e as chamas fecham por cima de tudo. Uma massa de cada cor:
// nada de detalhe solto — a leitura a 64px é feita pelas quatro manchas.

export const meta = {
  subject: 'quatro massas primordiais: rocha, vento, fogo e elétrico',
  subjectEn: 'four primal masses: rock, wind, fire and lightning',
  construction: 'A jagged brown rock mass anchors the base, a broad silver wind band curls around it, a bright yellow flame rises from the rock crown and a cyan lightning bolt strikes down into the stone.',
};

export function draw(h) {
  // ---- 1. rocha (tom 0): massa facetada ancorando a base -------------------

  h.poly([[176, 912], [220, 780], [300, 706], [392, 660], [512, 640],
    [632, 660], [724, 706], [804, 780], [848, 912], [700, 936],
    [512, 948], [324, 936]],
    {tone: 0, ink: 16, cut: 22, jitter: 2.8});

  // ---- 2. vento (tom 1): faixa prateada que circula a rocha ----------------
  //  C em volta do alto: entra pela esquerda, varre o topo e cai pela direita.

  h.poly([[140, 880], [120, 600], [220, 380], [420, 240], [680, 200],
    [860, 280], [940, 420], [820, 460], [760, 320], [640, 270],
    [460, 290], [300, 370], [220, 520], [240, 760], [200, 860]],
    {tone: 1, ink: 14, cut: 0, jitter: 2.6});

  // ---- 3. elétrico (tom 2): raio em zigue-zague descendo no centro --------

  h.poly([[860, 96], [930, 120], [846, 380], [918, 400], [726, 700],
    [782, 430], [708, 412], [800, 140]],
    {tone: 2, ink: 14, cut: 0, jitter: 2.4});

  // ---- 4. fogo (tom 3): coroa de chamas saindo do topo da rocha -----------

  h.poly([[420, 660], [404, 540], [448, 470], [440, 360], [490, 430],
    [512, 300], [546, 430], [590, 360], [582, 470], [620, 540],
    [604, 660], [512, 690]],
    {tone: 3, ink: 14, cut: 0, jitter: 2.4});
}
