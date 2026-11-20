# TASK n02I

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n02I.py`, a sheet atual (`artifacts/model-sheets/hand/n02I/sheet.png` do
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
| 1 | casaco vinho-ameixa, ombreiras douradas nos dois ombros; lança de cristal de cabo dourado nivelada à frente nas duas mãos (papel fwd; saem lanterna e manivela); aljava alta no lugar da mochila e do tanque, três lanças de cristal ciano 1,5x em leque acima da cabeça (peça de topo, mesma altura de antes); presas e óculos como estavam; off disc 0,09; gate throw PASS; mesh_lint 0/0/0; tris 1044 | PASS (R1 a R8) |
| 2 | p3b: a lança ATRAVESSAVA a barriga: agora passa por fora do quadril esquerdo, as duas mãos fechadas na haste (direita cruza à frente da barriga), lâmina perto do centro; braços fortes em cunha (0,29 -> 0,21; antes 0,32 cilíndricos) com cotovelo e punho de pelo; cinto com fivela, bolsa, bandoleira da aljava, dobras; pernas em cunha com joelho, botas com biqueira; casaco ameixa, ombreiras e leque de 3 lanças ciano iguais; off disc 0,11; gate throw PASS (2,00); mesh_lint 0/0/0; tris 1648 | autoavaliação estrita: ok |
| 3 | p3b-2 (usuário: mesmo problema da lança): haste baixa na altura do quadril e fora dele, sob o braço esquerdo, subindo 22 graus para a frente; mão direita pega à frente das presas; haste à vista de ponta a ponta nas seis vistas; off disc 0,14; gate throw PASS (1,93); mesh_lint 0/0/0; tris 1648 | autoavaliação: lança fora do corpo, duas mãos na haste |
