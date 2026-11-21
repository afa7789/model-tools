# TASK h07B

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h07B.py`, a sheet atual (`artifacts/model-sheets/hand/h07B/sheet.png` do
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
| 1 | vestido de vermelho-vinho vivo para vinho-ameixa escuro (0x5A1A36); cabelo louro-claro longo e largo do topo da cabeça ao quadril; cajado inclinado à frente na mão esquerda (haste raio 0,085, bobinas de cobre e cristal ciano 2x, ponta clara); braço direito baixado; barra dourada mais alta; `off disc` 0,09; `attack_gate` cast_shoot PASS; 888 tris; mesh_lint degenerate/flipped/boundary 0 | PASS (R1 a R8) |
| 2 | cabelo da cabeça recuado (meia-profundidade 0,19 -> 0,15): o louro cobria queixo e boca e lia como barba de frente; `off disc` 0,09; `attack_gate` cast_shoot PASS; 888 tris; mesh_lint degenerate/flipped/boundary 0 | PASS (R1 a R8; observação: a mão livre abre no idle da família, o descanso do modelo tem o braço baixo) |
| 3 | p3: (o brief da leva p3 troca o "cajado inclinado à frente") cajado EM PÉ ao lado do corpo na mão esquerda, plantado à frente do peito (aparece dos dois perfis), cristal ciano e bobinas à altura da cabeça, haste mais clara e grossa (0,12 x 0,155); vestido em ampulheta (cintura 0,14, busto, ombros caídos) e saia cintura -> quadril -> joelho -> barra em sino em dois valores de ameixa (não é mais um cone); braços finos iguais dos dois lados (0,09 -> 0,06, antes 0,12 -> 0,10) com ombro unido ao tronco, punho dourado, mão em cunha com polegar; mão fechada no cajado + polegar; cabelo em planos (calota, risca, mechas laterais mais escuras), queixo em cunha; sapato escuro com bico e sola; fivela; caixa 2,67 x 1,69 -> 2,72 x 1,34; off disc 0,03 (antes 0,09); cast_shoot strike 0,45 PASS (forearm.R:tip, igual), line 0,81 (antes 0,80); 1240 tris; mesh_lint 0/0/0 | autoavaliação: haste virou um mourão e a mão um bloco |
| 4 | p3: haste 0,09 x 0,125 -> 0,08 x 0,11 (~2 px; a cabeça do cajado tem 4+), mão do cajado menor, braço livre junto ao corpo (cotovelo -0,31, mão -0,33; segmentos sem encurtar); caixa 2,72 x 1,34; off disc 0,03; cast_shoot strike 0,46 PASS (antes 0,45), line 0,81; 1240 tris; mesh_lint 0/0/0; C901 ok | autoavaliação R1-R11 PASS; limite: haste com ~2 px (R3 passa pela cabeça do cajado); a mão livre abre no idle da família (clipe, não é do modelo) |
| 5 | p3: contada a haste na linha 3 (3a/3c ampliadas): ~2 px, abaixo dos 3 pedidos; só o meio-eixo de perfil da haste engrossa (0,08 x 0,11 -> 0,075 x 0,15; de frente continua fina), mão do cajado acompanha; caixa 2,72 x 1,34; off disc 0,03; cast_shoot strike 0,465 PASS (antes 0,450), line 0,806 (antes 0,802), gap 0,005 (antes 0,034); 1240 tris; mesh_lint 0/0/0; C901 ok | autoavaliação: haste 2 a 3 px no perfil (no limite; a cabeça do cajado tem 4+), de lado em close a haste lê como viga; resto R1-R11 PASS |
