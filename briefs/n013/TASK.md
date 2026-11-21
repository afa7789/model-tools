# TASK n013

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n013.py`, a sheet atual (`artifacts/model-sheets/hand/n013/sheet.png` do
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
| 1 | pose do papel brute (punhos mais altos e à frente); sela de pelo cinza-azulado (corcova dos ombros e dorso); espinhos de gelo ciano 1,5x mais grossos e rombudos da nuca à cintura (altura do topo mantida); dois chifres curtos de gelo; cabo engrossado; lanterna do peito sai. off disc 0,09; gate keyed_sweep PASS, keyed_overhead PASS; 952 tris; mesh_lint 0/0/0 | FAIL 7/8 (R5: ciano perde contraste no disco azul; corpo alto no disco) |
| 2 | espinhos e chifres em ciano-esverdeado (separa do disco azul), sela um pouco mais escura. off disc 0,09; gate keyed_sweep PASS, keyed_overhead PASS; 952 tris; mesh_lint 0/0/0; altura da caixa 2,978 m (antes 2,996) | PASS 8/8 |
| 3 | p3b: braços enormes em cunha com cotovelo, punho roxo de nós largos com polegar e garras; pernas em cunha com joelho, tornozelo roxo em cunha, pé de macaco com garras; arcada da testa; off disc 0,09; gate keyed_sweep PASS (1,31), keyed_overhead PASS (1,51); mesh_lint 0/0/0; tris 1492 | autoavaliação estrita: ok (sela e espinhos ciano iguais) |
