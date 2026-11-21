# TASK u00F

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/u00F.py`, a sheet atual (`artifacts/model-sheets/hand/u00F/sheet.png` do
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
| 1 | Caveira e chifres creme (órbitas escuras), costelas creme grossas, sem vermelho (base de rocha, coroa amarela), punhos de rocha 1,3x com fendas amarelas; off disc 0,01; punch PASS 0,59, dual_chop PASS 0,89; 1184 tris | FAIL (R1 perfil sem direção, R5 rocha escura some nos discos, R8 caveira escondida pela coroa) |
| 2 | Caveira maior e adiantada, chifres grossos abertos à frente, coroa recuada e varrida para trás, punhos adiantados, rocha mais clara e quente, tronco de lava mais grosso, base menor; punch regrediu (0,48) e voltou com `hand="L:-;R:-"`; off disc 0,02; punch PASS 0,72, dual_chop PASS 0,75; mesh_lint 0/0/0; 1184 tris | PASS (R8 parcial: de perfil a caveira é uma lasca creme) |
| 3 | REFAZER (pedido do usuário 2026-11-19): corpo de chama. Reescrito sem rocha, placas, caveira nem chifres: miolo amarelo mais alto, coroa de 9 línguas em cunha curva varridas para trás (laranja fundo, pontas vermelho profundo), gotas de lava, poça vinho-carvão pequena, braços em língua grossa com punho de chama, dois olhos escuros; pesos por altura (ondula nos clipes); `hand="L:-;R:-"` mantido; off disc 0,04; punch PASS 0,84, dual_chop PASS 0,59; mesh_lint 0/0/0; 976 tris | PASS (R8 falha: na linha 3 as línguas se fundem num bloco laranja, poucas pontas distintas) |
| seq | leva seq (2026-11-19). Só acabamento na silhueta de lorde. Ler na partida: lorde de fogo com chifres, ombreiras de rocha, punhos grandes e cauda de chama. Falha: chifres de 1 px, corpo num laranja só, lascas de chama soltas. Mudança: chifres 2x mais grossos e mais longos com ponta clara, espinhos das ombreiras grossos, esterno e miolo 2x com placas de rocha no peito (três valores), três línguas grossas que nascem dentro da cauda (uma cauda só). Largura do braço: fica a original, mais estreita que o tronco (0,36 contra 0,58); afinar (r2) fez os punhos, que são a arma, sumirem. punch PASS (0,58 H), dual_chop PASS (0,54 H); lint 0/0/0; tris 1660; pegada 0,321 -> 0,347 | revisor cego: r1 M1 a M6 PASS, FAIL por dois itens O (O1 miolo pouco distinto com o shader lava, O5 pontas finas); r2 (miolo grande, braços finos) FAIL em 5 M; r3 (chifres abertos para os lados) FAIL (M2, M4 chifres grandes demais, O5, O6). NÃO aprovada pela régua; fica a r1. Comparação cega antes x r1: r1 claramente melhor (chifre legível, cauda única) |
