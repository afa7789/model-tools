# TASK n018

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n018.py`, a sheet atual (`artifacts/model-sheets/hand/n018/sheet.png` do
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
| 1 | arnês escuro largo em marrom-carvão quente (faixa larga no pescoço, cilha atrás dos ombros, tira no dorso) no lugar do colar fino azul-marinho; plaqueta laranja do queixo para a nuca, maior. off disc 0,05; gate claw_punch PASS; 1012 tris; mesh_lint 0/0/0; altura da caixa 1,669 m (antes 1,660) | PASS 8/8 (ressalva R5: corpo no meio-alto do disco) |
| 2 | p3b: corpo refeito em perfil contínuo (corcova nos ombros, lombo que desce, ancas que afinam, pescoço), cabeça em cunha com testa, orelhas redondas e olhos, sem blocos nem presas; pernas sem o degrau cinza (lia como punho), patas largas com dedos; arnês reajustado ao perfil novo (faixa do pescoço larga, cilha, tira contínua no dorso, plaqueta na nuca); lascas de gelo deitadas no pelo; ossos na direção de descanso da família (antes o idle/walk amassava o urso: pernas e cabeça giravam); off disc 0,06; gate claw_punch PASS (0,95 H); mesh_lint 0/0/0; tris 1116 | autoavaliação estrita: lê como urso na câmera de partida; idle da família ainda empina o tronco (clipe) |
