# TASK h03N

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h03N.py`, a sheet atual (`artifacts/model-sheets/hand/h03N/sheet.png` do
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
| 1 | ocre do h034 no lugar do cinza, pose brute (`hand="L:-;R:-"`), crista de três lajes creme em leque ao longo da cabeça (testa-nuca) com núcleo de brasa laranja, argolas de pulso em cobre claro, tora 0,34 m de diâmetro em diagonal nas costas com as pontas fora do vulto, veio de lava do peito engrossado, broca curta e grossa; sai o espigão fino das costas; off disc 0,08; gate punch PASS (1,00 H), keyed_overhead PASS (1,47 H); lint 0/0/0; 944 tris; altura 2,78 m (HEAD 2,83; a primeira crista dava 2,95 e foi baixada antes da revisão) | PASS 7/8 (R7: cabeça e ombros quadrados de frente) |
| 2 | fase 3 (anti-caixa de frente): crista com a laje do meio mais alta (2,84 m) e as de fora caindo para os ombros (a cabeça fecha em bico, não em tampo); ombros em pedregulho de três troncos (mais largo no meio, cai para fora, fecha em cunha clara no alto); braço afina até um cotovelo marcado e o antebraço abre para o punho; polegar nos punhos. Tora, argolas e veio iguais. off disc 0,08; gate punch PASS (0,98 H), keyed_overhead PASS (1,37 H); lint 0/0/0; 1064 tris, 48 peças | sem revisor (julgado pelo builder) |
| 3 | revisão cega r1 FAIL R11 (crista creme deitada sobre o rosto como máscara): cabeça 0,14 m mais alta acima dos ombros, rosto ocre com a fenda de brasa à frente; crista só no cocuruto e na nuca, estreita (0,68 m de frente a trás, era 1,16 m) e tombada para trás, a do meio até 3,0 m; brasa da raiz menor, atrás da testa. off disc 0,08; gate punch PASS (0,91 H), keyed_overhead PASS (1,28 H); lint 0/0/0; 1064 tris, 48 peças | sem revisor nesta versão (julgado pelo builder: em 2a/2d o rosto aparece à frente da crista) |
| seq | leva seq (2026-11-19). Ler na partida: gigante de arenito ocre com crista de pedra na cabeça e tora nas costas. Falha: de perfil a crista creme virava um quadrado branco. Mudança: crista em três barbatanas altas e grossas varridas para trás, em arenito claro (não creme); tora mais curta. Largura do braço: mantida (bruto de verdade; braço mais estreito que o tronco). punch PASS (0,84 H), keyed_overhead PASS (1,18 H); lint 0/0/0; tris ~1090; pegada 0,416 -> 0,422 | revisor cego: r1 FAIL (M1, M4, O5), r2 PASS (só O5). A crista: nas silhuetas lê barbatanas; nas células de cor de perfil ainda lê um bloco claro (defeito listado só parcialmente resolvido) |
