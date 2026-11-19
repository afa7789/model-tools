# TASK n00A

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00A.py`, a sheet atual (`artifacts/model-sheets/hand/n00A/sheet.png` do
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
| 1 | pose fwd: dardo 1,8x mais grosso (0,18 m) nas duas mãos, ~25 graus à frente, cabo atrás do quadril, folha larga clara e amarra laranja (antes dardo fino na vertical); máscara de caveira de bode e chifres 1,5x em osso-creme, curvados para trás, lentes petróleo-escuro; lenço laranja no pescoço (acento); pelo preto -> carvão-ameixa; estojo da mão direita -> quadril de trás, chave de boca saiu; off disc 0,08; throw PASS 1,47 H; 844 tris | sem revisor (a folha creme colava na máscara em 2a) |
| 2 | dardo mais baixo e mais longo (~18 graus, 2,5 m), folha em aço frio para separar da máscara; off disc 0,12; throw PASS 1,68 H (no HEAD falhava: swing 0,62 < 0,7); 844 tris; lint 0/0/0; altura 2,78 m (igual ao HEAD) | PASS 8/8 (R6 no limite: lenço laranja pequeno na linha 4; o dardo lê como lança) |
| 3 | p3c: braços magros de arremessador (eram da largura do tronco) com nó de ombro e punhos fechados no dardo. off disc 0,12; throw PASS; tris 1028 | revisor cego p3 (jogo + folha, 10 itens): PASS 9/10 (R4 poucos blocos de valor) |
