# TASK h02W

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h02W.py`, a sheet atual (`artifacts/model-sheets/hand/h02W/sheet.png` do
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
| 1 | Reescrito: só a onda (fita em arco, sem tronco nem anel), clavas longas, mint claro + espuma off-white; engrossado e topo afinado (2 builds); off disc 0,11; punch PASS 0,83; 544 tris | FAIL (R3 clavas escondidas, R6 acento não lê, R8 rolo não lê) |
| 2 | Clavas mais grossas e à frente, lombo do arco em esmeralda, rolo de espuma mais longo; off disc 0,14; punch PASS 0,70; 484 tris | FAIL (R5 base some no azul e corpo na borda do disco, R6, R8) |
| 3 | Esteira para trás (centra no disco), pé/clavas teal médio, esmeralda mais verde em 3 anéis, rolo de espuma largo; punch regrediu (0,69) e voltou com `hand="L:-;R:-"` (0,68 PASS, mãos nuas); off disc 0,01; 564 tris | FAIL (só R5: crista pendurada fora do disco) |
| 4 | Balanço da crista e esteira encurtados (caixa centrada, profundidade 2,56), pé/clavas teal saturado; off disc 0,01; punch PASS 0,68; mesh_lint 0/0/0; 564 tris | PASS (R4 falha: pé teal médio, espuma clara chapada) |
| 5 | REFAZER (pedido do usuário 2026-11-19): corpo líquido. Reescrito como onda única em fita com pesos por altura (base/spine/head: ondula nos clipes), leque largo, capa de espuma, poça escura em lobos, gotas, braços em jato com respingo (3 builds); off disc 0,04; punch PASS 0,82; mesh_lint 0/0/0; 748 tris | FAIL (R3 crista dentro do vulto e jatos finos, R6, R7 frente de golem, R8) |
| 6 | Crista alongada à frente com lábio de espuma virado para baixo, jatos mais grossos e afastados com respingo maior, acento aqua mais escuro, corpo mint mais claro, leque mais largo; off disc 0,02; punch PASS 0,94; 688 tris | FAIL (R3 crista e jatos não saem do vulto na linha 3, R6, R8 só de um lado) |
| 7 | Crista ainda mais à frente e mais grossa (espuma nos três últimos trechos), jatos que arqueiam à frente com respingo alto fora do disco, aqua mais vivo, rabicho mais baixo e fino; off disc 0,07; punch PASS 0,79; 688 tris | FAIL (R4 espuma branca em área grande, R8 braços leem como blocos brancos e poça não aparece) |
| 8 | Espuma branco-mint e trecho mint entre o acento e a espuma, jatos finos teal com respingo em leque aberto, poça escura mais larga; off disc 0,07; punch PASS 0,80; mesh_lint 0/0/0; 688 tris | PASS (R6 falha: o aqua do lombo se confunde com o mint na linha 3) |
| 9 | FASE 3 (2026-11-19, "ainda não parece água"): passe de geometria para a massa lisa do concept (2 tentativas descartadas antes: arco com filetes e lobos lia como água-viva). Uma massa só em anéis de 12 lados: coluna que abre da poça, ombros caídos, braços que escorrem grossos até a mão em gota, gancho da crista com lábio de espuma e gota presa; filetes claros no peito, costas e ombros; sem rabicho, sem gotas soltas (liam como ciscos); K=0,86 devolve a altura de antes (a escala do jogo fica 1,032); off disc 0,10; punch PASS 0,76; mesh_lint 0/0/0; 1424 tris | ver registro da fase 3 no relatório (revisor em fotos do jogo com e sem o shader `water`) |
| 10 | FASE 3, passe final: dois revisores cegos nas fotos do jogo (com e sem o shader) leram gelo/cristal por causa das faixas de tom empilhadas e dos filetes claros: a massa fica de UM tom (mais escura só onde empoça), espuma só no bulbo da crista, sem filetes, pé mais largo que assenta; gates PASS; mesh_lint 0/0/0 | sem revisão nova (limite de subagentes atingido): pacote em artifacts/review/models-p3/elemental |
| seq | leva seq (2026-11-19). Ler na partida: o menor elemental de água, uma onda que quebra à frente sobre uma poça. Falha: lia gelo/cristal e mão estendida. Mudança: corpo novo em hand_parts_water (uma pele contínua por volume, sombreada redonda com hand_unit.rounded; antes era pilha de troncos facetados, cada emenda ganhava contorno); onda de encosta atrás e crista que enrola à frente com ponta de espuma, poça em lobos, braços em jorro com punho de respingo; água-marinha média no lugar da menta pálida. punch PASS (0,83 H); lint 0/0/0; tris 1496; off disc 0,03; pegada 0,379 -> 0,518 | revisor cego no ciclo em jogo: r1 FAIL (M2, M3, M6, O5), r2 FAIL (M2, M6, O3), r3 FAIL (M1, M2, M3, O4, O5). NÃO aprovada: nas três o material foi lido como gelo/cristal por causa dos brilhos e faixas duras. Comparação cega das três versões em jogo: r2 > instalada antes > r3; fica a r2. Diagnóstico com o shader water desligado: a mesma malha lê onda lisa (folha h02W-shader.jpg); um leitor cego ainda disse cristal em 1o e gel em 2o, mas a pôs acima das duas com shader |
| seq | leva seq (2026-11-19). Depois da decisão do coordenador (shader water suavizado, poça cortada para a colisão crescer no máx. ~15%): braços colados ao flanco, poça dentro do vão dos braços, a crista inteira é água e o branco é UMA peça (rolo de espuma por CIMA da crista; sob o lábio a câmera de partida não a via), sem bolinhas brancas. Largura do braço: jorros de 0,25 m de raio, bem mais finos que o corpo (0,6). punch PASS (0,78 H); lint 0/0/0; pegada 0,379 -> 0,439 | revisor cego no ciclo em jogo, shader novo: 1a FAIL (só M2: vidro/gelo polido, + O5 bolinhas brancas) -> luz achatada no shader e branco numa peça só -> 2a PASS (material lido como água/gel; só O3). APROVADO |
