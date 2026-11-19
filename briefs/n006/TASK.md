# TASK n006

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n006.py`, a sheet atual (`artifacts/model-sheets/hand/n006/sheet.png` do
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
| 1 | pose fwd nas juntas (as duas mãos na katana, cotovelos dobrados); espada vertical trocada por katana 1,4x deitada à frente (lâmina larga clara, dorso cinza, guarda redonda dourada, cabo escuro); bainha vinho para trás; livro no cinto; ombros em cunha creme; braçadeiras ciano nos dois braços; olho de vidro no centro; casaco jade (par com n00Y), preto trocado por petróleo-carvão. off disc 0,19; gate chop PASS (2,14 H), slice_horizontal PASS (1,95 H) (no HEAD: PASS 1,71 / 1,57); lint 0/0/0; 984 tris | PASS 7/8 (R8 FAIL parcial: a lâmina larga e reta lê como espada larga e não como katana; a guarda redonda não se lê; nas vistas de frente a ponta cai na diagonal) |
| 2 | p3: corpo atlético e esguio (tronco 0,48 -> 0,42 no ombro e 0,27 na cintura, braços de raio 0,21 -> 0,13 com cotovelo, elmo 0,32 -> 0,28, ombros em cunha menores, coxa/joelheira/greva/bota com sola e biqueira), punhos fechados nas duas mãos no cabo, katana de um gume levemente curva (meio 6 cm abaixo da corda, dorso escuro), fivela; juntas e ponta da lâmina iguais; off disc 0,19; gate chop PASS 2,16 H / slice_horizontal PASS 1,97 H (antes 2,14 / 1,95); mesh_lint 0/0/0; 1404 tris | auto: R1-R8 PASS |
