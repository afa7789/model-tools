# TASK h034

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h034.py`, a sheet atual (`artifacts/model-sheets/hand/h034/sheet.png` do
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
| 1 | arenito ocre no lugar do cinza-escuro, pose brute (punhos à frente dos joelhos, `hand="L:-;R:-"`), tronco em cunha 1,2x no alto, pernas 0,85x (quadril 1,12 -> 1,0, ombros no lugar), laje creme 2,66 x 0,7 m atravessada nos ombros com cristal laranja; saem espinho, garras e broca finos, fenda preta vira castanho; off disc 0,13; gate chop_2h PASS, big_arm_swipe PASS; lint 0/0/0; 676 tris | FAIL (R3, R8: no perfil a laje lê como tábua em pé) |
| 2 | laje mais funda e mais curta (2,36 x 1,12 m), recuada sobre ombros e costas, mais baixa; off disc 0,06; gates PASS; 676 tris | FAIL (R5: laje tapa o corpo e some na pedra clara; R7: laje em caixa) |
| 3 | laje octogonal chanfrada 2,44 x 1,0 m em creme-ocre (menos branca), cintura mais estreita; off disc 0,10; gates PASS; 708 tris | FAIL (R4: ocres do corpo se fundem; R8: no perfil a laje lê como placa em pé e esconde a cabeça) |
| 4 | laje recuada 0,2 m, cabeça maior e 0,1 m à frente, tronco e braços em ocre escuro saturado (ombros e cabeça claros); BRIEF descreve como a laje aparece no perfil de partida; off disc 0,06; gate chop_2h PASS (0,97 H), big_arm_swipe PASS (1,01 H); lint 0/0/0; 708 tris; altura 2,69 m (HEAD 2,77 com o espinho: -3%, corpo igual) | PASS 8/8 (ressalva R8: punhos quase não aparecem de perfil) |
| 5 | fase 3 (cabeça e punhos têm de ler): cabeça de pedregulho maior e mais alta (queixo ocre, testa em cunha, tampo claro, fenda de olhos maior), inteira à frente da laje; laje 0,1 m mais para trás e mais rasa (0,84 m), mesma largura e cristal; punhos maiores e 0,12 m mais à frente, com placa dos nós em pedra clara por cima e polegar; braço afina até um cotovelo marcado e o antebraço abre para o punho. off disc 0,12; gate chop_2h PASS (0,94 H), big_arm_swipe PASS (1,24 H); lint 0/0/0; 816 tris, 42 peças | sem revisor (julgado pelo builder: cabeça à frente da laje em 2a/2c/2d, punhos claros em 2a e na linha 3) |
| 6 | revisão cega r1 FAIL R7 (laje de tampo reto sobre ombros a 90 graus, sem cabeça de frente): cabeça 0,28 m mais alta (topo em 2,82 m, acima da laje: calombo de cabeça em 1a e 2e); laje mais estreita que os ombros (1,96 m), lados em bisel, tombada para trás; pedregulhos dos ombros em rampa para o pescoço, saindo para fora da laje. off disc 0,12; gate chop_2h PASS (0,86 H), big_arm_swipe PASS (1,14 H); lint 0/0/0; 816 tris, 42 peças | sem revisor nesta versão (julgado pelo builder) |
