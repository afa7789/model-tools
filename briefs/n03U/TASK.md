# TASK n03U

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n03U.py`, a sheet atual (`artifacts/model-sheets/hand/n03U/sheet.png` do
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
| 1 | corpo violeta (fora do azul do disco), ventre creme, chifres amarelos 1,5x e grossos, terço externo das asas em lilás-creme, verso das asas em lilás; off disc 0.23 OVER (voa a 1,2 m: o disco fica no chão); gate keyed_spit: attack_gate.py quebra (ValueError, sem pontas na família ray) também no script do HEAD, não é regressão; mesh_lint 0/0/0; 840 tris | PASS (R1 a R8) |
| 2 | p3b (defeito): cauda 20% mais curta (TAIL_K 0,8; ponta de z -1,92 para -1,60; crescentes e losango acompanham), cabeça e asas iguais: o meio da caixa volta para cima do disco. off disc 0,16 (era 0,23 OVER); gate keyed_spit [ranged] PASS (strike 0,88 H em body:tip, root 0,68 H, torso 38 graus: sem membro que golpeia, julgado como tiro); mesh_lint 0/0/0; 840 tris | sem revisor nesta rodada (coordenador) |
| 3 | pedido do usuário 2026-11-20 ("chifres mais finos"): chifres em crescente com metade da grossura (raio 0,12/0,13 -> 0,06/0,065 na base), afinando até a ponta; pontos, comprimento e cor iguais. Caixa, escala e pegada iguais (0,587); gate keyed_spit PASS (0,89 H; era 0,88); lint 0/0/0; 840 tris | cego antes/depois (sonnet): depois ganhou (ambos PASS; depois O5 FAIL: ponta do chifre 1-2 px pisca na escala real) |
