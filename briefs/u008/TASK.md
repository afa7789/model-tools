# TASK u008

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/u008.py`, a sheet atual (`artifacts/model-sheets/hand/u008/sheet.png` do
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
| 1 | colar de aço (disco com a caveira saindo do meio) no alto; duas correntes de aço em X por cima da corcunda; corpo creme-rosado; 3 garras grossas por manopla; olhos maiores; dentes e vão preto fora. off disc 0.02; gate claw_rake PASS, dual_chop PASS; tris 1060 | sem revisão |
| 2 | aço mais claro (não somir na pedra). off disc 0.02; gate claw_rake PASS, dual_chop PASS; mesh_lint 0/0/0; tris 1060 | FAIL (R3, R8: colar sem forma de anel, correntes não aparecem, manoplas finas) |
| 3 | colar maior que a caveira com miolo escuro (anel em planta); correntes em aço escuro, mais largas, com elos claros; manoplas mais largas e escuras, garras mais abertas. off disc 0.02; gate claw_rake PASS, dual_chop PASS; mesh_lint 0/0/0; tris 1060 | PASS (R1 a R8; X menos nítido no lado do time vermelho) |
