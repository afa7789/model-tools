# TASK e00F_tree

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/e00F_tree.py`, a sheet atual (`artifacts/model-sheets/hand/e00F_tree/sheet.png` do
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
| 1 | pose shoulder: braço direito próprio (punho erguido à frente do ombro), tronco grosso sai do punho, deita no pedregulho do ombro e aponta para trás e para cima; copa em verde mais claro que o musgo; pé arrancado com raízes; off disc 0,04; gate chop PASS, slice_diagonal FAIL (thrust 0,48 < 0,5, grip medido); 1164 tris | sem revisão |
| 2 | hand="R:0,-1.2,1.2" (a corda real dava 0,42 H); off disc 0,04; gate chop PASS, slice_diagonal PASS; 1164 tris; mesh_lint 0/0/0; SHEET_ID=e00F | PASS (falha só R7: ombros em bloco, herdados do e00F) |
