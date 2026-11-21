# TASK h0A2

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h0A2.py`, a sheet atual (`artifacts/model-sheets/hand/h0A2/sheet.png` do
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
| 1 | mudança mínima: boca dos canos em latão claro (F0C860) saindo 9 cm do feixe; pose da metralhadora igual no idle_fwd/walk_fwd (1d=1e, 2a=2b); linha de data/hand_grip.tsv mantida | PASS 8/8 (R3, R4, R8 com margem curta: lê canhão de tubo único) |
| 2 | p3: tubo único -> feixe de três canos grossos (0,23 m cada) separados em volta de um eixo, braçadeira no meio, anel de latão claro na boca com as três pontas de latão; mesma linha (28 graus) e mesma ponta; fita de munição dourada da caixa das costas pelo ombro esquerdo até a arma (acento no alto) e trecho de fita entrando na caixa da arma; tambor trazido para junto da caixa (antes tapava a mão esquerda); barra de empunhadura debaixo da caixa e antebraços dobrados para a frente: as duas manoplas fecham na barra (antes ficavam 0,45 m atrás dela, soltas); braços 0,64 -> 0,56 m no ombro e 0,42 no antebraço (tronco 1,4), cotovelo marcado; capuz em gomos com bico para trás e abertura funda, um pouco mais claro (topo); caixote das costas em cunha com cantoneiras e tampa aberta; casaco em panos, cano de bota, joelho 6 cm à frente | auto: R3/R8 passam (lê metralhadora de canos), R4 melhor (capuz) |
| 3 | p3: canos um pouco mais escuros (494C54: a arma continua "grande e escura" sobre a pedra), fita de munição mais estreita (0,17 m: lia como faixa). Caixa 2,74 x 2,80 -> 2,75 x 2,78; off disc 0,20; hipfire_sweep 0,44 -> 0,46 PASS; 1292 tris; mesh_lint 0/0/0; C901 ok; clips: manoplas na barra no idle e no walk; `hand_grip.tsv` intacto | auto: PASS 8/8 |
| 4 | p3-fix: só valores: capuz e gola mais claros (8C946E), mangas bufantes um tom acima, casaco de baixo e botas escuros, arma em aço claro (corpo 8D919B, canos B9BDC6) com eixo, braçadeira e tambor escuros; ouro igual. 1 build. Altura 2,75; off disc 0,20; hipfire_sweep 0,46 PASS; 1292 tris; mesh_lint 0/0/0 | auto: T4 ok (4 blocos: capuz/arma claros, casaco médio, barra e botas escuras); T1, T2, T3, T5 como antes |
