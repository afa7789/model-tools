# TASK n03J

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n03J.py`, a sheet atual (`artifacts/model-sheets/hand/n03J/sheet.png` do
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
| 1 | pose fwd (pá de mosto nas duas mãos, cabo grosso, travessa em T creme 1,3x à frente), avental e mochila de vermelho para ameixa, tachas douradas maiores, ombreiras em latão; off disc 0,16; chop_2h e spin_2h PASS; 1088 tris | PASS (R6 falha: latão das ombreiras some na linha 3) |
| 2 | p3c perna 2 (polimento): braços em cunha com cotoveleiras, punhos fechados na vara, joelheiras, bota com bico. chop_2h+spin_2h PASS; off disc 0,16; tris 1376 | 9/10 FAIL R10 (no giro a pá fica longe das mãos em alguns quadros). NÃO aprovada pela regra |
| seq | leva seq (2026-11-19). Só clipe (modelo e largura dos braços iguais): a mão de apoio é resolvida sobre a arma nos golpes de duas mãos (hand_unit._hold: IK de dois ossos no esqueleto da própria unidade, alvo preso ao antebraço da arma). chop_2h PASS (1,97 H), spin_2h PASS (363 graus); pior desvio 1,70 | comparação cega: claramente melhor (antes um punho ficava erguido acima da cabeça no golpe e no giro: era o 'remo longe das mãos') |
