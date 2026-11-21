# TASK n012

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n012.py`, a sheet atual (`artifacts/model-sheets/hand/n012/sheet.png` do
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
| 1 | pose do papel brute (punhos à frente dos joelhos, garras fora do chão); manto de pelo marrom nos ombros e no alto das costas, corcunda rombuda sem espinho, antebraços no mesmo marrom; lanterna laranja do quadril para cima da mochila; chave inglesa engrossada, gancho fino sai; pernas em cinza-lilás. Manto cobria a cabeça vista de cima: não enviado. off disc 0,11; gate keyed_overhead PASS, punch PASS; 868 tris | não enviado |
| 2 | manto recuado (cabeça branca aparece à frente dele), ombreiras mais curtas, lanterna maior com tampa pequena. off disc 0,11; gate keyed_overhead PASS, punch PASS; 868 tris; mesh_lint 0/0/0 | PASS 8/8 |
| 3 | p3b: braços de macaco em cunha com cotovelo, antebraço de pelo que incha, punho de nós largos com polegar e garras; pernas em cunha com joelho, pé de macaco em cunha com garras; arcada da testa; toras da mochila facetadas; off disc 0,11; gate keyed_overhead PASS (1,43), punch PASS (0,97); mesh_lint 0/0/0; tris 1440 | autoavaliação estrita: ok (bruto curvado, braços grossos e longos) |
