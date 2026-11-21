# TASK u002

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u002.py`, a sheet atual (`artifacts/model-sheets/hand/u002/sheet.png` do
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
| 1 | trapos de sobretudo de marrom para carvão, com manto nos ombros (quebra o osso inteiro); capacete e escudo em aço claro, faixa verde no capacete; papel shield x pedido 'clava no ombro': os dois braços ficam parados no idle_shield, então o escudo vai à frente do corpo (três facetas, borda de cima clara) E a clava deita no ombro direito, apontando para trás e para cima, com 5 cravos claros curtos e grossos; ossos arm/forearm no cotovelo e punho modelados; off disc 0,07; attack_gate chop PASS (1,56 H), slice_horizontal PASS (1,49 H); mesh_lint 0/0/0; 1076 tris | revisor 1: PASS (R1 a R8 PASS; ressalva: no 3c o escudo lê mais fraco que no 3b) |
| 2 | rodada 3 (p3d): mãos de verdade: punho fechado com polegar no cabo da clava e no apoio do escudo (eram tocos); ossos finos, escudo à frente e clava no ombro iguais; off disc 0,07; gate chop PASS (1,56 H), slice_horizontal PASS (1,49 H); 1140 tris | sem revisor cego nesta rodada |
| 3 | revisor cego r1 FAIL (R7, R8, R10: lia como cavaleiro, chapéu em laje, sem mão na clava): caveira mais branca com órbitas escuras e nariz, capacete em cúpula de aba estreita, escudo menor (até a cintura) afinando para baixo, trapos dos ombros recuados (costelas à mostra), punho de osso claro maior na clava; off disc 0,07; gate chop PASS (1,48 H), slice_horizontal PASS (1,41 H); mesh_lint 0/0/0; 1176 tris | aguarda nova revisão |
