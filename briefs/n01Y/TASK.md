# TASK n01Y

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01Y.py`, a sheet atual (`artifacts/model-sheets/hand/n01Y/sheet.png` do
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
| 1 | só legibilidade a 14 pixels, mesmo desenho e mesma caixa: fuzil e coronha mais grossos, baioneta larga e clara, copa do elmo clara, pontas laranja das penas maiores, quase-pretos clareados. Com o fuzil mais grosso a medida do grip passou a tomar a coronha: `hand="L;R:0,1.6,0.07"` no build (boca do cano à frente; escudo como medido); o fuzil agora fica nivelado à frente no idle e no tiro (no HEAD apontava para cima no idle). off disc 0,02; gate shoot PASS (1,48 H, efetor head:tip; no HEAD: PASS 1,74 H, efetor rider.forearm.R:tip); lint 0/0/0; 1544 tris | PASS 8/8 (ressalvas: do outro lado, 3c, o fuzil lê mais curto; acento no alto fraco) |
| 2 | p3: asas: a placa interna retangular de bordo reto vira cobertura curta + três penas secundárias em cunha (pontas em amarelo escuro, mais longas para o punho) e as cinco primárias afinam para a ponta (0,86 -> 0,42; antes um pente de comprimento igual com ponta quadrada); crânio do falcão em cunha (antes quase cilindro), bico com a mesma ponta; cavaleiro esguio: tronco em V (cintura 0,23 -> ombros 0,38 caídos, antes 0,30 -> 0,46), braços 0,22/0,17 -> 0,14/0,09 iguais dos dois lados, ombreiras em cunha menores, luva fechada na coronha + polegar; juntas (asas e cavaleiro), fuzil, escudo e `hand="L;R:0,1.6,0.07"` intactos; caixa 2,13 x 4,51 (igual), largura 4,32 (igual); off disc 0,02; shoot strike 1,48 PASS (head:tip, line 0,92, arm 0,79: igual); 1720 tris; mesh_lint 0/0/0; C901 ok | autoavaliação R1-R11 PASS; a mão esquerda fica no escudo (o grip `L` medido), não no fuzil |

## Leva sequencial (2026-11-20)
Como instalado: revisores em jogo 1 PASS (só O5) e 1 FAIL (M3: fuzil e baioneta com 1-2 px; O5 pontas de pena). r1: cano 1,4x (0,11 -> 0,15), baioneta larga e clara (0,07x0,1 -> 0,11x0,15). Revisor: PASS (só O5, pontas laranja das penas finas). Pegada igual (0,611).
