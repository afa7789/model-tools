# TASK n03I

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n03I.py`, a sheet atual (`artifacts/model-sheets/hand/n03I/sheet.png` do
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
| 1 | manto azul-cobalto -> ameixa; leque de guerra creme 1,3x deitado à frente na mão esquerda (papel caster; 1a tentativa deu off disc 0,20 OVER, leque recuado e mais erguido -> 0,16); lentes ciano 1,3x; cachecol ciano; bule cobre; attack_gate cast_shoot PASS | PASS 7/8 (R7: cabeça retangular, tronco sem afinar) |
| 2 | p3c: cabeça com bochechas e cúpula (era retangular), tronco com cintura marcada, faixa e lapela, casaco abrindo na barra, pernas mais finas (R7 da revisão anterior). off disc 0,15; cast_shoot PASS; tris 1088 | revisor cego p3: 1a FAIL (R4, R10 bule junto aos pés) -> antebraço direito dobrado à frente, bule na cintura; 2a PASS 10/10 |
