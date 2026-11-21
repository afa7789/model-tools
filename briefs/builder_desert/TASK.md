# TASK builder_desert

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/builder_desert.py`, a sheet atual (`artifacts/model-sheets/hand/builder_desert/sheet.png` do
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
| 1 | capuz-turbante ocre saturado sobre cabeça e ombros, pelo cinza-toupeira (saiu o areia), focinho creme, óculos de latão maiores, chama 1,5x, cabo da picareta 0,17 m e pontas de aço claro; off disc 0,10; gate tool_pickaxe PASS, tool_chop PASS; 1540 tris | FAIL 6/8 (R2, R8: picareta atravessada de lado não lê no perfil) |
| 2 | picareta em diagonal: uma cabeça de aço em arco deitado à frente e ao centro, a mão direita segura perto da ponta de trás (a medida do grip acha a cabeça); focinho mais comprido; picareta das costas com uma cabeça só; off disc 0,12; gate tool_pickaxe PASS, tool_chop PASS; lint 0/0/0; 1404 tris | PASS 7/8 (R4), mas o Passo 2 dessa revisão levava duas frases fora do BRIEF: refeita abaixo |
| 3 | mesmo modelo (sem rebuild); BRIEF corrigido (picareta em diagonal) e revisão refeita só com o BRIEF; clips.png conferido: a cabeça de aço é que bate | PASS 8/8 (R8 com ressalva: óculos não aparecem na linha 3) |

## Leva sequencial (2026-11-20)
1o julgamento em jogo (parado ao lado do castelo, recorte largo): 2 revisores FAIL M1 M3 (bolha; picaretas lascas cinza). r1: cabeça da picareta 1,4x e mais larga (alcance 0,46 -> 0,62), cabo 1,4x, aço mais claro. Revisor: PASS (só O5).
