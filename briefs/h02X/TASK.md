# TASK h02X

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h02X.py`, a sheet atual (`artifacts/model-sheets/hand/h02X/sheet.png` do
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
| 1 | Repintado ciano dessaturado médio, sem espelho d'água, punhos fechados 1,4x petróleo com braçadeira aqua, crista de espuma 1,3x (topo, dois lobos, rolo à frente), tiras finas removidas; off disc 0,11; punch PASS 0,75, dual_chop PASS 1,19; mesh_lint 0/0/0; 732 tris | PASS (R8 parcial: rolo e punho de trás leem pior em 3c) |
| 2 | REFAZER (pedido do usuário 2026-11-19): corpo líquido. Reescrito sem tronco musculoso nem punhos: coluna d'água com crista central que quebra à frente e duas cristas de ombro enroladas com espuma, aqua médio, poça escura pequena, gotas, braços em jato com respingo; pesos por altura (ondula nos clipes); `hand="L:-;R:-"`. dual_chop reprovava por `gap` 0,15 (jatos longe dos ossos): juntas do braço postas na dobra da malha; off disc 0,06; punch PASS 0,76, dual_chop PASS 0,68; 920 tris | FAIL (R1 espiral sem direção, R5 descentrado, R7 coluna reta e pontas octogonais, R8 duas cristas de ombro não leem) |
| 3 | Cristas de ombro afastadas (x 0,95) e mais baixas, ligadas à coluna; crista central mais ereta e curta à frente, coluna afinada na cintura, rabicho mais curto, respingo em leque chato; off disc 0,03; punch PASS 0,70, dual_chop PASS 0,79; mesh_lint 0/0/0; 944 tris | PASS (R6 falha: acento aqua do lombo não se separa do corpo; R5 e R8 no limite) |
| 4 | FASE 3 (2026-11-19): mesma massa lisa do h02W, maior: tronco largo, ombros redondos, punhos em gota, gancho que quebra num rolo de espuma (bola clara + duas menores); filete de peito; sem gotas soltas; K=0,83 (escala 1,139); off disc 0,13; punch PASS 0,63, dual_chop PASS 0,64; mesh_lint 0/0/0; 1580 tris | ver relatório da fase 3 |
| 5 | FASE 3, passe final: dois revisores cegos nas fotos do jogo (com e sem o shader) leram gelo/cristal por causa das faixas de tom empilhadas e dos filetes claros: a massa fica de UM tom (mais escura só onde empoça), espuma só no bulbo da crista, sem filetes, pé mais largo que assenta; gates PASS; mesh_lint 0/0/0 | sem revisão nova (limite de subagentes atingido): pacote em artifacts/review/models-p3/elemental |
| seq | leva seq (2026-11-19). Ler na partida: o elemental de água do meio, maior que o h02W e menor que o h02Y. Falha: lia cristal/gelo e mão; os três do mesmo tamanho. Mudança: refeito no kit hand_parts_water (pele contínua, sombreada redonda): coluna de onda com crista central de espuma e duas cristas de ombro, poça, braços em jorro; um tom mais fundo que o h02W. punch PASS (0,88 H), dual_chop PASS (0,91 H); lint 0/0/0; tris 1760; pegada 0,449 -> 0,588 | comparação cega antes x depois em jogo: a nova lê mais como água, por pouco (a antiga tinha a frente mais clara, mas lia mão de cristal). Revisão completa em espera: no h02W as três rodadas reprovaram pelo material lido em jogo (brilhos e faixas do shader water) |
| seq | leva seq (2026-11-19). Shader novo e colisão no teto. Rodadas: crista com três cristas (lia calombo com faixa; M3 e M6), braços longos à frente; final: ARREBENTAÇÃO larga (parede de onda que enrola à frente com uma linha comprida de espuma por cima), sem cristas de ombro, braços um tom acima do corpo. Largura do braço: jorros de 0,27, mais finos que o corpo. punch PASS (0,85 H), dual_chop PASS (0,81 H); lint 0/0/0; pegada 0,449 -> 0,508 | revisor cego, 3 revisões completas com o shader novo: FAIL (M3, M6) / FAIL (M1, M3, M5, M6, O4) / FAIL (M1, M2 vidro, M3, M6, O3). Material lido como água/gel em duas das três. NÃO aprovada. Comparação cega de três versões em jogo: a arrebentação larga é claramente a melhor (antiga: cristal e mão). Fica a arrebentação |
