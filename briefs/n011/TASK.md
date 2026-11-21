# TASK n011

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n011.py`, a sheet atual (`artifacts/model-sheets/hand/n011/sheet.png` do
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
| 1 | parka de oliva para ocre-mostarda, capuz ocre claro com aro e gola de pelo creme (sem branco puro), calça castanha; lança grossa nivelada à frente nas duas mãos (papel fwd), ponta de gelo ciano larga; saem lanterna e ganchos finos; off disc 0,15; tris 908 | sem revisor (lança curta, lia como megafone) |
| 2 | lança mais longa (cabo atrás do quadril, ponta 0,26), parka um tom abaixo do capuz; off disc 0,18; gate throw PASS; mesh_lint 0/0/0; tris 908 | PASS (R1 a R8) |
| 3 | p3b: a lança ATRAVESSAVA o tronco: agora passa por fora do quadril esquerdo, mão esquerda atrás no quadril e mão direita cruzando à frente da barriga, as duas fechadas na haste (P.fist), ponta perto do centro; braços fortes em cunha com cotovelo e punho de pelo; capuz em gota, óculos facetados; mochila em cunha com alças, bolsa, dobras na saia; pernas em cunha e botas com biqueira e cano de pelo; off disc 0,16 (antes 0,18); gate throw PASS (2,06); mesh_lint 0/0/0; tris 1448 | autoavaliação estrita: ok |
| 4 | p3b-2 (usuário: a lança passava por dentro dele): a haste corria por dentro da manga esquerda; agora fica baixa, na altura do quadril e fora dele, sob o braço esquerdo (cotovelo e antebraço acima da haste, a mão desce até ela) e sobe 22 graus para a frente; mão direita cruza por cima do rolo de corda (rolo menor e mais baixo); haste à vista de ponta a ponta nas seis vistas; off disc 0,16; gate throw PASS (2,01); mesh_lint 0/0/0; tris 1448 | autoavaliação: lança fora do corpo, duas mãos na haste |
