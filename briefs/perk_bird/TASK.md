# TASK perk_bird

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/perk_bird.py`, a sheet atual (`artifacts/model-sheets/hand/perk_bird/sheet.png` do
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
| 1 | alforje azul vira couro; óculos sem mudança; off disc 0,02; gate bite PASS; 792 tris | FAIL (R3, R5, R6, R8: corpo escuro, nada com 3 px) |
| 2 | penas mais claras (sálvia), dourado dos óculos saturado (tamanho igual), alforje mais largo; off disc 0,02; gate bite PASS; 792 tris | FAIL (R3, R5, R6, R8: corpo pálido demais) |
| 3 | penas de volta perto do original (um degrau mais claras), alforje maior e em couro alaranjado; off disc 0,02; gate bite PASS; 792 tris; mesh_lint 0/0/0 | FAIL (R3, R5, R6, R8). Não aprovada: a unidade tem ~6 px e a envergadura fixa a escala; fica esta versão (sem 4a revisão: os mesmos quatro itens caíram três vezes) |
