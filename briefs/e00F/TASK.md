# TASK e00F

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e00F.py`, a sheet atual (`artifacts/model-sheets/hand/e00F/sheet.png` do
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
| 1 | pose brute (punhos de pedra clara à frente dos joelhos via joints, `hand="L:-;R:-"`), pedregulhos de ombro presos ao tronco com copa de musgo, cabeça facetada em pedra clara com placa de musgo lima no topo, pedra quente e clara no lugar do cinza-azulado, sobrancelhas em frustum (sem caixa), rachadura fina removida. off disc 0,17; gate keyed_overhead PASS, keyed_sweep PASS; 912 tris, 44 peças; mesh_lint 0/0/0; C901 ok | PASS 7/8 (R8: no perfil a cabeça lima se funde ao ombro e os punhos ficam junto das coxas); aprovada, fica esta |
| 2 | p3b (1 build): curvado: cabeça 0,14 m à frente dos ombros (no perfil sai da coluna verde), peito mais fundo (0,35 -> 0,44) inclinado, corcova de rocha escura nas costas, placas de peito em cunha, queixo de pedra; pernas mais grossas (coxa 0,27, canela 0,25) com rocha no joelho; rocha no cotovelo, nós dos dedos e polegar nos punhos (punhos 0,08 m mais perto do corpo); nomes e assinaturas das funções iguais (e00F_tree importa); off disc 0.13; gate keyed_overhead PASS (1.27 H), keyed_sweep PASS (1.15 H); mesh_lint 0/0/0; 1204 tris | sem revisor nesta rodada (builder: braços grossos e curvado, cabeça separa do ombro em 2a/3a) |
| seq | leva seq (2026-11-19). Ler na partida: gigante de pedra de ombros de musgo. Falha: pilha vertical estreita em jogo. Mudança: ombros, cotovelos e punhos abertos para os lados (ombro 0,70 -> 0,90, punho 0,88 -> 1,26). Largura do braço: mantida (bruto de verdade, mais estreito que o tronco). keyed_overhead PASS (1,29 H), keyed_sweep PASS (1,38 H); lint 0/0/0; tris 1204; pegada 0,397 -> 0,456 | revisor cego: PASS (só O5); na câmera de partida lê gigante de ombros largos |
