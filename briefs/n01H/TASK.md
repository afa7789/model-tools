# TASK n01H

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01H.py`, a sheet atual (`artifacts/model-sheets/hand/n01H/sheet.png` do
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
| 1 | madeira cor de osso (era oliva); capuz/arco removidos, dois galhos grossos bifurcados creme (0,26 a 0,30 m); cabeça-lanterna verde 1,3x aberta para cima, sem barras; braços e garras engrossados, pose brute; capa roxa mais viva; quase-pretos trocados; altura 2,7 mantida; off disc 0,06; gate big_arm_swipe PASS, dual_chop PASS; lint 0/0/0; 1028 tris | PASS 7/8 (R8 parcial: no perfil a luz verde lê colada ao ombro, não entre os galhos) |
| 2 | p3c: braços finos e longos (eram da grossura do tronco) com nó de ombro e cotovelo, garras mais finas; peito mais largo com racha escura; lanterna em cristal com montantes de madeira e ponta entre os galhos. off disc 0,06; big_arm_swipe+dual_chop PASS; tris 1176 | revisor cego p3: 1a FAIL (R3, R8, R9, R10: braços finos demais) -> braços 1,3x, cotovelos para fora, antebraço um tom abaixo; 2a FAIL (R3, R9, R10) -> garras e palma maiores, ficha corrigida para o texto da tabela (ente esguio); 3a 9/10, só R10 (golpe pouco visível nos quadros amostrados). NÃO aprovada pela regra |
| 3 | p3c perna 2: sem mudança de malha | R10 no ciclo de ataque: FAIL (golpe sai do disco, braço esticado lê como peça solta, galhos fundem com os braços). NÃO aprovada (teto de 4) |

## Leva sequencial (2026-11-20)
Precisa ler a 24 px: ente esguio de galhada creme atrás da cabeça-lanterna, braços de galho com garras.
Falha: galhada creme abre para os lados na mesma largura e cor dos braços (fundem); braço esticado no golpe lê solto. (O corpo sair do disco no golpe é o avanço do jogo, MeleeLunge, de todo corpo a corpo: não é do modelo.)
Mudança: galhada varrida para trás e mais fechada (0,6 m; era 0,92), braços em madeira escura própria, bola de ombro presa ao tronco.
| 4 | leva sequencial: galhada varrida para trás e mais fechada (0,6 m), braços em madeira escura própria, bola de ombro no tronco. big_arm_swipe+dual_chop PASS; lint 0; pegada 0,387 -> 0,393 | r1 PASS (só O5: pontas da galhada e franja da capa finas) |
