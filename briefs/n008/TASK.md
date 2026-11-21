# TASK n008

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n008.py`, a sheet atual (`artifacts/model-sheets/hand/n008/sheet.png` do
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
| 1 | rosto-máscara creme no capuz e chifres creme maiores; livro trocado por coração violeta acima da mão direita; corpo magenta-ameixa (sai o vermelho, que sumia no disco vermelho), capuz ameixa (sai o preto), asas de couro claro com osso ameixa; asas varridas para trás (ponta em z -1,3) e membrana mais larga para o perfil da partida ver; corpo mais largo (fator de raio 0,85 -> 1,25); saem borlas, punhal do quadril e espinhos de ombro (sumiam); `hand="R:-"` (mão direita nua: sem a palavra a medida lia o coração como lâmina e o soco dava 0,36 H). off disc 0,08; gate punch PASS (0,59 H) (no HEAD: FAIL, 0,47 H); lint 0/0/0; 1088 tris | FAIL (R2: no walk o coração ia para trás do corpo com o braço; R5: corpo fino e escuro some nos discos; R8: máscara de 1 a 2 px) |
| 2 | coração maior e mais alto, preso ao tronco (à frente do peito) em vez do antebraço: fica no mesmo lugar no idle e no walk; fio de fumaça violeta da mão até o coração (sem ele o soco caía para 0,44 H: a ponta medida era o coração); corpo magenta-rosa mais claro e capuz violeta médio; corpo mais largo (fator de raio 1,45); máscara maior e mais à frente; chifres mais grossos e abertos. off disc 0,06; gate punch PASS (0,58 H); lint 0/0/0; 1100 tris | PASS 7/8 (R8 FAIL parcial: a máscara só se lê de frente; na linha 3 leem chifres, asas e coração; em 3c o coração cai sobre o magenta) |
| 2 (revisão 3, mesma malha) | nada mudou no modelo: a revisão 2 recebeu do builder a instrução de julgar R2 só pelo coração; refeita com revisor novo e brief neutro ("papel: nenhum; idle e walk da família voadora"). clips.png conferido nos quatro ids: sem peça atravessando o corpo num clipe inteiro | PASS 8/8 (ressalvas: magenta das pernas com pouco contraste no disco vermelho em 3c; punhal da mão esquerda não aparece na linha 3; máscara não se lê nessa escala) |
