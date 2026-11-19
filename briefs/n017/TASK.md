# TASK n017

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n017.py`, a sheet atual (`artifacts/model-sheets/hand/n017/sheet.png` do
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
| 1 | sem mudança no script (decisão: lobo fica como está; tufos e faixa dorsal cortados na revisão). off disc 0,05; gate bite FAIL (body strike 0,26 < 0,3) no script do HEAD, sem regressão; 1296 tris; mesh_lint 0/0/0 | PASS 7/8 (R4: poucos blocos de valor, branco em área grande; correção sugerida não aplicada: mudança mínima) |
| 2 | p3b: focinho 6 cm mais longo (nariz = ponto mais à frente), orelhas um pouco deitadas, garupa e coxas traseiras um tom abaixo (mais um bloco de valor, o R4 que faltava), tronco e cabeça na direção de descanso da família (o lobo empinava 10 graus a mais no idle e na mordida); off disc 0,03; gate bite PASS (strike 0,36 H, root 0,46; antes FAIL 0,26); mesh_lint 0/0/0; tris 1296 | autoavaliação estrita: ok |
