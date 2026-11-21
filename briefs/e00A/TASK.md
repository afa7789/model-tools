# TASK e00A

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e00A.py`, a sheet atual (`artifacts/model-sheets/hand/e00A/sheet.png` do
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
| 1 | fumaça verde espectral, chama verde no topo do elmo, cabelo verde vivo, crescentes 1,2x mais claros e grossos, preto -> ameixa | PASS (8/8) |
| seq | leva seq (2026-11-19). Ler na partida: vingadora de armadura violeta, chama verde no elmo, asas de sombra e um ANEL de lâminas claro na mão. Falha: asas uma massa escura só, anel fino e baixo junto da coxa, acento pequeno. Mudança (3 rodadas): asas em duas lâminas largas por lado, metade de fora em violeta claro; anel 1,3x, aro 0,12 grosso, seis dentes grossos, erguido ao peito e à frente, lavanda-cinza em vez de branco; braço do anel 1,7x e violeta claro; chama do elmo, olhos e gema do peito maiores; caudas de fumaça soltas tiradas. slice_horizontal PASS (1,19 H), chop PASS (1,26 H); off disc 0,10; lint 0/0/0; tris 2400 | revisor cego no ciclo em jogo: r1 FAIL (M5, O5, O6), r2 FAIL (M5, O1, O5, O6), r3 PASS (só O6: braço do anel quase escondido atrás do anel) |
