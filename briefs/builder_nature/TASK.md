# TASK builder_nature

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_nature.py`, a sheet atual (`artifacts/model-sheets/hand/builder_nature/sheet.png` do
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
| 1 | chapéu 0,85x inclinado 20 graus para trás (pilha de troncos num eixo inclinado), dourado mais saturado, borda clara, 4 pintas creme grandes (0,19) no topo; rosto de nó maior e à frente, olhos castanhos (não quase-preto); almofadas de musgo dos ombros à frente e maiores; torneira e alça do balde engrossadas. off disc 0,06; gate big_arm_slam PASS, punch PASS; 1136 tris, 52 peças; mesh_lint 0/0/0; C901 ok | revisão 1: veredito PASS mas com R2 "FAIL parcial" (contraditório: R2 é obrigatório); revisão 2 (mesma imagem, revisor novo): FAIL (R1: coluna quase simétrica no perfil; R8: balde e torneira não se leem) |
| 2 | frente e costas no perfil: nariz de galho claro apontando para a frente, antebraços e balde 0,34 à frente do tronco (joints), chapéu recuado e inclinado 26 graus, placa do peito mais saliente; balde maior (0,28 a 0,38) em madeira clara, torneira em latão mais claro. off disc 0,04; gate big_arm_slam PASS, punch PASS; 1156 tris, 53 peças; mesh_lint 0/0/0; C901 ok | revisão 3: PASS 8/8 (ressalva: balde e torneira pequenos a 720p); aprovada, fica esta |
| 3 | p3b (1 build): braços de galho em P.limb (0,28 -> 0,26 afinando a 0,18) com nó no cotovelo, mão fechada na alça do balde (P.fist), mão esquerda aberta com dedos de graveto, nó nos joelhos, sulcos da casca no tronco, cinta de cipó e bolsa de sementes; chapéu de cogumelo, musgo, balde, torneira e paleta iguais; off disc 0.04; gate big_arm_slam PASS (1.19 H), punch PASS (0.88 H); mesh_lint 0/0/0; 1596 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
