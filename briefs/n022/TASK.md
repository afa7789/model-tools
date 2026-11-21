# TASK n022

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n022.py`, a sheet atual (`artifacts/model-sheets/hand/n022/sheet.png` do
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
| 1 | capuz teal claro + murça clara sobre os ombros, faixa lima (acento), ombros em trapézio no lugar da caixa, carvão clareado; off disc 0,04; gate bow PASS (0,69 H); 908 tris | FAIL (R1 R3 R5 R7 R8): T simétrico, arco fino, corpo marinho some no azul |
| 2 | arco em madeira clara, mais grosso (r 0,10) e com pontas recurvas; bico no capuz; aljava alta com penas creme (costas); ombros de 8 lados sem a caixa escura; murça maior com barra lima; casaco um degrau mais claro; off disc 0,04; gate bow PASS (0,62 H); 1008 tris | FAIL (R1 R5 R8): arco passa na altura da cabeça de um lado e nos pés do outro |
| 3 | arco trazido para junto do corpo (x 0,76 -> 0,54) e inclinado, cabo escuro; corpo em ardósia esverdeada mais clara; barra lima mais larga; off disc 0,04; gate bow PASS (0,56 H); 1008 tris | FAIL (R2 R5 R8; R1 R3 R4 R6 R7 PASS): arco em diagonal sobre as pernas no lado vermelho |
| 4 | arco de volta ao nível (sem inclinação), pernas mais claras com polaina creme, capuz e faixa maiores; off disc 0,04; gate bow PASS (0,67 H); mesh_lint 0/0/0; 1048 tris | FAIL (R5 R8; R1 R2 R3 R4 R6 R7 PASS). NÃO APROVADA em 4 revisões: fica esta versão (a melhor). O que resta é do idle de arco mantido por decisão: o arco fica ao lado do corpo e a câmera o mostra no ombro num time e na coxa/disco no outro |
| 5 | papel fwd (idle_fwd/walk_fwd): arco longo deitado e nivelado à frente nas duas mãos, à altura do peito, da ponta atrás do quadril esquerdo até à frente do corpo (lê dos dois lados, parado e andando); madeira mais clara (creme-palha, não dourada); braços dobrados para o arco, ossos arm/forearm no cotovelo e punho modelados; capuz claro mantido; off disc 0,10; gate bow PASS (1,45 H); mesh_lint 0/0/0; 1048 tris | revisor 5: PASS (R7 FAIL: capuz largo, ombros retos, tronco pouco afinado em 1a; R1 R2 R3 R4 R5 R6 R8 PASS). APROVADA |
| 6 | p3: elfo esguio (ombros 0,66 -> 0,49 de meia largura em cunha, tronco e casaco afinados, pernas mais longas, braços finos com cotovelo, joelheira, bota com sola e bico); arco na mão ESQUERDA, punho no meio do arco e embaixo do ombro, à altura da cintura; `hand=` com a haste apontando a ponta da frente (a medida tomava a de trás: no disparo o arco subia de lado acima da cabeça, meio em x -1,2 y 2,83); a mão direita ainda no arco; off disc 0,09; gate bow PASS (0,55 H, move 0,58; antes 1,45 era o arremesso acima da cabeça); mesh_lint 0/0/0; 1480 tris | auto: R1-R8 PASS; no disparo o arco fica em pé (9 graus) 0,7 m à frente do ombro, mas a mão da corda caía atrás do quadril |
| 7 | p3: braço direito (o da corda) pendurado como o da família, mão em luva: no disparo ele vai ao arco e recua até o ombro/rosto (punho 0,84 m atrás do punho do arco); frasco para as costas; bota com a sola em y 0 (altura 2,77 como antes); off disc 0,09; gate bow PASS (0,56 H, move 0,59); mesh_lint 0/0/0; 1480 tris | auto: R1-R8 PASS (arco lê dos dois lados em 3b/3c); clips.png amostra os quadros 1/15/29/42 e não mostra o disparo (quadros 4-11): conferido em quadros densos no scratch |
