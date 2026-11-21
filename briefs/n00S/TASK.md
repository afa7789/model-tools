# TASK n00S

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00S.py`, a sheet atual (`artifacts/model-sheets/hand/n00S/sheet.png` do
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
| 1 | tronco e braços de azul para violeta, cauda violeta mais escura; coroa de medusa em planta: 8 cobras coral grossas (0,22 m, eram 0,10) em estrela com cabeças creme, as dos lados 1,3x; dois chifres curvos creme grossos; barbatanas de laranja para lilás-claro e 3x mais grossas; garras creme maiores; ombros mais largos; anel da cauda menor e mais perto do tronco (off disc 0,18 -> 0,14); gate dual_stab PASS (0,53 H); mesh_lint 0/0/0; 1504 tris | PASS 7/8 (R4 FAIL: violeta quase uniforme, faltam blocos de valor) |
| 2 | p3b (acabamento): braços finos de conjuradora em cunhas (ombro 0,12 -> cotovelo 0,09 -> punho 0,075) com cotovelo marcado e bracelete dourado; mão grande com polegar (P.mitten) e as três garras creme. Coroa de cobras, chifres, cauda e paleta iguais. off disc 0,14; gate dual_stab PASS (0,53 H, igual); mesh_lint 0/0/0; 1688 tris | sem revisor nesta rodada (coordenador) |
| 3 | p3b r2 (revisor: lasca sob a coroa, violeta some no disco azul): tronco e ombros mais largos (0,31 -> 0,39), busto e cintura idem, braços 7 cm mais para fora, capelo de naja lavanda atrás dos ombros; paleta: tronco orquídea claro 0xCE8EDC, cauda magenta-ameixa 0x93409C com a base mais escura 0x6E2C7A, barbatanas lavanda mais claras. off disc 0,14; gate dual_stab PASS (0,53 H); mesh_lint 0/0/0; 1728 tris | revisor cego r1 FAIL -> r2 a rever (coordenador) |
| seq | leva seq (2026-11-19). Ler na partida: naga conjuradora orquídea com coroa de coral e cajado de orbe dourado. Falha: lasca fina sob a coroa, sem foco nem arma. Mudança: cajado de coral claro com orbe dourado grande na mão direita (haste 0,14 na rodada 2), papel caster (idle_caster/walk_caster), cauda um tom mais clara. Largura do braço: mantida (fina). dual_stab PASS (0,63 H); lint 0/0/0; tris 1852; pegada 0,277 -> 0,344 | revisor cego: r1 FAIL (M3 haste fina, O4, O5), r2 PASS (só O4: cauda roxa perto do azul do disco) |
