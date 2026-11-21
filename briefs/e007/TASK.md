# TASK e007

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e007.py`, a sheet atual (`artifacts/model-sheets/hand/e007/sheet.png` do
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
| 1 | túnica ameixa, pelerine creme 1,3x, cajado inclinado à frente (ELBOW/WRIST + joints), crescente lilás 2x | PASS (8/8) |
| 2 | p3b: conjurador ereto de braços finos (manga em sino com debrum; eram da largura do tronco), cintura mais fina, pernas mais longas, punho fechado no cajado e mão direita aberta, capuz em gota com topo claro e ponta caída, pontas de pena na pelerine, fivela, bolsa, dobras no casaco, botas com bico, cajado que engrossa no meio com anel; pelerine, crescente lilás e pose iguais; off disc 0,19; cast_shoot PASS (0,50 H); lint 0/0/0; 1760 tris | auto-revisão do builder (sheet, review linhas 2-4, clips); sem revisor cego |
