# TASK n00T

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n00T.py`, a sheet atual (`artifacts/model-sheets/hand/n00T/sheet.png` do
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
| 1 | listras do abdômen: duas selas largas lima-claro só na metade de cima (eram três anéis oliva); escala e caixa iguais. off disc 0.01; gate bite FAIL (root 0.99 > 0.6: o script do HEAD reprova igual, não é regressão); mesh_lint 0/0/0; tris 1416 | PASS (R8 parcial: na linha 3 as duas listras fundem numa mancha lima) |
| seq | leva seq (2026-11-19). Ler na partida: aranha baixa de abdômen listrado verde-lima que dá o bote. Falha: `bite` reprovava o gate (raiz 0,99 > 0,6: com fit=True o bote era medido pelo comprimento de um corpo baixo). Mudança: sem fit=True (raiz 0,41, golpe 0,72 H, PASS); rodada 2 do modelo: pernas 1,5x mais grossas, par que ergue no bote claro e 1,75x, presas claras grossas, crista de olhos verde no alto da cabeça. lint 0/0/0; tris 1436; off disc 0,00 | revisor cego no ciclo em jogo: rodada 1 FAIL (M3, M6, O3, O5), rodada 2 PASS (só O5: pernas de trás finas) |
