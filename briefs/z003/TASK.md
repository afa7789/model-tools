# TASK z003

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/z003.py`, a sheet atual (`artifacts/model-sheets/hand/z003/sheet.png` do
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
| 1 | pose do papel fwd: lança-chamas de dois canos de latão nivelado à frente nas duas mãos (botijão atrás da mão direita, duas chamas-piloto); topo claro: capacete osso, gola alta, ombreiras e peitoral de aço claro sobre túnica petróleo; crista de cinco espigões dourados em leque 2x, sem chifres (par z002: cobre e chifres); preto trocado por carvão/vinho; hand=R:-0.36,1.54,-0.11; off disc 0,13; attack_gate hipfire_sweep PASS; mesh_lint 0/0/0; 1188 tris | PASS (R1-R8 PASS; ressalva: os dois canos leem como um tubo grosso) |
| 2 | p3c perna 2 (polimento): igual ao z002. hipfire_sweep PASS; off disc 0,13; tris 1452 | PASS 10/10 |
| seq | leva seq (2026-11-19). Só clipe (modelo e largura dos braços iguais): a mão de apoio é resolvida sobre a arma nos golpes de duas mãos (hand_unit._hold: IK de dois ossos no esqueleto da própria unidade, alvo preso ao antebraço da arma). hipfire_sweep PASS; pior desvio 1,08 | comparação cega: igual (o revisor não distinguiu a essa escala); não piorou |
