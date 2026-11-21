# TASK z000

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/z000.py`, a sheet atual (`artifacts/model-sheets/hand/z000/sheet.png` do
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
| 1 | só `quills()`: espinhos do dorso 1,3x (0,80 m -> 1,04 m), base 0,05 -> 0,075 e ponta 0,006 -> 0,02 de meia-largura, leque mais aberto para trás e para fora; pontas abaixo do topo das hastes (1,76) e antes da ponta da cauda: caixa de descanso igual, tronco intocado. off disc 0,07; `keyed_quill_volley` PASS (strike 0,49 H, igual ao HEAD); 1276 tris; lint 0/0/0 | PASS 7/8 (só R6: olho laranja de 1 px some na linha 3; não mexido, o tronco/cabeça ficam como estão por decisão) |

Altura medida (mesh_lint pivot.height): 1,888 m, igual ao HEAD.
