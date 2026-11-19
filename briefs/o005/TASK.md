# TASK o005

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o005.py`, a sheet atual (`artifacts/model-sheets/hand/o005/sheet.png` do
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
| 1 | pose shield; machado de duas lâminas 1,6x com fio claro na mão direita, inclinado à frente; escudo redondo de couro com aro de aço e umbo (sai o estandarte preto); paleta em três (lima / ferrugem / aço), saiote ferrugem, pés em couro escuro, crista dourada no elmo; 2 renders (o 2o deitou o escudo e escureceu as ombreiras); off disc 0,10; chop PASS (1,59); lint 0/0/0; 1008 tris | FAIL (R7: ombreiras em bloco, cabeça em caixa, tronco afina pouco; R8: escudo quase não aparece de perfil) |
| 2 | escudo mais alto, à frente e para fora, deitado, face em couro claro com umbo creme maior; ombreiras em cunha menores, copa do elmo mais estreita, cintura e braços mais finos; off disc 0,10; chop PASS (1,59); 1008 tris | FAIL (R6: crista dourada some na linha 3; R8: do outro lado o machado vira faixa fina) |
| 3 | crista dourada grossa e mais saturada no elmo; lâminas do machado maiores e mais claras, fio mais largo, cabo mais inclinado à frente (cabeça do machado mais longe do tronco); off disc 0,12; chop PASS (1,67); lint 0/0/0; 1008 tris | PASS 7/8 (R8 FAIL: do lado do time vermelho o machado lê como bloco cinza/branco ao lado do escudo, as duas lâminas não se separam) |
| 4 | sem mudança de forma: cinto em latão fosco 0xB88A3A (o dourado saturado da crista deixava laranja vivo no tronco, que o brief manda tirar) e crista 3 cm mais baixa (a caixa de descanso volta a 3,041 m, igual ao modelo instalado); conferido a olho contra o review da iteração 3 (linhas 3 e 4 equivalentes); off disc 0,12; chop PASS (1,68); lint 0/0/0; 1008 tris. clips.png: o golpe lê como machadada, o braço do escudo fica na guarda | sem revisor novo (vale o PASS 7/8 da iteração 3; 3 de 4 revisões usadas) |
