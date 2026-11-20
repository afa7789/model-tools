# TASK e00G

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e00G.py`, a sheet atual (`artifacts/model-sheets/hand/e00G/sheet.png` do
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
| 1 | papel shoulder: braço direito dobrado à frente do ombro (joints), peso de ferro virou bola de demolição facetada 2x em laranja-brasa (topo âmbar, cinta de ferro) na corrente grossa (0,09), erguida atrás e acima da cabeça, puxada para o centro (lê dos dois lados); nariz e ferro fora do quase-preto; sem pintas. off disc 0,01; gate flail_sling PASS; 1024 tris, 52 peças; mesh_lint 0/0/0; C901 ok | PASS 7/8 (R4: corpo todo lilás claro, pés não escuros; corrente pouco legível); aprovada, fica esta |
| 2 | p3b (1 build): braços médios de gnoll (0,23 -> 0,19 afinando a 0,12) em P.limb com cotovelo, punho fechado na corrente (P.fist) e pata aberta à esquerda (P.mitten), braço livre com cotovelo atrás e punho à frente; pernas em cunha com joelho, patas escuras de hiena com três garras claras (pés escuros: R4), juba escura nos ombros, focinho escuro em cunha, mandíbula, dentes, sobrancelhas (saíram as caixas), capuz em pirâmide de 6 faces com ponta clara, corda a tiracolo e bolsa; bola de demolição e paleta iguais; off disc 0.01; gate flail_sling PASS (1.76 H); mesh_lint 0/0/0; 1620 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
| seq | leva seq (2026-11-19). Tentativa NÃO instalada (script em scratchpad/seq/e00G/e00G.r2.py): bola mais baixa encostada nas costas e corrente grossa inteira até o punho | revisor cego: r1 sem unidade no quadro (a captura estava fora), r2 FAIL (M1, M2, M3, M5, M6): em jogo a unidade fica minúscula e meio escondida atrás do boneco de treino; com a bola baixa o acento laranja SOME de cima. A versão antiga mostra a bola: sem mudança. Câmera que enquadra: --cam 0,0,0.45 |
