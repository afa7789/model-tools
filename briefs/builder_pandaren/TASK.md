# TASK builder_pandaren

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_pandaren.py`, a sheet atual (`artifacts/model-sheets/hand/builder_pandaren/sheet.png` do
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
| 1 | vara atravessada nos ombros com dois baldes de topo claro (simétrica), orelhas/manchas de preto para carvão; chapéu de palha, tronco magenta e braços mantidos; off disc 0,03; tool_hammer PASS; 1200 tris | PASS 8/8 (ressalvas: perfil em escorço, malho lê como bloco escuro) |
| 2 | p3c perna 2 (polimento): braços mais finos, mão esquerda com polegar, punho direito no cabo do malho (malho 0,18 mais baixo), bico do pé em cunha. tool_hammer PASS; tris 1264 | 8/10 FAIL (R3 vara fina, R10 bloco do malho lê solto). NÃO aprovada |

## Leva sequencial (2026-11-20)
Precisa ler a 33 px: panda de chapéu de palha com a vara de ombro e dois baldes, malho na mão.
Falha: vara com 0,2 m (2 px); malho = bloco de ferro escuro com cabo fino, lê solto.
Mudança: vara 1,5x mais grossa e cordas grossas; malho de madeira clara com cintas de ferro, deitado, com cabo grosso até o punho.
| 3 | leva sequencial: vara 1,5x mais grossa e cordas grossas; malho de madeira clara com cintas de ferro, deitado, com cabo grosso até o punho. tool_hammer PASS; off disc 0,03; lint 0; pegada 0,399 -> 0,399 | r1 PASS (só O5: baldes e pontas da vara miúdos no tamanho real) |
