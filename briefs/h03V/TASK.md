# TASK h03V

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h03V.py`, a sheet atual (`artifacts/model-sheets/hand/h03V/sheet.png` do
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
| 1 | pose caster: cajado grosso (0,2 m) inclinado à frente na mão direita com cabeça de brasa e chama (grip medido na malha: aponta a cabeça acesa); halo 1,5x (raio 0,7 m, aro 0,2 m, aço-claro médio) com quatro gemas de 0,45 m: laranja à frente, ciano atrás, ocre e branca nos lados; ombros de rocha 1,4x com brasa; obelisco 1,2x mais largo e claro, chama 2x na largura (altura igual: topo em 2,98 m); rocha um tom acima do carvão; saem manômetro, raio, bolsas, dedos e tiras finas; off disc 0,06; gate cast_shoot PASS (0,36 H), staff_point PASS (0,60 H, linha 0,74); lint 0/0/0; 996 tris; altura 3,05 m (HEAD 3,05) | PASS 7/8 (R4: tronco e halo com valor parecido) |
| 2 | fase 3: conjurador ereto com o cajado PLANTADO ao lado do pé direito (pouca inclinação, cabeça acesa à frente e acima do halo), mão direita fechada no cabo com polegar e aro de brasa no pulso, polegar no punho esquerdo; tronco um tom mais escuro e halo mais claro (o R4 da revisão: tronco e halo com o mesmo valor); cinto de couro com fivela, bolsa e saia de couro de dois panos; quadril mais estreito. Halo e as 4 gemas iguais. off disc 0,00; gate cast_shoot PASS (0,39 H), staff_point PASS (0,85 H, linha 0,91); lint 0/0/0; 1116 tris, 63 peças | sem revisor (julgado pelo builder em review.png e clips.png: mão no cajado no idle, walk e ataques) |
| 3 | revisão cega r1 FAIL R1,R7 (cabeça = cone enterrado no halo, ombros em barra): pescoço de obelisco por dentro do halo e, acima do plano do halo, cabeça facetada própria (queixo estreito, testa larga, tampo), fenda de brasa virada para a frente sob sobrancelha saliente, chama no topo (3,38 m); ombreiras inclinadas descendo do pescoço para fora; cotovelo esquerdo mais junto do corpo. Halo e 4 gemas iguais. off disc 0,00; gate cast_shoot PASS (0,35 H), staff_point PASS (0,76 H); lint 0/0/0; 1176 tris, 66 peças | sem revisor nesta versão (julgado pelo builder; em 1c/1d o halo visto de cima ainda fecha o vulto num redondo: o lado da frente se lê pelo cajado e pela fenda) |
| 4 | revisão cega r2 FAIL R3,R5 (cajado de 1 px, aro de 2 px, corpo cinza some no chão de pedra): cabo do cajado 0,28 m (era 0,2 m) com cabeça acesa maior (0,68 m), luva maior no cabo; tubo do halo 0,3 m (era 0,2 m); pedra do corpo em cinza-castanho quente um tom mais claro (0x7C6A56, ombros 0x9E8C76). Nada mais. off disc 0,01; gate cast_shoot PASS (0,35 H), staff_point PASS (0,78 H); lint 0/0/0; 1176 tris, 66 peças | sem revisor nesta versão (julgado pelo builder: cajado e aro leem em 3a-3c; corpo separa da pedra em 3a) |
