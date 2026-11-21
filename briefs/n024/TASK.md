# TASK n024

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n024.py`, a sheet atual (`artifacts/model-sheets/hand/n024/sheet.png` do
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
| 1 | pose brute (`hand="L:-;R:-"`), aço claro, fornalha tirada, chifres brancos 1,5x, aro-coroa, faixas de ombro, gema laranja nas costas; off disc 0,12; gate keyed_overhead/keyed_sweep PASS; 1248 tris | FAIL (R3, R8): chifres finos, no perfil só um pico; coroa não lê |
| 2 | chifres de touro grossos (abrem e curvam para a frente), aro-coroa maior, gema mais vermelha com engaste maior; off disc 0,12; gate keyed_overhead/keyed_sweep PASS; 1248 tris | PASS 8/8 |
| 3 | p3c perna 2 (polimento): braço em cunha, cotoveleira, polegar nos punhos, pé em calcanhar/peito/bico. gates PASS; off disc 0,12; tris 1416 | PASS 10/10 |
