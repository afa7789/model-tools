# TASK n01N

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01N.py`, a sheet atual (`artifacts/model-sheets/hand/n01N/sheet.png` do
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
| 1 | abdômen preto -> vinho-escuro; presas amarelo-ouro 1,2x (mais grossas e mais longas); ferrões das patas 2x mais grossos e mais longos, espinho do joelho 2x; amarelo mais saturado; off disc 0.02; gate bite PASS, keyed_scratch PASS (no HEAD os dois reprovavam por root 0.62/0.16); mesh_lint 0/0/0; 1396 tris | PASS (falhou só R4: 3 blocos de valor) |
| 2 | p3b (1 build, só defeito R4): sela ameixa mais clara no topo do abdômen (4o bloco de valor); forma igual; off disc 0.02; gate bite PASS (1.33 H, root 0.58), keyed_scratch PASS (1.86 H); mesh_lint 0/0/0; 1456 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
