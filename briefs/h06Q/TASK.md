# TASK h06Q

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h06Q.py`, a sheet atual (`artifacts/model-sheets/hand/h06Q/sheet.png` do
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
| 1 | hélices das pontas das asas em disco creme cheio (raio 0,48, 0,2 para dentro: caixa igual); preto sai da paleta; off disc 0,05; gate keyed_strafe PASS; 1256 tris | FAIL (R4, R8): miolo num valor só; revólver não lê |
| 2 | fuselagem mais clara em cima, barriga castanho-escura, flutuadores mais escuros; canhão-revólver 1,5x mais grosso e cinza-escuro (mesmo comprimento); BRIEF: identidade e pose deixam de citar as mãos do piloto; off disc 0,05; gate keyed_strafe PASS; 1312 tris | PASS 8/8 |
