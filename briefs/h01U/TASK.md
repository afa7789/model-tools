# TASK h01U

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h01U.py`, a sheet atual (`artifacts/model-sheets/hand/h01U/sheet.png` do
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
| 1 | gola em leque (3 placas, forro vinho, borda dourada) acima da cabeça, garras creme 1,5x com as duas mãos à frente (stealth), ombros mais largos, preto -> carvão-ameixa; off disc 0,15; attack_gate PASS (chop, dual_slice); 936 tris | PASS 8/8 (R7/R8 marginais: de perfil a gola lê como placa alta) |
| 2 | p3: gola refeita como concha em arco que abraça a nuca (5 panos de -115 a +115 graus, alta atrás e descendo até a frente dos ombros, forro vinho, borda dourada grossa): de perfil tem fundo e curva, não é mais tábua; casaco longo de verdade (saia em dois panos com barra macia que segue as coxas, barra e abertura douradas, cinto com fivela) no lugar dos tubos por perna; braços finos de nobre em cunha (0,15 -> 0,11) com cotovelo e aro dourado no punho, ombros caídos em cunha; juntas e garras iguais; off disc 0,14; attack_gate chop 0,72 -> 0,73 PASS, dual_slice 0,72 -> 0,73 PASS; 1140 tris; caixa 3,12 x 2,08 -> 3,07 x 2,10 | auto: R1-R8 PASS (1a: gola larga demais, lê cogumelo) |
| 3 | p3: gola mais estreita (raio do topo 0,80 -> 0,68) e 0,05 m mais alta: a altura volta a 3,12; off disc 0,14; chop 0,72 PASS, dual_slice 0,72 PASS (iguais ao antes); 1140 tris; lint 0/0/0; caixa 3,12 x 2,08 -> 3,12 x 2,09, largura 1,73 -> 1,45 | auto: R1-R8 PASS |
| 4 | p3: a abertura dourada da frente do casaco dividia-se entre as duas coxas e esticava no chop (ribbon 0,00 -> 0,19 na it. 3): a barra dela agora pesa igual nas duas coxas; ribbon de volta a 0,00; off disc 0,14; chop 0,72 PASS, dual_slice 0,72 PASS (todos os campos iguais ou melhores que o antes); 1140 tris; lint 0/0/0 | auto: R1-R8 PASS |
| pedido 2026-11-20 | gola/capuz alto 68% do tamanho, escalada inteira em volta da nuca (COWL, NAPE): a borda dourada sai de 3,05 m para ~2,77 m, abaixo do topo do capuz (2,82), e de 0,68 para ~0,46 de raio; cores, forro vinho e borda iguais. Caixa 3,12 -> 2,82 m (o instalador recalcula a escala), pegada 0,283 -> 0,270; gate chop/dual_slice PASS 0,79 H (eram 0,72: a altura menor); lint 0/0/0; 1140 tris. 1a tentativa (só a altura a 65%, raio 84%) ficou larga demais | cego antes/depois (sonnet): depois ganhou (antes FAIL M4 gola enorme; depois PASS) |
