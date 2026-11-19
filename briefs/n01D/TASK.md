# TASK n01D

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01D.py`, a sheet atual (`artifacts/model-sheets/hand/n01D/sheet.png` do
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
| 1 | membrana das asas violeta-clara no lugar do oliva; ventre, garganta, mandíbula e sob a cauda em creme; corpo violeta mais claro; olhos verdes maiores (acento); chifres e garras sem preto; cauda mais curta. off disc 0,23 OVER (HEAD 0,34 OVER); gate breath PASS (HEAD PASS); 1056 tris | não revisada (off disc acima de 0,20) |
| 2 | cabeça e pescoço 0,12 m à frente, cauda e pinça mais curtas: corpo sobre o disco. off disc 0,17; gate breath PASS; lint 0/0/0; 1056 tris | PASS 8/8 |
