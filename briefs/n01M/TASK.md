# TASK n01M

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01M.py`, a sheet atual (`artifacts/model-sheets/hand/n01M/sheet.png` do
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
| 1 | capa e quepe de marrom para ferrugem alaranjado, ombreiras de aço claro, faixa verde no quepe, carvão no lugar do preto; quepe alto 1,2x de copa aberta e aba reta longa; capa 1,2x mais larga e com 0,3 m de corpo (lê de perfil); pose shoulder: espada larga (0,34 m, aço claro) deitada no ombro direito apontando para trás e para cima, lanterna verde maior na mão esquerda; ossos arm.R/forearm.R no cotovelo e punho modelados; off disc 0,07; attack_gate stab PASS (1,27 H), chop PASS (1,60 H); mesh_lint 0/0/0; 1032 tris | revisor 1: FAIL (R2: a lanterna balança com o braço livre no walk; R8: do outro lado a espada cruza a frente do corpo e a capa some; R1 R3 R4 R5 R6 R7 PASS; faixa verde do quepe fina) |
| 2 | espada cruza do ombro direito para o meio das costas (a ponta sobe atrás do quepe: lê dos dois lados); lanterna verde sai da mão livre e vai presa ao cinto no quadril esquerdo (não balança mais no walk); faixa verde do quepe mais alta e larga; off disc 0,06; attack_gate stab PASS (1,32 H), chop PASS (1,63 H); mesh_lint 0/0/0; 1020 tris | revisor 2: FAIL (R7: quepe quase cilindro, ombros quase a 90 graus; R8: do lado direito a lâmina vira um toco horizontal, aba e faixa do quepe não leem; R1 R2 R3 R4 R5 R6 PASS) |
| 3 | quepe de copa afunilada e inclinada à frente (era copa aberta: lia como cilindro), aba reta mais longa e larga, faixa verde mais larga que a copa (anel visto de cima); ombreiras em cunha caindo para fora (sem canto de 90 graus); lâmina mais longa e mais em pé (2,1 m do punho, ponta atrás e acima do quepe); off disc 0,06; attack_gate stab PASS (1,48 H), chop PASS (1,82 H); mesh_lint 0/0/0; 1020 tris | revisor 3: FAIL (R3: de perfil a lâmina é uma lasca de ~2 px; R8: do outro lado a espada cruza a frente do peito, capa lê como tábua estreita; R1 R2 R4 R5 R6 R7 PASS) |
| 4 | lâmina 2x mais grossa nas duas direções (0,38 x 0,28 m: lê de perfil), mais em pé, com o punho recuado para junto do ombro (menos espada à frente do peito) e guarda maior; capa com corpo (0,5 m de fundo, abrindo para trás na barra) e um degrau mais clara (separa do disco vermelho); off disc 0,07; attack_gate stab PASS (1,48 H), chop PASS (1,78 H); mesh_lint 0/0/0; 1020 tris | revisor 4: FAIL (R7: quepe lê como caixa alta, ombro direito quase reto; R8: o quepe não lê como quepe na linha 3, espada e capa leem dos dois lados; R1 R2 R3 R4 R5 R6 PASS). NÃO APROVADA: fica esta versão (a melhor construída: única com R1 R2 R3 R5 todos PASS) |
| 5 | quepe: copa que afina até o topo (0,34 -> 0,15 m de raio) e mais clara que a capa, aba reta de couro escuro mais larga que a copa e longa (0,6 m à frente), faixa verde mantida; ombreiras em cunha mais caída; guarda da espada curta e inclinada (a caixa deitada lia como ombro reto); espada e capa iguais; aba carvão maior descartada antes da revisão (lia como placa preta); off disc 0,06; attack_gate stab PASS (1,51 H), chop PASS (1,82 H); mesh_lint 0/0/0; 1020 tris | revisor 5: PASS (R7 FAIL: quepe com aba em T lê como caixa em 1b, ombro direito sobe reto com a espada em 1a; R1 R2 R3 R4 R5 R6 R8 PASS; ressalva: na linha 3 o quepe lê como capuz laranja com faixa verde). APROVADA |
| 6 | rodada 3 (p3d): quepe de oficial de verdade (faixa verde justa, copa que abre para um tampo largo e claro erguido à frente, aba curta escura caindo): o cone lia como capuz; punho fechado com polegar no cabo da espada, mão esquerda aberta com polegar; off disc 0,07; gate stab PASS (1,47 H), chop PASS (1,77 H); mesh_lint 0/0/0; 1112 tris | sem revisão: de cima o tampo cobria a faixa verde (acento) |
| 7 | faixa verde do quepe mais alta e já abrindo (aparece sob o tampo), tampo 0,46; off disc 0,07; gate stab PASS (1,47 H), chop PASS (1,77 H); mesh_lint 0/0/0; 1112 tris | sem revisor cego nesta rodada (o coordenador revisa) |
| 8 | revisor cego r1 FAIL (R8: de cima o tampo claro do quepe lia como cabeça nua, quepe não aparecia): faixa verde mais larga que a copa (anel verde visto de cima), copa ferrugem erguida à frente com tampo um tom acima, aba escura larga e longa passando do crânio; osso mais branco e órbitas escuras na caveira; off disc 0,04; gate stab PASS (1,50 H), chop PASS (1,80 H); mesh_lint 0/0/0; 1136 tris | aguarda nova revisão |
