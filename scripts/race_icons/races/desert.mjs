// Desert — torre de perfuração de madeira com flare aceso.
//   node scripts/race_icons/render.mjs --race desert
//
// Gramática da casa (cópia de undead.mjs):
//   · massas grandes em poly com contorno ink 14–16
//   · ~11 chamadas de desenho, pouquíssimos detalhes
//   · `cut` creme só nas massas encostadas no fundo (contorno externo)
//   · madeira/máquina em tom 1 (Tamareira Morta), nunca preto sobre o fundo

export const meta = {
  subject: 'torre de perfuração de madeira com flare aceso no topo',
  subjectEn: 'a timber drilling derrick with a lit gas flare at its crown',
  construction: 'A four-legged wooden A-frame derrick with cross-bracing, topped by a small platform where an orange flare burns; oil drums and a pipe elbow sit at the base.',
};

export function draw(h) {
  const cx = 512;

  // ---- 1. pernas de trás (tom 1): pés altos e abertos, cruzam na coroa --

  h.poly([[160, 910], [230, 910], [452, 290], [416, 290]], {tone: 1, ink: 14, cut: 12, jitter: 2.4});
  h.poly([[794, 910], [864, 910], [608, 290], [572, 290]], {tone: 1, ink: 14, cut: 12, jitter: 2.4});

  // ---- 2. contraventamento (tom 0): o X da treliça, duas diagonais ------

  h.line(328, 856, 588, 436, {tone: 0, width: 26, jitter: 2.2});
  h.line(688, 856, 428, 436, {tone: 0, width: 26, jitter: 2.2});

  // ---- 3. pernas da frente (tom 1): o A principal, chave creme no fundo -
  //  Pernas finas: o feedback pedia pernas menores; 72px de pé, não 110.

  h.poly([[258, 932], [330, 932], [488, 286], [440, 286]], {tone: 1, ink: 16, cut: 14, jitter: 2.6});
  h.poly([[694, 932], [766, 932], [584, 286], [536, 286]], {tone: 1, ink: 16, cut: 14, jitter: 2.6});

  // ---- 4. plataforma do topo (tom 0) + cano do flare (tom 1) ------------

  h.rect(392, 236, 232, 52, {tone: 0, ink: 14, cut: 14, jitter: 2});
  h.line(cx, 250, cx, 186, {tone: 1, width: 36, cut: 10, jitter: 2});

  // ---- 5. chama do flare (tom 2): acento único, ponta dominante ---------

  h.poly([[496, 236], [444, 200], [416, 150], [420, 108], [452, 84], [482, 130], [538, 66], [572, 112], [608, 156], [614, 202], [564, 236]], {tone: 2, ink: 14, cut: 12, jitter: 2.2});

  // ---- 6. tambor de óleo na base (tom 1): massa única + aro de tinta ----

  h.poly([[756, 745], [906, 745], [916, 795], [922, 872], [912, 932], [746, 932], [738, 872], [744, 795]],
    {tone: 1, ink: 14, cut: 16, jitter: 2.4});
  h.line(748, 802, 914, 802, {tone: 'ink', width: 18, jitter: 2});

  // ---- 7. cotovelo de tubo (tom 1) na base esquerda ----------------------

  h.line(196, 905, 196, 845, {tone: 1, width: 46, cut: 12, jitter: 2});
  h.line(196, 845, 258, 845, {tone: 1, width: 46, cut: 12, jitter: 2});
}
