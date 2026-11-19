# TASK u00B

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u00B.py`, a sheet atual (`artifacts/model-sheets/hand/u00B/sheet.png` do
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
| 1 | ombreiras, peitoral e chapéu em aço claro (eram marrons), faixa verde viva no chapéu, carvão no lugar do preto; pose shoulder: a mão direita segura o cabo à frente do ombro, marreta deitada no ombro apontando para trás e para cima (mais para trás que para cima: de perfil lê como barra), cabo 0,22 m e cabeça de ferro escuro 0,84 x 0,5 m atravessada; braço esquerdo livre; ossos arm/forearm no cotovelo e punho modelados; off disc 0,04; attack_gate chop_2h PASS (1,81 H), slice_2h PASS (0,55 H); mesh_lint 0/0/0; 1056 tris | revisor 1: PASS (R1 a R8 PASS; ressalva: pés creme, não escuros) |
| 2 | rodada 3 (p3d): punho fechado com polegar no cabo da marreta, mão esquerda livre aberta com polegar (eram tocos); ossos finos e marreta no ombro iguais; off disc 0,04; gate chop_2h PASS (1,81 H), slice_2h PASS (0,55 H); mesh_lint 0/0/0; 1120 tris | sem revisor cego nesta rodada (o coordenador revisa) |
| 3 | revisor cego r1 FAIL (R4: base clara): pés e tornozelos enfaixados em couro escuro; off disc 0,04; gate chop_2h PASS (1,81 H), slice_2h PASS (0,55 H); mesh_lint 0/0/0; 1160 tris | aguarda nova revisão |
