# TASK n02Y

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02Y.py`, a sheet atual (`artifacts/model-sheets/hand/n02Y/sheet.png` do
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
| 1 | pose shield: escudo redondo à frente no braço esquerdo, marreta 1,3x baixa na direita; gola-funil única clara; jaqueta ferrugem (saiu o oliva), ombreiras ardósia e botas carvão-marrom (saiu o preto); off disc 0,10; gate chop PASS, slice_horizontal PASS; 1320 tris | FAIL 6/8 (R2, R8: escudo é uma lasca no perfil, marreta some de um lado) |
| 2 | escudo mais ao centro e à frente, aro de 0,3 m de espessura e bossa laranja saliente; marreta nivelada com a cabeça à frente do corpo; off disc 0,16; gate chop PASS, slice_horizontal PASS; lint 0/0/0; 1320 tris | PASS 8/8 |
