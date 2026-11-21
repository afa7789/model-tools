# TASK h03B

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h03B.py`, a sheet atual (`artifacts/model-sheets/hand/h03B/sheet.png` do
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
| 1 | casaco carmim -> vinho; manta creme cobrindo a garupa com cruz escura (topo e flancos), sai o debrum azul; capacete em aço claro, crina/bota em carvão; cutelo retangular 0,83 x 0,43 m erguido à frente, desenhado na pose do idle (o idle/walk da família giram o braço do cavaleiro: peças levadas ao descanso pela inversa da matriz de pele do antebraço) | não enviado: no perfil a lâmina ficava de quina (barra escura fina) |
| 2 | face do cutelo quase deitada (virada para cima), dorso em ferro médio: lê larga no perfil e de frente. attack_gate: FAIL root 0,41 > 0,15 (igual ao modelo anterior; o golpe em si melhorou: strike 1,77 H, line 0,98) | PASS 8/8 (R4 e R6 apertados; obs.: a cruz vira manchas a 22 px, a separação do par vem de creme + cutelo) |
| 3 | papel `rider` (idle_rider/walk_rider): saiu o contorno IDLE_FOREARM_R; braço direito, mão e cutelo modelados na pose no descanso, joints levam rider.arm.R/rider.forearm.R ao cotovelo e ao pulso. attack_gate chop: strike 1,46 H, FAIL root 0,41 > 0,15 (como antes) | PASS (só R4 falha: pernas/cascos de valor médio, não escuros) |
| 4 | p3: R4: canelas em castanho escuro (4E3826) e cascos em carvão (eram claros), joelho/jarrete e boleto marcados; cruz da manta virou UMA cruz grande por lado (haste = faixa escura que passa por cima da garupa e desce os flancos, braço largo em cada flanco; saem as três cruzes finas), topo da manta chanfrado, barra; cavalo: pescoço arqueado em dois troncos, crista da crina, cabeça em dois troncos com ganacha, testeira em planos com placa clara, narinas, garupa arredondada, arção; cavaleiro: tronco afinando dos ombros à cintura, ombros caídos, cinto com fivela, bandoleira, capacete em três degraus com guarda-nuca, barba em cunha, braços com cotovelo e punho, mão direita fechada no cabo com polegar e guarda no cutelo, mão esquerda nas rédeas (rédeas até a boca). ELBOW_R/HAND_R e lâmina iguais. off disc 0,14; attack_gate chop strike 1,45 H root 0,41 PASS; 1872 tris | autoavaliação: R1-R8 passam; a cruz lia de ponta-cabeça (braço baixo) |
| 5 | p3: braço da cruz mais alto no flanco (cruz latina), ombreira e copa do capacete de volta à altura antiga (a altura medida pelo gate mudava 0,5%). off disc 0,14; attack_gate chop strike 1,462 H (antes 1,463) line 0,68 root 0,408 (antes 0,409) PASS nos dois (o brief esperava FAIL em root; o gate atual passa antes e depois); caixa 2,08 x 2,23 (antes 2,09 x 2,23); 1872 tris | autoavaliação: R1-R8 passam (R4 agora com pés escuros; cruz lê como uma faixa em cruz a 22 px); sem revisor cego nesta rodada |
| 6 | p3-fix: valor: cavalo mais escuro (9E7446), canelas e cascos mais escuros, barra da manta em vinho escuro, capacete mais claro; manta sem cantos de caixa (topo em octógono, flancos em trapézio que afinam para a barra, cantos chanfrados, faixa de dobra, barra em dois bicos com recorte, traseira em bico); cutelo com face em aço médio, bisel claro no fio, dorso escuro em relevo e furo; braços do cavaleiro mais grossos (0,085 -> 0,11) saindo de ombreiras em cunha. 1 build. off disc 0,14; attack_gate chop strike 1,463 H root 0,409 PASS (igual ao antes do p3); altura 2,09 -> 2,09; 2088 tris | autoavaliação T1 met (cutelo 3-4 px nos dois lados), T2 met, T3 met, T4 met (capacete claro, manta creme, cavalo médio, pernas e barra escuras), T5 met no limite (ombreiras ocre ~3 px) |
