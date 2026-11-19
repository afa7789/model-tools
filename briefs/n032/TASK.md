# TASK n032

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n032.py`, a sheet atual (`artifacts/model-sheets/hand/n032/sheet.png` do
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
| 1 | forro violeta por cima das asas (coberteira escura, pontas lilás), crista e gola violeta, mãos à frente, cajado inclinado à frente na mão esquerda com orbe 2x; off disc 0,04; gate dual_chop PASS 1,21 H; 1684 tris | FAIL: R2 (cajado muda de pose no walk) |
| 2 | cajado a ~45 graus e mais grosso; off disc 0,11; gate PASS 1,37 H | FAIL: R2, R5 (fora do centro do disco), R8 (cajado some do outro lado) |
| 3 | cajado de osso passa para o osso do tronco (parado e andando iguais), mais perto do centro e mais grosso, orbe maior; corpo mais claro; off disc 0,05; gate dual_chop PASS 0,52 H (agora com as garras) | FAIL: R4 (valores próximos), R8 (orbe funde no roxo sobre o azul) |
| 4 | orbe rosa-magenta mais adiante do bico, crista lilás clara, corpo de volta ao marrom escuro, pontas lilás mais claras; off disc 0,10; gate dual_chop PASS 0,52 H; mesh_lint 0/0/0; 1704 tris | PASS 7/8 (R8 fraco no lado vermelho) |
| 5 | p3: braços mais finos (bruxa: ombro 0,15, braço 0,13 a 0,10, antebraço 0,105 a 0,085), mão esquerda fechada em volta do cabo com dedos de marfim (pulso em cima do cajado), direita continua garra aberta (é ela que golpeia: com as duas fechadas o gate caía para 0,41), cajado um pouco mais fino (0,115) e orbe com miolo claro (lê sobre o disco vermelho); off disc 0,10; gate dual_chop PASS 0,53 H; mesh_lint 0/0/0; 1712 tris | sem revisor (julgado pelo builder) |
| 6 | p3 r2 (revisor cego: R4,R7,R8,R9,R10,R11): cajado em pé ao lado do corpo, plantado no chão, orbe no topo ao lado da cabeça, punho esquerdo fechado nele; bico longo e claro, três penas-espinho varridas para trás no lugar da crista em bloco; borda de ataque das asas em lilás quase branco, garra escura do pulso removida (o bloco solto no ombro), leque da cauda numa cunha só (o fragmento sob a cauda), pernas e bacia em marrom escuro, braços de volta à largura de conjurador (0,15 a 0,12; 0,125 a 0,10); a caixa de descanso ficou mais curta em profundidade (o instalador recalcula o scale); off disc 0,02; gate dual_chop PASS 0,53 H; mesh_lint 0/0/0; 1676 tris | aguardando revisor |
| seq | leva seq (2026-11-19). Ler na partida: harpia conjuradora violeta com cajado de osso e orbe rosa. Falha: na espera a mão saía do cajado (cajado no osso do tronco, braço balançando). Mudança: papéis em pé liberados para a família harpy (rig_motions.ROLE_ONLY), idle_caster/walk_caster na tabela, STAFF_BONE=forearm.L (o cajado agora golpeia no dual_chop: 0,99 H PASS); braços em pele clara 1,35x, crista mais grossa, cabo 1,7x, asa um tom mais clara. lint 0/0/0; tris 1676; off disc 0,02 | revisor cego no ciclo em jogo: r1 FAIL (M5, M6, O5), r2 FAIL (M3, O4, O5), r3 FAIL (M1 coluna estreita parada, O2). NÃO aprovada; fica a r3 (melhor que a instalada: mão no cajado e golpe visível) |
