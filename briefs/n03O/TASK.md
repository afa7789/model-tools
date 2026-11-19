# TASK n03O

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n03O.py`, a sheet atual (`artifacts/model-sheets/hand/n03O/sheet.png` do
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
| 1 | pose brute (punhos à frente, galão verde 1,3x no punho direito à frente/centro), barril 1,4x com aros claros e tampa âmbar, mangueira grossa carvão, chapéu mantido em creme com faixa âmbar; off disc 0,03; chop+slice_horizontal PASS; 1544 tris | PASS 8/8 (R5 e R8 marginais; risco: barril e chapéu de valor parecido, galão pequeno em 3b) |
| 2 | p3c: braços 0,8x (liam como de gorila); chapéu, barril e galão mantidos. off disc 0,03; chop+slice_horizontal PASS; tris 1544 | revisor cego p3: 1a FAIL (R2, R9, R10) -> braços de volta a 0,9x; 2a FAIL (R4, R9 a mangueira lê como braço fino, R10). NÃO aprovada |
| 3 | p3c perna 2: mangueira fina (0,07) e escura em laço alto sobre o ombro, solta à frente do peito (colada ao braço lia como braço fino); chapéu mantido. gates PASS; tris 1544 | 3a PASS 9/10 (R4 chapéu/barril muito claros) |
