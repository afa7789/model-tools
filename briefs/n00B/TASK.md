# TASK n00B

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00B.py`, a sheet atual (`artifacts/model-sheets/hand/n00B/sheet.png` do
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
| 1 | pele creme -> verde-acinzentada com faixas creme (crânio, ombros, antebraços), túnica/calça ferrugem, ombros largos e punhos à frente dos joelhos (brute), enxada -> pá grossa arrastada atrás, frasco verde maior no peito; off disc 0,03; attack_gate PASS (chop, slice_horizontal); 896 tris | PASS 7/8 (R6 falha: frasco verde do peito não aparece na câmera de partida; cabo da pá ~2 px) |
| 2 | p3: segundo frasco verde deitado no alto da corcunda (tampas de lata, cinta, mangueira até o frasco do peito): o acento lê dos dois lados na câmera de partida (o do peito ficava sob a cabeça e entre os braços); cabo da pá atravessa o punho direito fechado (ponteira à frente da mão, encaixe na lâmina); braços em cunha com deltoide, cotovelo ossudo, luva com dedos e polegar; ombro esquerdo 0,10 m mais baixo (zumbi torto; o direito golpeia e ficou); cinto com fivela; off disc 0,03; attack_gate chop 1,97 -> 2,06 PASS, slice_horizontal 1,90 -> 1,97 PASS; 1248 tris; caixa 2,78 x 2,38 -> 2,78 x 2,41 | auto: R1-R8 PASS (R6 agora passa em 3b e 3c) |
| 3 | p3: frasco da corcunda um pouco menor (raio 0,15, para não ler como tanque); off disc 0,03; chop 2,06 PASS, slice_horizontal 1,97 PASS; 1248 tris; lint 0/0/0 | auto: R1-R8 PASS |
| 4 | p3: decisão do coordenador: o frasco deitado na corcunda lia como tanque nas costas, proibido: retirado com a mangueira (nada nas costas); o acento verde vai para a cabeça: frasco verde cravado no alto do crânio, deitado para trás, com aro e rolha (lê dos dois lados em 3a/3b/3c, ~3 x 2 pixels de jogo; de frente 3f quase não aparece); resto da it. 2 igual (pá no punho, braços, ombro esquerdo caído, cinto); off disc 0,03; attack_gate chop 1,97 -> 2,03 PASS, slice_horizontal 1,90 -> 1,93 PASS; 1164 tris; lint 0/0/0; caixa 2,78 x 2,38 -> 2,84 x 2,41 (altura +2,2%: o frasco passa do topo) | auto: R1-R8 PASS (R6 passa de perfil dos dois lados, fraco de frente) |
