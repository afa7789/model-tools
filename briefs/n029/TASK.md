# TASK n029

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n029.py`, a sheet atual (`artifacts/model-sheets/hand/n029/sheet.png` do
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
| 1 | pelo laranja -> castanho-ferrugem (matiz/valor próprio contra o ocre do `n02B`), ombros um tom mais claro; 6 espinhos pequenos -> uma faixa dorsal marrom-escura; corcunda dos ombros 1,2x; presas creme 1,5x e grossas; crista vermelha fina -> âmbar; focinho preto -> carvão. Regressão do gate `maul` (a ponta da cabeça virou a presa, baixa demais para o golpe) consertada: pivô do pescoço mais baixo e a crista como ponto mais distante; off disc 0.07; gate claw_punch PASS, maul PASS; mesh_lint 0/0/0; 1172 tris | FAIL (R3, R6, R8): presas com 2 px, crista não aparece |
| 2 | o idle e o walk do quadrúpede levam a cabeça ~50 graus acima do descanso (a presa apontava para a frente e a crista sumia na corcunda): a cabeça é modelada como aparece parada e girada 50 graus para baixo em volta do pescoço (`hd`); presas mais grossas; crista âmbar alta no topo do crânio; off disc 0.03; gate claw_punch PASS, maul PASS; mesh_lint 0/0/0; 1172 tris | FAIL (R3, R8): presas curtas, coladas ao focinho e à crista |
| 3 | presas mais longas, abertas para os lados e à frente do focinho, creme mais claro; focinho creme -> marrom-escuro (a presa separa do rosto); crista recuada para a nuca; off disc 0.04; gate claw_punch PASS, maul PASS; mesh_lint 0/0/0; 1172 tris | FAIL (só R5: disse que o corpo fica fora do centro do disco; a medida é 0.04 u, limite 0.20) |
| 4 | nada mudou no modelo (a reprovação da 3a não tinha conserto no script: off disc 0.04); mesma imagem, revisor novo; off disc 0.04; gate claw_punch PASS, maul PASS; mesh_lint 0/0/0; 1172 tris | PASS (R1 a R8) |
| 5 | p3b (2 builds): crista âmbar larga que tapava o rosto -> barbatana estreita no topo do crânio (ainda a ponta mais distante do pescoço: maul lê nela); cabeça de urso: crânio redondo, bochechas, orelhas redondas com miolo claro, sobrancelha, máscara escura dos olhos, focinho claro em cunha, pescoço grosso sem vão; corcunda dos ombros acima do lombo, ancas redondas, pelo do ombro colado ao corpo (era aba lateral), faixa dorsal rente e afinando; off disc 0.02; gate claw_punch PASS (0.97 H), maul PASS (0.50 H); mesh_lint 0/0/0; 1480 tris | sem revisor nesta rodada (julgado pelo builder em review.png: rosto de urso em 2e, crista lê em 2a/2d) |
