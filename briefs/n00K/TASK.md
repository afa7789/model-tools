# TASK n00K

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n00K.py`, a sheet atual (`artifacts/model-sheets/hand/n00K/sheet.png` do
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
| 1 | pose stealth nas juntas: os dois punhos à frente do peito, gaff 1,5x (haste 0,09 marrom) inclinado à frente na direita com gancho claro e ponta creme adiante, cabo para trás (equilíbrio no disco), punho enfaixado grande adiante na esquerda; fileira de 4 barbatanas dorsais altas em teal vivo 0x25D8C0; corpo de preto para petróleo-escuro 0x1F3E46 / 0x2C535C; capa e punho em teal 0x2FA898; `hand="R:-0.14,1.36,0.61"` no build (a linha de data/hand_grip.tsv descreve a pegada antiga, em pé). off disc 0,16; gate chop PASS (2,20 H), cast_shoot PASS (1,00 H); lint 0/0/0; 1000 tris | PASS 7/8 (R7 leve: ombros quase retos de frente, tronco não afina claro; notas: lê mais bruto que furtivo, barbatanas fundem num bloco teal em 3b, petróleo baixo perto do disco azul) |
| nota | altura da caixa 2,677 m -> 2,519 m (o gancho saiu do alto e foi para a frente; o instalador recalcula scale); profundidade ~3,1 m, 0,8 x profundidade ~2,5 = no limite da altura (pegada: decisão do coordenador). clips.png: chop com o gaff à frente, cast_shoot com o punho enfaixado. Sem peça dieselpunk nova. Três murlocs lado a lado na linha 3: lima / violeta / osso+teal, distintos. Ícone (unit/n00K.png): crânio de osso com barbatanas teal: bate | |
| 2 | p3b (acabamento): braços finos de murloc (ombro 0,31 -> 0,20, cotovelo 0,14, punho 0,12; eram meio tronco) em cunhas com cotovelo marcado; luva direita em punho fechado NO gaff (P.fist); o punho esquerdo enfaixado continua enorme (identidade), agora abrindo do antebraço fino. Pose stealth, paleta, crânio, barbatanas e gaff iguais. off disc 0,16; gate chop PASS (2,20 H), cast_shoot PASS (1,00 H); mesh_lint 0/0/0; 1220 tris | sem revisor nesta rodada (coordenador) |
| 3 | p3b r2 (revisor: braço da ferramenta em macarrão, gancho com menos de 3 px): os dois braços um degrau mais grossos (0,24 -> 0,18 -> 0,15, ainda mais finos que o tronco) com cotoveleira teal; haste 0,12 (era 0,09) com soquete e ponteira de ferro, gancho mais alto e grosso (0,15; era 0,11), crescendo para cima e não para a frente (à frente dava off disc 0,21 OVER, descartado); punho 0,24 fechado na haste. off disc 0,17; gate chop PASS (2,28 H), cast_shoot PASS (1,00 H); mesh_lint 0/0/0; 1260 tris | revisor cego r1 FAIL -> r2 a rever (coordenador) |
