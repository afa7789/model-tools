# TASK u000

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u000.py`, a sheet atual (`artifacts/model-sheets/hand/u000/sheet.png` do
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
| 2 | sem mudança no brief: preto chapado -> carvão-índigo, osso mais claro, membrana roxa -> azul-gelo acinzentado; it. 2 = cauda mais curta e grossa (off disc 0,35 OVER -> 0,17); attack_gate PASS (breath); 1464 tris | PASS 8/8 (R1/R6 marginais: cabeça pequena) |
| 3 | p3: crânio um pouco maior em largura e altura (0,21 x 0,19 -> 0,27 x 0,22; comprimento e ponta do focinho iguais), lasca de gelo na testa e olhos de gelo em cunha maiores: a cabeça ganha um ponto ciano que aparece em 3a-3c; corpo, asas, cauda e mandíbula iguais; off disc 0,17; attack_gate breath 0,48 -> 0,48 PASS; 1476 tris; lint 0/0/0; caixa 2,56 x 2,64 -> 2,56 x 2,64 (largura 4,25 igual) | auto: R1-R8 PASS (R1 ainda marginal: a cabeça continua pequena perto das asas) |
