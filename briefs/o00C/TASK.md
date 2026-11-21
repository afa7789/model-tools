# TASK o00C

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o00C.py`, a sheet atual (`artifacts/model-sheets/hand/o00C/sheet.png` do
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
| 1 | lâminas em cinza-escuro, 1,3x mais longas e abertas a 60 graus (2 renders: o primeiro mostrou que o voo da família joga as lâminas para baixo do corpo, mais ainda com elas longas; as lâminas passam a seguir só 20% do bater da asa: `FLAP`, pesos body 0,8 / wing 0,2); off disc 0,11; keyed_pulse PASS; lint 0/0/0; 676 tris | FAIL (R4: nuvem quase toda branca, 3 blocos; R8: de perfil só uma lâmina aparece, lê como espada) |
| 2 | lâmina curta sobe para a frente (3 renders; um deles com off disc 0,22 OVER, corrigido), lâminas um tom mais claras, metade de baixo da nuvem em cinza-claro; off disc 0,18; keyed_pulse PASS; 676 tris | FAIL (R4: branco ainda domina; R8: no lado azul só uma lâmina, lê como arma de corpo a corpo) |
| 3 | V virado: abre 60 graus para trás e para a frente (de perfil as duas lâminas aparecem), pouca abertura lateral; lâmina longa volta a ~1,05x e a curta fica em 1,3x (com 1,3x nas duas a lâmina dominava a nuvem); base da nuvem em cinza médio; off disc 0,04; keyed_pulse PASS (0,33 H); lint 0/0/0; 676 tris | PASS 7/8 (R8: a lâmina curta ainda some um pouco sobre o disco) |
| 4 | fase 3: caco curto em aço claro e 1,35x mais largo. off disc 0,04; gate keyed_pulse PASS; lint 0/0/0; 676 tris | não enviado (aço claro demais: o caco curto colava na nuvem branca) |
| 5 | caco curto em aço médio (0x76828F, separa da nuvem branca e do disco), 1,35x mais largo, fio claro mais grosso (0,14 m) nos dois cacos. off disc 0,04; gate keyed_pulse PASS; lint 0/0/0; 676 tris, 43 peças | sem revisor (julgado pelo builder: caco curto visível em 3b e 3c) |
| 6 | revisão cega r1 FAIL R4 (corpo quase branco, sem lado de baixo escuro): metade de baixo de cada tufo um tom abaixo. off disc 0,04; gate keyed_pulse PASS; 676 tris | não enviado (a câmera de cima não vê a metade de baixo: corpo igual) |
| 7 | tufos por altura: os de cima brancos, o miolo cinza médio, os de baixo cinza-azulado escuro (topo claro, corpo médio, base escura vistos de cima). off disc 0,04; gate keyed_pulse PASS (0,33 H); lint 0/0/0; 676 tris, 43 peças | sem revisor nesta versão (julgado pelo builder: 3 valores no corpo em 2a/2d e 3b/3c) |
| 9 | DECISÃO do coordenador do grupo: volta à versão da rodada 1 da fase 3 (lâmina curta em aço médio; revisor r1: só R4). A rodada 2 (nuvem em três valores por altura) piorou: o revisor r2 leu rocha cinza e reprovou R3, R4 e R8 | não aprovada (r1: FAIL R4) |
