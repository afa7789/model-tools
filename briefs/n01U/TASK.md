# TASK n01U

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n01U.py`, a sheet atual (`artifacts/model-sheets/hand/n01U/sheet.png` do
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
| 1 | chave de corda 1,5x em borboleta dourada (peça única, larga vista de cima); boca da chave inglesa em creme; canhão do ombro 1,3x mais grosso e brasa maior; off disc 0,10; attack_gate keyed_shoot PASS; mesh_lint 0/0/0; 1464 tris | PASS (R8 FAIL: do outro lado o cano escuro perde contraste sobre o disco vermelho; R1-R7 PASS) |
| 2 | p3c: chave grande erguida 25 graus na luva, cabo grosso e pomo (o cabo fino sumia e a boca creme parecia solta junto ao chão). off disc 0,10; keyed_shoot PASS; tris 1484 | revisor cego p3: 1a FAIL (R4 luvas pretas, R10 chave solta) -> luvas carvão 4A4650, chave curta atrás da luva; 2a PASS 9/10 (R7 tronco em bloco) |
