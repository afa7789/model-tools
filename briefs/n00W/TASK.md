# TASK n00W

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n00W.py`, a sheet atual (`artifacts/model-sheets/hand/n00W/sheet.png` do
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
| 1 | pinças 1,2x e abertas de lado (palma larga, dedo de fora e dedo de dentro com vão virado para a câmera) em menta-clara; placas teal mais claras; corpo de preto para carvão-teal; olhos ciano maiores. off disc 0.20 OVER; gate keyed_pinch FAIL (gap 0.09, root 0.48: o script do HEAD reprova igual, não é regressão); tris 1252 | sem revisão |
| 2 | pinças encurtadas para a ponta antiga (z 1,14), só mais largas. off disc 0.17; gate keyed_pinch FAIL (igual ao HEAD); mesh_lint 0/0/0; tris 1252 | PASS (R1 a R8) |
| 3 | p3b (defeito do gate): a peça da garra passa a nascer no pivô do osso claw.L/R (cunha escondida dentro do coto do braço): girando no pinch a garra não descola do corpo. gate keyed_pinch: gap 0,09 -> 0,03 (o motivo "gap > 0,08" sai); strike 2,00 H (claw.L:tip, line 0,93, arm 0,84); FAIL só por root 0,48 > 0,15 (bote do clipe da família, não é do modelo). clips.png: as pinças avançam e fecham à frente. off disc 0,17; mesh_lint 0/0/0; 1308 tris | sem revisor nesta rodada (coordenador) |
| pedido 2026-11-20 | cauda de lagosta (faltava): quatro gomos que afinam para trás (z -0,24 a -0,78; placas teal claro/escuro alternadas por cima) e leque de cinco lâminas (telso e urópodes) no lugar do leque pequeno de antes, tudo no osso body; caixa 1,80 -> ~2,1 de comprimento, pegada 0,586 -> 0,641 (+9%); gate keyed_pinch PASS 2,00 H (igual); off disc 0,05; lint 0/0/0; 1500 tris | cego antes/depois (sonnet): depois ganhou (antes só toco atrás; depois PASS) |
