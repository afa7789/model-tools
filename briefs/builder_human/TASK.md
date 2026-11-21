# TASK builder_human

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_human.py`, a sheet atual (`artifacts/model-sheets/hand/builder_human/sheet.png` do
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
| 1 | braçadeira creme ~2x mais larga no lugar da azul; copa do capacete e ombros claros; cabo da pá mais grosso; carvão no lugar do preto. 916 tris | PASS (R6 falha: creme não é saturado e a lanterna âmbar do cinto some) |
| 2 | p3: acento saturado no alto e no eixo: lâmpada de carbureto âmbar (FFA61A, 0,3 m) aparafusada na frente do capacete, lê em 3b e 3c; braçadeira creme e lanterna do cinto ficam; pá recuada 13 cm (o cabo passava por dentro do pescoço; agora por trás da nuca), mão direita fechada no cabo (palma, dedos, polegar), mão esquerda em cunha com polegar; braços afinados (0,48 -> 0,36 m; tronco 1,2) em duas cunhas com cotovelo e punho; ombros caídos em cunha; tronco afina na cintura (1,00 -> 0,92); casaco 10 cm mais curto em panos (dois da frente, prega atrás), alça diagonal da bolsa, joelho 5 cm à frente, sola. Caixa 2,61 x 1,97 -> 2,59 x 2,01; off disc 0,06; chop_2h 2,26 -> 2,35 PASS; slice_2h 2,18 -> 2,28 PASS; 1236 tris; mesh_lint 0/0/0; C901 ok; clips: pá no ombro no idle e no walk, mão no cabo | auto: PASS 8/8 (R6 agora com margem) |
| 3 | p3-fix: cabo da pá 0,18 -> 0,26 m em madeira clara, lâmina 0,84 m de largura em aço claro (C6CCD2), punho em T maior; pá na diagonal mais baixa (passa na base da nuca, por baixo da aba do capacete) com a lâmina atrás e para fora do ombro esquerdo, longe do capacete; mão direita no cabo à frente do ombro. 3 builds de revisão + 3 só de gate: a pá deitada reta sobre o ombro direito derrubava slice_2h (0,43-0,59, FAIL/limite: a ponta deixa de ser o efetor), por isso ficou a diagonal. Altura 2,61 -> 2,57; off disc 0,08; chop_2h 2,54 PASS; slice_2h 2,46 PASS; 1248 tris; mesh_lint 0/0/0 | auto: T1 ok, T2 ok, T3 ok, T4 ok, T5 ok (lâmpada âmbar) |
