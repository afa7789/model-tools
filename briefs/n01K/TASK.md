# TASK n01K

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01K.py`, a sheet atual (`artifacts/model-sheets/hand/n01K/sheet.png` do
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
| 1 | corpo azul vivo -> ardósia-esverdeado, saco creme 1,2x, forcado 1,3x grosso nivelado à frente nas duas mãos (fwd) com dentes claros, válvula turquesa na nuca do saco (acento visto de cima); off disc 0,15; attack_gate PASS (chop_2h, slice_2h); 968 tris | PASS 8/8 (R7/R8 marginais: dentes fundem num bloco no lado direito) |
| 2 | p3: forcado com travessa mais larga (1,12 m) e três dentes grossos com vão maior que o dente (+-0,47), encaixe escuro no cabo, ponta no mesmo lugar: os dentes não fundem mais no lado direito (3c); braços em cunha com ombro que fecha no poncho, cotovelo, mão fechada em volta do cabo e polegar (as duas no forcado); bico do poncho nas costas, corda na cintura; farrapos da bermuda sem faces degeneradas (lint degenerate 60 -> 0); off disc 0,15; attack_gate chop_2h 1,89 -> 1,96 PASS, slice_2h 1,89 -> 1,97 PASS; 1216 tris | auto: R1-R8 PASS |
| 3 | p3: cada dente numa peça só (lint nonmanifold 12 -> 0); off disc 0,15; chop_2h 1,96 PASS, slice_2h 1,97 PASS; 1180 tris; caixa 2,77 x 2,59 -> 2,77 x 2,60 | auto: R1-R8 PASS |
