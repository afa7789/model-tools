# TASK o008

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/o008.py`, a sheet atual (`artifacts/model-sheets/hand/o008/sheet.png` do
      checkout antigo) e preencher "A preencher" do brief.
- [ ] 1. SILHUETA primeiro: pose do papel, peça de identidade, arma na horizontal, anti-caixa (ombro > cintura > quadril,
      cunhas e chanfros, cabeça nunca caixa ou cilindro puro, pernas um pouco mais longas, ombro sem 90 graus).
      Julgar só a linha 1 do review.png (preto no branco: frente, lado, câmera de partida).
- [ ] 2. COR: slots da paleta (64x64, uma cor por peça, sem contorno preto), topo claro, acento saturado no alto,
      corpo fora do azul/vermelho de time. Julgar as linhas 2 e 3.
- [ ] 3. ESCALA DE PARTIDA: linhas 3 e 4 do review.png. O que não aparece ali sai ou engrossa.
- [ ] 4. Clipes: `clips.png` (idle, walk, ataque), `attack_gate.py`, `mesh_lint.py`.
- [ ] 5. REVISOR CEGO: aprova ou lista correções (prompt em docs/MODEL-IMPROVE-METHOD.md). Repetir de 1 a 4 até passar
      ou até a 5a iteração.
- [ ] 6. Relatar: iterações, veredito do revisor, norm/escala, tris, o que ficou de fora e por quê.

## Registro
| iteração | o que mudou | revisor |
|---|---|---|
| 1 | potes dos flancos viram dois tambores de guerra de pele creme com aro laranja, pele virada para cima e para fora; machado vira baqueta-maça de cabeça clara erguida à frente (rider nas juntas); placa de ombro do kodo passa de aço para couro (aço é do o00B); colete vinho no lugar do vermelho, faixa da cabeça laranja. off disc 0,02; gate chop FAIL (root 0,26 > 0,15: igual no script do HEAD, vem do clipe da família mounted, não do modelo); 1772 tris; lint 0/0/0 | PASS (8/8) |
| 2 | p3: cavaleiro como humanoide (tronco em cunha com ombros caídos, colete vinho aberto no peito, cinto com fivela, cabeça em planos com topo um tom acima, presas, joelho, bota com bico e sola); braço direito 0,54 -> 0,40 m no ombro (era mais grosso que o esquerdo e que meio tronco), os dois iguais com cotovelo e braçadeira; luva fechada no cabo da baqueta com polegar, cabo passando atrás do punho; luva esquerda fechada nas rédeas. Rédeas presas ao antebraço: a medida do golpe as leu como arma (chop com a mão esquerda, 1,56 H) | auto: FAIL (ataque trocou de mão) |
| 3 | p3: rédeas presas ao dorso do kodo (spine.2) em vez do antebraço. Tambores, baqueta e juntas iguais. Caixa 3,73 x 5,49 igual; off disc 0,02; chop 1,16 -> 1,17 (root 0,26 igual: clipe da família); 1772 -> 2192 tris; lint 0/0/0; clips: baqueta na mão, golpe com a direita | auto: R1-R8 PASS; o ombro direito do osso continua 17 cm abaixo do esquerdo (pose da baqueta erguida, não mexi por causa do portão) |
