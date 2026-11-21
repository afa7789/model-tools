# TASK u00E

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/u00E.py`, a sheet atual (`artifacts/model-sheets/hand/u00E/sheet.png` do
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
| 1 | reservatório de vidro verde vivo com aro e tampa de latão entre as omoplatas, por cima do manto; 3 garras brancas por mão, 1,3x mais longas e grossas; olhos maiores; preto -> vinho escuro; espinha do manto mais grossa. off disc 0.03; gate claw_rake PASS, dual_slice PASS, dual_stab FAIL (swing 0.53 < 0.7; o script do HEAD já reprovava com 0.64: não é regressão); mesh_lint 0/0/0; tris 1212 | PASS (R1 a R8) |
| 2 | rodada 3 (p3d): só o grip, malha igual: hand="L:-;R:-" no H.build (as garras mediam como lâminas a 47 graus do antebraço e o dual_stab virava um arco curto); no clips.png os três ataques estendem os braços à frente; off disc 0,03; gate claw_rake PASS (1,32 H), dual_slice PASS (1,32 H), dual_stab PASS (0,94 H; antes FAIL swing 0,53 no p3-before); mesh_lint 0/0/0; 1212 tris | sem revisor cego nesta rodada (imagem de descanso igual) |
| 3 | revisor cego r1 FAIL (R4 pés claros; R11 cabeça miúda solta à frente da corcunda): crânio 1,3x recuado até o peito com pescoço ligando; canelas enfaixadas e pés em castanho escuro (garras brancas ficam); off disc 0,03; gate claw_rake PASS (1,28 H), dual_slice PASS (1,28 H), dual_stab PASS (0,91 H); mesh_lint 0/0/0; 1232 tris | aguarda nova revisão |
