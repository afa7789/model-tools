# TASK e00J

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e00J.py`, a sheet atual (`artifacts/model-sheets/hand/e00J/sheet.png` do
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
| 1 | coroa de 8 pregos de osso claro 1,5x em anel, manto âmbar e capuz ferrugem (cor de topo), bata de verde-grama para jade, cajado 0,20 m inclinado à frente (ELBOW/WRIST + joints) com foice de aço claro grande no plano do perfil; off disc 0,11; cast_shoot PASS; 1424 tris | PASS 8/8 (R7 e R8 no limite; riscos: de frente a foice cai sobre o tronco, haste some no disco vermelho) |
| 2 | p3b: mangas finas em sino com debrum dourado (eram da largura do tronco), cintura mais fina sob o manto, bata em sino com dobras, manto com barra em pontas e ombros um tom acima, punho fechado no cajado e mão esquerda aberta, capuz em gota com bico, máscara de queixo fino, fivela, faixas, bolsa, botas com bico; coroa de pregos, manto âmbar, foice e pose iguais; off disc 0,11; cast_shoot PASS (0,52 H); lint 0/0/0; 1928 tris | auto-revisão do builder (sheet, review linhas 2-4, clips); sem revisor cego |
