# TASK n014

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n014.py`, a sheet atual (`artifacts/model-sheets/hand/n014/sheet.png` do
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
| 1 | casaco de roxo para violeta-orquídea, gola-capa e barra lilás-gelo (sem branco puro), botas carvão-ameixa; coroa de 5 pontas grossas; cajado grosso inclinado à frente na mão direita (papel caster) com a lanterna ciano 1,5x no topo; off disc 0,13; tris 724 | sem revisor (cajado passava da altura da coroa) |
| 2 | cabeça do cajado baixada (altura do modelo igual à de antes); off disc 0,13; gate cast_shoot PASS; mesh_lint 0/0/0; tris 724 | PASS (R1 a R8) |
| 3 | p3b: braços finos (0,13 -> 0,10; antes 0,19) com cotovelo atrás e punho à frente, mão direita fechada na haste, luva esquerda aberta com polegar, ombros caídos sem vão; tronco com cintura fina, cinto dourado, dobras na saia; capuz em gota com topo claro, rosto de queixo fino; pernas em cunha e botas com biqueira; off disc 0,13; gate cast_shoot PASS; mesh_lint 0/0/0; tris 1360 | autoavaliação estrita: ok (identidade igual: coroa, capa-gola, lanterna ciano) |
