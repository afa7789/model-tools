# TASK n005

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n005.py`, a sheet atual (`artifacts/model-sheets/hand/n005/sheet.png` do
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
| 1 | pose fwd: antebraço direito nivelado com revólver grosso de cano claro, esquerdo erguido à frente com frasco 1,5x de líquido laranja; sobretudo carvão no lugar do preto, gola/lapelas largas e forro em vinho, lentes hexagonais vermelhas 2x, topo da máscara e ombros um tom acima; hand=R próprio | PASS 8/8 (R3 no limite, R6 marginal: frasco fica na altura do peito no perfil, lentes somem no vinho no perfil) |
| 2 (disco) | correção de disco: revólver encurtado (pulso à boca 1,2 -> 0,66 m), tambor e cano mais grossos, pulsos e cotovelos 0,1 m mais perto do corpo (frasco junto); off disc 0,30 -> 0,16 u; 0,8 x profundidade 1,41 <= 2,75; attack_gate shoot_1h PASS | PASS 8/8 (R4 e R7 no limite: topo só um pouco mais claro, costas retas em 1b) |
| 3 | p3: revólver mais legível (cano e massa de mira em aço CLARO CDD1DA, tambor facetado em aço médio, armação escura, cabo de madeira saindo por baixo do punho, polegar; boca na mesma posição, hand= igual); frasco maior em dois tons de laranja, na palma erguida, e frasco reserva laranja atrás do quadril esquerdo; máscara de gás em planos (crânio de 6 lados, calota clara em dois degraus, pala da testa, focinho em cunha com filtro claro, lentes viradas para fora); gola vinho só atrás do pescoço (lentes contra a máscara); tronco afinando para a cintura, cinto com fivela de latão, coldre, costura das costas; saia com 3 dobras um tom abaixo; braços mais finos (raio 0,30 -> 0,26/0,21, menos de metade do tronco) com ombro em cunha colado, cotovelo, punho da manga e mão com nós; joelho à frente, dobra da bota, biqueira e sola. off disc 0,15; attack_gate shoot_1h strike 0,31 H line 0,44 root 0,09 PASS (igual a antes); caixa 2,77 x 1,80 (antes 2,75 x 1,77); 1388 tris | autoavaliação: R1-R8 passam (R3: revólver claro de 3 px à frente em 3a/3b e do outro lado em 3c; R6: laranja nos dois lados); sem revisor cego nesta rodada |
| 4 | p3: postura de brutamontes curvado (R7 da última revisão: costas retas em 1b): topo do tronco, ombros e cabeça 0,07-0,12 m à frente da cintura, corcova nas costas, juntas do ombro e da cabeça acompanham (cotovelos, pulsos e hand= iguais); R4: calota da máscara e ombros um degrau mais claros (9494A2 / 72727E); calcanhar da sola mais curto. off disc 0,15; attack_gate shoot_1h strike 0,335 H (antes 0,314) line 0,447 root 0,089 PASS; caixa 2,77 x 1,80 (antes 2,75 x 1,77); 1408 tris | autoavaliação: R1-R8 passam (1b deixou de ser coluna; topo claro lê em 2a/2c); sem revisor cego nesta rodada |
| 5 | p3-fix: de brutamontes para feiticeiro: ombros caídos e claros (8C8C99) no lugar das caixas, braços finos e iguais (0,26 -> 0,17/0,12), tronco afinando até cintura marcada (0,34) e barra bem aberta (0,62) com faixa escura, sai a corcova e a inclinação; pernas mais compridas (quadril 0,98 -> 1,10), botas e barra escuras, calota da máscara clara (A8A8B6); revólver com cano claro comprido e grosso (pulso à boca 0,66 -> 0,88, raio 0,19), braço direito estendido para fora do tronco; focinho da máscara mais comprido com filtro claro; frasco igual. 2 builds (o 1o deu off disc 0,21: pulso recuado 0,12 m). off disc 0,18; attack_gate shoot_1h strike 0,265 H (antes 0,314; gate de tiro só exige movimento: torso 13 graus, root 0,09) PASS; altura 2,75 -> 2,77; 1344 tris | autoavaliação T1 met (cano 3 px, 4 com o tambor, nos dois lados), T2 met, T3 met, T4 met, T5 met (frasco laranja no alto, lentes vermelhas) |
