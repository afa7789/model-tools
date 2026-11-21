# TASK h00W

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h00W.py`, a sheet atual (`artifacts/model-sheets/hand/h00W/sheet.png` do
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
| 1 | gola alta em leque (meia-taça atrás e em volta da cúpula, mais larga que os ombros, forro laranja-dourado) como peça de topo e acento da lendária, sem mudar a altura; cajado de latão inclinado à frente na mão direita com orbe ciano (haste raio 0,085); anéis finos do astrolábio fundidos numa esfera de latão na mão esquerda; `off disc` 0,08; `attack_gate` cast_shoot PASS; 1316 tris; mesh_lint degenerate/flipped/boundary 0 | PASS (R1 a R8; ressalvas: casaco quase branco puro, branco de fora da gola pouco visível) |
| 2 | p3: (o brief da leva p3 troca o "cajado inclinado à frente") cajado de latão EM PÉ ao lado do corpo na mão direita, plantado à frente do peito, orbe ciano à altura do rosto abaixo da borda da gola, haste 0,09 x 0,125 -> 0,08 x 0,11 (antes 0,085); elfo esguio: quadril 1,05 -> 1,22 (pernas mais longas), tronco estreito com cintura (0,20) e ombros caídos sob a gola (saem as caixas), braços finos iguais dos dois lados (0,11 -> 0,08, antes 0,15) com ombro unido, punho cinza e luva clara (mão em concha sob a esfera + polegar; mão fechada no cajado + polegar); casaco com cintura e barra em sino em dois valores (antes duas pernas de casaco em caixa), aberto na frente sobre a calça, barra ciano; calça e botas com cano, bico em cunha e sola; alças e frascos assentados no peito; casaco 0xE4EFE6 -> 0xDCE8DF (menos branco puro); gola em leque, cúpula e esfera de latão iguais; juntas do braço esquerdo (o graduado) intactas; caixa 2,79 x 1,90 -> 2,79 x 1,59; off disc 0,04 (antes 0,08); cast_shoot strike 0,42 PASS (forearm.L:tip, line 0,90: igual); 1488 tris; mesh_lint 0/0/0; C901 ok | autoavaliação R1-R11 PASS; limites: haste ~2 px (o orbe tem 4+), no walk a bota de trás sai da barra do casaco |
| 3 | p3: na precisão do JSON o strike da iteração 2 era 0,4182 (antes 0,4190: caiu 0,0008 com o quadril mais alto) e a haste contada na linha 3 tinha ~2 px; esfera de latão e mão esquerda 0,04 mais à frente (geometria da mão graduada) e só o meio-eixo de perfil da haste engrossa (0,08 x 0,11 -> 0,075 x 0,15; de frente continua fina); caixa 2,79 x 1,63; off disc 0,04; cast_shoot strike 0,4237 PASS (antes 0,4190), line 0,898 (igual), gap 0,009 (antes 0,050); 1488 tris; mesh_lint 0/0/0; C901 ok | autoavaliação: haste 2 a 3 px no perfil (no limite; o orbe tem 4+), de lado em close a haste lê como viga; resto R1-R11 PASS |
