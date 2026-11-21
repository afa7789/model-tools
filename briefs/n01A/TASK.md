# TASK n01A

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01A.py`, a sheet atual (`artifacts/model-sheets/hand/n01A/sheet.png` do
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
| 1 | núcleo verde 2x saindo pelo vão de cima até o topo (2,4 m, altura mantida); pétala alta rebaixada para 2,2 m; 4 fitas largas (0,22 m) no lugar das hastes; pétalas do índigo para o violeta; miolo sem preto. off disc 0,00; gate keyed_pulse PASS (HEAD PASS); 456 tris | FAIL (R1 coluna sem frente, R4 poucos blocos de valor, R8 fitas viram 2 blocos) |
| 2 | ponta do núcleo verde projetada para a frente (diz para onde olha); bulbo lilás das costas maior; pétalas em 3 tons (base escura, pontas claras); fitas abertas para fora, com a metade de baixo escura. off disc 0,03; gate keyed_pulse PASS; lint 0/0/0; 416 tris | PASS 7/8 (R4: pés pouco escuros) |
