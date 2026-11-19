# TASK h06S

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h06S.py`, a sheet atual (`artifacts/model-sheets/hand/h06S/sheet.png` do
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
| 1 | refeito: torre e convés osso, casco óxido, colar dourado da juba, canhão 1,6x nivelado, motor atrás; off disc 0,12; keyed_recoil PASS (HEAD também); 908 tris | PASS (R8 FAIL: juba só de frente) |
| 2 | juba mais à frente e mechas douradas por cima das rodas da frente, eixos 0,1 para trás (uma tentativa com dourado demais foi desfeita antes da revisão); off disc 0,12; keyed_recoil PASS; 932 tris | PASS (R8 FAIL parcial: canhão e juba leem dos dois lados, a cara de leão não tem feições a 22 px) |
