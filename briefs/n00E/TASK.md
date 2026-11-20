# TASK n00E

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00E.py`, a sheet atual (`artifacts/model-sheets/hand/n00E/sheet.png` do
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
| 1 | braços na pose brute, ombreiras na coluna, chifres 1,3x claros, mandíbula de presas creme, sem azul, carvão-vinho no lugar do preto; off disc 0,13; chop e cast_shoot PASS; 1320 tris | PASS (falhou só R6: olho vermelho não aparece na linha 3; sugestão: fenda de visor vermelha em volta do elmo) |
| 2 | p3: visor vermelho em cunha em volta do elmo (base larga, face para cima, 0,20 m; nasal claro por cima; guarda da nuca e da bochecha carvão), cabeça 0,14 à frente e corcunda atrás dela, ombreiras mais baixas em cunha (pico 2,36), braço que afina até o cotovelo (0,31 -> 0,24) e manopla que abre para o punho, polegar na manopla, ponta do gancho vinho, retalhos costurados salientes (peito, barriga, costas, coxa) e costuras em Y, cinto/fivela/grevas/faixas em cunha, tanga atrás, dedos do pé; caixa 3,04 x 1,70 (antes 3,04 x 1,71); off disc 0,13; chop 1,39 PASS (igual), cast_shoot 0,74 PASS (antes 0,69); gap 0,024/0,016 (antes 0,028/0,020); 1580 tris; mesh_lint 0/0/0 | autoavaliação: R1-R8 PASS (R6 agora lê em 3a-3f dos dois lados); pernas ainda um pouco colunares de frente |

## Leva sequencial (2026-11-20)
Como instalado: revisor em jogo FAIL O1 (topo é o bloco mais escuro: elmo e ombreiras carvão) + O5 (gancho e faixas douradas finas). r1: elmo e ombreiras em ardósia-malva (0x3E343D/0x43363F -> 0x6E5C69/0x6A5763), pés escuros (0x9A8F98 -> 0x5E5459), gancho 1,5x em aço claro, uma faixa dourada larga no antebraço (eram duas finas). Revisor: PASS (só O5, ponta do gancho). Pegada 0,356 -> 0,358.
