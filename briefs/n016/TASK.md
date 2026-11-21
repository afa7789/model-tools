# TASK n016

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n016.py`, a sheet atual (`artifacts/model-sheets/hand/n016/sheet.png` do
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
| 1 | cor: juba creme grande (gola sobre os ombros, corcova, mechas em cunha) no lugar das ombreiras azuis, braços e cabeça cinza-ardósia, corpo cinza-gelo (sem branco puro), carvão no lugar do preto; presas 1,3x; martelo de cabeça grande no eixo de e006 (cabeça à frente e para baixo); off disc 0,11; gate chop PASS, slice_horizontal PASS; mesh_lint 0/0/0; tris 1468 | FAIL (R2: martelo muda de pose entre idle e walk; R8: presas e martelo não lidos na linha 3) |
| 2 | martelo-bigorna erguido ao ombro, no eixo que menos muda entre idle e walk medido no GLB (cabo sobe para trás, cabeça 1,3x em aço médio atrás do ombro direito); presas mais grossas, abertas para fora e marfim mais claro; caixa igual (altura 3,14); off disc 0,09; gate chop PASS, slice_horizontal PASS; mesh_lint 0/0/0; tris 1468; C901 ok | PASS 8/8 (ressalva: presas com ~2 px); aprovada, fica esta |
| 3 | p3b: braços em cunha (0,33 -> 0,25, incham no antebraço; antes cilindros empilhados de 0,37) com cotovelo e braçal, punho direito fechado no cabo do martelo, esquerdo de nós largos com polegar; placa do peito em cunha; ossos e martelo sem mudança; off disc 0,09; gate chop PASS (0,98), slice_horizontal PASS (1,07); mesh_lint 0/0/0; tris 1652 | autoavaliação estrita: ok |
| seq | leva seq (2026-11-19). Ler na partida: magnataur de corpo cinza-gelo, juba creme, cabeça escura de presas e martelo. Falha: mancha cinza, pernas e cabeça ilegíveis. Mudança: pernas em ardósia escura, cabeça em carvão 1,2x com presas 1,4x; rodada 2: juba 0,65x, mais baixa e atrás da cabeça. Largura do braço: mantida. chop PASS (1,02 H), slice_horizontal PASS (1,12 H); lint 0/0/0; pegada 0,503 -> 0,498 | revisor cego: r1 FAIL (M1, M4 juba cobre a cabeça, O5), r2 PASS (só O5); cabeça separada do corpo, pernas ainda fracas vistas de cima |
