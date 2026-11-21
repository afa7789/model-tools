# TASK n00Z

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n00Z.py`, a sheet atual (`artifacts/model-sheets/hand/n00Z/sheet.png` do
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
| 1 | pose shoulder nas juntas (direita segura o cabo à frente do peito, esquerda pende); alabarda vertical trocada por lâmina larga deitada na ombreira direita a 56 graus, dorso de aço embaixo e fio verde vivo em cima; chifres creme 1,6x abertos para os lados (x até 0,92 m); olhos verdes maiores; ombreiras lisas com borda dourada grossa; paleta azul-petróleo (sai o preto). off disc 0,06; gate chop_2h PASS (1,47 H), slice_2h PASS (1,44 H), spin_2h PASS (1,10 H) (no HEAD o spin_2h reprovava: 0,46 H, arm 0,09); lint 0/0/0; 1048 tris | PASS 7/8 (R8 FAIL parcial: de perfil os dois chifres se sobrepõem num espinho só; do lado esquerdo a lâmina aparece cruzando o peito) |
| 2 | p3c: manopla direita fechada no cabo, esquerda aberta com polegar; cotoveleira e joelheiras douradas. off disc 0,06; chop_2h/slice_2h/spin_2h PASS; tris 1240 | revisor cego p3: 1a FAIL (R2/R10 julgados nos quadros de golpe, R8 chifres) -> chifres 1,25x; 2a FAIL 8/10 (R7 elmo/lâmina em bloco de perfil, R10 golpe não aparece nos 3 quadros amostrados). NÃO aprovada |
| 3 | p3c perna 2: elmo com nuca em cunha e queixo estreito, dorso da lâmina mais fino, manopla esquerda maior (0,22). gates PASS; tris 1240 | revisor cego (ciclo de ataque + folha): 3a 9/10 FAIL R10 (mão esquerda fina; brasa do FX lida como peça solta); 4a PASS 9/10 (R7) |
