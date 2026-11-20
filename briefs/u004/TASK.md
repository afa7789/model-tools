# TASK u004

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/u004.py`, a sheet atual (`artifacts/model-sheets/hand/u004/sheet.png` do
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
| 1 | (builder anterior, sem registro) focinheira cortada; pele verde-acinzentada pálida; faixa escura + 6 vértebras em cunha no dorso; olhos maiores nos cantos; 3 garras grossas por mão. off disc 0.24 OVER; tris 1044 | sem revisão |
| 2 | mãos, cabeça e pés recuados (caixa em volta da raiz). off disc 0.18; gate claw_rake PASS, dual_slice PASS; mesh_lint 0/0/0; tris 1044 | PASS (R8 parcial: vértebras leem menos no lado do time vermelho) |

## Leva sequencial (2026-11-20)
1o julgamento em jogo: 2 revisores FAIL M3 (garras escuras com ~2 px somem no chão). r1: garras em osso claro (0x40322E -> 0xE6DCC2), 1,4x mais grossas e um pouco mais longas. Revisor: PASS (só O6: placa de aço do antebraço lê bloco solto). Pegada 0,440 -> 0,457.
Comparação cega final (ciclo + folha, letras trocadas): o ANTES ganhou (garras escuras separadas leem garra; as claras leem luva). Revertido ao modelo anterior (script de 180df69^).
