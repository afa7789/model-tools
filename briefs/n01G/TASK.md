# TASK n01G

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01G.py`, a sheet atual (`artifacts/model-sheets/hand/n01G/sheet.png` do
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
| 1 | Espinhos do dorso grossos em osso-creme (3 + par lateral) sobre crista verde-fel; coleira escura com 3 placas creme; cabeça em cunha 1,2x mais longa e baixa; violeta mais saturado, focinho ameixa-carvão no lugar do preto; costelas finas viram uma placa de flanco. off disc 0,01; attack_gate keyed_pounce PASS (já passava no HEAD); mesh_lint 0/0/0; tris 1120 | FAIL (R4 pés médios, R8 coleira não lê, focinho cônico) |
| 2 | Patas escuras, pernas de baixo violeta escuro, ombros violeta claro; placas da coleira maiores; focinho achatado (mais largo que alto). off disc 0,01; keyed_pounce PASS; mesh_lint 0/0/0; tris 1104 | FAIL (R3 cabeça funde no corpo, R8) |
| 3 | Cabeça mais longa (focinho até z 1,38), focinho ameixa mais claro, coleira à frente e mais alta, espinhos recuados. off disc 0,05; keyed_pounce PASS; mesh_lint 0/0/0; tris 1104 | FAIL (R3, R8: coleira confunde com os espinhos) |
| 4 | Cabeça em violeta claro com ponta ameixa, mais longa e larga (até z 1,52); coleira de 3 placas maiores em fileira logo atrás da cabeça; dorso com 2 espinhos grossos recuados (par lateral sai); cauda mais grossa e longa como contrapeso. off disc 0,03; keyed_pounce PASS; mesh_lint degenerate/flipped/boundary = 0; tris 1068 | PASS 8/8 (obs.: a 720p coleira e espinhos são manchas de 2 a 3 px) |
| 5 | p3c: os 3 blocos creme da coleira (0,48 m, pareciam caixas ao lado da cabeça) viram 5 tachas de osso pontudas; focinho rombudo mais curto (1,44 m; era cone até 1,52) com nariz escuro, mandíbula, presas e orelhas; sem olhos. off disc 0,02; keyed_pounce PASS; lint 0; tris 1184 | revisor cego p3 (jogo + folha, 10 itens): 1a FAIL (R4, R7) -> lombo claro, canelas escuras, cintura fina; 2a FAIL (R3, R7, R8, R10) -> tachas e espinhos 1,5x, pescoço em cunha (tris 1232); 3a FAIL (R3 tachas com 1 a 2 px a 14 px de altura, R6, R8, R10). NÃO aprovada |
| 6 | p3c perna 2: coleira em 3 pontas grandes (5 tachas viravam pontos de 1 px), crista fel larga e alta. keyed_pounce PASS; off disc 0,01; tris 1208 | revisor cego (ciclo de ataque + folha): 4a FAIL 8/10 (R7 tronco em bloco, R8 coleira não lê a 14 px; R3, R6 e R10 passaram). NÃO aprovada (teto de 4 revisões) |

## Leva sequencial (2026-11-20)
Precisa ler a 14 px: cão de pescoço com coleira clara e tronco de cão (cernelha alta, cintura fina).
Falha: tronco em bloco (placas de flanco enchem a cintura); coleira = cones creme iguais aos espinhos, anel de 0,18 m some.
Mudança: coleira vira UMA faixa creme larga (0,3 m) sem cones; espinhos do dorso em chifre pardo; cernelha alta, cintura fina em planta e perfil, garupa baixa.
| 7 | leva sequencial: coleira vira UMA faixa creme larga sem cones, espinhos em chifre pardo; r2: tronco e ombros mais finos, pernas mais grossas, crista fel num bloco só. keyed_pounce PASS; lint 0; tris 1084; pegada 0,352 -> 0,290 | r1 FAIL (M4 pernas atrofiadas, O1, O5); r2 PASS (só O3: crista verde grande) |
