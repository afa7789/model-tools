# TASK n00L

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00L.py`, a sheet atual (`artifacts/model-sheets/hand/n00L/sheet.png` do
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
| 1 (A) | pose brute (punhos à frente via joints), peitoral 1,2x, presas creme no peito, espigão de osso 2x, bola-caldeira com brasa laranja nas costas, carvão no lugar do quase-preto, tambores cinza-claro | não enviado (punhos pouco à frente em 1d) |
| 2 (A) | punhos mais à frente; `hand="L:-;R:-"` (a medida lia o punho como lâmina: attack falhava thrust 0,30) | PASS 8/8; ressalvas: punhos altos, espigão fino, presas somem |
| 3 (A) | punhos mais baixos, espigão mais grosso, mandíbula mais larga. 1100 tris, 51 peças | PASS 8/8 (aprovada = variante A) |
| B-1 | variants/n00L_b.py: 125 peças de 12 lados, membros em 3 segmentos, decimate=0,22 -> 1036 tris | não enviado: peças curtas viram lascas (silhueta esfarrapada, 12 arestas de borda) |
| B-2 | 68 peças de 12 lados, membros em 2 segmentos, sem chanfros curtos, decimate=0,40 -> 1112 tris | PASS 8/8 |
| A/B | pareado cego 2x (ordem trocada): escala de partida empate/empate; silhueta A, depois B; geral A, depois B (quase empate); diferença só de perto | A fica em units/n00L.py |
| 3 (A), conferência | mesmo review.png, revisor novo com o prompt literal (sem dizer para onde ela olha) | PASS 8/8; ressalva: punhos não saem do vulto no perfil |
| 4 | refazer (pedido do usuário 2026-11-19, "músculo e sangue"): saem caldeira, corrente e tambores de aço; corpo em feixes de músculo em cunha (carmim escuro / vinho, tendão claro em cotovelo, pulso e joelho), cabeças de osso nos ombros, corcova de dois lobos com coração laranja no topo (acento), garras de osso, sangue escorrendo no antebraço, gotas em cotovelos, mãos e queixo, poça escura presa à raiz. off disc 0,03; gate punch PASS, dual_chop PASS, keyed_spike_gore PASS (iguais ao HEAD); 1624 tris, 98 peças; mesh_lint 0/0/0 | PASS 7/8 (R8 parcial: presas só de frente; sangue, poça e garras somem na linha 3) |
| 5 | garras mais grossas e longas, gotas mais gordas, fio de sangue também no braço, respingos da poça um pouco maiores e vinho menos escuro. off disc 0,04; gate punch PASS, dual_chop PASS, keyed_spike_gore PASS; 1648 tris, 100 peças; mesh_lint 0/0/0 | PASS 7/8 (R8 parcial: presas só de frente; sangue, poça e estrias não se leem a 22 px); aprovada, fica esta |
| 6 | fase 3 (pedido do usuário: o sangue tem de ler a 22 px): fios de sangue grossos (0,28 m) por cima do antebraço e do punho e por fora do braço, gotas gordas de 6 lados (0,42 a 0,48 m, pescoço largo, barriga redonda, fundo rombudo) em cotovelos (fora e atrás), punhos (por fora das garras) e queixo; sangue mais saturado, carmim mais vivo e vinho mais escuro (mais contraste entre feixes); feixe de peitoral de cada lado da cabeça com tendão, tendão entre feixes do deltoide, tendão do trapézio mais largo, feixe claro e tendão na frente da coxa. Silhueta, pose, espigão, presas e coração iguais. off disc 0,04; gate punch PASS, dual_chop PASS, keyed_spike_gore PASS; 2012 tris, 117 peças; mesh_lint 0/0/0 | sem revisor (julgado pelo builder: sangue lê em 2a-2e e na linha 3 como antebraços vermelhos com gotas) |
| 7 | fios de sangue mais estreitos (0,2 m, músculo aparece dos dois lados do fio: não é mais manopla vermelha) e vermelho-escuro (0xA40A16, mais escuro que o disco de time); feixe de fora do antebraço de volta ao carmim claro sob o fio; fio do braço mais fino. Gotas iguais à 6. off disc 0,04; gate punch PASS, dual_chop PASS, keyed_spike_gore PASS; 2012 tris, 117 peças; mesh_lint 0/0/0 | sem revisor (julgado pelo builder em review.png, sheet.png e clips.png) |
| 8 | revisão cega r1 FAIL R8,R11 (golem de placas, sem gotas, pedaço solto sob as pernas): sai a poça (era o pedaço solto de 1c e o hexágono de 2c); músculo refeito em feixes bojudos (fusos de 8 lados gordos no meio: deltoide, bíceps, tríceps, antebraço, peitoral, trapézio, oblíquos, reto do abdome, coxas, canelas) sobre fundo escuro que faz os sulcos; paleta rosa-cru / carmim / vinho; cabeças de osso dos ombros menores, tendões de cotovelo e pulso mais estreitos; sangue vinho-escuro; gotas de 0,56 a 0,62 m abaixo de cotovelos, punhos e queixo. gate PASS x3; off disc 0,04; 4280 tris; lint 0/0/0 | não enviado (sangue colava nos feixes vinho; gota do punho escondida atrás das garras) |
| 9 | sangue mais saturado e escuro (0x6C000E) e feixes vinho um tom acima (separam do sangue); fio mais largo (0,3 m) por cima do antebraço e do punho; punho em carmim; gota do punho por FORA dele, pendendo abaixo (quebra o vulto de frente e de perfil). off disc 0,04; gate punch PASS, dual_chop PASS, keyed_spike_gore PASS; 4320 tris, 182 peças; lint 0/0/0 | sem revisor nesta versão (julgado pelo builder) |
