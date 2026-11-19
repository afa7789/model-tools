# TASK n01W

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01W.py`, a sheet atual (`artifacts/model-sheets/hand/n01W/sheet.png` do
      checkout antigo) e preencher "A preencher" do brief.
- [x] 1. SILHUETA primeiro: pose do papel, peça de identidade, arma na horizontal, anti-caixa (ombro > cintura > quadril,
      cunhas e chanfros, cabeça nunca caixa ou cilindro puro, pernas um pouco mais longas, ombro sem 90 graus).
      Julgar só a linha 1 do review.png (preto no branco: frente, lado, câmera de partida).
- [x] 2. COR: slots da paleta (64x64, uma cor por peça, sem contorno preto), topo claro, acento saturado no alto,
      corpo fora do azul/vermelho de time. Julgar as linhas 2 e 3.
- [x] 3. ESCALA DE PARTIDA: linhas 3 e 4 do review.png. O que não aparece ali sai ou engrossa.
- [x] 4. Clipes: `clips.png` (idle, walk, ataque), `attack_gate.py`, `mesh_lint.py`.
- [x] 5. REVISOR CEGO: aprova ou lista correções (prompt em docs/MODEL-IMPROVE-METHOD.md). Repetir de 1 a 4 até passar
      ou até a 5a iteração.
- [x] 6. Relatar: iterações, veredito do revisor, norm/escala, tris, o que ficou de fora e por quê.

## Registro
| iteração | o que mudou | revisor |
|---|---|---|
| 1 | abdômen preto -> ameixa-escuro, olhos pretos -> ameixa; aglomerado de 6 ovos creme (dois tons) no topo do abdômen, a peça que o brief pede (cobre o coração magenta); off disc 0.03; gate bite FAIL (root 0.78 > 0.6), igual ao script do HEAD: não é regressão; mesh_lint 0/0/0; 1628 tris | PASS (R1 a R8) |
| 2 | p3c: sem o fit do H.build: a investida proporcional ao corpo levava a raiz 0,78 H no bite (gate FAIL, a aranha passava do alvo); agora raiz 0,34 H, presas 0,62 H: bite PASS. Malha igual; tris 1628 | revisor cego p3: 9/10, FAIL só em R10 (com a investida da família a mordida lê fraca no jogo; com fit= o gate reprova por raiz 0,78 H: escolha do coordenador). NÃO aprovada pela regra |
| 3 | p3c perna 2: sem mudança (investida curta mantida, decisão do coordenador) | R10 no ciclo de ataque: PASS (ressalva: mordida pouco legível) |
| seq | leva seq (2026-11-19). Ler na partida: aranha grande de cabeça roxa e presas claras que dá o bote. Falha: a mordida lia fraca (clipe da família dentro do gate; fit=True testado: raiz 0,78 > 0,6, descartado). Mudança: o par de pernas que o bite ergue fica 1,6x e claro com garra magenta grossa, presas 1,5x. bite PASS (0,62 H, raiz 0,34); lint 0/0/0; tris 1628; off disc 0,04 | revisor cego no ciclo em jogo: PASS (só O5: pernas de ardósia finas) |
