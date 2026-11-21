# TASK n01Q

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01Q.py`, a sheet atual (`artifacts/model-sheets/hand/n01Q/sheet.png` do
      checkout antigo) e preencher "A preencher" do brief.
- [x] 1. SILHUETA primeiro: pose do papel, peça de identidade, arma na horizontal, anti-caixa (ombro > cintura > quadril,
      cunhas e chanfros, cabeça nunca caixa ou cilindro puro, pernas um pouco mais longas, ombro sem 90 graus).
      Julgar só a linha 1 do review.png (preto no branco: frente, lado, câmera de partida).
- [x] 2. COR: slots da paleta (64x64, uma cor por peça, sem contorno preto), topo claro, acento saturado no alto,
      corpo fora do azul/vermelho de time. Julgar as linhas 2 e 3.
- [x] 3. ESCALA DE PARTIDA: linhas 3 e 4 do review.png. O que não aparece ali sai ou engrossa.
- [x] 4. Clipes: `clips.png` (idle, walk, ataque), `attack_gate.py`, `mesh_lint.py`.
- [x] 5. REVISOR CEGO: aprova ou lista correções (prompt em docs/MODEL-IMPROVE-METHOD.md). Repetir de 1 a 4 até passar
      ou até a 5a iteração.
- [x] 6. Relatar: iterações, veredito do revisor, norm/escala, tris, o que ficou de fora e por quê.

## Registro
| iteração | o que mudou | revisor |
|---|---|---|
| 1 | corpo de preto para teal-escuro; frente dos três pescoços em creme-teal; anel-válvula de latão com haste na base de cada pescoço (no lugar do punho teal); placas teal mais claras. off disc 0.04; gate keyed_bite_volley PASS; tris 2084 | sem revisão |
| 2 | creme envolve frente e flancos dos pescoços (faixa escura só no dorso); anel do meio mais alto; mandíbula clara. off disc 0.04; gate keyed_bite_volley PASS; mesh_lint 0/0/0; tris 2084 | FAIL (R1, R8: pescoços empilhados num bloco, não se contam três) |
| 3 | pescoços em leque (o do meio alto, o esquerdo para fora e nivelado, o direito baixo e bem à frente), cabeças dos lados viradas para fora; anéis mais grossos, ao longo de cada pescoço; altura igual. off disc 0.11; gate keyed_bite_volley PASS; mesh_lint 0/0/0; tris 2084 | PASS (R1 a R8) |
