# TASK builder_nightelf

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_nightelf.py`, a sheet atual (`artifacts/model-sheets/hand/builder_nightelf/sheet.png` do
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
| 1 | capuz orquídea (cor de topo), lua de prata-clara 2x no plano do perfil (raio 0,40 m), cajado 0,17 m quase a prumo, preto vira carvão-ameixa; off disc 0,09; tool_hammer PASS; 912 tris | PASS 7/8 (R8 falha: do lado 3c a lua lê como pluma, de frente é um traço) |
| 2 | p3b: cintura fina, braços e pernas em cunha (finos, de elfa), punho fechado no cajado e mão direita aberta, braceletes, capuz em gota com ponta caída, poncho com barra em pontas e ombros um tom acima, lanterna facetada com corrente, aba na bolsa, botas de cano alto com bico, anel sob a lua; capuz orquídea, lua e cajado iguais; off disc 0,08; tool_hammer PASS (1,69 H); lint 0/0/0; 1704 tris | auto-revisão do builder (sheet, review linhas 2-4, clips); sem revisor cego |
