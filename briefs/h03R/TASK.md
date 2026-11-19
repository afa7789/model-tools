# TASK h03R

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h03R.py`, a sheet atual (`artifacts/model-sheets/hand/h03R/sheet.png` do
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
| 1 | corpo de índigo para cinza-violeta; um único raio ciano 3x mais grosso como cauda varrida para trás (miolo claro) no lugar dos raios finos dos punhos e garfos; aros dourados das ombreiras 1,5x em ouro vivo, faísca ciano em cima de cada ombreira (no tronco), punhos com aro de ouro, núcleo do peito de branco para ouro (não confundir com a estrela do h03P); off disc 0,13; staff_point PASS; lint 0/0/0; 1024 tris | FAIL (R7: ombreiras em bloco, ombro em 90 graus; R8: a cauda lê como bloco de cristal, sem dentes em Z) |
| 2 | cauda refeita em zigue-zague de 5 segmentos com dentes em x (de cima) e em y (de perfil), mais longa e mais fina (0,44 m); ombreiras chanfradas a 45 graus do pescoço para fora; cintura mais fina; off disc 0,17; staff_point PASS (0,36 H); lint 0/0/0; 1036 tris | PASS 7/8 (R8: do lado vermelho a cauda fica meio escondida atrás do corpo e lê como cristais) |
