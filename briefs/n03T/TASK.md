# TASK n03T

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n03T.py`, a sheet atual (`artifacts/model-sheets/hand/n03T/sheet.png` do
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
| 1 | capuz e gola ocre-mostarda no lugar do chapéu (orelhas sob o capuz), pote vinho-escuro com tampa clara, concha 1,5x mais grossa nivelada à frente com bojo de brasa, pose fwd, preto para carvão; off disc 0,09; throw PASS; 1228 tris | PASS 8/8 (R4, R7, R8 marginais; fogareiro sem brasa por cima, tampa com centro escuro) |
| 2 | p3c: braços 0,82x. off disc 0,09; throw PASS; tris 1208 | revisor cego p3: 1a FAIL (R3, R9, R10) -> braços mais 0,85x, cabo da concha 0,14; 2a FAIL (R3, R7, R9, R10). NÃO aprovada |
| 3 | p3c perna 2: braços mais 0,88x, fogareiro em ferro claro com brasa por cima, cabo da concha 0,17 e bojo maior. throw PASS; off disc 0,10; tris 1208 | 3a FAIL (R3, R8, R10); 4a 8/10 FAIL (R3 cabo fino no jogo, R10 arco do arremesso). NÃO aprovada (teto de 4) |

## Leva sequencial (2026-11-20)
Precisa ler a 22 px: panda cozinheiro de capuz ocre com braseiro à frente e concha de brasa na mão.
Falha: fogareiro = caixa cinza escura com riscos laranja (lê máquina); bojo laranja da concha lê bola solta (cabo dourado some no capuz ocre) e o arco do arremesso com a concha de 2 m solta do corpo.
Mudança: braseiro redondo de ferro claro com o tampo inteiro em brasa; concha mais curta (1,6 m) com cabo claro que liga a mão ao bojo. Bojo da concha com caldo claro (a brasa fica só no braseiro: três manchas laranja viravam uma massa só).
| 4 | leva sequencial: braseiro redondo de ferro claro com o tampo inteiro em brasa (era caixa escura); concha mais curta (1,6 m) com cabo claro e caldo claro no bojo (a brasa fica só no braseiro). throw PASS; off disc 0,06; lint 0; pegada 0,432 -> 0,417 | r1 PASS (só O5: cabo da concha fino no tamanho real) |
