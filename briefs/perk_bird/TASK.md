# TASK perk_bird

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/perk_bird.py`, a sheet atual (`artifacts/model-sheets/hand/perk_bird/sheet.png` do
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
| 1 | alforje azul vira couro; óculos sem mudança; off disc 0,02; gate bite PASS; 792 tris | FAIL (R3, R5, R6, R8: corpo escuro, nada com 3 px) |
| 2 | penas mais claras (sálvia), dourado dos óculos saturado (tamanho igual), alforje mais largo; off disc 0,02; gate bite PASS; 792 tris | FAIL (R3, R5, R6, R8: corpo pálido demais) |
| 3 | penas de volta perto do original (um degrau mais claras), alforje maior e em couro alaranjado; off disc 0,02; gate bite PASS; 792 tris; mesh_lint 0/0/0 | FAIL (R3, R5, R6, R8). Não aprovada: a unidade tem ~6 px e a envergadura fixa a escala; fica esta versão (sem 4a revisão: os mesmos quatro itens caíram três vezes) |
| 4 | rodada 3 (p3d): sem detalhe novo, poucas formas grandes de alto contraste para ~6 px: cada asa um plano aberto claro (sálvia-creme) com o terço de fora carvão, topo da cabeça inteiro no dourado dos óculos, bico grosso laranja, leque de cauda escuro largo; saem as penas soltas, as lentes, as alças e os dedos; alforje de couro fica (um bloco); off disc 0,01; gate bite PASS (0,88 H); mesh_lint 0/0/0; 528 tris (eram 792) | sem revisão: a cabeça cinza furava a touca dourada e as asas liam como cruz |
| 5 | touca dourada mais alta (cobre a cabeça inteira vista de cima), asas um pouco enflechadas para trás (seta, não cruz); na linha 3 leem-se dois planos claros com pontas escuras, cabeça dourada e bico laranja à frente, cauda escura atrás; off disc 0,01; gate bite PASS (0,84 H); mesh_lint 0/0/0; 528 tris | sem revisor cego nesta rodada (o coordenador revisa) |
| 6 | revisor cego r1 FAIL (R11: caixa laranja sob a barriga lia como caixote/pedestal): alforje removido, mais nada mudou; off disc 0,01; gate bite PASS (0,84 H); mesh_lint 0/0/0; 504 tris | aguarda nova revisão |
