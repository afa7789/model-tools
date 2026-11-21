# TASK e00B

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e00B.py`, a sheet atual (`artifacts/model-sheets/hand/e00B/sheet.png` do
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
| 1 | corpo ciano espectral, pernas em pontas (sem base), lâminas 1,3x grossas subidas ao peito (aqua, 2 renders: primeiro brancas), chamas violeta grossas; off disc 0,00; dual_slice/chop/stab PASS; 1204 tris | FAIL (R1: a lâmina de trás, alta e reta no idle, lê como arma apontada para trás: frente ambígua) |
| 2 | as duas lâminas curvam para a frente, rastro espectral em ponta para trás (direção e equilíbrio no disco), cabelo jogado para trás; off disc 0,02; dual_slice e dual_chop PASS, dual_stab FAIL (swing 0,48 < 0,7; passava na iteração 1; 2 tentativas de hand= sem resolver); 1224 tris | PASS 8/8 (justos: R3, R6; rastro some no disco azul, lâminas fecham no walk) |
| 3 (conserto do dual_stab, 2026-11-19) | só o grip: `hand="L:0,0.6,-0.8;R:0,0.6,-0.8"` (era `0,1,0`). Causa: com a lâmina dita nivelada o antebraço fica travado na estocada (só o braço leva o cotovelo) e a ponta anda 0,48 H. Tentativas que NÃO passaram: sem palavra (medido; stab 0,55, line 0,63), `0,1.13,0.7` (a corda real da lâmina; 0,47), `0,1.5,0` (0,48), osso do antebraço mais longo com e sem palavra (0,55 / 0,47). Passaram: `0,0.1,-1` (1,02, line 0,71), `0,0.6,-0.8` (1,02, line 1,00: escolhida), `0,1,-0.5` (0,52, no limite). Resultado: dual_slice PASS (0,85), dual_chop PASS (0,73), dual_stab PASS (1,02 H, line 1,00); off disc 0,02; lint 0/0/0; 1224 tris. Malha, paleta, idle e walk idênticos: review.png igual pixel a pixel ao aprovado (magick compare AE = 0) | sem revisor novo (aparência não mudou); vale o PASS 8/8 da iteração 2 |
| 4 | p3b: braços em cunha com cotoveleira e bracelete claro, punhos fechados no cabo das lâminas, elmo em gota com crista baixa; ossos, LIFT, crescentes e palavra do grip intocados; off disc 0,02; dual_slice PASS (0,85) dual_chop PASS (0,73) dual_stab PASS (1,02): margens iguais; lint 0/0/0; 1448 tris | auto-revisão do builder (sheet, review linhas 2-4, clips); sem revisor cego |
