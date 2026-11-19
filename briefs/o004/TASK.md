# TASK o004

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o004.py`, a sheet atual (`artifacts/model-sheets/hand/o004/sheet.png` do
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
| 1 | Pose fwd: machado nivelado à frente nas duas mãos, folha deitada com fio creme; chifres creme 1,5x grossos; faixa creme no elmo de aço claro; máscara em aço escuro; pele um tom acima. off disc 0,10; jump_chop PASS (2,26 H), slice_horizontal PASS (2,09 H); 948 tris; lint 0/0/0 | PASS (8/8) |
| 2 | p3: polimento sem mudar a identidade (elmo de aço claro, chifres e faixa creme iguais): elmo em 3 planos (aba, copa, calota); ombros em cunha (deltoide em rampa), cotovelo marcado, antebraço que afina; as duas mãos são punhos fechados com polegar em volta do cabo; cintura mais fina, cinto e fivela em cunha, saiote em A com abas à frente e atrás (coxas não furam o saiote), bota com bico em cunha; olho do machado em prisma escuro e pomo em cunha (saem as caixas); 1 build; off disc 0,10; jump_chop PASS (2,26 = antes), slice_horizontal PASS (2,09 = antes); lint 0/0/0; 1120 tris; caixa 3,074 x 2,527 (era 3,075 x 2,540) | auto: R1-R8 PASS; par com o002 continua separado (chifres e faixa creme x capuz ferrugem); sem revisor cego nesta rodada |
