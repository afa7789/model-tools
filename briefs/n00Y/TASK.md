# TASK n00Y

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n00Y.py`, a sheet atual (`artifacts/model-sheets/hand/n00Y/sheet.png` do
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
| 1 | pose shoulder nas juntas (direita dobrada com a mão à frente do peito, esquerda pende); espada de ponta para baixo trocada por espada 1,4x deitada na ombreira direita a 30 graus, lâmina larga ciano com fio claro, motor carvão e escape no punho; aba do elmo 1,8x em creme com copa em cunha e coroa de 5 pontas grossas douradas; ombreiras em cunha (saem os discos); casaco ameixa; `hand="R:0.17,-1.8,1.05"` no build (a linha de data/hand_grip.tsv ainda descreve a pegada antiga). off disc 0,07; gate stab PASS (1,49 H), slice_horizontal PASS (1,66 H) (no HEAD: PASS 0,93 / 1,29); lint 0/0/0; 1024 tris | PASS 8/8 |
