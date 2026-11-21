# TASK n00D

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00D.py`, a sheet atual (`artifacts/model-sheets/hand/n00D/sheet.png` do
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
| 1 | pose fwd: fuzil de ferrolho nivelado à frente nas duas mãos (coronha atrás do quadril), engrossado para 19 px (raio 0,09 a 0,13 m); ossos arm/forearm no cotovelo e punho modelados; cano em aço claro; off disc 0,19; attack_gate shoot_2h PASS; 992 tris | sem revisor (iteração de pose) |
| 2 | faixa verde viva no quepe (acento no alto), quepe marrom médio; off disc 0,19; attack_gate shoot_2h PASS; mesh_lint 0/0/0; 992 tris | revisor 1: PASS (R1 a R8 PASS; R7 parcial: quepe achatado) |
| 3 | rodada 3 (p3d): quepe com copa que abre, tampo claro chanfrado e aba caindo à frente (era cilindro achatado); crânio com queixo estreito e maçãs largas (era cilindro); punhos fechados com polegar no fuzil; ossos finos mantidos (esqueleto); off disc 0,19; gate shoot_2h PASS; mesh_lint 0/0/0; 1112 tris | sem revisor cego nesta rodada (o coordenador revisa) |
| 4 | revisor cego r1 FAIL (R4: base clara): polainas e botinas de couro escuro; off disc 0,19; gate shoot_2h PASS; mesh_lint 0/0/0; 1152 tris | aguarda nova revisão |
| seq | leva seq (2026-11-19). Só clipe (modelo e largura dos braços iguais): a mão de apoio é resolvida sobre a arma nos golpes de duas mãos (hand_unit._hold: IK de dois ossos no esqueleto da própria unidade, alvo preso ao antebraço da arma). shoot_2h PASS; pior desvio 0,46 | comparação cega: claramente melhor (antes a mão de trás ia ao rosto) |
